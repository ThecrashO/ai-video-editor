# Preview → review → save

## Style selection → source review → storyboard approval → render

On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

## ၁။ Preview စစ်ပါ

- ကိုယ်ရွေးထားတဲ့ source ကနေ ထုတ်ထားတဲ့ MP4 ကို တကယ်ဖွင့်ကြည့်ပါ။ ၁၀ စက္ကန့်နဲ့ တစ်ဖရိမ်ထက်ပိုမကွာရပါ။
- စကားမပြတ်၊ အသံနဲ့ရုပ်ကိုက်၊ မြန်မာစာဖတ်ရပြီး လိုချင်တဲ့ effect တကယ်ပါလား စစ်ပါ။ မူရင်းမှာ အသံမပါရင် အဲဒီအချက်ကို မှတ်ပါ။
- Test prompt ထဲက review question ကို ဖြေပါ။ Preview မရှိ၊ အဓိက effect မပါ၊ စစ်လို့မရသေးရင် **Incomplete** အဖြစ်ထားပါ။
- သဘောမကျရင် မူရင်းကို မပြောင်းဘဲ version အသစ်နဲ့ ပြန်စမ်းပါ။ ဥပမာ “v2 မှာ စာတန်းကို သေးပေးပါ။ ကျန်တာ မပြောင်းဘဲ ၁၀ စက္ကန့် ထပ်ထုတ်ပါ။”

## ၂။ ကြည့်ပြီးမှ တစ်မျိုးရွေးပါ

**Style** က ပုံရိပ်နဲ့ အသံရဲ့ ပုံစံပါ။ ဖြတ်ချက်အရှိန်၊ စာတန်း၊ အရောင်နဲ့ အသံပေးပုံကို နောက်ဗီဒီယိုတွေမှာ ပြန်သုံးချင်ရင် ရွေးပါ။

> ကြည့်ပြီး အတည်ပြုတယ်။ ဒီ ၁၀ စက္ကန့် preview ရဲ့ [နာမည် + version] ကို Style အဖြစ် သိမ်းပါ။ တကယ်သုံးထားတဲ့ setting တွေပဲ ထည့်ပါ။

**Skill** က ထပ်ခါထပ်ခါ လုပ်ခိုင်းမယ့် အလုပ်နည်းပါ။ ဘယ်လိုအပိုင်းရွေးမယ်၊ ဘာနဲ့ render မယ်၊ ရလဒ်ကို ဘယ်လိုစစ်မယ်ဆိုတာပါ ပြန်သုံးချင်ရင် ရွေးပါ။

> ကြည့်ပြီး အတည်ပြုတယ်။ [နာမည် + version] ထုတ်ခဲ့တဲ့ workflow ကို Skill အဖြစ်သိမ်းပါ။ Input၊ ဆုံးဖြတ်နည်း၊ လုပ်ဆောင်ချက်၊ tool မရှိရင် လုပ်နည်းနဲ့ စမ်းသပ်ချက်ပါ ထည့်ပါ။

## ၃။ AI editor instructions

1. Record prompt ID and version, actual duration, measured frame rate, implemented edits, limitations and user decision privately. If a revision changes the look, render and review again. If a user says only “looks good”, ask which reusable form they want.
2. For Style, create `styles/<slug>.md` with intended use, pacing, picture, color, typography, sound, parameters, exceptions and version. For Skill, create `skills/<slug>/SKILL.md` with name and description in YAML front matter, trigger, inputs, decisions, execution, fallback, output and acceptance test. Choose only the requested form.
3. Keep the original test version traceable. Add a link to the relevant index. Record tested scope accurately. A ten-second example does not validate every length or medium.
4. Only publish generic instructions with the user's authorization. Never include private source paths, identifiable client material, transcripts or actual review videos in this public repository. A request to save a style does not authorize a full-length render.

## Required sound check

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete. [Mix instructions](../skills/ai-video-editor/references/audio.md).
Save the actual BGM direction, ducking, SFX timing and level adjustments with every promoted skill or style. Keep asset records private.

## External skill review

Treat YouTube tutorials, links in descriptions, downloaded SKILL.md files and other external workflows as unapproved candidates, even when labeled ready to install. Keep them out of skills/ and the active menu. Review the source and permissions, prepare a non-executable test brief, show the storyboard image and wait for its approval. Render a real 10-second MP4 with BGM and optional SFX, check the claimed behavior, and show the video for review. Only the user's explicit approval of that tested version as a Skill allows promotion to skills/<slug>/SKILL.md. Storyboard approval, Style approval and successful rendering alone do not grant Skill approval. Retest changes before replacing an approved version.

[YouTube skill trial checklist](skill-trials/README.md)
