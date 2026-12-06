# REVIEW — ZEROH MOVA, Zéro excuse, zéro doute (aperçu, 0 – 11,5 s)

Read this before changing anything. The film follows the approved bible, the approved storyboard and the music cut
on « FINIS-LES » (La Fève, 144 BPM, from 0:15 of the song: `music/sync.py`, `music/score.json`). This build is the
preview the person asked to validate first: shots 1 to 4, 0 to 11.5 s, built as the film's first scenes, so the rest
of the film is added after them without redoing them. Film time of beat k = 19 + (k − 64) × 0.41665 s.

## How it is built

- Four scenes in `compositions/`, one per shot: `figure.html` (0 – 2.75), `excuse.html` (2.75 – 5.67),
  `doute.html` (5.67 – 9.0), `couleurs.html` (9.0 – 11.5). `index.html` holds only the scene hosts and the music
  (`assets/music.wav`, written by `music/sync.py`; the recording is not committed).
- Every scene has the same small engine (`tools/engine.js`, stamped in by `python3 tools/stamp_engine.py`): eases,
  keyed paths, the song's beats (`beatT`, `kick`), a lens that carries the seams (whip LEFT with directional blur),
  a world for the camera, and `trail()`, which draws a model and its four colour echoes. Edit `engine.js`, then
  re-stamp; never edit the stamped block in one scene only.
- The echoes are the cutout's silhouette in one flat colour (`.echo`: a div whose mask is the cutout PNG), nearest
  first. Each replays the model's path 0.04 s later and sits 26 – 30 px further back; on every beat the gap
  stretches to 2.4 times, then settles in 0.15 s. No CSS or SVG filter touches a photo.
- The logo figure is the brand's own strokes (`assets/logo/figure-lines.json`), drawn stroke by stroke, always orange.

## Seams (`ledger.json`, the current is LEFT)

| Cut | From → to | Technique | Gate |
| --- | --- | --- | --- |
| 2.7507 | figure → excuse | cut-the-curve LEFT: the figure skates out at 2440 px/s, the model in red comes in at 1895 px/s | PASS (speed 0.78) |
| 5.6672 | excuse → doute | whip LEFT, 700 px, 0.42 s each side, 36 px directional blur | PASS (speed 1.01) |
| 9.0004 | doute → couleurs | morph: the pipette's red disc, still growing, is the next scene's ground | PASS (Δpos 0, Δsize 2.6 %) |

`node ../.claude/skills/motion-doctrine/scripts/seam-gate.mjs verify --ledger ledger.json --project .` passes with
three `cut-grid` warnings: the cuts sit on the song's beats, not on the 30 fps grid, which is accepted.

## Creative calls

- Frame 0 is not black: the figure's first strokes are already drawn.
- During the whip from the desert to the sea, the landscape climbs (the desert's horizon, 1135 px, reaches the sea's
  line, 707 px) while the model stays: lifting her showed the bottom edge of the cutout. A mirrored copy of the
  desert continues it to the right, so the 700 px slide never shows the edge of the plate.
- The pipette lands on the plain red of the jacket, under the « Zeroh » script (560, 1440), not on the embroidery.
  Its disc grows with an in-out ease: it covers the frame from 8.80 s, a red beat while the song holds its 808, and
  is still growing, slowly, at the cut, where the bands sweep it on the 808's return (9.0).
- The bands: one set per beat (9.0, 9.42, 9.83, 10.25, 10.67, 11.08), six bands of 320 px, three colour layers per
  set (orange, rose vif, orange, rouge, orange, bleu on top), top first on even sets, bottom first on odd ones.
- On 11.29 the orange is back in one frame and closes onto the horizon line; it is still closing at 11.5, where
  shot 5 opens on that line with the sea behind it.

## Known and accepted

- `outside_safe_zone` warnings on ZÉRO / EXCUSE / DOUTE: the words are 140 px Syne ExtraBold at left 72 px, tops
  300 and 426, wider than the TikTok side margins. Accepted with the storyboard; to revisit if the platform crop
  hides a letter.
- The boy's echoes spread far behind him while he accelerates out (9.7 – 10.0 s): a trail, by design.
