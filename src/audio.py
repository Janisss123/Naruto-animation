"""Original procedural film score + sound design + final mix.
Everything is synthesized from scratch (royalty-free, owned by the creator)."""
import json, os, sys, math
import numpy as np
import soundfile as sf
from scipy import signal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
TOTAL = 150.0
N = int(TOTAL * SR)
rng = np.random.default_rng(7)

BUILD = os.environ.get('BUILD', 'build')
TL = json.load(open(ROOT + '/' + BUILD + '/timeline.json'))
SEGS = TL['segments']
SHOT = {}
for s in SEGS:
    SHOT.setdefault(s['shot'], s['start'])
SHOT['hook'] = 0.0

def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def t_arr(d):
    return np.arange(int(d * SR)) / SR

def adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    env = np.ones(n) * s
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = min(na, n); env[:na] = np.linspace(0, 1, na) if na else env[:na]
    nd = min(nd, n - na)
    if nd > 0:
        env[na:na + nd] = np.linspace(1, s, nd)
    if nr > 0 and nr < n:
        env[-nr:] *= np.linspace(1, 0, nr)
    return env

def lp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), 'low')
    return signal.lfilter(b, a, x)

def hp(x, fc, order=2):
    b, a = signal.butter(order, max(fc / (SR / 2), 0.0001), 'high')
    return signal.lfilter(b, a, x)

def bp(x, f1, f2, order=2):
    b, a = signal.butter(order, [f1 / (SR / 2), min(f2 / (SR / 2), 0.99)], 'band')
    return signal.lfilter(b, a, x)

def saw(f, t, detune=0.0):
    ph = (f * (1 + detune)) * t
    return 2 * (ph - np.floor(ph + 0.5))

class Bus:
    def __init__(self):
        self.L = np.zeros(N); self.R = np.zeros(N)
    def add(self, x, start, gain=1.0, pan=0.0):
        i = int(start * SR)
        if i >= N or i + len(x) <= 0:
            return
        if i < 0:
            x = x[-i:]; i = 0
        x = x[:N - i]
        gl = gain * math.cos((pan + 1) * math.pi / 4) * 1.414
        gr = gain * math.sin((pan + 1) * math.pi / 4) * 1.414
        self.L[i:i + len(x)] += x * gl
        self.R[i:i + len(x)] += x * gr
    def stereo(self):
        return np.stack([self.L, self.R], 1)

# ------------------------------------------------------------------ instruments
def pad(notes, dur, bright=1200, att=0.8, rel=1.2, voices=4):
    t = t_arr(dur)
    out = np.zeros(len(t))
    for m in notes:
        f = mtof(m)
        for v in range(voices):
            out += saw(f, t + rng.random(), (v - voices / 2) * 0.004)
    out = lp(out, bright, 2) / (len(notes) * voices)
    return out * adsr(len(t), att, 0.3, 0.85, rel)

def choir(notes, dur, att=1.0, rel=1.5):
    t = t_arr(dur)
    out = np.zeros(len(t))
    vib = 1 + 0.006 * np.sin(2 * math.pi * 5.2 * t)
    for m in notes:
        f = mtof(m)
        for v in range(3):
            ph = np.cumsum(f * vib * (1 + (v - 1) * 0.005)) / SR
            out += saw(1, ph)
    out = bp(out, 350, 1400, 2) * 0.6 + bp(out, 2400, 3200, 1) * 0.15
    return out / (len(notes) * 3) * 2.2 * adsr(len(t), att, 0.3, 0.9, rel)

def strings_stac(m, dur=0.22):
    t = t_arr(dur)
    f = mtof(m)
    x = saw(f, t, 0.0) + saw(f, t, 0.006) + saw(f, t, -0.005)
    x = lp(x, 2600, 2) / 3
    return x * adsr(len(t), 0.005, 0.08, 0.5, 0.08)

def brass(notes, dur, att=0.05):
    t = t_arr(dur)
    out = np.zeros(len(t))
    for m in notes:
        f = mtof(m)
        out += saw(f, t, 0.002) + saw(f, t, -0.003)
    env = adsr(len(t), att, 0.25, 0.7, min(0.4, dur * 0.4))
    # filter sweep feel: blend dark and bright
    dark = lp(out, 700); bright = lp(out, 2600)
    k = np.clip(np.exp(-t * 3), 0, 1)
    out = dark * (1 - k) + bright * k
    return out / (len(notes) * 2) * env * 1.4

def piano(m, dur=2.5, vel=1.0):
    t = t_arr(dur)
    f = mtof(m)
    x = np.zeros(len(t))
    for h, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12), (5, 0.06)):
        x += a * np.sin(2 * math.pi * f * h * t * (1 + 0.0004 * h * h)) * np.exp(-t * (1.6 + h * 0.9))
    x *= np.minimum(1, t / 0.004)
    return x * 0.5 * vel

def flute(notes, step, legato=0.95):
    """notes: list of (midi or None, beats)"""
    pieces = []
    for m, beats in notes:
        d = beats * step
        t = t_arr(d)
        if m is None:
            pieces.append(np.zeros(len(t))); continue
        f = mtof(m)
        vib = 1 + 0.008 * np.sin(2 * math.pi * 5.5 * t) * np.minimum(1, t / 0.4)
        ph = np.cumsum(f * vib) / SR
        x = np.sin(2 * math.pi * ph) + 0.25 * np.sin(4 * math.pi * ph) + 0.08 * np.sin(6 * math.pi * ph)
        br = bp(rng.standard_normal(len(t)), f * 0.9, min(f * 3, 20000), 1) * 0.12
        env = adsr(len(t), 0.06, 0.1, 0.85, min(0.15, d * 0.3))
        pieces.append((x + br) * env * 0.5)
    return np.concatenate(pieces)

def taiko(pitch=1.0, dur=1.2, vel=1.0):
    t = t_arr(dur)
    f = (55 + 70 * np.exp(-t * 25)) * pitch
    ph = np.cumsum(f) / SR
    body = np.sin(2 * math.pi * ph) * np.exp(-t * 4.5)
    hit = lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 40) * 0.7
    return np.tanh((body + hit) * 1.6) * vel * 0.8

def tom(pitch=1.0, vel=0.7):
    t = t_arr(0.5)
    f = (110 + 80 * np.exp(-t * 30)) * pitch
    ph = np.cumsum(f) / SR
    return (np.sin(2 * math.pi * ph) * np.exp(-t * 9) + lp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 50) * 0.4) * vel * 0.6

def snare(vel=0.6):
    t = t_arr(0.35)
    n = hp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 18)
    b = np.sin(2 * math.pi * 190 * t) * np.exp(-t * 25)
    return (n * 0.6 + b * 0.5) * vel * 0.6

def hat(vel=0.3):
    t = t_arr(0.08)
    return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 60) * vel * 0.4

def sub_boom(dur=2.5, vel=1.0):
    t = t_arr(dur)
    f = 30 + 60 * np.exp(-t * 6)
    ph = np.cumsum(f) / SR
    return np.sin(2 * math.pi * ph) * np.exp(-t * 1.6) * vel

# ------------------------------------------------------------------ SFX
def noise(d):
    return rng.standard_normal(int(d * SR))

def sfx_thunder(d=4.0):
    t = t_arr(d)
    crack = hp(noise(d), 2000) * np.exp(-t * 18) * 0.8
    rumble = lp(noise(d), 180, 2) * (np.exp(-t * 0.9) * (1 - np.exp(-t * 12))) * 6
    flutter = 1 + 0.5 * np.sin(2 * math.pi * 7 * t + 3 * np.sin(2 * math.pi * 1.3 * t))
    return np.tanh((crack + rumble * flutter) * 0.9)

def sfx_whoosh(d=0.8, up=True, f0=300, f1=3000):
    t = t_arr(d)
    x = noise(d)
    out = np.zeros(len(t))
    nseg = 24
    L = len(t) // nseg + 1
    for i in range(nseg):
        k = i / (nseg - 1)
        fc = f0 + (f1 - f0) * (k if up else 1 - k)
        seg_ = bp(x[i * L:(i + 1) * L + 400], fc * 0.7, fc * 1.3, 1)
        out[i * L:i * L + len(seg_)] += seg_[:len(out) - i * L]
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    return out * env * 1.5

def sfx_impact(vel=1.0):
    d = 2.0
    t = t_arr(d)
    x = sub_boom(d, 1.0) * 0.9 + lp(noise(d), 900) * np.exp(-t * 10) * 1.2 + hp(noise(d), 3000) * np.exp(-t * 30) * 0.4
    return np.tanh(x * 1.3) * vel

def sfx_crack(d=0.5):
    t = t_arr(d)
    x = np.zeros(len(t))
    for k in range(14):
        i = int(rng.uniform(0, min(0.35, d - 0.02)) * SR)
        L = int(0.01 * SR)
        x[i:i + L] += hp(rng.standard_normal(L), 2500) * rng.uniform(0.4, 1)
    return x * np.exp(-t * 4) * 1.2

def sfx_shatter(d=1.5):
    t = t_arr(d)
    x = hp(noise(d), 3000) * np.exp(-t * 3) * 0.5
    for k in range(40):
        i = int(rng.uniform(0, max(0.05, d - 0.2)) * SR)
        f = rng.uniform(3000, 9000)
        L = min(int(0.15 * SR), len(x) - i)
        tt = np.arange(L) / SR
        x[i:i + L] += np.sin(2 * math.pi * f * tt) * np.exp(-tt * 40) * rng.uniform(0.1, 0.4)
    return x

def sfx_rasengan(d=4.0, dark=False):
    t = t_arr(d)
    lfo = 0.5 + 0.5 * np.sin(2 * math.pi * (6 + 10 * t / d) * t)
    x = bp(noise(d), 400, 2500, 2) * (0.5 + 0.5 * lfo)
    f = 120 + 200 * t / d
    tone = np.sin(2 * math.pi * np.cumsum(f) / SR) * 0.3
    if dark:
        tone += np.sin(2 * math.pi * np.cumsum(f * 0.5) / SR) * 0.4
    env = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.3)
    return (x * 0.8 + tone) * env

def sfx_chidori(d=2.5):
    t = t_arr(d)
    x = np.zeros(len(t))
    n = int(d * 260)
    for k in range(n):
        i = int(rng.uniform(0, d - 0.03) * SR)
        L = int(rng.uniform(0.002, 0.012) * SR)
        x[i:i + L] += hp(rng.standard_normal(L), 4000) * rng.uniform(0.2, 1)
    chirp = np.sin(2 * math.pi * (2500 + 800 * np.sin(2 * math.pi * 30 * t)) * t) * 0.08
    env = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.2)
    return (x + chirp) * env * 0.9

def sfx_scrape(d=2.0):
    t = t_arr(d)
    x = bp(noise(d), 2500, 6000, 2)
    am = 0.6 + 0.4 * np.sign(np.sin(2 * math.pi * 38 * t))
    ring = np.sin(2 * math.pi * 3150 * t) * 0.15 + np.sin(2 * math.pi * 4720 * t) * 0.08
    env = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.1)
    return (x * am + ring) * env * 0.7

def sfx_door(vel=1.0):
    d = 0.7; t = t_arr(d)
    return (lp(noise(d), 400) * np.exp(-t * 14) * 2 + np.sin(2 * math.pi * 70 * t) * np.exp(-t * 10)) * vel * 0.7

def sfx_heartbeat():
    d = 0.9; t = t_arr(d)
    beat = lambda t0: np.sin(2 * math.pi * 50 * (t - t0)) * np.exp(-np.maximum(0, t - t0) * 14) * (t >= t0)
    return (beat(0) + 0.7 * beat(0.28)) * 0.9

def sfx_growl(d=2.5):
    t = t_arr(d)
    f = 55 + 8 * np.sin(2 * math.pi * 3 * t)
    x = saw(1, np.cumsum(f) / SR) * 0.6 + lp(noise(d), 300) * 0.8
    x = lp(x, 500) * (0.6 + 0.4 * np.sin(2 * math.pi * 11 * t))
    env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.6)
    return np.tanh(x * 2) * env * 0.8

def sfx_riser(d=2.0):
    t = t_arr(d)
    f = 200 * (8 ** (t / d))
    tone = saw(1, np.cumsum(f) / SR) * 0.15
    return (lp(tone, 4000) + sfx_whoosh(d, True, 300, 6000)[:len(t)] * 0.6) * (t / d) ** 2

def sfx_rain(d):
    x = bp(noise(d), 800, 9000, 1)
    x2 = lp(noise(d), 600) * 0.6
    return (x * 0.5 + x2) * 0.25

def sfx_wind(d):
    t = t_arr(d)
    x = noise(d)
    out = bp(x, 200, 900, 1) * (0.6 + 0.4 * np.sin(2 * math.pi * 0.3 * t))
    return out * 0.6

# ------------------------------------------------------------------ score
BPM = 90
B = 60 / BPM
DM = {'Dm': [50, 57, 62, 65], 'Bb': [46, 53, 58, 62], 'F': [41, 53, 57, 60], 'C': [48, 55, 60, 64], 'Gm': [43, 55, 58, 62],
      'A': [45, 52, 57, 61], 'D': [50, 57, 62, 66], 'Am': [45, 52, 57, 60], 'Eb': [51, 58, 63, 67]}

def section_pad(bus, start, end, prog, gain=0.25, bright=1200, voices=4, choir_g=0.0, bars_per=1):
    bar = 4 * B * bars_per
    k = 0; t0 = start
    while t0 < end - 0.05:
        d = min(bar, end - t0)
        ch = DM[prog[k % len(prog)]]
        bus.add(pad(ch, d + 0.6, bright, 0.4, 0.8, voices), t0, gain)
        if choir_g:
            bus.add(choir([n + 12 for n in ch[1:]], d + 0.6), t0, choir_g, 0.0)
        bus.add(pad([ch[0] - 12], d + 0.4, 300, 0.2, 0.5, 2), t0, gain * 1.2)
        t0 += bar; k += 1

def section_ostinato(bus, start, end, prog, gain=0.18, pattern=(0, 2, 1, 2, 3, 2, 1, 2), sub=2):
    step = B / sub
    k = 0; t0 = start
    while t0 < end - 0.01:
        bi = int((t0 - start) / (4 * B))
        ch = DM[prog[bi % len(prog)]]
        m = ch[pattern[k % len(pattern)]] + 12
        bus.add(strings_stac(m, step * 0.9), t0, gain, -0.3 if k % 2 else 0.3)
        t0 += step; k += 1

def section_drums(bus, start, end, style='epic', gain=1.0):
    t0 = start; k = 0
    while t0 < end - 0.01:
        beat = k % 8
        if style == 'epic':
            if beat in (0, 3, 6):
                bus.add(taiko(1.0, 1.2, 1.0), t0, 0.55 * gain)
            if beat in (2, 5):
                bus.add(taiko(1.4, 0.8, 0.7), t0, 0.35 * gain, 0.3)
            if beat in (4,):
                bus.add(snare(0.8), t0, 0.35 * gain)
            bus.add(hat(0.6 if beat % 2 == 0 else 0.3), t0, 0.3 * gain, 0.4)
            bus.add(hat(0.3), t0 + B / 2, 0.25 * gain, 0.4)
            if beat == 7:
                for j in range(4):
                    bus.add(tom(1.6 - j * 0.15, 0.6), t0 + j * B / 4, 0.35 * gain, -0.4 + j * 0.25)
        elif style == 'pulse':
            if beat % 2 == 0:
                bus.add(taiko(0.8, 1.4, 0.8), t0, 0.45 * gain)
        elif style == 'heavy':
            if beat in (0, 4):
                bus.add(taiko(0.7, 1.8, 1.0), t0, 0.7 * gain)
                bus.add(sub_boom(1.5, 0.6), t0, 0.35 * gain)
            if beat in (2, 6):
                bus.add(snare(1.0), t0, 0.35 * gain)
        t0 += B; k += 1

def melody(bus, start, notes, step, gain=0.22, inst='flute', pan=0.1):
    if inst == 'flute':
        bus.add(flute(notes, step), start, gain, pan)
    else:
        t0 = start
        for m, beats in notes:
            if m is not None:
                bus.add(piano(m, max(1.5, beats * step * 1.5)), t0, gain, pan)
            t0 += beats * step

def build_music():
    mus = Bus()
    S = SHOT
    # --- hook 0 - village
    end0 = S['village']
    mus.add(sfx_impact(1.0), 0.0, 0.6)
    mus.add(brass(DM['Dm'], 2.4, 0.01), 0.0, 0.35)
    mus.add(choir([62, 65, 69], 5.4, 0.3, 1.0), 0.0, 0.35)
    mus.add(pad([38, 50], end0 + 1, 400, 0.05, 1.0, 3), 0.0, 0.4)
    for k in range(int(end0 / B)):
        mus.add(taiko(1.0 if k % 2 == 0 else 1.3, 1.2, 0.9), k * B, 0.5)
    mus.add(brass(DM['Bb'], 2.0, 0.02), S['hook2'], 0.3)
    mus.add(sfx_riser(1.8), end0 - 1.8, 0.35)
    # --- sad (village .. storm)
    a, b = S['village'], S['storm']
    section_pad(mus, a, b, ['Dm', 'Bb', 'Gm', 'A'], 0.14, 900, 3)
    sad = [(69, 1), (67, 0.5), (65, 0.5), (64, 1), (62, 1), (65, 1.5), (64, 0.5), (62, 1), (61, 1),
           (62, 1), (57, 1), (58, 1), (60, 1), (62, 2), (None, 2),
           (69, 1), (70, 1), (69, 1), (65, 1), (67, 1.5), (65, 0.5), (64, 2), (62, 3), (None, 1)]
    melody(mus, a + 0.2, sad, B, 0.3, 'piano', -0.1)
    mus.add(sfx_growl(2.4), S['cell2'], 0.55)
    for k in range(3):
        mus.add(sfx_heartbeat(), S['cell2'] + 0.2 + k * 0.85, 0.6)
    # --- pain / tension (storm .. rain)
    a, b = S['storm'], S['rain']
    mus.add(pad([38, 45], S['hand'] - a + 0.5, 350, 1.0, 0.6, 3), a, 0.4)
    section_drums(mus, a + 0.5, S['hand'], 'pulse', 0.9)
    section_ostinato(mus, S['pain_talk'], S['hand'], ['Dm', 'Dm', 'Bb', 'A'], 0.08, (0, 1, 0, 1), 4)
    section_pad(mus, S['hand'], b, ['F', 'C', 'Dm', 'Bb'], 0.16, 1400, 4, choir_g=0.12)
    melody(mus, S['hand'] + 0.3, [(72, 1.5), (74, 0.5), (72, 1), (69, 1), (70, 2), (69, 1), (67, 1), (65, 3)], B, 0.18, 'flute')
    section_drums(mus, S['headband'], b, 'pulse', 1.0)
    mus.add(sfx_riser(1.5), b - 1.5, 0.3)
    # --- training / power (rain .. kakashi)
    a, b = S['rain'], S['kakashi']
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, 1500, 4, choir_g=0.08)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.10)
    section_drums(mus, a, S['kurama'], 'pulse', 1.0)
    section_drums(mus, S['kurama2'], b - 0.3, 'epic', 0.9)
    theme = [(62, 1), (65, 1), (69, 2), (67, 1), (65, 0.5), (64, 0.5), (62, 2), (60, 1), (62, 1), (65, 1.5), (67, 0.5), (69, 4),
             (72, 1), (70, 1), (69, 2), (67, 1), (65, 1), (64, 2), (65, 1), (67, 1), (69, 4)]
    melody(mus, a + 0.1, theme[:12], B, 0.2, 'flute')
    melody(mus, S['power'], theme, B, 0.24, 'flute')
    mus.add(choir([62, 65, 69, 74], b - S['power'], 0.3, 0.8), S['power'], 0.3)
    mus.add(brass(DM['Dm'], 1.5), S['power'], 0.3)
    mus.add(brass(DM['Bb'], 1.5), S['power2'] + 1.3, 0.25)
    # --- reactions (kakashi .. twist)
    a, b = S['kakashi'], S['twist']
    section_pad(mus, a, b, ['Bb', 'F', 'Gm', 'A'], 0.14, 1000, 3)
    melody(mus, a + 0.3, [(65, 1), (64, 1), (62, 2), (60, 1), (62, 1), (57, 2), (58, 1), (60, 1), (62, 1), (64, 1), (65, 2), (64, 2)], B, 0.24, 'piano')
    mus.add(sfx_impact(0.8), S['sasuke2'], 0.4)
    mus.add(brass([50, 56, 62], 1.4, 0.01), S['sasuke2'], 0.3)
    # --- twist (twist .. war)
    a, b = S['twist'], S['war']
    mus.add(sfx_impact(1.0), a, 0.5)
    mus.add(pad([38, 50, 57], b - a, 500, 0.05, 0.3, 3), a, 0.35)
    section_drums(mus, a + 1.2, b, 'pulse', 1.0)
    section_ostinato(mus, S['twist2'], b, ['Dm', 'Eb', 'Dm', 'A'], 0.1, (0, 3, 2, 3), 4)
    mus.add(sfx_riser(2.0), b - 2.0, 0.4)
    # --- war (war .. madara)
    a, b = S['war'], S['madara']
    mus.add(sfx_impact(1.0), a, 0.55)
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.14, 2200, 4, choir_g=0.12)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, b, 'epic', 1.0)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 3):
        t0 = a + k * 4 * B
        if t0 < b - 0.5:
            mus.add(brass(DM[ch], 1.2), t0, 0.22)
    melody(mus, a + 4 * B, theme, B, 0.22, 'flute')
    # --- madara heavy (madara .. arrive)
    a, b = S['madara'], S['arrive']
    mus.add(sfx_impact(1.0), a, 0.6)
    section_pad(mus, a, b, ['Dm', 'Eb'], 0.18, 800, 4, choir_g=0.15, bars_per=1)
    section_drums(mus, a, b, 'heavy', 1.0)
    mus.add(brass([38, 45, 50], 3.0, 0.3), a, 0.35)
    mus.add(brass([39, 46, 51], 3.0, 0.3), a + 4 * B, 0.35)
    # --- team 7 / combo (arrive .. ending)
    a, b = S['arrive'], S['ending']
    mus.add(sfx_impact(1.0), a, 0.55)
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.15, 2600, 4, choir_g=0.16)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a + 0.3, S['combo3'], 'epic', 1.1)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 4):
        t0 = a + k * 4 * B
        if t0 < S['combo3']:
            mus.add(brass(DM[ch], 2.2, 0.03), t0, 0.25)
    melody(mus, S['team7'], theme, B, 0.25, 'flute')
    mus.add(sfx_riser(2.5), S['combo3'] - 2.5, 0.45)
    mus.add(sub_boom(4.0, 1.0), S['combo3'], 0.6)
    mus.add(brass(DM['Dm'] + [74], 2.5, 0.01), S['combo3'], 0.35)
    # --- ending (ending .. end)
    a = S['ending']
    prog = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'C', 'D']
    section_pad(mus, a, TOTAL, prog, 0.15, 1800, 4, choir_g=0.14)
    section_ostinato(mus, S['ending_k'], TOTAL - 4, prog, 0.06, (0, 1, 2, 3), 2)
    end_theme = [(65, 1), (69, 1), (72, 2), (70, 1), (69, 1), (67, 2), (69, 1), (65, 1), (67, 2), (64, 2),
                 (65, 1), (69, 1), (72, 2), (74, 1), (72, 1), (70, 2), (69, 1), (67, 1), (69, 4), (66, 6)]
    melody(mus, S['ending_k'], end_theme, B, 0.24, 'flute')
    melody(mus, a + 0.2, [(58, 2), (60, 2), (62, 4), (57, 4)], B, 0.18, 'piano')
    for k in range(10):
        t0 = S['ending2'] + k * 2 * B
        if t0 < TOTAL - 3:
            mus.add(taiko(1.0, 1.4, 0.7), t0, 0.35)
    mus.add(choir([62, 66, 69, 74], 7.0, 0.5, 4.0), TOTAL - 7.5, 0.3)
    mus.add(brass(DM['D'], 5.0, 0.2), TOTAL - 7.5, 0.22)
    mus.add(sfx_impact(0.7), TOTAL - 7.5, 0.35)
    return mus

def build_sfx():
    fx = Bus()
    S = SHOT
    T = lambda shot, off=0.0: S[shot] + off
    # storms / rain beds
    for a, b, g in ((0, T('village'), 0.25), (T('storm'), T('headband') + 2.8, 0.22), (T('rain'), T('konan') + 1.4, 0.25), (T('sasuke'), T('twist'), 0.12)):
        fx.add(sfx_rain(b - a) * np.minimum(1, np.minimum(t_arr(b - a), (b - a) - t_arr(b - a)) / 0.4), a, g)
    for tt in (0.05, 1.6, T('hook2', 0.6), T('hook2', 1.9), T('storm', 0.9), T('storm', 2.6), T('storm', 3.4), T('rain', 1.2), T('sasuke', 1.6)):
        fx.add(sfx_thunder(3.5), tt, 0.45, rng.uniform(-0.5, 0.5))
    fx.add(sfx_wind(T('village2') - T('village')), T('village'), 0.15)
    for i in range(4):
        fx.add(sfx_door(1.0), T('village2', 0.2 + i * 0.5 + 0.22), 0.6, -0.6 + i * 0.4)
    fx.add(sfx_crack(0.6), T('village2', 3.7), 0.7)
    fx.add(sfx_whoosh(0.6), T('valley') - 0.5, 0.12)
    fx.add(sfx_door(1.2), T('cell', 0.0), 0.5)
    fx.add(sfx_impact(0.6), T('pain_eyes'), 0.5)
    fx.add(sfx_whoosh(0.5, True, 600, 4000), T('pain_eyes') - 0.2, 0.4)
    fx.add(sfx_impact(0.7), T('hand', 0.35), 0.45)
    fx.add(sfx_whoosh(1.0, False), T('hand', 0.35), 0.4)
    fx.add(sfx_scrape(1.9), T('headband', 0.4), 0.45)
    fx.add(sfx_whoosh(0.7), T('cloak'), 0.55)
    fx.add(sfx_whoosh(1.0, True, 200, 2000), T('rain2', 0.6), 0.35)
    fx.add(sfx_impact(0.5), T('rain2', 0.8), 0.3)
    fx.add(sfx_whoosh(1.4, True, 1500, 5000) * 0.6, T('konan'), 0.1)
    fx.add(sfx_whoosh(0.5), T('itachi', 1.1), 0.3)
    fx.add(sfx_growl(3.0), T('kurama', 0.4), 0.45)
    fx.add(sfx_whoosh(0.5), T('kurama2'), 0.4)
    fx.add(sfx_impact(1.0), T('kurama2', 0.45), 0.65)
    fx.add(sfx_whoosh(1.5, True, 100, 1500), T('power'), 0.45)
    fx.add(sfx_rasengan(T('pain_nod') - T('power2'), True), T('power2'), 0.45)
    fx.add(sfx_whoosh(0.6), T('sasuke2') - 0.1, 0.3)
    fx.add(sfx_shatter(0.8), T('twist'), 0.35)
    fx.add(sfx_whoosh(0.4, True, 2000, 8000), T('tobi', 2.2), 0.45)
    fx.add(sfx_impact(0.7), T('tobi', 2.6), 0.35)
    for k, tt in enumerate((0.4, 1.0, 1.6)):
        fx.add(sfx_impact(0.8), T('war', tt), 0.4, -0.5 + k * 0.5)
    fx.add(sfx_whoosh(1.0, True, 150, 1200), T('war2', 0.2), 0.4)
    fx.add(sfx_whoosh(1.2), T('war3', 0.1), 0.5)
    fx.add(sfx_rasengan(2.5), T('war3', 0.3), 0.25)
    fx.add(sfx_impact(1.0), T('shinra', 0.4), 0.8)
    fx.add(sfx_whoosh(1.6, False, 200, 3000), T('shinra', 0.4), 0.5)
    fx.add(sfx_whoosh(0.6), T('mask', 0.3), 0.45)
    fx.add(sfx_impact(0.8), T('mask', 0.85), 0.6)
    fx.add(sfx_crack(0.6), T('mask', 0.95), 0.8)
    fx.add(sfx_shatter(1.5), T('mask', 1.4), 0.6)
    fx.add(sfx_growl(2.5) * 0.7, T('madara', 0.2), 0.35)
    fx.add(sfx_impact(1.0), T('madara2'), 0.75)
    fx.add(sfx_whoosh(0.8, False), T('madara2'), 0.5)
    fx.add(sfx_rasengan(3.6, True) * 0.6, T('madara3', 0.2), 0.35)
    fx.add(sfx_thunder(3.0), T('arrive', -0.15), 0.45)
    fx.add(sfx_chidori(2.0), T('arrive', 0.2), 0.45)
    fx.add(sfx_impact(0.9), T('arrive', 0.3), 0.6)
    fx.add(sfx_chidori(3.4), T('arrive2', 0.2), 0.35, 0.4)
    fx.add(sfx_whoosh(0.5), T('arrive2', 1.2), 0.3)
    fx.add(sfx_wind(3.5), T('team7'), 0.25)
    fx.add(sfx_chidori(3.0), T('combo'), 0.4, -0.5)
    fx.add(sfx_rasengan(3.0, True), T('combo'), 0.4, 0.5)
    fx.add(sfx_whoosh(0.8, True, 300, 5000), T('combo', 1.6), 0.45)
    fx.add(sfx_impact(1.0), T('combo2'), 0.55)
    fx.add(sfx_impact(1.0), T('combo3', 0.05), 0.9)
    fx.add(sfx_thunder(4.0), T('combo3', 0.1), 0.5)
    fx.add(sfx_wind(T('outro') - T('ending') + 6), T('ending'), 0.18)
    return fx

def reverb(x, rt=2.2, mix=0.25):
    n = int(rt * SR)
    t = np.arange(n) / SR
    out = np.zeros_like(x)
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / rt)
        ir = lp(ir, 5000)
        ir[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
        ir /= np.sqrt(np.sum(ir ** 2))
        out[:, ch] = signal.fftconvolve(x[:, ch], ir)[:len(x)]
    return x * (1 - mix) + out * mix * 1.2

def main():
    print('music...')
    mus = build_music().stereo()
    mus = reverb(mus, 2.6, 0.3)
    print('sfx...')
    fx = build_sfx().stereo()
    fx = reverb(fx, 1.4, 0.15)
    print('narration...')
    nar, sr = sf.read(ROOT + '/' + BUILD + '/narration.wav')
    nar = signal.resample_poly(nar, SR, sr)
    nar = np.pad(nar, (0, max(0, N - len(nar))))[:N]
    # light voice processing: high-pass, presence, gentle compression
    nar = hp(nar, 80)
    nar = nar + 0.25 * bp(nar, 2500, 5000, 1)
    env = np.sqrt(np.maximum(lp(nar ** 2, 8), 0))
    env = np.maximum(env, 1e-4)
    gain = np.minimum(1, (0.12 / env) ** 0.35)
    nar = nar * gain
    nar = nar / np.max(np.abs(nar)) * 0.9
    # sidechain ducking of music and sfx under speech
    sp_env = lp(np.abs(nar), 3)
    sp_env = np.convolve(sp_env, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
    duck = 1 - 0.55 * np.clip(sp_env / 0.08, 0, 1)
    mus = mus / (np.max(np.abs(mus)) + 1e-9) * 0.55
    fx = fx / (np.max(np.abs(fx)) + 1e-9) * 0.7
    mix = mus * duck[:, None] * 0.9 + fx * (0.35 + 0.65 * duck[:, None]) * 0.8 + np.stack([nar, nar], 1) * 1.0
    # fades
    fin = int(0.02 * SR); mix[:fin] *= np.linspace(0, 1, fin)[:, None]
    fo = int(2.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    sf.write(ROOT + '/' + BUILD + '/mix_raw.wav', mix.astype(np.float32), SR, subtype='FLOAT')
    sf.write(ROOT + '/' + BUILD + '/music_only.wav', (mus * 0.9).astype(np.float32), SR, subtype='FLOAT')
    print('done')

if __name__ == '__main__':
    main()
