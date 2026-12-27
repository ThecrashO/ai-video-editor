"""Put the edit together and encode the final video.

  1. Snap Jump Cut: concatenate the kept pieces of picture and voice (ffmpeg),
     convert to the output frame rate and fill the 9:16 frame.
  2. Per frame (OpenCV): hard punch-in framing (100% / 115%, no ease), the one
     Zoom-Blur Switch, Blue 3D Motion B-roll, Cyan Glow Keywords, Corner Logo.
  3. Voice: high-pass, loudness-normalised to -16 LUFS; then sound.py adds the ducked
     instrumental and the tick on the first keyword.

Usage:  python pipeline/compose.py config.json [scale]   (needs timeline + rendered frames)
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit.common import load_config, resolve, sdr_filter, work  # noqa: E402

import sound  # noqa: E402

BASE_W, BASE_H = 2160, 3840


def cut_source(cfg, tl, W, H):
    """Concatenate the kept pieces into work/cut.mp4 (picture at output fps + cleaned voice)."""
    a = cfg.get("audio", {})
    fps = tl["fps"]
    parts, ins = [], []
    for i, (s, e) in enumerate(tl["keeps"]):
        parts.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS[a{i}];")
        ins.append(f"[v{i}][a{i}]")
    n = len(tl["keeps"])
    sdr = sdr_filter(resolve(cfg, cfg["video"]))
    sdr = sdr + "," if sdr else ""
    fc = "".join(parts) + "".join(ins) + f"concat=n={n}:v=1:a=1[cv][ca];" + \
        f"[cv]{sdr}fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1[v];" + \
        f"[ca]highpass=f=80,loudnorm=I={a.get('lufs', -16)}:TP=-1.5:LRA={a.get('lra', 7)},aresample=48000[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", resolve(cfg, cfg["video"]), "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                    "-c:a", "aac", "-b:a", "320k", work(cfg, "cut.mp4")], check=True)


def frame_list(path):
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return {k: v for k, v in json.load(f) if v}


class Cache:
    """Load each rendered overlay file once; keep the alpha bounding box for fast compositing."""

    def __init__(self, W, H):
        self.W, self.H, self.path, self.img = W, H, None, None

    def get(self, path, alpha):
        if path != self.path:
            im = cv2.imread(path, cv2.IMREAD_UNCHANGED if alpha else cv2.IMREAD_COLOR)
            if im.shape[1] != self.W or im.shape[0] != self.H:
                im = cv2.resize(im, (self.W, self.H), interpolation=cv2.INTER_AREA)
            if alpha:
                ys, xs = np.nonzero(im[:, :, 3])
                box = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1) if len(ys) else None
                im = (im, box)
            self.path, self.img = path, im
        return self.img


def over(dst, rgba, box=None):
    """Alpha-composite an RGBA image (same size as dst) onto dst in place, inside box only."""
    y0, y1, x0, x1 = box if box else (0, dst.shape[0], 0, dst.shape[1])
    src = rgba[y0:y1, x0:x1]
    a = src[:, :, 3:4].astype(np.uint16)
    d = dst[y0:y1, x0:x1]
    d[:] = ((src[:, :, :3].astype(np.uint16) * a + d.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)


def punch(img, z, anchor):
    if abs(z - 1.0) < 1e-3:
        return img
    H, W = img.shape[:2]
    cw, ch = W / z, H / z
    x0 = min(max(anchor[0] * W - cw / 2, 0), W - cw)
    y0 = min(max(anchor[1] * H - ch / 2, 0), H - ch)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def zoom_blur(img, strength, anchor):
    """Radial zoom blur: average copies scaled up around the anchor."""
    if strength <= 0.01:
        return img
    acc = img.astype(np.float32)
    k = 8
    for i in range(1, k):
        acc += punch(img, 1.0 + 0.35 * strength * i / k, anchor)
    return (acc / k).astype(np.uint8)


def load_logo(cfg, W):
    lg = cfg.get("logo")
    if not lg or not os.path.exists(resolve(cfg, lg)):
        return None
    im = cv2.imread(resolve(cfg, lg), cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    s = cfg.get("style", {})
    lw = int(W * s.get("logo_width", 0.25))
    im = cv2.resize(im, (lw, int(im.shape[0] * lw / im.shape[1])), interpolation=cv2.INTER_AREA)
    m = int(W * s.get("logo_margin", 0.03))
    return im, m


def render(cfg, scale=1.0):
    with open(work(cfg, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    W, H = int(BASE_W * scale) // 2 * 2, int(BASE_H * scale) // 2 * 2
    fps = tl["fps"]
    cut_source(cfg, tl, W, H)
    audio = sound.mix(cfg, tl, work(cfg, "cut.mp4"))
    caps = frame_list(work(cfg, "cap/list.json"))
    brs = frame_list(work(cfg, "broll/list.json"))
    logo = load_logo(cfg, W)
    anchor = tl["zoom_anchor"]
    out = resolve(cfg, cfg.get("output", {}).get("file", "edited.mp4"))
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", work(cfg, "cut.mp4"), "-f", "rawvideo",
                            "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(fps), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", cfg.get("output", {}).get("preset", "medium"),
                            "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    cap_cache, br_cache = Cache(W, H), Cache(W, H)
    fade = cfg.get("broll_fade", 0.15)
    nf = int(round(tl["outdur"] * fps))
    zi, last = 0, None
    for f in range(nf):
        t = f / fps
        raw = dec.stdout.read(W * H * 3)
        if len(raw) == W * H * 3:
            last = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        while zi + 1 < len(tl["zooms"]) and t >= tl["zooms"][zi + 1][0]:
            zi += 1
        img = punch(last, tl["zooms"][zi][2] if tl["zooms"] else 1.0, anchor)
        if tl["trans"] is not None:
            d = abs(t - tl["trans"]) / (tl["trans_len"] / 2)
            if d < 1:
                img = zoom_blur(img, 1 - d, anchor)
        img = np.array(img)  # writable copy
        on_broll = False
        if f in brs:
            b = next((x for x in tl["broll"] if x["t0"] - 1e-6 <= t < x["t1"]), None)
            a = 1.0 if b is None or not fade else min(1.0, (t - b["t0"]) / fade, (b["t1"] - t) / fade)
            scene = br_cache.get(brs[f], False)
            img = scene.copy() if a >= 0.999 else cv2.addWeighted(scene, a, img, 1 - a, 0)
            on_broll = a > 0.5
        if f in caps and not on_broll:
            rgba, box = cap_cache.get(caps[f], True)
            if box:
                over(img, rgba, box)
        if logo:
            lg, m = logo
            over(img, np.pad(lg, ((m, H - m - lg.shape[0]), (W - m - lg.shape[1], m), (0, 0))),
                 (m, m + lg.shape[0], W - m - lg.shape[1], W - m))
        enc.stdin.write(img.tobytes())
    enc.stdin.close()
    enc.wait()
    dec.kill()
    return out


if __name__ == "__main__":
    print(render(load_config(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 1.0))
