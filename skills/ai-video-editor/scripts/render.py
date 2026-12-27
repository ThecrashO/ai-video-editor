"""Render a single-source edit with FFmpeg. All times in seconds."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import sys


def run(args):
    job = subprocess.run(args, capture_output=True, encoding="utf-8", errors="replace")
    if job.returncode:
        raise ValueError(job.stderr[-1600:])
    return job


def probe(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-show_format",
                           "-show_streams", "-of", "json", str(path)]).stdout)
    video = next(v for v in data["streams"] if v["codec_type"] == "video"
                 and not v.get("disposition", {}).get("attached_pic"))
    audio = next((v for v in data["streams"] if v["codec_type"] == "audio"), None)
    duration = float(video.get("duration", data["format"].get("duration", 0)))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("No finite video duration.")
    if audio and abs(float(video.get("start_time", 0))-float(audio.get("start_time", 0))) > .1:
        raise ValueError("Stream start mismatch. Sync audio and video before editing.")
    return duration, video["index"], audio is not None


def sdr_filter(path):
    """ffmpeg filter that turns HDR video (HLG / PQ phone footage) into BT.709 SDR; "" for SDR sources."""
    data = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=color_transfer", "-of", "json", str(path)]).stdout)
    transfer = data["streams"][0].get("color_transfer")
    if transfer not in ("arib-std-b67", "smpte2084"):
        return ""
    return (f"zscale=tin={transfer}:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
            "tonemap=mobius:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


def validate(ranges, duration):
    if not isinstance(ranges, list) or not 1 <= len(ranges) <= 100:
        raise ValueError("Provide 1 to 100 source ranges.")
    result = []
    for pair in ranges:
        if not isinstance(pair, list) or len(pair) != 2 or any(
                type(x) not in (int, float) or not math.isfinite(x) for x in pair):
            raise ValueError("Expected numeric [in, out] pairs.")
        a, b = pair
        if a < 0 or b > duration + .001 or b-a < .2:
            raise ValueError(f"Invalid range {pair} for {duration:.3f}s video.")
        result.append((a, min(b, duration)))
    return result


def speech_ranges(path, duration):
    log = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-map", "0:a:0",
               "-af", "asetpts=PTS-STARTPTS,silencedetect=noise=-38dB:d=0.85",
               "-f", "null", "-"]).stderr
    cursor, start, ranges = 0., None, []
    for line in log.splitlines():
        if "silencedetect" not in line:
            continue
        match = re.search(r"silence_(start|end):\s*([0-9.eE+-]+)", line)
        if not match:
            continue
        kind, value = match.groups()
        if kind == "start":
            start = float(value)
        elif start is not None:
            stop = min(duration, start+.20)
            if stop-cursor >= .2:
                ranges.append([cursor, stop])
            cursor = min(duration, max(0., float(value)-.18))
            start = None
    if duration-cursor >= .2:
        ranges.append([cursor, duration])
    if sum(b-a for a,b in ranges) < duration*.25:
        raise ValueError("Most audio is quiet. Review manually or provide an edit plan.")
    return ranges


def render(source, dest, ranges, video, audio, preview):
    filters, pairs, total = [], [], 0.
    for i, (a, b) in enumerate(ranges):
        if preview:
            b = min(b, a+10-total)
        if b-a < .04:
            break
        times = f"start={a:.6f}:end={b:.6f}"
        filters.append(f"[0:{video}]setpts=PTS-STARTPTS,trim={times},setpts=PTS-STARTPTS[v{i}]")
        pair = f"[v{i}]"
        if audio:
            filters.append(f"[0:a:0]asetpts=PTS-STARTPTS,atrim={times},asetpts=PTS-STARTPTS,"
                           f"apad,atrim=duration={b-a:.6f}[a{i}]")
            pair += f"[a{i}]"
        pairs.append(pair)
        total += b-a
    filters.append("".join(pairs)+f"concat=n={len(pairs)}:v=1:a={int(audio)}[cut]"+("[audio]" if audio else ""))
    sdr = sdr_filter(source)
    filters.append("[cut]" + (sdr + "," if sdr else "") + "pad=ceil(iw/2)*2:ceil(ih/2)*2[video]")
    args = ["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", str(source),
            "-filter_complex", ";".join(filters), "-map", "[video]"]
    if audio:
        args += ["-map", "[audio]", "-c:a", "aac", "-b:a", "192k"]
    if preview:
        args += ["-t", "10"]
    run(args + ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-movflags", "+faststart", str(dest)])
    actual, _, sound = probe(dest)
    if abs(actual-total) > max(.15, len(pairs)*.05) or sound != audio:
        raise ValueError("Output needs review. Duration or audio mismatch.")
    print(f"Verified streams: {actual:.3f}s, audio={sound}. Review cuts manually: {dest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", type=Path, help='JSON with {"ranges":[[in,out],...]}')
    mode.add_argument("--trim-pauses", action="store_true", help="Speech only. No semantic analysis.")
    parser.add_argument("--full", action="store_true", help="Default is a ten-second preview.")
    opt = parser.parse_args()
    src, out = opt.source.resolve(strict=True), opt.output.resolve()
    if not src.is_file() or out.exists() or out.suffix.lower() != ".mp4":
        parser.error("Use a local video and a new .mp4 output path.")
    duration, video, audio = probe(src)
    if opt.plan:
        raw = json.loads(opt.plan.read_text(encoding="utf-8-sig"))["ranges"]
    elif not audio:
        parser.error("No audio. Supply a visual edit plan.")
    else:
        raw = speech_ranges(src, duration)
    ranges = validate(raw, duration)
    print(json.dumps({"ranges": ranges}))
    render(src, out, ranges, video, audio, not opt.full)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, StopIteration) as error:
        sys.exit(f"Edit failed. Check media, plan and FFmpeg installation. {error}")
