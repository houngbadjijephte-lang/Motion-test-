      // ---- engine (same in every scene): eases, keyed paths, the song's beats, lens seams, camera, echoes
      const EZ = { lin: (v) => v, i2: (v) => v * v, i3: (v) => v ** 3, i4: (v) => v ** 4, o2: (v) => 1 - (1 - v) ** 2, o3: (v) => 1 - (1 - v) ** 3, o4: (v) => 1 - (1 - v) ** 4,
        io2: (v) => (v < 0.5 ? 2 * v * v : 1 - (-2 * v + 2) ** 2 / 2), io3: (v) => (v < 0.5 ? 4 * v ** 3 : 1 - (-2 * v + 2) ** 3 / 2) };
      const cl = (v) => Math.max(0, Math.min(1, v));
      const seg = (t, a, b) => cl((t - a) / (b - a));
      const lerp = (a, b, k) => a + (b - a) * k;
      // rows [t, ...n values, ease of the segment that ends on this row]
      function path(K, t, n) {
        if (t <= K[0][0]) return K[0].slice(1, n + 1);
        for (let i = 1; i < K.length; i++) {
          const a = K[i - 1], b = K[i];
          if (t <= b[0]) { const v = EZ[b[n + 1] || "io2"]((t - a[0]) / (b[0] - a[0] || 1)); return a.slice(1, n + 1).map((x, j) => x + (b[j + 1] - x) * v); }
        }
        return K[K.length - 1].slice(1, n + 1);
      }
      // the song (music/score.json): film time of beat k, and a kick that is 1 on every beat and dies in tau seconds
      const BEAT = 0.41665;
      const beatT = (k) => 19 + (k - 64) * BEAT;
      function kick(tf, tau = 0.12) { const k = Math.floor((tf - beatT(0)) / BEAT + 1e-6); return Math.exp(-(tf - beatT(k)) / tau); }
      // a seam moves the whole lens: whip (x, directional blur) or zout (pull back: the exit shrinks, the entry shrinks into place)
      function seam(S, u, entering) {
        const o = { x: 0, s: 1, bx: 0, bu: 0 };
        if (S.type === "whip") {
          o.x = entering ? -S.dir * S.dist * (1 - EZ.o4(u)) : S.dir * S.dist * EZ.i4(u);
          o.bx = 36 * (entering ? (1 - u) ** 3 : u ** 3);
        } else if (S.type === "zout") {
          if (entering) { const k = 1 - EZ.o4(u); o.s = 1 + 0.22 * k; o.bu = 16 * k * k; }
          else { const k = EZ.i3(u); o.s = 1 - 0.2 * k; o.bu = 16 * k; }
        }
        return o;
      }
      const $ = (s) => document.getElementById(ID + "-" + s);
      const lens = $("lens"), world = $("world"), mbf = $("mbf");
      function lensAt(t, extraBlur = 0) {
        let o = { x: 0, s: 1, bx: 0, bu: 0 };
        if (SEAM_IN && t < SEAM_IN.dur) o = seam(SEAM_IN, cl(t / SEAM_IN.dur), true);
        else if (SEAM_OUT && t > D - SEAM_OUT.dur) o = seam(SEAM_OUT, cl((t - (D - SEAM_OUT.dur)) / SEAM_OUT.dur), false);
        lens.style.transform = `translate(${o.x.toFixed(2)}px,0px) scale(${o.s.toFixed(4)})`;
        const bu = Math.max(o.bu, extraBlur);
        if (o.bx > 0.4) { mbf.setAttribute("stdDeviation", `${o.bx.toFixed(1)} 0`); lens.style.filter = `url(#${ID}-mb)`; }
        else lens.style.filter = bu > 0.4 ? `blur(${bu.toFixed(1)}px)` : "none";
      }
      // camera rows [t, cx, cy, ln(zoom), ease]: the world point (cx, cy) sits at the centre of the frame
      function camAt(t) { const c = path(CAM, t, 3); return [c[0], c[1], Math.exp(c[2])]; }
      function placeWorld(c) {
        if (world) world.style.transform = `translate(540px,960px) scale(${c[2].toFixed(4)}) translate(${(-c[0]).toFixed(2)}px,${(-c[1]).toFixed(2)}px)`;
      }
      // a model and its echoes: flat colour silhouettes (.echo: the cutout as a mask), nearest first. Each echo replays the
      // model's path LAG s later and sits STEP px further back; on every beat the gap stretches, then settles.
      function trail(main, echoes, xy, t, tf, step = 26, lag = 0.04, back = 1) {
        const [x, y] = xy(t);
        main.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
        const gap = step * (1 + 1.4 * kick(tf, 0.15));
        echoes.forEach((e, i) => {
          const [ex, ey] = xy(t - (i + 1) * lag);
          e.style.transform = `translate(${(ex + back * (i + 1) * gap).toFixed(1)}px,${ey.toFixed(1)}px)`;
        });
      }
