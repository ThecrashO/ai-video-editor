"""Speaker full screen, then shrunk into the drawn frame on the board, with the marker drawings on top."""
import json
import os
import subprocess

import cv2
import numpy as np

from plan import resolve

W, H = 1080, 1920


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


def ease(x):
    x = min(1.0, max(0.0, x))
    return 2 * x * x if x < .5 else 1 - (-2 * x + 2) ** 2 / 2


def source(cfg, plan):
    """Yield one source frame per output frame. After the speech the last frame is held, like a photo on the board."""
    path, fps = resolve(cfg, cfg["video"]), plan["fps"]
    w, h, sdr = probe(path)
    starts = [round(s["at"] * fps) for s in plan["segments"]] + [round(plan["speech_end"] * fps)]
    im, done = None, 0
    for s, a, b in zip(plan["segments"], starts, starts[1:]):
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(s["in"]), "-i", path, "-vf", f"{sdr}fps={fps},unsharp=5:5:0.5",
                                "-frames:v", str(b - a), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        for _ in range(b - a):
            raw = dec.stdout.read(w * h * 3)
            if len(raw) == w * h * 3:
                im = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
            if im is None:
                raise SystemExit("could not read the video")
            yield im
            done += 1
        dec.stdout.close()
        dec.wait()
    for _ in range(round(plan["duration"] * fps) - done):
        yield im


def frame(im, t, plan, crop, board, overlay):
    fr, h0, w0 = plan["frame"], *im.shape[:2]
    k = ease((t - plan["board_at"]) / .4)
    big, small = max(W / w0, H / h0), fr["w"] / crop[2]
    s0 = big + (small - big) * k
    s = s0 * (1 + .03 * min(1, t / max(.1, plan["board_at"])) * (1 - k))  # slow push while the speaker is full screen
    ox = (-(big * w0 - W) / 2) * (1 - k) - crop[0] * small * k - (s - s0) * w0 / 2
    oy = (-(big * h0 - H) * .55) * (1 - k) - crop[1] * small * k
    x, y = fr["x"] * k, fr["y"] * k
    o = cv2.warpAffine(im, np.float32([[s, 0, x + ox], [0, s, y + oy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if k > 0:
        a, b = round(y), round(y + H + (fr["h"] - H) * k)
        c, d = round(x), round(x + W + (fr["w"] - W) * k)
        z = board.copy()
        z[a:b, c:d] = o[a:b, c:d]
        o = z
    p = cv2.cvtColor(cv2.imread(overlay, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    al = p[:, :, 3:].astype(np.uint16)
    return ((p[:, :, :3] * al + o * (255 - al) + 127) // 255).astype(np.uint8)


def render(cfg, plan, audio, stills=None):
    fps, ov, crop = plan["fps"], os.path.join(cfg["workdir"], "overlay"), cfg["face_crop"]
    board = cv2.cvtColor(cv2.imread(os.path.join(ov, "board.png")), cv2.COLOR_BGR2RGB)
    want = None if stills is None else {min(round(plan["duration"] * fps) - 1, round(t * fps)) for t in stills}
    enc = None
    if want is None:
        out = resolve(cfg, cfg.get("output", "edited.mp4"))
        if os.path.abspath(out) == os.path.abspath(resolve(cfg, cfg["video"])):
            raise SystemExit("output would overwrite the source video")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(fps), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                                "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                                "-movflags", "+faststart", "-t", str(plan["duration"]), out], stdin=subprocess.PIPE)
    for f, im in enumerate(source(cfg, plan)):
        if want is not None and f not in want:
            continue
        o = frame(im, f / fps, plan, crop, board, os.path.join(ov, f"{f:05d}.png"))
        if enc:
            enc.stdin.write(o.tobytes())
        else:
            p = os.path.join(cfg["workdir"], f"still_{f / fps:.2f}.png")
            cv2.imwrite(p, o[:, :, ::-1])
            print("wrote", p)
    if not enc:
        return None
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("encode failed")
    return out
