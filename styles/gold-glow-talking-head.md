# Style · Gold Glow Talking Head · v1

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

**Approved** · ကင်မရာကိုကြည့်ပြီး ပြောနေတဲ့ ဒေါင်လိုက် video မှာ zoom ကို ညင်ညင်သာသာ ဝင်/ထွက်ပြီး ပြောနေတဲ့ စကားလုံးနဲ့ အချိန်ကိုက် ရွှေရောင် glow keyword တွေ ပေါ်လာတဲ့ ပုံစံပါ။

Origin: [TEST-EDIT 04-gold-glow v1](../prompts/test-edit/04-gold-glow.md) direction, refined through three reviewed full-length renders (v1 → v3). The user approved v3 and chose to save it as a Style. Reference implementation: [Crash Edit Collection](https://github.com/ThecrashO/Crash-Edit-Collection-powered-by-AI) (`python -m edit config.json`).

## အပိုင်း ၅ ပိုင်း

| # | Part | ကြည့်သူ မြင်ရမယ့်အရာ |
| --- | --- | --- |
| 1 | **Smooth Zoom** | စာကြောင်းတိုင်းမှာ wide ↔ close ကို ညင်သာစွာ ပြောင်းတယ်။ ခုန်မပြောင်းဘူး။ |
| 2 | **Gold Glow Keywords** | အဖြူစာလုံး + ရွှေရောင် glow keyword + အဝါ pill တို့ စကားလုံးပြောတဲ့အချိန်မှာ slide up နဲ့ တက်လာတယ်။ |
| 3 | **Fade B-roll** | ပြောနေတဲ့ စကားလုံးနဲ့ ကိုက်တဲ့ b-roll က fade နဲ့ ဝင်ထွက်တယ်။ |
| 4 | **Highlight Card** | အချက်တွေ စာရင်းပြောတဲ့အခါ ကတ်ပေါ်က အတန်းတွေ ပြောတဲ့အချိန်မှာ လင်းလာတယ်။ |
| 5 | **Corner Logo** | ညာဘက်အပေါ်ထောင့်မှာ logo တစ်ပုဒ်လုံး။ |

## Intended use

Vertical talking-head shorts and lessons (Reels, TikTok, Shorts), one speaker facing camera, Burmese or English speech. Best for explainer content with a few keywords per sentence and short lists.

## Pacing

- Keep every sentence. Remove dead air and retakes before styling if the recording has them. Do not cut inside words.
- One caption per transcript line or idea. A visual change (zoom step, b-roll, card) roughly every 2-4 s.
- Hook: first caption visible within the first second.

## Picture

- **Smooth Zoom:** alternate 100% and 114% framing on each sentence. Each change is a cubic ease-in-out over 0.5 s, starting 0.15 s before the sentence. Anchor the zoom at the face (x 50%, y 33%). Add a 1.5% slow drift. Warp every frame with sub-pixel precision; integer crop/scale steps jitter and were rejected in review.
- **No whip or blur transitions.** They were tried in v1/v2 and rejected as not smooth.
- **Fade B-roll:** full-screen, 1-3 s, starting about 0.1 s before the spoken noun. 0.3 s eased crossfade in and out, slow push-out from 110% to 100%. Back-to-back clips crossfade into each other (first clip has no fade-out). Slow a clip to 1.1-1.2× rather than show unusable frames. Crop away burned-in text or logos from reused footage.
- **Highlight Card:** cream card (`#FAF4E6`) with gold border (`#C99628`) on a dark warm gradient (`#2E180A` → `#0C0603`), title, optional thumbnail, labelled rows. Fades and settles in over 10 frames (scale 1.06 → 1.0), out over 8. Active row: yellow box `#FFD400` with orange outline `#E65000`. Highlight changes cross-dissolve over 6 frames, on the spoken word. Mark example documents `SAMPLE`.

## Color

Keep the speaker's natural skin and the warm background. No creative grade is part of this style. Graphics carry the warm gold palette.

## Typography

- **Top line:** white, about 54 px at 1080 width, soft shadow.
- **Keyword:** bold, about 150 px (auto-shrinks to fit 940 px), vertical gradient `#FFD640` → `#FF7A00`, outer glow `#FF5A00`, thin dark-orange edge.
- **Pill:** yellow `#FFD400`, dark text `#281600`, about 40 px, rounded, under the right side of the keyword.
- Lines without a keyword: white only, about 66 px.
- Position: chest height (y ≈ 1300 / 1920); y ≈ 1600 when a card is on screen.
- **Motion:** each part slides up 46 px, fades in and scales 0.82 → 1.0 (ease-out-back) over 9 frames **at the moment its own word is spoken**, not at the line start. Fade out over 5 frames when the caption ends.
- Burmese: Unicode font with complex-script shaping (Padauk or Noto Sans Myanmar via HarfBuzz/Raqm). Never Zawgyi. Check stacked consonants and vowel signs are not clipped by the glow.

## Sound

Historical v1 used cleaned voice alone. For new edits retain the dialogue treatment (80 Hz high pass and light compression as appropriate), then add the required mix. Sync a soft shimmer to the first gold keyword. Use warm, sparse instrumental keys with a gentle pulse.

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Audio workflow](../skills/ai-video-editor/references/audio.md).

## Parameters

| Setting | Value |
| --- | --- |
| Output | 1080×1920, 30 fps, H.264 CRF 18, AAC 192 kbps 48 kHz |
| Zoom | 1.00 / 1.14, ease 0.5 s, lead 0.15 s, drift 1.5% |
| Caption in / out | 9 / 5 frames, slide 46 px |
| B-roll fade | 0.3 s, push-out 110% → 100% |
| Card in / out / highlight | 10 / 8 / 6 frames |
| Logo | top-right, 190 px wide, margin 34 × 40 px |

## Word timing

Caption, b-roll and card timing follows the spoken words. A supplied SRT's timestamps were found to drift by up to 1 s and must not be trusted; use its text only. Measure timing from the audio (the reference implementation fits syllable peaks and pauses to the transcript because Whisper handles Burmese poorly). Tell the user that timing was measured and ask for any early or late word with its second.

## Exceptions

- Very fast speech or music under the voice can blur syllable timing: check onsets by ear where possible.
- Landscape sources: keep the look but recompute caption and logo positions.
- If no b-roll or card material exists, do not invent it; use zoom and keywords only.

## Tested scope

Two Burmese talking-head recordings (about 59 s and 74 s), 4K 9:16 sources at 30 fps, rendered as full-length 1080×1920 edits and reviewed by the user. Not yet tested on landscape, multi-speaker, English-only or very long (> 3 min) material.

## Version

- **v1** (2026-12): approved. Supersedes the 100%–108% framing in the draft test prompt with 100%–114%, and drops blur transitions.
