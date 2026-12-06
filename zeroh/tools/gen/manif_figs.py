import pathlib, json
ROOT = pathlib.Path(__file__).resolve().parents[2]  # the zeroh project
CR, PE, MV, PS = "#dad4c2", "#bf8470", "#9089a3", "#d2456b"
WORDS = [("Il", CR), ("n'existe", PE), ("aucun", MV), None, ("monde,", PS), ("aucune", CR), None,
         ("galaxie,", PE), ("où", MV), ("tu es", PS), None, ("destiné", CR), ("à", PE)]
def quote(pre):
    out, i, line = [], 0, []
    for w in WORDS:
        if w is None:
            out.append(" ".join(line) + "<br />"); line = []; continue
        line.append(f'<span class="{pre}-w" id="{pre}-w{i}" style="color: {w[1]}">{w[0]}</span>'); i += 1
    line.append(f'<b id="{pre}-last">échouer.</b>')
    out.append(" ".join(line))
    return "\n          ".join(out)
QCSS = """    #@@-q { left: 120px; top: 860px; width: 860px; font-family: Syne, sans-serif; font-weight: 400; font-size: 80px; line-height: 1.1; color: #f5f5f5; white-space: nowrap; }
    .@@-w { display: inline-block; }
    #@@-last { display: inline-block; color: #ff6a00; font-weight: 800; transform-origin: 0 70%; }
    #@@-grad { background: linear-gradient(rgba(8, 8, 10, 0) 34%, rgba(8, 8, 10, 0.62) 44%, rgba(8, 8, 10, 0.72) 100%); }
    #@@-sea { left: 0; top: -5px; width: 3468px; height: 1935px; }"""
HEAD = """<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #08080a; }
@@QCSS@@
@@CSS@@
  </style>
  <div id="root" data-composition-id="@@" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg class="fx" aria-hidden="true">
      <filter id="@@-mb" x="-0.2" y="-0.2" width="1.4" height="1.4" color-interpolation-filters="sRGB"><feGaussianBlur id="@@-mbf" stdDeviation="0 0" /></filter>
    </svg>
    <div class="lens" id="@@-lens">
      <div class="ground"></div>
      <div class="world" id="@@-world"></div>
      <img class="abs" id="@@-sea" src="assets/src/plate-sea.jpg" alt="La mer à l'heure bleue" />
"""
TAIL = """      function render(t) { placeWorld(camAt(t)); scene(t); lensAt(t); }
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
def head(pre, css):
    return HEAD.replace("@@QCSS@@", QCSS).replace("@@CSS@@", css).replace("@@", pre)

# ---------------------------------------------------------------- 6. manifeste
manif = head("manif", """    #manif-dim { background: #08080a; opacity: 0.25; }
    #manif-grad { opacity: 0; }
    #manif-night { left: 0; top: 0; width: 460px; height: 1920px; background: #1b1724; }
    .manif-w, #manif-last { opacity: 0; }""") + """      <div class="fill" id="manif-dim"></div>
      <div class="fill" id="manif-grad"></div>
      <div class="abs" id="manif-q">
          @@Q@@
      </div>
      <div class="abs" id="manif-night"></div>
    </div>
  </div>
  <script>
    (() => {
      // 6. LE MANIFESTE (15.67 - 19.0 s). A breath: the night band leaves LEFT and the sea alone slides slowly on. The
      // song closes in. The site's manifesto writes itself word by word on the half-beats, each word in a colour of the
      // photos (crème, pêche, mauve, rose), arriving from the right, the current. One beat of silence (18.17): nothing
      // moves but the sea. Then « échouer. » lands alone, in orange and bold, with the song coming back (18.58).
      const ID = "manif", T0 = 15.6668, D = 3.3332;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const seaX = (tf) => -1650 - 61 * (tf - 11.5003);
      const NIGHT = beatT(55);
      const nightL = (tf) => 1080 - 1540 * EZ.i2(seg(tf, NIGHT, NIGHT + 0.7));
      // the words on the half-beats from 16.08 (music/score.json cues.words), « échouer. » on 18.58
      const CUES = [16.0834, 16.2918, 16.5001, 16.7084, 16.9168, 17.1251, 17.3334, 17.5417, 17.7501, 17.9584].map((c) => c - T0);
      const LAST = 18.5833 - T0;
      const words = CUES.map((c, i) => [$(`w${i}`), c]);
      const sea = $("sea"), dim = $("dim"), grad = $("grad"), night = $("night"), last = $("last");

      function scene(t) {
        const tf = T0 + t;
        sea.style.transform = `translateX(${seaX(tf).toFixed(1)}px)`;
        night.style.transform = `translateX(${nightL(tf).toFixed(1)}px)`;
        dim.style.opacity = (0.25 * (1 - EZ.io2(seg(t, 0, 0.6)))).toFixed(3);
        grad.style.opacity = EZ.io2(seg(t, 0.25, 0.85)).toFixed(3);
        words.forEach(([el, c]) => {
          el.style.opacity = seg(t, c - 0.04, c + 0.04).toFixed(3);
          el.style.transform = `translateX(${(46 * (1 - EZ.o3(seg(t, c - 0.04, c + 0.22)))).toFixed(1)}px)`;
        });
        // « échouer. » slams down onto its beat: big to its size, no fade in
        last.style.opacity = t >= LAST - 0.01 ? "1" : "0";
        last.style.transform = `scale(${(1 + 0.4 * (1 - EZ.o4(seg(t, LAST - 0.01, LAST + 0.2)))).toFixed(4)})`;
      }
""" + TAIL
manif = manif.replace("@@Q@@", quote("manif"))
(ROOT / "compositions" / "manif.html").write_text(manif)

# ---------------------------------------------------------------- 7. figures
FIGS = ["soulever", "photographier", "skater", "fete", "mixer", "jongler", "peindre", "chanter"]
ALT = {"soulever": "soulever", "photographier": "photographier", "skater": "skater (la figure du logo)", "fete": "faire la fête",
       "mixer": "mixer", "jongler": "jongler", "peindre": "peindre", "chanter": "chanter"}
SIZE = {"soulever": (233, 258), "photographier": (196, 264), "skater": (184, 270), "fete": (224, 346), "mixer": (223, 274),
        "jongler": (202, 274), "peindre": (229, 294), "chanter": (212, 277)}
figs, geo = [], []
for i, n in enumerate(FIGS):
    col, row = i % 2, i // 2
    cx, top = (290 if col == 0 else 790), 200 + row * 440
    H = 435 if n == "skater" else 345
    W = round(H * SIZE[n][0] / SIZE[n][1], 1)
    figs.append(f'        <img class="abs figures-f" id="figures-f{i}" src="assets/fig8svg/{n}.svg" alt="Figure orange : {ALT[n]}" style="left: {cx - W / 2:.1f}px; top: {top}px; width: {W}px; height: {H}px" />')
    geo.append([cx, top + H / 2])
figs = "\n".join(figs)
bandsk = "\n".join(f'        <div class="abs figures-band" id="figures-k{k}" style="top: {k * 320}px"></div>' for k in range(6))
fig = head("figures", """    #figures-grad { opacity: 1; }
    .figures-band { left: 0; width: 1080px; height: 320px; background: #08080a; }
    .figures-f { opacity: 0; }
    #figures-tee { left: 110px; top: 312px; width: 860px; height: 1075px; overflow: hidden; }
    #figures-tee img { display: block; width: 100%; height: 100%; object-fit: cover; }""") + """      <div class="fill" id="figures-grad"></div>
      <div class="abs" id="figures-q">
          @@Q@@
      </div>
      <div class="fill" id="figures-black">
@@BANDS@@
@@FIGS@@
      </div>
      <div class="abs" id="figures-tee"><img src="assets/src/tee-figures-orange.jpg" alt="Le t-shirt noir aux huit figures orange, devant la mer" /></div>
    </div>
  </div>
  <script>
    (() => {
      // 7. LES FIGURES (19.0 - 22.33 s). The beat opens: black bands sweep the sea and the manifesto from right to left,
      // the shot is on black. The eight figures of the print fall one per half-beat, all orange as on the t-shirt, each
      // with a little hop: soulever, photographier, skater, faire la fête, mixer, jongler, peindre, chanter. On 20.67 the
      // seven others step back and the logo figure (the skater) slides to the centre and grows. On 21.5 the black slides
      // away LEFT and the black t-shirt with the eight orange figures comes in on the sea from the right, whole; it
      // leaves LEFT at speed into the cut, where I FEEL comes in at the same speed.
      const ID = "figures", T0 = 19.0, D = 3.3332;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const b = (k) => beatT(k) - T0;
      const seaX = (tf) => -1650 - 61 * (tf - 11.5003);
      const GEO = @@GEO@@; // each figure's centre
      const SK = 2, CENTRE = b(68), TEE = b(70), OUT = D - 0.4;
      const sea = $("sea"), q = $("q"), grad = $("grad"), black = $("black"), tee = $("tee");
      const bands = [0, 1, 2, 3, 4, 5].map((k) => $(`k${k}`));
      const figs = GEO.map((g, i) => ({ el: $(`f${i}`), c: i * BEAT / 2, g }));

      function scene(t) {
        const tf = T0 + t;
        sea.style.transform = `translateX(${seaX(tf).toFixed(1)}px)`;
        // the black bands: six bands of 320 px from the right, top first, 0.28 s each
        bands.forEach((el, k) => {
          el.style.transform = `translateX(${(1080 * (1 - EZ.o4(seg(t, k * 0.025, k * 0.025 + 0.28)))).toFixed(1)}px)`;
        });
        const covered = t > 0.45;
        q.style.visibility = covered ? "hidden" : "visible";
        grad.style.visibility = covered ? "hidden" : "visible";
        // each figure falls onto its half-beat, then hops once; on 20.67 the others step back and the skater takes the centre
        const back = EZ.o3(seg(t, CENTRE, CENTRE + 0.4)), mid = EZ.io3(seg(t, CENTRE, CENTRE + 0.45));
        figs.forEach(({ el, c, g }, i) => {
          const fall = -110 * (1 - EZ.i2(seg(t, c - 0.12, c)));
          const hop = -36 * Math.sin(Math.PI * seg(t, c + 0.03, c + 0.25));
          el.style.opacity = seg(t, c - 0.12, c - 0.08).toFixed(3);
          if (i === SK) {
            const dx = (540 - g[0]) * mid, dy = (900 - g[1]) * mid, s = 1 + 0.9 * mid;
            el.style.transform = `translate(${dx.toFixed(1)}px,${(fall + hop + dy).toFixed(1)}px) scale(${s.toFixed(4)})`;
          } else {
            el.style.transform = `translateY(${(fall + hop).toFixed(1)}px) scale(${(1 - 0.45 * back).toFixed(4)})`;
          }
        });
        // on 21.5 the black slides away LEFT and the t-shirt comes in on the sea from the right; it leaves at speed
        black.style.transform = `translateX(${(-1250 * EZ.i3(seg(t, TEE - 0.12, TEE + 0.3))).toFixed(1)}px)`;
        const tx = 1100 * (1 - EZ.o4(seg(t, TEE, TEE + 0.45))) - 40 * Math.max(0, t - TEE) - 700 * EZ.i4(seg(t, OUT, D));
        tee.style.transform = `translateX(${tx.toFixed(1)}px)`;
        tee.style.visibility = t >= TEE - 0.02 ? "visible" : "hidden";
      }
""" + TAIL
fig = fig.replace("@@Q@@", quote("figures")).replace("@@BANDS@@", bandsk).replace("@@FIGS@@", figs).replace("@@GEO@@", json.dumps(geo))
(ROOT / "compositions" / "figures.html").write_text(fig)
print("manif + figures written")
