#!/usr/bin/env python3
"""Battle! Gym Leader: wat bedoelt Jordi met rollende drums? Vier eigen drumpartijen, alleen drums, buiten de ROM op GBA-kwaliteit (8 bits, elke trommel
een stem). Studie en oordelen: docs/concept/muziek/gymleader/README.md. Vereist fluid-soundfont-gm. Gebruik: python3.11 tools/grounded/gym_drum_proef.py"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds
import fu_samples as fs
from sample_utils import resample

SR, UIT = 44100, 'docs/concept/muziek/gymleader/drums/'
RNG = np.random.default_rng(31)


def lagen(noten, dur, tau):
    n = int(dur * SR); a = np.zeros(n)
    for noot, g in noten:
        x = fs.fit(fs.render('drum', noot, dur, 120), n); a += g * x / np.abs(x).max()
    return a * np.exp(-np.arange(n) / SR / tau)


def kick():
    a = lagen(((36, 1), (35, .5)), .24, .09); n = len(a); k = np.zeros(n); m = int(.010 * SR)
    k[:m] = RNG.uniform(-1, 1, m) * np.linspace(1, 0, m) ** 2                 # klopper: anders hoor je op een klein speakertje geen rol
    a = ds.piek(ds.piek(ds.filt(a, 'highpass', 65, 2), 90, -7, .8), 2800, 9, .7)       # minder dreun, meer klap
    return np.tanh(1.6 * (a / np.abs(a).max() + 1.3 * ds.filt(k, 'bandpass', [1800, 5000])))


def snare():
    a = lagen(((40, 1), (38, .8)), .32, .12); r = ds.filt(RNG.uniform(-1, 1, len(a)), 'highpass', 1600) * np.exp(-np.arange(len(a)) / SR / .08)
    return np.tanh(1.5 * (ds.filt(a, 'highpass', 150) / np.abs(a).max() + .35 * r))


def tom(noot, tau):
    a = ds.piek(ds.piek(lagen(((noot, 1),), .5, tau), 100, -6, .8), 2200, 9, .7); return np.tanh(1.8 * a / np.abs(a).max())


KLANK = {'k': (kick, 16000), 's': (snare, 21024), 'c': (lambda: ds.bekken(49, 1.6, .7, 1.2), 21024), 'o': (lambda: ds.bekken(46, .5, .25, 1.0), 21024),
         'r': (lambda: lagen(((51, 1),), .6, .3), 21024),
         '1': (lambda: tom(50, 0.16), 16000), '2': (lambda: tom(47, 0.18), 16000), '3': (lambda: tom(43, 0.2), 16000), '4': (lambda: tom(41, 0.22), 16000)}
VOL = {'k': .55, 's': 1.0, 'c': .6, 'o': .42, 'r': .5, '1': .75, '2': .75, '3': .75, '4': .75}
_s = {}


def smp(n):
    if n not in _s:
        f, rate = KLANK[n]; a = resample(f(), SR, rate); a = np.round(a / np.abs(a).max() * 127) / 127
        _s[n] = np.interp(np.arange(int(len(a) * SR / rate)) * rate / SR, np.arange(len(a)), a)
    return _s[n]


def speel(maten, stappen, bpm):
    """maten: per maat {trommel: 'cijfers per stap'}; h = de vier toms door elkaar, met letters a-d hard en e-h zacht voor tom 1-4."""
    stap = 60 / bpm * 4 / stappen; sl = {n: [] for n in KLANK}
    for m, maat in enumerate(maten):
        for n, p in maat.items():
            p = p.replace(' ', ''); assert len(p) in (stappen, 1), (m, n, len(p))
            for i, c in enumerate(p):
                if c == '.': continue
                if n == 'h': sl['1234'['abcdefgh'.index(c) % 4]].append((m * stappen + i, .95 if c in 'abcd' else .55))
                else: sl[n].append((m * stappen + i, int(c) / 9))
    uit = np.zeros(int((len(maten) * stappen * stap + .3) * SR)); tel = {}
    for n, l in sl.items():
        l.sort(); x = smp(n)
        for j, (i, v) in enumerate(l):
            a = int(i * stap * SR) + RNG.integers(0, 90); e = len(x)
            if j + 1 < len(l): e = min(e, int((l[j + 1][0] - i) * stap * SR))   # een stem per trommel: nieuwe slag kapt de vorige af
            y = x[:min(e, len(uit) - a)] * v * VOL[n]; y[-60:] *= np.linspace(1, 0, 60); uit[a:a + len(y)] += y
        if l: tel[n] = len(l)
    return uit, tel


SLOT = lambda n: {'k': '9' + '.' * (n - 1), 'c': '9' + '.' * (n - 1), 's': '8' + '.' * (n - 1)}
K = '9687 9687 9687 9687'
motor = {'k': K, 's': '..9. ..9. ..9. ..9.', 'o': '8.5. 8.5. 8.5. 8.5.'}
C1 = [{**motor, 'c': '9...............'}, motor, {**motor, 's': '..9. ..9. ..9. .39.'},
      {'k': K, 's': '..9. ..9. .9.. 9.99', 'o': '8.5. 8.5. 8... ....'},
      {**motor, 'c': '9...............'}, {**motor, 's': '..9. ..93 ..9. ..9.'}, {**motor, 'c': '......9.......9.'},
      {'k': '9.9. 9.9. 9.9. 9.9.', 's': '9595 .... .... ....', 'h': '.... aeae bfbf dhdh'}, SLOT(16)]
t = {'k': '9... 9... 9... 9...', 'h': 'aeeb ffcg gdhh cgfb', 's': '.... 9... .... 9...'}
t2 = {'k': '9... 9... 9..9 9...', 'h': 'dhhd hhch gcgg bfae', 's': '.... 9... .... 9...'}
C2 = [{**t, 'c': '9...............'}, t, t2, {**t, 'h': 'dhdh cgcg bfbf aeae'}, {**t, 'c': '9...............'}, t2, t,
      {'k': '9.9. 9.9. 9.9. 9.9.', 'h': 'aaaa bbbb cccc dddd'}, SLOT(16)]
s1 = {'k': '9.6. 9.6. 9.6. 9.6.', 's': '3339 3393 3393 3933'}
s2 = {'k': '9.6. 9.6. 9.6. 9.6.', 's': '3393 3933 9339 3399'}
C3 = [{**s1, 'c': '9...............'}, s1, s1, s2, {**s1, 'c': '9...............'}, s1, s2, {'k': '9.9. 9.9. 9.9. 9.9.', 's': '3344 5566 7788 9999'}, SLOT(16)]
d1 = {'k': '9.. 9.. 9.. 9..', 's': '.95 ... .95 ...', 'h': '... .cg ... .dh', 'r': '8.. 8.. 8.. 8..'}
d2 = {'k': '9.. 9.. 9.. 9..', 's': '.95 .95 ... ...', 'h': '... ... .ae .cg', 'r': '8.. 8.. 8.. 8..'}
C4 = [{**d1, 'c': '9...........'}, d1, d1, d2, {**d1, 'c': '9...........'}, d1, d2, {'k': '9.. 9.. 9.. 9..', 's': '999 ... ... ...', 'h': '... aaa bbb ddd'}, SLOT(12)]
CLIPS = {'1_dubbele_basdrum': (C1, 16, 124), '2_rollende_toms': (C2, 16, 124), '3_doorlopende_snareroffel': (C3, 16, 124), '4_rollend_in_drieen': (C4, 12, 165)}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for naam, (m, st, bpm) in CLIPS.items():
        x, tel = speel(m, st, bpm); x *= .08 / np.sqrt((x ** 2).mean()); p = np.abs(x).max()
        x = np.tanh(x / .95) * .95 if p > .95 else x
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=x.astype(np.float32).tobytes(), check=True)
        S = np.abs(np.fft.rfft(x)) ** 2; h = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x)/SR:.1f} s, {bpm*st/240:.1f} slagen/s, piek {p:.2f}, energie <150/150-1k/1k-4k/4k+ ' + '/'.join('%d' % (100 * S[(h >= a) & (h < b)].sum() / S.sum()) for a, b in ((0, 150), (150, 1000), (1000, 4000), (4000, 22050))), tel)
