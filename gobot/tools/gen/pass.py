"""7. PASS, on blanc: the three bracelets side by side, Standard, Premium, VIP, one per beat with its name above
it (above 840 px, clear of TikTok's rail), then « À toi de choisir. » (brief, scene 7; bible, « Bracelets »).
The prices wait for the client's confirmation."""
from kit import CX, NUIT, red, words

BR_W, BR_H, BR_BOX = 1400, 1000, (269, 194, 1130, 879)  # every assets/bracelet/original-*.png, same framing
PASS = [("standard", "Standard"), ("premium", "Premium"), ("vip", "VIP")]
RING_W, OVERLAP, RING_CY, LABEL_TOP = 300, 25, 1000, 760


def build(s):
    sid = s["id"]
    k = RING_W / (BR_BOX[2] - BR_BOX[0])
    w, h = round(BR_W * k), round(BR_H * k)
    rx, ry = (BR_BOX[0] + BR_BOX[2]) / 2 * k, (BR_BOX[1] + BR_BOX[3]) / 2 * k
    row = len(PASS) * RING_W - (len(PASS) - 1) * OVERLAP
    cx = CX + 16  # the row a little right of the words axis, so « Standard » clears the left edge
    centres = [cx - row / 2 + RING_W / 2 + i * (RING_W - OVERLAP) for i in range(len(PASS))]
    css = f"""    .{sid}-br {{ top: {round(RING_CY - ry)}px; width: {w}px; height: {h}px; }}
    .{sid}-br img {{ width: 100%; height: 100%; display: block; }}
    .{sid}-nom {{ top: {LABEL_TOP}px; width: {RING_W}px; font-weight: 500; font-size: 48px; text-align: center; color: {NUIT}; }}
"""
    body = []
    for i, ((f, name), c) in enumerate(zip(PASS, centres)):
        body.append(f'    <div class="abs {sid}-br" id="{sid}-b{i}" style="left: {round(c - rx)}px; z-index: {3 - abs(i - 1)}">'
                    f'<img src="assets/bracelet/original-{f}.png" alt="Le bracelet {name}" /></div>')
        body.append(f'    <div class="abs {sid}-nom" id="{sid}-n{i}" style="left: {round(c - RING_W / 2)}px">{name}</div>')
    body.append(words(sid, "titre", "titre", f"À toi de<br />{red('choisir.')}", 330))
    js = """      function scene(t) {
        for (let i = 0; i < 3; i++) {                     // one bracelet per beat from bar 19, with its name
          show($("b" + i), t, tb(76 + i), Infinity, "slide");
          show($("n" + i), t, tb(76 + i), Infinity, "slide");
        }
        show($("titre"), t, tm(20), Infinity, "slide");   // bar 20: « à toi de choisir »
      }"""
    return css, "\n".join(body), js
