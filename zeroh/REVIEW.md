# REVIEW — ZEROH MOVA, Zéro excuse, zéro doute (film, 0 – 30 s)

Read this before changing anything. The film follows the approved bible, the approved storyboard and the music cut
on « FINIS-LES » (La Fève, 144 BPM, from 0:15 of the song: `music/sync.py`, `music/score.json`). Shots 1 to 4
(0 – 11.5 s) are the approved preview, unchanged; shots 5 to 9 (11.5 – 30 s) continue them. Film time of beat k =
19 + (k − 64) × 0.41665 s.

## How it is built

- Nine scenes in `compositions/`, one per shot:

  | Shot | Scene | Time (s) |
  | --- | --- | --- |
  | 1 | `figure.html` | 0 – 2.75 |
  | 2 | `excuse.html` | 2.75 – 5.67 |
  | 3 | `doute.html` | 5.67 – 9.0 |
  | 4 | `couleurs.html` | 9.0 – 11.5 |
  | 5 | `bande.html` | 11.5 – 15.67 |
  | 6 | `manif.html` | 15.67 – 19.0 |
  | 7 | `figures.html` | 19.0 – 22.33 |
  | 8 | `slogan.html` | 22.33 – 25.67 |
  | 9 | `fin.html` | 25.67 – 30.0 |

  `index.html` holds only the scene hosts and the music (`assets/music.wav`, written by `music/sync.py`, already
  faded from 28.58 s and with the click on the press; the recording is not committed).
- Every scene has the same small engine (`tools/engine.js`, stamped in by `python3 tools/stamp_engine.py`): eases,
  keyed paths, the song's beats (`beatT`, `kick`), a lens that carries the seams, a world for the camera, and
  `trail()`, which draws a model or a word and its colour echoes. Edit `engine.js`, then re-stamp; never edit the
  stamped block in one scene only. Scene code must not redeclare the engine's names (`cl`, `world`, `lens`, `$`...).
- Scenes 5 to 9 are written by `tools/gen/bande.py`, `tools/gen/manif_figs.py` and `tools/gen/slogan_fin.py`. Edit
  the generator, run it, then re-stamp the engine: the generators rewrite their scene files whole.
- The echoes are the cutout's silhouette in one flat colour (`.echo`: a div whose mask is the cutout PNG). The
  duotones of shot 5 are pre-rendered images (`assets/duo/`). No CSS or SVG filter touches a photo.
- The logo figure is the brand's own strokes (`assets/logo/figure-lines.json`), drawn stroke by stroke, always
  orange; the eight figures of shot 7 are the brand's drawings traced to SVG (`assets/fig8svg/`), always orange.
- Fonts: Syne (titles, quote, the handle and the site's name at the end) and Anton (the slogan, `assets/fonts/Anton-latin.woff2`, OFL).

## Seams (`ledger.json`, the current is LEFT)

| Cut | From → to | Technique | Gate |
| --- | --- | --- | --- |
| 2.7507 | figure → excuse | cut-the-curve LEFT: the figure skates out, the model in red comes in at its speed | PASS (speed 0.78) |
| 5.6672 | excuse → doute | whip LEFT, 700 px, 0.42 s each side, 36 px directional blur | PASS (speed 1.01) |
| 9.0004 | doute → couleurs | morph: the pipette's red disc, still growing, is the next scene's ground | PASS (Δsize 2.6 %) |
| 11.5003 | couleurs → bande | morph: the orange band closing onto the horizon is the line the sea opens from | PASS (Δy 6.8 px) |
| 15.6668 | bande → manif | cut-the-curve LEFT: the night band crosses the cut | PASS (speed 1.38) |
| 19.0 | manif → figures | match cut on the sea; the drop's black bands sweep it | PASS (Δx 4.1 px) |
| 22.3332 | figures → slogan | cut-the-curve LEFT: the t-shirt leaves at speed, I FEEL comes in at the same speed | PASS (speed 0.99) |
| 25.6664 | slogan → fin | morph, chapter turn: the dive into the O's black inside pulls back and pans up into the o of @zeroh_mova | PASS (Δpos 0.6 px, Δsize 0.6 %) |

`node ../.claude/skills/motion-doctrine/scripts/seam-gate.mjs verify --ledger ledger.json --project .` passes all
eight seams with seven `cut-grid` warnings: the cuts sit on the song's beats, not on the 30 fps grid, which is
accepted.

## Creative calls

- Frame 0 is not black: the figure's first strokes are already drawn.
- During the whip from the desert to the sea, the landscape climbs while the model stays (lifting her showed the
  bottom edge of the cutout). A mirrored copy of the desert continues it to the right.
- The pipette lands on the plain red of the jacket (560, 1440), not on the embroidery; its disc covers the frame
  from 8.80 s and is still growing at the cut.
- Shot 4's bands: one set per beat (9.0 – 11.08), six bands of 320 px, three colour layers per set. On 11.29 the
  orange is back and closes onto the horizon line; shot 5 opens on that line (the curtain opens over 0.4 s).
- Shot 5: a strip of eight photos runs LEFT along the horizon, a base speed plus a surge on every beat; a colour band
  (orange, rose vif or pêche) between the cards; two cards turn orange duotone for the beat in which they cross the
  middle. On 15.25 the night band comes in from the right and pushes the strip out LEFT (cards, bands and line are
  gone by 15.60), so nothing disappears at the cut: only the sea and the band cross it.
- Shot 6: the quote comes word by word on the half-beats from 16.08 (Syne 80 px, its colours from the palette);
  « échouer. » slams in orange and bold on 18.58, where the song comes back.
- Shot 7: six black bands sweep the sea LEFT on the drop (19.0); the eight figures fall onto the half-beats, two
  columns; on 20.67 the skater (the logo's figure) moves to the centre at 1.9×, the others shrink. Then the black slides
  away and the t-shirt with the eight figures comes in from the right, and leaves LEFT at speed into the cut.
- Shot 8: I FEEL / THE / ZEROH (Anton 370 px) slam in from the right on beats 72, 73, 74, each word drawn with two
  colour echoes; the colours turn on every beat, all orange from 25.25. The cities row runs under them with the
  current city in orange; the trio rises with its echoes on 24.83. From 25.25 the camera dives into the O of ZEROH,
  exponentially, and the O's black inside fills the frame at the cut.
- Shot 9, the client's ending: the Instagram profile's grid, full frame on the orange, @zeroh_mova above it and
  zerohmova.com below it (Syne 800, 56 px). The nine photos are the profile's, in its order, in 3:4 tiles of 356 px
  with 6 px orange gaps, edge to edge (281.8 to 1718.2 px). The O's black inside pulls back into the o of
  @zeroh_mova: the disc stays centred where the dive left it while it is wider than the frame, then pans up to the
  o as it shrinks, and the camera's pull back brings the whole handle in, huge letters first; the solid o opens into
  the letter at 26.2. The rows come in from the right, the film's current, one per beat (26.50, 26.92, 27.33), like the
  strip of shot 5. zerohmova.com rises into the bottom band on 27.75; on the click in the music (28.17) it sinks 6 %
  and springs back, and a black line draws under it like a link. It holds to 30 s while the music fades.
  The film ends on the site's name, the call to action the client asked for.

## Versions

- `bash tools/versions.sh` cuts the 9:16 versions from `renders/zeroh-film.mp4`, frame-accurately, with the song cut
  at the same place (8 ms fade-in) or the sounds alone:
  - `zeroh-15s-9x16.mp4`: frames 457 → 900 (15.233 → 30 s, 14.77 s), from beat 55: the last photos, the manifesto,
    the drop, the figures, the slogan, the grid. The slogan is I FEEL THE ZEROH alone, fit for paid ads.
  - `zeroh-6s-9x16.mp4`: frames 720 → 900 (24.0 → 30 s), from beat 76: the slogan, the dive, the grid.
  - `zeroh-30s-9x16-sans-musique.mp4`: the film with `assets/sfx.wav` (whooshes, riser, click at their level in the
    film, written by `music/sync.py`), for adding the song in the app from 0:15.
- The site's loop is its own project, `site/` (its `assets` is a link to the film's): `site/index.html` and
  `site/compositions/boucle.html`, written by `tools/gen/boucle.py`. 1920 × 1080, 16 s, silent, no text: the eight
  photos of shot 5 on the sea, each on its own horizon, the orange line over them; a surge every 2 s moves the strip
  exactly one photo, so frame 480 is frame 0. Render it from `site/`, then encode for the web (H.264 CRF 24 and VP9
  CRF 36, no audio track, about 2.2 MB and 1 MB). Its check passes with one accepted `film_silent` warning.
  The loop does not use the film's engine.

## Known and accepted

- `outside_safe_zone` warnings:
  - ZÉRO / EXCUSE / DOUTE: 140 px words at left 72 px, wider than the TikTok side margins.
  - The slogan lines and their echoes, and the cities row: they are meant to fill the frame edge to edge.
  - @zeroh_mova (152 – 208 px) and zerohmova.com (1748 – 1804 px): the client's layout puts them above and below the
    grid, outside the band every platform leaves clear (288 – 1248 px). On TikTok and Reels the status bar and tabs
    can cover the handle and the caption can cover the site's name; keep the post's caption short.

  All are accepted with the storyboard and the client's ending; revisit them if a platform's interface hides a letter.
- The boy's echoes spread far behind him while he accelerates out (9.7 – 10.0 s): a trail, by design.
- Shot 9 opens on two or three black frames (25.60 – 25.67): the inside of the O, the morph's carrier. For about a
  third of a second the o of @zeroh_mova is solid black (the disc), then its counter opens.
