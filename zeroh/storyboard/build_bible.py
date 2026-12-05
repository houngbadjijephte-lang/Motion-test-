"""Render the storyboard frames and write them into the style bible.

1. export.cjs renders the nine 1080 x 1920 frames of frames.html and measures the marked elements.
2. Each frame becomes ../bible/sb/fN.webp (720 x 1280).
3. The bible's storyboard data (const SB) is rewritten with the shots, the marker positions and the events.

Run: python3 build_bible.py
"""
import json
import os
import re
import subprocess
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BIBLE = os.path.join(HERE, "..", "bible", "index.html")
SBDIR = os.path.join(HERE, "..", "bible", "sb")
NB = " "

data = json.load(open(os.path.join(HERE, "storyboard.json"), encoding="utf-8"))
shots = data["shots"]

tmp = tempfile.mkdtemp(prefix="sb-")
mpath = os.path.join(tmp, "marks.json")
json.dump({s["f"]: s["marks"] for s in shots}, open(mpath, "w"))
out = subprocess.run(["node", os.path.join(HERE, "export.cjs"), mpath, tmp], check=True, capture_output=True, text=True)
boxes = json.loads(out.stdout.strip().splitlines()[-1])

os.makedirs(SBDIR, exist_ok=True)
for s in shots:
    im = Image.open(os.path.join(tmp, s["f"] + ".png")).convert("RGB").resize((720, 1280), Image.LANCZOS)
    im.save(os.path.join(SBDIR, s["f"] + ".webp"), "WEBP", quality=84, method=6)


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def fr(text):
    """French typography: thin no-break space before : ; ? ! and inside guillemets."""
    text = re.sub(r" ([:;?!])", NB + r"\1", text)
    return text.replace("« ", "«" + NB).replace(" »", NB + "»")


SB = []
for s in shots:
    pts = []
    for n, b in enumerate(boxes[s["f"]], 1):
        if b is None:
            raise SystemExit(f"{s['f']}: mark {n} not found")
        x, y, w, h = b
        # marker just left of the element's top, kept inside the frame
        pts.append([round(clamp(x - 40, 50, 1030) / 10.8, 2), round(clamp(y + min(h / 2, 40), 50, 1870) / 19.2, 2)])
    events = [[e[0], e[1], fr(e[2])] for e in s["events"]]
    SB.append([s["f"], s["title"], s["range"], fr(s["phrase"]), pts, events, fr(s["sound"])])

html = open(BIBLE, encoding="utf-8").read()
line = "const SB=" + json.dumps(SB, ensure_ascii=False, separators=(",", ":")) + ";"
html, k = re.subn(r"const SB=.*?;\n", lambda m: line + "\n", html, count=1)
if k != 1:
    raise SystemExit("const SB not found in the bible")
open(BIBLE, "w", encoding="utf-8").write(html)
print("frames:", ", ".join(f"{s['f']}.webp {os.path.getsize(os.path.join(SBDIR, s['f'] + '.webp')) // 1024} KB" for s in shots))
