"""Run python tests/audio.py from repo root. Test signals only."""
from pathlib import Path
import subprocess as sp
import sys
import tempfile

script = Path("skills/ai-video-editor/scripts/mix.py").resolve()
with tempfile.TemporaryDirectory() as tmp:
    def ff(*args):
        return sp.check_output(["ffmpeg","-v","error",*args],cwd=tmp)

    for name,signal in [("bed","sine=f=240:d=1"),("fx","sine=f=1300:d=0.25"),("quiet","anullsrc=d=1")]:
        ff("-f","lavfi","-i",signal,name+".wav")
    ff("-f","lavfi","-i","color=c=blue:s=160x90:d=10:r=25","-c:v","libx264","silent.mp4")
    ff("-i","silent.mp4","-f","lavfi","-i","sine=f=450:d=10","-c:v","copy","-c:a","aac","talk.mp4")
    for src in ("silent","talk"):
        cmd=[sys.executable,script,src+".mp4","bed.wav","fx.wav",src+"-mix.mp4","--at","2"]
        sp.run(cmd,cwd=tmp,check=True)
        def level(frequency,start):
            import array
            data = ff("-ss",str(start),"-i",src+"-mix.mp4","-t","0.15","-vn","-af",
                      f"bandpass=f={frequency}:width_type=h:w=20","-ac","1","-f","s16le","-")
            return max(map(abs,array.array("h",data)))
        assert level(240,6)>20
        assert level(1300,2.04)>level(1300,1.4)*3
        if src=="talk":
            assert level(450,5)>500
        for change in ({},{3:"quiet.wav",5:"bad.mp4"},{7:"11",5:"bad.mp4"}):
            trial=cmd.copy()
            for i,x in change.items():
                trial[i]=x
            assert sp.run(trial,cwd=tmp,capture_output=True).returncode != 0
print("Audio checks passed")
