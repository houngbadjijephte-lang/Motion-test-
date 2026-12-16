"""Writes the GoBot x WeLovEya film from music/score.json: index.html (the eight scene hosts and the soundtrack) and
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
      /* Inter (OFL), the iPhone's screen. Named GoInter: HyperFrames swaps the name « Inter » for its own bundle */
      @font-face { font-family: GoInter; src: url("assets/fonts/Inter-400-latin.woff2") format("woff2"); font-weight: 400; font-display: block; }
      @font-face { font-family: GoInter; src: url("assets/fonts/Inter-500-latin.woff2") format("woff2"); font-weight: 500; font-display: block; }
      @font-face { font-family: GoInter; src: url("assets/fonts/Inter-600-latin.woff2") format("woff2"); font-weight: 600; font-display: block; }
      @font-face { font-family: GoInter; src: url("assets/fonts/Inter-700-latin.woff2") format("woff2"); font-weight: 700; font-display: block; }
      /* Noto Color Emoji (OFL), cut down to the emojis the WhatsApp screen uses */
      @font-face { font-family: GoEmoji; src: url("assets/fonts/NotoColorEmoji-gobot.ttf") format("truetype"); font-display: block; }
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
      <!-- Eight scenes, one per file, cut on the bars of the soundtrack: music/score.json holds its grid and the scene times.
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
    b, v, m = kit.SCORE["bande_son"], kit.SCORE.get("voix", {}), kit.SCORE.get("montage", {})
    end = kit.scenes()[-1]["end"]
    song = m.get("musique", {}).get("fichier", b["fichier"])
    out = ["      <!-- The soundtrack: the beat of « Moyo Piano » (voice removed), from 0 s, whole bars taken out for the",
           "           short cut (music/raccourcir.py), in the background under the voice-over (score.json: bande_son.role). -->",
           f'      <audio id="bande-son" src="{song}" data-start="0" data-duration="{kit.num(end)}" '
           f'data-media-start="{kit.num(b.get("debut_source_s", 0))}" data-track-index="2" data-volume="{b.get("volume_film", 1)}"></audio>']
    if v.get("fichier"):
        out += ["      <!-- The voice-over, in front of the music. -->",
                f'      <audio id="voix" src="{v["fichier"]}" data-start="0" data-duration="{kit.num(end)}" '
                f'data-track-index="3" data-volume="1"></audio>']
    else:
        out.append("      <!-- The voice-over: still to come from the user (music/score.json: voix). -->")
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
    # the decor: the studio ground and its tiles, under the scenes for the whole film (tools/gen/decor.py)
    end = S[-1]["end"]
    deco = {"n": 0, "id": "decor", "title": "décor", "ground": kit.BLANC, "voice": "(none: the studio under the scenes)",
            "start": 0, "end": end, "dur": end}
    (kit.ROOT / "compositions" / "decor.html").write_text(kit.shell(deco, *importlib.import_module("decor").build(deco)), encoding="utf-8")
    hosts = (f'      <div id="decor" class="clip" data-composition-id="decor" data-composition-src="compositions/decor.html" '
             f'data-start="0" data-duration="{kit.num(end)}" data-track-index="0" data-track-kind="graphics" '
             f'data-width="1080" data-height="1920"></div>\n')
    hosts += "\n".join(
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
