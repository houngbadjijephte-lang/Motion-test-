"""8. FIN, on bleu nuit: « Commande. » « Reçois. » « Entre direct. » one by one on the beats, then on the relaunch of
bar 24 the end screen, held to the end: « Écris à GoBot sur WhatsApp », the number very large, the mascot with its
thumb up, the band « WeLovEya × GoBot · 26 & 27 déc. » (brief, scene 8; the bible's image of the scene)."""
from kit import CX, ROUGE, words

NUMERO = "01 97 97 03 70"  # the GoBot WhatsApp number, as the brief gives it (to be confirmed by the client)
MAS_W, MAS_H, MAS_HT, MAS_BOTTOM = 670, 1026, 560, 1310


def build(s):
    sid = s["id"]
    mw = round(MAS_W * MAS_HT / MAS_H)
    css = f"""    #{sid}-num {{ font-size: 96px; letter-spacing: 0.02em; }}
    #{sid}-rule {{ left: {CX - 119}px; top: 606px; width: 238px; height: 10px; background: {ROUGE}; }}
    #{sid}-mas {{ left: {CX - mw // 2}px; top: {MAS_BOTTOM - MAS_HT}px; width: {mw}px; height: {MAS_HT}px; }}
    #{sid}-ban {{ color: #c6d0e6; font-size: 39px; }}
"""
    body = "\n".join([
        words(sid, "w0", "titre", "Commande.", 560),
        words(sid, "w1", "titre", "Reçois.", 560),
        words(sid, "w2", "titre", "Entre direct.", 560),
        words(sid, "ecris", "texte", "Écris à GoBot sur WhatsApp", 380),
        words(sid, "num", "titre", NUMERO, 470),
        f'    <div class="abs" id="{sid}-rule"></div>',
        f'    <img class="abs" id="{sid}-mas" src="assets/mascotte.png" alt="La mascotte GoBot, pouce levé" />',
        words(sid, "ban", "texte", "WeLovEya × GoBot · 26 &amp; 27 déc.", 650),
    ])
    js = """      const R = tm(24);  // the relaunch of bar 24, 53.04 s
      function scene(t) {
        show($("w0"), t, 0, tb(90), "cut");                // bar 22
        show($("w1"), t, tb(90), tm(23), "cut");           // two beats later
        show($("w2"), t, tm(23), R, "cut");                // bar 23, the bass drops out
        show($("ecris"), t, R, Infinity, "slide");          // the end screen, on the relaunch
        show($("num"), t, R, Infinity, "zoom");
        show($("rule"), t, R + 0.18);
        show($("mas"), t, tb(97), Infinity, "slide");
        show($("ban"), t, tb(98), Infinity, "fade");
      }"""
    return css, body, js
