#!/usr/bin/env python3
"""Hoor je het ritme nog in de opname? Gemiddelde aanslagsterkte per 16e van de maat, in laag (60-250 Hz, de tum) en hoog
(1-8 kHz, de pa). 'contrast' = hoeveel dB de dembow-plekken (tum 0 4 8 12, pa 3 6 11 14) boven de andere plekken uitsteken.
Gebruik: python3.11 tools/grounded/ritme_profiel.py <wav> <bpm> <van maat> <tot maat>"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfiltfilt

pad, bpm, m0, m1 = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
w = wave.open(pad)
sr = w.getframerate()
x = np.frombuffer(w.readframes(1 << 30), np.int16).reshape(-1, w.getnchannels()).mean(1)
begin = np.argmax(np.abs(x) > 300) / sr
BAND = (('tum', 60, 250, (0, 4, 8, 12)), ('pa', 1000, 8000, (3, 6, 11, 14)))
som = {}
for naam, lo, hi, plek in BAND:
    y = sosfiltfilt(butter(4, (lo, hi), 'band', fs=sr, output='sos'), x)
    som[naam] = np.concatenate([[0], np.cumsum(y * y)])


def profiel(naam, start, s):
    c, e = som[naam], np.zeros(16)
    t = start + (np.arange(m0 * 16, m1 * 16)) * s
    i, j, h = [np.clip(((t + d) * sr).astype(int), 0, len(c) - 1) for d in (-0.05, -0.005, 0.06)]
    d = (c[h] - c[j]) / np.maximum(1, h - j) - (c[j] - c[i]) / np.maximum(1, j - i)
    return np.maximum(0, d).reshape(-1, 16).mean(0)            # aanslag = toename, niet wat er al klonk


# de GBA rondt het tempo af en de opname begint niet precies op de tel: zoek start en tempo die het best passen
best = (-1,)
for f in np.linspace(0.985, 1.015, 61):
    s = 60 / bpm / 4 / f
    for off in np.arange(-0.1, 0.5, 0.01):
        q = sum(profiel(n, begin + off, s)[list(pl)].sum() / (som[n][-1] / len(x)) for n, _, _, pl in BAND)
        if q > best[0]:
            best = (q, begin + off, s)
_, start, s = best
print('tempo %.1f, begin %.2f s' % (15 / s, start))
for naam, lo, hi, plek in BAND:
    e = profiel(naam, start, s) + 1
    op, rest = e[list(plek)].mean(), e[[k for k in range(16) if k not in plek]].mean()
    print('%-4s contrast %5.1f dB, sterkte %5.0f | %s' % (naam, 10 * np.log10(op / rest), op ** 0.5, ' '.join('%4.0f' % v ** 0.5 for v in e)))
