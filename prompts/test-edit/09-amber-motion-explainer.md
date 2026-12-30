# TEST-EDIT · Amber Motion Explainer · v1

**Draft / untested — not an approved Style.** This is an original, reusable direction for Burmese or English talking-head explainers inspired by a reference's general visual language. No reference frames, dialogue, logos, edit sequence, or music are bundled. Start with [the storyboard gate](../storyboard.md) and [review](../review.md).

```text
TEST-EDIT 09-amber-motion-explainer v1

STYLE AND STORYBOARD — On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with SFX and BGM. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with SFX and BGM. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

PURPOSE
Make the speaker's ideas feel like a premium animated explainer. Alternate natural talking-head footage with purpose-built full-screen motion graphics on near-black, with luminous amber line art and concise text. Retain the original voice and meaning; never merely replay the reference edit or use its artwork. Do not reuse its music. If the supplied video is a finished reference with baked-in labels, use it as visual guidance only; request clean talking-head footage for the actual preview, or ask permission for an original synthetic demonstration.

STORY AND PACING
Choose a complete thought from the actual footage. Time cuts to clause boundaries and the start of a meaningful concept. Keep narration continuous under scene changes (L-cut). Let motion graphics build progressively over 2–6 s; do not cut at a fixed interval or add graphics to every sentence. Keep necessary context and natural pauses.

10-second storyboard (output times; choose source moments after inspection):
00–02s  Speaker in warm, natural framing. Caption already readable on the first spoken phrase. Optional large outlined concept word high in frame.
02–05s  Cut to a black scene with a relevant icon relationship. Draw in the connector, then light the relevant participant/object exactly when named; keep the caption track running.
05–08s  Animate a fresh, meaning-driven process/path OR a value/progress/dial graphic; reveal a warning in restrained red only if the transcript actually warrants it. Use matched gold accents between scenes.
08–10s  Return to speaker for the conclusion. If useful, add small matched comparison tags or an outlined takeaway near the top. End on a completed phrase, not an arbitrary cut.

PICTURE AND COMPOSITION
- Native aspect ratio unless requested otherwise (3:4 and 9:16 both supported in the design); 720×960 or 1080×1440 for 3:4, 1080×1920 for 9:16. Preserve face, hands and headroom. Use 24 or 30 fps matching source where practical, progressive H.264 CRF 18–20 and AAC 48 kHz.
- A-roll: medium close-up, warm natural colors, gentle contrast and modest saturation. Face stays neutral; no global amber tint. Use a subtle 100–108% punch or slow push only when it helps; preserve framing across sentence joins.
- A-roll to graphic: decisive cut on the spoken idea, or a restrained 4–6-frame fade/sweep where useful. No random flashes or distracting shake; retain audio continuity.
- Graphics occupy roughly the middle 15–75% of frame height; caption safe zone below. Leave side margins of about 6–8%. Scale by width and adapt for crop/safe-area overlays.
- Background #050505, optional soft centered radial amber haze at 8–12% opacity; minimal vignette. Use warm amber #FFD126 / #F7B817, white #FFFDF7, muted gray #77777D, red #FF465E only for a true obstacle. Radiant line art: crisp 3–6 px at 720 wide, soft 8–16 px glow separate from core; never blur the readable text.
- Render motion graphics as original vector-like artwork using a shaping-aware browser/SVG or equivalent compositor; keep asset creation private. Templates below are optional grammar, not a fixed storyline:
  1. Relationship: two distinct minimalist line icons on small shadowed pedestals; dashed amber connector traces between them, endpoint pulses once, short labels arrive on relevant words.
  2. Process/path: line/steps, a simple icon traverses a smooth eased arc; dots reveal upcoming steps. Give an obstacle a red accent only where source supports it.
  3. Change/progress: rounded charcoal card with subtle border, large value or version, slim amber fill driven by a meaningful transition. Do not fabricate measured numbers; if illustrative, mark as an example.
  4. Timeline/radial dial: dark circular plate, sparse ticks, glowing amber arc and counter advanced in step with narrated milestones. Labels should reflect the source, not arbitrary ages/figures.
  5. Speaker overlay: occasional large hollow white headline at top, two small contrast tags at edges only when the speaker names both choices. Keep clear of eyes and subtitles.
- Use brief ease-out/ease-in motion (about 0.2–0.4 s on entries), stagger elements 2–4 frames and settle before the next spoken idea. Draw connector/arc progressively, ease fills and counters, use sparse emphasis glows. No continuous pulsing or meaningless charts.
- Keep graphics and subtitles in separate layers so subtitles remain stable over cuts.

CAPTIONS AND TYPOGRAPHY
- Use exactly the spoken Burmese/English wording. Unicode Noto Sans Myanmar or Padauk plus a compatible bold Latin sans with complex-script shaping. Never Zawgyi. Manually verify Burmese word clusters and alignment against the recording; do not split combining marks, add spaces inside words, or claim exact sync if audio could not be heard.
- Center compact one- or two-line phrases in a content-width rounded charcoal/black translucent caption panel. Use roughly 6–8% side margins, max width 90%, bottom padding 6–9% (raise for platform UI), soft border (#2B2B30), radius about 16–22 px at 720 wide. At 720 width start around 32–37 px font, line height 1.5; resize for aspect ratio and script length. Do not cover the face or important art.
- Stable phrase-level layout: unspoken text muted gray but readable; spoken text turns white; one semantically important word or short phrase turns amber on its onset. Keep past words readable until the cue changes; no repositioning as colors change, no per-character Burmese reveal. Use actual onset timing from speech (transcript is not enough). Use a fresh caption cue at natural thought boundaries.
- Graphic headline: bold simple white text with one amber line or word, top pill only for a relevant topic. Occasional hollow headline on A-roll (white 1.5–2 px outline at 720 px width), not a permanent upper title. Use clean, breathable layout.
- Inspect at phone size; fix wrapping, clipping, stacks/vowels, safe areas and contrast.

SOUND
Protect dialogue and room tone. Clean gently and level to intelligibility. Do not reuse or imitate the reference soundtrack. Prefer original instrumental music from the available audio generation tool: quiet minimal warm synth/piano pulse, no vocals or recognizable melody; duck it during speech. Original restrained shimmer/tick when the relationship draws or the gold emphasis lands, a soft movement cue for the process reveal, and small completion cue if meaningful. Begin around -21 dB music and -15 dB effect relative gains, adjust by ear; avoid loud cues over syllables and clipping. If source contains unverified baked music, ask for clean speech or approved separation, not a second music bed.
Every preview and final requires audible SFX + instrumental BGM. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Check both layers by ear and report the cue time and music source. If either is missing, mark the edit incomplete. If audio cannot be listened to in the current environment, make the limitation clear and seek a listening review.

DELIVERY AND REVIEW
Only after storyboard approval, render a private 10-second MP4 (09-amber-motion-explainer-v1-preview.mp4). Verify duration to within one output frame, decode and inspect caption timing, A-roll joins, phone readability, graphic animation, original sound and mix. Record source ranges, output times, actual implemented effects, values and any limitations privately. Do not use existing reference frames as the actual proof of newly rendered effects. Do not publish client material or private notes.
Review questions — Do the visuals illustrate the speech instead of distracting? Does the highlighted Burmese text lock to its spoken words? Is the amber glow crisp rather than washed out? Do the speaker/graphic changes feel purposeful?
Show the actual preview and wait for an explicit Style approval of this exact version before promotion. No full export, Style entry, or Skill installation yet.
```

Audio and delivery: [original audio and mix workflow](../../skills/ai-video-editor/references/audio.md).