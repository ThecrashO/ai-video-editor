"""Run the whole edit:  python -m pipeline path/to/config.json [--plan-only | --stills 1.5,8,20]"""
import argparse
import time

from edit.common import load_config

from . import music, plan, render, word_lock


def main():
    ap = argparse.ArgumentParser(prog="python -m pipeline")
    ap.add_argument("config")
    ap.add_argument("--plan-only", action="store_true", help="time the words and print the edit plan, no render")
    ap.add_argument("--stills", metavar="SECONDS", help="render PNG stills at these seconds instead of the video")
    a = ap.parse_args()
    cfg = load_config(a.config)
    t = time.time()
    word_lock.align(cfg)
    print(f"[1/4] word lock          {time.time() - t:6.1f}s")
    p = plan.build(cfg)
    plan.show(p)
    print(f"[2/4] edit plan          {time.time() - t:6.1f}s")
    if a.plan_only:
        return
    if a.stills:
        render.stills(cfg, p, [float(x) for x in a.stills.split(",")])
        return
    bed = music.make(cfg, p)
    print(f"[3/4] music bed          {time.time() - t:6.1f}s")
    render.video(cfg, p, bed)
    print(f"[4/4] render + mix       {time.time() - t:6.1f}s")


if __name__ == "__main__":
    main()
