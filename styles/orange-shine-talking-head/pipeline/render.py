"""Render the plan with Remotion, then mix the music under the voice with ffmpeg."""
import glob
import os
import shutil
import subprocess

from . import STYLE_DIR
from edit.common import resolve, sdr_filter, work

FONTS = {"burmese.woff2": "@fontsource/noto-sans-myanmar/files/noto-sans-myanmar-myanmar-900-normal.woff2",
         "latin.woff2": "@fontsource/montserrat/files/montserrat-latin-900-normal.woff2"}


def prepare(cfg):
    """Per-video public folder for Remotion: the source video and the fonts."""
    if not os.path.isdir(os.path.join(STYLE_DIR, "node_modules")):
        raise SystemExit(f"Run `npm install` in {STYLE_DIR} first")
    pub = work(cfg, "public")
    os.makedirs(pub, exist_ok=True)
    custom = cfg.get("fonts", {})
    for name, pkg in FONTS.items():
        own = custom.get(name.split(".")[0])
        shutil.copy(resolve(cfg, own) if own else os.path.join(STYLE_DIR, "node_modules", pkg), os.path.join(pub, name))
    src, dst = resolve(cfg, cfg["video"]), os.path.join(pub, "source.mp4")
    sdr = sdr_filter(src)
    if sdr:  # HDR phone footage: the browser renderer needs SDR
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", sdr,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-c:a", "copy", dst], check=True)
    else:
        shutil.copy(src, dst)
    return pub


def remotion(cfg, cmd, out, *extra):
    args = ["npx", "remotion", cmd, "src/index.ts", "OrangeShine", os.path.abspath(out),
            f"--props={os.path.abspath(work(cfg, 'plan.json'))}", f"--public-dir={os.path.abspath(prepare(cfg))}", *extra]
    browser = os.environ.get("REMOTION_BROWSER") or next(iter(sorted(glob.glob(
        "/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell"))), None)
    if browser:
        args.append(f"--browser-executable={browser}")
    subprocess.run(args, cwd=STYLE_DIR, check=True)


def stills(cfg, plan, seconds):
    for s in seconds:
        out = work(cfg, f"still_{s:g}.png")
        remotion(cfg, "still", out, f"--frame={min(round(s * plan['fps']), int(plan['duration'] * plan['fps']) - 1)}")
        print("wrote", out)


def video(cfg, plan, bed):
    picture = work(cfg, "picture.mp4")
    remotion(cfg, "render", picture, "--codec=h264", "--crf=18", f"--concurrency={cfg.get('concurrency', 4)}")
    out = resolve(cfg, cfg.get("output", "edited.mp4"))
    if not bed:
        shutil.copy(picture, out)
        print("wrote", out)
        return
    level = cfg.get("music", {}).get("level_db", -17)
    mix = ("[0:a]asplit=2[v][sc];"
           f"[1:a]volume={level}dB[m];"
           "[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];"
           "[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", picture, "-i", bed, "-filter_complex", mix,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print("wrote", out)
