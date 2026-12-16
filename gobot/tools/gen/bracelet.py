"""5. BRACELET, in the look of the reference videos (tools/gen/look.py): « Pas un ticket. » over a paper ticket
floating in the studio, struck in red; then, on the relaunch of bar 14, « Ton bracelet, livré. » and the mascot coming
in from the right with the Premium bracelet, standing on the studio floor (brief, scene 5).

The official mascot only exists giving a thumbs up: it is never redrawn, recoloured or flipped. Three ways to give
it the bracelet, chosen with GOBOT_F5 (a, b or c) for the storyboard options; a is the default:
  a. the bracelet in its lowered hand, as if it held it out;
  b. the bracelet large in front, the mascot behind it with its thumb up;
  c. the bracelet alone, large, without the mascot (the mascot then only comes back in scene 8).
"""
import os

from kit import CX, NUIT, ROUGE
from look import SUB, accent, floor, ground_css, tiles, title, title_css

VARIANT = os.environ.get("GOBOT_F5", "a")
MAS_W, MAS_H = 670, 1026  # assets/mascotte.png
BR_W, BR_H, BR_BOX = 1400, 1000, (269, 194, 1130, 879)  # assets/bracelet/original-premium.png and its ring


def bracelet_css(sel, ring_w, cx, cy, rot):
    """The Premium render placed by its ring: ring_w px wide, centred on (cx, cy), turned rot degrees."""
    k = ring_w / (BR_BOX[2] - BR_BOX[0])
    w, h = round(BR_W * k), round(BR_H * k)
    rx, ry = (BR_BOX[0] + BR_BOX[2]) / 2 * k, (BR_BOX[1] + BR_BOX[3]) / 2 * k
    return (f"    {sel} {{ left: {round(cx - rx)}px; top: {round(cy - ry)}px; width: {w}px; height: {h}px; }}\n"
            f"    {sel} img {{ width: 100%; height: 100%; display: block; transform: rotate({rot}deg); transform-origin: {rx:.0f}px {ry:.0f}px; }}\n")


def build(s):
    sid = s["id"]
    if VARIANT == "a":    # the mascot as in the bible's image, the ring over its lowered hand (85 %, 73 % of the picture)
        mh, ml = 883, 300
        mk = mh / MAS_H
        mt = 1498 - mh
        css_b = bracelet_css(f"#{sid}-br", 250, ml + 0.85 * MAS_W * mk, mt + 0.74 * MAS_H * mk, -14)
    elif VARIANT == "b":  # the mascot smaller on the right, the bracelet large in front of it on the left
        mh, ml = 760, 455
        mk = mh / MAS_H
        mt = 1498 - mh
        css_b = bracelet_css(f"#{sid}-br", 420, 370, 1200, -10)
    else:                 # the bracelet alone
        mh = ml = mt = 0
        css_b = bracelet_css(f"#{sid}-br", 620, 504, 1010, -8)
    mw = round(MAS_W * mh / MAS_H) if mh else 0
    tcss, tbody = tiles(sid, [
        ("k1", -150, 520, 260, True, 7, ""),
        ("k2", 910, 470, 230, False, 6, ""),
        ("k3", -170, 1150, 280, False, 9, ""),
        ("k4", 900, 1080, 290, True, 9, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    #{sid}-ticket {{ left: {CX - 280}px; top: 700px; width: 560px; height: 304px;
      filter: drop-shadow(0 40px 50px rgba(27, 42, 92, 0.22)) drop-shadow(0 10px 14px rgba(27, 42, 92, 0.10)); }}
    #{sid}-strike {{ left: {CX - 300}px; top: 846px; width: 600px; height: 14px; background: {ROUGE}; border-radius: 7px; transform-origin: 0 50%; }}
    #{sid}-mas {{ left: {ml}px; top: {mt}px; width: {mw}px; height: {mh}px; }}
""" + css_b
    # a paper ticket: white, notched, a perforation, and grey lines where its print would be
    ticket = (f'    <svg class="abs" id="{sid}-ticket" viewBox="0 0 460 250" aria-label="Un ticket"><path fill="#FFFFFF" '
              f'd="M30 5h400a25 25 0 0 0 25 25v60a35 35 0 0 0 0 70v60a25 25 0 0 0 -25 25'
              f'h-400a25 25 0 0 0 -25 -25v-60a35 35 0 0 0 0 -70v-60a25 25 0 0 0 25 -25z" />'
              f'<path stroke="#D3D8E2" stroke-width="5" stroke-dasharray="10 10" d="M330 34v182" />'
              f'<rect x="60" y="62" width="150" height="20" rx="10" fill="{NUIT}" /><rect x="60" y="104" width="220" height="14" rx="7" fill="{SUB}" opacity="0.45" />'
              f'<rect x="60" y="134" width="180" height="14" rx="7" fill="{SUB}" opacity="0.45" /><rect x="60" y="176" width="110" height="14" rx="7" fill="{SUB}" opacity="0.3" />'
              f'<rect x="362" y="86" width="64" height="78" rx="8" fill="none" stroke="{NUIT}" stroke-width="6" opacity="0.8" /></svg>')
    body = [tbody, title(sid, "pas", f"Pas un {accent('ticket.')}", 360), ticket, f'    <div class="abs" id="{sid}-strike"></div>',
            title(sid, "titre", f"Ton bracelet,<br />{accent('livré.')}", 330)]
    if mh:
        body.append(floor(sid, "ombre", ml + mw / 2, 1488, round(mw * 0.8), 64))
        body.append(f'    <img class="abs" id="{sid}-mas" src="assets/mascotte.png" alt="La mascotte GoBot" />')
    else:
        body.append(floor(sid, "ombre", 504, 1330, 560, 70))
    body.append(f'    <div class="abs" id="{sid}-br"><img src="assets/bracelet/original-premium.png" alt="Le bracelet Premium" /></div>')
    js = f"""      const R = tm(14);  // the relaunch of bar 14, 31.80 s
      function scene(t) {{
        show($("pas"), t, tb(49), R, "slide");         // « on ne te livre pas un ticket »
        show($("ticket"), t, 0, R, "zoom");               // on the cut: no empty studio
        $("ticket").style.transform += ` rotate(-4deg) translateY(${{Math.sin(t * 2) * 6}}px)`;
        show($("strike"), t, tb(53), R, "cut");         // struck in red on the beat
        $("strike").style.transform = `rotate(-8deg) scaleX(${{EZ.o3(seg(t, tb(53), tb(53) + 0.25))}})`;
        show($("titre"), t, R, Infinity, "zoom");       // « Ton bracelet, livré. » on the relaunch
        {'show($("mas"), t, R, Infinity, "droite");' if mh else ''}
        show($("ombre"), t, R, Infinity, "fade");
        const push = EZ.io2(seg(t, 0, D));               // the tiles drift slowly: depth
        for (const [k, v] of [["k1", -30], ["k2", -22], ["k3", -40], ["k4", -28]]) $(k).style.transform = `translateY(${{v * push}}px)`;
        show($("br"), t, R + {0 if VARIANT == "a" else 0.27}, Infinity, "{'droite' if VARIANT == 'a' else 'slide'}");
      }}"""
    return css, "\n".join(body), js
