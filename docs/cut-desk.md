# Optional transcript tool · Cut Desk

**မြန်မာနဲ့ English စကားပြောဗီဒီယိုတွေကို AI နဲ့ အကြမ်းဖြတ်ဖို့ ကူညီပေးတဲ့ tool ပါ။** Browser ထဲမှာ ဖွင့်သုံးနိုင်ပြီး ကိုယ်ပိုင် API key မလိုပါဘူး။

[Download ZIP](https://github.com/ThecrashO/ai-video-editor/archive/refs/heads/main.zip) · [AI skill](../skills/ai-video-editor/SKILL.md) · [Style guide](../skills/ai-video-editor/references/styles.md)

## Skill ဆိုတာ ဘာလဲ

Skill ဆိုတာ AI ကို editor တစ်ယောက်လို အလုပ်လုပ်ဖို့ ပေးထားတဲ့ လမ်းညွှန်ပါ။ ဘယ်စကားကို ချန်မလဲ၊ ဘယ်နေရာမှာ B-roll ထည့်မလဲ၊ စာတန်းနဲ့ အသံကို ဘယ်လိုချိန်မလဲဆိုတာ ဆုံးဖြတ်ဖို့ သုံးပါတယ်။ Skill ဖိုင်တစ်ခုတည်းနဲ့ Resolve ကို အလိုအလျောက် မထိန်းချုပ်နိုင်ပါဘူး။

## တစ်မိနစ်အတွင်း စမ်းကြည့်မယ်

1. ZIP ကိုဖြည်ပြီး **index.html** ကို Chrome သို့မဟုတ် Edge မှာဖွင့်ပါ။
2. **Load demo → Apply selection** နှိပ်ပါ။ နမူနာထဲမှာ ပြန်စမယ့် စကားကို ဖြတ်ဖို့ ဒုတိယစာကြောင်းကို ဖြုတ်ထားပါတယ်။
3. ကျန်တဲ့ ၁၊ ၃၊ ၄ ကို စစ်ပြီး **Retimed SRT** နဲ့ **Video EDL** ကို ဒေါင်းပါ။ 25 fps မှာ ၇.၄၈ စက္ကန့်ရပါတယ်။

## ကိုယ့်ဗီဒီယိုနဲ့ AI ကို တွဲသုံးနည်း

1. ကင်မရာတစ်လုံးက ရိုက်ထားတဲ့ clip တစ်ခုအတွက် UTF-8 SRT ဖိုင်ထုတ်ပါ။ ပထမ frame ကို ၀ စက္ကန့်လို့ သတ်မှတ်ထားရပါမယ်။
2. **Source** မှာ မူရင်းဖိုင်နာမည်၊ frame rate နဲ့ source start ကိုထည့်ပါ။ SRT ဖိုင်ရွေးပါ။ စာသားကို paste လုပ်ရင် **Read cues** နှိပ်ပါ။
3. Style နဲ့ လိုချင်တဲ့ကြာချိန် ရွေးပြီး **Prepare prompt** နှိပ်ပါ။ ရွေးပေးထားတဲ့စာကို ကူးပြီး ChatGPT ထဲ ပို့ပါ။ Client ခွင့်ပြုထားတဲ့ စာသားကိုပဲ မျှဝေပါ။
4. AI ပြန်ပေးတဲ့ [JSON နမူနာ](../examples/selection.json) လို စာသားကို ပြန်ထည့်ပြီး **Apply selection** နှိပ်ပါ။ အဓိပ္ပာယ်မပျက်အောင် စာကြောင်းတွေ ပြန်ရွေးနိုင်ပါတယ်။
5. **Video EDL** ကို Resolve မှာ timeline အသစ်အဖြစ် စမ်းသွင်းပါ။ မူရင်း clip နဲ့ ပြန်ချိတ်ပြီး အသံကို sync စစ်ပါ။ **Retimed SRT** ကို timeline အစမှာတင်ပါ။ **Cut plan JSON** ထဲက မှတ်ချက်အတိုင်း B-roll၊ စာတန်းအရောင်နဲ့ effect တွေ ထည့်ပါ။

## Draft directions for transcript planning only

| Style | သုံးသင့်တဲ့အလုပ် |
| --- | --- |
| Viral Reel | TikTok, Reels, Shorts |
| Cinematic Blue | Lifestyle, travel, mood |
| Speed Ramp | Action, gadgets, sports |
| Gold Glow Talking Head | Creator tips and keyword captions |
| Tutorial / Screen Demo | Software tutorials |
| Course / Podcast | Lessons and interviews |
| Product Commercial | Product demos and ads |
| Reverse Edit | Before/after reveals |

## Using the skill independently

Give your AI assistant [SKILL.md](../skills/ai-video-editor/SKILL.md), [styles.md](../skills/ai-video-editor/references/styles.md) and a transcript together. Example prompt:

> ဒီ SRT ကို Viral Reel ပုံစံနဲ့ စက္ကန့် ၃၀ အကြမ်းဖြတ်ပေးပါ။ Cut Desk အတွက် JSON ပဲ ပြန်ပေးပါ။ notes ထဲမှာ B-roll နဲ့ caption ထည့်ရမယ့် cue နံပါတ်တွေ မြန်မာလိုရေးပါ။

## Technical limits

- Local browser app. The AI step uses manual copy and paste. No server, telemetry, automatic model calls or video rendering. Reloading clears your work.
- One constant-rate source at 24, 25 or 30 fps, non-drop only. Enter the media start timecode as total frames, e.g. 90000 for 01:00:00:00 at 25 fps. Most zero-based clips use 0.
- Plain non-overlapping SRT cues. IDs follow block order. Boundaries round to the closest frame. Every gap is removed, even between selected cues. Restore breathing room and check sync in the editor.
- Experimental CMX-style video-only EDL with AX reel, clip-name comments, and record start 01:00:00:00. Match by filename and timecode. SRT is relative to timeline start. The JSON uses exclusive end frames and zero-relative record frames. Test relinking before committing to a long edit. No automatic audio conform, retiming effects or transitions.
- Run `node test.cjs` with Node.js 18+ for parser, cue validation, timing and export checks. No packages required.
