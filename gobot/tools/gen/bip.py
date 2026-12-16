"""6. BIP, in the look of the reference videos (tools/gen/look.py): the Standard bracelet comes to an access terminal
standing in the studio, a bleu nuit pillar with a dark screen and the contactless sign; at the contact, on the relaunch
of bar 16, the sign lights up and one cyan wave goes out, and nothing else (brief, scene 6). The Standard stays
readable on the studio; the Premium never goes on bleu nuit."""
from kit import CYAN
from look import TILE_DARK, accent, floor, ground_css, tiles, title, title_css

BR_W, BR_H, BR_BOX = 1400, 1000, (269, 194, 1130, 879)  # assets/bracelet/original-standard.png and its ring
RING_W, RING_CX, RING_CY = 440, 330, 1060
GATE_L, GATE_T, GATE_W, GATE_H = 605, 691, 216, 730
# the contactless sign: a dot and three arcs
NFC = ('<svg viewBox="0 0 60 60"><circle cx="14" cy="30" r="5" fill="currentColor" />'
       '<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round">'
       '<path d="M24 18a17 17 0 0 1 0 24" /><path d="M33 11a27 27 0 0 1 0 38" /><path d="M42 4a37 37 0 0 1 0 52" /></g></svg>')


def build(s):
    sid = s["id"]
    k = RING_W / (BR_BOX[2] - BR_BOX[0])
    w, h = round(BR_W * k), round(BR_H * k)
    rx, ry = (BR_BOX[0] + BR_BOX[2]) / 2 * k, (BR_BOX[1] + BR_BOX[3]) / 2 * k
    tcss, tbody = tiles(sid, [
        ("k1", -150, 520, 250, False, 7, ""),
        ("k2", 920, 360, 220, True, 6, ""),
        ("k3", -160, 1290, 290, True, 10, ""),
        ("k4", 860, 1480, 300, False, 11, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    #{sid}-borne {{ left: {GATE_L}px; top: {GATE_T}px; width: {GATE_W}px; height: {GATE_H}px; border-radius: 54px; {TILE_DARK} }}
    #{sid}-ecran {{ position: absolute; left: 28px; top: 34px; width: {GATE_W - 56}px; height: 210px; border-radius: 30px;
      background: #0E1736; box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.06); color: rgba(255, 255, 255, 0.35); }}
    #{sid}-ecran svg {{ position: absolute; left: 38px; top: 50px; width: 84px; height: 110px; }}
    #{sid}-glow {{ position: absolute; inset: 0; border-radius: 30px; background: radial-gradient(circle at 50% 50%, rgba(63, 208, 240, 0.55), rgba(63, 208, 240, 0.08) 70%); opacity: 0; }}
    #{sid}-fente {{ position: absolute; left: 60px; top: 300px; width: {GATE_W - 120}px; height: 10px; border-radius: 5px; background: rgba(255, 255, 255, 0.18); }}
    #{sid}-onde {{ left: 450px; top: 826px; width: 290px; height: 290px; border: 10px solid {CYAN}; border-radius: 50%; }}
    #{sid}-br {{ left: {round(RING_CX - rx)}px; top: {round(RING_CY - ry)}px; width: {w}px; height: {h}px; }}
    #{sid}-br img {{ width: 100%; height: 100%; display: block; transform: rotate(-10deg); transform-origin: {rx:.0f}px {ry:.0f}px; }}
"""
    body = "\n".join([
        tbody,
        title(sid, "t1", f"Le jour J,<br />tu {accent('bipes,')}", 330),
        title(sid, "t2", f"et tu {accent('entres.')}", 360),
        title(sid, "t3", f"Pas de {accent('queue.')}", 360),
        floor(sid, "ombre", GATE_L + GATE_W / 2, GATE_T + GATE_H + 8, 380, 70),
        f'    <div class="abs" id="{sid}-borne"><div id="{sid}-ecran"><div id="{sid}-glow"></div>{NFC}</div>'
        f'<div id="{sid}-fente"></div></div>',
        f'    <div class="abs" id="{sid}-onde"></div>',
        f'    <div class="abs" id="{sid}-br"><img src="assets/bracelet/original-standard.png" alt="Le bracelet Standard" /></div>',
    ])
    js = f"""      const BIP = tm(16);  // the relaunch of bar 16, 36.05 s
      function scene(t) {{
        show($("t1"), t, 0, tm(17), "slide");            // bar 15, the bass drops out
        show($("t2"), t, tm(17), tm(18), "cut");
        show($("t3"), t, tm(18), Infinity, "cut");
        const push = EZ.io2(seg(t, 0, D));
        show($("borne"), t, 0, Infinity, "zoom");
        $("borne").style.transform += ` scale(${{lerp(1, 1.03, push)}})`;
        show($("ombre"), t, 0);
        const k = EZ.io2(seg(t, 0, BIP));                 // the bracelet travels to the gate, and touches it on the beat
        $("br").style.opacity = EZ.o3(seg(t, 0, MOVE));
        $("br").style.transform = `translateX(${{lerp(-180, 0, k)}}px)`;
        const w = seg(t, BIP, BIP + 0.7);                  // one cyan wave, and the sign lights up
        $("onde").style.opacity = t >= BIP ? 1 - w * w : 0;
        $("onde").style.transform = `scale(${{lerp(0.7, 1.2, EZ.o3(w))}})`;
        const on = t >= BIP ? 1 - 0.6 * EZ.o2(seg(t, BIP + 0.4, BIP + 1.4)) : 0;
        $("glow").style.opacity = on;
        $("ecran").style.color = t >= BIP ? "{CYAN}" : "rgba(255, 255, 255, 0.35)";
        for (const [k, v] of [["k1", -30], ["k2", -22], ["k3", -40], ["k4", -30]]) $(k).style.transform = `translateY(${{v * push}}px)`;
      }}"""
    return css, body, js
