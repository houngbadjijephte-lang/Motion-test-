"""4. COMMANDE, on blanc: a phone in a plain bleu nuit outline, no interface, three sent bubbles one after the other,
then a red tick (brief, scene 4; the bible's image of the scene)."""
from kit import BLANC, NUIT, ROUGE

PHONE = dict(left=184, top=269, width=640, height=1190)  # the bible's frame; its bubbles end at 780 px, clear of TikTok's rail
# Poppins Medium 46: « Je choisis mon pass » is 469 px, so it holds on one line in the 552 px chat; the third is
# 594 px, so it breaks where the eye expects it.
BULLES = ["J'écris à GoBot", "Je choisis mon&nbsp;pass", "Je paie par<br/>Mobile&nbsp;Money"]


def build(s):
    sid = s["id"]
    p = PHONE
    css = f"""    #{sid}-phone {{ left: {p['left']}px; top: {p['top']}px; width: {p['width']}px; height: {p['height']}px;
      border: 10px solid {NUIT}; border-radius: 76px; }}
    #{sid}-notch {{ left: {p['left'] + p['width'] // 2 - 70}px; top: {p['top'] + 34}px; width: 140px; height: 14px; border-radius: 7px; background: {NUIT}; }}
    #{sid}-chat {{ left: {p['left'] + 44}px; top: {p['top'] + 190}px; width: {p['width'] - 88}px; display: flex; flex-direction: column;
      align-items: flex-end; gap: 38px; }}
    .{sid}-bulle {{ background: {NUIT}; color: {BLANC}; font-weight: 500; font-size: 46px; line-height: 1.25; text-align: left;
      padding: 24px 32px; border-radius: 38px 38px 9px 38px; max-width: 100%; }}
    #{sid}-ok {{ width: 120px; height: 120px; border-radius: 50%; background: {ROUGE}; display: grid; place-items: center;
      align-self: center; margin-top: 22px; }}
    #{sid}-ok svg {{ width: 66px; height: 66px; }}
"""
    bulles = "\n".join(f'      <div class="{sid}-bulle" id="{sid}-b{i}">{b}</div>' for i, b in enumerate(BULLES))
    body = f"""    <div class="abs" id="{sid}-phone"></div>
    <div class="abs" id="{sid}-notch"></div>
    <div class="abs" id="{sid}-chat">
{bulles}
      <div id="{sid}-ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="{BLANC}" stroke-width="3.2"
        stroke-linecap="round" stroke-linejoin="round" /></svg></div>
    </div>"""
    js = """      function scene(t) {
        show($("phone"), t, 0, Infinity, "slide");   // on the cut, bar 8: the hats come in
        show($("notch"), t, 0, Infinity, "slide");
        show($("b0"), t, tb(33), Infinity, "slide"); // « Tu écris à GoBot. »
        show($("b1"), t, tm(9), Infinity, "slide");  // « Tu choisis ton pass. »
        show($("b2"), t, tm(10), Infinity, "slide"); // « Tu paies par Mobile Money. »
        show($("ok"), t, tm(11), Infinity, "zoom");  // « C'est fait. »
      }"""
    return css, body, js
