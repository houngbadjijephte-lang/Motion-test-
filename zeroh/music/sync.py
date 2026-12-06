"""Cut La Fève, "FINIS-LES", to the ZEROH MOVA film (30 s, 9:16).

Source: the clip the brand sent (a TikTok screen recording of the song, 58.6 s, AAC 44.1 kHz), stored as
../assets/song/finis-les-excerpt.wav (48 kHz stereo; not committed: it is the label's recording).
The clip starts at 0:07 of the song; its music stops at 55.4 s.

Measured on the clip: 144 BPM, beats at 0.3655 + k * 0.41665 s (every 808 attack lands within 5 ms of the grid).
Bars of four beats start on k = 0, 4, 8...; the beat runs in two-bar phrases (k = 0, 8, 16...).
Up to beat 64 the 808 holds its breath before some phrases (just before beats 24, 40 and 64).
From beat 64 (27.031 s in the clip, 0:34 in the song) the 808 plays on every bar: the beat opens up.

The film takes the clip from 8.031 s (0:15 of the song), so that beat 64 lands on 19.000 s, the manifesto's
strong beat. Film time of beat k: b(k) = 19.0 + (k - 64) * 0.41665.

On the song, from the storyboard:
  0 -> 2.333   the song comes in low-passed while the figure draws itself; it opens on the 808 at 2.333 (beat 24),
               when the floor opens orange
  15.666 -> 18.166  the manifesto: the song closes little by little (low-pass) under a soft riser
  18.166 -> 18.583  one beat of silence; the song comes back on « échouer. » (beat 63), the 808 drops at 19.0
  28.582 -> 30.0    the song fades out after the CTA press (beat 86, 28.166)
A few sounds on the picture: whooshes on the whip pan, the night band and the dive into the O; a click on the button.

Writes:  ../assets/music.wav  (48 kHz, 16-bit, -14 LUFS, true peak <= -1 dBTP)
         ../assets/sfx.wav  (the sounds on the picture alone, at their level in the film)
         score.json  (grid, shots, cues, in film seconds)
Run:     python3 sync.py
"""

import json
import os

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, lfilter, resample_poly, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "assets", "song", "finis-les-excerpt.wav")
SR = 48000
P = 0.41665  # one beat, s
PHASE = 0.3655  # beat 0 in the clip
DROP_BEAT = 64
FILM_DROP = 19.0
START = PHASE + DROP_BEAT * P - FILM_DROP  # 8.031 s into the clip
DUR = 30.0
N = int(round(DUR * SR))
rng = np.random.default_rng(20261206)


def b(k):
    """Film time of beat k of the clip (fractions allowed: 0.5 = an eighth note)."""
    return round(FILM_DROP + (k - DROP_BEAT) * P, 4)


SHOTS = [  # (name, start, end) in film seconds
    ("1 La figure", 0.0, b(25)),
    ("2 Zéro excuse", b(25), b(32)),
    ("3 Zéro doute", b(32), b(40)),
    ("4 Les couleurs", b(40), b(46)),
    ("5 La bande", b(46), b(56)),
    ("6 Le manifeste", b(56), b(64)),
    ("7 Les figures", b(64), b(72)),
    ("8 I feel the Zeroh", b(72), b(80)),
    ("9 Zeroh Mova", b(80), DUR),
]
CUES = {
    "intro": [0.0, b(24)],  # low-passed song, opens on the 808
    "floorOpen": b(24),
    "zeroExcuse": [b(26), b(27)],
    "whip": [b(31), b(32)],
    "zeroDoute": [b(34), b(35)],
    "pipette": [b(38), b(40)],  # in the 808's breath
    "bands": [b(k) for k in range(40, 46)],
    "drain": [b(45.5), b(46)],
    "strip": [b(k) for k in range(46, 55)],
    "night": [b(55), b(56)],
    "close": [b(56), b(62)],
    "words": [b(57 + 0.5 * j) for j in range(10)],
    "silence": [b(62), b(63)],
    "echouer": b(63),
    "drop": b(64),
    "figures": [b(64 + 0.5 * j) for j in range(8)],
    "logoCenter": b(68),
    "tee": [b(70), b(72)],
    "slogan": [b(72), b(73), b(74)],
    "cities": [b(k) for k in range(74, 79)],
    "colours": [b(k) for k in range(75, 80)],
    "trio": b(78),
    "allOrange": b(79),
    "dive": [b(79), b(80)],
    "out": b(80),
    "redraw": [b(80), b(81)],
    "zeroh": b(81),
    "mova": b(82),
    "tagline": b(83),
    "cta": b(84),
    "press": b(86),
    "fade": [b(87), DUR],
}


# ---------------------------------------------------------------- helpers (as in wura/music/compose.py)
def tt(n):
    return np.arange(n) / SR


def noise(n):
    return rng.standard_normal(n)


def lp(x, fc, order=2):
    return sosfilt(butter(order, min(fc, SR * 0.45), "low", fs=SR, output="sos"), x, axis=0)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x, axis=0)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, SR * 0.45)], "band", fs=SR, output="sos"), x, axis=0)


def _static(x, kind, fc):
    if kind == "band":
        return bp(x, fc / 1.5, fc * 1.5)
    return sosfilt(butter(2, fc, kind, fs=SR, output="sos"), x, axis=0)


def sweep_filter(x, kind, fcs, bands=16):
    """Time-varying filter: a bank of static filters, crossfaded along log(fc)."""
    fcs = np.clip(np.asarray(fcs, float)[: len(x)], 40, SR * 0.4)
    lo, hi = fcs.min(), fcs.max()
    if hi / lo < 1.02:
        return _static(x, kind, float(np.median(fcs)))
    cs = np.geomspace(lo, hi, bands)
    pos = np.interp(np.log(fcs), np.log(cs), np.arange(bands))
    i0 = np.clip(np.floor(pos).astype(int), 0, bands - 2)
    w = pos - i0
    if x.ndim == 2:
        w = w[:, None]
    bank = [_static(x, kind, c) for c in cs]
    y = np.zeros_like(x)
    for k in range(bands - 1):
        m = i0 == k
        if m.any():
            y[m] = bank[k][m] * (1 - w[m]) + bank[k + 1][m] * w[m]
    return y


def pan_sweep(x, p0, p1):
    p = np.linspace(p0, p1, len(x))
    return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], axis=1) * 1.414


def place(bus, sig, t, gain=1.0):
    if sig.ndim == 1:
        sig = np.stack([sig, sig], axis=1)
    i = int(round(t * SR))
    j = min(N, i + len(sig))
    if i < N:
        bus[i:j] += sig[: j - i] * gain


def whoosh(dur, lo, hi, tail, p0=0.7, p1=-0.7):
    """Rising band-passed noise whose peak lands at the end of `dur`; returns (stereo, peak index)."""
    n = int(SR * (dur + tail))
    t = tt(n)
    rise = np.clip(t / dur, 0, 1) ** 2.4
    fall = np.exp(-np.maximum(t - dur, 0) / (tail / 3))
    fc = lo * (hi / lo) ** np.clip(t / dur, 0, 1)
    x = sweep_filter(noise(n), "band", fc) * rise * fall
    return pan_sweep(x, p0, p1) * 1.4, int(dur * SR)


def click():
    """The button under a finger: a short plastic tick over a low thump."""
    n = int(SR * 0.35)
    t = tt(n)
    tick = bp(noise(n), 2500, 9000) * np.exp(-t / 0.002) + np.sin(2 * np.pi * 1900 * t) * np.exp(-t / 0.006) * 0.5
    thump = np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.09)
    return tick * 0.8 + thump * 0.7


def ramp(points):
    """Piecewise-linear gain over the film from (time, gain) points."""
    ts, gs = zip(*points)
    return np.interp(tt(N), ts, gs)


def true_peak(x):
    return np.max(np.abs(resample_poly(x, 4, 1, axis=0)))


def limit(x, ceiling):
    look = int(SR * 0.003)
    peak = maximum_filter1d(np.max(np.abs(x), axis=1), size=2 * look + 1)
    gain = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    smooth = lfilter([1 - 0.999], [1, -0.999], gain - 1) + 1
    return x * np.minimum(gain, smooth)[:, None]


# ---------------------------------------------------------------- the song
sr, src = wavfile.read(SRC)
assert sr == SR, sr
src = src.astype(float) / 32768
meter = pyln.Meter(SR)
src *= 10 ** ((-16.0 - meter.integrated_loudness(src[: int(55 * SR)])) / 20)  # headroom for the sounds
i0 = int(round(START * SR))
song = src[i0: i0 + N].copy()
assert len(song) == N
xf = int(0.006 * SR)  # crossfade between a filtered and the dry song


def splice(dry, wet, a, c):
    """Replace dry[a:c] by wet (same length), with short crossfades at both ends."""
    out = dry.copy()
    out[a:c] = wet
    k = np.linspace(0, 1, xf)[:, None]
    if a > 0:
        out[a: a + xf] = dry[a: a + xf] * (1 - k) + wet[:xf] * k
    out[c - xf: c] = wet[-xf:] * (1 - k) + dry[c - xf: c] * k  # dry again by c
    return out


# intro: low-passed from 350 Hz up to 4.5 kHz, a little thinner at the bottom, faded in; dry on the 808 (beat 24)
a, c = 0, int(round(CUES["intro"][1] * SR))
u = np.arange(c) / c
fc = 350 * (4500 / 350) ** (u ** 1.6)
intro = sweep_filter(hp(song[a:c], 140), "low", fc) * 1.25
song = splice(song, intro, a, c)
fi = int(0.3 * SR)
song[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]

# manifesto: the song closes from 16 kHz down to 900 Hz, then one beat of silence; dry again on « échouer. »
a, c = int(round(CUES["close"][0] * SR)), int(round(CUES["close"][1] * SR))
u = np.arange(c - a) / (c - a)
fc = 16000 * (900 / 16000) ** (u ** 1.3)
closed = sweep_filter(song[a:c], "low", fc) * np.linspace(1.0, 0.85, c - a)[:, None]
song = splice(song, closed, a, c)

# ---------------------------------------------------------------- sounds on the picture
fx = np.zeros((N, 2))
w, pk = whoosh(P, 380, 5200, 0.35)  # whip pan, shots 2 -> 3
place(fx, w, CUES["whip"][1] - pk / SR, gain=0.22)
w, pk = whoosh(P, 300, 3800, 0.3, p0=0.6, p1=-0.6)  # the night band, shots 5 -> 6
place(fx, w, CUES["night"][1] - pk / SR, gain=0.16)
r0, r1 = b(58), CUES["silence"][0]  # riser under the manifesto, cut by the silence
n = int(round((r1 - r0) * SR))
u = tt(n) / (r1 - r0)
rz = sweep_filter(noise(n), "band", 500 * (7000 / 500) ** u) * u ** 2.2
place(fx, np.stack([rz, rz], axis=1), r0, gain=0.12)
w, pk = whoosh(P, 250, 7000, 0.4, p0=0.0, p1=0.0)  # the dive through the O, shots 8 -> 9
place(fx, w, CUES["dive"][1] - pk / SR, gain=0.26)
place(fx, click(), CUES["press"], gain=0.42)

# ---------------------------------------------------------------- mix
mix = song + fx
s0, s1 = CUES["silence"]
g = ramp([(0, 1), (s0 - 0.004, 1), (s0, 0), (s1 - 0.004, 0), (s1, 1),
          (CUES["fade"][0], 1), (DUR, 0)])
f0 = CUES["fade"][0]  # equal-power fade-out at the end
m = tt(N) >= f0
g[m] = np.cos(np.linspace(0, np.pi / 2, m.sum())) ** 2
mix *= g[:, None]
mix = hp(mix, 25, 2)

mix = np.tanh(mix * 1.1) / 1.1
gain = 1.0  # the loudness gain the mix gets, for the sounds-only track below
for _ in range(4):
    lufs = meter.integrated_loudness(mix)
    gi = 10 ** ((-14.0 - lufs) / 20)
    mix *= gi
    gain *= gi
    mix = limit(mix, 10 ** (-1.6 / 20))
tp = 20 * np.log10(true_peak(mix))
if tp > -1.0:
    gi = 10 ** ((-1.05 - tp) / 20)
    mix *= gi
    gain *= gi
lufs = meter.integrated_loudness(mix)
tp = 20 * np.log10(true_peak(mix))

out = os.path.join(HERE, "..", "assets", "music.wav")
wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))

# the sounds alone, at their level in the film (for the version without the song: the song is added in the app)
sfx = limit(hp(fx * g[:, None], 25, 2) * gain, 10 ** (-1.6 / 20))
wavfile.write(os.path.join(HERE, "..", "assets", "sfx.wav"), SR, (np.clip(sfx, -1, 1) * 32767).astype(np.int16))
score = {
    "song": "La Fève, FINIS-LES",
    "source": "assets/song/finis-les-excerpt.wav (TikTok clip, from 0:07 of the song)",
    "excerptStart": round(START, 4), "songStart": "0:15", "bpm": round(60 / P, 3), "beat": P, "bar": 4 * P,
    "beatOfFilm": "b(k) = 19.0 + (k - 64) * beat",
    "downbeats": [b(k) for k in range(20, 92, 4)],
    "phrases": [b(k) for k in range(24, 92, 8)],
    "shots": [[n_, round(s_, 4), round(e_, 4)] for n_, s_, e_ in SHOTS],
    "cues": CUES, "duration": DUR, "lufs": round(lufs, 2), "truePeak": round(tp, 2),
}
with open(os.path.join(HERE, "score.json"), "w") as fh:
    json.dump(score, fh, ensure_ascii=False, indent=1)
print(f"music.wav  {DUR:.1f}s  from {START:.3f}s of the clip  integrated {lufs:.1f} LUFS  true peak {tp:.2f} dBTP")
