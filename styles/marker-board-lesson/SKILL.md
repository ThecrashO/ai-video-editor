---
name: marker-board-lesson
description: Edit vertical talking-head lessons in the Marker Board Lesson style - the speaker shrinks into a hand-drawn frame on a whiteboard, and a marker writes and draws each idea as it is spoken, in green, red and blue with meaning, over soft piano and a felt-tip sound.
---

# Marker Board Lesson

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** the speaker becomes part of a whiteboard drawing, and a marker draws each idea as it is said.

Use to explain one structure: a choice, a comparison, a cause and effect, or 2-4 steps. Best with calm, continuous speech. Talk to the user in their language.

**Not the same as** [Sticky Note Lesson](../sticky-note-lesson/SKILL.md), which acts out each sentence in a new coloured scene. Here one drawing grows and stays, so the viewer sees the whole idea at the end. [Yellow Punch Reel](../yellow-punch-reel/SKILL.md) is for reaching new viewers.

## The 6 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Wall Writing** | Full-screen speaker while the marker writes the topic on the wall beside them. |
| 2 | **Shrink to Board** | In 0.4 s the picture shrinks into a hand-drawn frame and the whiteboard opens. |
| 3 | **Living Drawing** | A marker writes and draws every mark, stroke by stroke, on the spoken word. |
| 4 | **Colour Meaning** | Green is gain, red is take care, blue is the main point, ink is everything else. |
| 5 | **Speaker in the Picture** | Arrows start from the speaker's frame: they are the one who chooses. |
| 6 | **Open Question** | The finished board holds for about a second, often with a circled "?". |

## Planning the drawing
- Plan the **finished board first**, then the order. It must make sense as a still picture.
- One structure per board: fork, two columns, steps, or loop. At most two sides or four steps.
- Draw the thing that is said, when it is said. Never write the answer early.
- Do not add claims the speaker did not make. Short labels may tidy the grammar, and the speaker checks them.

## The parts in detail

### Frame
- 1080x1920, 30 fps. The speaker's frame is 504x602 at x 290, y 1190. Keep y 60-1150 for the drawing.
- `face_crop` is `[x, y, width]` in source pixels, chosen so the whole face and chin show.
- Use continuous speech so lips stay in sync. Cut only where the board opens or in quiet gaps.
- After the speech the last frame is held like a photo.

### Marks
- `text` (Kalam Bold with Padauk Bold for Burmese), `line`, `arrow`, `ring`, `box`, and icons: `megaphone`, `crowd`, `shield`, `crack`, `coin`, `question`, `person`, `bulb`, `tick`, `cross`. Each takes `color` and `scale`.
- Title about 108 px, labels 98 px, small notes 66 px or more. `"on": "video"` writes over the full-screen speaker with a white halo.
- Leave 25 px under Burmese before an underline: vowels hang below the line.
- Two texts should not be written at the same time. The planner warns about this.
- New icons go in `ICONS` in `pipeline/marker.js` and `pipeline/plan.py`, drawn with a few simple strokes. Show them on the storyboard first. New icons in this look do not need a new Style approval.

### Sound
- `pipeline/sound.py` synthesises soft piano (C, Am, F, G at 88 BPM) and a felt-tip sound for each stroke. `tap` adds one knock on the last mark.
- The marker sound stays well under the voice. If the user finds it busy, lower `marker_db`.
- Finished mix about -14.5 LUFS, peaks under -1 dB.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).

## Workflow
1. Pick one idea with a clear structure. Get word times with `python pipeline/words.py video.mp4 model-folder 92 107`, or any tool you trust.
2. Sketch the finished board, then give every mark the source second of its word.
3. Copy `config.example.json` to a private folder outside this repository. Every `at` is a **source second**, and `delay` shifts a mark.
4. `python pipeline/run.py private/config.json --plan-only`, read the warnings, then `--stills 1.3,5.4,9.8`. Check that nothing touches.
5. Show the storyboard, wait for approval, then run without options.
6. Ask for any word that is early, late, misspelled or too small, with its second.

## Setup
Run from this folder. It can be copied as one directory. Needs Python 3.10+, Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt
npm install -g playwright && npx playwright install chromium
./get_fonts.sh
```

## Tested scope
Version 1, approved by the user in December 2026 from one 10-second test: a Burmese talking head, 464x848 at 30 fps, with a two-way choice. The pipeline here was rebuilt from that test and compared with it. Not yet tested on several boards in one video or on longer lessons. The icons `person`, `bulb`, `tick` and `cross` were checked as stills only.

## Quality checklist
- [ ] The finished board makes sense with the sound off
- [ ] Every mark on its word, no answer shown early
- [ ] Green, red and blue used with their meaning
- [ ] No text touching another mark, small text readable on a phone
- [ ] Whole face in the frame, lips in sync
- [ ] Marker sound and piano clear but under the voice
