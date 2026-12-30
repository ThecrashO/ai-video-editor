# AI Video Editor

**Video → Style ရွေး → Footage ကြည့် → Storyboard ပုံပြင်ဆင် → အတည်ပြု → MP4**

## Video တင်ပြီးနောက် လုပ်ဆောင်ပုံ

1. **Style အရင်ရွေးပါ။** Video ပေးတာနဲ့ AI က Style ရွေးခိုင်းပြီး အဖြေကို စောင့်ပါမယ်။ Video နဲ့အတူ Style တစ်ခါတည်း ပြောထားရင် ထပ်မမေးပါဘူး။
2. **Video ကို ကြည့်ပြီး Storyboard ပုံဆွဲပါ။** ရွေးထားတဲ့ Style နဲ့ ကိုက်ညီတဲ့ မူရင်းရိုက်ကွက်တွေကို အသံနဲ့တကွ စစ်ပါမယ်။ အချိန်၊ စာတန်း၊ ကင်မရာမြင်ကွင်း၊ SFX နဲ့ BGM ဝင်ချိန်တွေကို ဖော်ပြပါမယ်။
3. **ပုံပေါ်မှာ ပြင်ပါ။** ဥပမာ “အကွက် ၂ ကို အနီးကပ်ပြပါ။ ကျန်တာထားပါ” လို့ ပြောရင် Storyboard v2 ပြန်ဆွဲပေးပါမယ်။ နောက်ဆုံးပုံကို အတည်မပြုမချင်း ဗီဒီယို မထုတ်ပါဘူး။
4. **အတည်ပြုပြီးမှ MP4 ထုတ်ပါ။** “ဒီပုံအတိုင်း ထုတ်ပေးပါ” လို့ ပြောရင် သတ်မှတ်ထားတဲ့ကြာချိန်အတိုင်း လိုအပ်သလို SFX ထည့်ထားပြီး BGM ပါတဲ့ MP4 ထုတ်ပါမယ်။ TEST-EDIT ဆိုရင် ၁၀ စက္ကန့်ပဲ ထုတ်ပါမယ်။

### Style အသစ်အတွက် အတည်ပြုချက် ၂ ဆင့်

1. **Storyboard ပုံကို အတည်ပြုရင်** လိုအပ်သလို SFX ထည့်ထားပြီး BGM ပါတဲ့ ၁၀ စက္ကန့် Test MP4 ကိုပဲ ထုတ်ပါ။
2. **Test MP4 ကြည့်ပြီး “ဒီဗားရှင်းကို Style အဖြစ် အတည်ပြုတယ်” လို့ ပြောမှ** အဲဒီဗားရှင်းကို `styles/` ထဲသိမ်းပြီး Style ရွေးစရာစာရင်းမှာ ထည့်ပါ။

ပြင်ချင်ရင် Storyboard အသစ်ကို အရင်ပြပြီး Test ထပ်ထုတ်ပါ။ အတည်ပြုထားပြီးသား Style ကို မပြောင်းဘဲ ပြန်သုံးရင် Style အဖြစ် ထပ်မံအတည်ပြုစရာ မလိုပါ။

### Skill စမ်းသပ်ရန်

[Higgsfield v1](prompts/skill-trials/higgsfield-v1.md) — Video နဲ့ Script ပေးပြီး `TEST-EDIT Higgsfield v1 Reel` (9:16) သို့မဟုတ် `TEST-EDIT Higgsfield v1 Motion` (16:9) လို့ ရွေးပါ။ Higgsfield ချိတ်ဆက်နည်းနဲ့ ၁၀ စက္ကန့် စမ်းသပ်နည်းကို လင့်ခ်မှာ ကြည့်နိုင်ပါတယ်။

[Skill စမ်းသပ်နည်း](prompts/skill-trials/README.md) အတိုင်း Storyboard ပုံကို အရင်အတည်ပြုပါ။ လိုအပ်သလို SFX ထည့်ထားပြီး BGM ပါတဲ့ ၁၀ စက္ကန့် MP4 ကို ကြည့်ပြီး အဲဒီဗားရှင်းကို Skill အဖြစ် အတည်ပြုမှ `skills/` ထဲ ထည့်ပါ။

### ပထမဆုံး မေးမယ့်မေးခွန်း

ဒီ Video ကို ဘယ် Style နဲ့ တည်းဖြတ်ချင်ပါသလဲ။

1. Gold Glow — ရွှေရောင် စာတန်းနဲ့ Smooth Zoom
2. Orange Shine — လိမ္မော်ရောင် Keyword နဲ့ 3D ပုံများ
3. Cyan Glow — အပြာနုရောင် စာတန်းနဲ့ မြန်တဲ့ Jump Cut
4. Sticky Note Lesson — အပေါ်မှာ ကိုယ်ပြော၊ အောက်မှာ ရုပ်ပုံနဲ့ရှင်း၊ Sticky note စာတန်း
5. Yellow Punch Reel — ရလဒ်အရင်ပြ၊ မြန်မြန်ဖြတ်၊ အဝါ keyword တစ်လုံးနဲ့ စာတန်းကြီး
6. Marker Board Lesson — ဘုတ်ဖြူပေါ်မှာ မင်တံနဲ့ ရေးပြဆွဲပြ၊ ကိုယ်က ပုံထဲမှာ ပါ
7. Chat Pop Story — ကိုယ်ပြောတဲ့ မေးခွန်းနဲ့ အဖြေတွေ chat message အဖြစ် တက်လာ
8. Night to Dawn Story — ရုပ်ရှင်ဆန်ဆန်၊ ပုံဆွဲမြင်ကွင်းတွေနဲ့ ဖြတ်ဆက်၊ ညကနေ နေထွက်ချိန်ဆီ
9. TEST-EDIT — Viral Reel စတဲ့ ပုံစံကို ၁၀ စက္ကန့် စမ်းရန်
10. Custom — ကိုယ်ကြိုက်တဲ့ပုံစံ ပြောရန် သို့မဟုတ် Reference ပေးရန်


Video မထုတ်ခင် ရိုက်ကွက်နဲ့ အချိန်ပါတဲ့ storyboard ပုံကို ဦးစွာ ပြပါ။ စာရင်းဇယားတစ်ခုတည်းနဲ့ မလုံလောက်ပါ။ [Storyboard လမ်းညွှန်](prompts/storyboard.md)

[စမ်းသုံးရန် Prompt ၈ ခု](prompts/test-edit/README.md) · [AI အတွက် လမ်းညွှန်](skills/ai-video-editor/SKILL.md) · [Download ZIP](https://github.com/ThecrashO/ai-video-editor/archive/refs/heads/main.zip)

## SFX + BGM

SFX ကို အရေးပါတဲ့ လှုပ်ရှားမှု ဒါမှမဟုတ် မြင်ကွင်းအပြောင်းအလဲကို ပိုသိသာစေတဲ့အခါမှ ခပ်တိုးတိုး၊ တိုတို ထည့်ပါ။ စာလုံးတိုင်း၊ ကတ်တိုင်းမှာ “ဒစ် ဒစ်” သံ ဆက်တိုက်မထည့်ပါနဲ့။ မလိုရင် SFX လုံးဝမထည့်လည်း ရပါတယ်။

Preview နဲ့ Final တိုင်းမှာ စကားသံကို မဖုံးတဲ့ နောက်ခံတေးဂီတနဲ့ လိုအပ်တဲ့ SFX ကိုသာ ထည့်ပါ။ SFX ကို အရေးပါတဲ့ လှုပ်ရှားမှု ဒါမှမဟုတ် မြင်ကွင်းအပြောင်းအလဲကို ပိုသိသာစေတဲ့အခါမှ ခပ်တိုးတိုး၊ တိုတို ထည့်ပါ။ စာလုံးတိုင်း၊ ကတ်တိုင်းမှာ “ဒစ် ဒစ်” သံ ဆက်တိုက်မထည့်ပါနဲ့။ မလိုရင် SFX လုံးဝမထည့်လည်း ရပါတယ်။ အသစ်ဖန်တီးထားတဲ့ အသံတွေကို ဦးစားပေးပါ။ တခြားအသံသုံးရင် အသုံးပြုခွင့် စစ်ပါ။ Copyright claim လုံးဝမတက်ဘူးလို့ အာမမခံနိုင်ပါ။

[Audio workflow & mixer](skills/ai-video-editor/references/audio.md) · [mix.py](skills/ai-video-editor/scripts/mix.py)

## အရင်ဆုံး ဒီလိုစမ်းပါ

Video ကြည့်နိုင်ပြီး ဖိုင်ထုတ်ပေးနိုင်တဲ့ AI app မှာ ဒီ repo ကို ချိတ်ပါ။ Repo ဖတ်လို့မရရင် ZIP ဖြည်ပြီး လိုအပ်တဲ့ ဖိုင်တွေကို app က လက်ခံတဲ့နည်းနဲ့ တစ်ကြိမ်ပေးပါ။ နောက်တစ်ဆင့်မှာ ကိုယ့်ဗီဒီယိုကို AI app ထဲ ထည့်ပြီး ဒီလိုပြောပါ။

> AGENTS.md ကို ဖတ်ပြီး TEST-EDIT 01 Viral Reel ကို ဒီဗီဒီယိုနဲ့ စမ်းပါ။ အကောင်းဆုံးအပိုင်းတွေ ရွေးပြီး အသံပါ ၁၀ စက္ကန့် MP4 တစ်ခု ထုတ်ပေးပါ။ Preview ကြည့်ပြီးမှ ဘယ်လိုသိမ်းမလဲ ဆုံးဖြတ်မယ်။

ChatGPT၊ Claude စတဲ့ app တွေမှာ သုံးနိုင်တဲ့ tool ကွာနိုင်ပါတယ်။ GitHub link ဖတ်နိုင်ရုံနဲ့ video render လုပ်လို့မရပါ။ ဒီ repo က AI editor အတွက် လမ်းညွှန်၊ prompt နဲ့ local rendering script တွေ စုထားတဲ့နေရာပါ။ ကိုယ့် footage ကို ဒီ public repo ထဲ မတင်ပါနဲ့။

## Test-edit library

အောက်က ၈ ခုလုံးက **စမ်းသပ်ဆဲ prompt** တွေပါ။ တစ်ခုချင်းစီမှာ ၀–၂၊ ၂–၅၊ ၅–၈၊ ၈–၁၀ စက္ကန့်အတွက် သီးခြားညွှန်ကြားချက်နဲ့ စစ်ရမယ့် မေးခွန်းပါပါတယ်။

| Test prompt | Preview ကြည့်ပြီး စစ်ရန် |
| --- | --- |
| [Viral Reel](prompts/test-edit/01-viral-reel.md) · [Approved Style v1](styles/yellow-punch-reel/SKILL.md) | ပထမ ၂ စက္ကန့်အတွင်း ဘာအကြောင်းလဲ သိရသလား။ |
| [Cinematic Blue](prompts/test-edit/02-cinematic-blue.md) | အပြာသန်းနေတဲ့ အရိပ်ကြားမှာ အသားအရောင် သဘာဝကျသေးလား။ |
| [Speed Ramp](prompts/test-edit/03-speed-ramp.md) | အရှိန်ပြောင်းချိန် လှုပ်ရှားမှု တုန်နေသလား။ Impact sound တိကျလား။ |
| [Gold Glow Talking Head](prompts/test-edit/04-gold-glow.md) · [Approved Style v1](styles/gold-glow-talking-head.md) | စာလုံးထွက်ချိန်နဲ့ စကားသံ ကိုက်သလား။ Glow ကြောင့် သရတွေ ဖတ်ရခက်သလား။ |
| [Tutorial / Screen Demo](prompts/test-edit/05-screen-tutorial.md) | Pause မလုပ်ဘဲ နောက်ကလိုက်လုပ်နိုင်လား။ |
| [Course / Podcast](prompts/test-edit/06-course-podcast.md) | အသက်ရှူချိန် သဘာဝကျလား။ အဓိပ္ပာယ်ပြောင်းသွားသလား။ |
| [Product Commercial](prompts/test-edit/07-product-commercial.md) | အသံပိတ်ကြည့်ရင် အကျိုးကျေးဇူးကို မြင်နိုင်လား။ |
| [Reverse Edit](prompts/test-edit/08-reverse-edit.md) | အသံကို ရှေ့တိုင်းထားပြီး လှုပ်ရှားမှု နောက်ပြန်သွားတာ ချောမွေ့လား။ |

## ကြည့်ပြီး ဘယ်လိုဆက်လုပ်မလဲ

| ကိုယ်ပြောလိုက်တာ | AI လုပ်ရမယ့်အလုပ် |
| --- | --- |
| “စာတန်းသေးပြီး v2 ထပ်စမ်းပါ” | ပြင်ထားတဲ့ ၁၀ စက္ကန့် preview ပြန်ထုတ်ပါ။ |
| “ဒီ version ကို Style အဖြစ် သိမ်းပါ” | အတည်ပြုထားတဲ့ အရောင်၊ စာတန်း၊ ဖြတ်ချက်၊ အသံပေးပုံကို [styles](styles/README.md) ထဲ မှတ်ပါ။ |
| “ဒီ version ကို Skill အဖြစ် သိမ်းပါ” | ပြန်သုံးလို့ရမယ့် ဆုံးဖြတ်နည်း၊ tool နဲ့ စစ်ဆေးနည်းတွေကို [skills](skills/README.md) ထဲ ထည့်ပါ။ |
| “မကြိုက်ဘူး၊ ရပ်ပါ” | အတည်ပြုထားတဲ့ စုစည်းမှုထဲ မထည့်ပါနဲ့။ |

[စမ်းသပ်မှု အတည်ပြုနည်း](prompts/review.md) · အတည်ပြုထားတဲ့ Style: [Gold Glow Talking Head v1](styles/gold-glow-talking-head.md) · [Orange Shine Talking Head v1](styles/orange-shine-talking-head/SKILL.md) · [Cyan Glow Explainer v1](styles/cyan-glow-explainer/SKILL.md) · [Sticky Note Lesson v1](styles/sticky-note-lesson/SKILL.md) · [Yellow Punch Reel v1](styles/yellow-punch-reel/SKILL.md) · [Marker Board Lesson v1](styles/marker-board-lesson/SKILL.md) · [Chat Pop Story v1](styles/chat-pop-story/SKILL.md) · [Night to Dawn Story v1](styles/night-to-dawn-story/SKILL.md)

## Editing လေ့လာရန်

- [Video editing အခြေခံ](skills/ai-video-editor/references/fundamentals.md) — shot, cut, pacing, audio, color, captions
- [Agent တာဝန် ၈ မျိုး](skills/ai-video-editor/references/agents.md) — footage စစ်တာကနေ preview ပြန်စစ်တဲ့အထိ AI တစ်ခုတည်းက အဆင့်လိုက်လုပ်နိုင်တဲ့ တာဝန်များ
- [AI နဲ့ လက်တွေ့တည်းဖြတ်နည်း](skills/ai-video-editor/references/workflows.md) — Reel၊ ကြော်ငြာ၊ သင်ခန်းစာအတွက် နမူနာများ

## Local renderer for editing agents

Use Python 3.10+, FFmpeg with libx264 and ffprobe. From the repository root, point to a private working folder containing a single video with speech. HDR phone video is converted to SDR.

```sh
python skills/ai-video-editor/scripts/render.py private/source.mp4 private/preview.mp4 --trim-pauses
```

For editorial decisions, the agent writes source ranges in seconds to a private plan such as `{"ranges":[[12,14],[3,11]]}` and runs the command below. The example assumes at least 14 seconds of source media.

```sh
python skills/ai-video-editor/scripts/render.py private/source.mp4 private/preview-v2.mp4 --plan private/plan.json
```

The first pass is an intermediate. Finish it with the audio workflow above. The helper cuts and reorders sections with audio. It caps previews at ten seconds and does not pad short material. It does not run an AI model, apply a complete style, grade, animate, add captions or control Resolve. Those steps require an agent with suitable tools. A basic cut alone cannot validate a look that needs additional effects.

## Optional tools and tests

- [Cut Desk](docs/cut-desk.md) is the separate SRT-based utility in `index.html`. It exports EDL, subtitles and frame-based JSON. Its JSON is not a renderer plan.
- Run `python tests/smoke.py` for generated video checks, `python tests/styles.py` for the style pipelines (needs numpy, SciPy and OpenCV) and `node test.cjs` for Cut Desk. These tests verify technical behavior only. Human approval is a separate step.
