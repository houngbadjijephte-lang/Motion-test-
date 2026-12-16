      // ---- engine (same in every scene, written by tools/gen/kit.py): eases, keyed paths, the soundtrack's grid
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
      // an element on screen from t0 to t1 (scene seconds; it leaves on a clean cut), entering over MOVE:
      // "fade", "slide" (40 px up), "zoom" (96 to 100 %), "droite" / "gauche" (from the side), or "cut" (at once)
      function show(el, t, t0, t1 = Infinity, kind = "fade") {
        const k = kind === "cut" ? 1 : EZ.o3(seg(t, t0, t0 + MOVE));
        el.style.opacity = t >= t0 && t < t1 ? k : 0;
        el.style.transform = kind === "slide" ? `translateY(${(1 - k) * SLIDE}px)`
          : kind === "zoom" ? `scale(${lerp(ZOOM0, 1, k)})`
          : kind === "droite" ? `translateX(${(1 - k) * 3 * SLIDE}px)`
          : kind === "gauche" ? `translateX(${(k - 1) * 3 * SLIDE}px)` : "none";
      }
      // the soundtrack (the whole beat of « Moyo Piano », from 0 s), music/score.json: film time of beat k, of bar m
      const beat = (k) => @@T0@@ + k * @@BEAT@@;
      const bar = (m) => beat(4 * m);
      // the same, in scene seconds
      const tb = (k) => beat(k) - T0, tm = (m) => bar(m) - T0;
      const $ = (s) => document.getElementById(ID + "-" + s);
