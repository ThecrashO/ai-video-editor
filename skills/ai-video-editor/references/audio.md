# SFX + BGM for every edit

Every preview and final requires instrumental BGM. SFX are optional. Start with no effects. Add a short, subtle cue only when it clarifies a key action, reveal or transition. Leave quiet gaps. Never loop ticks or beeps, or automatically accent each word, message, beat or cut. Treat style and storyboard cues as suggestions. Remove any cue whose absence makes no difference. Prefer newly created original audio. Otherwise use only authorized local assets verified for this use, keep license and attribution records, and never promise zero claims. Duck music under speech. Listen through the mix and report music source and actual SFX times, or “no SFX”. Missing BGM makes the edit incomplete.

## Audio workflow

1. Listen to the actual source first. Protect speech and natural ambience. Identify existing music and effects. If an existing layer is appropriate and cleared, count it once. Never stack beds. If unverified music is baked into speech, ask for a clean track or use a permitted separation workflow and check the result.
2. Prefer an original instrumental and an original short effect created for the cut. Use the available audio generation tool, or the style's own original synthesis where specified. Describe mood, instruments and pacing from the footage. Avoid recognizable songs, borrowed melodies and artist imitation. Do not download protected tracks or assume “no copyright” in a title is proof.
3. If using an authorized local or connected asset, verify the actual terms cover the intended platforms, commercial use if relevant, audiovisual synchronization and editing. Keep creator, source, license/version, proof/date, attribution text and restrictions privately. Include required credit in the delivery notes. Skip uncertain assets. Do not publish raw client or licensed audio in this repo.
4. Choose the cue after picture lock. Only accent a meaningful movement or confirmed action. Favor subtle accents and avoid meme drops. Use a separate instrumental without vocals. Keep speech intelligible. Check for abrupt loops, end clicks, clipped peaks, pumping and masked words. Listen on headphones and a phone when available.
5. Return a note with BGM origin, SFX origin and output timestamp, any credits and remaining checks. Original production can reduce risk. Automated claims remain possible. Never auto-approve an incomplete test.

## Local mixer

From the repository root, with a private cut and two prepared audio files:

```sh
python skills/ai-video-editor/scripts/mix.py private/cut.mp4 private/bed.wav private/whoosh.wav private/preview.mp4 --at 0.15 --music-db -21 --sfx-db -15
```

Use FFmpeg and ffprobe on PATH. The tool copies the video stream, uses the first source audio stream if present, loops the bed, fades the edges, ducks against source audio, delays one effect by output seconds, limits peaks and writes stereo AAC. Gains are starting adjustments, not loudness targets. Use a seamless loop or a bed long enough for the cut. For multiple cues use a prepared effects stem with --at 0. Existing source noise can also trigger ducking. Input checks cannot replace listening or verify licenses.

## TEST-EDIT choices

Skip any suggested effect that adds no information. For a music-only mix, omit the effects layer.

1. One short airy whoosh on the opening hook only. Use a light, syncopated instrumental pulse with space for consonants.
2. One soft air sweep on the establishing cut. Use a spacious, slowly evolving instrumental pad beneath room tone.
3. Time a short movement sweep and a restrained landing accent to the action. Use a minimal rhythmic instrumental that follows the ramp.
4. Sync a soft shimmer to the first gold keyword. Use warm, sparse instrumental keys with a gentle pulse.
5. Place one soft click on the decisive on-screen action or a subtle title cue if no click is shown. Use unobtrusive instrumental plucks.
6. Use one very soft chapter-opening cue and a low, steady instrumental bed. Keep pauses and room tone natural.
7. Use one truthful synced product sound or a subtle reveal accent. Use clean instrumental percussion with a clear finish.
8. Use a reversed movement sweep into the forward reveal. Keep a quiet forward instrumental groove under the dialogue.

## Private delivery record

- BGM origin and intended use, proof or original creation notes
- SFX origin and cue time, required credits
- Speech, sync, phone playback and end fade checks, actual limitations
