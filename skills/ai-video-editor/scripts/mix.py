"""Mix a local instrumental and a timed SFX into a private rough cut."""
import argparse
import math
from pathlib import Path
import sys

from render import probe, run


def mix(cut, music, effect, dest, at, music_db, sfx_db):
    cut, music, effect = [Path(p).resolve(strict=True) for p in (cut, music, effect)]
    dest = Path(dest).resolve()
    if dest.exists() or dest.suffix.lower() != ".mp4":
        raise ValueError("Choose a new MP4 path.")
    if len({cut, music, effect}) != 3:
        raise ValueError("Provide distinct cut, music and effect files.")
    duration, stream, sound = probe(cut)
    if not 0 <= at < duration - .05:
        raise ValueError("SFX must start within the output.")
    if not all(math.isfinite(db) and -60 <= db <= 0 for db in (music_db, sfx_db)):
        raise ValueError("Use gain from -60 to 0 dB.")
    for path in (music, effect):
        report = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path),
                      "-map", "0:a:0", "-t", str(duration if path == music else duration-at),
                      "-af", "astats=reset=0", "-f", "null", "-"]).stderr
        if "Peak level dB: " not in report or report.rsplit("Peak level dB: ", 1)[1].split()[0] == "-inf":
            raise ValueError(f"No usable sound in {path.name}")
    fmt = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS"
    fade = min(.35, duration/4)
    graph = [
        f"[1:a:0]{fmt},atrim=duration={duration},volume={music_db}dB,"
        f"afade=t=in:d={fade},afade=t=out:st={duration-fade}:d={fade}[bed]",
        f"[2:a:0]{fmt},adelay={round(at*1000)}:all=1,volume={sfx_db}dB[fx]",
    ]
    layers = "[bed][fx]"
    if sound:
        graph += [
            f"[0:a:0]{fmt},apad,atrim=duration={duration},asplit=2[original][key]",
            "[bed][key]sidechaincompress=threshold=0.035:ratio=5:attack=15:release=280[ducked]",
        ]
        layers = "[original][ducked][fx]"
    graph.append(layers + f"amix=inputs={3 if sound else 2}:duration=first:normalize=0,"
                 f"alimiter=limit=0.84:level=0:latency=1,atrim=duration={duration}[mix]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", str(cut), "-stream_loop", "-1",
         "-i", str(music), "-i", str(effect), "-filter_complex", ";".join(graph),
         "-map", f"0:{stream}", "-map", "[mix]", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-movflags", "+faststart", str(dest)])
    actual, _, audio = probe(dest)
    if not audio or abs(actual-duration) > .04:
        raise ValueError("Check the output duration and audio.")
    print(f"Mixed {actual:.3f}s. Check the SFX at {at}s, dialogue and music by ear.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cut")
    p.add_argument("music")
    p.add_argument("effect")
    p.add_argument("output")
    p.add_argument("--at", type=float, default=.15, help="Effect onset in output seconds")
    p.add_argument("--music-db", type=float, default=-21)
    p.add_argument("--sfx-db", type=float, default=-15)
    args = p.parse_args()
    try:
        mix(args.cut, args.music, args.effect, args.output, args.at, args.music_db, args.sfx_db)
    except (OSError, ValueError, StopIteration, KeyError) as exc:
        sys.exit(f"Mix failed: {exc}")
