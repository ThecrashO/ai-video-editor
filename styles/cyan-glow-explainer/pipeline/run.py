"""Run the whole Cyan Glow Explainer edit.

  python pipeline/run.py config.json              full 2160x3840 60 fps render
  python pipeline/run.py config.json --preview    fast 1080x1920 preview (send this first)
  python pipeline/run.py config.json --stills 3.2,10,24.5   overlay stills only, to check
"""
import argparse
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # style folder: makes `edit` importable
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from edit.common import load_config, work  # noqa: E402

import compose  # noqa: E402
import timeline  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def overlays(cfg, spec, scale):
    tl = work(cfg, "timeline.json")
    procs = [subprocess.Popen(["node", os.path.join(HERE, "render.js"), tl, mode, work(cfg, mode), spec, str(scale)])
             for mode in ("cap", "broll")]
    for p in procs:
        if p.wait():
            sys.exit("overlay render failed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--preview", action="store_true", help="render at half size (1080x1920)")
    ap.add_argument("--stills", help="comma-separated output seconds: render overlay stills only")
    args = ap.parse_args()
    cfg = load_config(args.config)
    scale = 0.5 if args.preview else 1.0
    t = time.time()
    timeline.build(cfg)
    print(f"[1/3] word timing, cuts, plan   {time.time() - t:6.1f}s")
    if args.stills:
        overlays(cfg, "times:" + args.stills, scale)
        print("stills in", work(cfg, "cap"), "and", work(cfg, "broll"))
        return
    overlays(cfg, "all", scale)
    print(f"[2/3] keywords + b-roll frames  {time.time() - t:6.1f}s")
    out = compose.render(cfg, scale)
    print(f"[3/3] composite + encode        {time.time() - t:6.1f}s -> {out}")


if __name__ == "__main__":
    main()
