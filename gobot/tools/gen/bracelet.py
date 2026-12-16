"""5. BRACELET, on blanc: « Pas un ticket. » over a ticket struck in red, then, on the relaunch of bar 14,
« Ton bracelet, livré. » and the mascot coming in from the right with the Premium bracelet (brief, scene 5).

The official mascot only exists giving a thumbs up: it is never redrawn, recoloured or flipped. Three ways to give
it the bracelet, chosen with GOBOT_F5 (a, b or c) for the storyboard options; a is the default:
  a. the bracelet in its lowered hand, as if it held it out;
  b. the bracelet large in front, the mascot behind it with its thumb up;
  c. the bracelet alone, large, without the mascot (the mascot then only comes back in scene 8).
"""
import os

from kit import NUIT, ROUGE, red, words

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
    css = f"""    #{sid}-ticket {{ left: 274px; top: 780px; width: 460px; height: 250px; }}
    #{sid}-strike {{ left: 244px; top: 900px; width: 520px; height: 12px; background: {ROUGE}; border-radius: 6px; transform-origin: 0 50%; }}
    #{sid}-mas {{ left: {ml}px; top: {mt}px; width: {mw}px; height: {mh}px; }}
""" + css_b
    ticket = (f'    <svg class="abs" id="{sid}-ticket" viewBox="0 0 460 250" aria-label="Un ticket"><path fill="none" stroke="{NUIT}" '
              f'stroke-width="10" stroke-linejoin="round" d="M30 5h400a25 25 0 0 0 25 25v60a35 35 0 0 0 0 70v60a25 25 0 0 0 -25 25'
              f'h-400a25 25 0 0 0 -25 -25v-60a35 35 0 0 0 0 -70v-60a25 25 0 0 0 25 -25z" /><path stroke="{NUIT}" stroke-width="8" '
              f'stroke-dasharray="14 14" d="M330 30v190" /></svg>')
    body = [words(sid, "pas", "titre", "Pas un ticket.", 360), ticket, f'    <div class="abs" id="{sid}-strike"></div>',
            words(sid, "titre", "titre", f"Ton bracelet,<br />{red('livré.')}", 320)]
    if mh:
        body.append(f'    <img class="abs" id="{sid}-mas" src="assets/mascotte.png" alt="La mascotte GoBot" />')
    body.append(f'    <div class="abs" id="{sid}-br"><img src="assets/bracelet/original-premium.png" alt="Le bracelet Premium" /></div>')
    js = f"""      const R = tm(14);  // the relaunch of bar 14, 31.80 s
      function scene(t) {{
        show($("pas"), t, tb(49), R, "slide");         // « on ne te livre pas un ticket »
        show($("ticket"), t, tb(49), R, "slide");
        show($("strike"), t, tb(53), R, "cut");         // struck in red on the beat
        $("strike").style.transform = `rotate(-8deg) scaleX(${{EZ.o3(seg(t, tb(53), tb(53) + 0.25))}})`;
        show($("titre"), t, R, Infinity, "zoom");       // « Ton bracelet, livré. » on the relaunch
        {'show($("mas"), t, R, Infinity, "droite");' if mh else ''}
        show($("br"), t, R + {0 if VARIANT == "a" else 0.27}, Infinity, "{'droite' if VARIANT == 'a' else 'slide'}");
      }}"""
    return css, "\n".join(body), js
