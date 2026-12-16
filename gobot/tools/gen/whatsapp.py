"""3. WHATSAPP, on bleu nuit: the WhatsApp logo in white, above « Ton pass, sur WhatsApp. », then « avec GoBot »
(brief, scene 3). The logo is the official glyph from simple-icons (CC0): assets/logo-whatsapp.svg."""
import re

from kit import BLANC, CX, ROOT, ROUGE, words

LOGO = 170


def build(s):
    sid = s["id"]
    path = re.search(r' d="([^"]+)"', (ROOT / "assets" / "logo-whatsapp.svg").read_text()).group(1)
    css = f"""    #{sid}-logo {{ left: {CX - LOGO // 2}px; top: 400px; width: {LOGO}px; height: {LOGO}px; }}
    #{sid}-rule {{ left: {CX - 60}px; top: 850px; width: 120px; height: 10px; background: {ROUGE}; }}
"""
    body = "\n".join([
        f'    <svg class="abs" id="{sid}-logo" viewBox="0 0 24 24" aria-label="WhatsApp"><path fill="{BLANC}" d="{path}" /></svg>',
        words(sid, "titre", "titre", "Ton pass,<br />sur WhatsApp.", 600, "font-size: 100px;"),
        f'    <div class="abs" id="{sid}-rule"></div>',
        words(sid, "gobot", "texte", "avec GoBot", 880),
    ])
    js = """      function scene(t) {
        show($("logo"), t, 0, Infinity, "zoom");        // on the cut, bar 6
        show($("titre"), t, tb(25), Infinity, "slide"); // one beat later, with the voice
        show($("rule"), t, tm(7));                      // bar 7
        show($("gobot"), t, tm(7), Infinity, "slide");
      }"""
    return css, body, js
