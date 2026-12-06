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
figsrc = (ROOT / "compositions" / "figure.html").read_text()
polys = re.findall(r'<polyline points="[^"]+" />', figsrc)
assert len(polys) == 20, len(polys)
POLY = "\n".join("          " + p for p in polys)
fin = """<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; background: #ff6a00; }
    #fin-ground { position: absolute; inset: 0; background: #ff6a00; }
    #fin-disc { left: 310px; top: 240px; width: 460px; height: 460px; border-radius: 50%; background: #08080a; }
    #fin-fig { left: 350px; top: 280px; width: 380px; height: 380px; }
    .fin-w { left: 0; width: 1080px; text-align: center; font-size: 144px; }
    #fin-tag { left: 0; top: 1040px; width: 1080px; text-align: center; font-family: Syne, sans-serif; font-weight: 500; font-size: 48px; line-height: 1.2; color: #08080a; white-space: nowrap; }
    #fin-cta { left: 120px; top: 1124px; width: 840px; height: 116px; border-radius: 58px; background: #08080a; overflow: hidden; }
    #fin-ctxt { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 18px; font-family: Syne, sans-serif; font-weight: 700; font-size: 41px; color: #ff6a00; white-space: nowrap; }
    #fin-arrow { width: 46px; height: 30px; overflow: visible; }
    #fin-arrow path { fill: none; stroke: #ff6a00; stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
    #fin-shine { left: -260px; top: -20px; width: 180px; height: 156px; background: linear-gradient(90deg, rgba(255, 145, 66, 0) 0, rgba(255, 145, 66, 0.85) 50%, rgba(255, 145, 66, 0) 100%); transform: skewX(-18deg); }
    #fin-ring { left: 120px; top: 1124px; width: 840px; height: 116px; border-radius: 58px; border: 6px solid #08080a; opacity: 0; }
    #fin-info { left: 0; top: 1262px; width: 1080px; text-align: center; font-family: Syne, sans-serif; font-weight: 600; font-size: 36px; line-height: 1.2; color: #08080a; white-space: nowrap; }
  </style>
  <div id="root" data-composition-id="fin" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg class="fx" aria-hidden="true">
      <filter id="fin-mb" x="-0.2" y="-0.2" width="1.4" height="1.4" color-interpolation-filters="sRGB"><feGaussianBlur id="fin-mbf" stdDeviation="0 0" /></filter>
    </svg>
    <div class="lens" id="fin-lens">
      <div id="fin-ground"></div>
      <div class="fill" id="fin-settle">
        <div class="world" id="fin-world">
          <div class="abs" id="fin-disc"></div>
          <svg class="fig" id="fin-fig" viewBox="0 0 500 500" role="img" aria-label="La figure du logo Zeroh, en orange">
@@POLY@@
          </svg>
          <div class="w fin-w" id="fin-zeroh" style="top: 726px; color: #08080a">ZEROH</div>
          <div class="w fin-w" id="fin-mova" style="top: 872px; color: #f5f5f5">MOVA</div>
          <div class="abs" id="fin-tag">Zéro excuse, zéro doute.</div>
          <div class="abs" id="fin-ring"></div>
          <div class="abs" id="fin-cta">
            <div class="abs" id="fin-shine"></div>
            <div id="fin-ctxt"><span>Commande sur zerohmova.com</span><svg id="fin-arrow" viewBox="0 0 46 30" aria-hidden="true"><path d="M3 15 H41 M29 4 L42 15 L29 26" /></svg></div>
          </div>
          <div class="abs" id="fin-info">Timeless Store · @zeroh_mova</div>
        </div>
      </div>
    </div>
  </div>
  <script>
    (() => {
      // 9. ZEROH MOVA (25.67 - 30 s). Out of the O: the orange is back all around and the O's black inside stays in the
      // centre as a disc. The camera pulls back and everything settles (the arrival): a fast snap that picks up the
      // dive's speed, then a slow landing. In the disc the logo figure draws itself again in orange, stroke by stroke.
      // ZEROH in black on the beat, MOVA in white on the next, then « Zéro excuse, zéro doute. ». The call to action
      // rises from below: the black button « Commande sur zerohmova.com », written in orange, Timeless Store and
      // @zeroh_mova under it. On the 808 (28.17) the button sinks as under a finger, with the click in the music; an
      // orange light runs through it and the arrow shoots right. The button stays to the end; a slight pull back goes on.
      const ID = "fin", T0 = 25.6664, D = 4.3336;
      const SEAM_IN = null;
      const SEAM_OUT = null;
      const CAM = [[0, 540, 960, 0]];
//@ENGINE
      const b = (k) => beatT(k) - T0;
      // the pull back: world scale S about the disc's centre (540, 470). ln S = LIN - g(t): at the cut the disc is 3200
      // px wide (the O's inside); a fast part (A, TAU1) matches the dive's speed across the cut, a slow part lands it
      const LIN = Math.log(3200 / 460), A = 1.0766, TAU1 = 0.018, TAU2 = 0.22;
      const g = (t) => A * (1 - Math.exp(-t / TAU1)) + (LIN - A) * (1 - Math.exp(-t / TAU2));
      const ZEROH = b(81), MOVA = b(82), TAG = b(83), CTA = b(84), PRESS = b(86);
      const settle = $("settle"), fig = $("fig");
      const strokes = [...fig.querySelectorAll("polyline")];
      const LEN = strokes.map((p) => {
        const q = p.getAttribute("points").trim().split(/\\s+/).map((s) => s.split(",").map(Number));
        let L = 0;
        for (let i = 1; i < q.length; i++) L += Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]);
        return L + 0.5;
      });
      strokes.forEach((p, i) => p.setAttribute("stroke-dasharray", `${LEN[i].toFixed(1)} ${LEN[i].toFixed(1)}`));
      const drawn = (t, i) => EZ.o3(seg(t, i * 0.0155, i * 0.0155 + 0.12));
      const zeroh = $("zeroh"), mova = $("mova"), tag = $("tag"), cta = $("cta"), info = $("info"), ring = $("ring"), shine = $("shine"), arrow = $("arrow");
      function word(el, tb, t) {
        const fall = -90 * (1 - EZ.i2(seg(t, tb - 0.12, tb)));
        const give = 10 * Math.sin(Math.PI * seg(t, tb, tb + 0.14));
        el.style.opacity = seg(t, tb - 0.12, tb - 0.07).toFixed(3);
        el.style.transform = `translateY(${(fall + give).toFixed(1)}px)`;
      }

      function scene(t) {
        const S = Math.exp(LIN - g(t));
        world.style.transform = `translate(540px,470px) scale(${S.toFixed(5)}) translate(-540px,-470px)`;
        settle.style.transform = `scale(${(1 - 0.035 * seg(t, PRESS, D)).toFixed(5)})`;
        strokes.forEach((p, i) => p.setAttribute("stroke-dashoffset", (LEN[i] * (1 - drawn(t, i))).toFixed(2)));
        word(zeroh, ZEROH, t);
        word(mova, MOVA, t);
        tag.style.opacity = seg(t, TAG - 0.04, TAG + 0.08).toFixed(3);
        tag.style.transform = `translateY(${(30 * (1 - EZ.o3(seg(t, TAG - 0.04, TAG + 0.3)))).toFixed(1)}px)`;
        // the call to action rises from below the frame, its info line just behind it
        const up = (t0) => 860 * (1 - EZ.o4(seg(t, t0, t0 + 0.45)));
        const press = t < PRESS ? 0 : t < PRESS + 0.1 ? EZ.i2(seg(t, PRESS, PRESS + 0.1)) : 1 - EZ.o2(seg(t, PRESS + 0.1, PRESS + 0.32));
        cta.style.transform = `translateY(${up(CTA).toFixed(1)}px) scale(${(1 - 0.06 * press).toFixed(4)})`;
        info.style.transform = `translateY(${up(CTA + 0.08).toFixed(1)}px)`;
        // the press: an orange light runs through the button, a ring leaves it, the arrow shoots right and comes back
        const r = seg(t, PRESS, PRESS + 0.45);
        ring.style.opacity = t >= PRESS ? (1 - EZ.o2(r)).toFixed(3) : "0";
        ring.style.transform = `scale(${(1 + 0.14 * EZ.o3(r)).toFixed(4)})`;
        shine.style.transform = `translateX(${(1320 * EZ.o2(seg(t, PRESS, PRESS + 0.4))).toFixed(1)}px) skewX(-18deg)`;
        const ax = 48 * EZ.o3(seg(t, PRESS, PRESS + 0.2)) * (1 - EZ.io2(seg(t, PRESS + 0.25, PRESS + 0.8)));
        arrow.style.transform = `translateX(${ax.toFixed(1)}px)`;
      }
      function render(t) { scene(t); lensAt(t); }
""" + TAIL
fin = fin.replace("@@POLY@@", POLY)
(ROOT / "compositions" / "fin.html").write_text(fin)
print("slogan + fin written")
