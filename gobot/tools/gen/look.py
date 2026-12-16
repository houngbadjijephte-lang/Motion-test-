"""The look of the reference videos (16 déc. 2026: the user's three TikToks, Troiscoups and Warner): a studio ground
with depth, floating rounded tiles out of focus, a real iPhone with a live screen, short titles in Poppins Bold with one
accent word. Two looks are proposed in the bible, chosen with GOBOT_LOOK:
  a  studio clair: a light grey studio, white and bleu nuit tiles, titles in bleu nuit (reference: the restaurant video)
  b  nuit bleue: a bleu nuit ground with a blue glow, glass tiles, titles in white (reference: the motion design video)
The iPhone is drawn in HTML and CSS (an iPhone 15 Pro: titanium rim, black bezel, Dynamic Island); its screen is
designed in iPhone points (393 x 852) and scaled, so its text stays sharp at any size."""
import os

from kit import BLANC, NUIT, ROUGE

LOOK = os.environ.get("GOBOT_LOOK", "a")
if LOOK not in ("a", "b"):
    raise SystemExit(f"GOBOT_LOOK={LOOK}: a (studio clair) or b (nuit bleue)")

if LOOK == "a":
    GROUND = "radial-gradient(ellipse 120% 80% at 50% 38%, #F8F9FB 0%, #E8EAF0 52%, #D3D8E2 100%)"
    INK = NUIT                      # the titles
    ACCENT = ROUGE                  # the one accent word of a title
    TILE = ("background: linear-gradient(160deg, #FFFFFF, #EDF0F5); "
            "box-shadow: 0 34px 70px rgba(27, 42, 92, 0.16), 0 8px 18px rgba(27, 42, 92, 0.08);")
    TILE_DARK = (f"background: linear-gradient(160deg, #25387A, {NUIT}); "
                 "box-shadow: 0 34px 70px rgba(27, 42, 92, 0.28), 0 8px 18px rgba(27, 42, 92, 0.14);")
    PHONE_SHADOW = "0 90px 140px rgba(27, 42, 92, 0.34), 0 30px 50px rgba(27, 42, 92, 0.20)"
else:
    GROUND = f"radial-gradient(ellipse 110% 75% at 50% 42%, #30479A 0%, {NUIT} 48%, #0D1532 100%)"
    INK = BLANC
    ACCENT = "#FF525B"              # the red, lightened: #D9363E has a 2.3:1 contrast on bleu nuit
    TILE = ("background: linear-gradient(160deg, rgba(255, 255, 255, 0.13), rgba(255, 255, 255, 0.04)); "
            "box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.14), 0 34px 70px rgba(5, 10, 30, 0.45);")
    TILE_DARK = ("background: linear-gradient(160deg, #2C4596, #172457); "
                 "box-shadow: inset 0 0 0 2px rgba(255, 255, 255, 0.10), 0 34px 70px rgba(5, 10, 30, 0.5);")
    PHONE_SHADOW = f"0 90px 160px rgba(3, 8, 26, 0.62), 0 0 0 1px rgba(255, 255, 255, 0.06), 0 0 220px rgba(27, 133, 199, 0.35)"


def ground_css(sid):
    """A scene sees through to the studio: the decor (tools/gen/decor.py) holds the ground and the floating tiles for
    the whole film, under the eight scenes, so nothing behind jumps at a cut. Also the look's ink for the words."""
    return (f"    #root {{ color: {INK}; background: transparent; }}\n"
            f"    #{sid}-ground {{ background: transparent !important; }}\n")


def studio_css(sid):
    """The studio ground itself, for the decor."""
    return f"    #{sid}-ground {{ background: {GROUND} !important; }}\n"


SUB = "#5F6B82" if LOOK == "a" else "rgba(255, 255, 255, 0.62)"   # secondary text
FLOOR = "rgba(27, 42, 92, 0.30)" if LOOK == "a" else "rgba(0, 0, 0, 0.45)"  # the soft shadow under what stands
CARD_SHADOW = ("0 60px 110px rgba(27, 42, 92, 0.26), 0 18px 34px rgba(27, 42, 92, 0.14)" if LOOK == "a"
               else "0 60px 120px rgba(3, 8, 26, 0.6), 0 0 0 1px rgba(255, 255, 255, 0.08)")


def title(sid, key, html, top):
    """A short title of the look (title_css), across the words box."""
    return f'    <div class="{sid}-t" id="{sid}-{key}" style="top: {top}px">{html}</div>'


def floor(sid, key, cx, y, w, h=60):
    """A soft elliptic shadow on the studio floor, centred on (cx, y)."""
    return (f'    <div class="abs" id="{sid}-{key}" style="left: {round(cx - w / 2)}px; top: {round(y - h / 2)}px; width: {w}px; '
            f'height: {h}px; border-radius: 50%; background: radial-gradient(closest-side, {FLOOR}, transparent);"></div>')


def accent(word):
    return f'<span style="color: {ACCENT}">{word}</span>'


def title_css(sid):
    return (f"    .{sid}-t {{ position: absolute; left: 120px; width: 768px; text-align: center; font-weight: 700; "
            f"font-size: 72px; line-height: 1.08; letter-spacing: -0.5px; color: {INK}; }}\n")


def tiles(sid, rows):
    """Rounded tiles floating behind, out of focus. rows: (key, left, top, size, dark, blur px, inner html)."""
    css = f"    .{sid}-tile {{ position: absolute; border-radius: 54px; overflow: hidden; }}\n"
    body = []
    for key, x, y, size, dark, blur, inner in rows:
        w, h = size if isinstance(size, tuple) else (size, size)
        css += (f"    #{sid}-{key} {{ left: {x}px; top: {y}px; width: {w}px; height: {h}px; {TILE_DARK if dark else TILE}"
                f"{f' filter: blur({blur}px);' if blur else ''} }}\n")
        body.append(f'    <div class="{sid}-tile" id="{sid}-{key}" data-layout-allow-overflow>{inner}</div>')
    return css, "\n".join(body)


# ---- the iPhone ----------------------------------------------------------------------------------------------
PT_W, PT_H = 393, 852          # the screen, in iPhone points
RIM, BEZEL = 6, 18             # titanium rim and black bezel, in px


def iphone_css(sid, width):
    """CSS of an iPhone `width` px wide (outer): #sid-phone holds #sid-screen, a 393 x 852 pt page scaled to fit."""
    k = (width - 2 * (RIM + BEZEL)) / PT_W
    sw, sh = round(PT_W * k), round(PT_H * k)
    height = sh + 2 * (RIM + BEZEL)
    r = round(width * 0.148)
    return k, height, f"""    #{sid}-phone {{ position: absolute; width: {width}px; height: {height}px; border-radius: {r}px;
      background: linear-gradient(135deg, #9A9DA6 0%, #43464E 22%, #7C7F88 48%, #2E3036 74%, #8C8F98 100%);
      box-shadow: {PHONE_SHADOW}; }}
    #{sid}-phone::before {{ content: ""; position: absolute; inset: {RIM}px; border-radius: {r - RIM}px; background: #050506; }}
    #{sid}-phone .btn {{ position: absolute; width: 7px; border-radius: 4px; background: linear-gradient(90deg, #6B6E77, #2A2C31); }}
    #{sid}-screen {{ position: absolute; left: {RIM + BEZEL}px; top: {RIM + BEZEL}px; width: {sw}px; height: {sh}px;
      border-radius: {r - RIM - BEZEL}px; overflow: hidden; background: #0B141A; }}
    #{sid}-page {{ position: absolute; left: 0; top: 0; width: {PT_W}px; height: {PT_H}px; transform: scale({k:.5f});
      transform-origin: 0 0; font-family: GoInter, GoEmoji, sans-serif; color: #E9EDEF; }}
"""


def iphone(sid, page_html, height):
    """The phone's markup: rim, side buttons, screen and its page (page_html, in points)."""
    return f"""    <div id="{sid}-phone">
      <div class="btn" style="left: -6px; top: {round(height * 0.17)}px; height: {round(height * 0.045)}px"></div>
      <div class="btn" style="left: -6px; top: {round(height * 0.25)}px; height: {round(height * 0.08)}px"></div>
      <div class="btn" style="left: -6px; top: {round(height * 0.35)}px; height: {round(height * 0.08)}px"></div>
      <div class="btn" style="right: -6px; top: {round(height * 0.28)}px; height: {round(height * 0.12)}px"></div>
      <div id="{sid}-screen"><div id="{sid}-page">
{page_html}
      </div></div>
    </div>"""
