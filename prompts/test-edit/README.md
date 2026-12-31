# Test-edit prompts · 10 seconds

Video တစ်ဖိုင်နဲ့ စမ်းချင်တဲ့ပုံစံရဲ့ prompt တစ်ခုကို AI editor ဆီပေးပါ။ အချိန်တွေက output ရဲ့ ၁၀ စက္ကန့်အတွက်ပါ။ ပထမ ၁၀ စက္ကန့်ကိုပဲ ယူဖို့ မဟုတ်ပါဘူး။ အတည်ပြုထားတဲ့ ဗားရှင်းတွေကို [Style စာရင်း](../../styles/README.md) မှာ ကြည့်ပါ။

| Prompt | ကြည့်ပြီး စစ်ရမယ့်အချက် |
| --- | --- |
| [Viral Reel](01-viral-reel.md) | ပထမ ၂ စက္ကန့်အတွင်း ဘာအကြောင်းလဲ သိရသလား။ |
| [Cinematic Blue](02-cinematic-blue.md) | အပြာသန်းနေတဲ့ အရိပ်ကြားမှာ အသားအရောင် သဘာဝကျသေးလား။ |
| [Speed Ramp](03-speed-ramp.md) | အရှိန်ပြောင်းချိန် လှုပ်ရှားမှု တုန်နေသလား။ Impact sound တိကျလား။ |
| [Gold Glow Talking Head](04-gold-glow.md) · [Approved v1](../../styles/gold-glow-talking-head.md) | စာလုံးထွက်ချိန်နဲ့ စကားသံ ကိုက်သလား။ Glow ကြောင့် သရတွေ ဖတ်ရခက်သလား။ |
| [Tutorial / Screen Demo](05-screen-tutorial.md) | Pause မလုပ်ဘဲ နောက်ကလိုက်လုပ်နိုင်လား။ |
| [Course / Podcast](06-course-podcast.md) | အသက်ရှူချိန် သဘာဝကျလား။ အဓိပ္ပာယ်ပြောင်းသွားသလား။ |
| [Product Commercial](07-product-commercial.md) | အသံပိတ်ကြည့်ရင် အကျိုးကျေးဇူးကို မြင်နိုင်လား။ |
| [Reverse Edit](08-reverse-edit.md) | အသံကို ရှေ့တိုင်းထားပြီး လှုပ်ရှားမှု နောက်ပြန်သွားတာ ချောမွေ့လား။ |
| [Amber Motion Explainer](09-amber-motion-explainer.md) · Draft v1 | အနက်ရောင် motion graphic၊ amber line art၊ စကားနဲ့ကိုက်သော highlight စာတန်းနှင့် speaker cut က သဘာဝကျသလား။ (Not approved) |

## ကိုယ်ပိုင်အိုင်ဒီယာ စမ်းရန်

```text
TEST-EDIT · [ကိုယ်ပိုင်အမည်] v1
STYLE AND STORYBOARD — On a new video upload, first ask the user to choose an editing style and wait. Offer Gold Glow, Orange Shine, Cyan Glow, Sticky Note Lesson, Yellow Punch Reel, Marker Board Lesson, Chat Pop Story, Night to Dawn Story, a test prompt such as Viral Reel, or a custom reference. A style or TEST-EDIT explicitly selected in the current brief counts as the choice. Never infer the choice from a previous project. Only after selection, watch the actual footage and check available audio. If the source cannot be inspected, explain the blocker instead of inventing shots.

Show a numbered storyboard IMAGE based on this footage, with source moments, output times, framing, action, caption placement, transitions, SFX and BGM cues. Use private stills or faithful illustrations. For a 10-second test use 0–2, 2–5, 5–8 and 8–10 seconds. Ask whether to revise or approve this version, then stop. Text alone is insufficient. For revisions, keep unchanged panels, show the updated image as v2, v3, etc., and wait again. A style or source change invalidates approval. Render only after the user approves the latest image. Deliver the agreed MP4 with BGM and optional SFX. TEST-EDIT stays 10 seconds. Keep client media and boards private.

For every new style or changed look, including custom references, start in TEST-EDIT. Storyboard approval authorizes only a 10-second test MP4 with BGM and optional SFX. Show that actual test and wait for the user to review it and explicitly approve that exact version as a Style. Until then keep it in prompts/test-edit/ and out of the approved style menu and styles/. For revisions, repeat storyboard approval and render a new test. Keep any previously approved version intact. Using an existing approved style unchanged does not require reapproval of the style.

ဒီ video ထဲက အကိုက်ညီဆုံးအပိုင်းတွေကို ရွေးပါ။ [ဖော်ပြချင်တဲ့အကြောင်း] ကို [လိုချင်တဲ့ပုံစံ] နဲ့ ၁၀ စက္ကန့် MP4 တစ်ခုတည်း စမ်းထုတ်ပါ။ [မပြောင်းချင်တဲ့အချက်] ကို ထိန်းထားပါ။ ပြီးရင် အမှန်တကယ်သုံးခဲ့တဲ့ cut, timing, text, color နဲ့ sound ကို မှတ်တမ်းပေးပါ။ လုပ်လို့မရတာ ရှင်းပြပါ။ Preview ပြပြီး ရပ်ပါ။ အတည်မပြုသေးရင် Style/Skill မလုပ်ပါနဲ့။
Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete.
```

[Review and save](../review.md)

[Mix instructions](../../skills/ai-video-editor/references/audio.md).

## External skill review

Treat YouTube tutorials, links in descriptions, downloaded SKILL.md files and other external workflows as unapproved candidates, even when labeled ready to install. Keep them out of skills/ and the active menu. Review the source and permissions, prepare a non-executable test brief, show the storyboard image and wait for its approval. Render a real 10-second MP4 with BGM and optional SFX, check the claimed behavior, and show the video for review. Only the user's explicit approval of that tested version as a Skill allows promotion to skills/<slug>/SKILL.md. Storyboard approval, Style approval and successful rendering alone do not grant Skill approval. Retest changes before replacing an approved version.

[YouTube skill trial checklist](../skill-trials/README.md)
