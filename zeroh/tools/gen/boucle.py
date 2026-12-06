"""The site's 16:9 loop (1920 x 1080, 16 s, silent, no text): its own small project, site/ (site/assets is a link to
the film's assets), with site/index.html and site/compositions/boucle.html.
The heart of the film, shot 5, on its own: the eight photos of the sea run LEFT along the horizon, each on its own
horizon line, with a colour band between two photos and the orange line over them. Every 2 s the strip surges by
part of a photo, then drifts; it moves exactly one photo per 2 s, so the last frame runs into the first.
Run: python3 tools/gen/boucle.py"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]  # the zeroh project
from bande import CARDS, BANDS  # the same photos, horizons and band colours as shot 5

W, H = 1920, 1080
HZ = 450                       # the horizon line in the frame
SEA_H = 1240                   # the plate (2752 x 1536) shown 1240 px high: its horizon (36.796 %) on HZ
SEA_W = 2752 * SEA_H / 1536
SEA_TOP = HZ - 0.36796 * SEA_H
CW, CH, BW, BH = 480, 600, 54, 740  # a photo, a band (shot 5's sizes at 600 / 650)
P = CW + BW                    # the pitch: one photo and its band
L, T = 16.0, 2.0               # the loop, and a surge every T

cards = []
for i, (n, h, duo, alt) in enumerate(CARDS):
    if h is not None:
        hy = h * CH
    else:  # the label photo is 3:4 (1200 x 1600) in a 4:5 card: cover, centred; its horizon at 28.4375 %
        k = CW / 1200
        hy = 0.284375 * 1600 * k - (1600 * k - CH) / 2
    d = f'<img class="boucle-duo" id="boucle-d{i}" src="assets/duo/{n}.jpg" alt="" />' if duo else ""
    cards.append(f'      <div class="boucle-card" id="boucle-c{i}" style="top: {HZ - hy:.1f}px"><img src="assets/src/{n}.jpg" alt="{alt}" />{d}</div>')
    cards.append(f'      <div class="boucle-band" id="boucle-b{i}" style="background: {BANDS[i % 3]}"></div>')
DUO = [i for i, c in enumerate(CARDS) if c[2]]

scene = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #08080a; }}
    #boucle-sea {{ position: absolute; left: -240px; top: {SEA_TOP:.1f}px; width: {SEA_W:.1f}px; height: {SEA_H}px; }}
    #boucle-dim {{ position: absolute; inset: 0; background: #08080a; opacity: 0.25; }}
    .boucle-card {{ position: absolute; left: 0; width: {CW}px; height: {CH}px; overflow: hidden; }}
    .boucle-card img {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; display: block; }}
    .boucle-card .boucle-duo {{ opacity: 0; }}
    .boucle-band {{ position: absolute; left: 0; top: {HZ - 265}px; width: {BW}px; height: {BH}px; }}
    #boucle-line {{ position: absolute; left: 0; top: {HZ}px; width: {W}px; height: 6px; background: #ff6a00; }}
  </style>
  <div id="root" data-composition-id="boucle" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <img id="boucle-sea" src="assets/src/plate-sea.jpg" alt="La mer à l'heure bleue" />
    <div id="boucle-dim"></div>
    <div id="boucle-strip">
{chr(10).join(cards)}
      <div id="boucle-line"></div>
    </div>
  </div>
  <script>
    (() => {{
      // LA BOUCLE (16 s, then again). The sea at the blue hour, the orange line on its horizon, and the eight photos
      // of the shoot running LEFT along it, each on its own horizon. Every 2 s the strip surges, then drifts on: one
      // photo per 2 s, eight photos in 16 s, so the last frame runs into the first. When a duotone photo reaches the
      // middle, it turns orange for one second.
      const W = {W}, P = {P}, N = {len(CARDS)}, L = {L}, T = {T}, CW = {CW};
      const TAU = 0.35, SHARE = 0.5; // half of each photo's travel is in the surge
      const A = SHARE * P, B = A / (TAU * (1 - Math.exp(-T / TAU))), V0 = (P - A) / T;
      // the strip's travel: a drift plus a surge on every T that dies in TAU; S(t + T) = S(t) + P, S(L) = N * P
      const S = (t) => {{ const n = Math.floor(t / T + 1e-9), f = t - n * T; return V0 * t + n * A + B * TAU * (1 - Math.exp(-f / TAU)); }};
      // photo k is in the middle half a second after the k-th surge
      const X0 = W / 2 - CW / 2 + S(0.5);
      const wrap = (x) => ((((x + P) % (N * P)) + N * P) % (N * P)) - P;
      const $ = (s) => document.getElementById("boucle-" + s);
      const cards = [...Array(N).keys()].map((i) => $("c" + i)), bands = [...Array(N).keys()].map((i) => $("b" + i));
      const DUO = {DUO}.map((i) => ({{ el: $("d" + i), i }}));

      function render(t) {{
        const s = S(t);
        cards.forEach((el, i) => {{
          const x = wrap(X0 + i * P - s);
          el.style.transform = `translateX(${{x.toFixed(1)}}px)`;
          bands[i].style.transform = `translateX(${{(x + CW).toFixed(1)}}px)`;
        }});
        // a duotone photo turns orange from the surge that brings it to the middle, for one second
        const k = Math.floor(t / T + 1e-9) % N, f = t - Math.floor(t / T + 1e-9) * T;
        DUO.forEach((d) => {{ d.el.style.opacity = d.i === k && f < 1.0 ? "1" : "0"; }});
      }}
      const tl = gsap.timeline({{ paused: true }});
      const PR = {{ t: 0 }};
      tl.to(PR, {{ t: L, duration: L, ease: "none", onUpdate: () => render(PR.t) }}, 0);
      render(0);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["boucle"] = tl;
    }})();
  </script>
</template>
"""

root = f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>ZEROH MOVA, la boucle du site</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* The site's 16:9 loop: no text, no sound. Written by ../tools/gen/boucle.py. */
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #08080a; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #08080a; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="site" data-start="0" data-duration="{L:g}" data-width="{W}" data-height="{H}">
      <div id="boucle" class="clip" data-composition-id="boucle" data-composition-src="compositions/boucle.html" data-start="0" data-duration="{L:g}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["site"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
(ROOT / "site" / "compositions" / "boucle.html").write_text(scene)
(ROOT / "site" / "index.html").write_text(root)
print("site/index.html + site/compositions/boucle.html written", "pitch", P, "loop", L)
