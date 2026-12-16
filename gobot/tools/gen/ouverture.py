"""1. OUVERTURE, in the look of the reference videos (tools/gen/look.py): a field of phone widgets on a tilted plane,
as on a home screen, the camera pushing in. The WeLovEya tile, the two days of the festival as calendar widgets, the
friends' message « On va à WeLovEya ? », the map of the Place de l'Amazone. On bar 0, the title. Something is on screen
from the first frame (the thumbnail)."""
from kit import CX, NUIT, ROUGE
from look import INK, LOOK, TILE, TILE_DARK, accent, ground_css, title_css

U, G = 300, 36                      # a widget and the gap, on the plane
COL = [40 + i * (U + G) for i in range(4)]
ROW = [40 + i * (U + G) for i in range(4)]
PLANE_W, PLANE_H = COL[3] + U + 40, ROW[3] + U + 40
FOCUS = (COL[0] + COL[2] + U) // 2   # the middle of the three useful columns, put on the box's centre
SUB = "#5F6B82" if LOOK == "a" else "rgba(255, 255, 255, 0.62)"


def cal(day, num):
    return (f'<div class="cal"><b>{day}</b><strong>{num}</strong><span>décembre</span>'
            f'<em><i></i>WeLovEya</em></div>')


MSG = """<div class="msg"><div class="hd"><i style="background:#F2994A"></i><i style="background:#56CCF2"></i><i style="background:#BB6BD9"></i>
  <b>Les potes</b><span>maintenant</span></div><p id="@-bulle">On va à WeLovEya&nbsp;? 🔥</p><p class="dots" id="@-dots"><i></i><i></i><i></i></p></div>"""

MAP = """<div class="map"><svg viewBox="0 0 636 300" preserveAspectRatio="none"><rect width="636" height="300" fill="@MAPBG@"/>
  <path d="M-20 210 C 140 170, 260 250, 420 180 S 600 120, 660 150" stroke="@ROAD@" stroke-width="22" fill="none"/>
  <path d="M120 -20 L 210 320 M 470 -20 L 400 320 M -20 70 L 660 110" stroke="@ROAD@" stroke-width="14" fill="none"/>
  <circle cx="318" cy="150" r="58" fill="@PARK@"/></svg>
  <svg class="pin" viewBox="0 0 40 52" style="left: 420px; top: 120px"><path d="M20 1C9.5 1 1 9.4 1 19.8 1 33.6 20 51 20 51s19-17.4 19-31.2C39 9.4 30.5 1 20 1z" fill="@ROUGE@"/>
  <circle cx="20" cy="19.5" r="7" fill="#fff"/></svg>
  <div class="lb"><b>Place de l'Amazone</b><span>Cotonou</span></div></div>"""


def build(s):
    sid = s["id"]
    road, mapbg, park = ("#FFFFFF", "#E9EDF2", "#D5E8D4") if LOOK == "a" else ("rgba(255,255,255,0.16)", "rgba(255,255,255,0.05)", "rgba(120,200,150,0.18)")
    # (key, column, row, width in units, dark, html)
    cells = [("w1", 0, 0, 2, True, MSG.replace("@-", f"{sid}-")),
             ("w2", 2, 0, 1, True, f'<img src="assets/weloveya-marque.png" alt="WeLovEya" style="position:absolute;left:60px;top:55px;width:180px" />'),
             ("w3", 3, 0, 1, False, ""),
             ("w4", 0, 1, 1, True, ""),
             ("w5", 1, 1, 1, False, cal("SAMEDI", "26")),
             ("w6", 2, 1, 1, False, cal("DIMANCHE", "27")),
             ("w7", 3, 1, 1, False, ""),
             ("w8", 0, 2, 2, False, MAP.replace("@ROAD@", road).replace("@MAPBG@", mapbg).replace("@PARK@", park).replace("@ROUGE@", ROUGE)),
             ("w9", 2, 2, 1, False, ""),
             ("w10", 3, 2, 1, True, ""),
             ("w11", 0, 3, 1, False, ""), ("w12", 1, 3, 1, True, ""), ("w13", 2, 3, 1, False, ""), ("w14", 3, 3, 1, False, "")]
    css = ground_css(sid) + title_css(sid) + f"""    #{sid}-plane {{ position: absolute; left: {CX - FOCUS - 24}px; top: 500px; width: {PLANE_W}px; height: {PLANE_H}px;
      transform-origin: {FOCUS}px 32%; font-family: GoInter, GoEmoji, sans-serif; }}
    .{sid}-w {{ position: absolute; border-radius: 64px; overflow: hidden; }}
    #{sid}-plane .cal {{ position: absolute; inset: 0; padding: 34px 38px; color: {INK}; }}
    #{sid}-plane .cal b {{ display: block; color: {ROUGE if LOOK == 'a' else '#FF6B72'}; font-size: 30px; font-weight: 600; letter-spacing: 1px; }}
    #{sid}-plane .cal strong {{ display: block; font-size: 128px; font-weight: 400; line-height: 1; margin: 4px 0 0 -6px; letter-spacing: -4px; }}
    #{sid}-plane .cal span {{ display: block; font-size: 28px; color: {SUB}; margin-top: 2px; }}
    #{sid}-plane .cal em {{ position: absolute; left: 38px; bottom: 30px; font-style: normal; font-size: 24px; font-weight: 600; display: flex; align-items: center; gap: 10px; }}
    #{sid}-plane .cal em i {{ width: 6px; height: 28px; border-radius: 3px; background: {ROUGE}; }}
    #{sid}-plane .msg {{ position: absolute; inset: 0; padding: 32px 36px; color: #fff; }}
    #{sid}-plane .msg .hd {{ display: flex; align-items: center; font-size: 26px; }}
    #{sid}-plane .msg .hd i {{ width: 46px; height: 46px; border-radius: 50%; margin-right: -12px; display: grid; place-items: center;
      font-style: normal; font-weight: 600; font-size: 20px; color: #fff; box-shadow: 0 0 0 3px {NUIT}; }}
    #{sid}-plane .msg .hd b {{ margin-left: 26px; font-weight: 600; }}
    #{sid}-plane .msg .hd span {{ margin-left: auto; color: rgba(255, 255, 255, 0.55); font-size: 22px; }}
    #{sid}-plane .msg p {{ display: inline-block; margin-top: 28px; padding: 16px 24px; border-radius: 30px; background: rgba(255, 255, 255, 0.16);
      font-size: 34px; font-weight: 500; transform-origin: 0 100%; }}
    #{sid}-plane .msg .dots {{ display: block; width: 96px; margin-top: 14px; padding: 18px 20px; }}
    #{sid}-plane .msg .dots i {{ display: inline-block; width: 12px; height: 12px; margin-right: 8px; border-radius: 50%; background: rgba(255, 255, 255, 0.7); }}
    #{sid}-plane .map {{ position: absolute; inset: 0; }}
    #{sid}-plane .map > svg:first-child {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    #{sid}-plane .pin {{ position: absolute; left: 298px; top: 72px; width: 42px; filter: drop-shadow(0 6px 8px rgba(0, 0, 0, 0.25)); }}
    #{sid}-plane .lb {{ position: absolute; left: 30px; top: 26px; padding: 14px 22px; border-radius: 22px;
      background: {'#FFFFFF' if LOOK == 'a' else 'rgba(20, 30, 70, 0.85)'}; color: {INK}; box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12); }}
    #{sid}-plane .lb b {{ display: block; font-size: 28px; font-weight: 600; }}
    #{sid}-plane .lb span {{ font-size: 22px; color: {SUB}; }}
"""
    for key, c, r, w, dark, _ in cells:
        css += (f"    #{sid}-{key} {{ left: {COL[c]}px; top: {ROW[r]}px; width: {w * U + (w - 1) * G}px; height: {U}px; "
                f"{TILE_DARK if dark else TILE} }}\n")
    widgets = "\n".join(f'      <div class="{sid}-w" id="{sid}-{key}">{html}</div>' for key, *_, html in cells)
    body = f"""    <div id="{sid}-plane">
{widgets}
    </div>
    <div class="{sid}-t" id="{sid}-titre" style="top: 320px">WeLovEya {accent('revient.')}</div>"""
    js = """      function scene(t) {
        // the camera: the plane of widgets tilted away, pushing in and straightening slowly over the whole scene
        const k = EZ.io2(seg(t, 0, D));
        $("plane").style.transform = `perspective(2400px) rotateX(${lerp(30, 20, k)}deg) rotateZ(${lerp(-14, -9, k)}deg) scale(${lerp(0.88, 0.98, k)})`;
        show($("titre"), t, tm(0), Infinity, "slide");          // bar 0: « WeLovEya revient »
        const b = $("bulle"), w = EZ.o3(seg(t, tb(-2), tb(-2) + 0.3));  // the friends' message, a bar before
        b.style.opacity = t >= tb(-2) ? 1 : 0; b.style.transform = `scale(${lerp(0.8, 1, w)})`;
        $("dots").style.opacity = t < tb(-2) ? 1 : 0;
        for (const id of ["w5", "w6"]) {                           // the two days light up with « les 26 et 27 »
          const p = EZ.o3(seg(t, tb(1), tb(1) + 0.35));
          $(id).style.outline = p > 0 ? `${6 * p}px solid rgba(217, 54, 62, ${0.9 * p})` : "none";
        }
      }"""
    return css, body, js
