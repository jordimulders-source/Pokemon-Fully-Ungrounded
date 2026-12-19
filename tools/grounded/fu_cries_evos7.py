#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon', ronde 7 (19 dec): Krickestro en Ledinaut.

Jordi over r6: "ledinaut moet niet zo orkestraal, moet meer heroisch, hoeft ook niet per se een namaak van ledian te zijn.
Krickestro bijna goed, doe toch maar het tempo van kricketune aanhouden en dan idd die finish erna".
- Krickestro: r6, maar de de-le-le-noten op Kricketunes eigen tempo (niet meer x1,3), daarna de whoop + slot als r6.
- Ledinaut: geen orkest meer; een heroïsche roep (opmaat, sprong omhoog, lange noot met vibrato) in drie varianten:
  A synth-koper, B elektrische gitaar (samples van de game) met powerchords, C als A met een kort Ledian-tjirpje vooraf.
Gebruik: python3 tools/grounded/fu_cries_evos7.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries_evos import SR, place, lowpass, write, norm, eind, leeg, fonkel, raketzoem, drv
from fu_cries_evos3 import laad, galm
from fu_cries_evos5 import koperblaas, lijn
import fu_cries_evos6 as r6
from fu_cries_evos6 import speel, akkoord, bekken, roffel, sample, SPLITS, ONSETS, LAAG

SPLITS['gitaar'] = [(999, 'sd90_classical_distortion_guitar_high')]      # klinkt C4 op eigen samplerate
SPLITS['gitaarlaag'] = [(999, 'sd90_classical_distortion_guitar_low')]   # klinkt C3 op eigen samplerate

# =================== Krickestro ===================
def krickestro7():
    # r6 met S = 1,0: de noten van Kricketune op zijn eigen tempo; de whoop en het slot blijven zoals r6.
    S = 1.0; WS = 1.3
    noten = [(o * S, 528.0 if o in LAAG else 1150.0) for o in ONSETS]
    w0 = 1.02 * S; W = 0.62 * WS; T = w0 + W; L = T + 1.6; out = leeg(L)
    for i, (s, f) in enumerate(noten):
        d = (noten[i + 1][0] - s if i + 1 < len(noten) else w0 - s) * 0.85
        place(out, speel('fluit', f, d, a=0.006, r=0.04, vol=0.55), s)
        place(out, speel('hobo', f / 2, d, a=0.008, r=0.04, vol=0.45), s)
        place(out, speel('pizz', f / 2, 0.12, a=0.002, r=0.08, vol=0.5), s)
    n = int(w0 * SR); t = np.arange(n) / SR
    lijn_ = np.zeros(n)
    for s, f in noten:
        lijn_[t >= s] = f / 2
    place(out, speel('strijkers', lijn_[int(noten[0][0] * SR):], w0 - noten[0][0], a=0.05, r=0.1, vol=0.7), noten[0][0])
    place(out, akkoord('hoorn', (196, 262, 294), w0 - 0.1, a=0.12, r=0.2, vol=0.35), 0.08)
    place(out, speel('tuba', 98, w0 - 0.1, a=0.08, r=0.2, vol=0.5), 0.08)
    place(out, roffel(0.45, vol=0.5), w0 - 0.45)
    nw = int(W * SR); tw = np.arange(nw) / nw
    glij = 620 * (1060 / 620) ** (tw ** 1.3)
    place(out, speel('strijkers', glij / 2, W, a=0.05, r=0.05, vol=0.8), w0)
    place(out, speel('strijkers', glij, W, a=0.05, r=0.05, vol=0.5), w0)
    place(out, speel('trompet', glij / 2, W, a=0.04, r=0.05, vol=0.7), w0)
    place(out, speel('trompet', glij / 3, W, a=0.04, r=0.05, vol=0.5), w0)
    place(out, speel('fluit', glij, W, a=0.03, r=0.05, vol=0.4), w0)
    place(out, bekken(0.45), T - 0.05)
    D = 1.1
    place(out, akkoord('strijkers', (262, 330, 392, 523), D, a=0.02, r=0.4, vol=0.4), T)
    place(out, akkoord('trompet', (392, 523), D * 0.7, a=0.02, r=0.3, vol=0.45), T)
    place(out, akkoord('hoorn', (196, 262, 330), D, a=0.03, r=0.4, vol=0.4), T)
    place(out, speel('tuba', 65.4, D, a=0.02, r=0.4, vol=0.6), T)
    place(out, speel('pauk', 65.4, 0.1, a=0.001, r=0.6, vol=0.8), T)
    for i, f in enumerate((1047, 1319, 1568, 2093)):
        place(out, speel('klokkenspel', f, 0.1, a=0.001, r=0.5, vol=0.35), T + 0.05 + i * 0.07)
    return eind(galm(out, 0.11, 0.25), echo_d=0.08, g=0.15)

# =================== Ledinaut ===================
# Heldenroep in D: opmaat A4-A4, sprong naar D5, dan omhoog naar de lange F#5 -> A5 met vibrato (1-5 / 3-5 van D groot).
ROEP = [(0.00, 440.0, 0.09), (0.12, 440.0, 0.09), (0.24, 587.3, 0.22), (0.50, 740.0, 0.16), (0.70, 880.0, 0.95)]

def toonlijn(n, noten, schep=0.035, vib_start=0.85):
    """Toonlijn met een kleine schep omhoog in elke noot (zoals een roep/blazer) en vibrato op de laatste noot."""
    f = lijn(n, [(s, fr) for s, fr, _ in noten], glij=0.008)
    t = np.arange(n) / SR
    for s, fr, d in noten:
        m = (t >= s) & (t < s + schep)
        f[m] *= 2 ** ((-1.2 * (1 - (t[m] - s) / schep)) / 12)
    vib = np.where(t > vib_start, 0.012 * np.clip((t - vib_start) / 0.25, 0, 1) * np.sin(2 * np.pi * 5.8 * t), 0)
    return f * (1 + vib)

def volume_roep(n, noten):
    t = np.arange(n) / SR; v = np.zeros(n)
    for s, fr, d in noten:
        m = (t >= s) & (t < s + d + 0.04)
        tt = t[m] - s
        v[m] = np.maximum(v[m], np.clip(tt / 0.012, 0, 1) * np.where(tt < d, 1 - 0.15 * np.clip(tt / 0.1, 0, 1), np.clip(1 - (tt - d) / 0.04, 0, 1)))
    return v

def drums(out, slagen):
    kick = sample('drum_and_percussion_kick')[0]; snare = sample('sc88pro_orchestra_snare')[0]
    for t, wat, vol in slagen:
        place(out, vol * (kick if wat == 'k' else snare), t)

def staart(out, t0, L):
    place(out, 0.3 * raketzoem(1.0), t0 + 0.2)
    place(out, 0.25 * fonkel(L, 12, 1700, 2400, t0, L - 0.2), 0)

def ledinaut_synth(met_ledian=False):
    v0 = 0.42 if met_ledian else 0.0
    L = 2.6 + v0; out = leeg(L)
    if met_ledian:
        led = laad('ledian'); place(out, 0.7 * norm(led[:int(0.4 * SR)]), 0)
    noten = [(s + v0, f, d) for s, f, d in ROEP]
    n = int((L - v0) * SR)
    nl = [(s - v0, f, d) for s, f, d in noten]
    f = toonlijn(n, nl, vib_start=0.85); v = volume_roep(n, nl)
    lead = koperblaas(f, n, v) + 0.6 * koperblaas(f / 2, n, v)
    lead = lowpass(drv(1.6 * norm(lead)), 3800) * v
    place(out, 0.8 * lead, v0)
    # powerakkoord-stoten onder de sprong en de lange noot (D + A), synth-koper
    for s, dur in ((0.24, 0.22), (0.70, 0.95)):
        m = int(dur * SR); vv = volume_roep(m, [(0, 0, dur - 0.04)])
        bas = sum(koperblaas(np.full(m, fr), m, vv) for fr in (146.8, 220.0, 293.7))
        place(out, 0.35 * lowpass(drv(norm(bas)), 2500) * vv, v0 + s)
    drums(out, [(v0 + 0.00, 's', 0.35), (v0 + 0.12, 's', 0.45), (v0 + 0.24, 'k', 0.8), (v0 + 0.24, 's', 0.5),
                (v0 + 0.70, 'k', 0.9), (v0 + 0.70, 's', 0.6)])
    place(out, bekken(0.35), v0 + 0.70)
    staart(out, v0 + 0.9, L)
    return eind(galm(out, 0.1, 0.22), echo_d=0.08, g=0.15)

def ledinaut_gitaar():
    L = 2.6; out = leeg(L)
    n = int(L * SR)
    f = toonlijn(n, ROEP, vib_start=0.85); v = volume_roep(n, ROEP)
    # lead: gitaarsample op toonlijn (sample is C4 op eigen rate), plus een octaaf lager
    place(out, 0.7 * speel('gitaar', f[:int(1.65 * SR)], 1.65, a=0.005, r=0.3) * np.concatenate([v[:int(1.95 * SR)], np.zeros(10)])[:int(1.95 * SR)], 0)
    place(out, 0.45 * speel('gitaarlaag', f[:int(1.65 * SR)], 1.65, a=0.005, r=0.3) * np.concatenate([v[:int(1.95 * SR)], np.zeros(10)])[:int(1.95 * SR)], 0)
    # powerchords (D5: D + A + D) op de sprong en de lange noot; gitaarlaag klinkt C3 -> f*2 invoeren
    for s, dur, vol in ((0.24, 0.22, 0.4), (0.70, 0.95, 0.45)):
        for fr in (73.4, 110.0, 146.8):
            place(out, vol * speel('gitaarlaag', fr * 2, dur, a=0.004, r=0.2), s)
    drums(out, [(0.00, 's', 0.35), (0.12, 's', 0.45), (0.24, 'k', 0.8), (0.24, 's', 0.5), (0.70, 'k', 0.9), (0.70, 's', 0.6)])
    place(out, bekken(0.35), 0.70)
    staart(out, 0.9, L)
    return eind(galm(out, 0.1, 0.22), echo_d=0.08, g=0.15)

SOORTEN7 = [('krickestro', krickestro7), ('ledinaut_a', ledinaut_synth), ('ledinaut_b', ledinaut_gitaar),
            ('ledinaut_c', lambda: ledinaut_synth(True))]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN7:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r7')
