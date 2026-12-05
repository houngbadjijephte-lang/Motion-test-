"""Rights-free backup score for the JLOG FLY Engine Bag film (the film itself is cut to Asake, Lonely At The Top).

128 BPM, F minor, 30 s = 16 bars (bar 1.875 s, beat 0.46875 s). Dark fashion house: four-on-the-floor kick,
clap on 2 and 4, sixteenth hats, an 808 bass on the off-beats, a chrome FM stab, a dark pad; in the World Tour
a bell plays one note per city.

Form (picture time, seconds):
  m1-2   0.000 -  3.750  logo: pad and sub swell; each logo event has its sound (dot, stroke, outline, wings,
                         globe, J and R slams, chrome glint, lockup)
  m3     3.750 -  5.625  Introducing: filtered kick; the turbine lands on beat 3 (4.688) with a metal hit;
                         snare roll; 60 ms comma before the drop
  m4-7   5.625 - 13.125  groove A: Fm | Db | Bbm | C ; in m6-7 one whoosh per view, peaking on each beat
  m8    13.125 - 15.000  night: filtered breakdown, a shutter thump on each of the four cuts
  m9    15.000 - 16.875  the card: a glint when it lights, then a riser and a roll; 75 ms comma
  m10-12 16.875 - 22.500 groove B, World Tour: Fm | Db | Ab Eb ; a bell note on each of the 12 cities
  m13   22.500 - 24.375  Choose your city: one hit on the black flash, then the drums stop; a jet engine
                         spools up as the camera plunges into the turbine
  m14   24.375 - 26.250  impact through the poster's turbine; pull-back whoosh over 3 beats; glint at 25.781
  m15   26.250 - 28.125  six felt-marker strikes on the half-beats, each a little higher; the music stops
                         at 27.422 and holds its breath
  m16   28.125 - 30.000  stamp thud: PARIS SOLD OUT; the final chord rings out

Every hit lands one video frame (1/30 s) after the picture event it belongs to.

Writes:  ../assets/score-original.wav  (48 kHz, 16-bit stereo, -14 LUFS, true peak <= -1 dBTP)
         score.json            (beat grid and cue times for the build)
Run:     python3 compose.py
"""

import json
import os

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, fftconvolve, lfilter, resample_poly, sosfilt, sosfiltfilt

SR = 48000
DUR = 30.0
N = int(SR * DUR)
BPM = 128
BEAT = 60 / BPM
BAR = 4 * BEAT
OFF = 1 / 30
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261205)


def at(bar, beat=0.0):
    """Picture time of a bar (1-based) plus beats."""
    return (bar - 1) * BAR + beat * BEAT


# ---------------------------------------------------------------- cues (picture time)
CUES = {
    "logo": {"lift": 0.0, "dotRise": (0.40, 0.70), "stroke": (0.90, 1.32), "zip": (1.32, 1.46),
             "outline": (1.46, 1.86), "wings": (1.78, 2.04), "globe": (1.96, 2.32), "slamJ": 2.36, "slamR": 2.40,
             "glint": (2.86, 3.16), "lockup": (3.02, 3.30), "label": 3.28},
    "introducing": at(3),
    "turbineLands": at(3, 2),
    "drop": at(4),
    "words": [round(at(4, 1 + k * 0.75), 4) for k in range(9)],  # placeholder grid, set at the storyboard
    "views": [round(at(6, k), 4) for k in range(8)],
    "night": [round(at(8, k), 4) for k in range(4)],
    "card": at(9),
    "worldTour": at(10),
    "cities": [round(at(10, k), 4) for k in range(12)],
    "blackFlash": at(13),
    "plunge": (at(13, 2), at(14)),
    "posterCut": at(14),
    "pullBack": (at(14), at(14, 3)),
    "posterGlint": at(14, 3),
    "strikes": [round(at(15, k * 0.5), 4) for k in range(6)],
    "strikeDur": 0.15,
    "silence": (at(15, 2.5), at(16)),
    "stamp": at(16),
    "end": DUR,
}
CITIES = ["Toronto", "Montréal", "New York", "Washington", "Atlanta", "Miami",
          "Paris", "Lagos", "Cotonou", "Abidjan", "Accra", "Seoul"]

# (bar, chord per half-bar)
CH = {1: ("Fm", "Fm"), 2: ("Db", "Db"), 3: ("C", "C"), 4: ("Fm", "Fm"), 5: ("Db", "Db"), 6: ("Bbm", "Bbm"),
      7: ("C", "C"), 8: ("Fm", "Fm"), 9: ("Db", "C"), 10: ("Fm", "Fm"), 11: ("Db", "Db"), 12: ("Ab", "Eb"),
      13: ("C", "C"), 14: ("Fm", "Db"), 15: ("Db", "Db"), 16: ("Fm", "Fm")}
PAD = {"Fm": [53, 56, 60, 65], "Db": [49, 56, 60, 65], "Bbm": [53, 58, 61, 65], "C": [52, 55, 60, 64],
       "Ab": [51, 56, 60, 63], "Eb": [51, 55, 58, 63]}
ROOT = {"Fm": 29, "Db": 25, "Bbm": 34, "C": 24, "Ab": 32, "Eb": 27}  # 808 roots, MIDI (F1 = 29)
STAB = {"Fm": [68, 72, 77], "Db": [68, 72, 77], "Bbm": [70, 73, 77], "C": [67, 72, 76], "Ab": [68, 72, 75],
        "Eb": [67, 70, 75]}
# one bell note per city: F minor, climbing over the three bars, ending on G to lead into C
CITY_NOTES = [72, 75, 77, 80, 77, 80, 84, 85, 80, 82, 84, 79]


# ---------------------------------------------------------------- helpers
def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tt(n):
    return np.arange(n) / SR


def stereo():
    return np.zeros((N, 2))


def place(bus, sig, t, pan=0.0, gain=1.0):
    i = int(round((t + OFF) * SR))
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], axis=1)
    if i < 0:
        sig, i = sig[-i:], 0
    if i >= N or len(sig) == 0:
        return
    j = min(N, i + len(sig))
    bus[i:j] += sig[: j - i] * gain


def place_peak(bus, sig, t_peak, peak, pan=0.0, gain=1.0):
    """Place so that sample `peak` of the sound lands on t_peak."""
    place(bus, sig, t_peak - peak / SR, pan, gain)


def saw(freq, n, phase0=0.0):
    f = np.broadcast_to(np.asarray(freq, float), (n,))
    dt = f / SR
    ph = (phase0 + np.cumsum(dt)) % 1.0
    y = 2 * ph - 1
    m = ph < dt
    x = ph[m] / dt[m]
    y[m] -= x + x - x * x - 1
    m = ph > 1 - dt
    x = (ph[m] - 1) / dt[m]
    y[m] -= x * x + x + x + 1
    return y


def lp(x, fc, order=2):
    return sosfilt(butter(order, min(fc, SR * 0.45), "low", fs=SR, output="sos"), x, axis=0)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x, axis=0)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, SR * 0.45)], "band", fs=SR, output="sos"), x, axis=0)


def _static(x, kind, fc, q=1.5):
    if kind == "band":
        return bp(x, fc / q, fc * q)
    return sosfilt(butter(2, fc, kind, fs=SR, output="sos"), x, axis=0)


def sweep_filter(x, kind, fcs, bands=14, q=1.5):
    fcs = np.clip(np.asarray(fcs, float)[: len(x)], 40, SR * 0.29)
    lo, hi = fcs.min(), fcs.max()
    if hi / lo < 1.02:
        return _static(x, kind, float(np.median(fcs)), q)
    cs = np.geomspace(lo, hi, bands)
    pos = np.interp(np.log(fcs), np.log(cs), np.arange(bands))
    i0 = np.clip(np.floor(pos).astype(int), 0, bands - 2)
    w = pos - i0
    bank = [_static(x, kind, c, q) for c in cs]
    y = np.zeros_like(x)
    for k in range(bands - 1):
        m = i0 == k
        if m.any():
            y[m] = bank[k][m] * (1 - w[m]) + bank[k + 1][m] * w[m]
    return y


def env_adsr(n, a=0.005, d=0.1, s=0.7, r=0.1, hold=None):
    t = tt(n)
    hold = n / SR - r if hold is None else hold
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = np.clip((t - hold) / r, 0, 1)
    return e * (1 - rel) ** 2


def noise(n):
    return rng.standard_normal(n)


def pan_sweep(x, p0, p1):
    p = np.linspace(p0, p1, len(x))
    return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], axis=1) * 1.414


# ---------------------------------------------------------------- drums
def kick(big=False):
    n = int(SR * (1.0 if big else 0.42))
    t = tt(n)
    f = (43.7 if big else 52) + ((210 if big else 180) - 50) * np.exp(-t / (0.045 if big else 0.03))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.6 if big else 0.17))
    click = hp(noise(n), 3000) * np.exp(-t / 0.002) * 0.4
    return np.tanh(1.9 * (body + click)) * 0.9 * 0.75


def clap(bright=1.0):
    n = int(SR * 0.35)
    t = tt(n)
    e = np.zeros(n)
    for k, d in enumerate([0.0, 0.009, 0.019]):
        m = t >= d
        e[m] += np.exp(-(t[m] - d) / 0.006) * (0.8 + 0.1 * k)
    e += np.exp(-np.maximum(t - 0.024, 0) / 0.09) * (t >= 0.024) * 0.45
    snap = bp(noise(n), 1100 * bright, 4200 * bright) * e
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04) * 0.35
    return (snap + body) * 1.5


def hat(acc=1.0, open_=False):
    n = int(SR * (0.25 if open_ else 0.06))
    t = tt(n)
    x = hp(noise(n), 7500, 3)
    # a little metal: square partials
    for f in (5400, 7900, 10300):
        x += 0.12 * np.sign(np.sin(2 * np.pi * f * t))
    x = hp(x, 6000, 2)
    return x * np.exp(-t / (0.08 if open_ else 0.016)) * acc * 2.2


def ride(acc=1.0):
    n = int(SR * 0.6)
    t = tt(n)
    x = sum(np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * f * 1.47 * t)) for f in (3150, 4870, 6620))
    x = hp(x + 0.5 * noise(n), 4000) * np.exp(-t / 0.22)
    return x * acc * 0.3


def crash():
    n = int(SR * 2.6)
    t = tt(n)
    return hp(noise(n), 3200, 2) * np.exp(-t / 0.75)


# ---------------------------------------------------------------- tonal instruments
def bass808(m, dur):
    n = int(SR * (dur + 0.08))
    t = tt(n)
    f = mtof(m) * (1 + 0.3 * np.exp(-t / 0.02))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph)
    e = env_adsr(n, a=0.002, d=0.35, s=0.75, r=0.06, hold=dur)
    return np.tanh(3.2 * x * e) * 0.8 * 0.55


def stab(notes, dur=0.22):
    """Chrome stab: FM with an inharmonic ratio, bright attack that closes fast."""
    n = int(SR * (dur + 0.25))
    t = tt(n)
    out = np.zeros(n)
    for m in notes:
        f = mtof(m)
        idx = 2.6 * np.exp(-t / 0.05) + 0.25
        out += np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 3.5 * t))
        out += 0.5 * np.sin(2 * np.pi * f * 1.004 * t + idx * 0.6 * np.sin(2 * np.pi * f * 2.0 * t))
    e = env_adsr(n, a=0.002, d=0.08, s=0.35, r=0.12, hold=dur)
    return lp(out * e / len(notes), 7000) * 1.5


def bell(m, dur, vel=1.0):
    n = int(SR * (dur + 0.9))
    t = tt(n)
    f = mtof(m)
    idx = 1.8 * np.exp(-t / 0.2) + 0.3
    tone = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 2 * f * t))
    tine = np.sin(2 * np.pi * f * t + 2.2 * np.exp(-t / 0.03) * np.sin(2 * np.pi * 7 * f * t)) * np.exp(-t / 0.05)
    e = env_adsr(n, a=0.002, d=0.45, s=0.35, r=0.3, hold=dur)
    return (tone * 0.8 + tine * 0.3) * e * vel * 1.55


def pluck(m):
    n = int(SR * 0.35)
    t = tt(n)
    x = saw(mtof(m), n) * 0.6 + saw(mtof(m) * 1.004, n) * 0.4
    x = sweep_filter(x, "low", 3400 * (0.25 + 0.75 * np.exp(-t / 0.025)), bands=8)
    return x * np.exp(-t / 0.1) * 1.3


def supersaw(notes, dur, cutoff, voices=5, detune=0.14, release=0.35, attack=0.04):
    n = int(SR * (dur + release))
    out = np.zeros((n, 2))
    for m in notes:
        for v in range(voices):
            spread = (v - (voices - 1) / 2) / ((voices - 1) / 2)
            f = mtof(m) * 2 ** (detune * spread / 12)
            x = saw(f, n, phase0=rng.uniform())
            pan = spread * 0.85
            out[:, 0] += x * np.cos((pan + 1) * np.pi / 4)
            out[:, 1] += x * np.sin((pan + 1) * np.pi / 4)
    out /= len(notes) * voices ** 0.5
    if np.ndim(cutoff) == 0:
        out = lp(out, cutoff, 2)
    else:
        out = np.stack([sweep_filter(out[:, c], "low", cutoff) for c in range(2)], axis=1)
    e = env_adsr(n, a=attack, d=0.6, s=0.85, r=release, hold=dur)
    return out * e[:, None] * 2.0


def sub(m, dur, decay=0.9):
    n = int(SR * dur)
    t = tt(n)
    f = mtof(m) * (1 + 1.2 * np.exp(-t / 0.05))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay) * 0.55


# ---------------------------------------------------------------- sound effects
def whoosh(dur, lo, hi, tail, p0=0.6, p1=-0.6, q=1.5):
    """Band noise sweeping lo -> hi into its peak at `dur`, then a tail. Returns (stereo, peak index)."""
    n = int(SR * (dur + tail))
    t = tt(n)
    rise = np.clip(t / dur, 0, 1) ** 2.2
    fall = np.exp(-np.maximum(t - dur, 0) / max(tail / 3, 1e-3))
    fc = lo * (hi / lo) ** np.clip(t / dur, 0, 1)
    x = sweep_filter(noise(n), "band", fc, q=q) * rise * fall
    return pan_sweep(x, p0, p1) * 1.4, int(dur * SR)


def pullback(dur):
    """Z backward: loud at once, falling in pitch and level as the camera recedes."""
    n = int(SR * dur)
    u = tt(n) / dur
    fc = 4200 * (260 / 4200) ** (u ** 0.6)
    x = sweep_filter(noise(n), "band", fc) * (1 - u) ** 1.6 * np.clip(u / 0.03, 0, 1)
    return pan_sweep(x, 0.0, 0.0) * 1.3


def glint(dur=0.3, base=96):
    """Chrome light sweeping across metal: fast rising sparkle, left to right."""
    n = int(SR * (dur + 0.5))
    out = np.zeros(n)
    notes = [base, base + 3, base + 7, base + 10, base + 12, base + 15]
    for k, m in enumerate(notes):
        t0 = int(k * dur / len(notes) * SR)
        b = bell(m, 0.05, vel=0.5 + 0.1 * k)
        j = min(n, t0 + len(b))
        out[t0:j] += b[: j - t0]
    t = tt(n)
    shh = sweep_filter(noise(n), "band", 5000 * 2 ** np.clip(t / dur, 0, 1), q=1.3)
    shh *= np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return pan_sweep(hp(out * 0.5 + shh * 0.35, 2500), -0.6, 0.6)


def clang():
    """The real turbine landing: inharmonic metal partials over a low thump."""
    n = int(SR * 1.4)
    t = tt(n)
    f0 = 174.6
    x = np.zeros(n)
    for r, a, d in [(1, 1.0, 0.5), (2.76, 0.6, 0.3), (5.40, 0.4, 0.18), (8.93, 0.25, 0.1), (13.3, 0.15, 0.05)]:
        x += a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t / d)
    x += bp(noise(n), 1500, 6000) * np.exp(-t / 0.006) * 0.8
    th = np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.12)
    return x * 0.35 + th


def slam():
    """J and R hitting their place: a short, tight, metallic punch."""
    n = int(SR * 0.5)
    t = tt(n)
    th = np.sin(2 * np.pi * np.cumsum(55 + 160 * np.exp(-t / 0.015)) / SR) * np.exp(-t / 0.1)
    snap = bp(noise(n), 1800, 7000) * np.exp(-t / 0.012)
    metal = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / 0.08) for f in (870, 1390, 2210)) * 0.15
    return np.tanh(1.5 * (th + snap * 0.6 + metal))


def rise_blip(dur):
    """The dot rising: a soft sine that glides up and lands."""
    n = int(SR * (dur + 0.15))
    t = tt(n)
    u = np.clip(t / dur, 0, 1)
    f = 260 * (3.0 ** (1 - (1 - u) ** 3))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    e = np.clip(t / 0.03, 0, 1) * np.exp(-np.maximum(t - dur, 0) / 0.05)
    return lp(x * e, 3000)


def shimmer(dur, lo=3000, hi=9000):
    """The outline being drawn: a thin, bright, rising hiss with sparkles."""
    n = int(SR * dur)
    t = tt(n)
    u = t / dur
    x = sweep_filter(noise(n), "band", lo * (hi / lo) ** u, q=1.25) * np.sin(np.pi * u) ** 1.5
    sp = np.zeros(n)
    for k in range(14):
        i = int(rng.uniform(0, 0.9) * n)
        m = 96 + rng.integers(0, 12)
        b = np.sin(2 * np.pi * mtof(m) * tt(min(n - i, int(0.06 * SR)))) * np.exp(-tt(min(n - i, int(0.06 * SR))) / 0.015)
        sp[i:i + len(b)] += b * 0.3
    return x + sp


def swell(dur, m=41):
    """Wings filling: a low, rising swell."""
    n = int(SR * (dur + 0.25))
    t = tt(n)
    u = np.clip(t / dur, 0, 1)
    x = saw(mtof(m) * (1 + 0.5 * u), n) + saw(mtof(m + 12) * (1 + 0.5 * u), n) * 0.4
    x = sweep_filter(x, "low", 200 * (8 ** u), bands=8)
    return x * u ** 1.5 * np.exp(-np.maximum(t - dur, 0) / 0.08)


def bloom():
    """The globe growing with a slight overshoot: a round low pop."""
    n = int(SR * 0.7)
    t = tt(n)
    f = 98 * (1 + 0.6 * (1 - np.exp(-t / 0.08))) * (1 - 0.08 * np.exp(-((t - 0.25) / 0.06) ** 2))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.clip(t / 0.01, 0, 1) * np.exp(-t / 0.22)
    return x + 0.2 * bell(77, 0.2, 0.6)[:n]


def shutter():
    """A night clip cutting in: a soft film-gate clack with a low body."""
    n = int(SR * 0.3)
    t = tt(n)
    k = bp(noise(n), 900, 3500) * (np.exp(-t / 0.004) + 0.6 * np.exp(-np.maximum(t - 0.018, 0) / 0.004) * (t > 0.018))
    th = np.sin(2 * np.pi * np.cumsum(70 + 80 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.09)
    return k * 0.6 + th


def jet(dur):
    """A jet engine spooling up: a rising whine with its harmonics over a growing roar."""
    n = int(SR * dur)
    t = tt(n)
    u = t / dur
    f = 220 * (11 ** (u ** 1.7))
    ph = 2 * np.pi * np.cumsum(f) / SR
    whine = np.sin(ph) * 0.5 + np.sin(2.01 * ph) * 0.3 + np.sin(3.03 * ph) * 0.15 + np.sin(4.97 * ph) * 0.08
    roar = sweep_filter(noise(n), "low", 250 * (12 ** u), bands=10)
    e = u ** 1.4
    return (whine * 0.55 + roar * 0.9) * e


def squeak(k, dur=0.15):
    """A felt marker drawn across paper: a raspy friction squeal, one whole tone higher per city."""
    n = int(SR * (dur + 0.04))
    t = tt(n)
    u = np.clip(t / dur, 0, 1)
    base = 1180 * 2 ** (2 * k / 12)
    jit = lp(noise(n), 40) * 0.6
    f = base * (0.95 + 0.1 * u) * (1 + 0.018 * np.sin(2 * np.pi * 31 * t) + 0.012 * jit)
    ph = np.cumsum(f) / SR
    # stick-slip: a buzzy pulse train at the squeal pitch, band-passed around its first two partials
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
    wood = (np.sin(2 * np.pi * 182 * t) * np.exp(-t / 0.05) + 0.6 * np.sin(2 * np.pi * 431 * t) * np.exp(-t / 0.03))
    knock = bp(noise(n), 180, 1100) * np.exp(-t / 0.018)
    slap = bp(noise(n), 900, 3500) * np.exp(-t / 0.005) * 0.35
    return lp(np.tanh(1.6 * (body + 0.45 * wood + 0.9 * knock + slap)), 2600)


def reverb_ir(seconds=1.8, decay=0.45, seed=7, bright=6000):
    r = np.random.default_rng(seed)
    n = int(SR * seconds)
    t = tt(n)
    ir = r.standard_normal((n, 2)) * np.exp(-t / decay)[:, None]
    ir = lp(ir, bright, 2)
    ir[: int(SR * 0.015)] = 0
    return ir / np.sqrt(np.sum(ir ** 2) / 2)


# ---------------------------------------------------------------- arrangement
drums, inst, fx, verb, dly, dry = stereo(), stereo(), stereo(), stereo(), stereo(), stereo()
# `dry` carries the strikes and the stamp: it skips the breath-hold gate and the long reverb
kicks = []
score = {"bpm": BPM, "beat": BEAT, "bar": BAR, "bars": [], "cues": CUES, "cities": CITIES}


def groove(bar, sec):
    s0 = at(bar)
    c1, c2 = CH[bar]
    for b in range(4):
        t0 = s0 + b * BEAT
        place(drums, kick(), t0, gain=0.78)
        kicks.append(t0)
    for b in (1, 3):
        place(drums, clap(), s0 + b * BEAT, gain=0.5, pan=0.03)
        place(verb, clap(), s0 + b * BEAT, gain=0.18)
    for s in range(16):
        acc = 1.0 if s % 4 == 2 else 0.5 if s % 2 else 0.32
        swing = 0.012 if s % 2 else 0.0
        place(drums, hat(acc), s0 + s * BEAT / 4 + swing, pan=0.3, gain=0.22)
    if sec == "B":
        for b in range(4):
            place(drums, hat(0.8, open_=True), s0 + b * BEAT + BEAT / 2, pan=-0.25, gain=0.14)
            place(drums, ride(0.9 if b % 2 == 0 else 0.6), s0 + b * BEAT, pan=0.4, gain=0.12)
    # 808 on the off-beats, the last one up an octave
    for s, step, dur in [(2, 0, 0.2), (6, 0, 0.2), (10, 0, 0.2), (14, 12, 0.16)]:
        ch = c1 if s < 8 else c2
        place(inst, bass808(ROOT[ch] + step, dur), s0 + s * BEAT / 4, gain=0.42)
    # chrome stabs on the "and" of 2 and on 4's last sixteenth
    for s in (6, 15) if sec == "A" else (6, 11, 15):
        ch = c1 if s < 8 else c2
        st = stab(STAB[ch], 0.14)
        place(inst, st, s0 + s * BEAT / 4, pan=-0.2 if s == 6 else 0.25, gain=0.2)
        place(dly, st, s0 + s * BEAT / 4, gain=0.06)
        place(verb, st, s0 + s * BEAT / 4, gain=0.05)
    for half, ch in enumerate((c1, c2)):
        if c1 == c2 and half == 1:
            break
        d = BAR if c1 == c2 else BAR / 2
        p = supersaw(PAD[ch], d, 1500 if sec == "A" else 2300)
        place(inst, p, s0 + half * BAR / 2, gain=0.26 if sec == "A" else 0.3)
        place(verb, p, s0 + half * BAR / 2, gain=0.05)


for bar in range(1, 17):
    score["bars"].append([round(at(bar), 4), CH[bar][0], CH[bar][1]])

# m1-2: the logo. Pad and sub swell from silence; every logo event has its own sound
L = CUES["logo"]
n0 = int(SR * (BAR * 2 + 0.4))
fc = 260 * (1600 / 260) ** (np.arange(n0) / n0) ** 1.3
pad_in = supersaw([53, 56, 60, 65, 72], BAR * 2, fc, attack=0.5, release=0.4)
place(inst, pad_in, 0.0, gain=0.24)
place(verb, pad_in, 0.0, gain=0.06)
place(inst, sub(29, BAR * 2, decay=4.0) * np.clip(tt(int(SR * BAR * 2)) / 0.6, 0, 1), 0.0, gain=0.22)
place(fx, rise_blip(L["dotRise"][1] - L["dotRise"][0]), L["dotRise"][0], gain=0.22)
w, pk = whoosh(0.3, 500, 4200, 0.14, p0=-0.6, p1=0.7)
place_peak(fx, w, L["stroke"][0] + 0.3, pk, gain=0.26)
w, pk = whoosh(0.12, 1500, 7500, 0.05, p0=0.7, p1=-0.3)
place_peak(fx, w, L["zip"][1], pk, gain=0.2)
place(fx, shimmer(L["outline"][1] - L["outline"][0]), L["outline"][0], gain=0.16)
place(verb, shimmer(L["outline"][1] - L["outline"][0]), L["outline"][0], gain=0.1)
place(fx, swell(L["wings"][1] - L["wings"][0]), L["wings"][0], gain=0.2)
place(fx, bloom(), L["globe"][0], gain=0.32)
for t0, pan in ((L["slamJ"], -0.45), (L["slamR"], 0.45)):
    place(drums, slam(), t0, pan=pan, gain=0.5)
    place(verb, slam(), t0, gain=0.12)
place(drums, kick(big=True), L["slamJ"], gain=0.7)
kicks.append(L["slamJ"])
place(inst, bass808(29, 1.2), L["slamJ"], gain=0.4)
place(fx, glint(L["glint"][1] - L["glint"][0]), L["glint"][0], gain=0.26)
place(verb, glint(L["glint"][1] - L["glint"][0]), L["glint"][0], gain=0.12)
w, pk = whoosh(0.2, 2500, 600, 0.12, p0=0.0, p1=0.0)
place_peak(fx, w, L["lockup"][0] + 0.2, pk, gain=0.1)
place(inst, bell(77, 0.3, 0.5), L["label"], gain=0.14)
place(verb, bell(77, 0.3, 0.5), L["label"], gain=0.1)
for s in range(int((at(3) - 2.8125) / (BEAT / 4))):  # hats creep in under the lockup
    t0 = 2.8125 + s * BEAT / 4
    place(drums, hat(0.4 + 0.15 * (s % 2)), t0, pan=0.3, gain=0.05 + 0.02 * s)

# m3: Introducing. Filtered kick, the turbine lands on beat 3, snare roll, a comma before the drop
s0 = at(3)
for b in range(4):
    k = lp(kick(), 300 + 900 * b)
    place(drums, k, s0 + b * BEAT, gain=0.6 + 0.06 * b)
    kicks.append(s0 + b * BEAT)
place(inst, pluck(72), CUES["introducing"], gain=0.18)
place(dly, pluck(72), CUES["introducing"], gain=0.08)
n0 = int(SR * (BAR + 0.1))
pad_c = supersaw(PAD["C"] + [67], BAR - 0.06, 500 * (3200 / 500) ** (np.arange(n0) / n0), release=0.02)
place(inst, pad_c, s0, gain=0.24)
place(fx, clang(), CUES["turbineLands"], gain=0.42)
place(verb, clang(), CUES["turbineLands"], gain=0.16)
place(drums, kick(big=True), CUES["turbineLands"], gain=0.7)
place(fx, crash() * 0.6, CUES["turbineLands"], gain=0.1)
roll = [at(3, 3) + k * BEAT / 8 for k in range(8)]
for i, t0 in enumerate(roll):
    place(drums, clap(1.15), t0, gain=0.08 + 0.035 * i)
n0 = int(SR * BAR)
u = tt(n0) / BAR
place(fx, sweep_filter(noise(n0), "band", 500 * (9000 / 500) ** u) * u ** 2.2, s0, gain=0.3)

# m4-7: groove A, with the drop on m4; m6-7: one whoosh per view
D = CUES["drop"]
place(drums, kick(big=True), D, gain=0.9)
place(fx, crash(), D, gain=0.11)
place(verb, crash(), D, gain=0.15)
place(inst, sub(29, 1.6, 0.7), D, gain=0.3)
place(inst, stab(STAB["Fm"] + [84], 0.3), D, gain=0.3)
place(verb, stab(STAB["Fm"] + [84], 0.3), D, gain=0.12)
for bar in (4, 5, 6, 7):
    groove(bar, "A")
for t0 in CUES["views"]:
    w, pk = whoosh(0.16, 700, 5600, 0.11, p0=0.65, p1=-0.65)
    place_peak(fx, w, t0, pk, gain=0.2)

# m8: night, a filtered breakdown; a shutter on each cut
s0 = at(8)
n0 = int(SR * (BAR + 0.3))
night_pad = supersaw(PAD["Fm"], BAR, 700, attack=0.02, release=0.3)
place(inst, night_pad, s0, gain=0.26)
place(verb, night_pad, s0, gain=0.08)
place(inst, bass808(29, BAR * 0.9), s0, gain=0.42)
for k, t0 in enumerate(CUES["night"]):
    place(drums, lp(kick(), 600), t0, gain=0.7)
    kicks.append(t0)
    place(fx, shutter(), t0, gain=0.34, pan=0.15 * (-1) ** k)
    for s in (1, 2, 3):
        place(drums, lp(hat(0.6), 9000), t0 + s * BEAT / 4, pan=0.3, gain=0.1)

# m9: the card lights, a glint; riser and roll into the World Tour; a comma
s0 = at(9)
place(fx, glint(0.35, base=91), CUES["card"], gain=0.22)
place(verb, glint(0.35, base=91), CUES["card"], gain=0.12)
for b in range(4):
    place(drums, kick(), s0 + b * BEAT, gain=0.72)
    kicks.append(s0 + b * BEAT)
n0 = int(SR * (BAR + 0.1))
fc = 600 * (6000 / 600) ** (np.arange(n0) / n0) ** 1.4
place(inst, supersaw(PAD["Db"], BAR / 2, fc[: int(SR * (BAR / 2 + 0.35))], release=0.05), s0, gain=0.25)
place(inst, supersaw(PAD["C"] + [67], BAR / 2 - 0.08, fc[int(SR * BAR / 2):], release=0.02), s0 + BAR / 2, gain=0.27)
for s, ch in [(2, "Db"), (6, "Db"), (10, "C"), (14, "C")]:
    place(inst, bass808(ROOT[ch], 0.18), s0 + s * BEAT / 4, gain=0.4)
roll = [s0 + BAR / 2 + k * BEAT / 4 for k in range(4)] + [s0 + 3 * BEAT + k * BEAT / 8 for k in range(8)]
for i, t0 in enumerate(roll):
    place(drums, clap(1.2), t0, gain=0.07 + 0.03 * i)
u = tt(n0) / BAR
place(fx, sweep_filter(noise(n0), "band", 400 * (11000 / 400) ** u) * u ** 2.4, s0, gain=0.34)

# m10-12: groove B, World Tour; a bell note on each city
W = CUES["worldTour"]
place(drums, kick(big=True), W, gain=0.95)
place(fx, crash(), W, gain=0.12)
place(verb, crash(), W, gain=0.18)
place(inst, sub(29, 1.8, 0.8), W, gain=0.32)
for bar in (10, 11, 12):
    groove(bar, "B")
score["cityNotes"] = []
for k, (t0, m) in enumerate(zip(CUES["cities"], CITY_NOTES)):
    b = bell(m, BEAT * 0.7, 0.95)
    p = pluck(m - 12)
    pan = 0.3 if k % 2 else -0.3
    place(inst, b, t0, pan=pan, gain=0.24)
    place(inst, p, t0, pan=-pan, gain=0.1)
    place(dly, b, t0, gain=0.09)
    place(verb, b, t0, gain=0.07)
    score["cityNotes"].append([t0, CITIES[k], m])

# m13: Choose your city. One hit on the black flash, the drums stop; the jet spools up into the turbine
B = CUES["blackFlash"]
place(drums, kick(big=True), B, gain=0.9)
kicks.append(B)
place(inst, stab(STAB["C"] + [79], 0.25), B, gain=0.32)
place(verb, stab(STAB["C"] + [79], 0.25), B, gain=0.2)
place(inst, sub(24, 1.0, 0.5), B, gain=0.3)
p0, p1 = CUES["plunge"]
n0 = int(SR * (at(14) - B))
fc = 300 * (2800 / 300) ** (np.arange(n0 + int(0.4 * SR)) / n0) ** 1.6
place(inst, supersaw(PAD["C"], at(14) - B - 0.05, fc, attack=0.3, release=0.02), B, gain=0.22)
place(fx, jet(p1 - p0 + 0.47), p0 - 0.47, gain=0.46)
w, pk = whoosh(p1 - p0, 300, 8000, 0.05, p0=0.0, p1=0.0, q=1.3)
place_peak(fx, w, p1, pk, gain=0.38)
rev = crash()[: int(SR * 1.2)][::-1] * np.linspace(0, 1, int(SR * 1.2)) ** 2
place(fx, rev, p1 - 1.2, gain=0.16)
for k in range(8):
    place(drums, hat(0.5 + 0.06 * k), p0 + k * BEAT / 4, pan=0.3, gain=0.12)
for k in range(8):
    place(drums, hat(0.8), at(13, 3) + k * BEAT / 8, pan=0.3, gain=0.14)

# m14: impact through the poster's turbine, the pull-back, the glint on the poster turbine
P = CUES["posterCut"]
place(drums, kick(big=True), P, gain=1.0)
kicks.append(P)
place(fx, crash(), P, gain=0.13)
place(verb, crash(), P, gain=0.2)
place(inst, sub(29, 2.2, 0.9), P, gain=0.34)
big = supersaw([41, 53, 56, 60, 65, 68, 72], BAR * 0.5, 3600, voices=7, release=0.6)
place(inst, big, P, gain=0.28)
place(verb, big, P, gain=0.12)
place(fx, pullback(CUES["pullBack"][1] - CUES["pullBack"][0]), P, gain=0.34)
place(inst, supersaw(PAD["Db"], BAR * 0.5, 1800, attack=0.1), at(14, 2), gain=0.24)
place(drums, clap(), at(14, 2), gain=0.4)
place(verb, clap(), at(14, 2), gain=0.2)
G = CUES["posterGlint"]
place(fx, glint(0.3), G, gain=0.28)
place(verb, glint(0.3), G, gain=0.14)

# m15: the strikes, on the half-beats; under them only a soft low pulse; the music stops at 27.422
s0 = at(15)
place(drums, lp(kick(), 900), s0, gain=0.6)
kicks.append(s0)
low = supersaw(PAD["Db"], BAR * 0.62, 900, attack=0.05, release=0.05)
place(inst, low, s0, gain=0.18)
place(inst, bass808(ROOT["Db"], BAR * 0.6), s0, gain=0.36)
for k in range(5):
    place(drums, lp(hat(0.5), 10000), s0 + k * BEAT / 2 + BEAT / 4, pan=0.3, gain=0.07)
room = reverb_ir(0.5, 0.08, seed=3, bright=4000)
for k, t0 in enumerate(CUES["strikes"]):
    sq = squeak(k, CUES["strikeDur"])
    place(dry, pan_sweep(sq, -0.35, 0.35), t0, gain=0.34)
    wet = np.stack([fftconvolve(sq, room[:, c])[: len(sq) + len(room)] for c in range(2)], axis=1)
    place(dry, wet, t0, gain=0.05)

# m16: the stamp; PARIS SOLD OUT; the final chord
S = CUES["stamp"]
st = stamp()
place(dry, st, S, pan=0.1, gain=0.62)
wet = np.stack([fftconvolve(st, room[:, c]) for c in range(2)], axis=1)
place(dry, wet, S, gain=0.08)
place(inst, sub(29, 1.85, 1.1), S, gain=0.36)
for k, m in enumerate([72, 75, 79, 80, 84]):  # Fm(add9) top, rolled
    b = bell(m, 1.4, vel=0.8)
    place(inst, b, S + 0.08 + 0.015 * k, gain=0.13, pan=(k - 2) * 0.25)
    place(dly, b, S + 0.08, gain=0.05)
    place(verb, b, S + 0.08, gain=0.1)
fin = supersaw([41, 53, 56, 60, 67], 1.5, 2200, attack=0.06, release=0.3)
place(inst, fin, S, gain=0.22)
place(verb, fin, S, gain=0.08)
score["kicks"] = sorted(round(k, 4) for k in kicks)

# ---------------------------------------------------------------- mix
if os.environ.get("BUSES"):
    for name, bus in (("drums", drums), ("inst", inst), ("fx", fx), ("verb", verb), ("dry", dry)):
        mo = bus.mean(axis=1)
        Sb = np.abs(np.fft.rfft(mo)) ** 2
        fb = np.fft.rfftfreq(len(mo), 1 / SR)
        tb = Sb[(fb > 20) & (fb < 16000)].sum()
        print(f"{name:6s} rms {20 * np.log10(np.sqrt(np.mean(mo ** 2)) + 1e-12):6.1f} dB  " + "  ".join(
            f"{a}-{b}: {100 * Sb[(fb >= a) & (fb < b)].sum() / tb:3.0f}%" for a, b in
            [(20, 80), (80, 150), (150, 400), (400, 2000), (2000, 16000)]))
t_all = np.arange(N) / SR
duck = np.ones(N)
for k in kicks:
    i = int((k + OFF) * SR)
    seg = t_all[i:] - t_all[i]
    d = 1 - 0.45 * np.exp(-seg / 0.09) * (seg < 0.4)
    duck[i:] = np.minimum(duck[i:], d)
duck, _ = lfilter([0.03], [1, -0.97], duck, zi=[0.97])
inst *= duck[:, None]

dt_ = int(SR * BEAT * 0.75)  # dotted-eighth ping-pong
echo = np.zeros_like(dly)
for k in range(1, 5):
    s = np.zeros_like(dly)
    s[dt_ * k:] = dly[: -dt_ * k]
    if k % 2:
        s = s[:, ::-1]
    echo += s * 0.4 ** k
echo = lp(echo, 4200)

ir = reverb_ir()
wet = np.stack([fftconvolve(verb[:, c] + echo[:, c] * 0.3, ir[:, c])[:N] for c in range(2)], axis=1)
music = drums + inst + fx * 0.95 + echo + wet * 0.5


def gate(sig, a_t, b_t, ramp_s=0.004):
    g = np.ones(N)
    a, b = int((a_t + OFF) * SR), int((b_t + OFF) * SR)
    r = int(ramp_s * SR)
    g[a:b] = 0
    g[a - r:a] = np.linspace(1, 0, r)
    g[b:b + r] = np.linspace(0, 1, r)
    return sig * g[:, None]


# commas before the two drops, and the breath held before the stamp
music = gate(music, CUES["drop"] - 0.06, CUES["drop"] - 0.002)
music = gate(music, CUES["worldTour"] - 0.075, CUES["worldTour"] - 0.002)
music = gate(music, CUES["silence"][0], CUES["silence"][1] - 0.002, ramp_s=0.012)
mix = music + dry
ramp = int(0.004 * SR)
mix[:ramp] *= np.linspace(0, 1, ramp)[:, None]
fo = int(SR * 1.0)
mix[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
mix = hp(mix, 25, 2)
mix = mix + 0.25 * sosfiltfilt(butter(1, [70, 130], "band", fs=SR, output="sos"), mix, axis=0)


def true_peak(x):
    return np.max(np.abs(resample_poly(x, 4, 1, axis=0)))


def limit(x, ceiling):
    look = int(SR * 0.003)
    peak = maximum_filter1d(np.max(np.abs(x), axis=1), size=2 * look + 1)
    gain = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    smooth = lfilter([1 - 0.999], [1, -0.999], gain - 1) + 1
    return x * np.minimum(gain, smooth)[:, None]


meter = pyln.Meter(SR)
mix = np.tanh(mix * 1.1) / 1.1
for _ in range(4):
    lufs = meter.integrated_loudness(mix)
    mix *= 10 ** ((-14.0 - lufs) / 20)
    mix = limit(mix, 10 ** (-1.6 / 20))
tp = 20 * np.log10(true_peak(mix))
if tp > -1.0:
    mix *= 10 ** ((-1.05 - tp) / 20)
lufs = meter.integrated_loudness(mix)
tp = 20 * np.log10(true_peak(mix))

out = os.path.join(HERE, "..", "assets", "score-original.wav")
wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
with open(os.path.join(HERE, "score.json"), "w") as fh:
    json.dump(score, fh, ensure_ascii=False, indent=1)

mono = mix.mean(axis=1)
Sp = np.abs(np.fft.rfft(mono)) ** 2
fr = np.fft.rfftfreq(len(mono), 1 / SR)
tot = Sp[(fr > 20) & (fr < 16000)].sum()
bands = [(20, 80), (80, 150), (150, 400), (400, 2000), (2000, 16000)]
print(f"score-original.wav  {DUR:.1f}s  integrated {lufs:.1f} LUFS  true peak {tp:.2f} dBTP")
print("bands  " + "  ".join(f"{a}-{b}: {100 * Sp[(fr >= a) & (fr < b)].sum() / tot:.0f}%" for a, b in bands))
