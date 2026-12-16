"""1. OUVERTURE, on bleu nuit: the WeLovEya mark, on screen from the first frame (the thumbnail), then on bar 0
the dates and the place above it (brief, scene 1)."""
from kit import BOX_L, BOX_W, CX, ROUGE, words

LOGO_W = 460  # assets/weloveya-marque.png, 904 x 976, white


def build(s):
    sid = s["id"]
    logo_h = round(LOGO_W * 976 / 904)
    css = f"""    #{sid}-logo {{ left: {CX - LOGO_W // 2}px; top: 650px; width: {LOGO_W}px; height: {logo_h}px; }}
    #{sid}-rule {{ left: {CX - 60}px; top: 482px; width: 120px; height: 10px; background: {ROUGE}; }}
"""
    body = "\n".join([
        f'    <img class="abs" id="{sid}-logo" src="assets/weloveya-marque.png" alt="WeLovEya" />',
        words(sid, "date", "titre", "26 &amp; 27 déc.", 330),
        f'    <div class="abs" id="{sid}-rule"></div>',
        words(sid, "lieu", "texte", "Place de l'Amazone", 515),
    ])
    js = """      function scene(t) {
        $("logo").style.transform = `scale(${lerp(ZOOM0, 1, EZ.o2(seg(t, 0, tm(0))))})`;  // on from frame 0, a slow zoom
        show($("date"), t, tm(0), Infinity, "slide");  // bar 0: the dates and the place
        show($("rule"), t, tm(0) + 0.12);
        show($("lieu"), t, tm(0) + 0.12, Infinity, "slide");
      }"""
    return css, body, js
