"""Grade the speaker shots (night blue or dawn gold), join them with the drawn scenes, flood the turn with light,
add film grain and black bars, then encode."""
import json
import os
import subprocess

import cv2
import numpy as np

from plan import resolve

W, H = 1080, 1920
BAR = 110
yy, xx = np.mgrid[0:H,0:W].astype(np.float32)
VIG = (1-.62*np.clip((((xx-W*.56)/(W*.78))**2+((yy-H*.42)/(H*.62))**2),0,1.25)**1.25)[:,:,None].clip(.16,1)
DARK = (1 - .72 * np.clip((yy - 1250) / 420, 0, 1))[:, :, None]  # behind the title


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


def grade(o, warm):
    """rgb uint8 -> film look. warm 0 = night, 1 = dawn"""
    f=o.astype(np.float32)/255;l=f.mean(2,keepdims=True)
    f=l+(f-l)*.86;f=np.clip(f,0,1)**1.28                     # softer colour, deeper midtones
    sh=np.array([.012,.050,.085],np.float32)*(1-warm)+np.array([.070,.026,.040],np.float32)*warm
    hi=np.array([.98,1.0,1.03],np.float32)*(1-warm)+np.array([1.15,1.0,.80],np.float32)*warm
    f=f*(hi*l+(1-l)*np.array([.90,1.0,1.06],np.float32)*(1-warm)+(1-l)*np.array([1.06,.95,.90],np.float32)*warm)+sh*(1-l)
    side=(np.clip((xx-W*.45)/(W*.6),0,1)**1.5)[:,:,None]          # light from the side: phone blue or morning sun
    f+=side*l*(np.array([.02,.12,.17],np.float32)*(1-warm)+np.array([.24,.12,.0],np.float32)*warm)*.8
    f*=VIG;f=f*f*(3-2*f)*.35+f*.65
    return (np.clip(f,0,1)*255).astype(np.uint8)


def speaker(cfg, plan):
    """Yield (output frame number, graded picture) for every speaker shot."""
    path, fps = resolve(cfg, cfg["video"]), plan["fps"]
    w, h, sdr = probe(path)
    for s in plan["shots"]:
        if s["scene"]:
            continue
        a, b = round(s["start"] * fps), round(s["end"] * fps)
        x, y, cw = s["crop"]
        if x < 0 or y < 0 or x + cw > w:
            raise SystemExit(f"crop {s['crop']} does not fit {w}x{h}")
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(s["src"]), "-i", path, "-vf",
                                f"{sdr}fps={fps},hqdn3d=2:2:4:4", "-frames:v", str(b - a), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        im = None
        for i in range(b - a):
            raw = dec.stdout.read(w * h * 3)
            if len(raw) == w * h * 3:
                im = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
            if im is None:
                raise SystemExit(f"no picture at {s['src']}s")
            p, z = i / max(1, b - a - 1), s["push"]  # push > 0 moves in, < 0 moves out
            nw = cw / (1 + (z * p if z > 0 else -z * (1 - p)))
            k, nx, ny = W / nw, x + (cw - nw) * .55, y + (cw - nw) * H / W * .4
            o = cv2.warpAffine(im, np.float32([[k, 0, -nx * k], [0, k, -ny * k]]), (W, H), flags=cv2.INTER_CUBIC,
                               borderMode=cv2.BORDER_REPLICATE)
            yield a + i, grade(o, s["mood"]).astype(np.float32) * DARK
        dec.stdout.close()
        dec.wait()


def grains():
    r = np.random.default_rng(1)
    out = []
    for _ in range(6):
        g = cv2.GaussianBlur(r.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), .7)
        out.append(cv2.resize(g, (W, H))[:, :, None] * 7)
    return out


def finish(o, f, plan, overlay, grain):
    t, dur = f / plan["fps"], plan["duration"]
    p = cv2.cvtColor(cv2.imread(overlay, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32)
    al = p[:, :, 3:] / 255
    o = o * (1 - al) + p[:, :, :3] * al
    d = t - plan["turn"]
    if -.1 < d < .45:  # dawn light floods in on the turn
        a = (d + .1) / .1 if d < 0 else (1 - d / .45) ** 2
        o = 255 - (255 - o) * (1 - a * .85 * np.array([1, .90, .68], np.float32))
    b = o.mean(2, keepdims=True)
    o = o + grain[f % 6] * (.35 + .65 * np.exp(-((b - 90) / 80) ** 2))
    o = o * min(1, .62 + t * 1.5) * min(1, max(0, (dur - t) / .35))  # never open on black: the first frame is the cover
    o[:BAR] = 0
    o[-BAR:] = 0
    return np.clip(o, 0, 255).astype(np.uint8)


def render(cfg, plan, audio, stills=None):
    fps, ov, grain = plan["fps"], os.path.join(cfg["workdir"], "overlay"), grains()
    total = round(plan["duration"] * fps)
    want = None if stills is None else {min(total - 1, round(t * fps)) for t in stills}
    enc = None
    if want is None:
        out = resolve(cfg, cfg.get("output", "edited.mp4"))
        if os.path.abspath(out) == os.path.abspath(resolve(cfg, cfg["video"])):
            raise SystemExit("output would overwrite the source video")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(fps), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                                "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                                "-movflags", "+faststart", "-t", str(plan["duration"]), out], stdin=subprocess.PIPE)
    shots = speaker(cfg, plan)
    held = next(shots, None)
    for f in range(total):
        o = np.zeros((H, W, 3), np.float32)
        if held and held[0] == f:
            o, held = held[1], next(shots, None)
        if want is not None and f not in want:
            continue
        o = finish(o, f, plan, os.path.join(ov, f"{f:05d}.png"), grain)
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
