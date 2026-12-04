"""Original score for the showreel, composed and synthesised in code.

120 BPM, A minor, 15 s:  Am | F | C | G | Am | F (breakdown + riser) | C(add9) impact, ring-out.
Every hit lands one video frame (1/30 s) after the picture event it belongs to.

Writes:  ../assets/music.wav        (48 kHz, 16-bit stereo, -14 LUFS, true peak <= -1 dBTP)
         score.json                 (picture-time notes for the piano-roll scene)
Run:     python3 compose.py
"""

import json
import os

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
from scipy.signal import butter, lfilter, resample_poly, sosfilt, fftconvolve

SR = 48000
DUR = 15.0
N = int(SR * DUR)
BEAT = 0.5  # 120 BPM
OFF = 1 / 30  # sound lands one frame after the picture
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261204)  # seeded: the score renders identically every time


# ---------------------------------------------------------------- helpers
def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tt(n):
    return np.arange(n) / SR


def stereo():
    return np.zeros((N, 2))


def place(bus, sig, t, pan=0.0, gain=1.0):
    """Mix a mono or stereo signal into bus at picture time t (+1 frame)."""
    i = int(round((t + OFF) * SR))
    if i >= N:
        return
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], axis=1)
    j = min(N, i + len(sig))
    bus[i:j] += sig[: j - i] * gain


def saw(freq, n, phase0=0.0):
    """Band-limited (polyBLEP) sawtooth. freq: scalar or per-sample array."""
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
    """Time-varying filter without zipper noise: morph between a bank of static filters.

    fcs is a per-sample cutoff (or band centre). Each output sample interpolates, on a log-frequency
    axis, between the two statically filtered copies whose cutoffs bracket fcs[i].
    """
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
    """Attack/decay/sustain then release starting at `hold` seconds."""
    t = tt(n)
    hold = n / SR - r if hold is None else hold
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = np.clip((t - hold) / r, 0, 1)
    return e * (1 - rel) ** 2


def noise(n):
    return rng.standard_normal(n)


# ---------------------------------------------------------------- instruments
def kick(big=False):
    n = int(SR * (0.9 if big else 0.42))
    t = tt(n)
    f = (40 if big else 46) + ((190 if big else 150) - 46) * np.exp(-t / (0.05 if big else 0.032))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.5 if big else 0.24))
    click = hp(noise(n), 2500) * np.exp(-t / 0.0025) * 0.5
    return np.tanh(1.6 * (body + click)) * 0.9


def clap():
    n = int(SR * 0.45)
    t = tt(n)
    e = np.zeros(n)
    for k, d in enumerate([0.0, 0.011, 0.022]):
        m = t >= d
        e[m] += np.exp(-(t[m] - d) / 0.007) * (0.8 + 0.1 * k)
    e += np.exp(-np.maximum(t - 0.028, 0) / 0.13) * (t >= 0.028) * 0.55
    return bp(noise(n), 900, 2800) * e


def hat(open_=False):
    n = int(SR * (0.25 if open_ else 0.06))
    t = tt(n)
    return hp(noise(n), 7500, 3) * np.exp(-t / (0.09 if open_ else 0.018))


def tick():
    n = int(SR * 0.02)
    t = tt(n)
    return bp(noise(n), 2500 + rng.uniform(0, 2500), 9000) * np.exp(-t / 0.003)


def tok(freq):
    n = int(SR * 0.18)
    t = tt(n)
    tone = np.sin(2 * np.pi * freq * t + 1.5 * np.exp(-t / 0.01) * np.sin(2 * np.pi * freq * 2.3 * t))
    return tone * np.exp(-t / 0.045) + bp(noise(n), 1500, 6000) * np.exp(-t / 0.004) * 0.4


def pop():
    n = int(SR * 0.16)
    t = tt(n)
    f = 260 + 700 * np.exp(-t / 0.018)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05) + hp(noise(n), 3000) * np.exp(-t / 0.002) * 0.3


def bass_note(m, dur, cutoff=900, decay=0.35):
    n = int(SR * (dur + 0.05))
    t = tt(n)
    f = mtof(m)
    x = 0.65 * saw(f, n) + 0.55 * np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f / 2 * t)
    fenv = cutoff * (0.45 + 0.55 * np.exp(-t / 0.08))
    x = sweep_filter(x, "low", fenv, bands=8)
    return x * env_adsr(n, a=0.003, d=decay, s=0.55, r=0.04, hold=dur)


def supersaw(notes, dur, cutoff, voices=5, detune=0.11, release=0.25):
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
    e = env_adsr(n, a=0.02, d=0.6, s=0.8, r=release, hold=dur)
    return out * e[:, None]


def pluck(m, dur=0.25, cutoff=3200):
    n = int(SR * (dur + 0.2))
    t = tt(n)
    x = saw(mtof(m), n) * 0.6 + saw(mtof(m) * 1.004, n) * 0.4
    x = sweep_filter(x, "low", cutoff * (0.25 + 0.75 * np.exp(-t / 0.06)), bands=8)
    return x * np.exp(-t / 0.16)


def bell(m, dur, vel=1.0):
    """Two-operator FM electric-bell lead (+ a fast 'tine' and an octave-down body)."""
    n = int(SR * (dur + 0.6))
    t = tt(n)
    f = mtof(m)
    idx = 2.0 * np.exp(-t / 0.22) + 0.35
    tone = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 2 * f * t))
    tine = np.sin(2 * np.pi * f * t + 2.5 * np.exp(-t / 0.03) * np.sin(2 * np.pi * 7 * f * t)) * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * f / 2 * t) * 0.22
    e = env_adsr(n, a=0.003, d=0.5, s=0.45, r=0.22, hold=dur)
    return (tone * 0.8 + tine * 0.35 + body) * e * vel


def whoosh(take):
    dur, lo, hi, tail = [(0.32, 350, 4200, 0.16), (0.28, 700, 6000, 0.12), (0.4, 250, 3000, 0.2)][take]
    n = int(SR * (dur + tail))
    t = tt(n)
    rise = np.clip(t / dur, 0, 1) ** 2.2
    fall = np.exp(-np.maximum(t - dur, 0) / (tail / 3))
    fc = lo * (hi / lo) ** np.clip(t / dur, 0, 1)
    x = sweep_filter(noise(n), "band", fc)
    x *= rise * fall
    # pans right -> left: the frame's content travels left
    p = np.clip(t / (dur + tail), 0, 1)
    pan = 0.7 - 1.4 * p
    return np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], axis=1) * 1.4, dur


def reverb_ir(seconds=1.8, decay=0.45, seed=7):
    r = np.random.default_rng(seed)
    n = int(SR * seconds)
    t = tt(n)
    ir = r.standard_normal((n, 2)) * np.exp(-t / decay)[:, None]
    ir = lp(ir, 6500, 2)
    ir[: int(SR * 0.012)] = 0  # pre-delay
    return ir / np.sqrt(np.sum(ir ** 2) / 2)


# ---------------------------------------------------------------- the score (picture time, seconds)
CHORDS = {  # bar -> pad voicing
    0: [57, 60, 64, 69],  # Am
    1: [53, 57, 60, 64],  # Fmaj7
    2: [55, 60, 64, 67],  # C
    3: [55, 59, 62, 67],  # G
    4: [57, 60, 64, 69],  # Am
    5: [53, 57, 60, 65],  # F (breakdown)
}
ROOTS = {1: 41, 2: 36, 3: 43, 4: 45}  # bass roots: F2 C2 G2 A2
ARP = {0: [57, 60, 64, 69], 1: [53, 57, 60, 64], 2: [55, 60, 64, 67], 3: [55, 59, 62, 67], 4: [57, 60, 64, 69]}
LEAD = [  # (beat, midi, length in beats)  bars 4-5 of the film = beats 12-19
    (12.0, 74, 0.5), (12.5, 71, 0.5), (13.0, 74, 0.5), (13.5, 79, 1.0), (14.5, 76, 0.5), (15.0, 74, 1.0),
    (16.0, 72, 0.5), (16.5, 76, 0.5), (17.0, 81, 1.0), (18.0, 79, 0.5), (18.5, 76, 0.5), (19.0, 72, 0.5),
    (19.5, 74, 0.5),
]
IMPACT = 12.0
GATE = (11.75, 12.0)  # the dramatic comma: total silence

kick_times = [1.5] + [b * BEAT for b in range(4, 21)]  # thump at the caret->dot, then 2.0 .. 10.0
clap_times = [4.5, 5.5, 6.5, 7.5, 8.5, 9.5]
cuts = [2.0, 4.0, 6.0, 10.0]

music, inst, verb, dly = stereo(), stereo(), stereo(), stereo()  # music = drums/fx, inst = ducked
score = {"bpm": 120, "lead": [], "bass": [], "kick": [], "impact": IMPACT}

# typing ticks: one every 2 frames while the code types (frames 3..33)
for f in range(3, 34, 2):
    place(music, tick(), f / 30, pan=rng.uniform(-0.3, 0.3), gain=0.16)
place(music, pop(), 1.5, gain=0.45)  # caret becomes the dot
place(verb, pop(), 1.5, gain=0.12)

# drums
for k in kick_times:
    place(music, kick(), k, gain=0.55 if k == 1.5 else 0.92)
    score["kick"].append(round(k, 3))
for c in clap_times:
    place(music, clap(), c, gain=0.42, pan=0.05)
    place(verb, clap(), c, gain=0.22)
for b in range(4, 20):  # 2.0 .. 10.0
    t0 = b * BEAT
    place(music, hat(), t0 + 0.25, pan=0.35, gain=0.13)
    if b >= 8:  # from 4.0: sixteenths
        place(music, hat(), t0 + 0.125, pan=0.45, gain=0.05)
        place(music, hat(), t0 + 0.375, pan=0.45, gain=0.05)
place(music, hat(True), 9.75, pan=0.3, gain=0.12)

# the dot's own sounds: bounce, landing, curve impact
place(music, tok(820), 2.5, pan=0.25, gain=0.30)
place(music, tok(610), 3.0, pan=-0.1, gain=0.34)
place(music, tok(540), 5.0, pan=0.1, gain=0.34)
place(verb, tok(540), 5.0, gain=0.12)
n = int(SR * 0.75)
tm = tt(n)
rise = bp(noise(n), 2000, 9000) * (tm / 0.75) ** 3  # short rise as the dot accelerates along the curve
place(music, rise * 0.22, 4.25, pan=-0.2)

# whooshes on the cuts, three takes rotated
for i, c in enumerate(cuts):
    w, d = whoosh([0, 1, 0, 2][i])
    place(music, w, c - d, gain=0.30 if i < 3 else 0.22)

# bass: eighths, sidechained later
for bar, root in ROOTS.items():
    for e, step in enumerate([0, 0, 12, 0, 0, 0, 12, 0]):
        t0 = bar * 2.0 + e * 0.25
        place(inst, bass_note(root + step, 0.22), t0, gain=0.34)
        score["bass"].append([round(t0, 3), root + step, 0.25])
place(inst, bass_note(41, 1.75, cutoff=500, decay=1.2), 10.0, gain=0.34)  # breakdown: held F
score["bass"].append([10.0, 41, 1.75])

# pad
for bar, notes in CHORDS.items():
    t0 = bar * 2.0
    if bar == 0:
        p = supersaw(notes, 2.0, 750)
        place(inst, p, t0, gain=0.5)
    elif bar == 5:
        n5 = int(SR * 1.75)
        fc = 700 * (9000 / 700) ** (np.arange(n5) / n5) ** 1.6
        fc = np.concatenate([fc, np.full(int(SR * 0.25), 9000)])
        p = supersaw(notes, 1.75, fc, release=0.25)
        p *= np.linspace(0.6, 1.25, len(p))[:, None]
        place(inst, p, t0, gain=0.26)
    else:
        p = supersaw(notes, 2.0, 1700)
        place(inst, p, t0, gain=0.24)
        place(verb, p, t0, gain=0.05)

# arpeggio: eighths in bar 1, sixteenths after
for bar, notes in ARP.items():
    step = 0.25 if bar == 0 else 0.125
    seq = notes + notes[1:3][::-1]
    for k in range(int(2.0 / step)):
        t0 = bar * 2.0 + k * step
        m = seq[k % len(seq)] + (12 if (bar >= 3 and k % 8 == 7) else 0)
        g = 0.16 if bar == 0 else 0.05 if bar in (3, 4) else 0.065
        sgn = 1 if k % 2 else -1
        place(inst, pluck(m, cutoff=2200 if bar == 0 else 3400), t0, pan=0.45 * sgn, gain=g)
        place(verb, pluck(m), t0, gain=g * 0.5)

# lead melody (on screen in the piano roll)
for beat, m, ln in LEAD:
    t0 = beat * BEAT
    b = bell(m, ln * BEAT - 0.02)
    place(inst, b, t0, gain=0.30)
    place(dly, b, t0, gain=0.10)
    place(verb, b, t0, gain=0.12)
    score["lead"].append([round(t0, 3), m, ln * BEAT])

# breakdown riser 10.0 -> 11.75
n = int(SR * 1.75)
tr = tt(n)
u = tr / 1.75
rz = sweep_filter(noise(n), "band", 300 * (9000 / 300) ** u) * u ** 2.2
siren = lp(saw(110 * 2 ** (3 * u ** 1.3), n), 5000) * u ** 1.8 * 0.35
place(music, rz * 0.5 + siren * 0.25, 10.0, pan=0.0)
roll = [10.5 + k * 0.25 for k in range(2)] + [11.0 + k * 0.125 for k in range(4)] + [11.5 + k * 0.0625 for k in range(4)]
for i, r0 in enumerate(roll):
    place(music, clap(), r0, gain=0.12 + 0.05 * i, pan=0.0)

# impact at 12.0 — C(add9)
place(music, kick(big=True), IMPACT, gain=1.0)
n = int(SR * 2.6)
ts = tt(n)
sub = np.sin(2 * np.pi * np.cumsum(65.4 + 40 * np.exp(-ts / 0.06)) / SR) * np.exp(-ts / 0.9)
place(music, sub, IMPACT, gain=0.42)
crash = hp(noise(int(SR * 2.8)), 3500, 2) * np.exp(-tt(int(SR * 2.8)) / 0.7)
place(music, crash, IMPACT, gain=0.12, pan=0.1)
place(verb, crash, IMPACT, gain=0.25)
n = int(SR * 2.8)
fc = 1300 + 6500 * np.exp(-np.arange(n) / (SR * 0.7))
imp = supersaw([48, 55, 62, 64, 67, 72], 2.5, fc, voices=7, release=0.3)
place(music, imp, IMPACT, gain=0.34)
place(verb, imp, IMPACT, gain=0.12)
for k, m in enumerate([76, 79, 84]):
    b = bell(m, 2.0, vel=0.9)
    place(music, b, IMPACT + 0.015 * k, gain=0.26, pan=(k - 1) * 0.3)
    place(dly, b, IMPACT + 0.015 * k, gain=0.09)
    place(verb, b, IMPACT, gain=0.12)
place(music, bass_note(36, 2.4, cutoff=700, decay=1.5), IMPACT, gain=0.40)
score["impactChord"] = [48, 55, 62, 64, 67, 72, 76, 79, 84]

# ---------------------------------------------------------------- mix
t_all = np.arange(N) / SR
# sidechain: duck the instrument bus under each kick
duck = np.ones(N)
for k in kick_times[1:]:
    i = int((k + OFF) * SR)
    seg = t_all[i:] - t_all[i]
    d = 1 - 0.38 * np.exp(-seg / 0.11) * (seg < 0.45)
    duck[i:] = np.minimum(duck[i:], d)
duck, _ = lfilter([0.02], [1, -0.98], duck, zi=[0.98])  # smooth (≈1 ms)
inst *= duck[:, None]  # sidechain pump on pad, bass, arp, lead — drums keep their punch
music += inst

# ping-pong dotted-eighth delay on the lead
dt_ = int(SR * 0.375)
echo = np.zeros_like(dly)
src = dly.copy()
for k in range(1, 5):
    g = 0.42 ** k
    s = np.zeros_like(src)
    s[dt_ * k :] = src[: -dt_ * k]
    if k % 2:
        s = s[:, ::-1]
    echo += s * g
echo = lp(echo, 4500)

ir = reverb_ir()
wet = np.stack([fftconvolve(verb[:, c] + echo[:, c] * 0.3, ir[:, c])[:N] for c in range(2)], axis=1)
mix = music + echo + wet * 0.55

# the comma: hard silence before the impact (5 ms ramps)
g = np.ones(N)
a, b = int((GATE[0] + OFF) * SR), int((GATE[1] + OFF) * SR) - 1
ramp = int(0.005 * SR)
g[a : b] = 0
g[a - ramp : a] = np.linspace(1, 0, ramp)
mix *= g[:, None]
# fade-in 5 ms and fade-out over the last second
mix[:ramp] *= np.linspace(0, 1, ramp)[:, None]
fo = int(SR * 1.0)
mix[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]

mix = hp(mix, 28, 2)  # clear sub-rumble


# ---------------------------------------------------------------- master: loudness + true-peak limit
def true_peak(x):
    return np.max(np.abs(resample_poly(x, 4, 1, axis=0)))


def limit(x, ceiling):
    look = int(SR * 0.003)
    peak = maximum_filter1d(np.max(np.abs(x), axis=1), size=2 * look + 1)
    gain = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    smooth = lfilter([1 - 0.999], [1, -0.999], gain - 1) + 1  # release ~20 ms
    gain = np.minimum(gain, smooth)
    return x * gain[:, None]


meter = pyln.Meter(SR)
mix = np.tanh(mix * 1.2) / 1.2  # gentle saturation glue
for _ in range(4):
    lufs = meter.integrated_loudness(mix)
    mix *= 10 ** ((-14.0 - lufs) / 20)
    mix = limit(mix, 10 ** (-1.6 / 20))
lufs = meter.integrated_loudness(mix)
tp = 20 * np.log10(true_peak(mix))
if tp > -1.0:
    mix *= 10 ** ((-1.05 - tp) / 20)
lufs = meter.integrated_loudness(mix)
tp = 20 * np.log10(true_peak(mix))

os.makedirs(os.path.join(HERE, "..", "assets"), exist_ok=True)
wavfile.write(os.path.join(HERE, "..", "assets", "music.wav"), SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
with open(os.path.join(HERE, "score.json"), "w") as fh:
    json.dump(score, fh)
print(f"music.wav  {DUR:.1f}s  integrated {lufs:.1f} LUFS  true peak {tp:.2f} dBTP")
