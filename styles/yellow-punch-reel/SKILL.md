---
name: yellow-punch-reel
description: Edit short vertical reels in the Yellow Punch Reel style - the finished result on the first frame, a zoom punch on every fast cut, big white Burmese captions with a black outline and one yellow key word, over an original syncopated beat.
---

# Yellow Punch Reel

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** show the result first, cut fast with a zoom punch, and give each thought one big yellow word.

Use to reach new viewers (Reels / TikTok / Shorts): a teaser for a lesson, a tool or a finished piece of work. Best when there is something to show. Talk to the user in their language.

**Not the same as** [Sticky Note Lesson](../sticky-note-lesson/SKILL.md), which teaches calmly with drawings. This one makes people stop scrolling. [Gold Glow](../gold-glow-talking-head.md), [Orange Shine](../orange-shine-talking-head/SKILL.md) and [Cyan Glow](../cyan-glow-explainer/SKILL.md) use glowing words. This one has hard outlines and no glow.

## The 6 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Result First** | The finished work fills the first frame, with the hook word already on it. |
| 2 | **Zoom Punch** | A 7% punch that settles in 5 frames on every cut, then a slow 5% push. |
| 3 | **Yellow Word** | White words with a thick black outline, and one bigger yellow word per thought. |
| 4 | **Word Pop** | Each word pops in as it is spoken. |
| 5 | **Dark Floor** | The bottom fades to black so captions read over any picture and app buttons stay clear. |
| 6 | **Dead Stop** | The beat starts at once and stops dead after the last word. |

## Story order
1. **Result:** the best-looking proof, in motion, eyes open, no text of its own showing.
2. **Question:** what the viewer wants to know.
3. **How:** the speaker, in sync, medium shot then close.
4. **Result again:** end on the happiest or strongest shot.

Keep the speaker's meaning when joining lines from different places. If the cut drops a cost, a limit or a condition the speaker gave, tell the user and suggest putting it in the post text.

## The parts in detail

### Picture
- 1080x1920, 30 fps. Shots last 0.6-1.6 s. A talking shot may run up to about 3 s.
- `crop` is `[x, y, width]` in source pixels, and the height follows from 9:16. Keep the mouth above y 1200 of the output.
- The speaker appears only with their own synced voice. Under any other line show the work, the screen or the product.
- Contrast +6%, light sharpening, natural skin.
- Use the original file of the finished work (`"file": "ad.mp4"` on a shot) rather than a phone recording of a screen.

### Private text
- Look through every shot for client names, phone numbers, prices, balances and messages. **Ask the user before showing any client name.**
- `hide` boxes destroy the pixels before smoothing. They need `"still": true`, because a box does not follow a moving camera.
- `blur_below` covers subtitles that are already inside a clip. Look at the finished stills up close.
- Do not show another creator's page or characters as if they were the user's work.

### Captions
- Noto Sans Myanmar Bold and Poppins Black. White 96 px, yellow `#FFE11A` 128 px, black outline 20 px, top at y 1265, at most two lines.
- One yellow word per block. Words must be what is said. Unicode only, never Zawgyi. The speaker checks the spelling.

### Sound
- `pipeline/sound.py` synthesises the beat (A minor, 116 BPM) and one short whoosh at 0 s. No other effects, no meme sounds.
- Ducked beat, voice in front, about -14 LUFS, peaks under -1 dB.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).

## Workflow
1. Pick the speech. Get word times with `python pipeline/words.py video.mp4 model-folder 10 20`, or any tool you trust.
2. Pick the shots and check them for private text.
3. Copy `config.example.json` to a private folder outside this repository. Every `at` is a **source second of the spoken word**. `src` is where the picture comes from. Leave it out for a synced talking shot.
4. `python pipeline/run.py private/config.json --plan-only`, read the warnings, then `--stills 0,2.3,9.9`.
5. Show the storyboard, wait for approval, then run without options.
6. Ask for any word that is early, late or wrong, with its second.

## Setup
Run from this folder. It can be copied as one directory. Needs Python 3.10+, Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt
npm install -g playwright && npx playwright install chromium
./get_fonts.sh
```

## Tested scope
Version 1, approved by the user in December 2026 from one 10-second test made with the [Viral Reel](../../prompts/test-edit/01-viral-reel.md) draft: a Burmese talking head with phone recordings of a screen, 464x848 at 30 fps. The pipeline here was rebuilt from that test and compared with it. Not yet tested on longer reels or separate b-roll files.

## Quality checklist
- [ ] First frame: result, open eyes, hook word
- [ ] One yellow word per thought, every word on the voice
- [ ] Mouth clear of the captions, lips in sync in every talking shot
- [ ] No private name readable in any shot, stills checked up close
- [ ] Meaning, costs and conditions not changed by the cut
- [ ] One whoosh, voice clear over the beat, dead stop at the end
