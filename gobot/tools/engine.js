      // ---- engine (same in every scene, written by tools/gen/kit.py): eases, keyed paths, the two sounds' grids
      const EZ = { lin: (v) => v, i2: (v) => v * v, i3: (v) => v ** 3, o2: (v) => 1 - (1 - v) ** 2, o3: (v) => 1 - (1 - v) ** 3,
        o4: (v) => 1 - (1 - v) ** 4, io2: (v) => (v < 0.5 ? 2 * v * v : 1 - (-2 * v + 2) ** 2 / 2) };
      const cl = (v) => Math.max(0, Math.min(1, v));
      const seg = (t, a, b) => cl((t - a) / (b - a));
      const lerp = (a, b, k) => a + (b - a) * k;
      // rows [t, ...n values, ease of the segment that ends on this row]
      function path(K, t, n) {
        if (t <= K[0][0]) return K[0].slice(1, n + 1);
        for (let i = 1; i < K.length; i++) {
          const a = K[i - 1], b = K[i];
          if (t <= b[0]) { const v = EZ[b[n + 1] || "o3"]((t - a[0]) / (b[0] - a[0] || 1)); return a.slice(1, n + 1).map((x, j) => x + (b[j + 1] - x) * v); }
        }
        return K[K.length - 1].slice(1, n + 1);
      }
      // the bible's moves: an ease-out of 0.3 to 0.4 s, a 40 px slide, a zoom from 96 to 100 %
      const MOVE = 0.35, SLIDE = 40, ZOOM0 = 0.96;
      // the WeLovEya sound (scenes 1 and 2), music/score.json: film time of beat k after its strong beat
      const beatO = (k) => @@O_T0@@ + k * @@O_BEAT@@;
      // the trending sound (scenes 3 to 8), music/score.json: @@T_NOTE@@
      const beatT = @@T_FN@@;
      const $ = (s) => document.getElementById(ID + "-" + s);
