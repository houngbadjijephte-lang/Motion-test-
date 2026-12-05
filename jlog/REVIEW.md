# REVIEW — JLOG FLY, Engine Bag World Tour, 35 s

Read this before changing anything. The film follows the approved bible, the music sync (« Lonely at the Top », 105 BPM,
montée version) and the nine storyboard frames. Every cut is on a downbeat: 2.99, 5.27, 9.84, 18.99, 25.84, 28.13 s.

## How it is built

- Seven scenes in `compositions/`. Shots 4, 5 and 6 of the storyboard share one scene, `gallery.html`, so the rounded
  frame persists through the twelve slides and widens into the card instead of cutting. Slide 0 is the whole 3D bag;
  slides 1 to 11 pair a model in JLOG clothes with the bag (left) and a part of the 3D bag (right).
- The bag is the 3D render of the poster, cut out of the first poster (`tools/cut3d.py`: its ground is a flat grey 176
  and its cast shadow a flat 141; the outline is smoothed and the bottom fades out over its last 90 px). The blades turn
  under a mask (`tools/blades.py`, `spinBlades` in the engine): copies of the render rotated about the hub by the angle
  modulo one blade (12.8 deg), five per frame for the motion blur.
- Every scene has the same small engine (`tools/engine.js`, stamped in by `python3 tools/stamp_engine.py`): a lens that
  carries the seams (whip left with directional blur, or a pull back with blur) and a world that carries the camera.
  Edit `engine.js`, then re-stamp; never edit the stamped block in one scene only.
- The tour map is a pre-drawn dot matrix (`tools/map.cjs` writes `assets/tour/map.png` and `map.json`), the same
  Mercator projection as the storyboard; the route and the ten cities of the new poster are written in `tour.html`.
- The models (`assets/models/`): the three product photos of jlogfly.com, the shooting photos the client sent, the
  TikTok carousels of @jlogtv (Miami, Washington DC, Paris) and three 0.8 s cuts of the two Place Vendome videos.

## Creative calls

- The blades turn where they carry a meaning: slides 8 to 11 (150, 350, 700, 1000 deg/s), the tour (a steady turn plus
  the distance flown, so every hop spins them up), CHOOSE YOUR CITY (120 to 1100 deg/s into the plunge) and the poster.
- The match cut at 28.13 s: the 3D turbine plunges to x3.2 on its hub; the poster cuts in on the same hub at the same
  size (the sharp cutout laid over the poster's own bag, x4.17), carries on to x5.2 in 0.3 s so the first frames move at
  0.68 of the plunge's speed, holds to the next beat, then pulls back in two beats to the whole poster. The overlay's
  blades slow from 1100 deg/s to rest in 0.55 s on a whole number of blades, so it lands on the poster's own picture.
- The models come with the scroll, as asked: from the first press of the arrow every slide shows the clothes and the
  bag together, and the 3D bag stays alone in the intro, the title, the card, CHOOSE YOUR CITY and the poster, so it
  remains the hero. In the tour the models' photo from Washington, Miami and Paris pops beside the city, pinned to the
  map, and leaves with the camera on the next hop.
- The logo's end (sweep, lockup, JLOG FLY) is tightened to land before the drop at 2.99 s; JLOG FLY is on screen 0.3 s
  there, and comes back under the card (17 s) and on the poster.
- After the stamp (32.70 s) the poster holds with a slow push x1 → x1.025, so the last 2.3 s are not a frozen frame.
  The new poster as sent has no GRAB YOUR CITY TICKET ON JLOGFLY.COM line: asked the client for the full version.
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

- The 3D bag is one view of one render: every slide crops the same pose, and the bag never turns. With the 3D file,
  real turntable views (back, top, the turbine face on) would make the gallery's right panels richer.
- The tour cards in Washington and Paris hold still for about 0.27 s before the hop carries them off: they read as a
  flash of the place, not as a photo to look at. Giving those cities a second beat would cost the Seoul hop its speed.

## Warnings kept on purpose

- `cut-grid` on all six seams: the cuts are on the song's downbeats at 105 BPM, which fall between 30 fps frames; the
  picture changes on the next frame, at most 33 ms after the beat.
- `line_unread` on the echoes (the blue and plum copies of J, R, ENGINE BAG, CHOOSE YOUR CITY): they are trails of the
  white word, which holds.
- `nested_media_start_basis_ambiguous` on the three Place Vendome clips: their `data-start` is local to the gallery
  scene, as intended.
- `duplicate_media_discovery_risk`: the echo and blade copies reuse the same image on purpose.
- The seam gate's Z-sign scan on the poster seam looks at `#poster-img` only (`scanRoot`): the rotating blade copies
  over it change their bounding box with the angle, which the scan would read as a scale change.
