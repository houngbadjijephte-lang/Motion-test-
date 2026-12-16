"""Shared kit of the GoBot x WeLovEya generators: the plan of the eight scenes (gobot/BRIEF.md), their times
(music/score.json, the only place times live) and the scene shell with the engine (tools/engine.js).
Scenes are written by the generators, never by hand: change tools/gen/, then run python3 tools/gen/film.py"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]  # the gobot project
SCORE = json.loads((ROOT / "music" / "score.json").read_text(encoding="utf-8"))
W, H, FPS = 1080, 1920, 30
# Instagram and TikTok cover these margins: nothing important in them (brief, rule 8)
SAFE = {"top": 250, "bottom": 420, "right": 120}
# GoBot colours (bible): two grounds, one red accent per screen, cyan for the beep only
NUIT, BLANC, ROUGE, BLEU, CYAN = "#1B2A5C", "#FFFFFF", "#D9363E", "#1B85C7", "#3FD0F0"
# the box of the words: the area TikTok, Instagram Reels and YouTube Shorts all leave clear (hyperframes check,
# outside_safe_zone), 288 to 1248 px down and 120 to 888 px across, the right edge at 780 px below 840 px.
# Words stay above 840 px wherever they can; images may go lower, down to the bible's 1500 px.
BOX_L, BOX_R = 120, 888
BOX_W, CX = BOX_R - BOX_L, (BOX_L + BOX_R) // 2

# id, ground, voice-over (= the text on screen, phrase by phrase), in the order of the film
PLAN = [
    ("ouverture", NUIT, "WeLovEya revient, les 26 et 27 décembre."),
    ("artistes", BLANC, "L2B. Triangle des Bermudes. Offset. Rick Ross. Tiakola. Niska. Et ce n'est pas fini."),
    ("whatsapp", NUIT, "Ton pass, tu le prends sur WhatsApp, avec GoBot."),
    ("commande", BLANC, "Tu écris à GoBot. Tu choisis ton pass. Tu paies par Mobile Money. C'est fait."),
    ("bracelet", BLANC, "Et avec GoBot, on ne te livre pas un ticket : on te livre directement ton bracelet."),
    ("bip", NUIT, "Le jour J, tu bipes, et tu entres. Pas de queue pour échanger un ticket."),
    ("pass", BLANC, "Standard, Premium ou VIP : à toi de choisir."),
    ("fin", NUIT, "Commande. Reçois. Entre direct. Écris à GoBot sur WhatsApp."),
]


def num(v):
    """A time for the HTML: at most 4 decimals, no trailing zeros."""
    return f"{round(v, 4):.4f}".rstrip("0").rstrip(".")


MONTAGE = SCORE.get("montage", {}).get("scenes")  # the short cut led by the voice (music/court.py), if made


def scenes():
    """The eight scenes with their times from music/score.json; checks that they follow each other.
    start, end, dur: in the film as cut (montage); t0, d0: in the 60 s timing the scenes are written in;
    wk: [time in the cut scene, written time in the scene] rows, straight between them."""
    rows = SCORE["scenes"]
    if len(rows) != len(PLAN):
        raise SystemExit(f"score.json has {len(rows)} scenes, the plan {len(PLAN)}")
    out = []
    for n, ((sid, ground, voice), (title, start, end)) in enumerate(zip(PLAN, rows), 1):
        if out and abs(out[-1]["t0"] + out[-1]["d0"] - start) > 1e-6:
            raise SystemExit(f"scene {n} starts at {start}, the previous one ends at {out[-1]['t0'] + out[-1]['d0']}")
        if MONTAGE:
            m = MONTAGE[n - 1]
            if out and abs(out[-1]["end"] - m["debut"]) > 1e-6:
                raise SystemExit(f"cut scene {n} starts at {m['debut']}, the previous one ends at {out[-1]['end']}")
            ns, ne, wk = m["debut"], m["fin"], m["cles"]
        else:
            ns, ne, wk = start, end, [[0, 0], [round(end - start, 4), round(end - start, 4)]]
        out.append({"n": n, "id": sid, "title": title.split(" ", 1)[1], "ground": ground, "voice": voice,
                    "start": ns, "end": ne, "dur": round(ne - ns, 4), "t0": start, "d0": round(end - start, 4),
                    "wk": wk})
    return out


def engine():
    """tools/engine.js with the soundtrack's grid from music/score.json filled in."""
    b = SCORE["bande_son"]
    js = (ROOT / "tools" / "engine.js").read_text(encoding="utf-8").rstrip("\n")
    for k, v in {"@@T0@@": num(b["premier_temps_s"]), "@@BEAT@@": str(b["temps_s"])}.items():
        js = js.replace(k, v)
    return js + "\n      // ---- end engine"


def words(sid, key, cls, html, top, style=""):
    """A line of words across the box, centred: cls "titre" (Poppins Bold 110) or "texte" (Medium 52)."""
    return (f'    <div class="{cls}" id="{sid}-{key}" style="left: {BOX_L}px; width: {BOX_W}px; top: {top}px;{" " + style if style else ""}">'
            f'{html}</div>')


def red(word):
    """The one red word of a screen."""
    return f'<span style="color: {ROUGE}">{word}</span>'


def shell(s, css="", body="", js=""):
    """One scene: its opaque ground, the content a scene generator gives, and the scene clock."""
    body = body or f"    <!-- {s['n']}. {s['title']}: nothing yet, the storyboard comes after the bible is approved -->"
    js = js or "      function scene(t) {}"
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {s['ground']}; color: {NUIT if s['ground'] == BLANC else BLANC}; }}
{css}  </style>
  <div id="root" data-composition-id="{s['id']}" data-width="{W}" data-height="{H}">
    <div class="ground" id="{s['id']}-ground" style="background: {s['ground']}"></div>
{body}
  </div>
  <script>
    (() => {{
      // {s['n']}. {s['title'].upper()} ({num(s['start'])} - {num(s['end'])} s). Voice and text: « {s['voice']} »
      // T0, D: the scene in the 60 s timing it is written in; DN: its length in the film as cut; WK: [cut time, written time]
      const ID = "{s['id']}", T0 = {num(s.get('t0', s['start']))}, D = {num(s.get('d0', s['dur']))}, DN = {num(s['dur'])};
      const WK = {json.dumps(s.get('wk', [[0, 0], [s['dur'], s['dur']]]))};
      const warp = (t) => {{ for (let i = 1; i < WK.length; i++) if (t <= WK[i][0]) return WK[i - 1][1] + (t - WK[i - 1][0]) * (WK[i][1] - WK[i - 1][1]) / (WK[i][0] - WK[i - 1][0]); return WK[WK.length - 1][1]; }};
{engine()}
{js}
      function render(t) {{ scene(warp(t)); }}
      const tl = gsap.timeline({{ paused: true }});
      const P = {{ t: 0 }};
      tl.to(P, {{ t: DN, duration: DN, ease: "none", onUpdate: () => render(P.t) }}, 0);
      render(0);
      window.__timelines = window.__timelines || {{}};
      window.__timelines[ID] = tl;
    }})();
  </script>
</template>
"""
