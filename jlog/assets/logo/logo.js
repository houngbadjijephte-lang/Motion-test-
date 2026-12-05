/* JLOG emblem animation, after the logo reference: a dot rises, runs as a stroke, the wings' outline is drawn
   and erased, the wings fill from their tips, the globe turns into place, J and R slam in with blue and plum
   echoes, a chrome light sweeps, the emblem shrinks to its lockup.
   JLOGLogo(svg, { id, times }) builds the nodes inside an <svg viewBox="0 0 1920 1080"> and returns { render(t), T }.
   render(t) is a pure function of time in seconds (seek anywhere, in any order). Needs d3-geo, topojson-client
   and window.JLOG_LAND (world-atlas land-50m). The wing silhouette is traced from the brand's emblem PNG. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var WINGS = "M 1472.5 17.0 C 1432.3 21.2, 1388.4 32.6, 1359.1 46.5 C 1350.7 50.5, 1338.9 57.5, 1311 75.2 C 1297.0 84.1, 1269.3 103.5, 1263 108.9 C 1259.9 111.4, 1254.8 115.6, 1251.5 118.2 C 1244.1 123.8, 1222.5 145.8, 1210.9 159.4 C 1185.8 189.1, 1185.9 189.0, 1154.6 190.2 C 1141.5 190.7, 899.3 190.8, 595 190.5 C 295.2 190.2, 53.3 190.3, 46.7 190.8 C 14.6 193.2, 4.0 213.9, 15.7 251.5 C 28.5 292.7, 64.1 336.9, 103.2 360.1 C 108.6 363.3, 116.6 368.2, 121.1 371.1 C 132.6 378.3, 145.8 384.0, 176.5 395.0 C 186.6 398.6, 232.6 407.5, 248.5 408.9 C 255.1 409.5, 281.4 409.9, 307 410.0 C 335.3 410.0, 355.2 410.4, 358 411.0 C 365.4 412.7, 371.6 417.5, 379.8 427.9 C 389.9 440.7, 408.4 459.1, 419.4 467.2 C 445.9 486.7, 495.2 506.1, 543.5 516.0 C 549 517.1, 558.6 519.2, 565 520.5 C 571.3 521.9, 583.7 523.9, 592.5 525.0 C 601.3 526.1, 613.6 527.7, 620 528.6 C 626.4 529.4, 643.2 530.3, 658.4 530.6 C 689.6 531.1, 690.7 531.4, 700 540.4 C 710.2 550.4, 729.3 565.8, 736.8 570.1 C 754.8 580.4, 831.2 603.6, 864.5 608.9 C 871.6 610.1, 879.9 611.7, 883 612.5 C 898.1 616.4, 962.1 624.9, 999.5 627.9 C 1006.1 628.5, 1047.2 629.8, 1091 631.0 C 1152.5 632.6, 1171.8 633.4, 1176.5 634.5 C 1184.5 636.5, 1192.0 641.2, 1198.7 648.5 C 1209.3 659.9, 1238.8 687.3, 1261 706.2 C 1271.8 715.5, 1296.7 733.2, 1312.6 742.9 C 1320.2 747.5, 1332.0 754.8, 1338.7 759.2 C 1380.5 786.0, 1490.7 809.3, 1543.6 802.4 C 1597.1 795.5, 1633.3 787.0, 1670.5 772.7 C 1686.8 766.4, 1689.4 765.1, 1700.5 757.5 C 1705.4 754.0, 1715.5 747.5, 1723 743.0 C 1738.7 733.3, 1761.6 717.1, 1771 709.1 C 1781.7 699.7, 1814.5 667.2, 1826.2 654.3 C 1838.1 640.9, 1843.9 636.5, 1851.5 635.0 C 1854.2 634.5, 1882.3 633.5, 1914 633.0 C 1993.3 631.5, 2036.7 629.6, 2058 626.4 C 2063.2 625.7, 2076.5 624.1, 2087.5 623.0 C 2098.5 621.8, 2113.1 620.0, 2120 618.9 C 2126.8 617.9, 2136.3 616.5, 2141 615.9 C 2145.6 615.3, 2155.1 613.6, 2162 612.0 C 2168.8 610.4, 2178.3 608.6, 2183 608.0 C 2198.2 605.9, 2219.6 600.0, 2254.8 588.3 C 2301.4 572.7, 2303.4 571.6, 2326.7 550.3 C 2345.0 533.5, 2346.2 532.9, 2363.8 531.8 C 2400.7 529.6, 2411.7 528.6, 2427 526.5 C 2436.0 525.2, 2446.6 523.8, 2450.5 523.5 C 2454.3 523.1, 2461.7 522.0, 2467 521 C 2472.2 519.9, 2480.5 518.3, 2485.5 517.4 C 2490.4 516.5, 2504.6 513.2, 2517 509.9 C 2589 491.1, 2622.1 471.8, 2658.0 427.8 C 2671.9 410.8, 2675.4 409.4, 2704 410.0 C 2734.2 410.7, 2781.7 410.1, 2795.5 409.0 C 2806.4 408.0, 2822.3 405.4, 2851 399.8 C 2869.7 396.2, 2906.9 382.8, 2924.7 373.3 C 2963.9 352.5, 2989.7 328.9, 3014.9 290.5 C 3025.1 275.0, 3026.9 271.0, 3033.8 249 C 3044.4 215.0, 3044.1 206.5, 3032 196.8 C 3024.0 190.5, 3037.0 190.8, 2812.5 191.1 C 2286.8 191.7, 1868.4 191.3, 1862.5 190.1 C 1859.3 189.5, 1854.4 187.5, 1851.6 185.8 C 1846.8 182.6, 1829.6 163.9, 1820.1 151.5 C 1813.0 142.0, 1797.5 126.2, 1786.5 117.2 C 1764.7 99.2, 1760.1 95.6, 1750.5 89.0 C 1745 85.3, 1733.7 78.1, 1725.5 73.0 C 1717.3 67.9, 1706.5 61.0, 1701.6 57.7 C 1690.4 50.2, 1681.1 45.8, 1659.8 38.1 C 1644.4 32.5, 1635.8 30.1, 1607.5 23.5 C 1572.7 15.5, 1514.5 12.7, 1472.5 17.0";
  var S = 4.6;                       // emblem units -> px at full size (305 x 81 units -> 1403 x 373 px)
  var GX = 151, GY = 41, GR = 39;    // globe centre and radius, emblem units
  var BLUE = "#1F50D0", PLUM = "#86147A";
  var clamp = function (v, a, b) { return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };
  var lerp = function (a, b, k) { return a + (b - a) * k; };
  var seg = function (t, a, b) { return clamp((t - a) / (b - a)); };
  var p2o = function (k) { return 1 - (1 - k) * (1 - k); };
  var p3o = function (k) { return 1 - Math.pow(1 - k, 3); };
  var p4o = function (k) { return 1 - Math.pow(1 - k, 4); };
  var p2i = function (k) { return k * k; };
  var p3io = function (k) { return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
  var back = function (k) { var s = 1.6; return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2); };
  var mix = function (a, b, k) {
    var pa = [1, 3, 5].map(function (i) { return parseInt(a.substr(i, 2), 16); });
    var pb = [1, 3, 5].map(function (i) { return parseInt(b.substr(i, 2), 16); });
    return "rgb(" + pa.map(function (v, i) { return Math.round(lerp(v, pb[i], k)); }).join(",") + ")";
  };

  function el(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function stops(g, list) { list.forEach(function (s) { el("stop", { offset: s[0], "stop-color": s[1], "stop-opacity": s[2] === undefined ? 1 : s[2] }, g); }); }

  window.JLOGLogo = function (svg, opt) {
    opt = opt || {};
    var id = opt.id || "jl";
    // the late events can be re-timed to a cut (the film tightens them to land before its first downbeat)
    var TM = opt.times || {};
    var T_SLAM = TM.slam || [2.36, 2.4], T_SWEEP = TM.sweep || [2.86, 3.16], T_LOCK = TM.lock || [3.02, 3.3], T_LABEL = TM.label || [3.28, 3.56];
    var defs = el("defs", {}, svg);
    var g;
    g = el("radialGradient", { id: id + "-spot", cx: "50%", cy: "50%", r: "62%" }, defs); stops(g, [[0, "#26282c"], [0.55, "#0d0e10"], [1, "#000"]]);
    g = el("linearGradient", { id: id + "-chrome", x1: 0, y1: 0, x2: 0, y2: 1 }, defs); stops(g, [[0, "#ffffff"], [0.45, "#dcdfe3"], [0.56, "#8c9299"], [1, "#eef0f3"]]);
    g = el("linearGradient", { id: id + "-edge", x1: 0, y1: 0, x2: 0, y2: 1 }, defs); stops(g, [[0, "#eceef1"], [1, "#6d727a"]]);
    g = el("radialGradient", { id: id + "-sea", cx: "38%", cy: "30%", r: "80%" }, defs); stops(g, [[0, "#5d626a"], [0.55, "#1d1f23"], [1, "#050506"]]);
    g = el("radialGradient", { id: id + "-land", cx: "35%", cy: "28%", r: "85%" }, defs); stops(g, [[0, "#ffffff"], [0.5, "#cbced3"], [1, "#5f646b"]]);
    g = el("radialGradient", { id: id + "-spec", cx: "32%", cy: "22%", r: "35%" }, defs); stops(g, [[0, "#fff", 0.5], [1, "#fff", 0]]);
    g = el("radialGradient", { id: id + "-dot", cx: "35%", cy: "30%", r: "70%" }, defs); stops(g, [[0, "#ffffff"], [1, "#8c9299"]]);
    var sweepG = el("linearGradient", { id: id + "-sweep", gradientUnits: "userSpaceOnUse", x1: 0, y1: 0, x2: 90, y2: 0, gradientTransform: "" }, defs);
    stops(sweepG, [[0, "#fff", 0], [0.5, "#fff", 0.85], [1, "#fff", 0]]);
    var gclip = el("clipPath", { id: id + "-gclip" }, defs); el("circle", { cx: GX, cy: GY, r: GR }, gclip);
    var wclip = el("clipPath", { id: id + "-wclip" }, defs);
    var wl = el("rect", { x: 0, y: -10, width: 0, height: 101 }, wclip);
    var wr = el("rect", { x: 305, y: -10, width: 0, height: 101 }, wclip);
    var eclip = el("clipPath", { id: id + "-eclip" }, defs);
    el("path", { d: WINGS, transform: "scale(0.1)" }, eclip);
    el("circle", { cx: GX, cy: GY, r: GR + 1 }, eclip);
    ["J", "R"].forEach(function (ch, i) { var n = el("text", { x: i ? 208 : 98, y: 52.5, "text-anchor": "middle", "font-family": "Montserrat, sans-serif", "font-weight": 600, "font-size": 49 }, eclip); n.textContent = ch; });

    // ground
    el("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "#000" }, svg);
    var spot = el("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "url(#" + id + "-spot)", opacity: 0 }, svg);

    // the dot and its echoes
    var dotE2 = el("circle", { r: 18, fill: PLUM, opacity: 0 }, svg);
    var dotE1 = el("circle", { r: 18, fill: BLUE, opacity: 0 }, svg);
    var dot = el("circle", { r: 18, fill: "url(#" + id + "-dot)", opacity: 0 }, svg);

    // the running stroke: hook (the J's curl), then a long flick to the right
    var WORM = "M 960 540 C 960 640 905 705 830 705 C 760 705 715 660 712 605 C 712 560 1100 470 1520 430";
    var worm = el("path", { d: WORM, fill: "none", stroke: "#eef0f3", "stroke-width": 30, "stroke-linecap": "round", pathLength: 1000, opacity: 0 }, svg);
    var wormH = el("path", { d: WORM, fill: "none", stroke: BLUE, "stroke-width": 30, "stroke-linecap": "round", pathLength: 1000, opacity: 0 }, svg);

    // the emblem, in emblem units
    var em = el("g", {}, svg);
    var fillG = el("g", { "clip-path": "url(#" + id + "-wclip)" }, em);
    var wFill = el("path", { d: WINGS, transform: "scale(0.1)", fill: "#030304" }, fillG);
    el("path", { d: WINGS, transform: "scale(0.1)", fill: "none", stroke: "url(#" + id + "-edge)", "stroke-width": 16 }, fillG);
    var outline = el("path", { d: WINGS, transform: "scale(0.1)", fill: "none", stroke: BLUE, "stroke-width": 10, "stroke-linejoin": "round", pathLength: 1000, opacity: 0 }, em);
    var globe = el("g", {}, em);
    el("circle", { cx: GX, cy: GY, r: GR + 0.9, fill: "#2a2d31" }, globe);
    el("circle", { cx: GX, cy: GY, r: GR, fill: "url(#" + id + "-sea)" }, globe);
    var landG = el("g", { "clip-path": "url(#" + id + "-gclip)" }, globe);
    var land = el("path", { fill: "url(#" + id + "-land)" }, landG);
    el("circle", { cx: GX, cy: GY, r: GR, fill: "url(#" + id + "-spec)" }, landG);
    function letter(ch, x) {
      var grp = el("g", {}, em);
      var mk = function (fill, op) { var n = el("text", { x: x, y: 52.5, "text-anchor": "middle", "font-family": "Montserrat, sans-serif", "font-weight": 600, "font-size": 49, fill: fill, opacity: op }, grp); n.textContent = ch; return n; };
      return { e2: mk(PLUM, 0), e1: mk(BLUE, 0), m: mk("url(#" + id + "-chrome)", 0) };
    }
    var LJ = letter("J", 98), LR = letter("R", 208);
    var sweep = el("rect", { x: -20, y: -10, width: 345, height: 101, fill: "url(#" + id + "-sweep)", "clip-path": "url(#" + id + "-eclip)", opacity: 0 }, em);

    // lockup label, screen space
    var label = el("text", { x: 960, y: 760, "text-anchor": "middle", "font-family": "Montserrat, sans-serif", "font-weight": 300, "font-size": 40, "letter-spacing": 20, fill: "#fff", opacity: 0 }, svg);
    label.textContent = "JLOG FLY";

    var proj = d3.geoOrthographic().scale(GR).translate([GX, GY]).clipAngle(90).precision(0.3);
    var path = d3.geoPath(proj);
    var landGeo = topojson.feature(window.JLOG_LAND, window.JLOG_LAND.objects.land);
    var lastLon = null;

    function render(t) {
      // 0 - 0.45 the ground lifts
      spot.setAttribute("opacity", p2o(seg(t, 0, 0.45)));

      // 0.40 - 0.70 the dot rises to the centre, echoes trailing below; holds; becomes the stroke at 0.90
      var rise = p3o(seg(t, 0.4, 0.7));
      var dy = lerp(1180, 540, rise), lag = (1 - rise) * 70;
      var dotOn = t >= 0.4 && t < 0.9 ? 1 : 0;
      dot.setAttribute("cx", 960); dot.setAttribute("cy", dy); dot.setAttribute("opacity", dotOn);
      dotE1.setAttribute("cx", 960); dotE1.setAttribute("cy", dy + lag); dotE1.setAttribute("opacity", dotOn * (1 - rise));
      dotE2.setAttribute("cx", 960); dotE2.setAttribute("cy", dy + lag * 2); dotE2.setAttribute("opacity", dotOn * (1 - rise) * 0.9);

      // 0.90 - 1.32 the stroke runs the hook and flicks right; its length grows then shrinks to a dot
      var w = seg(t, 0.9, 1.32);
      var head = lerp(0, 1000, p3io(w));
      var len = 260 * Math.sin(Math.PI * Math.min(1, w * 1.05)) + 6;
      var tail = Math.max(0, head - len);
      var wOn = t >= 0.9 && t < 1.32 ? 1 : 0;
      worm.setAttribute("stroke-dasharray", (head - tail) + " 3000"); worm.setAttribute("stroke-dashoffset", -tail); worm.setAttribute("opacity", wOn);
      var hl = Math.min(head - tail, len * 0.45);
      wormH.setAttribute("stroke-dasharray", hl + " 3000"); wormH.setAttribute("stroke-dashoffset", -(head - hl)); wormH.setAttribute("opacity", wOn);

      // 1.32 - 1.46 the dot zips back left to the top of the emblem, where the outline starts
      var z = p3io(seg(t, 1.32, 1.46));
      if (t >= 1.32 && t < 1.47) {
        dot.setAttribute("cx", lerp(1520, 935.8, z)); dot.setAttribute("cy", lerp(430, 361.5, z));
        dot.setAttribute("r", lerp(12, 8, z)); dot.setAttribute("opacity", 1);
      } else dot.setAttribute("r", 18);

      // emblem placement: full size, then the lockup (x0.42) from 3.02
      var lock = p3io(seg(t, T_LOCK[0], T_LOCK[1]));
      var k = S * lerp(1, 0.42, lock);
      em.setAttribute("transform", "translate(960 " + lerp(540, 520, lock) + ") scale(" + k + ") translate(" + (-152.5) + " " + (-40.5) + ")");

      // 1.46 - 1.62 the outline grows both ways from the top; 1.64 - 1.86 it is erased the same way
      var on = p2o(seg(t, 1.46, 1.62)) * 500, off = p2i(seg(t, 1.64, 1.86)) * 500;
      if (t >= 1.46 && t < 1.86) {
        outline.setAttribute("opacity", 1);
        outline.setAttribute("stroke", mix(BLUE, "#c9cdd3", seg(t, 1.5, 1.7)));
        // visible: [off, on] and [1000 - on, 1000 - off]
        var a = off, b = Math.max(off, on);
        outline.setAttribute("stroke-dasharray", "0 " + a + " " + (b - a) + " " + (1000 - 2 * b) + " " + (b - a) + " " + a);
      } else outline.setAttribute("opacity", 0);

      // 1.78 - 2.04 the wings fill from their tips inward, grey turning black
      var f = p3o(seg(t, 1.78, 2.04));
      wl.setAttribute("width", 153 * f); wr.setAttribute("x", 305 - 153 * f); wr.setAttribute("width", 153 * f);
      wFill.setAttribute("fill", mix("#9aa0a7", "#030304", seg(t, 1.84, 2.12)));

      // 1.96 - 2.32 the globe grows from the centre and turns from the Americas to Africa
      var gs = seg(t, 1.96, 2.32);
      var gk = gs <= 0 ? 0 : back(gs);
      globe.setAttribute("transform", "translate(" + GX + " " + GY + ") scale(" + gk + ") translate(" + (-GX) + " " + (-GY) + ")");
      globe.setAttribute("opacity", gs > 0 ? 1 : 0);
      var lon = lerp(-150, 20, p3o(seg(t, 1.96, 2.46)));
      if (lon !== lastLon) { proj.rotate([-lon, -17]); land.setAttribute("d", path(landGeo) || ""); lastLon = lon; }

      // 2.36 - 2.68 J from the left, R from the right, at speed, each trailed by a blue then a plum echo
      function slam(L, dir, t0) {
        var dur = 0.3;
        var x = function (tt) { return dir * 260 * (1 - p4o(seg(tt, t0, t0 + dur))); };
        var vis = t >= t0 ? 1 : 0;
        L.m.setAttribute("transform", "translate(" + x(t) + " 0)"); L.m.setAttribute("opacity", vis);
        L.e1.setAttribute("transform", "translate(" + x(t - 0.035) + " 0)"); L.e1.setAttribute("opacity", vis * (1 - seg(t, t0 + 0.2, t0 + 0.34)));
        L.e2.setAttribute("transform", "translate(" + x(t - 0.07) + " 0)"); L.e2.setAttribute("opacity", vis * (1 - seg(t, t0 + 0.22, t0 + 0.38)));
      }
      slam(LJ, -1, T_SLAM[0]); slam(LR, 1, T_SLAM[1]);

      // 2.86 - 3.16 a chrome light sweeps left to right across the emblem
      var sw = seg(t, T_SWEEP[0], T_SWEEP[1]);
      sweep.setAttribute("opacity", sw > 0 && sw < 1 ? 1 : 0);
      sweepG.setAttribute("gradientTransform", "translate(" + lerp(-110, 330, p2o(sw)) + " 0) skewX(-20)");

      // 3.28 - 3.56 the label rises under the lockup
      var lb = p3o(seg(t, T_LABEL[0], T_LABEL[1]));
      label.setAttribute("opacity", lb); label.setAttribute("y", lerp(712, 690, lb));
    }
    return { render: render, T: 3.6 };
  };
})();
