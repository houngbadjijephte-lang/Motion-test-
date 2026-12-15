"""Writes the GoBot x WeLovEya film from music/score.json: index.html (the eight scene hosts and the sounds) and
compositions/<id>.html. A scene with its own generator, tools/gen/<id>.py with build(s) -> (css, body, js), gets its
content from it; the others are empty shells on their ground. Run from anywhere: python3 tools/gen/film.py"""
import importlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402

LATIN = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, "
         "U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")

INDEX = """<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>GoBot × WeLovEya, ton bracelet livré</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* GoBot film kit: the look fixed by the style bible, at film scale (1080 x 1920, 9:16). Written by tools/gen/film.py. */
      @font-face { font-family: Poppins; src: url("assets/fonts/Poppins-500-latin.woff2") format("woff2"); font-weight: 500; font-display: block;
        unicode-range: @@LATIN@@; }
      @font-face { font-family: Poppins; src: url("assets/fonts/Poppins-700-latin.woff2") format("woff2"); font-weight: 700; font-display: block;
        unicode-range: @@LATIN@@; }
      :root { --nuit: @@NUIT@@; --blanc: @@BLANC@@; --rouge: @@ROUGE@@; --bleu: @@BLEU@@; --cyan: @@CYAN@@; }

      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: @@NUIT@@; }
      body { color: @@BLANC@@; font-family: Poppins, sans-serif; font-weight: 500; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: @@NUIT@@; }

      /* every scene: an opaque flat ground (bleu nuit or blanc), never a gradient */
      .ground { position: absolute; inset: 0; }
      .abs { position: absolute; }
      .fill { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }

      /* the words: Poppins only, centred, two sizes per screen at most, 7 words per screen at most */
      .titre { position: absolute; font-weight: 700; font-size: 110px; line-height: 1.05; text-align: center; }
      .texte { position: absolute; font-weight: 500; font-size: 52px; line-height: 1.25; text-align: center; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="@@DUR@@" data-width="1080" data-height="1920">
      <!-- Eight scenes, one per file, cut on the two sounds: music/score.json holds the grids and the scene times.
           @@ETAT@@ -->
@@HOSTS@@
@@AUDIO@@
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
"""


def audio():
    o, t = kit.SCORE["ouverture"], kit.SCORE["son_tendance"]
    end = kit.SCORE["scenes"][-1][2]
    out = [f'      <!-- Scenes 1 and 2: the WeLovEya sound as it is, no loop; its last hit is the cut of scene 3. -->',
           f'      <audio id="son-ouverture" src="{o["fichier"]}" data-start="0" data-duration="{kit.num(o["duree_s"])}" '
           f'data-track-index="2" data-volume="1"></audio>']
    if t.get("fichier"):
        offset = t.get("decalage_s", 0)
        out += [f'      <!-- Scenes 3 to 8: the trending sound, from {kit.num(offset)} s in the file, on the cut of scene 3. -->',
                f'      <audio id="son-tendance" src="{t["fichier"]}" data-start="{kit.num(t["debut_s"])}" '
                f'data-duration="{kit.num(end - t["debut_s"])}" data-media-start="{kit.num(offset)}" data-track-index="3" data-volume="1"></audio>']
    else:
        out.append("      <!-- Scenes 3 to 8: the trending sound, still to come from the client (music/score.json). -->")
    return "\n".join(out)


def main():
    S = kit.scenes()
    for s in S:
        try:
            mod = importlib.import_module(s["id"])
        except ModuleNotFoundError as e:
            if e.name != s["id"]:
                raise
            mod = None
        html = kit.shell(s, *mod.build(s)) if mod else kit.shell(s)
        (kit.ROOT / "compositions" / f"{s['id']}.html").write_text(html, encoding="utf-8")
    hosts = "\n".join(
        f'      <div id="{s["id"]}" class="clip" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
        f'data-start="{kit.num(s["start"])}" data-duration="{kit.num(s["dur"])}" data-track-index="1" data-track-kind="graphics" '
        f'data-width="1080" data-height="1920"></div>' for s in S)
    html = INDEX
    for k, v in {"@@LATIN@@": LATIN, "@@NUIT@@": kit.NUIT, "@@BLANC@@": kit.BLANC, "@@ROUGE@@": kit.ROUGE, "@@BLEU@@": kit.BLEU,
                 "@@CYAN@@": kit.CYAN, "@@DUR@@": kit.num(S[-1]["end"]), "@@ETAT@@": kit.SCORE["scenes_etat"],
                 "@@HOSTS@@": hosts, "@@AUDIO@@": audio()}.items():
        html = html.replace(k, v)
    (kit.ROOT / "index.html").write_text(html, encoding="utf-8")
    print("film written:", " · ".join(f"{s['n']} {s['id']} {kit.num(s['start'])}-{kit.num(s['end'])}" for s in S))


if __name__ == "__main__":
    main()
