"""La musique du film court : le beat entier moins des mesures entières (score.json : montage.musique).

    python3 music/raccourcir.py

Lit assets/song/GoBot_bande_son.wav (60 s, hors git : musique sous label), retire les mesures [de, jusqu'à) de
montage.musique.mesures_retirees et écrit assets/song/GoBot_bande_son-court.wav. Chaque raccord se fait juste avant un
premier temps : un fondu enchaîné de 20 ms qui finit sur le temps, pour que la frappe du temps reste entière.
Retirer des mesures entières garde la grille du beat : le temps k du film reste à 2,067 + k × 0,53094 s.
"""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCORE = json.load(open(os.path.join(HERE, "score.json"), encoding="utf-8"))
B, M = SCORE["bande_son"], SCORE["montage"]
SRC = os.path.join(HERE, "..", B["fichier"])
OUT = os.path.join(HERE, "..", M["musique"]["fichier"])
SR, XF = 44100, 0.020
om = lambda m: B["premier_temps_s"] + m * B["mesure_s"]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                     check=True, capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)
n = int(round(XF * SR))
fade = np.sqrt(np.linspace(0, 1, n))[:, None]           # à puissance constante
parts, pos = [], 0
for a, b in M["musique"]["mesures_retirees"]:
    A, Bk = int(round(om(a) * SR)), int(round(om(b) * SR))
    parts.append(x[pos:A - n])
    parts.append(x[A - n:A] * fade[::-1] + x[Bk - n:Bk] * fade)
    pos = Bk
    print(f"mesures {a} à {b - 1} retirées : {om(a):.3f} s -> {om(b):.3f} s")
parts.append(x[pos:])
y = np.concatenate(parts)
y = y[:int(round(M["fin_s"] * SR))]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", OUT],
               input=np.ascontiguousarray(y, dtype=np.float32).tobytes(), check=True)
print(f"écrit : {OUT} ({len(y) / SR:.3f} s ; film {M['fin_s']} s)")
