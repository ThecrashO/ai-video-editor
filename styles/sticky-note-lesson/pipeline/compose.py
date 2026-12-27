"""Speaker in the top part (slow breathing zoom), the drawn overlay on top, then encode."""
import json
import math
import os
import subprocess

import cv2
import numpy as np

from plan import resolve

W, H, FACE_H = 1080, 1920, 1200  # the speaker shows above y = 1200


def sdr_filter(path):
    """Tone-map HDR phone footage (HLG / PQ) to BT.709; "" for SDR."""
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=color_transfer", "-of", "json", path],
                                  capture_output=True, text=True, check=True).stdout)
    tr = d["streams"][0].get("color_transfer")
    if tr not in ("arib-std-b67", "smpte2084"):
        return ""
    return (f"zscale=tin={tr}:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
            "tonemap=mobius:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,")


def face_frames(cfg, plan):
    """Yield one source frame per output frame. Between segments the last frame is held."""
    src, fps = resolve(cfg, cfg["video"]), plan["fps"]
    up = cfg.get("face", {}).get("shift_up", 385)
    need = (FACE_H + up + 1) // 2 * 2  # even: ffmpeg rounds an odd crop down, and the picture would drift
    vf = f"{sdr_filter(src)}fps={fps},scale={W}:{need}:force_original_aspect_ratio=increase:flags=lanczos," \
         f"crop={W}:{need}:(iw-ow)/2:0,unsharp=5:5:0.5"
    total, last, f = round(plan["duration"] * fps), None, 0
    starts = [round(s["at"] * fps) for s in plan["segments"]] + [total]
    for s, nxt in zip(plan["segments"], starts[1:]):
        n = nxt - f
        limit = min(n, math.ceil((s["out"] - s["in"] + 0.15) * fps))
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(s["in"]), "-i", src, "-vf", vf, "-frames:v", str(limit),
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        for i in range(n):
            raw = dec.stdout.read(W * need * 3) if i < limit else b""
            if len(raw) == W * need * 3:
                last = np.frombuffer(raw, np.uint8).reshape(need, W, 3)
            if last is None:
                raise SystemExit("could not read the video")
            yield last
        dec.stdout.close()
        dec.wait()
        f = nxt


def frame(img, t, overlay, face):
    up = face.get("shift_up", 385)
    cx, cy = face.get("center", [640, 840])
    z = 1.0 + face.get("zoom", 0.045) * (.5 - .5 * math.cos(2 * math.pi * t / 7.8))
    img = cv2.warpAffine(img, np.float32([[z, 0, cx - cx * z], [0, z, cy - cy * z - up]]), (W, H),
                         flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    o = cv2.cvtColor(cv2.imread(overlay, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    a = o[:, :, 3:].astype(np.uint16)
    return ((o[:, :, :3] * a + img * (255 - a) + 127) // 255).astype(np.uint8)


def render(cfg, plan, audio, stills=None):
    fps, ov, face = plan["fps"], os.path.join(cfg["workdir"], "overlay"), cfg.get("face", {})
    if stills is not None:
        want = {min(round(plan["duration"] * fps) - 1, round(t * fps)) for t in stills}
        for f, img in enumerate(face_frames(cfg, plan)):
            if f in want:
                p = os.path.join(cfg["workdir"], f"still_{f / fps:.2f}.png")
                cv2.imwrite(p, frame(img, f / fps, os.path.join(ov, f"{f:05d}.png"), face)[:, :, ::-1])
                print("wrote", p)
        return None
    out = resolve(cfg, cfg.get("output", "edited.mp4"))
    if os.path.abspath(out) == os.path.abspath(resolve(cfg, cfg["video"])):
        raise SystemExit("output would overwrite the source video")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(fps), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                            "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                            "-movflags", "+faststart", "-t", str(plan["duration"]), out], stdin=subprocess.PIPE)
    for f, img in enumerate(face_frames(cfg, plan)):
        enc.stdin.write(frame(img, f / fps, os.path.join(ov, f"{f:05d}.png"), face).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("encode failed")
    return out
