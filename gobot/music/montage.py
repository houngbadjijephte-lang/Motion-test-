"""Builds the film's soundtrack from its source: the whole beat, as it is, from debut_source_s to fin_s.

Everything comes from music/score.json, block "bande_son". No bar is moved, cut or repeated: the only changes are
the level (-14 LUFS integrated, true peak under -1 dBTP, with a light limiter only if the peaks need it), a few
milliseconds of fade at each end, so the first and last samples do not click, and with fin "frappe" the ending:
derniere_frappe_s rings for a moment, then dies away fast, down to silence at silence_des_s, so nothing the source
plays after it is heard.
Run from gobot/:  python3 music/montage.py assets/song/moyo-piano-beat.wav     (ignored by git: music under label)
Writes bande_son.fichier and prints its length, level and where the score's marks fall in the source.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SCORE = ROOT / "music" / "score.json"
SR = 44100
FADE_IN_S = 0.005   # the TikTok clip starts mid-song: a 5 ms fade-in takes the click off the first sample
FADE_OUT_S = 0.05   # this only takes the last samples to zero
HIT_HOLD_S = 0.08   # fin "frappe": the last hit plays this long at full level, then dies away
HIT_FLOOR_DB = -45  # ... exponentially down to this level, then linearly to zero over the last HIT_ZERO_S
HIT_ZERO_S = 0.03


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def loudness(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    j = json.loads(out[out.rindex("{"): out.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


def write_wav(path, y, ceiling_db=None):
    """16-bit WAV; with a ceiling, the float signal goes through ffmpeg's limiter at 4x the sample rate, so the
    ceiling also holds the peaks between samples (true peak), with no auto level."""
    if ceiling_db is not None:
        lim = f"alimiter=limit={10 ** (ceiling_db / 20):.4f}:attack=3:release=60:level=disabled:latency=1"
        fmt, data, af = "f32le", y.astype("<f4").tobytes(), ["-af", f"aresample={4 * SR}:resampler=soxr,{lim},aresample={SR}:resampler=soxr"]
    else:
        fmt, data, af = "s16le", (np.clip(y, -1, 1) * 32767).astype("<i2").tobytes(), []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", fmt, "-ar", str(SR), "-ac", "2", "-i", "-", *af,
                    "-c:a", "pcm_s16le", str(path)], input=data, check=True)


def main(src_path):
    b = json.loads(SCORE.read_text())["bande_son"]
    s0, end = b.get("debut_source_s", 0.0), b["fin_s"]
    n = int(round(end * SR))
    src = decode(src_path)
    x = src[int(round(s0 * SR)):][:n]
    x = np.concatenate([x, np.zeros((max(n - len(x), 0), 2))])

    env = np.ones(n)
    k_in, k_out = int(FADE_IN_S * SR), int(FADE_OUT_S * SR)
    env[:k_in] = np.linspace(0, 1, k_in)
    env[-k_out:] = np.linspace(1, 0, k_out)
    if b.get("fin") == "frappe":
        t = np.arange(n) / SR
        t_hold, t_zero = b["derniere_frappe_s"] + HIT_HOLD_S, b["silence_des_s"]
        tau = (t_zero - HIT_ZERO_S - t_hold) / np.log(10 ** (-HIT_FLOOR_DB / 20))
        tail = np.exp(-np.clip(t - t_hold, 0, None) / tau)
        tail *= np.clip((t_zero - t) / HIT_ZERO_S, 0, 1)
        env *= tail
    y = x * env[:, None]
    tail_db = 20 * np.log10(np.abs(y[-int(0.1 * SR):]).max() + 1e-12)

    out = ROOT / b["fichier"]
    tmp = out.with_suffix(".tmp.wav")
    write_wav(tmp, y)
    lufs, tp = loudness(tmp)
    tmp.unlink()
    gain_db, ceiling = -14.0 - lufs, None
    if tp + gain_db > -1.0:
        # the limiter takes a little loudness off and the 16-bit file can still pass its ceiling between samples:
        # a few passes bring the level back to -14 LUFS and the ceiling down until the true peak holds under -1 dBTP
        ceiling = -1.5
        for _ in range(8):
            write_wav(out, y * 10 ** (gain_db / 20), ceiling)
            lufs2, tp2 = loudness(out)
            if tp2 <= -1.0 and abs(lufs2 + 14.0) <= 0.1:
                break
            if tp2 > -1.0:
                ceiling -= tp2 + 1.0 + 0.1
            gain_db += -14.0 - lufs2
    else:
        write_wav(out, y * 10 ** (gain_db / 20))
    limit = ceiling is not None
    gain = 10 ** (gain_db / 20)
    lufs2, tp2 = loudness(out)

    print(f"{b['fichier']} : {n / SR:.2f} s, la source de {s0:.2f} s à {s0 + end:.2f} s, telle quelle · "
          f"gain {20 * np.log10(gain):+.1f} dB{f' + limiteur à {ceiling:.1f} dBFS' if limit else ''} · {lufs2:.1f} LUFS, crête {tp2:.1f} dBTP")
    print(f"  source : {len(src) / SR:.2f} s ; ce qui reste après {s0 + end:.2f} s n'est pas dans le film")
    print(f"  dernière 0,1 s du film : crête {tail_db:.0f} dBFS avant réglage du niveau")
    for r in b["relances"]:
        print(f"  relance {r['t']:.3f} s (mesure {r['mesure']}) : {r['sur']}")
    if b.get("fin") == "frappe":
        print(f"  fin : dernière frappe {b['derniere_frappe_s']:.3f} s, silence dès {b['silence_des_s']:.3f} s, film à {end:.2f} s")
    else:
        print(f"  fin : celle de la source, film à {end:.2f} s")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
