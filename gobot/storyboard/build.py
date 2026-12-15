"""Render the storyboard: one real frame of the film per scene, taken from the compositions (not a sketch).

1. hyperframes snapshot takes each shot at its instant « at » (storyboard.json, film seconds); a shot without
   « at » is taken in the middle of its scene (music/score.json) and flagged as provisional.
2. Each frame becomes ../bible/sb/fN.webp (720 x 1280), or goes to --out for a check outside the bible.

Run from the gobot folder or anywhere: python3 storyboard/build.py [--out folder]
"""
import argparse
import json
import pathlib
import subprocess
import tempfile

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CLI = ["npx", "--yes", "hyperframes@0.10.15"]

ap = argparse.ArgumentParser()
ap.add_argument("--out", default=str(ROOT / "bible" / "sb"), help="folder of the webp frames (default: bible/sb)")
args = ap.parse_args()

shots = json.loads((HERE / "storyboard.json").read_text(encoding="utf-8"))["shots"]
scenes = json.loads((ROOT / "music" / "score.json").read_text(encoding="utf-8"))["scenes"]
if len(shots) != len(scenes):
    raise SystemExit(f"{len(shots)} shots for {len(scenes)} scenes")
times = []
for s, (_, a, b) in zip(shots, scenes):
    t = s["at"] if s["at"] is not None else round((a + b) / 2, 3)
    if not a <= t < b:
        raise SystemExit(f"{s['f']}: at={t} is outside its scene ({a} - {b} s)")
    times.append(t)

tmp = pathlib.Path(tempfile.mkdtemp(prefix="sb-"))
run = subprocess.run(CLI + ["snapshot", str(ROOT), "--at", ",".join(map(str, times)), "--no-end", "--keep", "--json", "-o", str(tmp)],
                     capture_output=True, text=True)
if run.returncode:
    raise SystemExit(run.stderr[-2000:] or run.stdout[-2000:])

out = pathlib.Path(args.out)
out.mkdir(parents=True, exist_ok=True)
for s, t in zip(shots, times):
    name = f"at-{t:g}s.png"
    png = tmp / name
    if not png.exists():
        raise SystemExit(f"{s['f']}: {name} missing in {tmp}")
    Image.open(png).convert("RGB").resize((720, 1280), Image.LANCZOS).save(out / f"{s['f']}.webp", "WEBP", quality=84, method=6)
    flag = "" if s["at"] is not None else "  (milieu de scène, provisoire)"
    print(f"{s['f']} {s['scene']:<10} {t:>7.3f} s  {(out / (s['f'] + '.webp')).stat().st_size // 1024} Ko{flag}")
