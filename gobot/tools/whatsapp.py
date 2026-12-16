"""The WhatsApp demo's images (scene 4), cut from the user's screenshot of the real GoBot chat (16 déc.).

The screenshot shows another event (its name, dates and prices), so it stays out of git, in gobot/sources/, with the two
AI retouches made from it (Higgsfield, Seedream 5.5): ia-carte.png, the event card rewritten for WeLovEya (no prices),
and ia-fond.png, the chat's wallpaper with no bubbles. Here, the AI card's text is laid into the real card, the real emoji
are put back, the card is shortened under its last line, and the screen is cut into layers for tools/gen/commande.py.
Every layer keeps the screenshot's scale (1320 px wide, 3x): commande.py scales the whole screen at once.

    python3 gobot/tools/whatsapp.py      -> gobot/assets/whatsapp/*.png, *.jpg, gobot/bible/sb/whatsapp-weloveya.webp
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

G = Path(__file__).resolve().parents[1]
SRC, OUT = G / "sources", G / "assets" / "whatsapp"

W, H = 1320, 2868
HEAD, FADE = 360, 34         # the header layer ends at 360 px; its last 34 px fade out over the chat
CHAT, BAR = 360, 2619        # the chat's area: from under the header to the input bar
BAR_H = 156                  # the input bar's row, field and buttons
IN, OUTB, QUOTE, NOTICE, SEP = (36, 38, 38), (20, 77, 55), (16, 61, 44), (22, 23, 23), (58, 59, 59)
STATUS_BG = (17, 18, 17)
CARD = 1650                  # the card's crop starts at this row: ia-carte.png was made from rows 1650-2640
# the bubbles as they are on the screenshot: rows, columns, the colours that fill them
BUBBLES = {
    "m0": (371, 570, 210, 1110, [NOTICE]),
    "m1": (611, 729, 830, 1290, [OUTB]),
    "m2": (770, 1087, 28, 1060, [IN, SEP]),
    "m3": (1127, 1632, 260, 1290, [OUTB, QUOTE]),
}
STAMP = (1030, 1087)         # the bottom of GoBot's first bubble (rounded corner and tail), reused under the card


def near(a, col, tol=5):
    return np.abs(a - np.array(col)).sum(axis=-1) < tol


def row_fill(mask):
    """A bubble's shape: in each row, everything between its first and last pixel of the bubble's colour."""
    out = np.zeros_like(mask)
    for y in range(mask.shape[0]):
        xs = np.where(mask[y])[0]
        if len(xs):
            out[y, xs.min():xs.max() + 1] = True
    return out


def shape(mask):
    """A bubble's exact outline: every pixel the outside can't reach without crossing the bubble's colour, so the text
    stays in, and the hollow between a bubble and its tail stays out."""
    h, w = mask.shape
    im = Image.new("L", (w + 2, h + 2), 0)
    im.paste(Image.fromarray((mask * 255).astype(np.uint8)), (1, 1))
    ImageDraw.floodfill(im, (0, 0), 128, thresh=0)
    return np.array(im)[1:-1, 1:-1] != 128


def rgba(pixels, mask):
    a = np.dstack([np.clip(pixels, 0, 255).astype(np.uint8), (mask * 255).astype(np.uint8)])
    return Image.fromarray(a, "RGBA")


def card(o):
    """The event card for WeLovEya: the AI's lines on the real bubble, the real emoji, the real timestamp."""
    c = o[CARD:CARD + 990].copy()
    a = np.array(Image.open(SRC / "ia-carte.png").convert("RGB").resize((W, 990), Image.LANCZOS)).astype(float)
    bg_o, bg_a = np.array(IN, float), a[450, 600].copy()

    def white(arr, y0, y1):
        p = arr[y0:y1, 160:900].reshape(-1, 3)
        return np.percentile(p[p.max(axis=1) > 200], 95, axis=0)
    w_o, w_a = white(c, 405, 440), white(a, 345, 403)
    remap = lambda p: np.clip(bg_o + (p - bg_a) * (w_o - bg_o) / (w_a - bg_a), 0, 255)

    f = c.copy()
    f[44:990, 70:1036] = bg_o                                    # the old text goes
    for y0, y1, sh in [(52, 196, 0), (262, 420, 0), (505, 572, 0), (606, 808, -30)]:
        f[y0 + sh:y1 + sh, 80:1036] = remap(a[y0:y1, 80:1036])   # the AI's lines; the three pass lines close up by 30 px

    def emoji(src, top, h):                                      # the screenshot's own emoji, line by line
        f[top - 4:top + h + 4, 80:154] = bg_o
        p = c[src[0] - 3:src[1] + 4, 80:154]
        f[top - 3:top - 3 + p.shape[0], 80:154] = p
    emoji((59, 98), 61, 40)                                      # 🎫 the title
    emoji((119, 177), 123, 60)                                   # 📝
    emoji((325, 382), 273, 59)                                   # 📅 Début
    emoji((325, 382), 345, 59)                                   # 📅 Fin
    emoji((677, 723), 514, 48)                                   # 🎟️ Pass disponibles
    for t in (616, 688, 759):
        emoji((747, 785), t - 30, 38)                            # 🎟️ Standard, Premium, VIP

    # the timestamp moves up beside « VIP », the last line, as WhatsApp sets it
    reg = c[870:965, 880:1036]
    rows = np.where((reg.max(axis=2) > 100).any(axis=1))[0]
    t0, t1 = 870 + rows.min(), 870 + rows.max()
    vip_mid = (729 + 766) / 2
    top = int(round(vip_mid + 26 - (t1 - t0) / 2))
    f[top - 2:top + (t1 - t0) + 3, 880:1036] = c[t0 - 2:t1 + 3, 880:1036]
    bottom = int(round(vip_mid + 26 + 39))                       # the bubble ends 39 px under the timestamp's middle
    return f, bottom


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    o = np.array(Image.open(SRC / "capture-whatsapp.png").convert("RGB")).astype(float)
    assert o.shape[:2] == (H, W), o.shape
    o[112:158, 28:252] = STATUS_BG                               # « ◀ Instagram », the app it was opened from, goes

    # the wallpaper with no bubbles (AI), on the screenshot's levels
    wall = np.array(Image.open(SRC / "ia-fond.png").convert("RGB").resize((W, BAR - CHAT), Image.LANCZOS)).astype(float)
    real = o[CHAT:BAR, :40].reshape(-1, 3)                       # a strip of real wallpaper, by the left edge
    for ch in range(3):
        lo_r, hi_r = np.percentile(real[:, ch], [50, 99.5])
        lo_a, hi_a = np.percentile(wall[..., ch], [50, 99.5])
        wall[..., ch] = lo_r + (wall[..., ch] - lo_a) * (hi_r - lo_r) / max(hi_a - lo_a, 1)
    Image.fromarray(np.clip(wall, 0, 255).astype(np.uint8)).save(OUT / "fond.jpg", quality=90)

    head = o[:HEAD]
    alpha = np.ones(HEAD)
    alpha[HEAD - FADE:] = np.linspace(1, 0, FADE)
    rgba(head, alpha[:, None] * np.ones((1, W))).save(OUT / "haut.png")
    Image.fromarray(o[BAR:BAR + BAR_H].astype(np.uint8)).save(OUT / "barre.png")   # the field's row: the keyboard is open

    # the tails, for the messages drawn after the screenshot: the last 60 rows of a bubble, 110 px on the tail's side
    for name, (y0, y1, x0, x1, col, side) in {"queue-out": (670, 729, 1177, 1287, OUTB, "r"),
                                              "queue-in": (1028, 1087, 32, 142, IN, "l")}.items():
        m = shape(near(o[y0:y1 + 1, x0:x1], col))
        rgba(np.ones(m.shape + (3,)) * np.array(col), m).save(OUT / f"{name}.png")
    out_edge = np.where(near(o[650], OUTB))[0].max()             # m1's straight right side, above its tail
    print("tail out: right edge", out_edge, "tail to", 1286)

    rects = {}
    for k, (y0, y1, x0, x1, cols) in BUBBLES.items():
        reg = o[y0:y1 + 1, x0:x1 + 1]
        m = shape(np.any([near(reg, col) for col in cols], axis=0))
        ys, xs = np.where(m)
        reg, m = reg[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        rgba(reg, m).save(OUT / f"{k}.png")
        rects[k] = (x0 + xs.min(), y0 + ys.min(), reg.shape[1], reg.shape[0])

    # the card, shortened under its last line, with the bottom (corner and tail) of GoBot's first bubble
    f, bottom = card(o)
    top = 1673 - CARD
    x0, x1 = 28, 1060
    body = f[top:bottom + 1, x0:x1].copy()
    m = row_fill(near(o[1673:CARD + bottom + 1, x0:x1], IN))
    # (the shape is found on GoBot's whole button, so that « Services » is closed in, then its last rows are kept)
    stamp = shape(near(o[960:STAMP[1] + 1, x0:x1], IN))[STAMP[0] - 960:]
    s0 = body.shape[0] - stamp.shape[0]
    tail = stamp & ~m[s0:]                                       # only the tail lies outside the card's straight sides
    m[s0:] = stamp
    body[s0:][tail] = IN
    ys, xs = np.where(m)
    body, m = body[:, xs.min():xs.max() + 1], m[:, xs.min():xs.max() + 1]
    rgba(body, m).save(OUT / "m4.png")
    rects["m4"] = (x0 + xs.min(), 1673, body.shape[1], body.shape[0])

    # two of the screenshot's emoji, for the messages that follow it (on any bubble colour)
    for name, (y0, y1) in {"ticket": (CARD + 674, CARD + 727), "billet": (CARD + 56, CARD + 102)}.items():
        e = o[y0:y1, 80:154]
        rgba(e, ~near(e, IN, 10)).save(OUT / f"{name}.png")

    # the whole screen once retouched, to show in the bible
    full = o.copy()
    full[CHAT:BAR] = wall
    full[:HEAD] = head * alpha[:, None, None] + full[:HEAD] * (1 - alpha[:, None, None])
    for k in ["m0", "m1", "m2", "m3", "m4"]:
        x, y, w, h = rects[k]
        im = np.array(Image.open(OUT / f"{k}.png")).astype(float)
        a = im[..., 3:] / 255
        full[y:y + h, x:x + w] = im[..., :3] * a + full[y:y + h, x:x + w] * (1 - a)
    full[:HEAD] = head * alpha[:, None, None] + full[:HEAD] * (1 - alpha[:, None, None])
    Image.fromarray(full.astype(np.uint8)).resize((720, round(H * 720 / W)), Image.LANCZOS).save(
        G / "bible" / "sb" / "whatsapp-weloveya.webp", quality=90)
    for k, r in rects.items():
        print(k, r)


if __name__ == "__main__":
    main()
