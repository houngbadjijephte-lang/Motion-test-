"""La voix off du film, depuis une prise ElevenLabs.

    python3 music/voix.py prise.mp3 [assets/voix/GoBot_voix.wav]

Coupe la prise réplique par réplique (tableau de music/voix-prise.json), pose chaque réplique sur son temps du film,
puis met la piste à -14,5 LUFS (loudnorm en deux passes, linéaire). Une réplique qui déborderait sur la suivante est
avancée ; la première finit avant le premier nom (4,19 s). Une réplique refaite à part porte en 5e case le nom de sa
prise, rangée à côté de la prise principale. Le fichier reste hors de git (assets/voix/).
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "assets", "voix", "GoBot_voix.wav")
SR, FILM = 48000, 60.0
CH = json.load(open(os.path.join(HERE, "voix-prise.json"), encoding="utf-8"))["repliques"]

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

TAKES = {None: load(SRC)}
for r in CH[:]:
    if len(r) > 4 and r[4] not in TAKES:
        TAKES[r[4]] = load(os.path.join(os.path.dirname(SRC), r[4]))
src = lambda r: r[4] if len(r) > 4 else None

out = np.zeros(int(FILM * SR), dtype=np.float32)
prev_end = 0.0
for i, row in enumerate(CH):
    cue, s, e, txt = row[:4]
    take = TAKES[src(row)]
    tlen = len(take) / SR
    same = lambda j: 0 <= j < len(CH) and src(CH[j]) == src(row)  # voisine dans la même prise
    lo = (CH[i - 1][2] + s) / 2 if same(i - 1) else max(0.0, s - 0.05)   # milieu du silence d'avant
    hi = (e + CH[i + 1][1]) / 2 if same(i + 1) else tlen                # et d'après
    a, b = max(lo, s - 0.10), min(hi, e + 0.15)
    seg = take[int(a * SR):int(b * SR)].copy()
    fi, fo = int(0.008 * SR), int(0.030 * SR)
    seg[:fi] *= np.linspace(0, 1, fi)
    seg[-fo:] *= np.linspace(1, 0, fo)
    dur, on = e - s, cue
    if i == 0:
        on = max(0.3, CH[1][0] - 0.19 - dur)
    nxt = CH[i + 1][0] if i + 1 < len(CH) else FILM - 1.0
    if on + dur > nxt - 0.10:
        on = max(prev_end + 0.10, nxt - 0.10 - dur)
    p = int((on - (s - a)) * SR)
    out[p:p + len(seg)] += seg
    prev_end = on + dur
    print(f"{cue:6.2f} -> {on:6.2f}..{on + dur:6.2f}  {txt}")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
tmp = OUT + ".brut.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-c:a", "pcm_s16le", tmp], input=np.repeat(out[:, None], 2, axis=1).tobytes(), check=True)
AF = "highpass=f=70,loudnorm=I=-14.5:TP=-1.5:LRA=11"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", AF + ":print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
AF += (f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
       f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", AF, "-ar", str(SR), "-c:a", "pcm_s16le", OUT], check=True)
os.remove(tmp)
print("écrit :", OUT)
