"""Cut Asake, "Lonely At The Top" to the film, in two versions that share the same picture.

Source: the excerpt the brand sent (a TikTok lyric video, 61 s, AAC 128 kb/s), stored as
../assets/song/lonely-at-the-top-excerpt.wav (48 kHz stereo; not committed: it is the label's recording).

Measured on the excerpt: 105 BPM, beats at 0.1305 + k * 60/105 s. From 0 to 2.988 s there is no bass: a breath,
with the hook "lonely at the top" sung over it; the bass and the kick drop at 2.988 s, on a downbeat.

  montee   the excerpt from 0.000 s: the logo builds over the breath; the beat drops on the first cut (2.988 s)
  directe  the excerpt from 2.286 s (one bar later): the beat drops at 0.702 s, as the logo's dot lands
           A whole bar of offset keeps every cut of the picture on the same beat and bar in both versions.

Film grid (film seconds, both versions): beat 0.5714 s, bar 2.2857 s, downbeats at 2.988 + k * 2.2857;
14 bars after the logo, so the film lasts 34.988 s.

On top of the song, the poster's sounds from the bible:
  six felt-marker strikes on the half-beats of bar 13 (30.416 -> 31.845 s), each a whole tone higher, the song
  ducked 6 dB under them; the song stops on the last strike and holds its breath; it comes back on the stamp
  (PARIS SOLD OUT) at 32.702 s and fades out by the end.

Writes:  ../assets/music-montee.wav, ../assets/music-directe.wav  (48 kHz, 16-bit, -14 LUFS, true peak <= -1 dBTP)
         ../assets/music-sans.wav  (the strikes and the stamp alone, at their level in the montee mix)
         score.json  (grid, shot times, cues)
Run:     python3 sync.py
"""

import json
import os

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, fftconvolve, lfilter, resample_poly, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "assets", "song", "lonely-at-the-top-excerpt.wav")
SR = 48000
BPM = 105
BEAT = 60 / BPM
BAR = 4 * BEAT
PHASE = 0.1305  # first beat of the excerpt
DROP = PHASE + 5 * BEAT  # 2.988: bass and kick drop, a downbeat
DUR = DROP + 14 * BAR  # 34.988
N = int(round(DUR * SR))
OFFSETS = {"montee": 0.0, "directe": BAR}
rng = np.random.default_rng(20261205)


def bar(i, beat=0.0):
    """Film time of bar i (1 = the first bar after the logo) plus beats."""
    return DROP + (i - 1) * BAR + beat * BEAT


SHOTS = [  # (name, start, end) in film seconds
    ("1 Logo", 0.0, bar(1)),
    ("2 Introducing", bar(1), bar(2)),
    ("3 Engine Bag", bar(2), bar(4)),
    ("4 Les vues", bar(4), bar(6)),
    ("5 Les pales", bar(6), bar(7)),
    ("6 La carte", bar(7), bar(8)),
    ("7 World Tour", bar(8), bar(11)),
    ("8 Choose your city", bar(11), bar(12)),
    ("9 L'affiche", bar(12), DUR),
]
CITIES = ["Toronto", "Montréal", "New York", "Washington", "Atlanta", "Miami",
          "Paris", "Cotonou", "Abidjan", "Seoul"]
CUES = {
    "logoBeats": [round(PHASE + k * BEAT, 4) for k in range(5)],  # 0.131 0.702 1.273 1.845 2.416
    "drop": round(DROP, 4),
    "views": [round(bar(4, k), 4) for k in range(8)],
    "night": [round(bar(6, k), 4) for k in range(4)],  # the four views with the blades turning
    "cities": [round(bar(8, k), 4) for k in (0, 1, 2, 3, 4, 5, 7, 8, 9, 10)],  # Paris after the long crossing
    "plunge": [round(bar(11, 2), 4), round(bar(12), 4)],
    "posterCut": round(bar(12), 4),
    "posterFull": round(bar(12, 3), 4),
    "strikes": [round(bar(13, k * 0.5), 4) for k in range(6)],
    "strikeDur": 0.15,
    "silence": [round(bar(13, 2.5), 4), round(bar(14), 4)],
    "stamp": round(bar(14), 4),
    "end": round(DUR, 4),
}


# ---------------------------------------------------------------- the two sounds, as in compose.py
def tt(n):
    return np.arange(n) / SR


def noise(n):
    return rng.standard_normal(n)


def lp(x, fc, order=2):
    return sosfilt(butter(order, min(fc, SR * 0.45), "low", fs=SR, output="sos"), x, axis=0)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, SR * 0.45)], "band", fs=SR, output="sos"), x, axis=0)


def pan_sweep(x, p0, p1):
    p = np.linspace(p0, p1, len(x))
    return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], axis=1) * 1.414


def squeak(k, dur=0.15):
    """A felt marker drawn across paper: a raspy friction squeal, one whole tone higher per city."""
    n = int(SR * (dur + 0.04))
    t = tt(n)
    u = np.clip(t / dur, 0, 1)
    base = 1180 * 2 ** (2 * k / 12)
    jit = lp(noise(n), 40) * 0.6
    f = base * (0.95 + 0.1 * u) * (1 + 0.018 * np.sin(2 * np.pi * 31 * t) + 0.012 * jit)
    ph = np.cumsum(f) / SR
    pulse = (np.mod(ph, 1.0) < 0.22).astype(float) - 0.22
    tone = bp(pulse, base * 0.7, base * 2.6)
    scratch = bp(noise(n), 2500, 9000) * (0.6 + 0.4 * np.sin(2 * np.pi * f * t) ** 2)
    e = np.clip(t / 0.006, 0, 1) * (1 - 0.25 * u) * np.exp(-np.maximum(t - dur, 0) / 0.008)
    tap = bp(noise(n), 400, 3000) * np.exp(-t / 0.004) * 0.8
    return (tone * 1.2 + scratch * 0.35) * e + tap


def stamp():
    """A rubber stamp hitting paper on a table: dull, close, short."""
    n = int(SR * 0.6)
    t = tt(n)
    body = np.sin(2 * np.pi * np.cumsum(52 + 70 * np.exp(-t / 0.018)) / SR) * np.exp(-t / 0.11)
    wood = np.sin(2 * np.pi * 182 * t) * np.exp(-t / 0.05) + 0.6 * np.sin(2 * np.pi * 431 * t) * np.exp(-t / 0.03)
    knock = bp(noise(n), 180, 1100) * np.exp(-t / 0.018)
    slap = bp(noise(n), 900, 3500) * np.exp(-t / 0.005) * 0.35
    return lp(np.tanh(1.6 * (body + 0.45 * wood + 0.9 * knock + slap)), 2600)


def room():
    r = np.random.default_rng(3)
    n = int(SR * 0.5)
    ir = r.standard_normal((n, 2)) * np.exp(-tt(n) / 0.08)[:, None]
    ir = lp(ir, 4000)
    ir[: int(SR * 0.015)] = 0
    return ir / np.sqrt(np.sum(ir ** 2) / 2)


def place(bus, sig, t, gain=1.0):
    if sig.ndim == 1:
        sig = np.stack([sig, sig], axis=1)
    i = int(round(t * SR))
    j = min(N, i + len(sig))
    bus[i:j] += sig[: j - i] * gain


def with_room(sig, ir, wet=0.15):
    st = sig if sig.ndim == 2 else np.stack([sig, sig], axis=1)
    w = np.stack([fftconvolve(st[:, c], ir[:, c]) for c in range(2)], axis=1)
    out = np.zeros_like(w)
    out[: len(st)] += st
    return out + w * wet


# ---------------------------------------------------------------- mix
def true_peak(x):
    return np.max(np.abs(resample_poly(x, 4, 1, axis=0)))


def limit(x, ceiling):
    look = int(SR * 0.003)
    peak = maximum_filter1d(np.max(np.abs(x), axis=1), size=2 * look + 1)
    gain = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    smooth = lfilter([1 - 0.999], [1, -0.999], gain - 1) + 1
    return x * np.minimum(gain, smooth)[:, None]


def ramp_env(points):
    """Piecewise-linear gain over the film from (time, gain) points."""
    t = np.arange(N) / SR
    ts, gs = zip(*points)
    return np.interp(t, ts, gs)


sr, src = wavfile.read(SRC)
assert sr == SR
src = src.astype(float) / 32768
meter = pyln.Meter(SR)
src *= 10 ** ((-16.0 - meter.integrated_loudness(src[: int(58 * SR)])) / 20)  # headroom for the effects

ir = room()
fx = np.zeros((N, 2))
for k, t0 in enumerate(CUES["strikes"]):
    place(fx, with_room(pan_sweep(squeak(k, CUES["strikeDur"]), -0.35, 0.35), ir, 0.15), t0, gain=0.3)
place(fx, with_room(stamp(), ir, 0.2), CUES["stamp"], gain=0.62)

s0, s1 = CUES["strikes"][0], CUES["strikes"][-1]
g_duck = ramp_env([(0, 1), (s0 - 0.05, 1), (s0, 0.5), (s1, 0.5), (s1 + 0.01, 0.0),
                   (CUES["stamp"] - 0.001, 0.0), (CUES["stamp"], 1.0), (DUR - 1.6, 1.0), (DUR, 0.0)])

score = {"bpm": BPM, "beat": BEAT, "bar": BAR, "drop": DROP, "duration": DUR, "offsets": OFFSETS,
         "downbeats": [round(bar(i), 4) for i in range(1, 15)], "shots": [[n, round(a, 4), round(b, 4)] for n, a, b in SHOTS],
         "cues": CUES, "cities": CITIES, "versions": {}}

GAIN = {}
for name, off in OFFSETS.items():
    i0 = int(round(off * SR))
    song = src[i0: i0 + N].copy()
    fi = int(0.03 * SR)
    song[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix = song * g_duck[:, None] + fx
    gain = 1.0
    for _ in range(3):
        k = 10 ** ((-14.0 - meter.integrated_loudness(mix)) / 20)
        mix *= k
        gain *= k
        mix = limit(mix, 10 ** (-1.6 / 20))
    tp = 20 * np.log10(true_peak(mix))
    if tp > -1.0:
        mix *= 10 ** ((-1.05 - tp) / 20)
        gain *= 10 ** ((-1.05 - tp) / 20)
    GAIN[name] = gain
    lufs, tp = meter.integrated_loudness(mix), 20 * np.log10(true_peak(mix))
    out = os.path.join(HERE, "..", "assets", f"music-{name}.wav")
    wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    score["versions"][name] = {"file": f"assets/music-{name}.wav", "excerptStart": off, "lufs": round(lufs, 1), "truePeak": round(tp, 2)}
    print(f"music-{name}.wav  {DUR:.3f}s  from excerpt {off:.3f}s  {lufs:.1f} LUFS  true peak {tp:.2f} dBTP")

# the film without the song (for platforms that mute it): only the six strikes and the stamp, at the level they have
# in the montee mix, so the picture's sounds stay identical when the app's own music is added on top
fxo = limit(fx * GAIN["montee"], 10 ** (-1.6 / 20))
out = os.path.join(HERE, "..", "assets", "music-sans.wav")
wavfile.write(out, SR, (np.clip(fxo, -1, 1) * 32767).astype(np.int16))
tp = 20 * np.log10(true_peak(fxo))
score["versions"]["sans"] = {"file": "assets/music-sans.wav", "excerptStart": None, "truePeak": round(tp, 2)}
print(f"music-sans.wav  {DUR:.3f}s  strikes and stamp only  true peak {tp:.2f} dBTP")

with open(os.path.join(HERE, "score.json"), "w") as fh:
    json.dump(score, fh, ensure_ascii=False, indent=1)
