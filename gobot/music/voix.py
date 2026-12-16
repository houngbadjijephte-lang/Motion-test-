"""La voix off du film, depuis une prise ElevenLabs, posée d'une traite.

    python3 music/voix.py [prise.mp3] [assets/voix/GoBot_voix.wav]

La prise entière (music/voix-prise.json : prise, rangée dans assets/voix/prises/) est posée à decalage_s, telle quelle,
sans coupe ni pause ajoutée (le client : « pas de blancs, tac, tac, tac »), sur la longueur du film (score.json :
montage.fin_s) ; puis passe-haut à 70 Hz et piste à -14,5 LUFS (loudnorm en deux passes, linéaire). C'est l'image qui
suit la voix (music/court.py). Le fichier reste hors de git (assets/voix/).
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "voix-prise.json"), encoding="utf-8"))
FILM = json.load(open(os.path.join(HERE, "score.json"), encoding="utf-8"))["montage"]["fin_s"]
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "assets", "voix", "prises", P["prise"])
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "assets", "voix", "GoBot_voix.wav")
SR, D = 48000, P["decalage_s"]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     check=True, capture_output=True).stdout
take = np.frombuffer(raw, dtype=np.float32)
out = np.zeros(int(round(FILM * SR)), dtype=np.float32)
p = int(round(D * SR))
n = min(len(take), len(out) - p)
out[p:p + n] = take[:n]
print(f"prise {os.path.basename(SRC)} ({len(take) / SR:.2f} s) posée à {D} s ; film {FILM} s")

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
