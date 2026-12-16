"""7. PASS, in the look of the reference videos (tools/gen/look.py): three white cards floating in the studio, like
products in an app, Standard, Premium, VIP, each with its bracelet and its name at the top (above 840 px, clear of
TikTok's rail), one per beat; then « À toi de choisir. » (brief, scene 7; bible, « Bracelets »). The Premium stays on
white. The prices wait for the client's confirmation."""
from kit import BOX_L, BOX_W
from look import CARD_SHADOW, accent, ground_css, tiles, title, title_css

BR_W, BR_H, BR_BOX = 1400, 1000, (269, 194, 1130, 879)  # every assets/bracelet/original-*.png, same framing
PASS = [("standard", "Standard"), ("premium", "Premium"), ("vip", "VIP")]
CARD_W, CARD_H, CARD_T, GAP = 236, 340, 560, 30
RING_W = 196


def build(s):
    sid = s["id"]
    k = RING_W / (BR_BOX[2] - BR_BOX[0])
    w, h = round(BR_W * k), round(BR_H * k)
    rx, ry = (BR_BOX[0] + BR_BOX[2]) / 2 * k, (BR_BOX[1] + BR_BOX[3]) / 2 * k
    left0 = BOX_L + (BOX_W - 3 * CARD_W - 2 * GAP) // 2
    tcss, tbody = tiles(sid, [
        ("k1", -150, 330, 240, True, 7, ""),
        ("k2", 920, 300, 220, False, 6, ""),
        ("k3", -140, 1080, 280, False, 9, ""),
        ("k4", 880, 1040, 290, True, 9, ""),
        ("k5", 260, 1380, 320, False, 12, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    .{sid}-card {{ position: absolute; top: {CARD_T}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 48px;
      background: linear-gradient(160deg, #FFFFFF, #F1F3F8); box-shadow: {CARD_SHADOW}; }}
    .{sid}-nom {{ position: absolute; left: 0; top: 34px; width: 100%; text-align: center; font-weight: 600; font-size: 40px; }}
    .{sid}-br {{ position: absolute; left: {round(CARD_W / 2 - rx)}px; top: {round(CARD_H * 0.62 - ry)}px; width: {w}px; height: {h}px; }}
    .{sid}-br img {{ width: 100%; height: 100%; display: block; }}
"""
    body = [tbody]
    for i, (f, name) in enumerate(PASS):
        body.append(f'    <div class="{sid}-card" id="{sid}-c{i}" style="left: {left0 + i * (CARD_W + GAP)}px">'
                    f'<div class="{sid}-nom">{name}</div>'
                    f'<div class="{sid}-br"><img src="assets/bracelet/original-{f}.png" alt="Le bracelet {name}" /></div></div>')
    body.append(title(sid, "titre", f"À toi de<br />{accent('choisir.')}", 330))
    js = """      function scene(t) {
        const push = EZ.io2(seg(t, 0, D));
        for (let i = 0; i < 3; i++) {                     // one card per beat from bar 19, then they float, out of step
          const c = $("c" + i);
          show(c, t, tb(76 + i), Infinity, "slide");
          c.style.transform += ` translateY(${Math.sin(t * 1.9 + i * 2.1) * 8}px) scale(${lerp(0.98, 1.04, push)})`;
        }
        show($("titre"), t, tm(20), Infinity, "slide");   // bar 20: « à toi de choisir »
        for (const [k, v] of [["k1", -30], ["k2", -24], ["k3", -42], ["k4", -30], ["k5", -50]]) $(k).style.transform = `translateY(${v * push}px)`;
      }"""
    return css, "\n".join(body), js
