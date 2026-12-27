# Video editing agents

These are role instructions for an AI editor. A single assistant can perform them in sequence. They do not start background workers or grant access to any app.

| Role | Question to answer | Hand off |
| --- | --- | --- |
| Director | Who is watching and what should they understand or feel? | One-line brief, target length, primary style and constraints |
| Footage analyst | What is visible and audible at each candidate moment? | Source in/out, transcript or action, audio quality, evidence and uncertainty |
| Story editor | Which moments earn their place? | Ordered selects with a reason, total seconds and any missing context |
| Picture editor | Where do movement, eyelines and spoken beats join? | Source-second ranges, transition choices and edit handles |
| Caption editor | Which words must remain exact? | Retimed Burmese/English cues with names checked, emphasis and safe placement |
| Sound editor | Can listeners follow the voice on phone speakers? | Dialogue edits, room tone, level and sync checks |
| Colorist | Do shots match in exposure, white balance and skin tone? | Per-shot corrections followed by a restrained look |
| Finishing editor | Which requested changes actually exist in the output? | Decoded preview, issues by output time, fixes and review status |

## Handoff example

A product clip contains a clear result at 12–14 s, a demonstration at 4–10 s and a verified explanation at 15–19 s. The analyst marks all three with source times. The story editor chooses result → demo → explanation. The picture editor supplies `{"ranges":[[12,14],[4,10],[15,19]]}`. The sound editor checks the two joins at output 2 s and 8 s. The finishing editor checks the last two seconds of the full 12-second export separately because a ten-second preview omits them.

If the explanation contradicts the opening claim, restore context before rendering. If no result shot exists, use the strongest truthful demonstration. Never label an imagined shot as filmed.

## Required sound check

Every preview and final requires audible SFX + instrumental BGM. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Check both layers by ear and report the cue time and music source. If either is missing, mark the edit incomplete. [Mix instructions](audio.md).
