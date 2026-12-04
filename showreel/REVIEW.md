# REVIEW — « Tout est écrit en code. » (15 s, 1920×1080, 30 fps)

Delivered: `renders/tout-est-ecrit-en-code.mp4` — H.264 + AAC 48 kHz stereo, 15.000 s, 1.4 MB.

## Creative calls
- One carrier for the whole film: a single orange dot (caret → bouncing ball → curve rider → piano-roll
  playhead → final full stop). Each sentence ends when the dot lands as its period.
- The film proves its own claim: it shows its frames (chronophotograph of the bounce), its curves (an
  ease-in drawn in a curve editor, with the dot travelling along that exact ease) and its notes (the
  actual melody of the soundtrack, generated from `music/score.json`, lit as it sounds).
- Screen-print look: three flat inks (ink #121212, paper #EFEBE4, signal #FF4F12), Archivo Black display,
  no gradients/glow/texture. The ground hard-cuts ink/paper on every seam.
- Seams: cut-the-curve LEFT ×3, then UP once (the conclusion rises); payoff = in-scene inverse zoom
  anchored on the dot. All 4 seams pass `seam-gate` (direction, mid-motion, zero overlap, speed 0.82).
- Score composed and synthesised in Python (`music/compose.py`): 120 BPM, Am–F–C–G | Am–F | C(add9).
  Typing ticks, kick on every beat (the ball's bounces land on kicks), FM-bell melody in bars 4–5, riser,
  0.25 s of silence while the dot falls, impact on 12.0 s. Every hit lands one frame after its picture.
- Storylines not built: a generative 3D object assembling itself (more spectacle, less proof), and a pure
  kinetic-type montage (faster, but it would not show the music being made).

## Measured vs looked at
- Measured: `check` clean (one info: nowrap container overflow); `seam-gate` PASSED 0 fail/0 warn;
  audio on the rendered file: −14 LUFS integrated, true peak −4.5 dBTP, no clipping, strong onsets on
  every beat +0.03 s, silence 11.80–12.03 s, impact peak 12.03 s; ffprobe 1920×1080, 30 fps, 15.000 s.
- Looked at: key frames, the four seam strips, the phone-width sheet, decoded frames of the MP4.
- Not checked by anyone: how the music actually sounds. It was measured (spectrum, loudness, balance:
  ~40 % of energy under 150 Hz, the melody carries the level), never heard.

## Weakest shot / next pass
- Shot A (0–1.5 s): a single line of code on the ink ground is the quietest moment of the film, and the
  intro music sits ~8 dB under the rest. With more time: start typing on frame 0 and let the code line
  carry a second, dimmer line of context, or cold-open on the caret→dot pop.
- The signature line is small on a phone (40 px at 1080p); it is a quiet credit by design.

## Kept on purpose
- `container_overflow` (info): nowrap display lines measured wider than their auto-sized container; the
  text sits fully inside the 90 % action-safe area in every snapshot.
