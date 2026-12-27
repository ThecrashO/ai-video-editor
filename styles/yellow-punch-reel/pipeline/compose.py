"""Cut the shots, punch in on every cut, hide private text, darken the lower part, add captions, encode."""
import json
import os
import subprocess

import cv2
import numpy as np

from plan import resolve

W, H = 1080, 1920
ROWS = np.arange(H)[:, None, None].astype(np.float32)


def probe(path):
    """-> width, height as shown, and an HDR to SDR filter for phone footage ("" for SDR)."""
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams", "-of", "json", path],
                                  capture_output=True, text=True, check=True).stdout)["streams"][0]
    w, h = d["width"], d["height"]
    if any(abs(int(s.get("rotation", 0))) % 180 == 90 for s in d.get("side_data_list", [])):
        w, h = h, w
    tr, f = d.get("color_transfer"), ""
    if tr in ("arib-std-b67", "smpte2084"):
        f = (f"zscale=tin={tr}:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
             "tonemap=mobius:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,")
    return w, h, f


def hide(im, boxes):
    """Destroy the pixels first (4x2 mosaic), then smooth, so the text cannot be recovered."""
    for x0, y0, x1, y1 in boxes:
        x0, y0 = max(0, x0), max(0, y0)
        tiny = cv2.resize(im[y0:y1, x0:x1], (4, 2), interpolation=cv2.INTER_AREA)
        im[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(tiny, (min(x1, im.shape[1]) - x0, min(y1, im.shape[0]) - y0),
                                                       interpolation=cv2.INTER_CUBIC), (0, 0), 3)
    return im


def look(im, shot, i, n):
    x, y, w = shot["crop"]
    z = 1 + .05 * i / max(1, n - 1) + .07 * max(0, 1 - i / 5) ** 2  # slow push, plus a punch that lands on the cut
    s = W / w * z
    cx, cy = x + w / 2, y + w * H / W * .42
    o = cv2.warpAffine(im, np.float32([[s, 0, W / 2 - cx * s], [0, s, H * .42 - cy * s]]), (W, H),
                       flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o = cv2.addWeighted(o, 1.5, cv2.GaussianBlur(o, (0, 0), 3), -.5, 0).astype(np.float32)
    if shot["blur_below"]:
        a = np.clip((ROWS - shot["blur_below"]) / 60, 0, 1)
        q = cv2.GaussianBlur(cv2.resize(o, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 9)
        o = o * (1 - a) + cv2.resize(q, (W, H)) * a
    k = shot["shade"]
    return np.clip((o - 128) * 1.06 + 130, 0, 255) * (1 - np.interp(ROWS, [1020, 1420, 1580, H], [0, .45 * k, .9 * k, .97 * k])
                                                      .astype(np.float32))


def frames(cfg, plan):
    """Yield (output frame number, picture without captions)."""
    fps = plan["fps"]
    for shot in plan["shots"]:
        path = resolve(cfg, shot["file"] or cfg["video"])
        w, h, sdr = probe(path)
        first, n = round(shot["start"] * fps), round(shot["end"] * fps) - round(shot["start"] * fps)
        x, y, cw = shot["crop"]
        if x < 0 or x + cw > w or y < 0:
            raise SystemExit(f"crop {shot['crop']} does not fit {w}x{h}")
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(shot["src"]), "-i", path, "-vf", f"{sdr}fps={fps}",
                                "-frames:v", str(1 if shot["still"] else n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        im = None
        for i in range(n):
            raw = dec.stdout.read(w * h * 3)
            if len(raw) == w * h * 3:
                im = hide(np.frombuffer(raw, np.uint8).reshape(h, w, 3).copy(), shot["hide"])
            if im is None:
                raise SystemExit(f"no picture at {shot['src']}s in {path}")
            yield first + i, look(im, shot, i, n)
        dec.stdout.close()
        dec.wait()


def caption(o, path):
    c = cv2.cvtColor(cv2.imread(path, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32)
    a = c[:, :, 3:] / 255
    return (c[:, :, :3] * a + o * (1 - a)).astype(np.uint8)


def render(cfg, plan, audio, stills=None):
    fps, ov = plan["fps"], os.path.join(cfg["workdir"], "overlay")
    if stills is not None:
        want = {min(round(plan["duration"] * fps) - 1, round(t * fps)) for t in stills}
        for f, o in frames(cfg, plan):
            if f in want:
                p = os.path.join(cfg["workdir"], f"still_{f / fps:.2f}.png")
                cv2.imwrite(p, caption(o, os.path.join(ov, f"{f:05d}.png"))[:, :, ::-1])
                print("wrote", p)
        return None
    out = resolve(cfg, cfg.get("output", "edited.mp4"))
    if os.path.abspath(out) == os.path.abspath(resolve(cfg, cfg["video"])):
        raise SystemExit("output would overwrite the source video")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(fps), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                            "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                            "-movflags", "+faststart", "-t", str(plan["duration"]), out], stdin=subprocess.PIPE)
    for f, o in frames(cfg, plan):
        enc.stdin.write(caption(o, os.path.join(ov, f"{f:05d}.png")).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("encode failed")
    return out
