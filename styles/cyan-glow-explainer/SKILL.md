---
name: cyan-glow-explainer
description: Edit vertical talking-head explainer shorts in the Cyan Glow Explainer style - snap jump cuts with hard punch-ins, cyan glowing English keywords with Burmese pills, blue and white 3D motion-graphic b-roll, all locked to the spoken word.
---

# Cyan Glow Explainer

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** a fast talking head with no pauses that snaps between wide and close. One cyan glowing keyword at a time and blue-and-white 3D graphics appear exactly on the word being said.

Use for talking-head explainers and sales shorts (Reels / TikTok / Shorts), 30-55 s. Typical speech is Burmese with English product or app terms, explaining how something works or what to check before buying.
Talk to the user in their language (Burmese if they write Burmese).

**Not the same as:**
- [Gold Glow Talking Head](../gold-glow-talking-head.md): gold keywords, smooth eased zooms, filmed b-roll, highlight cards.
- [Orange Shine Talking Head](../orange-shine-talking-head/SKILL.md): orange shine keywords, breathing zoom, burns, music, no jump cuts.

This style is the fast one:
- every pause is cut, and the framing switches hard between 100% and 115%;
- one cyan keyword at a time;
- blue and white 3D graphics;
- original v1 was voice only. For new edits, place one soft digital tick on the first cyan keyword and duck a sparse original instrumental under the voice. `pipeline/sound.py` synthesises and mixes both. A render with `music` or `sfx` switched off is an intermediate.
- a typewriter ending and a corner logo.

## The 7 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Snap Jump Cut** | Every pause removed. The framing switches hard between 100% and 115% on every cut, with no ease. |
| 2 | **Zoom-Blur Switch** | One quick radial zoom blur (about 0.25 s) at the main topic change, only once per video. |
| 3 | **Cyan Glow Keywords** | One English keyword at a time in big cyan glowing letters at chest height, with a Burmese pill or a white lead-in. |
| 4 | **Blue 3D Motion B-roll** | Full-screen blue and white 3D motion graphics: tilted cards, phone screens, smooth graphs, animated text. |
| 5 | **Word Lock Sync** | Keywords, pills and every graphic beat land on the exact spoken word. |
| 6 | **Typewriter Glow Ending** | The store or channel name types itself out in the same cyan glow, followed by a short Burmese CTA pill. |
| 7 | **Corner Logo** | The logo stays top-right for the whole video. |

## User feedback, and the rule it became
These came from the user. They win over anything else in this guide.

| What the user asked for | Final rule |
|---|---|
| Sent their own finished edit: "edit always this way" | This whole style. Pacing, keyword look, pills, ending and logo come from that edit. |
| "B-roll as 3D motion graphics, blue and white theme, smooth graphs, text animation" | Blue 3D Motion B-roll, drawn in HTML/CSS. Never stock footage. |
| "Subtitles are late, match them to the speech" | Word Lock Sync. SRT times are ignored; only its text is used. |
| "Make the motion land exactly on the speech too" | Every scene start and every beat inside a scene (marks) is anchored to its spoken word. |
| "Long time?" / "quickly" (asked many times) | Speed over polish. Send a 1080x1920 preview first, then the 4K. |

Replaced along the way, do not bring back:
- "no b-roll" (from the reference edit);
- captions timed from SRT lines;
- the assumed Premiere Pro workflow (the real pipeline is FFmpeg + headless Chrome + OpenCV).

## Tested scope
Version 1. Used on six finished vertical Burmese talking-head explainers, 30 to 54 s each, from 4K 9:16 sources at 30 and 60 fps.

The code in this folder was rebuilt from those edits as one pipeline and test-rendered on one of them at preview size. Its whisper path was not run in that test; the waveform fallback was.

Not tested on horizontal video, long lessons or other languages.

## Output spec
- 9:16, 2160x3840, 60 fps, H.264 + AAC 48 kHz 320 kbps. A 30 fps source is fine: graphics move at 60 fps, the person stays at 30.
- Voice high-pass 80 Hz, about -16 LUFS, peaks under -1.5 dBTP, with the ducked instrumental and the tick underneath.
- HDR phone footage (HLG / PQ) is converted to SDR.
- Keep the whole script; only pauses are cut.
- Keep the source's warm grade and natural skin. Do not regrade.

## The parts in detail

### 1. Snap Jump Cut
- Cut every pause (ffmpeg silencedetect, -35 dB, 0.2 s), keeping 0.06 s of speech each side.
  - No breaths between sentences.
  - No clipped words.
- Change the framing on every cut and every new keyword or scene: 100%, 115%, 100%... Hard switch, at least 0.9 s apart.
- The punch-in is centred at 50% across, 40% down.

### 2. Zoom-Blur Switch
- One radial zoom blur, 0.25 s, where the video turns from "what" to "how" (for example "how do you check it?").
- It averages 8 copies scaled up to 135%, strongest in the middle.
- Plain hard cuts everywhere else.

### 3. Cyan Glow Keywords
Not subtitles. Show one English keyword or product term at a time, as it is spoken (for example `Gift Card`, `Region`, `Payment`, `Settings`, `Balance`).

- **Keyword:** Poppins Black.
  - Fill: gradient `#8FEAFF` to `#22D3FF`.
  - Glow: wide `#00C8FF` plus tight `#00B4FF`, with a soft dark shadow.
  - Size: single words up to 70% of the width, multi-word terms up to 88%.
  - Position: centre at y 2700 of 3840 (chest height).
- **Pill:** the Burmese words around the keyword, in white Noto Sans Myanmar Bold on a rounded `#1EC8E8` pill, under the right side of the keyword.
  - It pops in with overshoot when its own words are spoken (`pill_at`).
- **Lead-in:** a Burmese phrase said before the keyword, in small white text above the keyword's left side.
- **Pill-only caption:** a Burmese phrase with no English term, shown larger and centred.
- **Motion:**
  - Single words pop from blur to sharp (0.28 s, scale 0.88 to 1.0).
  - Multi-word terms type in letter by letter (0.42 s).
- **Timing on screen:**
  - Each caption holds until the next one, at most 2.5 s.
  - Leave gaps with no text.
  - Captions hide while b-roll is on screen.
- **Burmese text:** Unicode only, never Zawgyi. Break lines only at phrase ends.

### 4. Blue 3D Motion B-roll
- **Count and length:** 2-7 scenes per video, 1.5-6 s each, with a 0.15 s crossfade in and out.
- **Background:**
  - blue radial gradient `#1E5BFF` to `#0A1A3F`;
  - slowly scrolling perspective grid;
  - drifting light dots.
- **Objects:**
  - white rounded cards tilted in 3D that float and sway;
  - blue icons;
  - cyan check badges that pop;
  - a glossy blue card with a shine sweep;
  - a 3D phone that walks through app screens with tap ripples.
- Never show real balances, prices, codes or personal data. Use `$ XX.XX`, `XXXX · XXXX · XXXX`, "Your Name", and sizes rather than prices.

| Scene | Use when the speaker... | `marks` |
|---|---|---|
| `compare` | contrasts two things (A ≠ B), with a verdict pill | card B in, sign in |
| `tiles` | lists uses; each tile pops in with a check | one per tile |
| `rows_card` | gives an example: rows slide in, one lights up, a card flips in | row highlight, card in |
| `phone_steps` | explains where to tap: screens slide in step by step, the tapped row glows | one per screen after the first |
| `checklist` | says what to check; each item ticks on its word | one per item |
| `bars` | talks about amounts, storage or limits: smooth growing bars | one per bar |

To add a scene, write a function in `SC` in `pipeline/overlay.html` with the same helpers (`bg`, `card3d`, `badge`, `chipLine`, `glowText`).

### 5. Word Lock Sync
- Every caption, pill, scene start and mark is anchored to a spoken word in the config, never to a time typed by hand.
- SRT times are never trusted: they lagged the speech by up to 1.5 s.
- English keywords are timed with faster-whisper large-v3 word timestamps (language `my`).
- Burmese words, and whole clips that whisper cannot read, are timed by `edit/align.py` from syllable peaks and pauses.
- When the waveform was used, tell the user that mid-sentence keywords may be 0.2-0.3 s off, and ask for the second of any word that is early or late.

### 6. Typewriter Glow Ending
- **Name:** in the last 2-3 s, the store or channel name types out over 0.9 s in the keyword style. It splits over two lines if long.
- **CTA pill:** the spoken closing line pops in 1 s later.
- Use only the name and buying instruction the user gives.

### 7. Corner Logo
- A transparent PNG, top-right, 25% of the width, 3% margin, on the whole video including over b-roll.
- If there is no logo file, ask for one. A logo cut from an earlier edit is only a stopgap.

## Workflow
1. **Collect inputs:**
   - the raw video;
   - its text (an SRT or a pasted script; the times are ignored);
   - the logo PNG;
   - the name for the ending.
2. **Pick keywords:** the English terms in the speech, each with the Burmese words before it (`lead`) and after it (`pill`).
3. **Plan b-roll:** 2-7 scenes for the ideas that are easier to see than hear.
4. **Write the config:** copy `config.example.json` to `config.json`. Anchor everything to words. Use `after_line` when a word is said more than once.
5. **Check timing:** run `python pipeline/timeline.py my/config.json` and read the printed times.
6. **Check stills:** run `python pipeline/run.py my/config.json --stills 2,10,20` and look at the keyword and b-roll stills.
7. **Preview:** run `python pipeline/run.py my/config.json --preview` (1080x1920, about 6-7 min for 30 s on 4 CPU cores) and send it.
8. **Final render:** run the same command without `--preview` for the 4K.
9. **Follow up:** ask for any word that is early or late, with the second.

Pipeline:

| Step | File | Result |
|---|---|---|
| 1 | `pipeline/words.py` | Word Lock Sync: whisper word times + `edit/align.py` |
| 2 | `pipeline/jumpcut.py` | Snap Jump Cut: pauses found and cut, source-to-output time map |
| 3 | `pipeline/timeline.py` | Frame-accurate plan: captions, scenes and marks, framing, zoom blur, ending |
| 4 | `pipeline/overlay.html` + `render.js` | Headless Chrome draws keywords and ending (PNG) and b-roll (JPG) frame by frame |
| 5 | `pipeline/compose.py` | Cut picture and voice, `pipeline/sound.py` music and tick, punch-ins, zoom blur, b-roll, keywords, logo, -16 LUFS, encode |

## Setup
Run from this folder. It is self-contained, so it can be copied as one directory. It also needs Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt                                 # numpy, opencv, faster-whisper (optional)
npm install -g playwright && npx playwright install chromium    # headless Chrome for the graphics
./get_fonts.sh                                                  # Poppins + Noto Sans Myanmar into fonts/
```
Without faster-whisper, set `"whisper": {"enabled": false}`. Everything is then timed from the waveform.

Helper code in `edit/`:
- `edit/common.py`: config, paths, syllable counts.
- `edit/align.py`: waveform timing.
- `edit/plan.py`: the `word` / `line` / `t` anchors.

## Quality checklist
- [ ] No pauses, no clipped words; framing alternates 100% / 115% with hard switches
- [ ] Exactly one zoom blur, at the topic change
- [ ] One keyword at a time on its spoken word; pills pop on their own words
- [ ] Burmese renders correctly (no boxes, no clipped marks)
- [ ] B-roll is blue and white only, each beat on its word, no real balances, codes or prices
- [ ] Correct name in the ending, CTA pill present
- [ ] Logo top-right throughout
- [ ] 2160x3840, 60 fps, about -16 LUFS

- Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).
