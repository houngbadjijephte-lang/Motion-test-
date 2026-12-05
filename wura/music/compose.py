"""Original score for the Wura film, composed and synthesised in code.

120 BPM, F major, 30 s. Afro-pop groove: four-on-the-floor kick, clap on 2 and 4, shaker in sixteenths,
log-drum bass, FM marimba, soft pad, a bell hook in the second half.

Form (picture time, seconds):
  0.0 - 0.5   pickup: the W pop
  0.5 - 2.5   intro, filtered (F)
  2.5 - 12.5  groove A: F | Dm | Bb | C | Bb              (drops with the first whip pan)
  12.5 - 14.0 one bar of 3/4 on C: riser, clap roll, image frozen, then 0.12 s of silence
  14.0 - 28.0 groove B, louder, bell hook: F | Dm | Bb | C | F | Dm | Bb C   (the receipt's impact)
  28.0 - 30.0 final F(add9) on the CTA click, ring out

Every hit lands one video frame (1/30 s) after the picture event it belongs to.
Every sound effect sits on a camera move or a UI event listed in CUES below; the film is timed to them.

Writes:  ../assets/music.wav   (48 kHz, 16-bit stereo, -14 LUFS, true peak <= -1 dBTP)
         score.json            (beat grid and cue times for the build)
Run:     python3 compose.py
"""

import json
import os

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, lfilter, resample_poly, sosfilt, sosfiltfilt, fftconvolve

SR = 48000
DUR = 30.0
N = int(SR * DUR)
BEAT = 0.5
OFF = 1 / 30
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261205)

# ---------------------------------------------------------------- cues (picture time)
CUES = {
    "wPop": 0.0,
    "whips": [  # camera whip pans: (start, cut, end)
        (2.2, 2.5, 2.85), (17.15, 17.5, 17.85), (23.15, 23.5, 23.85), (26.15, 26.5, 27.0)],
    "rolls": [(4.65, 5.0, 5.45), (10.55, 11.0, 11.1), (22.85, 23.0, 23.15), (25.55, 25.85, 26.1)],
    "zoomThrough": [(20.15, 20.5, 21.0)],
    "pullBack": [(7.55, 8.0, 8.1)],
    "clicks": [5.75, 7.5, 9.25, 10.5, 13.0, 22.5, 25.5, 28.0],
    "pops": [  # (time, scale degree index) UI pills, flags, cards
        (3.0, 0), (3.25, 1), (3.5, 2), (3.75, 3), (4.0, 4), (4.25, 5),  # six flags
        (9.9, 2),  # MTN check
        (12.0, 1), (12.3, 3),  # totals light up, "Rien n'est débité" pill
        (14.35, 5),  # Transfert réussi
        (17.8, 0), (18.05, 1), (18.3, 2), (18.55, 3), (18.8, 4), (19.05, 5),  # six country cards
        (21.5, 2), (22.5, 4),  # recharge row, Carte gelée
        (24.8, 1), (25.5, 4),  # Préparé, Approuvé
        (28.3, 3), (28.45, 5)],  # App Store, Google Play
    "counters": [(5.8, 6.3), (6.55, 7.05), (9.3, 9.85), (14.3, 14.9), (21.3, 21.9), (24.0, 24.5)],
    "riser": (12.5, 13.85),
    "freeze": (13.35, 13.85),
    "gate": (13.88, 14.0),
    "impact": 14.0,
    "final": 28.0,
}

BARS = [  # (start, beats, chord)
    (0.5, 4, "F"),
    (2.5, 4, "F"), (4.5, 4, "Dm"), (6.5, 4, "Bb"), (8.5, 4, "C"), (10.5, 4, "Bb"),
    (12.5, 3, "C"),
    (14.0, 4, "F"), (16.0, 4, "Dm"), (18.0, 4, "Bb"), (20.0, 4, "C"), (22.0, 4, "F"), (24.0, 4, "Dm"),
    (26.0, 2, "Bb"), (27.0, 2, "C"),
    (28.0, 4, "F"),
]
PAD = {"F": [53, 57, 60, 65], "Dm": [50, 57, 62, 65], "Bb": [50, 53, 58, 62], "C": [48, 55, 60, 64]}
LOW_CUT, BODY = 0.38, 0.35
ROOT = {"F": 41, "Dm": 38, "Bb": 46, "C": 48}
MAR = {"F": [65, 69, 72, 77], "Dm": [62, 65, 69, 74], "Bb": [62, 65, 70, 74], "C": [64, 67, 72, 76]}
PENTA = [65, 67, 69, 72, 74, 77, 79, 81]  # F major pentatonic, for the pops


# ---------------------------------------------------------------- helpers
def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tt(n):
    return np.arange(n) / SR


def stereo():
    return np.zeros((N, 2))


def place(bus, sig, t, pan=0.0, gain=1.0):
    i = int(round((t + OFF) * SR))
    if i >= N or i < 0:
        return
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], axis=1)
    j = min(N, i + len(sig))
    bus[i:j] += sig[: j - i] * gain


def place_end(bus, sig, t_end, pan=0.0, gain=1.0, peak=None):
    """Place so that the sound's peak (or end) lands on t_end."""
    p = len(sig) if peak is None else peak
    place(bus, sig, t_end - p / SR, pan, gain)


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


def _static(x, kind, fc):
    if kind == "band":
        return bp(x, fc / 1.5, fc * 1.5)
    return sosfilt(butter(2, fc, kind, fs=SR, output="sos"), x, axis=0)


def sweep_filter(x, kind, fcs, bands=12):
    fcs = np.clip(np.asarray(fcs, float)[: len(x)], 40, SR * 0.29)
    lo, hi = fcs.min(), fcs.max()
    if hi / lo < 1.02:
        return _static(x, kind, float(np.median(fcs)))
    cs = np.geomspace(lo, hi, bands)
    pos = np.interp(np.log(fcs), np.log(cs), np.arange(bands))
    i0 = np.clip(np.floor(pos).astype(int), 0, bands - 2)
    w = pos - i0
    bank = [_static(x, kind, c) for c in cs]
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


# ---------------------------------------------------------------- instruments
def kick(big=False):
    n = int(SR * (0.9 if big else 0.4))
    t = tt(n)
    f = (48 if big else 58) + ((200 if big else 170) - 58) * np.exp(-t / (0.05 if big else 0.028))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.55 if big else 0.15))
    click = hp(noise(n), 2500) * np.exp(-t / 0.0025) * 0.45
    return np.tanh(1.7 * (body + click)) * 0.9


def clap(bright=1.0):
    n = int(SR * 0.4)
    t = tt(n)
    e = np.zeros(n)
    for k, d in enumerate([0.0, 0.010, 0.021]):
        m = t >= d
        e[m] += np.exp(-(t[m] - d) / 0.007) * (0.8 + 0.1 * k)
    e += np.exp(-np.maximum(t - 0.026, 0) / 0.11) * (t >= 0.026) * 0.5
    return bp(noise(n), 900 * bright, 3200 * bright) * e


def shaker(acc=1.0):
    n = int(SR * 0.07)
    t = tt(n)
    a = np.clip(t / 0.012, 0, 1)
    return bp(noise(n), 5200, 11000, 2) * a * np.exp(-t / 0.022) * acc


def ohat():
    n = int(SR * 0.22)
    t = tt(n)
    return hp(noise(n), 7000, 3) * np.exp(-t / 0.07)


def conga(freq, slap=False):
    n = int(SR * 0.25)
    t = tt(n)
    f = freq * (1 + 0.25 * np.exp(-t / 0.012))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.06 if slap else 0.12))
    sl = bp(noise(n), 1200, 5000) * np.exp(-t / 0.01) * (0.6 if slap else 0.15)
    return body + sl


def logbass(m, dur):
    n = int(SR * (dur + 0.06))
    t = tt(n)
    f0 = mtof(m)
    f = f0 * (1 + 0.5 * np.exp(-t / 0.025))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph) + 0.12 * np.sin(4 * ph)
    e = env_adsr(n, a=0.002, d=0.22, s=0.45, r=0.04, hold=dur)
    return np.tanh(1.8 * x * e) * 0.8


def marimba(m, vel=1.0):
    f = mtof(m)
    dec = min(0.55, 0.42 * (440 / f) ** 0.5)
    n = int(SR * (dec * 4))
    t = tt(n)
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / dec)
         + 0.32 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t / (dec * 0.18))
         + 0.10 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-t / 0.012))
    mallet = bp(noise(n), 1500, 6000) * np.exp(-t / 0.003) * 0.25
    a = np.clip(t / 0.0015, 0, 1)
    return (x + mallet) * a * vel


def gpluck(m):
    n = int(SR * 0.3)
    t = tt(n)
    x = saw(mtof(m), n) * 0.6 + saw(mtof(m) * 1.003, n) * 0.4
    x = sweep_filter(x, "low", 2600 * (0.3 + 0.7 * np.exp(-t / 0.03)), bands=8)
    return x * np.exp(-t / 0.09)


def bell(m, dur, vel=1.0):
    n = int(SR * (dur + 0.7))
    t = tt(n)
    f = mtof(m)
    idx = 2.0 * np.exp(-t / 0.22) + 0.35
    tone = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 2 * f * t))
    tine = np.sin(2 * np.pi * f * t + 2.5 * np.exp(-t / 0.03) * np.sin(2 * np.pi * 7 * f * t)) * np.exp(-t / 0.05)
    e = env_adsr(n, a=0.003, d=0.5, s=0.4, r=0.25, hold=dur)
    return (tone * 0.8 + tine * 0.3) * e * vel


def supersaw(notes, dur, cutoff, voices=5, detune=0.12, release=0.3):
    n = int(SR * (dur + release))
    out = np.zeros((n, 2))
    for m in notes:
        for v in range(voices):
            spread = (v - (voices - 1) / 2) / ((voices - 1) / 2)
            f = mtof(m) * 2 ** (detune * spread / 12)
            x = saw(f, n, phase0=rng.uniform())
            pan = spread * 0.8
            out[:, 0] += x * np.cos((pan + 1) * np.pi / 4)
            out[:, 1] += x * np.sin((pan + 1) * np.pi / 4)
    out /= len(notes) * voices ** 0.5
    if np.ndim(cutoff) == 0:
        out = lp(out, cutoff, 2)
    else:
        out = np.stack([sweep_filter(out[:, c], "low", cutoff) for c in range(2)], axis=1)
    e = env_adsr(n, a=0.03, d=0.6, s=0.8, r=release, hold=dur)
    return out * e[:, None]


def pop(m):
    n = int(SR * 0.2)
    t = tt(n)
    f = mtof(m) * (1 + 0.6 * np.exp(-t / 0.012))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)
    return body + hp(noise(n), 3000) * np.exp(-t / 0.002) * 0.25


def click_sfx():
    n = int(SR * 0.05)
    t = tt(n)
    a = bp(noise(n), 2500, 9000) * np.exp(-t / 0.002)
    b = np.sin(2 * np.pi * 1900 * t) * np.exp(-t / 0.006) * 0.5
    return a + b


def thump():
    """Low body under each camera punch."""
    n = int(SR * 0.3)
    t = tt(n)
    f = 55 + 90 * np.exp(-t / 0.02)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09)


def tick():
    n = int(SR * 0.02)
    t = tt(n)
    return bp(noise(n), 3000 + rng.uniform(0, 2500), 10000) * np.exp(-t / 0.003)


def whoosh(dur, lo, hi, tail, p0=0.7, p1=-0.7):
    """Rising band-passed noise; returns (stereo, index of its peak)."""
    n = int(SR * (dur + tail))
    t = tt(n)
    rise = np.clip(t / dur, 0, 1) ** 2.4
    fall = np.exp(-np.maximum(t - dur, 0) / (tail / 3))
    fc = lo * (hi / lo) ** np.clip(t / dur, 0, 1)
    x = sweep_filter(noise(n), "band", fc) * rise * fall
    return pan_sweep(x, p0, p1) * 1.4, int(dur * SR)


def swirl(dur):
    """Roll: band noise whose centre wobbles fast while it pans around."""
    n = int(SR * dur)
    t = tt(n)
    u = t / dur
    fc = 900 * (3.5 ** u) * (1 + 0.35 * np.sin(2 * np.pi * (6 + 10 * u) * t))
    x = sweep_filter(noise(n), "band", fc) * np.sin(np.pi * u) ** 1.5
    p = np.sin(2 * np.pi * 1.6 * t)
    return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], axis=1) * 1.6


def reverb_ir(seconds=1.6, decay=0.4, seed=7):
    r = np.random.default_rng(seed)
    n = int(SR * seconds)
    t = tt(n)
    ir = r.standard_normal((n, 2)) * np.exp(-t / decay)[:, None]
    ir = lp(ir, 6500, 2)
    ir[: int(SR * 0.012)] = 0
    return ir / np.sqrt(np.sum(ir ** 2) / 2)


# ---------------------------------------------------------------- arrangement
drums, inst, fx, verb, dly = stereo(), stereo(), stereo(), stereo(), stereo()
kicks = []
score = {"bpm": 120, "bars": [], "kicks": [], "cues": CUES}

for start, beats, ch in BARS:
    score["bars"].append([start, beats, ch])
    end = start + beats * BEAT
    sec = "intro" if start < 2.5 else "A" if start < 12.5 else "build" if start < 14.0 else "B" if start < 28.0 else "end"
    steps = beats * 4  # sixteenths

    # pad (ducked), filtered in the intro
    if sec == "intro":
        n0 = int(SR * (beats * BEAT + 0.3))
        fc = 350 * (2600 / 350) ** (np.arange(n0) / n0) ** 1.4
        place(inst, supersaw(PAD[ch], beats * BEAT, fc), start, gain=0.30)
    elif sec == "build":
        n0 = int(SR * (beats * BEAT + 0.3))
        fc = 900 * (7000 / 900) ** (np.arange(n0) / n0) ** 1.6
        p = supersaw([48, 55, 60, 65, 67], beats * BEAT - 0.12, fc, release=0.05)
        p *= np.linspace(0.7, 1.3, len(p))[:, None]
        place(inst, p, start, gain=0.22)
    elif sec == "end":
        pass  # the final chord is placed below
    else:
        place(inst, supersaw(PAD[ch], beats * BEAT, 2200 if sec == "A" else 3000), start, gain=0.34 if sec == "A" else 0.4)
        place(verb, supersaw(PAD[ch], beats * BEAT, 1500), start, gain=0.04)

    # marimba: a 3-3-2 figure, filtered in the intro
    if sec in ("intro", "A", "B"):
        pat = [0, 3, 6, 8, 10, 12, 14]
        order = [0, 2, 1, 3, 2, 1, 2]
        for k, s in enumerate(p for p in pat if p < steps):
            t0 = start + s * BEAT / 4
            m = MAR[ch][order[k] % 4]
            v = 0.9 if s in (0, 6, 10) else 0.6
            sig = marimba(m, v)
            if sec == "intro":
                sig = lp(sig, 900 + 2600 * (t0 - 0.5) / 2.0)
            g = 0.36 if sec != "B" else 0.32
            place(inst, sig, t0, pan=-0.25 if k % 2 else 0.2, gain=g)
            place(verb, sig, t0, gain=g * 0.35)

    if sec in ("A", "B"):
        # kick on every beat
        for b in range(beats):
            t0 = start + b * BEAT
            place(drums, kick(), t0, gain=0.72)
            kicks.append(t0)
        # clap on 2 and 4
        for b in (1, 3):
            if b < beats:
                place(drums, clap(), start + b * BEAT, gain=0.55, pan=0.04)
                place(verb, clap(), start + b * BEAT, gain=0.16)
        # shaker sixteenths, accents on the off-beats
        for s in range(steps):
            acc = 1.0 if s % 4 == 2 else 0.55 if s % 2 else 0.35
            place(drums, shaker(acc), start + s * BEAT / 4, pan=0.35, gain=0.16 if sec == "A" else 0.2)
        # log-drum bass
        bpat = [(0, 0, 0.32), (3, 0, 0.2), (6, 7, 0.2), (10, 0, 0.2), (12, 12, 0.12), (14, 7, 0.12)]
        for s, step, dur in bpat:
            if s < steps:
                place(inst, logbass(ROOT[ch] + step, dur), start + s * BEAT / 4, gain=0.3)
        for b in range(beats):  # highlife guitar: two-note plucks on the off-beats
            for j, m in enumerate(MAR[ch][1:3]):
                place(inst, gpluck(m - 12 + 12 * j), start + b * BEAT + 0.25, pan=0.45 - 0.9 * j, gain=0.2 if sec == "A" else 0.24)
        if sec == "B":
            for b in range(beats):  # open hats on the "and"
                place(drums, ohat(), start + b * BEAT + 0.25, pan=-0.3, gain=0.10)
            for s, f, sl in [(2, 330, False), (5, 220, True), (7, 330, False), (11, 220, False), (13, 330, True)]:
                if s < steps:
                    place(drums, conga(f, sl), start + s * BEAT / 4, pan=-0.45, gain=0.16)

# the hook: a bell line over groove B (two-bar phrase, played on 14-18, 18-22, 22-26)
HOOK = [(0.0, 72, 0.5), (0.75, 74, 0.5), (1.5, 77, 1.0), (2.75, 74, 0.5), (3.5, 72, 0.5),
        (4.0, 69, 0.5), (4.5, 72, 0.5), (5.5, 74, 1.0), (6.5, 72, 1.5)]
score["hook"] = []
for base in (14.0, 18.0, 22.0):
    for beat, m, ln in HOOK:
        if base == 22.0 and beat >= 7.5:
            continue
        t0 = base + beat * BEAT
        b = bell(m, ln * BEAT - 0.02)
        place(inst, b, t0, gain=0.3, pan=0.1)
        place(dly, b, t0, gain=0.08)
        place(verb, b, t0, gain=0.08)
        score["hook"].append([round(t0, 3), m])

# ---------------------------------------------------------------- sound effects on the picture
place(fx, pop(77), CUES["wPop"], gain=0.42)
place(verb, pop(77), CUES["wPop"], gain=0.15)
for (s, cut, e) in CUES["whips"]:
    w, pk = whoosh(cut - s, 380, 5200, e - cut, p0=0.7, p1=-0.7)
    place_end(fx, w, cut, gain=0.32, peak=pk)
for (s, cut, e) in CUES["rolls"]:
    place(fx, swirl(e - s), s, gain=0.26)
for (s, cut, e) in CUES["zoomThrough"]:
    w, pk = whoosh(cut - s, 250, 7000, e - cut, p0=0.0, p1=0.0)
    place_end(fx, w, cut, gain=0.34, peak=pk)
for (s, cut, e) in CUES["pullBack"]:
    w, pk = whoosh(cut - s, 1800, 300, e - cut + 0.1, p0=-0.4, p1=0.4)
    place_end(fx, w, cut, gain=0.24, peak=pk)
for c in CUES["clicks"]:
    place(fx, click_sfx(), c, gain=0.38, pan=0.15)
    place(fx, thump(), c, gain=0.30)
for t0, d in CUES["pops"]:
    place(fx, pop(PENTA[d] + 12 if t0 >= 14 else PENTA[d]), t0, gain=0.24, pan=0.2 * ((d % 3) - 1))
    place(verb, pop(PENTA[d]), t0, gain=0.06)
for a, b in CUES["counters"]:
    for f in np.arange(a, b, 2 / 30):
        place(fx, tick(), f, pan=rng.uniform(-0.3, 0.3), gain=0.13)

# build: riser + clap roll in the 3/4 bar
r0, r1 = CUES["riser"]
n = int(SR * (r1 - r0))
u = tt(n) / (r1 - r0)
rz = sweep_filter(noise(n), "band", 400 * (9500 / 400) ** u) * u ** 2.0
siren = lp(saw(130 * 2 ** (2.5 * u ** 1.2), n), 4500) * u ** 1.8 * 0.3
place(fx, rz * 0.42 + siren * 0.2, r0)
for t0 in [12.5, 13.0, 13.5]:
    place(drums, kick(), t0, gain=0.8)
    kicks.append(t0)
roll = [12.5, 12.75, 13.0, 13.125, 13.25, 13.375, 13.5, 13.5625, 13.625, 13.6875, 13.75, 13.8125]
for i, t0 in enumerate(roll):
    place(drums, clap(1.1), t0, gain=0.10 + 0.022 * i)

# impact at 14.0
I = CUES["impact"]
place(drums, kick(big=True), I, gain=1.0)
n = int(SR * 2.4)
ts = tt(n)
sub = np.sin(2 * np.pi * np.cumsum(43.65 + 45 * np.exp(-ts / 0.06)) / SR) * np.exp(-ts / 0.8)
place(drums, sub, I, gain=0.3)
crash = hp(noise(int(SR * 2.6)), 3500, 2) * np.exp(-tt(int(SR * 2.6)) / 0.7)
place(fx, crash, I, gain=0.11, pan=0.1)
place(verb, crash, I, gain=0.2)
imp = supersaw([41, 53, 60, 65, 67, 69, 72], 0.9, 4200, voices=7, release=0.5)
place(inst, imp, I, gain=0.28)
place(verb, imp, I, gain=0.1)

# end: small conga fill into the final chord, then F(add9) on the CTA click
for i, t0 in enumerate([27.5, 27.625, 27.75, 27.875]):
    place(drums, conga(220 + 40 * i, i % 2 == 1), t0, gain=0.2, pan=-0.3)
F = CUES["final"]
place(drums, kick(big=True), F, gain=0.9)
place(drums, sub * 0.9, F, gain=0.26)
for k, m in enumerate([72, 76, 79, 81, 84]):
    b = bell(m, 1.6, vel=0.85)
    place(inst, b, F + 0.012 * k, gain=0.18, pan=(k - 2) * 0.25)
    place(dly, b, F + 0.012 * k, gain=0.07)
    place(verb, b, F, gain=0.12)
place(inst, supersaw([41, 53, 60, 64, 67, 69], 1.6, 2600, release=0.5), F, gain=0.26)
place(verb, supersaw([53, 60, 64, 67], 1.6, 2600), F, gain=0.08)
place(inst, logbass(41, 1.4), F, gain=0.4)
place(fx, crash, F, gain=0.08, pan=-0.1)
score["kicks"] = sorted(round(k, 3) for k in kicks)

# ---------------------------------------------------------------- mix
t_all = np.arange(N) / SR
duck = np.ones(N)
for k in kicks + [I, F]:
    i = int((k + OFF) * SR)
    seg = t_all[i:] - t_all[i]
    d = 1 - 0.4 * np.exp(-seg / 0.1) * (seg < 0.45)
    duck[i:] = np.minimum(duck[i:], d)
duck, _ = lfilter([0.02], [1, -0.98], duck, zi=[0.98])
inst *= duck[:, None]

dt_ = int(SR * 0.375)  # dotted-eighth ping-pong
echo = np.zeros_like(dly)
for k in range(1, 5):
    s = np.zeros_like(dly)
    s[dt_ * k:] = dly[: -dt_ * k]
    if k % 2:
        s = s[:, ::-1]
    echo += s * 0.42 ** k
echo = lp(echo, 4500)

ir = reverb_ir()
wet = np.stack([fftconvolve(verb[:, c] + echo[:, c] * 0.3, ir[:, c])[:N] for c in range(2)], axis=1)
mix = drums + inst + fx * 0.95 + echo + wet * 0.5

# the comma: hard silence just before the impact
g = np.ones(N)
a, b = int((CUES["gate"][0] + OFF) * SR), int((CUES["gate"][1] + OFF) * SR) - 1
ramp = int(0.004 * SR)
g[a:b] = 0
g[a - ramp:a] = np.linspace(1, 0, ramp)
mix *= g[:, None]
mix[:ramp] *= np.linspace(0, 1, ramp)[:, None]
fo = int(SR * 1.2)
mix[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
mix = hp(mix, 25, 2)
# tone: zero-phase low shelf under ~70 Hz and a lift around 110 Hz, toward the reference's balance
mix = mix - LOW_CUT * sosfiltfilt(butter(2, 70, "low", fs=SR, output="sos"), mix, axis=0)
mix = mix + BODY * sosfiltfilt(butter(1, [85, 150], "band", fs=SR, output="sos"), mix, axis=0)


def true_peak(x):
    return np.max(np.abs(resample_poly(x, 4, 1, axis=0)))


def limit(x, ceiling):
    look = int(SR * 0.003)
    peak = maximum_filter1d(np.max(np.abs(x), axis=1), size=2 * look + 1)
    gain = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    smooth = lfilter([1 - 0.999], [1, -0.999], gain - 1) + 1
    return x * np.minimum(gain, smooth)[:, None]


meter = pyln.Meter(SR)
mix = np.tanh(mix * 1.15) / 1.15
for _ in range(4):
    lufs = meter.integrated_loudness(mix)
    mix *= 10 ** ((-14.0 - lufs) / 20)
    mix = limit(mix, 10 ** (-1.6 / 20))
tp = 20 * np.log10(true_peak(mix))
if tp > -1.0:
    mix *= 10 ** ((-1.05 - tp) / 20)
lufs = meter.integrated_loudness(mix)
tp = 20 * np.log10(true_peak(mix))

out = os.path.join(HERE, "..", "assets", "music.wav")
wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
with open(os.path.join(HERE, "score.json"), "w") as fh:
    json.dump(score, fh)

# band balance, to compare with the reference
mono = mix.mean(axis=1)
S = np.abs(np.fft.rfft(mono)) ** 2
fr = np.fft.rfftfreq(len(mono), 1 / SR)
tot = S[(fr > 20) & (fr < 16000)].sum()
bands = [(20, 80), (80, 150), (150, 400), (400, 2000), (2000, 16000)]
print(f"music.wav  {DUR:.1f}s  integrated {lufs:.1f} LUFS  true peak {tp:.2f} dBTP")
print("bands  " + "  ".join(f"{a}-{b}: {100 * S[(fr >= a) & (fr < b)].sum() / tot:.0f}%" for a, b in bands))
