"""2. ARTISTES, on blanc: the six official visuals, one at a time, a clean cut every 3 beats, then « Et ce n'est
pas fini. » alone (brief, scene 2). Each visual is cropped above its sponsor band (and the TikTok watermark in it)."""
from kit import CX, NUIT, ROUGE, red, words

ARTISTES = [("1-l2b", "L2B"), ("2-triangle-des-bermudes", "Triangle des Bermudes"), ("3-offset", "Offset"),
            ("4-rick-ross", "Rick Ross"), ("5-tiakola", "Tiakola"), ("6-niska", "Niska")]
CARD_W, CARD_H, CARD_TOP = 800, 900, 320  # 1600 x 2000 visuals: 900 px shows the top 90 %, above every sponsor band (91 %)
DOT, GAP = 18, 22


def build(s):
    sid = s["id"]
    dots_w = len(ARTISTES) * DOT + (len(ARTISTES) - 1) * GAP
    css = f"""    .{sid}-card {{ left: {CX - CARD_W // 2}px; top: {CARD_TOP}px; width: {CARD_W}px; height: {CARD_H}px; overflow: hidden; border-radius: 24px; }}
    .{sid}-card img {{ position: absolute; left: 0; top: 0; width: {CARD_W}px; display: block; }}
    .{sid}-dot {{ top: {CARD_TOP + CARD_H + 48}px; width: {DOT}px; height: {DOT}px; border-radius: 50%; background: {NUIT}; }}
"""
    body = [f'    <div class="abs {sid}-card" id="{sid}-a{i}"><img src="assets/artistes/{f}.jpg" alt="{name}" /></div>'
            for i, (f, name) in enumerate(ARTISTES)]
    body += [f'    <div class="abs {sid}-dot" id="{sid}-d{i}" style="left: {CX - dots_w // 2 + i * (DOT + GAP)}px"></div>'
             for i in range(len(ARTISTES))]
    body.append(words(sid, "fini", "titre", f"Et ce n'est<br />pas {red('fini.')}", 560))
    js = f"""      const N = {len(ARTISTES)}, A = (i) => tb(4 + 3 * i), END = tb(21);  // beat 4 = 4.191 s, then every 3 beats; Niska 2 beats
      function scene(t) {{
        for (let i = 0; i < N; i++) {{
          show($("a" + i), t, A(i), i < N - 1 ? A(i + 1) : END, i ? "cut" : "zoom");
          const d = $("d" + i);                       // the six dots: the current one in red
          d.style.opacity = t < END ? (t >= A(i) && (i === N - 1 || t < A(i + 1)) ? 1 : 0.15) : 0;
          d.style.background = d.style.opacity === "1" ? "{ROUGE}" : "{NUIT}";
        }}
        show($("fini"), t, END, Infinity, "slide");    // « Et ce n'est pas fini. » alone
      }}"""
    return css, "\n".join(body), js
