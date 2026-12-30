---
name: orange-shine-talking-head
description: Edit vertical talking-head shorts in the Orange Shine Talking Head style - orange keywords that shine in on the spoken word, slow breathing zoom with eased punch-ins, 3D icon b-roll, orange burn transitions, teal-orange grade, ducked music and a Follow button that is clicked on cue.
---

# Orange Shine Talking Head

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** a person talking to camera in a dark teal-orange grade, while white words blur in and one glowing orange keyword per thought shines across exactly as it is spoken.

Use for talking-head shorts (Reels / TikTok / Shorts), 20-60 s, usually tips or teaching.
Talk to the user in their language (Burmese if they write Burmese).

**Not the same as [Gold Glow Talking Head](../gold-glow-talking-head.md):** that style has gold keywords with a yellow pill, filmed b-roll, highlight cards and a corner logo. This one has orange shine keywords, 3D drawn b-roll, burn transitions and music, and no logo.

## The 8 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Orange Shine Keywords** | White lead line, big italic orange keyword that wipes in with a glow, white tail line, small orange dot at the end |
| 2 | **Word Lock** | Every word appears when it is spoken, never before |
| 3 | **Breathing Zoom** | Very slow in-and-out drift, with soft eased punch-ins on the key words |
| 4 | **3D Icon B-roll** | Full-screen 3D icons on a dark grid that act out what is being said |
| 5 | **Orange Burn** | A short orange flash when the topic turns |
| 6 | **Teal Orange Grade** | Teal shadows, warm highlights, vignette |
| 7 | **Ducked Music Bed** | Quiet original music that drops under the voice |
| 8 | **Follow Click** | A 3D Follow button that a cursor clicks as "Follow" is said |

## User feedback, and the rule it became
These came from the user. They win over anything else in this guide.

| What the user asked for | Final rule |
|---|---|
| Kinetic typography, cinematic grade, orange glowing keywords, dynamic zooms, visual hooks, purposeful transitions; no unnecessary effects, no generic editing | This whole style. Every effect must be tied to something being said. |
| Sent a reference video for the text shine, then approved the preview | Small white line on top, italic orange keyword below, left-to-right shine and glow, orange dot at the end |
| "Add 3D motion graphic b-roll" | B-roll is drawn 3D icons, not stock or AI-generated footage |
| "The text is far too fast, make it match the speech exactly" (said three times) | Word Lock on every word, longer cards, slower animation, **every orange keyword on screen at least 0.8 s** |
| "Add background music that suits the video" | Ducked Music Bed on every video |
| "Make the zoom in and zoom out smooth" | Breathing Zoom only: no hard punch-ins, no scale jump between sections |

Replaced along the way, do not bring back: yellow word-by-word captions with a black outline, hard punch-in zooms, sections that jump between 100% and 110%, taking timing from the SRT, speech recognition for Burmese.

## Tested scope
Version 1. Used on seven finished vertical Burmese talking-head videos, 37 to 50 s each. Not tested on horizontal video, long lessons or other languages.

## Output spec
9:16, 1080x1920, H.264 + AAC. Frame rate follows the source (24, 25 or 30). The take is used as recorded: this style made **no jump cuts**, and has **no logo**.

## The parts in detail

### 1. Orange Shine Keywords
- One keyword per card, one idea per card. Choose the word that carries the meaning: the claim, the problem, the action. Not filler.
- Lead line: off-white `#F4F1EA`, 60 px (76 px when the card has no keyword). Keyword: 80-118 px depending on length, skewed -10 degrees, gradient `#FFC27A` to `#FF8A1F` to `#FF5A0A`, soft orange glow. Tail line: 56 px white.
- Captions start at 50% of the frame height (chest), never over the mouth.
- White words blur in over 320 ms each. The keyword wipes in over up to 700 ms, starting on the spoken word, and the glow peaks as the wipe ends. The card blurs out over 8 frames.
- Fonts: Noto Sans Myanmar Black for Burmese, Montserrat Black for Latin. Unicode text only, never Zawgyi.

### 2. Word Lock
- A card appears 0.08 s before its first word and stays until the next card starts.
- Cards under 1.4 s without a keyword merge into the next card.
- **Why text felt too fast:** the keyword was the last word of its card, so it was gone about 0.2 s after it appeared. The planner now pulls the next words in as a white tail line, so the keyword stays at least 0.8 s.
- Use the SRT for its text only. Its times were 0.2-0.7 s late in one video and 2-3 s off in another.
- Times come from forced alignment of the known text to the audio. Where a recording has speech that is not in the transcript, alignment drifts: tell the user, ask for the missing line, or pin that line with `align.line_spans`.

### 3. Breathing Zoom
- Base: 100% to 106% and back on a 12 s cycle, always moving, never jumping.
- Opening hook: starts at 122% and glides out over 1.4 s.
- Punch-in: +10%, ease-in-out, 0.8 s in (starting 0.25 s before the word), 1 s out. About 4-8 per video, only on key words.
- Zoom centre is the face (50% across, 25% down).

### 4. 3D Icon B-roll
- About 4-8 cutaways per video, usually 1-4 s, each on the exact words it illustrates. Captions stay on top.
- Dark teal backdrop, moving orange floor grid, drifting dust, one slowly turning 3D object, small spaced title at the top.
- Zoom-blur in and out over 9 frames. Items in a spoken list run back to back with no gap.
- Do not cover a punch-in: that beat belongs to the face. The planner warns when this happens.
- Reuse a scene with a new `label` before drawing a new one. Draw a new scene in `src/broll/` with the parts in `kit.tsx` and add it to `src/scenes.tsx`.

| Topic | Scenes |
|---|---|
| Truth and checking | `check` `warning` `ghost` `magnifier` `bulb` |
| Business | `checklist` `chat` `content` `chart` `team` `select` `tools` `target` `shop` |
| Talking with AI | `explain` `askback` `questions` `answermachine` `partner` |
| People and process | `onboard` `briefA` `briefB` `workflow` |
| Making content | `typing` `voice` `organize` `script` |

### 5. Orange Burn
- 14 frames, orange radial flash. Only 3 or 4 per video, only where the topic turns: hook to body, problem to solution, body to outro.

### 6. Teal Orange Grade
- Contrast +12%, saturation -12%, slightly warm, teal in the shadows, oval vignette. The same on every video.

### 7. Ducked Music Bed
- Use the original synthesized pad at 84 BPM with a riser and low hit on each Orange Burn. With no burn, use one quiet opening accent. Do not double existing effects.
- Set at -17 dB before ducking, so it sits about 20 dB under the voice. Fades in over 1.5 s and out over 2 s.
- Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md). When using a custom bed, include the timed effect in the prepared track. A music-off render is an intermediate only.

### 8. Follow Click
- Sits at 74% of the height, below the captions, with the face still visible.
- The button pops in 1 s before the click, a shine crosses it, the cursor clicks, and it turns into "FOLLOWING".
- The click lands on the spoken word "Follow". If the script never says it, click as the speaker says their name, or just after.

## Workflow
1. Get the video and its text (an SRT or a pasted script). Do not run speech recognition on Burmese: it was slow and wrong.
2. Write `config.json` from `config.example.json`. Mark up the lines: `[keyword]`, `[!keyword with punch-in]`, `|` to force a new card.
3. `python -m pipeline my/config.json --plan-only`, read the timing and fix every WARNING. To give a too-short keyword more time, move the brackets to an earlier word or add no keyword to the next card.
4. `python -m pipeline my/config.json --stills 1,8,20` at a keyword, a b-roll, a burn and the Follow click. Look at them.
5. Tell the user how long the render will take, then run `python -m pipeline my/config.json`. It took about 12-20 min per video on 4 CPU cores.
6. Send the video. Ask for any word that is early or late, with the second.

## Setup
Run from this folder. It is self-contained, so it can be copied as one directory. It also needs Node.js, FFmpeg and ffprobe.
```bash
npm install                             # Remotion and the fonts
pip install -r requirements.txt
pip install -r requirements-align.txt   # exact word timing, Python 3.10-3.12, ~1.2 GB model on first run
```
Without the alignment packages, set `"align": {"method": "waveform"}`. It uses `edit/align.py` and can be 0.1-0.2 s off.

Optional config keys: `fps` (24, 25 or 30), `concurrency` (render tabs, default 4), `fonts.burmese` and `fonts.latin` (your own .woff2 files).

Helper code in `edit/`: `edit/common.py` (config, paths, syllable counts), `edit/align.py` (waveform timing), `edit/plan.py` (the `word` / `line` / `t` anchors).

Licences to check before commercial use: the MMS_FA alignment model and Remotion both have their own terms.

## Quality checklist
- [ ] Every word appears on the voice, none early
- [ ] Every orange keyword stays at least 0.8 s
- [ ] Zooms glide, nothing jumps
- [ ] Each b-roll matches the words under it and hides no punch-in
- [ ] 3 or 4 burns at most, on topic turns
- [ ] Burmese stacks correctly, no clipped marks or boxes
- [ ] Verify any selected SFX at the intended moment and ducked BGM under the voice
- [ ] Follow is clicked on the spoken word
