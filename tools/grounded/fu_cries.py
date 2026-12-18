#!/usr/bin/env python3
"""Cries voor eigen soorten (Fully Ungrounded), gesynthetiseerd.

Additieve stem (harmonischen onder een formant-omhullende) + gevormde ruis,
korte galm, 8-bit mono 13379 Hz (zoals de latere-gen-cries in de expansion).
Gebruik: python3 tools/grounded/fu_cries.py [uitmap]
"""
import sys, os, wave
import numpy as np

SR = 13379
rng = np.random.default_rng(7)

def interp(pts, n):
    """pts = [(tijd_fractie, waarde), ...] -> curve van n samples."""
    t = np.linspace(0, 1, n)
    xs, ys = zip(*pts)
    return np.interp(t, xs, ys)

def formant_env(freqs, F, B, G):
    a = np.zeros_like(freqs)
    for f, b, g in zip(F, B, G):
        a += g / (1 + ((freqs - f) / (b / 2)) ** 2)
    return a

def syllable(dur, f0, vowels, amp, growl=0.0, breath=0.15, tilt=1.0, jitter=0.01):
    """f0/amp: lijsten (fractie, waarde); vowels: lijst (fractie, (F1,F2,F3))."""
    n = int(dur * SR)
    f = interp(f0, n) * (1 + jitter * np.cumsum(rng.normal(0, 1, n)) / np.sqrt(np.arange(1, n + 1)) * 3)
    phase = 2 * np.pi * np.cumsum(f) / SR
    ts = np.linspace(0, 1, n)
    vx = [v[0] for v in vowels]
    F = [np.interp(ts, vx, [v[1][i] for v in vowels]) for i in range(3)]
    B = [90, 130, 200]
    G = [1.0, 0.6, 0.25]
    out = np.zeros(n)
    for k in range(1, 60):
        fk = k * f
        mask = fk < SR / 2 - 200
        if not mask.any():
            break
        env = sum(g / (1 + ((fk - Fi) / (b / 2)) ** 2) for Fi, b, g in zip(F, B, G))
        env *= k ** (-0.5 * tilt) * mask
        out += env * np.sin(k * phase)
    if growl:  # subharmonische ruwheid (Makuhita-achtig gegrom)
        out *= 1 + growl * np.sin(phase / 2) * (0.7 + 0.3 * rng.random(n))
    a = interp(amp, n)
    out = out / (np.abs(out).max() + 1e-9) * a
    if breath:
        out += breath * shaped_noise(n, F) * a
    return out

def shaped_noise(n, F=None, band=None):
    """Ruis met formanten (F = lijst curves) of een vaste band (lo, hi)."""
    hop, win = 128, 256
    noise = rng.normal(0, 1, n + win)
    out = np.zeros(n + win)
    w = np.hanning(win)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    for i in range(0, n, hop):
        spec = np.fft.rfft(noise[i:i + win] * w)
        if F is not None:
            j = min(i, n - 1)
            env = formant_env(freqs, [F[0][j], F[1][j], F[2][j]], [200, 300, 400], [1, .7, .4])
        else:
            lo, hi = band
            env = ((freqs > lo) & (freqs < hi)).astype(float)
        out[i:i + win] += np.fft.irfft(spec * env) * w
    out = out[:n]
    return out / (np.abs(out).max() + 1e-9)

def reverb(x, t60=0.25, mix=0.18):
    n = int(t60 * SR)
    ir = rng.normal(0, 1, n) * np.exp(-6.9 * np.arange(n) / n)
    ir[0] = 0
    wet = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n), len(x) + n)
    wet = wet / (np.abs(wet).max() + 1e-9) * np.abs(x).max()
    y = np.concatenate([x, np.zeros(n)])
    return (1 - mix) * y + mix * wet

def place(dst, src, t):
    i = int(t * SR)
    end = min(len(dst), i + len(src))
    dst[i:end] += src[:end - i]

def lowpass(x, cutoff):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

# ---------- klinkers (F1, F2, F3) ----------
U = (330, 800, 2300)
O = (480, 900, 2400)
A = (720, 1200, 2500)
E_ = (500, 1800, 2500)
EI = (380, 2100, 2700)
H = (600, 1100, 2400)

def gnome_voice(f0base, heavy):
    """'houah': h-ruis -> oe -> a, met gegrom."""
    d = 0.42 + 0.22 * heavy
    v = syllable(d, [(0, f0base * 0.92), (0.3, f0base * 1.12), (0.65, f0base), (1, f0base * 0.78)],
                 [(0, U), (0.3, U), (0.6, A), (1, A)],
                 [(0, 0), (0.06, 0.8), (0.35, 1), (0.75, 0.8), (1, 0)],
                 growl=0.35 + 0.25 * heavy, breath=0.22, tilt=1.0 - 0.2 * heavy)
    h = shaped_noise(int(0.08 * SR), band=(400, 2600)) * np.linspace(0, 0.35, int(0.08 * SR))
    out = np.zeros(int((d + 0.12) * SR))
    place(out, h, 0)
    place(out, v, 0.06)
    if heavy:  # lagere laag: zwaarder
        sub = syllable(d, [(0, f0base * 0.46), (0.3, f0base * 0.56), (1, f0base * 0.39)],
                       [(0, U), (0.6, O), (1, O)], [(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], growl=0.5, breath=0)
        place(out, 0.3 * heavy * sub, 0.06)
    return out

def heyho(f0):
    """'hu-hu-hhey-ho!'"""
    out = np.zeros(int(1.45 * SR))
    for t, dur in ((0.0, 0.13), (0.19, 0.13)):
        place(out, 0.4 * shaped_noise(int(0.05 * SR), band=(500, 2400)) * np.linspace(0, 1, int(0.05 * SR)), t)
        place(out, 0.8 * syllable(dur, [(0, f0 * 1.0), (1, f0 * 0.9)], [(0, U), (1, U)],
                                  [(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)], growl=0.4, breath=0.3), t + 0.04)
    place(out, 0.5 * shaped_noise(int(0.09 * SR), band=(600, 3000)) * np.linspace(0, 1, int(0.09 * SR)), 0.39)
    place(out, syllable(0.36, [(0, f0 * 1.15), (0.3, f0 * 1.45), (1, f0 * 1.38)],
                        [(0, E_), (0.5, E_), (1, EI)], [(0, 0), (0.1, 1), (0.8, 0.95), (1, 0)],
                        growl=0.45, breath=0.15), 0.46)
    place(out, 0.4 * shaped_noise(int(0.06 * SR), band=(500, 2400)) * np.linspace(0, 1, int(0.06 * SR)), 0.82)
    place(out, syllable(0.5, [(0, f0 * 1.3), (0.25, f0 * 1.2), (1, f0 * 0.8)],
                        [(0, O), (1, (430, 800, 2300))], [(0, 0), (0.08, 1), (0.6, 0.85), (1, 0)],
                        growl=0.55, breath=0.15, tilt=0.8), 0.87)
    sub = syllable(1.35, [(0, f0 * 0.5), (0.4, f0 * 0.6), (1, f0 * 0.42)], [(0, U), (1, O)],
                   [(0, 0), (0.05, 0.6), (0.9, 0.6), (1, 0)], growl=0.6, breath=0)
    place(out, 0.18 * sub, 0.04)
    return out

def rock_layer(n):
    """Geblokkeld steen: korte lage tikken/kloppen in een hobbelig ritme."""
    out = np.zeros(n)
    t = 0.05
    while t < n / SR - 0.1:
        L = int(0.05 * SR)
        g = shaped_noise(L, band=(80, 2200)) * np.exp(-np.arange(L) / (0.012 * SR))
        tone = np.sin(2 * np.pi * rng.uniform(90, 180) * np.arange(L) / SR) * np.exp(-np.arange(L) / (0.02 * SR))
        place(out, rng.uniform(0.5, 1) * (0.7 * g + 0.6 * tone), t)
        t += rng.choice([0.07, 0.09, 0.12, 0.16])
    return lowpass(out, 2600)

def grass_layer(n):
    """Geritsel van bladeren: hoge ruis met fladderende amplitude."""
    x = shaped_noise(n, band=(1800, 6000))
    flutter = np.abs(lowpass(rng.normal(0, 1, n), 30))
    flutter = flutter / flutter.max()
    swell = interp([(0, 0), (0.15, 0.7), (0.6, 1), (1, 0)], n)
    return x * flutter ** 1.5 * swell

def ice_layer(n):
    """Krakend ijs: scherpe knisperingen + een lage kreun + korte ijstinkels."""
    out = np.zeros(n)
    for _ in range(int(n / SR * 26)):
        t = rng.uniform(0.02, n / SR - 0.05)
        L = int(rng.uniform(0.004, 0.015) * SR)
        c = shaped_noise(L + 4, band=(1500, 6000))[:L] * np.exp(-np.arange(L) / (0.003 * SR))
        place(out, rng.uniform(0.3, 1) * c, t)
    L = int(0.6 * SR)
    f = np.linspace(70, 55, L) * (1 + 0.15 * np.sign(np.sin(2 * np.pi * 9 * np.arange(L) / SR)))
    creak = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * interp([(0, 0), (0.2, 1), (0.7, 0.6), (1, 0)], L)
    place(out, 0.25 * lowpass(creak, 900), 0.45)
    for t, fr in ((0.5, 3100), (0.95, 2600)):
        L = int(0.25 * SR)
        ping = np.sin(2 * np.pi * fr * np.arange(L) / SR) * np.exp(-np.arange(L) / (0.05 * SR))
        place(out, 0.35 * ping, t)
    return out

def finish(x, under=None, mix=0.0, rev=0.18):
    x = x / np.abs(x).max()
    if under is not None:
        u = under[:len(x)] if len(under) >= len(x) else np.pad(under, (0, len(x) - len(under)))
        x = x + mix * u / (np.abs(u).max() + 1e-9)
    x = reverb(x, mix=rev)
    x = x[:int(len(x) - 0.1 * SR)]
    fade = int(0.03 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x / np.abs(x).max() * 0.97

def write(path, x):
    q = np.clip(np.round(x * 127 + 128), 0, 255).astype(np.uint8)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(1); w.setframerate(SR)
        w.writeframes(q.tobytes())

# ---------- ronde 2: creature-stem (FM), geen ademruis, geen ruisgalm ----------
def creature(dur, f0, bright, amp, ratio=0.5, growl=0.3, grate=38):
    """FM-stem: draaggolf + modulator (ratio 0.5 = grommerige onderboon).
    bright = curve van de modulatie-index: laag = 'oe', hoog = 'a'."""
    n = int(dur * SR)
    f = interp(f0, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    idx = interp(bright, n)
    x = np.sin(ph + idx * np.sin(ratio * ph))
    x += 0.35 * np.sin(2 * ph + 0.6 * idx * np.sin(ratio * ph))      # boventoon
    x = np.tanh(1.8 * x)                                              # lichte vervorming = 'cry'-randje
    if growl:
        x *= 1 - growl * (0.5 + 0.5 * np.sin(2 * np.pi * grate * np.arange(n) / SR))
    return x / (np.abs(x).max() + 1e-9) * interp(amp, n)

def echo(x, d=0.07, g=0.25, k=3):
    y = np.concatenate([x, np.zeros(int(d * SR * k))])
    for i in range(1, k + 1):
        o = int(d * SR * i)
        y[o:o + len(x)] += x * g ** i
    return y

def finish2(x, under=None, mix=0.0):
    x = x / np.abs(x).max()
    if under is not None:
        u = under[:len(x)] if len(under) >= len(x) else np.pad(under, (0, len(x) - len(under)))
        x = x + mix * u / (np.abs(u).max() + 1e-9)
    x = echo(x)
    x = lowpass(x, 4500)
    fade = int(0.03 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x / np.abs(x).max() * 0.97

def gnome2(f0, heavy):
    d = 0.4 + 0.2 * heavy
    out = np.zeros(int((d + 0.05) * SR))
    v = creature(d, [(0, f0 * 0.8), (0.12, f0 * 1.15), (0.45, f0 * 1.08), (1, f0 * 0.7)],
                 [(0, 0.3), (0.25, 0.6), (0.55, 2.6), (1, 1.6)],
                 [(0, 0), (0.05, 1), (0.6, 0.85), (1, 0)], growl=0.25 + 0.2 * heavy)
    place(out, v, 0.0)
    if heavy:
        place(out, 0.45 * creature(d, [(0, f0 * 0.4), (0.12, f0 * 0.57), (1, f0 * 0.35)],
                                   [(0, 0.5), (1, 1.5)], [(0, 0), (0.08, 1), (1, 0)], ratio=0.5, growl=0.5, grate=30), 0.0)
    return out

def heyho2(f0):
    out = np.zeros(int(1.4 * SR))
    for t in (0.0, 0.17):   # hu, hu
        place(out, 0.75 * creature(0.13, [(0, f0 * 0.85), (0.3, f0 * 1.05), (1, f0 * 0.9)],
                                   [(0, 0.3), (1, 0.6)], [(0, 0), (0.1, 1), (0.7, 0.7), (1, 0)], growl=0.3), t)
    place(out, creature(0.34, [(0, f0 * 1.1), (0.25, f0 * 1.5), (1, f0 * 1.42)],     # hey
                        [(0, 1.2), (0.3, 3.0), (1, 2.4)], [(0, 0), (0.08, 1), (0.8, 0.9), (1, 0)], growl=0.3), 0.36)
    place(out, creature(0.5, [(0, f0 * 1.35), (0.2, f0 * 1.25), (1, f0 * 0.78)],      # ho
                        [(0, 1.0), (1, 0.4)], [(0, 0), (0.06, 1), (0.6, 0.85), (1, 0)], growl=0.35), 0.74)
    place(out, 0.35 * creature(1.2, [(0, f0 * 0.5), (0.35, f0 * 0.72), (1, f0 * 0.4)],  # zware onderlaag
                               [(0, 0.5), (1, 1.2)], [(0, 0), (0.05, 1), (0.9, 1), (1, 0)], growl=0.5, grate=28), 0.02)
    return out

def knock(fr, L=0.06, decay=0.015):
    n = int(L * SR); t = np.arange(n) / SR
    f = fr * (1 + 0.6 * np.exp(-t / 0.004))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay) + 0.3 * np.sin(2 * np.pi * 2.7 * fr * t) * np.exp(-t / (decay / 2))

def rock2(n):
    """Steenblokken: getoonde kloppen (geen ruis), hobbelig ritme."""
    out = np.zeros(n); t = 0.04
    while t < n / SR - 0.1:
        place(out, rng.uniform(0.6, 1) * knock(rng.choice([95, 120, 150, 190])), t)
        t += rng.choice([0.08, 0.1, 0.14])
    return out

def grass2(n):
    """Bladeren: korte zachte ritselstootjes, minder ruis dan r1."""
    out = np.zeros(n)
    for t in np.arange(0.05, n / SR - 0.1, 0.11):
        L = int(0.07 * SR)
        r = shaped_noise(L, band=(2500, 5500)) * np.hanning(L)
        place(out, rng.uniform(0.4, 1) * r, t + rng.uniform(0, 0.03))
    return out

def ice2(n):
    """IJs: getoonde krakjes en tinkels, een paar kleine knispers."""
    out = np.zeros(n)
    for _ in range(int(n / SR * 10)):
        place(out, rng.uniform(0.3, 0.8) * knock(rng.uniform(1800, 3200), L=0.02, decay=0.003), rng.uniform(0.02, n / SR - 0.05))
    for t, fr in ((0.37, 2900), (0.76, 2400), (1.05, 3300)):
        L = int(0.3 * SR); tt = np.arange(L) / SR
        place(out, 0.6 * (np.sin(2 * np.pi * fr * tt) + 0.4 * np.sin(2 * np.pi * fr * 2.76 * tt)) * np.exp(-tt / 0.07), t)
    return out

# ---------- ronde 3: uit bestaande cries (knippen, toonhoogte, stapelen) ----------
CRIES = 'sound/direct_sound_samples/cries'

def cry(name, start=0.0, end=None, pitch=1.0, fade=0.02):
    """Stuk uit een bestaande cry; pitch > 1 = hoger en korter (zoals de GBA een cry afspeelt)."""
    w = wave.open(f'{CRIES}/{name}.wav')
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.uint8).astype(float) / 128 - 1
    x = x[int(start * sr):int(end * sr) if end else None]
    x = x - x.mean()
    n = int(len(x) / sr / pitch * SR)
    y = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    f = min(int(fade * SR), n // 4)
    y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y / (np.abs(y).max() + 1e-9)

def finish3(x, under=None, mix=0.0):
    x = x / np.abs(x).max()
    if under is not None:
        u = under[:len(x)] if len(under) >= len(x) else np.pad(under, (0, len(x) - len(under)))
        x = x + mix * u / (np.abs(u).max() + 1e-9)
    fade = int(0.02 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x / np.abs(x).max() * 0.97

def mixdown(parts, length):
    out = np.zeros(int(length * SR))
    for g, t, y in parts:
        place(out, g * y, t)
    return out

def r3(outdir):
    # Gnomini A: Makuhita iets omhoog + Impidimp-kern als 'nieuwe gen'-laag
    a = mixdown([(1.0, 0, cry('makuhita', pitch=1.08)),
                 (0.35, 0.02, cry('impidimp', 0.25, 0.7, pitch=0.95))], 0.55)
    write(f'{outdir}/gnomini_A.wav', finish3(a))
    # Gnomini B: Makuhita + begin van Hatenna
    b = mixdown([(1.0, 0, cry('makuhita', pitch=1.05)),
                 (0.4, 0.0, cry('hatenna', 0.0, 0.45, pitch=0.85))], 0.6)
    write(f'{outdir}/gnomini_B.wav', finish3(b))
    # Gnomad: lager en langer; Makuhita omlaag + Morgrem eronder
    g = mixdown([(1.0, 0, cry('makuhita', pitch=0.82)),
                 (0.45, 0.03, cry('morgrem', 0.0, 0.55, pitch=0.85))], 0.75)
    write(f'{outdir}/gnomad.wav', finish3(g))
    # Gnometrotter: hu-hu (Bonsly), hey (Makuhita hoog), ho (Hariyama omlaag), Grimmsnarl eronder
    hu1 = cry('bonsly', 0.0, 0.17, pitch=0.8)
    hu2 = cry('bonsly', 0.2, 0.36, pitch=0.8)
    hey = cry('makuhita', 0.0, 0.3, pitch=1.18)
    ho = cry('hariyama', 0.1, 0.62, pitch=0.85)
    under = cry('grimmsnarl', 0.03, 1.2, pitch=0.9)
    parts = [(0.9, 0.0, hu1), (0.9, 0.21, hu2), (1.0, 0.44, hey), (1.0, 0.72, ho), (0.25, 0.02, under)]
    tro = mixdown(parts, 1.45)
    n = len(tro)
    write(f'{outdir}/gnometrotter_rock.wav', finish3(tro, rock2(n), 0.4))
    write(f'{outdir}/gnometrotter_grass.wav', finish3(tro, grass2(n), 0.2))
    write(f'{outdir}/gnometrotter_ice.wav', finish3(tro, ice2(n), 0.3))

# ---------- ronde 4: geen stem; synth-motiefje (hupje) + houten tik ----------
def tone(dur, f0, amp, duty=((0, 0.3), (1, 0.45)), bend=0.0, growl=0.25, grate=34, detune=0.006, helder=False):
    """Pulsgolf met pulsbreedtemodulatie, snelle aanzet-buiging, lichte grom, twee iets ontstemde lagen."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = interp(f0, n) * (1 + bend * np.exp(-t / 0.018))
    d = interp(duty, n)
    out = np.zeros(n)
    for det, g in ((1 - detune, 0.5), (1 + detune, 0.5), (0.5, 0.35)):   # chorus + octaaf eronder
        ph = np.cumsum(f * det) / SR % 1
        sq = np.where(ph < d, 1.0, -1.0)
        out += g * lowpass(sq, 3400 if helder else 1800)
    out = lowpass(np.tanh((1.0 if helder else 0.8) * out), 3800 if helder else 2000)
    out *= 1 - growl * (0.5 + 0.5 * np.sin(2 * np.pi * grate * t))
    return out / (np.abs(out).max() + 1e-9) * interp(amp, n)

def tik(fr=900, L=0.05):
    """Houten/aardewerk tikje: twee snel uitdovende resonanties."""
    n = int(L * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * fr * t) + 0.6 * np.sin(2 * np.pi * fr * 2.3 * t)) * np.exp(-t / 0.008)

ENV = [(0, 0), (0.06, 1), (0.6, 0.8), (1, 0)]

def r4(outdir):
    # Gnomini: "bwo-HUP!"
    a = mixdown([(0.8, 0.00, tone(0.12, [(0, 210), (1, 190)], ENV, bend=-0.3)),
                 (1.0, 0.13, tone(0.26, [(0, 300), (0.25, 330), (1, 250)], ENV, bend=0.35)),
                 (0.5, 0.13, tik(1100))], 0.5)
    write(f'{outdir}/gnomini.wav', finish2(a))
    # Gnomad: lager, extra stapje: "bwo-bwo-HUUP"
    g = mixdown([(0.8, 0.00, tone(0.13, [(0, 160), (1, 145)], ENV, bend=-0.3, growl=0.35)),
                 (0.8, 0.15, tone(0.13, [(0, 175), (1, 160)], ENV, bend=-0.3, growl=0.35)),
                 (1.0, 0.30, tone(0.36, [(0, 230), (0.25, 255), (1, 175)], ENV, bend=0.35, growl=0.35)),
                 (0.5, 0.30, tik(850))], 0.75)
    write(f'{outdir}/gnomad.wav', finish2(g))
    # Gnometrotter: marsje hu-hu-hey-ho
    m = mixdown([(0.75, 0.00, tone(0.12, [(0, 140), (1, 130)], ENV, bend=-0.3, growl=0.4)),
                 (0.75, 0.17, tone(0.12, [(0, 140), (1, 130)], ENV, bend=-0.3, growl=0.4)),
                 (1.0, 0.36, tone(0.32, [(0, 210), (0.3, 235), (1, 225)], ENV, bend=0.3, growl=0.4)),
                 (1.0, 0.72, tone(0.45, [(0, 190), (0.3, 180), (1, 120)], ENV, bend=0.2, growl=0.45)),
                 (0.45, 0.36, tik(700)), (0.45, 0.72, tik(650))], 1.25)
    n = len(m)
    write(f'{outdir}/gnometrotter_rock.wav', finish2(m, rock2(n), 0.4))
    write(f'{outdir}/gnometrotter_grass.wav', finish2(m, grass2(n), 0.2))
    write(f'{outdir}/gnometrotter_ice.wav', finish2(m, ice2(n), 0.3))

# ---------- ronde 5: helderder; Rock met gebrokkel ----------
def gruis(n, dichtheid=55):
    """Gebrokkel: veel kleine steentjes (getoonde tikjes) die vallen, in klonten."""
    out = np.zeros(n)
    for _ in range(int(n / SR * dichtheid)):
        t = rng.uniform(0.02, n / SR - 0.04)
        fr = rng.uniform(350, 1600)
        L = rng.uniform(0.01, 0.025)
        place(out, rng.uniform(0.2, 0.7) * knock(fr, L=L, decay=L / 4), t)
    return out

def r5(outdir):
    global tone
    oud = tone
    tone = lambda *a, **k: oud(*a, helder=True, **k)
    try:
        r4(outdir)
        # Rock opnieuw: kloppen + gebrokkel
        m = _mars()
        L = len(m)
        laag = rock2(L) + 0.8 * gruis(L)
        write(f'{outdir}/gnometrotter_rock.wav', finish2(m, laag, 0.6))
    finally:
        tone = oud

def _mars():
    return mixdown([(0.75, 0.00, tone(0.12, [(0, 140), (1, 130)], ENV, bend=-0.3, growl=0.4)),
                    (0.75, 0.17, tone(0.12, [(0, 140), (1, 130)], ENV, bend=-0.3, growl=0.4)),
                    (1.0, 0.36, tone(0.32, [(0, 210), (0.3, 235), (1, 225)], ENV, bend=0.3, growl=0.4)),
                    (1.0, 0.72, tone(0.45, [(0, 190), (0.3, 180), (1, 120)], ENV, bend=0.2, growl=0.45)),
                    (0.45, 0.36, tik(700)), (0.45, 0.72, tik(650))], 1.25)

# ---------- ronde 6: Rock = los gebrokkel van brekende rotsen, niet op het ritme ----------
def breuk(L=0.18):
    """Rots die breekt: scherpe krak + korte lage rommel."""
    n = int(L * SR); t = np.arange(n) / SR
    krak = knock(rng.uniform(250, 450), L=0.04, decay=0.006)
    rommel = lowpass(rng.normal(0, 1, n), 300) * np.exp(-t / 0.06)
    out = 0.8 * rommel / (np.abs(rommel).max() + 1e-9)
    out[:len(krak)] += krak
    return out

def brokkel(n):
    out = 0.9 * gruis(n, dichtheid=70)                         # steentjes, willekeurig in de tijd
    for t in rng.uniform(0.05, n / SR - 0.2, 3):                # een paar losse breuken, niet op de tel
        place(out, rng.uniform(0.6, 1.0) * breuk(), t)
    return out * interp([(0, 0.6), (0.4, 1), (1, 0.7)], n)

def r6(outdir):
    global tone
    oud = tone
    tone = lambda *a, **k: oud(*a, helder=True, **k)
    try:
        m = _mars()
        write(f'{outdir}/gnometrotter_rock.wav', finish2(m, brokkel(len(m)), 0.55))
    finally:
        tone = oud

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    if outdir.endswith('r6'):
        return r6(outdir)
    if outdir.endswith('r5'):
        return r5(outdir)
    if outdir.endswith('r4'):
        return r4(outdir)
    if outdir.endswith('r3'):
        return r3(outdir)
    if outdir.endswith('r2'):
        write(f'{outdir}/gnomini.wav', finish2(gnome2(230, 0.0)))
        write(f'{outdir}/gnomad.wav', finish2(gnome2(180, 1.0)))
        b = heyho2(150); n = len(b)
        write(f'{outdir}/gnometrotter_rock.wav', finish2(b, rock2(n), 0.45))
        write(f'{outdir}/gnometrotter_grass.wav', finish2(b, grass2(n), 0.22))
        write(f'{outdir}/gnometrotter_ice.wav', finish2(b, ice2(n), 0.35))
        return
    write(f'{outdir}/gnomini.wav', finish(gnome_voice(205, 0.0)))
    write(f'{outdir}/gnomad.wav', finish(gnome_voice(165, 1.0), rev=0.22))
    base = heyho(140)
    n = len(base)
    write(f'{outdir}/gnometrotter_rock.wav', finish(base, rock_layer(n), 0.8, rev=0.2))
    write(f'{outdir}/gnometrotter_grass.wav', finish(base, grass_layer(n), 0.45, rev=0.2))
    write(f'{outdir}/gnometrotter_ice.wav', finish(base, ice_layer(n), 0.5, rev=0.24))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/gnome/r6')
