"""Render the storyboard: one real frame of the film per scene, taken from the compositions (not a sketch).

1. hyperframes snapshot takes each shot at its instant « at » (storyboard.json, film seconds); a shot without
   « at » is taken in the middle of its scene (music/score.json) and flagged as provisional.
2. Each frame becomes ../bible/sb/fN.webp (720 x 1280), or goes to --out for a check outside the bible.
3. A shot's « options » (other versions of the same instant, such as scene 5's) are rendered after the shots:
   the compositions are regenerated with the option's environment (GOBOT_F5=b...), then put back as they were.
4. With the default output, the bible's storyboard data (const SB) is rewritten from storyboard.json.

Run from the gobot folder or anywhere: python3 storyboard/build.py [--out folder]
"""
import argparse
import json
import os
import pathlib
import re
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
score = json.loads((ROOT / "music" / "score.json").read_text(encoding="utf-8"))
scenes = score["scenes"]
if score.get("montage", {}).get("scenes"):  # the short cut led by the voice: scene times in the film as cut
    scenes = [[t, m["debut"], m["fin"]] for (t, _, _), m in zip(scenes, score["montage"]["scenes"])]
if len(shots) != len(scenes):
    raise SystemExit(f"{len(shots)} shots for {len(scenes)} scenes")
times = []
for s, (_, a, b) in zip(shots, scenes):
    t = s["at"] if s["at"] is not None else round((a + b) / 2, 3)
    if not a <= t < b:
        raise SystemExit(f"{s['f']}: at={t} is outside its scene ({a} - {b} s)")
    times.append(t)

out = pathlib.Path(args.out)
out.mkdir(parents=True, exist_ok=True)


def snap(pairs):
    """pairs: [(frame name, film time)]. Snapshot those instants of the current compositions into out/."""
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="sb-"))
    run = subprocess.run(CLI + ["snapshot", str(ROOT), "--at", ",".join(str(t) for _, t in pairs), "--no-end", "--keep", "--json",
                                "-o", str(tmp)], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr[-2000:] or run.stdout[-2000:])
    for f, t in pairs:
        png = tmp / f"at-{t:g}s.png"
        if not png.exists():
            raise SystemExit(f"{f}: {png.name} missing in {tmp}")
        Image.open(png).convert("RGB").resize((720, 1280), Image.LANCZOS).save(out / f"{f}.webp", "WEBP", quality=84, method=6)


def film(env=None):
    """Regenerate the compositions, with an option's environment or the default one."""
    subprocess.run(["python3", str(ROOT / "tools" / "gen" / "film.py")], check=True, capture_output=True,
                   env={**os.environ, **(env or {})})


snap([(s["f"], t) for s, t in zip(shots, times)])
for s, t in zip(shots, times):
    flag = "" if s["at"] is not None else "  (milieu de scène, provisoire)"
    print(f"{s['f']} {s['scene']:<10} {t:>7.3f} s  {(out / (s['f'] + '.webp')).stat().st_size // 1024} Ko{flag}")
try:
    for s, t in zip(shots, times):
        for o in s.get("options", []):
            if not o.get("env"):
                continue  # the option the compositions already show: its frame is the shot's
            film(o["env"])
            snap([(o["f"], t)])
            print(f"{o['f']} {s['scene']:<10} {t:>7.3f} s  {(out / (o['f'] + '.webp')).stat().st_size // 1024} Ko  (option {o['f']})")
finally:
    film()
    subprocess.run(["rm", "-rf", str(ROOT / "tools" / "gen" / "__pycache__")])

if pathlib.Path(args.out).resolve() != (ROOT / "bible" / "sb").resolve():
    raise SystemExit(0)


def fr(text):
    """French typography: narrow no-break space before : ; ? ! and inside guillemets, no-break space before s."""
    text = re.sub(r" ([:;?!])", "\u202f\\1", text)
    return text.replace("« ", "«\u202f").replace(" »", "\u202f»")


def rng(a, b):
    return f"{a:.2f} – {b:.2f} s".replace(".", ",")


SB = []
for s, (_, a, b), t in zip(shots, scenes, times):
    opts = [[o["f"], o["title"], fr(o["text"])] for o in s.get("options", [])]
    SB.append([s["f"], s["title"], rng(a, b), fr(s["phrase"]), fr(s["ecran"]), s["marks"],
               [[e[0], e[1], fr(e[2])] for e in s["events"]], opts, fr(s.get("reco", "")), f"{t:g}".replace(".", ",")])
bible = ROOT / "bible" / "index.html"
html = bible.read_text(encoding="utf-8")
line = "const SB=" + json.dumps(SB, ensure_ascii=False, separators=(",", ":")) + ";"
html, k = re.subn(r"const SB=.*?;\n", lambda m: line + "\n", html, count=1)
if k != 1:
    raise SystemExit("const SB not found in the bible")
bible.write_text(html, encoding="utf-8")
print("bible : const SB réécrit")
