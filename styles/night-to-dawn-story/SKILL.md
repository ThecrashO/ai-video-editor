---
name: night-to-dawn-story
description: Edit vertical talking-head stories in the Night to Dawn Story style - film-graded speaker shots cut with full-screen illustrated scenes in moving depth layers, from blue night to a golden sunrise on the turning word, with serif titles and an original film score.
---

# Night to Dawn Story

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** a short film about a change: blue night before it, golden dawn after it, and the light breaks on the word where things turn.

Use for motivation, before and after, brand and personal stories, course trailers. The speech needs a **turn**: a problem, then a decision. Talk to the user in their language.

**Not the same as** [Sticky Note Lesson](../sticky-note-lesson/SKILL.md), which explains on bright paper, or [Yellow Punch Reel](../yellow-punch-reel/SKILL.md), which sells speed. This one is felt more than explained: slow camera, deep colour, music in front. If the speech has no turn, use another style.

## The 7 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Two Lights** | Night blue before the turn, dawn gold after it, on the speaker and in the drawings. |
| 2 | **Layered Scenes** | Full-screen illustrations in 6-8 depth layers. Near things move faster than far ones. |
| 3 | **Film Cut** | Speaker and drawings cut hard on the words, 0.7-3 s a shot. |
| 4 | **Dawn Break** | Music thins to almost nothing, then warm light floods the screen on the turning word. |
| 5 | **Serif Titles** | A small cream line and a large key word that come into focus as they are spoken. |
| 6 | **Film Finish** | Black bars, soft grain, a vignette. |
| 7 | **Score** | Low strings and single piano notes, then full strings, piano and drums at the turn. |

## Story order
1. **Wish or question:** the speaker, close, night.
2. **World:** a wide drawn scene.
3. **Problem:** one person in a drawn scene.
4. **Decision:** the speaker, closest shot of the video, short.
5. **Turn:** the widest and brightest drawn scene, the longest shot.
6. **Answer:** the speaker again, in dawn light.

Longer stories repeat steps 2-4 before the one turn. Never use two turns.

## The parts in detail

### Speaker shots
- `crop` is `[x, y, width]` in source pixels. Keep the chin above y 1300 of the output.
- `push` above 0 moves in, below 0 moves out. `mood` runs from 0 (night) to 1 (dawn) and follows the turn unless set.
- Keep skin believable. If the face is too dark or orange, change `mood`, not the skin alone.
- This style shows source quality more than any other: use the original camera file.
- Lips must match. Under a drawn scene any kept line may play.

### Drawn scenes
- `trend` (night city, giant phone, crowd), `consumer` (one person in a dark bedroom), `creator` (sunrise, pagodas, a person with a camera).
- Most stories need new scenes. Write them in `SCN` in `pipeline/scenes.js` from far to near with `lay(depth, cam, svg)`: sky 4, far shapes 10-16, middle 24-34, people 46-56, foreground 70. Give each a move in `CAM` and add its name to `SCENES` in `pipeline/plan.py`.
- One light source per scene, a rim light on people, silhouettes before details. Show new scenes on the storyboard first. New scenes in this look do not need a new Style approval.
- Use general places and original characters. No recognisable real landmark, person or known character.

### Titles
- Marcellus for Latin, Noto Serif Myanmar Bold for Burmese. Line 62 px cream `#FFF6E2`, key word 118 px, gold `#FFC76B` or night blue `#9BEBFF` (`tone`). Long text shrinks to fit.
- At most one line and one key word per shot. Words may shorten the speech but not change it. The speaker checks the spelling.

### Opening
- Never start on black. The first frame is the cover in the feed.

### Sound
- `pipeline/sound.py` writes the score around `turn`, a low hit at 0 s, a breath before the turn and a shimmer on it. `trend` and `consumer` bring their own small sounds.
- The music sits about 9 dB under the voice, higher than in the other styles. If words get lost, lower `music_db`.
- Finished mix about -14 LUFS, peaks under -1 dB.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).

## Workflow
1. Find the turning word in the speech, then the lines before and after it. Joined lines must still say what the speaker meant.
2. Get word times with `python pipeline/words.py video.mp4 model-folder 39 48`, or any tool you trust.
3. Copy `config.example.json` to a private folder outside this repository. Every `at` is a **source second**. A shot must start on `turn`.
4. `python pipeline/run.py private/config.json --plan-only`, read the warnings, then `--stills 0,2.8,5.7,9`.
5. Show the storyboard, wait for approval, then run without options.
6. Ask about word timing, music level and face colour.

## Setup
Run from this folder. It can be copied as one directory. Needs Python 3.10+, Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt
npm install -g playwright && npx playwright install chromium
./get_fonts.sh
```

## Tested scope
Version 1, approved by the user in December 2026 from one 10-second test: a Burmese talking head, 464x848 at 30 fps, three speaker shots and three scenes. The pipeline here was rebuilt from that test, and its picture matched it frame for frame. Not yet tested on longer stories or with original camera files.

## Quality checklist
- [ ] One clear turn, light and music break exactly on its word
- [ ] First frame is not black and shows a face or a strong scene
- [ ] Layers move, near faster than far, no gaps at the edges
- [ ] Skin believable in both lights
- [ ] Every title on its words, spelling checked
- [ ] Voice clear over the full score on a phone speaker
