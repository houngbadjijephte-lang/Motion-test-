"""Render the images of the new direction (16 déc. 2026: the style of the user's reference videos, and the iPhone demo
on WhatsApp) into ../bible/sb/: the two looks on scenes 1 and 4, then the demo step by step in the default look.
The compositions are regenerated for each look (GOBOT_LOOK=a|b), then put back in the default look.

Run from anywhere: python3 storyboard/direction.py
"""
import os
import pathlib
import subprocess
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "bible" / "sb"
CLI = ["npx", "--yes", "hyperframes@0.10.15"]
LOOKS = {"a": [("look-a-1", 3.3), ("look-a-4", 22.5)], "b": [("look-b-1", 3.3), ("look-b-4", 22.5)]}
DEMO = [("demo-1", 19.45), ("demo-2", 21.0), ("demo-3", 22.5), ("demo-4", 24.7), ("demo-5", 26.9)]


def film(look):
    subprocess.run(["python3", str(ROOT / "tools" / "gen" / "film.py")], check=True, capture_output=True,
                   env={**os.environ, "GOBOT_LOOK": look})


def snap(pairs):
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="dir-"))
    run = subprocess.run(CLI + ["snapshot", str(ROOT), "--at", ",".join(str(t) for _, t in pairs), "--no-end", "--keep", "--json",
                                "-o", str(tmp)], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr[-2000:] or run.stdout[-2000:])
    for f, t in pairs:
        Image.open(tmp / f"at-{t:g}s.png").convert("RGB").resize((720, 1280), Image.LANCZOS).save(
            OUT / f"{f}.webp", "WEBP", quality=86, method=6)
        print(f"{f:<9} {t:>6.2f} s  {(OUT / (f + '.webp')).stat().st_size // 1024} Ko")


try:
    for look, pairs in LOOKS.items():
        film(look)
        snap(pairs + (DEMO if look == "a" else []))
finally:
    film("a")
    subprocess.run(["rm", "-rf", str(ROOT / "tools" / "gen" / "__pycache__")])
