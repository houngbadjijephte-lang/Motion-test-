"""0. DECOR, under the eight scenes for the whole film (tools/gen/film.py): the studio ground and its floating tiles,
white and bleu nuit, out of focus. One continuous camera: the tiles rise slowly from the first frame to the last, the
far ones slower and softer than the near ones (parallax), and nothing behind jumps at a cut. The tiles keep to the edges
and the bottom of the frame, around the words box; the scenes draw on a transparent ground above them."""
from look import TILE, TILE_DARK, studio_css

# (left, top, size, dark, blur px, rise px/s): near tiles sharper and faster, far ones softer and slower
TILES = [
    # left edge, about 650 px apart, so that three show at a time
    (-150, 380, 260, True, 6, 9), (-170, 1050, 290, False, 9, 6), (-130, 1700, 250, True, 5, 11),
    (-160, 2350, 280, False, 8, 7),
    # right edge
    (905, 240, 240, False, 6, 10), (890, 880, 270, True, 8, 7), (915, 1500, 230, False, 5, 12),
    (890, 2150, 270, True, 8, 8),
    # far, at the top and the bottom
    (740, 10, (330, 210), True, 10, 3), (150, 1560, 300, False, 11, 4), (620, 1640, 280, False, 11, 4),
]


def build(s):
    sid = s["id"]
    css = studio_css(sid) + f"    .{sid}-tile {{ position: absolute; border-radius: 54px; }}\n"
    body = []
    for i, (x, y, size, dark, blur, _) in enumerate(TILES):
        w, h = size if isinstance(size, tuple) else (size, size)
        css += (f"    #{sid}-t{i} {{ left: {x}px; top: {y}px; width: {w}px; height: {h}px; {TILE_DARK if dark else TILE} "
                f"filter: blur({blur}px); }}\n")
        body.append(f'    <div class="{sid}-tile" id="{sid}-t{i}" data-layout-allow-overflow></div>')
    speeds = ", ".join(str(r[5]) for r in TILES)
    js = f"""      const RISE = [{speeds}];
      function scene(t) {{
        // the camera rises slowly over the whole film: each tile by its own speed, a steady drift
        RISE.forEach((v, i) => {{ $("t" + i).style.transform = `translateY(${{-v * t}}px)`; }});
      }}"""
    return css, "\n".join(body), js
