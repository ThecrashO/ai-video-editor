"""Run the whole Night to Dawn Story edit.

  python pipeline/run.py config.json --plan-only          print the timing
  python pipeline/run.py config.json --stills 0,2.8,5.7,9  finished stills to check
  python pipeline/run.py config.json                       the video
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--plan-only", action="store_true")
    ap.add_argument("--stills", metavar="SECONDS", help="comma-separated output seconds")
    a = ap.parse_args()
    cfg = plan.load(a.config)
    p = plan.build(cfg)
    plan.show(p)
    if a.plan_only:
        return
    import compose
    import sound
    w = cfg["workdir"]
    if subprocess.run(["node", os.path.join(HERE, "render.cjs"), os.path.join(w, "plan.json"), os.path.join(w, "overlay"),
                       *([a.stills] if a.stills else [])]).returncode:
        sys.exit("drawing failed")
    if a.stills:
        compose.render(cfg, p, None, [float(x) for x in a.stills.split(",")])
        return
    print("wrote", compose.render(cfg, p, sound.mix(cfg, p)))


if __name__ == "__main__":
    main()
