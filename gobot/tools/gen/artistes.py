"""2. ARTISTES, in the look of the reference videos (tools/gen/look.py): the six official visuals as cards on a
carousel in the studio, the current one large and sharp, its neighbours smaller and out of focus at the edges; a slide
every 3 beats, an iOS page control under it. Then the six cards fly into a grid of six tiles under « Et ce n'est pas
fini. » (brief, scene 2). Each visual is cropped above its sponsor band (and the TikTok watermark in it)."""
from kit import CX, NUIT, ROUGE
from look import CARD_SHADOW, accent, ground_css, tiles, title, title_css

ARTISTES = [("1-l2b", "L2B"), ("2-triangle-des-bermudes", "Triangle des Bermudes"), ("3-offset", "Offset"),
            ("4-rick-ross", "Rick Ross"), ("5-tiakola", "Tiakola"), ("6-niska", "Niska")]
# 1600 x 2000 visuals at 660 px: 742 px shows the top 90 %, above every sponsor band (91 %)
CARD_W, CARD_H = 660, 742
CARD_L, CARD_T = CX - CARD_W // 2, 768 - CARD_H // 2     # centred in the words box (288 to 1248 px)
SIDE, NEXT, FAR = 0.78, 627, 520                          # a neighbour's scale, its offset, then each further one
GRID = 220 / CARD_W                                       # the grid's tiles: 220 px wide, 3 columns, 2 rows
GRID_L, GRID_T, GRID_G = CX - (3 * 220 + 2 * 24) // 2, 560, 24
DOT, GAP = 14, 18


def build(s):
    sid = s["id"]
    n = len(ARTISTES)
    pill_w = n * DOT + (n - 1) * GAP + 44
    tcss, tbody = tiles(sid, [
        ("k1", -170, 300, 250, False, 7, ""),
        ("k2", 930, 250, 220, True, 6, ""),
        ("k3", -120, 1320, 280, True, 9, ""),
        ("k4", 880, 1300, 300, False, 9, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    .{sid}-card {{ position: absolute; left: {CARD_L}px; top: {CARD_T}px; width: {CARD_W}px; height: {CARD_H}px;
      overflow: hidden; border-radius: 54px; transform-origin: 0 0; box-shadow: {CARD_SHADOW}; background: #fff; }}
    .{sid}-card img {{ position: absolute; left: 0; top: 0; width: {CARD_W}px; display: block; }}
    #{sid}-pill {{ position: absolute; left: {CX - pill_w // 2}px; top: {CARD_T + CARD_H + 44}px; width: {pill_w}px; height: 44px;
      border-radius: 22px; background: rgba(27, 42, 92, 0.08); }}
    #{sid}-fini {{ z-index: 30; }}
    .{sid}-dot {{ position: absolute; top: 15px; width: {DOT}px; height: {DOT}px; border-radius: 50%; background: {NUIT}; }}
"""
    body = [tbody]
    body += [f'    <div class="{sid}-card" id="{sid}-a{i}"><img src="assets/artistes/{f}.jpg" alt="{name}" /></div>'
             for i, (f, name) in enumerate(ARTISTES)]
    dots = "".join(f'<div class="{sid}-dot" id="{sid}-d{i}" style="left: {22 + i * (DOT + GAP)}px"></div>' for i in range(n))
    body.append(f'    <div id="{sid}-pill">{dots}</div>')
    body.append(title(sid, "fini", f"Et ce n'est<br />pas {accent('fini.')}", 330))
    js = f"""      const N = {n}, A = (i) => tb(4 + 3 * i), END = tb(21);  // beat 4 = 4.191 s, then every 3 beats; Niska 2 beats
      const CL = {CARD_L}, CT = {CARD_T}, CW = {CARD_W}, CH = {CARD_H};
      // where card i sits on the carousel when card c is in front (c may be between two cards, during a slide)
      function onCarousel(i, c) {{
        const d = i - c, a = Math.min(1, Math.abs(d)), s = 1 - (1 - {SIDE}) * a;
        const x = Math.sign(d) * (a * {NEXT} + Math.max(0, Math.abs(d) - 1) * {FAR});
        return [CL + CW / 2 + x - CW * s / 2, CT + CH / 2 - CH * s / 2, s, 10 * a];
      }}
      function scene(t) {{
        let c = 0;                                       // a slide of 0.32 s on each artist's beat
        for (let i = 1; i < N; i++) c += EZ.o3(seg(t, A(i), A(i) + 0.32));
        const enter = EZ.o3(seg(t, 0, MOVE));            // the first card zooms in on the cut
        for (let i = 0; i < N; i++) {{
          const [x, y, s, b] = onCarousel(i, c);
          // after the last artist, every card flies to its tile of the grid, the one in front first
          const g = EZ.o3(seg(t, END + 0.05 * (N - 1 - i), END + 0.05 * (N - 1 - i) + 0.6));
          const gx = {GRID_L} + (i % 3) * (220 + {GRID_G}), gy = {GRID_T} + Math.floor(i / 3) * ({round(CARD_H * GRID)} + {GRID_G});
          const k = lerp(s, {GRID:.5f}, g) * (i === 0 ? lerp({0.96}, 1, enter) : 1);
          const el = $("a" + i);
          el.style.transform = `translate(${{lerp(x, gx, g) - CL}}px, ${{lerp(y, gy, g) - CT}}px) scale(${{k}})`;
          el.style.filter = b * (1 - g) > 0.05 ? `blur(${{b * (1 - g)}}px)` : "none";
          el.style.opacity = i === 0 ? enter : 1;
          el.style.zIndex = String(20 - Math.round(Math.abs(i - c)));
          const d = $("d" + i), on = Math.abs(i - c) < 0.5;
          d.style.background = on ? "{ROUGE}" : "{NUIT}";
          d.style.opacity = on ? 1 : 0.25;
        }}
        $("pill").style.opacity = t < END ? enter : 1 - EZ.o3(seg(t, END, END + 0.25));
        show($("fini"), t, END, Infinity, "slide");    // « Et ce n'est pas fini. »
        const push = EZ.io2(seg(t, 0, D));               // the tiles drift slowly: depth
        $("k1").style.transform = `translateY(${{-30 * push}}px)`;
        $("k2").style.transform = `translateY(${{-20 * push}}px)`;
        $("k3").style.transform = `translateY(${{-40 * push}}px)`;
        $("k4").style.transform = `translateY(${{-26 * push}}px)`;
      }}"""
    return css, "\n".join(body), js
