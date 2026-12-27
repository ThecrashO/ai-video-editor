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
    plan.write_text('{"ranges":[[0,50]]}')
    invoke(src,Path(tmp)/"invalid.mp4","--plan",plan,fail=True)
