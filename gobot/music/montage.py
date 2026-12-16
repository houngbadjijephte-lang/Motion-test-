"""Builds the film's version of the trending sound (scenes 3 to 8) from the raw track, on its own beat grid.

The raw track (assets/song/, ignored by git) runs one steady afro house groove. The film needs two relaunches and a
clean end, so this script edits it on its bars, as music/score.json's "son_tendance" block says:
  - it starts the track on its first downbeat (source_premier_temps_s), so the film's beat k sits at debut_s + k * temps_s;
  - "filtre" relaunch at t: the bass fades out over the bar before, a short gap, then everything comes back on t;
  - "arret" relaunch at t: no bass for the bar before, one beat of full stop, then everything comes back on t;
  - derniere_frappe_s: the last downbeat rings out as a final hit, then silence until fin_s;
  - loudness -14 LUFS integrated, true peak under -1 dBTP, like the WeLovEya opening.
Run from gobot/:  python3 music/montage.py assets/song/<raw track>
Writes son_tendance.fichier (a WAV in assets/song/) and prints where the edits fall, in film time.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SCORE = ROOT / "music" / "score.json"
SR = 44100
LOW_HZ = (120.0, 200.0)   # the bass band (kick and log drum) is everything under this crossover
GAP_S = 0.25              # silence just before a "filtre" relaunch
RAMP_S = 0.01             # every gain change is ramped, so no click


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def split_low(x):
    """Zero-phase split into bass and the rest, with a smooth crossover: low + high == x exactly."""
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    a, b = LOW_HZ
    w = np.clip((b - f) / (b - a), 0, 1)
    w = 0.5 - 0.5 * np.cos(np.pi * w)
    low = np.fft.irfft(np.fft.rfft(x, axis=0) * w[:, None], n, axis=0)
    return low, x - low


def ramp_to(env, t0, t1, v0, v1):
    """Linear gain from v0 at t0 to v1 at t1 (seconds), held at v1 after."""
    i0, i1 = int(round(t0 * SR)), int(round(t1 * SR))
    env[i0:i1] = np.linspace(v0, v1, max(i1 - i0, 1), endpoint=False)[: len(env[i0:i1])]
    env[i1:] = v1


def loudness(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    j = json.loads(out[out.rindex("{"): out.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


def main(src):
    score = json.loads(SCORE.read_text())
    t = score["son_tendance"]
    d0, beat = t["debut_s"], t["temps_s"]
    bar = 4 * beat
    x = decode(src)[int(round(t["source_premier_temps_s"] * SR)):]
    n = int(round((t["fin_s"] - d0) * SR))
    x = np.concatenate([x, np.zeros((max(n - len(x), 0), 2))])[:n]
    low, high = split_low(x)
    g_low, g_all = np.ones(n), np.ones(n)
    lines = []
    for r in t["relances"]:
        u = r["t"] - d0  # track time of the relaunch
        if r["type"] == "filtre":
            # bass fades out over the first beat of the bar before, then a short gap, then all back on u
            seg = np.ones(n); ramp_to(seg, u - bar, u - bar + beat, 1, 0); ramp_to(seg, u - RAMP_S, u, 0, 1)
            g_low *= seg
            gap = np.ones(n); ramp_to(gap, u - GAP_S - RAMP_S, u - GAP_S, 1, 0); ramp_to(gap, u - RAMP_S, u, 0, 1)
            g_all *= gap
            lines.append(f"relance « filtre » {r['t']:.2f} s : basses coupées dès {r['t'] - bar:.2f}, silence dès {r['t'] - GAP_S:.2f}")
        elif r["type"] == "arret":
            # no bass for the bar before, one beat of full stop, then all back on u
            seg = np.ones(n); ramp_to(seg, u - bar - RAMP_S, u - bar, 1, 0); ramp_to(seg, u - RAMP_S, u, 0, 1)
            g_low *= seg
            stop = np.ones(n); ramp_to(stop, u - beat - RAMP_S, u - beat, 1, 0); ramp_to(stop, u - RAMP_S, u, 0, 1)
            g_all *= stop
            lines.append(f"relance « arrêt » {r['t']:.2f} s : basses coupées dès {r['t'] - bar:.2f}, arrêt dès {r['t'] - beat:.2f}")
        else:
            raise SystemExit(f"type de relance inconnu : {r['type']}")
    # the last downbeat rings out: full for a moment, then an exponential tail, then silence
    ue = t["derniere_frappe_s"] - d0
    tt = np.arange(n) / SR - ue
    tail = np.where(tt < 0.12, 1.0, np.exp(-np.clip(tt - 0.12, 0, None) / 0.22))
    tail[tt > 1.4] = 0.0
    y = (low * g_low[:, None] + high) * (g_all * tail)[:, None]
    lines.append(f"dernière frappe {t['derniere_frappe_s']:.2f} s, silence dès {t['derniere_frappe_s'] + 1.4:.2f}, fin {t['fin_s']:.2f} s")

    out = ROOT / t["fichier"]
    tmp = out.with_suffix(".tmp.wav")
    write_wav(tmp, y)
    lufs, tp = loudness(tmp)
    gain = 10 ** ((-14.0 - lufs) / 20)
    # a light limiter holds the peaks under -1 dBTP once the level is up to -14 LUFS
    write_wav(out, y * gain, limit=tp + 20 * np.log10(gain) > -1.0)
    tmp.unlink()
    lufs2, tp2 = loudness(out)
    print(f"{t['fichier']} : {n / SR:.2f} s, du film {d0:.2f} s au film {t['fin_s']:.2f} s · {lufs2:.1f} LUFS, crête {tp2:.1f} dBTP")
    for line in lines:
        print("  " + line)


def write_wav(path, y, limit=False):
    """16-bit WAV; with limit, the float signal goes through ffmpeg's limiter (ceiling -1.6 dBFS, no auto level)."""
    if limit:
        fmt, data, af = "f32le", y.astype("<f4").tobytes(), ["-af", "alimiter=limit=0.83:attack=3:release=60:level=disabled"]
    else:
        fmt, data, af = "s16le", (np.clip(y, -1, 1) * 32767).astype("<i2").tobytes(), []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", fmt, "-ar", str(SR), "-ac", "2", "-i", "-", *af,
                    "-c:a", "pcm_s16le", str(path)], input=data, check=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
