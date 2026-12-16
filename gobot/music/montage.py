"""Builds the film's version of the trending sound (scenes 3 to 8) from its source, on the source's own bars.

Everything comes from music/score.json, block "son_tendance":
  - source_premier_temps_s, temps_s: the source's grid (bar k starts at source_premier_temps_s + 4 * k * temps_s);
  - mesures_source (optional): the source bars to play, in order, one after the other from debut_s in the film. The
    last one plays on to the end of the source (its own ending). Without it, the source plays straight through;
  - relances: where the film's relaunches fall (film time). Type "naturelle" is the source's own (a break bar, then
    the bar that comes back), nothing to do; "filtre" (bass out over the bar before, a short gap) and "arret" (bass
    out over the bar before, one beat of full stop) are made here;
  - fin: "naturelle" (the source's own last hit rings out) or "frappe" (derniere_frappe_s rings out, then silence);
  - loudness -14 LUFS integrated, true peak under -1 dBTP, like the WeLovEya opening.
Run from gobot/:  python3 music/montage.py <source file>     (sources live in assets/song/, ignored by git)
Writes son_tendance.fichier and prints where the edits fall, in film time.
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
JOIN_FADE_S = 0.02        # at a bar join, the bar before rings on this long, fading, over the new downbeat


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def arrange(src, t0, bar, bars, n):
    """The source bars in the given order, each at its exact place on the film grid; the last plays to the end."""
    out = np.zeros((n + SR, 2))
    fade = int(JOIN_FADE_S * SR)
    for i, k in enumerate(bars):
        a = int(round((t0 + k * bar) * SR))
        last = i == len(bars) - 1
        b = len(src) if last else int(round((t0 + (k + 1) * bar) * SR))
        p = int(round(i * bar * SR))
        seg = src[a:b].copy()
        if i:
            seg[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))[:, None]  # 2 ms in: the new kick stays sharp
        m = min(len(seg), len(out) - p)
        out[p:p + m] += seg[:m]
        if not last:  # the bar before rings on briefly over the join, so held notes don't click off
            tail = src[b:b + fade] * np.linspace(1, 0, len(src[b:b + fade]))[:, None]
            m = min(len(tail), len(out) - p - (b - a))
            out[p + (b - a):p + (b - a) + m] += tail[:m]
    return out[:n]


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


def write_wav(path, y, limit=False):
    """16-bit WAV; with limit, the float signal goes through ffmpeg's limiter (ceiling -1.6 dBFS, no auto level)."""
    if limit:
        fmt, data, af = "f32le", y.astype("<f4").tobytes(), ["-af", "alimiter=limit=0.83:attack=3:release=60:level=disabled"]
    else:
        fmt, data, af = "s16le", (np.clip(y, -1, 1) * 32767).astype("<i2").tobytes(), []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", fmt, "-ar", str(SR), "-ac", "2", "-i", "-", *af,
                    "-c:a", "pcm_s16le", str(path)], input=data, check=True)


def tame_overlap(out, d0, ceiling_db=-1.5):
    """The WeLovEya opening rings on past debut_s, over the first beats here: lower this track there, just enough for
    the sum to stay under ceiling_db (sample peak), then back to full level by the opening's end."""
    o = json.loads(SCORE.read_text())["ouverture"]
    ov = o["duree_s"] - d0
    if ov <= 0:
        return 1.0
    a = decode(ROOT / o["fichier"])[int(round(d0 * SR)):int(round(o["duree_s"] * SR))]
    y = decode(out)
    m = min(len(a), len(y))
    ceiling = 10 ** (ceiling_db / 20)
    g = 1.0
    while g > 0.3 and np.abs(a[:m] + g * y[:m]).max() > ceiling:
        g -= 0.02
    if g >= 1.0:
        return 1.0
    env = np.ones(len(y))
    r = int(0.1 * SR)
    env[:m - r] = g
    env[m - r:m] = np.linspace(g, 1, r)
    write_wav(out, y * env[:, None])
    return g


def main(src_path):
    t = json.loads(SCORE.read_text())["son_tendance"]
    d0, beat, s0 = t["debut_s"], t["temps_s"], t["source_premier_temps_s"]
    bar = 4 * beat
    n = int(round((t["fin_s"] - d0) * SR))
    src = decode(src_path)
    lines = []
    if t.get("mesures_source"):
        x = arrange(src, s0, bar, t["mesures_source"], n)
        joins = [i for i in range(1, len(t["mesures_source"])) if t["mesures_source"][i] != t["mesures_source"][i - 1] + 1]
        lines.append("mesures de la source : " + " ".join(map(str, t["mesures_source"])))
        lines.append("raccords : " + ", ".join(f"{d0 + i * bar:.3f} s ({t['mesures_source'][i - 1]}→{t['mesures_source'][i]})" for i in joins))
    else:
        x = src[int(round(s0 * SR)):]
        x = np.concatenate([x, np.zeros((max(n - len(x), 0), 2))])[:n]
    x = np.concatenate([x, np.zeros((max(n - len(x), 0), 2))])[:n]

    g_low, g_all = np.ones(n), np.ones(n)
    for r in t["relances"]:
        u = r["t"] - d0  # output time of the relaunch
        if r["type"] == "naturelle":
            lines.append(f"relance naturelle {r['t']:.3f} s : {r.get('sur', '')}")
            continue
        if r["type"] == "filtre":
            seg = np.ones(n); ramp_to(seg, u - bar, u - bar + beat, 1, 0); ramp_to(seg, u - RAMP_S, u, 0, 1)
            gap = np.ones(n); ramp_to(gap, u - GAP_S - RAMP_S, u - GAP_S, 1, 0); ramp_to(gap, u - RAMP_S, u, 0, 1)
            g_low *= seg; g_all *= gap
            lines.append(f"relance « filtre » {r['t']:.3f} s : basses coupées dès {r['t'] - bar:.3f}, silence dès {r['t'] - GAP_S:.3f}")
        elif r["type"] == "arret":
            seg = np.ones(n); ramp_to(seg, u - bar - RAMP_S, u - bar, 1, 0); ramp_to(seg, u - RAMP_S, u, 0, 1)
            stop = np.ones(n); ramp_to(stop, u - beat - RAMP_S, u - beat, 1, 0); ramp_to(stop, u - RAMP_S, u, 0, 1)
            g_low *= seg; g_all *= stop
            lines.append(f"relance « arrêt » {r['t']:.3f} s : basses coupées dès {r['t'] - bar:.3f}, arrêt dès {r['t'] - beat:.3f}")
        else:
            raise SystemExit(f"type de relance inconnu : {r['type']}")
    if (g_low != 1).any():
        low, high = split_low(x)
        x = low * g_low[:, None] + high
    y = x * g_all[:, None]
    if t.get("fin", "frappe") == "frappe":
        tt = np.arange(n) / SR - (t["derniere_frappe_s"] - d0)
        tail = np.where(tt < 0.12, 1.0, np.exp(-np.clip(tt - 0.12, 0, None) / 0.22))
        tail[tt > 1.4] = 0.0
        y = y * tail[:, None]
        lines.append(f"dernière frappe {t['derniere_frappe_s']:.3f} s, silence dès {t['derniere_frappe_s'] + 1.4:.3f}")
    else:
        lines.append(f"fin naturelle de la source : dernière frappe {t['derniere_frappe_s']:.3f} s")
    lines.append(f"fin du film {t['fin_s']:.2f} s")

    out = ROOT / t["fichier"]
    tmp = out.with_suffix(".tmp.wav")
    write_wav(tmp, y)
    lufs, tp = loudness(tmp)
    gain = 10 ** ((-14.0 - lufs) / 20)
    # a light limiter holds the peaks under -1 dBTP once the level is up to -14 LUFS
    write_wav(out, y * gain, limit=tp + 20 * np.log10(gain) > -1.0)
    tmp.unlink()
    g = tame_overlap(out, d0)
    if g < 1:
        lines.append(f"chevauchement avec la fin du son WeLovEya : beat à {20 * np.log10(g):.1f} dB jusqu'à "
                     f"{json.loads(SCORE.read_text())['ouverture']['duree_s']:.2f} s, pour ne pas saturer")
    lufs2, tp2 = loudness(out)
    print(f"{t['fichier']} : {n / SR:.2f} s, du film {d0:.2f} s au film {t['fin_s']:.2f} s · {lufs2:.1f} LUFS, crête {tp2:.1f} dBTP")
    for line in lines:
        print("  " + line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
