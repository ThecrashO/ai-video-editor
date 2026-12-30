---
name: sticky-note-lesson
description: Edit vertical talking-head lessons in the Sticky Note Lesson style - speaker on top, a flat animated drawing below that acts out each idea, and Burmese key words on yellow, pink and white sticky notes, all locked to the spoken word.
---

# Sticky Note Lesson

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** you talk on top, a flat drawing explains below, and the key words land on sticky notes as you say them.

Use for lessons and explainers (Reels / TikTok / Shorts) that teach one idea at a time, usually Burmese with English terms, watched on a phone. Talk to the user in their language.

**Not the same as** [Gold Glow](../gold-glow-talking-head.md), [Orange Shine](../orange-shine-talking-head/SKILL.md) or [Cyan Glow](../cyan-glow-explainer/SKILL.md): those put glowing words over a full-screen speaker. This one is bright paper, no glow, and the drawing stays under the speaker the whole time.

## The 6 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Split Lesson Frame** | Speaker above y 1200 of 1920, cream paper panel with a white edge below. |
| 2 | **Sticky Note Captions** | Key word on a tilted note, the rest of the phrase on a white strip under it. |
| 3 | **Flat Story Drawings** | People and objects in flat shapes acting out the sentence. A new scene for each idea. |
| 4 | **Word Lock** | Scene changes, notes, crosses and coins land on the spoken word. |
| 5 | **Paper Climb** | For the takeaway, the paper panel climbs over the face and fills the screen. |
| 6 | **Pop Sound** | Soft original marimba-like music, with a small sound on each key beat. |

## The parts in detail

### Frame
- 1080x1920, 30 fps, H.264 + AAC. The speaker is scaled to the full width and moved up 385 px (`face.shift_up`) so the chin stays above the notes. Never cover the mouth. Check this for every speaker and change `shift_up` when the framing differs.
- Slow breathing zoom, 100% to 104.5% and back over 7.8 s. No hard punch-ins.
- Keep natural skin. No grade.

### Sticky notes
- **Yellow `#FFD23F`:** the good idea, the thing to do. **Pink `#FF9CC0`:** the thing to avoid. **White:** the rest of the phrase. Keep this meaning in every video.
- Key note 84 px, tilted -2 degrees, y 1062. White note 62 px, level, y 1192. Text `#22304F`. Noto Sans Myanmar Bold with Poppins ExtraBold for Latin.
- Never strike a line through a note: it hides Burmese vowels, and it reverses the meaning of a negative phrase. Put the red cross in the drawing.
- Each note pops in over 0.26 s on its own word. Do not show the answer before it is said: swap the white note instead.
- Captions may shorten the speech but not change it. The speaker checks every word. Unicode only, never Zawgyi.

### Drawings
- Flat shapes, no outlines, no gradients. Palette: ink `#22304F`, cream `#FFF4DC`, yellow `#FFD23F`, pink `#FF6FA3`, teal `#2BB3A3`, sky `#BFE6E8`, coral `#FF5A4E`.
- One clear action per scene, with small idle movement (a nod, a wave). The same character can return changed, for example from bored viewer to maker.
- Draw original characters. Never copy another creator's characters or a known one.

| Scene | Use when the speaker... | `marks` |
|---|---|---|
| `trend` | says something is growing or popular | the arrow climbs |
| `consumer` | describes only watching or scrolling, the thing to stop | the red cross |
| `creator` | talks about making content and earning | coins pop |
| `pattern` | contrasts copying with using a pattern your own way (full screen) | copy, pattern, tick |

Most new lessons need new scenes. Draw them in `A` in `pipeline/overlay.html` with the parts in `pipeline/art.js` (`head`, `torso`, `arm`, `phone`, `coin`, `card`...), and add the name to `SCENES` in `pipeline/plan.py`. Show new scenes on the storyboard first. New scenes in this look do not need a new Style approval.

### Sound
- Music and effects are synthesised by `pipeline/sound.py`: F, C, Dm, Bb at 108 BPM, ducked, about 16 dB under the voice.
- `pop` on a key note, `soft_pop` on a new scene, `cross` on a red cross, `coin` on earning, `whoosh` on the Paper Climb, `tick_pop` on the tick. No more than one sound per beat.
- Finished mix about -14 LUFS, peaks under -1 dB.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).

## Workflow
1. Choose the kept speech. Cut only in quiet gaps, and hide a join between two parts of the video under a full-screen scene.
2. Get word times: `python pipeline/words.py video.mp4 model-folder 35 50`, or from any tool you trust. Speech recognition spells Burmese roughly, so correct the captions by hand.
3. Copy `config.example.json` to a private folder outside this repository. **Every time in it is a source second**, the moment the word is spoken.
4. `python pipeline/run.py private/config.json --plan-only`, then `--stills 0.7,3.1,9.8`. Look at the chin, the notes and each drawing.
5. Show the storyboard, wait for approval, then run without options.
6. Ask the speaker for any word that is early, late or wrong, with its second.

## Setup
Run from this folder. It can be copied as one directory. Needs Python 3.10+, Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt
npm install -g playwright && npx playwright install chromium
./get_fonts.sh
```

## Tested scope
Version 1, approved by the user in December 2026 from one 10-second test: a Burmese talking head, 464x848 at 30 fps. The pipeline here was rebuilt from that test and compared with it. Not yet tested on a full-length lesson, horizontal video or several speakers.

## Quality checklist
- [ ] Mouth and chin clear of the notes in every scene
- [ ] Yellow means do, pink means avoid
- [ ] Every note, cross and coin on its spoken word, none early
- [ ] Burmese stacks correctly, spelling checked by the speaker
- [ ] No two scenes visible at once, no edge line on the full-screen scene
- [ ] Music under the voice, one sound per beat, clean ending
