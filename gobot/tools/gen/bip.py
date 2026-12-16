"""6. BIP, on bleu nuit: the Standard bracelet comes to a gate drawn in one white line; at the contact, on the
relaunch of bar 16, one cyan wave, and nothing else (brief, scene 6; the bible's image of the scene). The Standard
stays readable on bleu nuit; the Premium never goes on it."""
from kit import BLANC, CYAN, words

BR_W, BR_H, BR_BOX = 1400, 1000, (269, 194, 1130, 879)  # assets/bracelet/original-standard.png and its ring
RING_W, RING_CX, RING_CY = 440, 330, 1060


def build(s):
    sid = s["id"]
    k = RING_W / (BR_BOX[2] - BR_BOX[0])
    w, h = round(BR_W * k), round(BR_H * k)
    rx, ry = (BR_BOX[0] + BR_BOX[2]) / 2 * k, (BR_BOX[1] + BR_BOX[3]) / 2 * k
    css = f"""    #{sid}-borne {{ left: 605px; top: 691px; width: 216px; height: 730px; border: 10px solid {BLANC}; border-radius: 54px; }}
    #{sid}-ecran {{ left: 655px; top: 760px; width: 116px; height: 10px; border-radius: 5px; background: {BLANC}; }}
    #{sid}-onde {{ left: 450px; top: 826px; width: 290px; height: 290px; border: 10px solid {CYAN}; border-radius: 50%; }}
    #{sid}-br {{ left: {round(RING_CX - rx)}px; top: {round(RING_CY - ry)}px; width: {w}px; height: {h}px; }}
    #{sid}-br img {{ width: 100%; height: 100%; display: block; transform: rotate(-10deg); transform-origin: {rx:.0f}px {ry:.0f}px; }}
"""
    body = "\n".join([
        words(sid, "t1", "titre", "Le jour J,<br />tu bipes,", 320),
        words(sid, "t2", "titre", "et tu entres.", 360),
        words(sid, "t3", "titre", "Pas de queue.", 360),
        f'    <div class="abs" id="{sid}-borne"></div>',
        f'    <div class="abs" id="{sid}-ecran"></div>',
        f'    <div class="abs" id="{sid}-onde"></div>',
        f'    <div class="abs" id="{sid}-br"><img src="assets/bracelet/original-standard.png" alt="Le bracelet Standard" /></div>',
    ])
    js = """      const BIP = tm(16);  // the relaunch of bar 16, 36.05 s
      function scene(t) {
        show($("t1"), t, 0, tm(17), "slide");            // bar 15, the bass drops out
        show($("t2"), t, tm(17), tm(18), "cut");
        show($("t3"), t, tm(18), Infinity, "cut");
        show($("borne"), t, 0);
        show($("ecran"), t, 0);
        const k = EZ.io2(seg(t, 0, BIP));                 // the bracelet travels to the gate, and touches it on the beat
        $("br").style.opacity = EZ.o3(seg(t, 0, MOVE));
        $("br").style.transform = `translateX(${lerp(-180, 0, k)}px)`;
        const w = seg(t, BIP, BIP + 0.7);                  // one cyan wave
        $("onde").style.opacity = t >= BIP ? 1 - w * w : 0;
        $("onde").style.transform = `scale(${lerp(0.7, 1.2, EZ.o3(w))})`;
      }"""
    return css, body, js
