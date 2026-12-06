import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]  # the zeroh project
CARDS = [  # name, horizon (fraction of the photo), duotone, alt
    ("sea-black-sleeve-front", 0.304, False, "La manche noire, de face, devant la mer"),
    ("sea-pretty-black-bow", 0.368, True, "La Pretty Mova noire, mains ouvertes"),
    ("sea-two-backs", 0.279, False, "Les deux de dos, face à la mer"),
    ("sea-duo-site", 0.304, False, "Le duo devant la mer"),
    ("sea-pretty-black-down", 0.304, False, "La Pretty Mova noire, tête baissée"),
    ("sea-black-sleeve-profile", 0.367, True, "La manche noire, de profil"),
    ("mock-collar-label-sea", None, False, "L'étiquette MOVA du col, devant la mer"),
    ("sea-pretty-black-hand-2", 0.305, False, "La Pretty Mova noire, la main levée"),
]
BANDS = ["#ff6a00", "#df1c66", "#bf8470"]
cards = []
for i, (n, h, duo, alt) in enumerate(CARDS):
    # every photo on the horizon line (707 px): 4:5 photos in a 520 x 650 card; the label photo is 3:4 (cover, centred)
    hy = h * 650 if h is not None else 0.284375 * 1600 * (520 / 1200) - (1600 * 520 / 1200 - 650) / 2
    top = round(707 - hy, 1)
    d = f'<img class="bande-duo" id="bande-d{i}" src="assets/duo/{n}.jpg" alt="" />' if duo else ""
    cards.append(f'        <div class="abs bande-card" id="bande-c{i}" style="top: {top}px"><img src="assets/src/{n}.jpg" alt="{alt}" />{d}</div>')
    cards.append(f'        <div class="abs bande-band" id="bande-b{i}" style="background: {BANDS[i % 3]}"></div>')
cards = "\n".join(cards)
DUO = [i for i, c in enumerate(CARDS) if c[2]]
html = """<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #08080a; }
    #bande-sea { left: 0; top: -5px; width: 3468px; height: 1935px; }
    #bande-dim { background: #08080a; opacity: 0.25; }
    .bande-card { left: 0; width: 520px; height: 650px; overflow: hidden; }
    .bande-card img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
    .bande-card .bande-duo { opacity: 0; }
    .bande-band { left: 0; top: 420px; width: 60px; height: 800px; }
    #bande-ctop { left: 0; top: 0; width: 1080px; height: 710px; background: #08080a; }
    #bande-cbot { left: 0; top: 710px; width: 1080px; height: 1210px; background: #08080a; }
    #bande-line { background: #ff6a00; }
    #bande-night { left: 0; top: 0; width: 460px; height: 1920px; background: #1b1724; }
  </style>
  <div id="root" data-composition-id="bande" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg class="fx" aria-hidden="true">
      <filter id="bande-mb" x="-0.2" y="-0.2" width="1.4" height="1.4" color-interpolation-filters="sRGB"><feGaussianBlur id="bande-mbf" stdDeviation="0 0" /></filter>
    </svg>
    <div class="lens" id="bande-lens">
      <div class="ground"></div>
      <div class="world" id="bande-world"></div>
      <img class="abs" id="bande-sea" src="assets/src/plate-sea.jpg" alt="La mer à l'heure bleue" />
      <div class="fill" id="bande-dim"></div>
      <div class="fill" id="bande-strip">
@@CARDS@@
        <div class="abs" id="bande-ctop"></div>
        <div class="abs" id="bande-cbot"></div>
        <div class="fill" id="bande-line"></div>
      </div>
      <div class="abs" id="bande-night"></div>
    </div>
  </div>
  <script>
    (() => {
      // 5. LA BANDE (11.5 - 15.67 s). The orange closes onto the horizon line and the night opens from it: the sea is
      // back behind the line. Eight whole photos of the sea run LEFT without ever stopping, each on its own horizon, so
      // the line never breaks; it runs over them. The strip surges on every beat. A colour band passes between two photos
      // (orange, rose vif, pêche), and one photo in four turns orange duotone for one beat. On 15.25 a night band sweeps
      // in from the right and carries the photos away: behind it, the sea alone. It is still crossing at the cut.
      const ID = "bande", T0 = 11.5003, D = 4.1665;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const b = (k) => beatT(k) - T0;
      // the sea (same path in bande, manif and figures): a slow drift LEFT on the film clock
      const seaX = (tf) => -1650 - 61 * (tf - 11.5003);
      // the line: couleurs.html's drain, same numbers on the film clock (the seam's carrier), then the horizon
      const DRAIN = beatT(45.5);
      // the night band (same in manif.html): its left edge, from the right edge on 15.25, accelerating through the cut
      const NIGHT = beatT(55);
      const nightL = (tf) => 1080 - 1540 * EZ.i2(seg(tf, NIGHT, NIGHT + 0.7));
      // the strip: a base speed plus a surge on every beat that dies in TAU; card 8 is centred when the night comes
      const V0 = 700, VS = 1700, TAU = 0.15, PITCH = 580;
      const BEATS = [0, 1, 2, 3, 4, 5, 6, 7, 8].map((k) => b(46 + k));
      const S = (t) => BEATS.reduce((s, tk) => s + (t > tk ? VS * TAU * (1 - Math.exp(-(t - tk) / TAU)) : 0), V0 * t);
      const X0 = 280 - 7 * PITCH + S(b(55));
      // the night pushes the strip out LEFT (cards, bands and line): gone by 15.60, so nothing is left to vanish at the cut
      const carry = (tf) => 1500 * EZ.i2(seg(tf, NIGHT, T0 + D));
      const cardX = (i, t) => X0 + i * PITCH - S(t) - carry(T0 + t);
      const cards = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => $(`c${i}`)), bands = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => $(`b${i}`));
      // the duotone beat of a card: the beat in which it passes the middle of the frame
      const DUO = @@DUO@@.map((i) => {
        let best = 0, bd = 1e9;
        BEATS.forEach((tk, k) => { const dd = Math.abs(cardX(i, tk + BEAT / 2) + 260 - 540); if (dd < bd) { bd = dd; best = k; } });
        return { el: $(`d${i}`), a: BEATS[best], z: BEATS[best] + BEAT };
      });
      const sea = $("sea"), strip = $("strip"), line = $("line"), ctop = $("ctop"), cbot = $("cbot"), night = $("night");

      function scene(t) {
        const tf = T0 + t;
        sea.style.transform = `translateX(${seaX(tf).toFixed(1)}px)`;
        cards.forEach((el, i) => {
          const x = cardX(i, t);
          el.style.transform = `translateX(${x.toFixed(1)}px)`;
          bands[i].style.transform = `translateX(${(x + 520).toFixed(1)}px)`;
        });
        DUO.forEach((d) => { d.el.style.opacity = t >= d.a && t < d.z ? "1" : "0"; });
        const k = EZ.o3(seg(tf, DRAIN, DRAIN + 0.25));
        const h = lerp(1920, 6, k), c = lerp(960, 710, k);
        line.style.transform = `translate(${(-carry(tf)).toFixed(1)}px,${(c - 960).toFixed(2)}px) scale(1,${(h / 1920).toFixed(5)})`;
        // the night opens from the line once the line is thin
        const op = EZ.o3(seg(t, 0.04, 0.45));
        ctop.style.transform = `translateY(${(-712 * op).toFixed(1)}px)`;
        cbot.style.transform = `translateY(${(1212 * op).toFixed(1)}px)`;
        const L = nightL(tf);
        night.style.transform = `translateX(${L.toFixed(1)}px)`;
        strip.style.clipPath = L < 1080 ? `inset(0 ${(1080 - Math.max(L, 0)).toFixed(1)}px 0 0)` : "none";
      }
      function render(t) { placeWorld(camAt(t)); scene(t); lensAt(t); }
      const tl = gsap.timeline({ paused: true });
      const P = { t: 0 };
      tl.to(P, { t: D, duration: D, ease: "none", onUpdate: () => render(P.t) }, 0);
      render(0);
      window.__timelines = window.__timelines || {};
      window.__timelines[ID] = tl;
    })();
  </script>
</template>
"""
if __name__ == "__main__":  # boucle.py imports the photo list without writing
    (ROOT / "compositions" / "bande.html").write_text(html.replace("@@CARDS@@", cards).replace("@@DUO@@", str(DUO)))
    print("bande written", DUO)
