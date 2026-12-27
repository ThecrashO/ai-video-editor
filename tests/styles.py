"""Run python tests/styles.py from repo root. Synthetic signals only. Needs numpy, OpenCV and FFmpeg."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess as sp
import sys
import wave

import numpy as np

C = Path("styles/cyan-glow-explainer").resolve()
O = Path("styles/orange-shine-talking-head").resolve()
for name in ("common.py", "align.py", "plan.py"):
    assert (C/"edit"/name).read_bytes() == (O/"edit"/name).read_bytes(), f"edit/{name} differs between styles"
sys.path[:0] = [str(C/"pipeline"), str(C)]
import compose, jumpcut, sound, words  # noqa: E401,E402
from edit.common import load_config, sdr_filter  # noqa: E402

with TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    def clip(name, pattern):
        x = np.concatenate([(.3*np.sin(2*np.pi*200*np.arange(int(48000*d))/48000) if loud else np.zeros(int(48000*d)))
                            for loud, d in pattern])
        with wave.open(str(tmp/"v.wav"), "w") as w:
            w.setparams((1, 2, 48000, 0, "NONE", ""))
            w.writeframes((x*32767).astype("<i2").tobytes())
        sp.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","testsrc2=s=108x192:r=30","-i",tmp/"v.wav","-shortest",
                "-c:v","libx264","-c:a","aac",tmp/name],check=True)
    def config(video, **extra):
        (tmp/"c.json").write_text(json.dumps({"video": video, "output": {"file": "out.mp4"}, **extra}))
        return load_config(str(tmp/"c.json"))

    # no flash of silence at either end; pauses inside are still cut
    clip("quiet-ends.mp4", [(0,.6),(1,1.5),(0,.6),(1,1.5),(0,.6)])
    keeps = jumpcut.find_keeps(config("quiet-ends.mp4"), 30)
    assert len(keeps) == 2 and abs(keeps[0][0]-.54) < .05 and abs(keeps[1][1]-4.26) < .06, keeps
    # speech touching both ends is kept
    clip("full.mp4", [(1,1.5),(0,.6),(1,1.5)])
    keeps = jumpcut.find_keeps(config("full.mp4"), 30)
    assert len(keeps) == 2 and keeps[0][0] == 0 and keeps[1][1] > 3.55, keeps

    # word timings are reused for the same video only
    cfg = config("full.mp4")
    saved = [{"w": "Region", "s": 1.0, "e": 1.2}]
    (tmp/"work/words.json").write_text(json.dumps({"key": words.cache_key(cfg), "words": saved}))
    assert words.whisper_words(cfg) == saved
    other = config("quiet-ends.mp4")
    assert words.cache_key(other) != words.cache_key(cfg)
    sys.modules["faster_whisper"] = None   # never download a model here
    assert words.whisper_words(other) == []

    # tick on the first keyword, music in the gaps, same length as the picture
    assert sdr_filter(str(tmp/"full.mp4")) == ""
    tl = {"fps": 30, "outdur": 3.6, "keeps": [[0, 3.6]], "captions": [{"t0": 1.7, "t1": 3, "main": "Region"}], "cta": None}
    compose.cut_source(cfg, tl, 108, 192)
    def level(path, start, length, band=None):
        flt = ["-af", f"highpass=f={band}"] if band else []
        raw = sp.check_output(["ffmpeg","-v","error","-ss",str(start),"-i",path,"-t",str(length),"-vn",*flt,
                               "-ac","1","-f","s16le","-"])
        return float(np.abs(np.frombuffer(raw, "<i2").astype(float)).max())
    cut = str(tmp/"work/cut.mp4")
    out = sound.mix(cfg, tl, cut)
    assert level(out, 1.7, .08, 2000) > 3*level(out, 1.55, .08, 2000)
    assert level(out, 1.85, .15) > level(cut, 1.85, .15) + 50
    dur = float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
    assert abs(dur-3.6) < .05, dur
    (tmp/"work/timeline.json").write_text(json.dumps({**tl, "broll": [], "zooms": [], "zoom_anchor": [.5,.4],
                                                      "trans": None, "trans_len": .25}))
    final = compose.render(cfg, .05)
    lengths = sp.check_output(["ffprobe","-v","error","-show_entries","stream=duration","-of","csv=p=0",final],text=True)
    assert all(abs(float(x.strip(","))-3.6) < .05 for x in lengths.split()), lengths
    assert sound.mix({**cfg, "music": False, "sfx": False}, tl, cut) == cut
print("Style checks passed")
