"""Run python tests/styles.py from repo root. Synthetic signals only. Needs numpy, SciPy, OpenCV and FFmpeg."""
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

# Sticky Note Lesson, in its own process because it also has compose.py and sound.py
N = Path("styles/sticky-note-lesson").resolve()
sp.run([sys.executable, "-c", """
import json, sys, tempfile, subprocess as sp
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root/'pipeline'))
import numpy as np, compose, plan, sound
with tempfile.TemporaryDirectory() as tmp:
    raw = json.loads((root/'config.example.json').read_text(encoding='utf-8'))
    c = Path(tmp)/'c.json'
    c.write_text(json.dumps({**raw, 'duration': None})); p = plan.build(plan.load(str(c)))
    assert p['scenes'][1]['start'] == 1.36 and p['captions'][-1]['start'] == 8.79 and not p['warnings'], p
    assert [x['end'] for x in p['captions'] if x['text'].startswith('Trend')] == [1.36]
    for bad in ({'segments': [[1, 2]]}, {'duration': 3}):
        c.write_text(json.dumps({**raw, **bad}))
        try: plan.build(plan.load(str(c)))
        except SystemExit: pass
        else: raise AssertionError(bad)
    # a still picture must stay still: an odd crop height once made it drift
    sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=464x848:r=30:d=0.04',
            '-f','lavfi','-i','sine=f=300:d=3','-vf','loop=-1:1,trim=end=3,setpts=N/30/TB','-t','3','-c:v','libx264','-crf','1','-c:a','aac',f'{tmp}/v.mp4'], check=True)
    c.write_text(json.dumps({**raw, 'video': 'v.mp4', 'segments': [[0.5, 2.5]], 'gap': 0, 'duration': 2.4,
        'scenes': [{'art': 'trend', 'at': 0.5, 'marks': [1]}], 'captions': [], 'sfx': [{'at': 1, 'sound': 'pop'}]}))
    for up in (385, 384):
        cfg = plan.load(str(c)); cfg['face'] = {'shift_up': up}; p = plan.build(cfg)
        f = [x.astype(int) for x in compose.face_frames(cfg, p)]
        assert len(f) == 72 and abs(f[0]-f[50]).mean() < 2, abs(f[0]-f[50]).mean()
    out = sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0', sound.mix(cfg, p)])
    assert abs(float(out)-2.4) < .02
    for make, _ in sound.FX.values(): assert np.abs(make()).max() > .1
print('Sticky Note Lesson checks passed')
""", str(N)], check=True)

# Yellow Punch Reel
Y = Path("styles/yellow-punch-reel").resolve()
assert (Y/"pipeline/render.cjs").read_bytes() == (N/"pipeline/render.cjs").read_bytes(), "render.cjs differs between styles"
sp.run([sys.executable, "-c", """
import json, sys, tempfile, subprocess as sp
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root/'pipeline'))
import numpy as np, compose, plan, sound
with tempfile.TemporaryDirectory() as tmp:
    raw = json.loads((root/'config.example.json').read_text(encoding='utf-8')); c = Path(tmp)/'c.json'
    def build(**k):
        c.write_text(json.dumps({**raw, **k})); cfg = plan.load(str(c)); return cfg, plan.build(cfg)
    _, p = build()
    assert [s['start'] for s in p['shots']] == [0, .7, 1.4, 2.06, 3.65, 6.43, 7.5, 8.5] and not p['warnings'], p
    assert p['captions'][0]['start'] == 0 and p['captions'][4]['end'] == 6.43
    moving = [{**raw['shots'][2], 'at': 13.05, 'still': False}]
    for bad in ({'shots': moving}, {'segments': [[1, 2]]}, {'duration': 3}):
        try: build(**bad)
        except SystemExit: pass
        else: raise AssertionError(bad)
    # hidden text must be unrecoverable: two different texts end up almost the same
    a, b = np.zeros((40, 80, 3), np.uint8), np.zeros((40, 80, 3), np.uint8); a[10:30:2, 10:70] = 255; b[11:31:2, 10:70] = 255
    ha, hb = (compose.hide(x.copy(), [(0, 0, 80, 40)]).astype(int) for x in (a, b))
    assert abs(a.astype(int)-b).max() == 255 and abs(ha-hb).max() < 40 and np.ptp(ha[:, 40]) < 100, abs(ha-hb).max()
    sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=464x848:r=30:d=3','-f','lavfi','-i','sine=f=300:d=3',
            '-c:v','libx264','-c:a','aac',f'{tmp}/v.mp4'], check=True)
    cfg, p = build(video='v.mp4', segments=[[.5, 1.5], [2, 2.8]], duration=1.8, captions=[],
                   shots=[{'at': .5, 'src': 2, 'crop': [100, 50, 300]}, {'at': 2, 'crop': [0, 0, 464], 'still': True, 'hide': [[0, 0, 50, 50]]}])
    f = [n for n, o in compose.frames(cfg, p) if o.shape == (1920, 1080, 3)]
    assert f == list(range(54)), f
    out = sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0', sound.mix(cfg, p)])
    assert abs(float(out)-1.8) < .02
print('Yellow Punch Reel checks passed')
""", str(Y)], check=True)

# Marker Board Lesson
B = Path("styles/marker-board-lesson").resolve()
sp.run([sys.executable, "-c", """
import json, sys, tempfile, subprocess as sp
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root/'pipeline'))
import cv2, numpy as np, compose, plan, sound
js = (root/'pipeline/marker.js').read_text(encoding='utf-8')
assert all(f' {i}:(at' in js for i in plan.ICONS), 'an icon in plan.py is not drawn in marker.js'
with tempfile.TemporaryDirectory() as tmp:
    raw = json.loads((root/'config.example.json').read_text(encoding='utf-8')); c = Path(tmp)/'c.json'
    def build(**k):
        c.write_text(json.dumps({**raw, **k})); cfg = plan.load(str(c)); return cfg, plan.build(cfg)
    _, p = build()
    t = {x.get('t', x['draw']): x['at'] for x in p['marks']}
    assert p['board_at'] == 1.42 and t['Awareness'] == 4.16 and t['question'] == 8.32 and p['tap'] == 8.67 and not p['warnings'], p
    one = {'at': 99.4, 'draw': 'tick', 'x': 1, 'y': 1}
    for bad in ({**one, 'draw': 'cat'}, {**one, 'color': 'pink'}, {**one, 'at': 93}, {'at': 99.4, 'draw': 'text', 'x': 1, 'y': 1}, {**one, 'at': 120}):
        try: build(marks=[bad])
        except SystemExit: pass
        else: raise AssertionError(bad)
    sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=464x848:r=30:d=3','-f','lavfi','-i','sine=f=300:d=3',
            '-c:v','libx264','-c:a','aac',f'{tmp}/v.mp4'], check=True)
    cfg, p = build(video='v.mp4', segments=[[.2, 1], [1.5, 2.5]], board_at=1.5, duration=2.4, marks=[{**one, 'at': 2}], tap=None)
    im = list(compose.source(cfg, p)); assert len(im) == 72 and (im[60] == im[71]).all()
    ov = Path(cfg['workdir'])/'overlay'; ov.mkdir(); (ov/'strokes.json').write_text('[{"at": 1.3, "d": 0.3, "text": false}]')
    clear = str(ov/'0.png'); cv2.imwrite(clear, np.zeros((1920, 1080, 4), np.uint8)); board = np.full((1920, 1080, 3), 250, np.uint8)
    full = compose.frame(im[0], 0, p, [63, 155, 400], board, clear); small = compose.frame(im[60], 2, p, [63, 155, 400], board, clear)
    assert (full[5, 5] != 250).any() and (small[:1180] == 250).all() and (small[1300:1700, 320:760] != 250).any()
    out = sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0', sound.mix(cfg, p)])
    assert abs(float(out)-2.4) < .02
print('Marker Board Lesson checks passed')
""", str(B)], check=True)

# Chat Pop Story
P = Path("styles/chat-pop-story").resolve()
sp.run([sys.executable, "-c", """
import json, sys, copy, tempfile, subprocess as sp
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root/'pipeline'))
import cv2, numpy as np, compose, plan, sound
with tempfile.TemporaryDirectory() as tmp:
    raw = json.loads((root/'config.example.json').read_text(encoding='utf-8')); c = Path(tmp)/'c.json'
    def build(**k):
        c.write_text(json.dumps({**raw, **k})); cfg = plan.load(str(c)); return cfg, plan.build(cfg)
    _, p = build()
    assert p['chats'][1]['start'] == 4.26 and [m['at'] for m in p['chats'][1]['messages']] == [4.82, 6.08, 8.87] and not p['warnings'], p
    def broken(f):
        ch = copy.deepcopy(raw['chats']); f(ch); return ch
    for f in (lambda h: h[0]['messages'][0].update({'from': 'you'}), lambda h: h[0]['messages'].extend(h[1]['messages'][:2]),
              lambda h: h[1].update(at=247), lambda h: h[0]['messages'][0].update(typing=246), lambda h: h[1]['messages'].reverse(),
              lambda h: h[0].update(avatar={'mood': 'angry'})):
        try: build(chats=broken(f))
        except SystemExit: pass
        else: raise AssertionError('a broken chat was accepted')
    sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=464x848:r=30:d=4','-f','lavfi','-i','sine=f=300:d=4',
            '-c:v','libx264','-c:a','aac',f'{tmp}/v.mp4'], check=True)
    chats = [{'at': .5, 'name': 'A', 'messages': [{'from': 'them', 'at': 1, 'text': 'hi'}]}, {'at': 2, 'name': 'B', 'messages': [{'from': 'me', 'at': 2.3, 'text': 'yo', 'heart': 2.4}]}]
    cfg, p = build(video='v.mp4', segments=[[.5, 2.5]], duration=2.2, chats=chats)
    im = list(compose.source(cfg, p)); assert len(im) == 66 and (im[60] != im[65]).any(), 'a short tail must keep playing'
    clear = f'{tmp}/0.png'; cv2.imwrite(clear, np.zeros((1920, 1080, 4), np.uint8))
    for t in (0, 4):   # the picture always reaches the solid part of the shade
        o = compose.frame(im[0], t, cfg['face'], clear); assert (o[1560] != compose.NIGHT).any() and (o[1700:] == compose.NIGHT).all()
    out = sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0', sound.mix(cfg, p)])
    assert abs(float(out)-2.2) < .02
    fx = np.abs(sound.effects(p, np.random.default_rng(1))); s = lambda a: fx[int(a*48000):int((a+.1)*48000)].max()
    assert s(.5) > .2 and s(1.8) > .2 and s(1.1) < .02
print('Chat Pop Story checks passed')
""", str(P)], check=True)

# Night to Dawn Story
D = Path("styles/night-to-dawn-story").resolve()
sp.run([sys.executable, "-c", """
import json, sys, copy, tempfile, subprocess as sp
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root/'pipeline'))
import cv2, numpy as np, compose, plan, sound
js = (root/'pipeline/scenes.js').read_text(encoding='utf-8')
assert all(js.count(f'{s}(t,cam)') == 1 and f'{s}:[{{' in js for s in plan.SCENES), 'a scene in plan.py is not drawn or has no camera move'
with tempfile.TemporaryDirectory() as tmp:
    raw = json.loads((root/'config.example.json').read_text(encoding='utf-8')); c = Path(tmp)/'c.json'
    def build(**k):
        c.write_text(json.dumps({**raw, **k})); cfg = plan.load(str(c)); return cfg, plan.build(cfg)
    _, p = build()
    assert p['turn'] == 5.62 and [s['start'] for s in p['shots']] == [0, 2.12, 3.48, 4.86, 5.62, 8.66] and not p['warnings'], p
    assert [s['mood'] for s in p['shots']] == [0, 0, 0, .12, 1, 1]
    def broken(f):
        s = copy.deepcopy(raw['shots']); f(s); return s
    for k in ({'turn': 41}, {'shots': broken(lambda s: s[1].update(scene='cat'))}, {'shots': broken(lambda s: s[0].pop('crop'))},
              {'shots': broken(lambda s: s[1]['text'][0].update(at=41))}, {'shots': broken(lambda s: s.reverse())}):
        try: build(**k)
        except SystemExit: pass
        else: raise AssertionError(k)
    sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=s=464x848:r=30:d=5','-f','lavfi','-i','sine=f=300:d=5',
            '-c:v','libx264','-c:a','aac',f'{tmp}/v.mp4'], check=True)
    cfg, p = build(video='v.mp4', segments=[[.5, 4.5]], duration=4.4, turn=2.5, shots=[{'at': .5, 'crop': [40, 110, 400]}, {'at': 1.5, 'scene': 'trend'}, {'at': 2.5, 'crop': [40, 110, 400]}])
    got = dict(compose.speaker(cfg, p)); assert sorted(got) == [*range(30), *range(60, 132)], sorted(got)
    grey = np.full((1920, 1080, 3), 128, np.uint8); n, d = (compose.grade(grey, k)[800, 600].astype(int) for k in (0, 1))
    assert n[2] > n[0] and d[0] > d[2] + 20, (n, d)
    clear = f'{tmp}/0.png'; cv2.imwrite(clear, np.zeros((1920, 1080, 4), np.uint8)); g = compose.grains()
    pic = np.full((1920, 1080, 3), 90, np.float32); light = lambda f: compose.finish(pic, f, p, clear, g)[600].mean()
    assert light(0) > 45 and light(60) > light(40) + 80 and light(131) < 20 and compose.finish(pic, 40, p, clear, g)[:110].max() == 0
    m = sound.score(p, np.random.default_rng(8)); e = lambda a, b: np.sqrt((m[int(a*48000):int(b*48000)]**2).mean())
    assert len(m) == int(4.4*48000) and e(2.0, 2.6) > 1.5*e(1.93, 1.99)
    out = sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0', sound.mix(cfg, p)])
    assert abs(float(out)-4.4) < .02
print('Night to Dawn Story checks passed')
""", str(D)], check=True)
