# SignVoice AI: Plan

## Goal

Deaf, mute and speech-impaired users ke liye four directions:

1. Voice → Text
2. Text → Voice
3. Sign → Voice
4. Voice → Sign

Jarvis style UI with glass and neumorphism effects. Simple, readable, WCAG-friendly.

## Chunks

| Chunk | Scope | Status |
|---|---|---|
| 1 | `jarvis.html`: Jarvis UI, Voice → Text, Text → Voice, SOS, saved transcript | Done |
| 2 | Sign → Voice: webcam, MediaPipe hand landmarks, A-Z KNN using `models/az_dataset.json` | Next |
| 3 | Voice → Sign: text letters into fingerspelling animation | After chunk 2 |
| 4 | WLASL-100 words (Option B) | Only if time allows |

## Acceptance tests (chunk 1)

1. Start listening, then speak. The words appear in the transcript.
2. Text → Voice: type, press Bolo. Speech plays and a transcript entry is added.
3. Emergency SOS speaks "Emergency! Please help me immediately!".
4. Reload the page. The transcript is still there.
5. Mic blocked: a clear message appears and text mode still works.
6. At 375px width the layout does not break.
7. With reduced motion on, the animations stop.

## Risks

- Live speech needs Chrome or Edge and an internet connection.
- Urdu or Turkish voice may not be installed on the device.
- Mic needs Live Server or HTTPS. Opening the file directly may block it.

## Not in chunk 1

Sign recognition, voice-to-sign animation, WLASL words, custom signs, full Urdu RTL layout.
