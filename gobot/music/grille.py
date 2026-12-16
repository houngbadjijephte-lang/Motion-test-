"""Time grid of a sound, to cut the picture on it: tempo, beats, bars and the relaunches (where the music comes back
after a break or a build: the moments for « Ton bracelet, livré. », the beep and the end).

Decodes with ffmpeg (mono, 22 050 Hz), builds an onset envelope (spectral flux), finds the tempo by autocorrelation
read as a metre (beat, subdivisions and bars), then the exact period and phase by fitting the grid on the attacks. The bar's first beat is the beat with the
strongest low end (kick); a relaunch is a beat whose next bar is clearly louder than the bar before it.
Two phases are given on the same period: the attacks (claps, snares, what a cut syncs to) and the kick.
Times are seconds of the file, corrected for the analysis delay (LAT). Only numpy and ffmpeg.

Run:   python3 music/grille.py file.wav [--bpm 70-180] [--json]
Check: on assets/son/GoBot_WeLovEya_son_ouverture.wav it finds 116.02 BPM and a beat on 3.895 and 14.238 s
(score.json: 3.897 and 14.24); on a click track (kick on 1.0 + k * 0.5 s, hi-hat between) the kick on 1.000 s.
"""
import argparse
import json
import subprocess

import numpy as np

SR, NFFT, HOP = 22050, 2048, 256

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--bpm", default="70-180", help="tempo range searched, e.g. 70-180")
ap.add_argument("--json", action="store_true", help="print the grid as JSON")
a = ap.parse_args()
lo, hi = map(float, a.bpm.split("-"))

y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.file, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, dtype=np.float32)
dur = len(y) / SR
fr = np.lib.stride_tricks.sliding_window_view(np.pad(y, (NFFT // 2, NFFT // 2)), NFFT)[::HOP] * np.hanning(NFFT)
S = np.log1p(100 * np.abs(np.fft.rfft(fr, axis=1)))
tt = np.arange(len(S)) * HOP / SR  # frame centres


def flux(band):
    f = np.maximum(0, np.diff(S[:, band], axis=0)).sum(axis=1)
    f = np.concatenate([[0], f])
    w = int(0.5 * SR / HOP)
    f = np.maximum(0, f - np.convolve(f, np.ones(w) / w, mode="same"))
    return f / (f.max() or 1)


env = flux(slice(1, None))
low = flux(slice(1, int(150 * NFFT / SR) + 1))  # kick, below 150 Hz
rms = np.sqrt(np.convolve(y ** 2, np.ones(HOP) / HOP, mode="same")[::HOP][: len(tt)] + 1e-12)
rms = np.pad(rms, (0, len(tt) - len(rms)), mode="edge")  # one frame short at some file lengths

# tempo: autocorrelation of the envelope, read as a metre. A syncopated kick (3-3-2) puts a strong peak at 3/4 of the
# beat, so each tempo is scored on its beat, its subdivisions (1/2, 1/4) and its bars (x2, x4), not on its beat alone.
n = len(env)
ac = np.fft.irfft(np.abs(np.fft.rfft(env - env.mean(), 2 * n)) ** 2)[:n]
ac = ac / ac[0]
A = lambda P: np.interp(P * SR / HOP, np.arange(n), ac)  # noqa: E731
bpms = np.arange(lo, hi + 1e-9, 0.05)
metre = [A(60 / b) + 0.5 * (A(30 / b) + A(15 / b)) + 0.5 * (A(120 / b) + A(240 / b)) for b in bpms]
p0 = 60 / bpms[int(np.argmax(metre))]


LAT = 0.033  # the flux peaks this much before the attack (Hann 2048 at 22 050 Hz), measured on a click track


def score(arr, P, phases):
    k = np.arange(0, int(dur / P) + 1)
    t = phases[:, None] + k[None, :] * P
    v = np.interp(t, tt, arr, right=0)
    return np.where(t < dur, v, 0).sum(axis=1) / (t < dur).sum(axis=1)


def phase(arr, P):
    ph = np.linspace(0, P, 160, endpoint=False)
    s = score(arr, P, ph)
    x = ph[s.argmax()] + np.linspace(-0.006, 0.006, 25)
    return float(x[np.argmax(score(arr, P, x))] % P), float(s.max())


# exact period on the attacks: a fine search around the metre's tempo
P = max((phase(env, P)[1], P) for P in p0 * (1 + np.linspace(-0.004, 0.004, 161)))[1]
# two phases on that period: the attacks (claps, snares: what a cut syncs to, the grid of score.json) and the kick
ph, phk = ((phase(env, P)[0] + LAT) % P), ((phase(low, P)[0] + LAT) % P)
beats, kicks = np.arange(ph, dur, P), np.arange(phk, dur, P)
at = lambda arr, t: np.interp(t - LAT, tt, arr)  # noqa: E731
# the bar: the kick in four with the strongest low end
m = int(np.argmax([at(low, kicks[i::4]).mean() for i in range(4)]))
bars = kicks[m::4]
# relaunches: beats whose next bar is louder than the bar before (dB), and breaks (falls)
db = 20 * np.log10([rms[(tt >= b) & (tt < b + P)].mean() for b in beats])
rise = [(float(beats[i]), float(np.mean(db[i:i + 4]) - np.mean(db[i - 4:i]))) for i in range(4, len(beats) - 3)]
relances = sorted([r for r in rise if r[1] >= 2], key=lambda r: -r[1])[:8]
pauses = sorted([r for r in rise if r[1] <= -3], key=lambda r: r[1])[:6]
kick_off = ((phk - ph) % P) / P  # in beats

out = {"fichier": a.file, "duree_s": round(dur, 3), "bpm": round(60 / P, 2), "temps_s": round(P, 5),
       "premier_temps_s": round(ph, 3), "formule": f"t(k) = {ph:.3f} + k * {P:.5f} s",
       "kick_apres_frappe_temps": round(kick_off, 2),
       "mesures_s": [round(float(b), 3) for b in bars],
       "relances_s": [[round(t, 3), round(g, 1)] for t, g in sorted(relances)],
       "pauses_s": [[round(t, 3), round(g, 1)] for t, g in sorted(pauses)]}
if a.json:
    print(json.dumps(out, ensure_ascii=False, indent=1))
else:
    print(f"{a.file}: {dur:.2f} s · {60 / P:.2f} BPM · temps {P:.5f} s · {out['formule']}")
    print(f"kick : {kick_off:.2f} temps après les frappes · mesures (1er kick) :", " ".join(f"{b:.2f}" for b in bars))
    print("relances (gain dB)  :", "  ".join(f"{t:.3f} (+{g:.1f})" for t, g in sorted(relances)) or "aucune")
    print("pauses (perte dB)   :", "  ".join(f"{t:.3f} ({g:.1f})" for t, g in sorted(pauses)) or "aucune")
