# REVIEW — JLOG FLY, Engine Bag World Tour, 35 s

Read this before changing anything. The film follows the approved bible, the music sync (« Lonely at the Top », 105 BPM,
montée version) and the nine storyboard frames. Every cut is on a downbeat: 2.99, 5.27, 9.84, 18.99, 25.84, 28.13 s.

## How it is built

- Seven scenes in `compositions/`. Shots 4, 5 and 6 of the storyboard share one scene, `gallery.html`, so the rounded
  frame persists through the eight views and the four night clips and widens into the card instead of cutting.
- Every scene has the same small engine (`tools/engine.js`, stamped in by `python3 tools/stamp_engine.py`): a lens that
  carries the seams (whip left with directional blur, or a pull back with blur) and a world that carries the camera.
  Edit `engine.js`, then re-stamp; never edit the stamped block in one scene only.
- The tour map is a pre-drawn dot matrix (`tools/map.cjs` writes `assets/tour/map.png` and `map.json`), the same
  Mercator projection as the storyboard; the route and the twelve cities are written in `tour.html`.

## Creative calls

- The blades spin only in shot 8, on `bag-face` (seen almost face on): a rotating copy of the photo under a soft round
  mask that stops inside the lip, five copies averaged per frame for the motion blur. The shot 2 view (`bag-day`) is a
  three-quarter view: rotating it would show the trick, so its turbine stays still.
- The match cut at 28.13 s: the real turbine plunges to x2.3 on its hub, and the poster's blade disc enters at the same
  size (x7.3), settles at x8.2 in 0.32 s, holds to the next beat, then pulls back in two beats (28.70 → 29.84 s) to the
  whole poster. At x8.2 the poster jpg is upscaled about 3x: it reads soft for that half second.
- The logo's end (sweep, lockup, JLOG FLY) is tightened to land before the drop at 2.99 s; JLOG FLY is on screen 0.3 s
  there, and comes back under the card (17 s) and on the poster.
- After the stamp (32.70 s) the poster holds with a slow push x1 → x1.025, so the last 2.3 s are not a frozen frame;
  GRAB YOUR CITY TICKET ON JLOGFLY.COM stays inside the frame.
- Small type was raised to the 28 px phone floor: the card's JLOG FLY and buttons, the tour's subtitle, city pill and
  ticket, and the SOLD OUT stamp (27 → 28 px).

## Measured, looked at, not checked

- Measured: `hyperframes check` (0 error), the seam gate on the 6 cuts (0 fail, 6 cut-grid warnings, see below).
- Renders (in `renders/`, kept out of git with the song): H.264 1920 x 1080, 30 fps, 1050 frames, 35.0 s, AAC 48 kHz
  stereo. `jlog-engine-bag-world-tour-35s.mp4` (montée) −14.0 LUFS, −1.4 dBFS peak; `…-directe.mp4` −14.0 LUFS,
  −1.6 dBFS (same picture, the song one bar later: the beat drops at 0.70 s); `…-sans-musique.mp4` strikes and
  stamp only, −1.5 dBFS. First strike sound at 30.41 s, the stamp at 32.70 s, as in the score.
- Looked at: 50 frames across the film (every scene, every cut, the plunge and the match cut frame by frame), and
  12 frames pulled from the rendered MP4, which match the previews.
- Not checked: the sound was measured, not heard; the strikes and the stamp are synced from the score's cue list.

## Weakest shot, and what I would change with more time

- The tour's Africa leg: Lagos, Cotonou, Abidjan and Accra are within 80 px of each other on the map, so the camera
  barely moves for four beats and the rings overlap; only the pill and the ticket glow say a new city. With more time:
  a push-in on the Gulf of Guinea for those four beats, then the pull-out into the Seoul hop.

## Warnings kept on purpose

- `cut-grid` on all six seams: the cuts are on the song's downbeats at 105 BPM, which fall between 30 fps frames; the
  picture changes on the next frame, at most 33 ms after the beat.
- `line_unread` on the echoes (the blue and plum copies of J, R, ENGINE BAG, CHOOSE YOUR CITY): they are trails of the
  white word, which holds.
- `nested_media_start_basis_ambiguous` on the four night clips: their `data-start` is local to the gallery scene, as
  intended.
- `duplicate_media_discovery_risk`: the echo and blade copies reuse the same image on purpose.
