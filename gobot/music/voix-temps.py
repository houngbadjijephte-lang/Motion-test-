"""Début et fin réels de chaque réplique d'une prise, pour music/voix.py.

    python3 music/voix-temps.py prise.mp3

Lit dans music/voix-prise.json le début de chaque réplique selon ElevenLabs (`debuts_mots`, le premier mot de chaque
ligne). Ces temps de mots peuvent avoir 0,1 à 0,4 s de retard sur le son : chaque coupure est donc prise dans le vrai
silence le plus long trouvé juste avant ce temps (ffmpeg silencedetect). Réécrit `repliques` : [temps du film, début,
fin, texte]. Une réplique refaite à part (5e case : sa prise) garde ses temps.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "voix-prise.json")
doc = json.load(open(P, encoding="utf-8"))
src = sys.argv[1]
starts = doc["debuts_mots"]
rows = doc["repliques"]
assert len(starts) == len(rows), "un début par réplique"

err = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=noise=-38dB:d=0.06", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
a = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
b = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
sil = []
for s, e in zip(a, b + [dur] * (len(a) - len(b))):
    if sil and s - sil[-1][1] < 0.05:
        sil[-1][1] = e                      # deux silences collés n'en font qu'un
    else:
        sil.append([s, e])

cuts = []
for k in range(1, len(starts)):
    t = starts[k]
    cand = [iv for iv in sil if t - 0.55 <= (iv[0] + iv[1]) / 2 <= t + 0.10]
    if not cand:
        sys.exit(f"pas de silence avant la réplique {k + 1} ({t:.2f} s) : vérifier la prise")
    cuts.append(max(cand, key=lambda iv: iv[1] - iv[0]))

first = max(0.0, starts[0] - 0.05)
tail = [iv for iv in sil if iv[1] >= dur - 0.05 and iv[0] > cuts[-1][1]]
last = tail[0][0] if tail else dur
bounds = [first] + [x for iv in cuts for x in iv] + [last]
for i, r in enumerate(rows):
    if len(r) > 4:
        continue
    r[1], r[2] = round(bounds[2 * i] , 3), round(bounds[2 * i + 1], 3)
    print(f"{r[0]:6.2f}  {r[1]:6.2f}..{r[2]:6.2f}  {r[3]}")

s = json.dumps(doc, ensure_ascii=False, indent=1)
s = re.sub(r'\[\n\s+([\d.]+),\n\s+([\d.]+),\n\s+([\d.]+),\n\s+("[^"]*")(?:,\n\s+("[^"]*"))?\n\s+\]',
           lambda m: "[" + ", ".join(g for g in m.groups() if g) + "]", s)
s = re.sub(r'"debuts_mots": \[\n([\s\d.,]+)\]', lambda m: '"debuts_mots": [' + ", ".join(m.group(1).split()).replace(",,", ",").rstrip(",") + "]", s)
open(P, "w", encoding="utf-8").write(s + "\n")
