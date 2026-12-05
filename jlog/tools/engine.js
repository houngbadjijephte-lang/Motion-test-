      // ---- engine (same in every scene): eases, keyed paths, lens seams, camera
      const EZ = { lin: (v) => v, i2: (v) => v * v, i3: (v) => v ** 3, i4: (v) => v ** 4, o2: (v) => 1 - (1 - v) ** 2, o3: (v) => 1 - (1 - v) ** 3, o4: (v) => 1 - (1 - v) ** 4,
        io2: (v) => (v < 0.5 ? 2 * v * v : 1 - (-2 * v + 2) ** 2 / 2), io3: (v) => (v < 0.5 ? 4 * v ** 3 : 1 - (-2 * v + 2) ** 3 / 2) };
      const cl = (v) => Math.max(0, Math.min(1, v));
      const seg = (t, a, b) => cl((t - a) / (b - a));
      // rows [t, ...n values, ease of the segment that ends on this row]
      function path(K, t, n) {
        if (t <= K[0][0]) return K[0].slice(1, n + 1);
        for (let i = 1; i < K.length; i++) {
          const a = K[i - 1], b = K[i];
          if (t <= b[0]) { const v = EZ[b[n + 1] || "io2"]((t - a[0]) / (b[0] - a[0] || 1)); return a.slice(1, n + 1).map((x, j) => x + (b[j + 1] - x) * v); }
        }
        return K[K.length - 1].slice(1, n + 1);
      }
      // a seam moves the whole lens: whip (x, directional blur) or zout (pull back: the exit shrinks, the entry shrinks into place)
      function seam(S, u, entering) {
        const o = { x: 0, s: 1, bx: 0, bu: 0 };
        if (S.type === "whip") {
          o.x = entering ? -S.dir * S.dist * (1 - EZ.o4(u)) : S.dir * S.dist * EZ.i4(u);
          o.bx = 40 * (entering ? (1 - u) ** 3 : u ** 3);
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
      // the 3D bag's blades: the copies in a .b3d-spin layer turn about the hub with the disc's aspect, by the angle modulo
      // the blade spacing (12.8 deg, so a wrap lands blade on blade); spread over one frame of rotation, they average
      function spinBlades(imgs, theta, omega) {
        const d = Math.abs(omega) / 30 / imgs.length;
        imgs.forEach((el, j) => {
          const a = (((theta - j * d) % 12.8) + 12.8) % 12.8;
          el.style.opacity = (1 / (j + 1)).toFixed(4);
          el.style.transform = `scale(0.8,1) rotate(${a.toFixed(3)}deg) scale(1.25,1)`;
        });
      }
      // camera rows [t, cx, cy, ln(zoom), ease]: the world point (cx, cy) sits at the centre of the frame
      function camAt(t) { const c = path(CAM, t, 3); return [c[0], c[1], Math.exp(c[2])]; }
      function placeWorld(c) {
        if (world) world.style.transform = `translate(960px,540px) scale(${c[2].toFixed(4)}) translate(${(-c[0]).toFixed(2)}px,${(-c[1]).toFixed(2)}px)`;
      }
