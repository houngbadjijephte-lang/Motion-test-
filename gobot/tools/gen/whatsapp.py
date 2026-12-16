"""3. WHATSAPP, in the look of the reference videos (tools/gen/look.py): the WhatsApp app icon, large, floating in the
studio as on a home screen, under « Ton pass, sur WhatsApp. »; then a white card « avec GoBot » with the mascot's head
(brief, scene 3). The glyph is the official one from simple-icons (CC0): assets/logo-whatsapp.svg."""
import re

from kit import CX, ROOT
from look import CARD_SHADOW, accent, floor, ground_css, tiles, title, title_css

ICON, ICON_T = 330, 560                  # the app icon: an iOS squircle, radius 22.4 % of its side
CARD_W, CARD_H, CARD_T = 470, 150, 1010  # « avec GoBot »


def build(s):
    sid = s["id"]
    path = re.search(r' d="([^"]+)"', (ROOT / "assets" / "logo-whatsapp.svg").read_text()).group(1)
    tcss, tbody = tiles(sid, [
        ("k1", -140, 520, 270, True, 6, ""),
        ("k2", 900, 430, 240, False, 6, ""),
        ("k3", -160, 900, 250, False, 8, ""),
        ("k4", 890, 820, 280, True, 8, ""),
        ("k5", 60, 1350, 300, False, 11, ""),
        ("k6", 700, 1400, 300, False, 11, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    #{sid}-icon {{ position: absolute; left: {CX - ICON // 2}px; top: {ICON_T}px; width: {ICON}px; height: {ICON}px;
      border-radius: {round(ICON * 0.224)}px; background: linear-gradient(180deg, #5FFC7B 0%, #28D146 100%);
      box-shadow: 0 60px 110px rgba(27, 42, 92, 0.28), 0 18px 34px rgba(40, 140, 70, 0.22), inset 0 2px 0 rgba(255, 255, 255, 0.35); }}
    #{sid}-icon svg {{ position: absolute; left: {round(ICON * 0.2)}px; top: {round(ICON * 0.2)}px; width: {round(ICON * 0.6)}px; height: {round(ICON * 0.6)}px; }}
    #{sid}-card {{ position: absolute; left: {CX - CARD_W // 2}px; top: {CARD_T}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 75px;
      background: #fff; box-shadow: {CARD_SHADOW}; display: flex; align-items: center; gap: 26px; padding-left: 26px;
      font-size: 52px; font-weight: 500; }}
    #{sid}-card img {{ width: 98px; height: 98px; border-radius: 50%; background: #EAF0FA; }}
"""
    body = "\n".join([
        tbody,
        floor(sid, "ombre", CX, ICON_T + ICON + 70, 300, 56),
        f'    <div id="{sid}-icon"><svg viewBox="0 0 24 24" aria-label="WhatsApp"><path fill="#FFFFFF" d="{path}" /></svg></div>',
        title(sid, "titre", f"Ton pass, sur<br />{accent('WhatsApp.')}", 330),
        f'    <div id="{sid}-card"><img src="assets/gobot-avatar.png" alt="GoBot" /><span>avec GoBot</span></div>',
    ])
    js = """      function scene(t) {
        // the icon rises into place on the cut (bar 6), tilted back, then floats; the camera pushes in slowly
        const e = EZ.o4(seg(t, 0, 0.8)), push = EZ.io2(seg(t, 0, D)), bob = Math.sin(t * 2.2) * 6;
        $("icon").style.transform = `perspective(1800px) translateY(${(1 - e) * 180 + bob}px) rotateX(${(1 - e) * 24}deg) scale(${lerp(0.94, 1.03, push)})`;
        $("icon").style.opacity = Math.min(1, t / 0.15);
        $("ombre").style.opacity = e * (1 - bob / 30);
        show($("titre"), t, tb(25), Infinity, "slide"); // one beat later, with the voice
        show($("card"), t, tm(7), Infinity, "slide");   // bar 7: « avec GoBot »
        for (const [k, v] of [["k1", -30], ["k2", -22], ["k3", -40], ["k4", -26], ["k5", -50], ["k6", -44]])
          $(k).style.transform = `translateY(${v * push}px)`;
      }"""
    return css, body, js
