"""Run from repo root with Python 3.10+ and FFmpeg."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import json
import sys

script = Path("skills/ai-video-editor/scripts/render.py").resolve()

def invoke(*args, fail=False):
    result = sp.run([sys.executable, script, *args], capture_output=True, text=True)
    assert (result.returncode != 0) == fail, result.stderr
    print(result.stdout if not fail else 'Rejected invalid input')
    return result.stdout

with TemporaryDirectory() as tmp:
    src, mute, dst, plan = [Path(tmp)/n for n in ("source.mp4","mute.mp4","preview.mp4","plan.json")]
    sp.run(["ffmpeg","-v","error","-f","lavfi","-i","testsrc2=size=320x180:rate=25:duration=14",
            "-f","lavfi","-i","sine=frequency=440:duration=14","-af","volume=0:enable='between(t,3,5)'",
            "-c:v","libx264","-c:a","aac",src],check=True)
    sp.run(["ffmpeg","-v","error","-i",src,"-an","-c:v","copy",mute],check=True)
    result = invoke(src,dst,"--trim-pauses")
    assert len(json.loads(result.splitlines()[0])["ranges"]) == 2
    assert '10.000s' in result
    plan.write_text('{"ranges":[[8,14],[0,5]]}')
    assert "11.000s" in invoke(src,Path(tmp)/"full.mp4","--plan",plan,"--full")
    assert "audio=False" in invoke(mute,Path(tmp)/"silent.mp4","--plan",plan)
    invoke(src,dst,"--plan",plan,fail=True)
    hdr, sdr = Path(tmp)/"hdr.mp4", Path(tmp)/"sdr.mp4"
    sp.run(["ffmpeg","-v","error","-i",mute,"-t","6","-vf","format=yuv420p10le","-c:v","libx265","-x265-params",
            "log-level=error:colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc","-color_primaries","bt2020",
            "-color_trc","arib-std-b67","-colorspace","bt2020nc",hdr],check=True)
    plan.write_text('{"ranges":[[0,5]]}')
    invoke(hdr,sdr,"--plan",plan)
    tags = sp.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries",
                            "stream=pix_fmt,color_transfer,color_primaries","-of","json",sdr],text=True)
    assert tags.count("bt709") == 2 and '"yuv420p"' in tags, tags
    plan.write_text('{"ranges":[[0,50]]}')
    invoke(src,Path(tmp)/"invalid.mp4","--plan",plan,fail=True)
    # mid grey keeps its brightness on the way HLG -> SDR
    grey = Path(tmp)/"grey.mp4"
    sp.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=0x808080:s=320x180:r=25:d=2","-vf",
            "format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709,"
            "zscale=t=linear:npl=203,format=gbrpf32le,"
            "zscale=p=bt2020:t=arib-std-b67:m=bt2020nc:r=tv:npl=203,format=yuv420p10le","-c:v","libx265",
            "-x265-params","log-level=error","-color_primaries","bt2020","-color_trc","arib-std-b67",
            "-colorspace","bt2020nc",grey],check=True)
    plan.write_text('{"ranges":[[0,2]]}')
    invoke(grey,Path(tmp)/"grey-sdr.mp4","--plan",plan)
    raw = sp.check_output(["ffmpeg","-v","error","-i",Path(tmp)/"grey-sdr.mp4","-frames:v","1","-f","rawvideo",
                           "-pix_fmt","yuv420p","-"])
    assert abs(raw[320*90+160]-126) <= 4, raw[320*90+160]
