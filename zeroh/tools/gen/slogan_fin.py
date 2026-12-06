import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]  # the zeroh project
TAIL = """      const tl = gsap.timeline({ paused: true });
      const P = { t: 0 };
      tl.to(P, { t: D, duration: D, ease: "none", onUpdate: () => render(P.t) }, 0);
      render(0);
      window.__timelines = window.__timelines || {};
      window.__timelines[ID] = tl;
    })();
  </script>
</template>
"""
# ---------------------------------------------------------------- 8. slogan
LINES = [("l1", "I FEEL", 300, "#df1c66", ["#ff6a00", "#254e84"]),
         ("l2", "THE", 630, "#ff6a00", ["#bf8470", "#9089a3"]),
         ("l3", "ZEROH", 960, "#ff9142", ["#c20308", "#254e84"])]
echoes, mains = [], []
for key, w, top, c, ec in LINES:
    for j in (2, 1):
        echoes.append(f'        <div class="slogan-t" id="slogan-{key}-e{j}" style="top: {top}px; color: {ec[j - 1]}" aria-hidden="true">{w}</div>')
    mains.append(f'        <div class="slogan-t" id="slogan-{key}" style="top: {top}px; color: {c}">{w}</div>')
CITIES = [("PARIS", 292.0), ("LONDRES", 488.0), ("NEW YORK", 555.0), ("COTONOU", 525.8), ("PÉKIN", 309.8)]
x, cities, centres = 0.0, [], []
for i, (n, w) in enumerate(CITIES):
    cities.append(f'          <span class="slogan-city" id="slogan-c{i}" style="left: {x:.1f}px">{n}</span>')
    centres.append(round(x + w / 2, 1)); x += w + 70
TRIO = "\n".join(f'        <div class="echo slogan-trio" id="slogan-te{j}" style="background: {c}"></div>' for j, c in ((3, "#254e84"), (2, "#df1c66"), (1, "#ff6a00")))
slogan = """<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #08080a; }
    @font-face { font-family: Anton; src: url("assets/fonts/Anton-latin.woff2") format("woff2"); font-weight: 400; font-display: block; }
    .slogan-t { position: absolute; left: 60px; font-family: Anton, sans-serif; font-weight: 400; font-size: 370px; line-height: 330px; height: 330px; white-space: nowrap; }
    #slogan-hz { left: 0; top: 704px; width: 1080px; height: 6px; background: #ff6a00; transform-origin: 100% 50%; }
    #slogan-void { left: 614.5px; top: 1019px; width: 30px; height: 205px; border-radius: 15px; background: #08080a; }
    .slogan-trio { left: 90px; top: 1260px; width: 900px; height: 1125px; }
    .slogan-trio.echo { -webkit-mask-image: url("assets/cut/sea-trio.png"); mask-image: url("assets/cut/sea-trio.png"); }
    #slogan-cl { left: 0; top: 1640px; width: 1080px; height: 5px; background: #ff6a00; transform-origin: 100% 50%; }
    #slogan-cities { left: 0; top: 1568px; width: 0; height: 70px; }
    .slogan-city { position: absolute; top: 0; font-family: Syne, sans-serif; font-weight: 800; font-size: 58px; line-height: 70px; letter-spacing: 0.02em; white-space: nowrap; color: #f5f5f5; }
  </style>
  <div id="root" data-composition-id="slogan" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg class="fx" aria-hidden="true">
      <filter id="slogan-mb" x="-0.2" y="-0.2" width="1.4" height="1.4" color-interpolation-filters="sRGB"><feGaussianBlur id="slogan-mbf" stdDeviation="0 0" /></filter>
    </svg>
    <div class="lens" id="slogan-lens">
      <div class="ground"></div>
      <div class="world" id="slogan-world">
        <div class="abs" id="slogan-hz"></div>
@@TRIO@@
        <img class="cut slogan-trio" id="slogan-trio" src="assets/cut/sea-trio.png" alt="Le trio, détouré" />
@@ECHOES@@
        <div class="abs" id="slogan-void"></div>
@@MAINS@@
        <div class="abs" id="slogan-cl"></div>
        <div class="abs" id="slogan-cities">
@@CITIES@@
        </div>
      </div>
    </div>
  </div>
  <script>
    (() => {
      // 8. I FEEL THE ZEROH (22.33 - 25.67 s). I FEEL, THE, ZEROH slam in from the right, one per beat, very big
      // (Anton 370 px), each with two colour echoes that stretch on the beat. On an orange line at the bottom the cities
      // run, one per beat, the current one in orange. From 23.58 the three lines change colour on every beat. On 24.83 the
      // trio, cut out, rises under the slogan with its echoes. On 25.25 everything turns orange and the camera dives into
      // the O of ZEROH, faster and faster: its black inside fills the frame at the cut. The O's inside is held by a black
      // stadium (#slogan-void), the carrier: on the other side of the cut it is the black disc of the end card.
      const ID = "slogan", T0 = 22.3332, D = 3.3332;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const b = (k) => beatT(k) - T0;
      const O = "#ff6a00";
      // each line: in from the right on its beat (o4, 0.4 s, 700 px: the t-shirt left at that speed), echoes trailing
      const LINES = [["l1", b(72)], ["l2", b(73)], ["l3", b(74)]].map(([k, tin]) => ({ el: $(k), echoes: [$(`${k}-e1`), $(`${k}-e2`)], tin }));
      const lineX = (L, t) => 700 * (1 - EZ.o4(seg(t, L.tin, L.tin + 0.4)));
      const BASE = [["#df1c66", "#ff6a00", "#254e84"], ["#ff6a00", "#bf8470", "#9089a3"], ["#ff9142", "#c20308", "#254e84"]];
      const C = ["#df1c66", "#ff6a00", "#ff9142", "#c20308", "#bf8470"], E = ["#254e84", "#9089a3", "#dad4c2", "#d2456b", "#c20308"];
      const COL = [b(75), b(76), b(77), b(78)], ALLO = b(79);
      // the cities: one per beat from 23.17, nudged to the centre (o3, 0.3 s); the current one is orange
      const CENTRES = @@CENTRES@@;
      const CITY = [b(74), b(75), b(76), b(77), b(78)];
      const cityEls = [0, 1, 2, 3, 4].map((i) => $(`c${i}`));
      // the row comes in from the right with Paris (23.17), then holds each city until the next beat
      const off = (i) => 540 - CENTRES[i];
      const ROW = [[CITY[0] - 0.4, off(0) + 900], [CITY[0], off(0), "o3"]];
      for (let i = 1; i < CITY.length; i++) ROW.push([CITY[i], off(i - 1), "lin"], [CITY[i] + 0.3, off(i), "o3"]);
      // the trio rises on 24.83 with three echoes trailing under it
      const TRIO = b(78);
      const trio = $("trio"), tEchoes = [$("te1"), $("te2"), $("te3")];
      const trioY = (t) => 760 * (1 - EZ.o4(seg(t, TRIO, TRIO + 0.42)));
      // the dive: from 25.25 the camera brings the O's inside (629.5, 1121.5) to (540, 470) and zooms in on it, faster
      // and faster (ln zoom = LZ * i3): at the cut the inside is 3200 px wide, the end card's disc at its first frame
      const PO = [629.5, 1121.5], QE = [540, 470], DIVE = ALLO, LZ = Math.log(3200 / 30);
      const hz = $("hz"), cline = $("cl"), row = $("cities");

      function scene(t) {
        const tf = T0 + t;
        // colours: the storyboard's, then one step per beat from 23.58, then all orange from 25.25
        const k = COL.reduce((n, c) => (t >= c ? n + 1 : n), -1), allO = t >= ALLO;
        LINES.forEach((L, i) => {
          trail(L.el, L.echoes, (u) => [lineX(L, u), 0], t, tf, 20, 0.035);
          const on = t >= L.tin - 0.01;
          [L.el, ...L.echoes].forEach((el) => { el.style.visibility = on ? "visible" : "hidden"; });
          const cs = allO ? [O, O, O] : k < 0 ? BASE[i] : [C[(k + i) % 5], E[(k + i) % 5], E[(k + i + 2) % 5]];
          L.el.style.color = cs[0]; L.echoes[0].style.color = cs[1]; L.echoes[1].style.color = cs[2];
        });
        hz.style.transform = `scaleX(${EZ.o4(seg(t, 0, 0.4)).toFixed(4)})`;
        cline.style.transform = `scaleX(${EZ.o3(seg(t, CITY[0] - 0.3, CITY[0])).toFixed(4)})`;
        row.style.transform = `translateX(${path(ROW, t, 1)[0].toFixed(1)}px)`;
        const cur = CITY.reduce((n, c) => (t >= c ? n + 1 : n), -1);
        cityEls.forEach((el, i) => { el.style.color = allO || i === cur ? O : "#f5f5f5"; });
        const ty = trioY(t), gap = 22 * (1 + 1.4 * kick(tf, 0.15));
        trio.style.transform = `translateY(${ty.toFixed(1)}px)`;
        tEchoes.forEach((e, j) => { e.style.transform = `translateY(${(trioY(t - (j + 1) * 0.04) + (j + 1) * gap).toFixed(1)}px)`; });
        // the dive
        const u = seg(t, DIVE, D), Z = Math.exp(LZ * EZ.i3(u)), m = EZ.o3(u);
        const qx = lerp(PO[0], QE[0], m), qy = lerp(PO[1], QE[1], m);
        world.style.transform = `translate(${qx.toFixed(2)}px,${qy.toFixed(2)}px) scale(${Z.toFixed(4)}) translate(${-PO[0]}px,${-PO[1]}px)`;
      }
      function render(t) { scene(t); lensAt(t); }
""" + TAIL
slogan = (slogan.replace("@@TRIO@@", TRIO).replace("@@ECHOES@@", "\n".join(echoes)).replace("@@MAINS@@", "\n".join(mains))
          .replace("@@CITIES@@", "\n".join(cities)).replace("@@CENTRES@@", str(centres)))
(ROOT / "compositions" / "slogan.html").write_text(slogan)

# ---------------------------------------------------------------- 9. fin
# The client's ending: the Instagram profile's grid, full frame, @zeroh_mova above it and the site's name below it.
GRID = ["sea-duo-site", "sea-trio", "sea-black-sleeve-front", "desert-red-sleeve-sit", "sea-pretty-red",
        "desert-pretty-red-back", "sea-pretty-black-bow", "sea-pretty-black-durag", "sea-two-backs"]
GALT = ["Deux modèles en Pretty Mova rouge et noire devant la mer", "Le trio en manches rouges et roses devant la mer",
        "La manche noire, de face, devant la mer", "La manche rouge, assis dans le désert", "La Pretty Mova rouge devant la mer",
        "La Pretty Mova rouge, de dos, dans le désert", "La Pretty Mova noire, mains ouvertes", "La Pretty Mova noire au durag",
        "Deux dos, « Gotta be dump to not believe that »"]
GW, GG = 356, 6                       # three columns of 3:4 tiles, 6 px orange gaps, edge to edge
GH = GW * 4 / 3
GTOP = (1920 - (3 * GH + 2 * GG)) / 2 + 40   # as on the frame the client chose: 281.8 to 1718.2
ROWS = []
for r in range(3):
    tiles = []
    for c in range(3):
        i = r * 3 + c
        tiles.append(f'            <img class="fin-tile" src="assets/src/{GRID[i]}.jpg" alt="{GALT[i]}" style="left: {c * (GW + GG)}px" />')
    ROWS.append(f'          <div class="abs fin-row" id="fin-row{r + 1}" style="top: {GTOP + r * (GH + GG):.2f}px">\n' + "\n".join(tiles) + "\n          </div>")
fin = """<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #ff6a00; }
    #fin-ground { position: absolute; inset: 0; background: #ff6a00; }
    .fin-t { position: absolute; left: 0; width: 1080px; text-align: center; font-family: Syne, sans-serif; font-weight: 800; font-size: 56px; line-height: 1; color: #08080a; white-space: nowrap; }
    #fin-site { transform-origin: 540px 34px; }
    #fin-line { left: 178px; top: 1812px; width: 724px; height: 6px; border-radius: 3px; background: #08080a; transform-origin: 0 50%; transform: scaleX(0); }
    #fin-disc { border-radius: 50%; background: #08080a; }
    .fin-row { left: 0; width: 1080px; height: @@GH@@px; }
    .fin-tile { position: absolute; top: 0; display: block; width: @@GW@@px; height: @@GH@@px; object-fit: cover; }
  </style>
  <div id="root" data-composition-id="fin" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg class="fx" aria-hidden="true">
      <filter id="fin-mb" x="-0.2" y="-0.2" width="1.4" height="1.4" color-interpolation-filters="sRGB"><feGaussianBlur id="fin-mbf" stdDeviation="0 0" /></filter>
    </svg>
    <div class="lens" id="fin-lens">
      <div id="fin-ground"></div>
      <div class="fill" id="fin-settle">
        <div class="world" id="fin-world">
          <div class="fin-t" id="fin-handle" style="top: 152px">@zeroh_mova</div>
@@ROWS@@
          <div class="fin-t" id="fin-site" style="top: 1748px">zerohmova.com</div>
          <div class="abs" id="fin-line"></div>
          <div class="abs" id="fin-disc"></div>
        </div>
      </div>
    </div>
  </div>
  <script>
    (() => {
      // 9. @zeroh_mova, the profile (25.67 - 30 s). Out of the O of ZEROH: its black inside becomes the o of @zeroh_mova.
      // The camera pulls back and pans up to that o (the arrival): a fast snap that keeps the dive's speed across the
      // cut, then a slow landing; the black disc becomes the letter, its counter opens. Then the profile's
      // nine photos come in row by row from the right, the film's current, each row on a beat (26.50, 26.92, 27.33),
      // like the strip of shot 5. zerohmova.com rises into the bottom band on 27.75, and on the 808 (28.17) it is
      // clicked, with the click in the music: it sinks and springs back, and a black line draws under it, left to right,
      // like a link. Then it holds to the end while the music fades.
      const ID = "fin", T0 = 25.6664, D = 4.3336;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const b = (k) => beatT(k) - T0;
      // the o of @zeroh_mova (Syne 800, 56 px), measured: ink 440.25 - 480 x 169.75 - 198.75, centre F
      const F = [460.125, 184.25], OW = 39.75, OH = 29;
      // the pull back: world scale S about the o, and the o's place on screen C. At the cut the disc is a 3200 px circle
      // centred on QE (540, 470), where the slogan's dive leaves the O's inside; at S = 1 it is the o, on F. ln S =
      // LIN - g(t): a fast part (A, TAU1) and a slow part (TAU2) that lands it by 26.4 s. A is set so that one frame
      // after the cut the disc has the size the dive's mirror gives it (g = G1 at D1), as the end card's disc had.
      // The disc stays on QE while it is wider than the frame (ln S above LW), then glides up to the o as it shrinks:
      // the camera pulls back and pans in one move.
      const QE = [540, 470], S0 = 3200 / OW;
      const LIN = Math.log(S0), TAU1 = 0.018, TAU2 = 0.15, D1 = 0.0336, G1 = 1.032, LW = 2.8;
      const k1 = 1 - Math.exp(-D1 / TAU1), k2 = 1 - Math.exp(-D1 / TAU2);
      const A = (G1 - LIN * k2) / (k1 - k2);
      const g = (t) => A * (1 - Math.exp(-t / TAU1)) + (LIN - A) * (1 - Math.exp(-t / TAU2));
      const ROW1 = b(82), SITE = b(85), PRESS = b(86);
      const disc = $("disc"), site = $("site"), line = $("line");
      const rows = [1, 2, 3].map((r) => $("row" + r));

      function scene(t) {
        const lnS = LIN - g(t), S = Math.exp(lnS);
        const w = EZ.io2(cl(lnS / LW));
        const cx = F[0] + (QE[0] - F[0]) * w, cy = F[1] + (QE[1] - F[1]) * w;
        world.style.transform = `translate(${cx.toFixed(3)}px,${cy.toFixed(3)}px) scale(${S.toFixed(5)}) translate(${(-F[0]).toFixed(3)}px,${(-F[1]).toFixed(3)}px)`;
        // the disc: a circle at the cut, the o's own ellipse as it lands; then it gives way to the letter, whose
        // counter opens where the disc was solid
        const m = 1 - (S - 1) / (S0 - 1);
        const h = OW + (OH - OW) * Math.pow(cl(m, 0, 1), 6);
        disc.style.left = (F[0] - OW / 2).toFixed(3) + "px";
        disc.style.top = (F[1] - h / 2).toFixed(3) + "px";
        disc.style.width = OW + "px";
        disc.style.height = h.toFixed(3) + "px";
        disc.style.opacity = (1 - seg(t, 0.5, 0.62)).toFixed(3);
        // the rows come in from the right, the current, one per beat, and decelerate into place
        rows.forEach((el, r) => {
          const t0 = ROW1 + r * BEAT;
          el.style.transform = `translateX(${(1080 * Math.pow(1 - seg(t, t0, t0 + 0.5), 3)).toFixed(1)}px)`;
        });
        // the site's name rises into the bottom band and lands on its beat, with a small give
        const rise = 150 * (1 - EZ.i2(seg(t, SITE - 0.14, SITE)));
        const give = -10 * Math.sin(Math.PI * seg(t, SITE, SITE + 0.14));
        const press = t < PRESS ? 0 : t < PRESS + 0.1 ? EZ.i2(seg(t, PRESS, PRESS + 0.1)) : 1 - EZ.o2(seg(t, PRESS + 0.1, PRESS + 0.32));
        site.style.opacity = seg(t, SITE - 0.14, SITE - 0.08).toFixed(3);
        site.style.transform = `translateY(${(rise + give).toFixed(1)}px) scale(${(1 - 0.06 * press).toFixed(4)})`;
        // the click: a line draws under the name, left to right, like a link
        line.style.transform = `scaleX(${EZ.o3(seg(t, PRESS + 0.06, PRESS + 0.4)).toFixed(4)})`;
      }
      function render(t) { scene(t); lensAt(t); }
""" + TAIL
fin = (fin.replace("@@ROWS@@", "\n".join(ROWS)).replace("@@GH@@", f"{GH:.2f}").replace("@@GW@@", str(GW)))
(ROOT / "compositions" / "fin.html").write_text(fin)
print("slogan + fin written")
