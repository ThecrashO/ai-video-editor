---
name: chat-pop-story
description: Edit vertical talking-head stories in the Chat Pop Story style - what the speaker quotes appears as chat messages under their face, with typing dots, replies, a swipe to the next person, original message sounds and a soft lo-fi bed.
---

# Chat Pop Story

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**In one line:** when the speaker tells what a customer said and what they answered, it happens as a chat under their face.

Use for customer questions, sales situations, objections, do and don't replies, and how to ask an AI. The speech needs two sides: someone asks, someone answers. Talk to the user in their language.

**Not the same as** [Sticky Note Lesson](../sticky-note-lesson/SKILL.md) (scenes with drawings), [Marker Board Lesson](../marker-board-lesson/SKILL.md) (one growing drawing) or [Yellow Punch Reel](../yellow-punch-reel/SKILL.md) (fast result-first reel).

## The 6 parts
| # | Part | What the viewer sees |
|---|---|---|
| 1 | **Full Face** | The speaker fills the screen, with a very slow zoom. |
| 2 | **Night Shade** | The lower part fades to deep violet so messages read over any clothes. |
| 3 | **Typing Dots** | Three dots bounce just before each message, so people wait for it. |
| 4 | **Message Pop** | White from the other person, violet from the speaker, each on its spoken words. |
| 5 | **Swipe** | The chat slides away and the next person's chat slides in. |
| 6 | **Small Reactions** | One heart, or "Seen", where it adds meaning. |

## Honesty rules
- The chat **illustrates what the speaker says**. Never present it as a real screenshot, a real order or a real review.
- Use general names such as "Client ၁" and the drawn avatars. No real customer names, photos, numbers or messages unless the user has the person's permission.
- Do not copy the logo, layout, colours or sounds of a real messaging app.
- A message may shorten the speech but not change it. The speaker checks every message.

## The parts in detail

### Picture
- 1080x1920, 30 fps. The speaker is moved up 400 px (`face.shift_up`) so the mouth stays above the shade. Check this for every speaker.
- Prefer one continuous take. Lips must stay in sync.
- Hands near the mouth cover the face and the chat. When recording for this style, keep hands below the chest.

### Messages
- Poppins ExtraBold and Noto Sans Myanmar Bold, 72 px. Long messages shrink to 54 px at most, then the render stops and asks for a split.
- One line per message, 2-5 words. At most 3 messages per chat. Mark one key phrase with `**` : violet on white, yellow on violet.
- `at` is the first word of the message. `typing` starts 0.3-0.6 s earlier.
- Each message stays at least 0.8 s before the chat changes. The planner warns about this.
- Avatars: `hair` short or long, `mood` smile, big or flat, `top` and `bg` colours. Give each person their own.

### Sound
- `pipeline/sound.py` synthesises lo-fi (Fmaj9, Em7, Dm7, G7 at 84 BPM) and its own received, sent, heart and swipe sounds.
- Finished mix about -14 LUFS, peaks under -1 dB.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../../skills/ai-video-editor/references/audio.md).

## Workflow
1. Find where the speaker quotes both sides. Get word times with `python pipeline/words.py video.mp4 model-folder 243 256`, or any tool you trust.
2. Write the messages from the speech.
3. Copy `config.example.json` to a private folder outside this repository. Every time is a **source second**.
4. `python pipeline/run.py private/config.json --plan-only`, read the warnings, then `--stills 2,4.2,9.9`.
5. Show the storyboard, wait for approval, then run without options.
6. Ask for any message that is early, late or misspelled, with its second.

## Setup
Run from this folder. It can be copied as one directory. Needs Python 3.10+, Node.js, FFmpeg and ffprobe.
```bash
pip install -r requirements.txt
npm install -g playwright && npx playwright install chromium
./get_fonts.sh
```

## Tested scope
Version 1, approved by the user in December 2026 from one 10-second test: a Burmese talking head, 464x848 at 30 fps, one continuous take with two chats. The pipeline here was rebuilt from that test and compared with it. Not yet tested on longer stories or more than two chats.

## Quality checklist
- [ ] Every message is something the speaker says, spelling checked
- [ ] Each message on its words, none early
- [ ] Mouth above the shade, lips in sync
- [ ] No real person or app copied
- [ ] Every message readable before the chat changes
- [ ] Message sounds clear but under the voice
