"""8. FIN, in the look of the reference videos (tools/gen/look.py): « Commande. » « Reçois. » « Entre direct. » stack up
one by one on the beats, the earlier ones fading back; then on the relaunch of bar 24 the end screen, held to the end:
a white contact card « Écris à GoBot sur WhatsApp » with the number very large and the band « WeLovEya × GoBot · 26 &
27 déc. », the mascot with its thumb up on the studio floor (brief, scene 8; the bible's image of the scene)."""
from kit import BOX_L, BOX_W, CX, ROUGE, words
from look import CARD_SHADOW, SUB, accent, floor, ground_css, tiles, title_css

NUMERO = "01 97 97 03 70"  # the GoBot WhatsApp number, as the brief gives it (to be confirmed by the client)
MAS_W, MAS_H, MAS_HT, MAS_BOTTOM = 670, 1026, 560, 1330
CARD_L, CARD_T, CARD_W, CARD_H = CX - 420, 330, 840, 400


def build(s):
    sid = s["id"]
    mw = round(MAS_W * MAS_HT / MAS_H)
    tcss, tbody = tiles(sid, [
        ("k1", -150, 470, 250, True, 7, ""),
        ("k2", 920, 420, 220, False, 6, ""),
        ("k3", -170, 1100, 290, False, 9, ""),
        ("k4", 880, 1060, 290, True, 9, ""),
    ])
    css = ground_css(sid) + tcss + title_css(sid) + f"""    .{sid}-w {{ font-size: 96px; }}
    #{sid}-carte {{ left: {CARD_L}px; top: {CARD_T}px; width: {CARD_W}px; height: {CARD_H}px; border-radius: 60px;
      background: linear-gradient(160deg, #FFFFFF, #F1F3F8); box-shadow: {CARD_SHADOW}; }}
    #{sid}-ecris {{ font-size: 48px; }}
    #{sid}-num {{ font-size: 96px; letter-spacing: 0.02em; }}
    #{sid}-rule {{ left: {CX - 119}px; top: 606px; width: 238px; height: 10px; border-radius: 5px; background: {ROUGE}; }}
    #{sid}-mas {{ left: {CX - mw // 2}px; top: {MAS_BOTTOM - MAS_HT}px; width: {mw}px; height: {MAS_HT}px; }}
    #{sid}-ban {{ color: {SUB}; font-size: 39px; }}
"""
    lines = [("w0", "Commande.", 470), ("w1", "Reçois.", 580), ("w2", f"Entre {accent('direct.')}", 690)]
    body = "\n".join([tbody] + [
        f'    <div class="{sid}-t {sid}-w" id="{sid}-{key}" style="top: {top}px">{html}</div>' for key, html, top in lines] + [
        f'    <div class="abs" id="{sid}-carte"></div>',
        words(sid, "ecris", "texte", "Écris à GoBot sur WhatsApp", 380),
        words(sid, "num", "titre", NUMERO, 460),
        f'    <div class="abs" id="{sid}-rule"></div>',
        words(sid, "ban", "texte", "WeLovEya × GoBot · 26 &amp; 27 déc.", 640),
        floor(sid, "ombre", CX, MAS_BOTTOM - 10, 380, 60),
        f'    <img class="abs" id="{sid}-mas" src="assets/mascotte.png" alt="La mascotte GoBot, pouce levé" />',
    ])
    js = """      const R = tm(24);  // the relaunch of bar 24, 53.04 s
      function scene(t) {
        // the three words stack up on the beats; the earlier ones step back
        const W = [[0, tb(90)], [tb(90), tm(23)], [tm(23), R]];
        W.forEach(([t0, t1], i) => {
          show($("w" + i), t, t0, R, i ? "slide" : "cut");
          if (t >= t1 && t < R) $("w" + i).style.opacity = 0.25;
        });
        show($("carte"), t, R, Infinity, "zoom");           // the end screen, on the relaunch
        show($("ecris"), t, R, Infinity, "slide");
        show($("num"), t, R, Infinity, "zoom");
        show($("rule"), t, R + 0.18);
        show($("ban"), t, tb(98), Infinity, "fade");
        show($("mas"), t, tb(97), Infinity, "slide");
        show($("ombre"), t, tb(97), Infinity, "fade");
        const push = EZ.io2(seg(t, 0, D));
        for (const [k, v] of [["k1", -30], ["k2", -22], ["k3", -40], ["k4", -30]]) $(k).style.transform = `translateY(${v * push}px)`;
      }"""
    return css, body, js
