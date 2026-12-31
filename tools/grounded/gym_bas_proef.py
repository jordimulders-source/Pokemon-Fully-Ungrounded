#!/usr/bin/env python3
"""Battle! Gym Leader: basriffs voor onder het gevecht, na de vaste intro (boss/12). Alleen bas en drums, eigen noten, buiten de ROM op GBA-kwaliteit.
Oordelen: docs/concept/muziek/gymleader/README.md. Gebruik: python3.11 tools/grounded/gym_bas_proef.py [klank|plectrum]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds
import fu_samples as fs
import gym_drum_proef as d
import gym_gitaar_proef as g
from gym_solo_proef import NAAM, crash
from sample_utils import resample

UIT, SR, BPM, RATE = 'docs/concept/muziek/gymleader/bas/', 44100, 124, 16000
STAP, ZONES, _z = 60 / BPM / 4, (28, 33, 38, 43, 48), {}


def bas(z):
    """Zelfde plectrumbas als in de intro (GM 34 met overdrive); vijf opnames voor alle tonen, zoals het straks in de ROM kan."""
    if z not in _z:
        x = fs.fit(fs.render(34, z, 1.6, 118), int(1.6 * SR)); x = np.tanh(3 * ds.piek(x / np.abs(x).max(), 900, 6, .8))
        x = resample(ds.piek(x, 1800, 4, .8), SR, RATE); _z[z] = np.round(x / np.abs(x).max() * 127) / 127
    return _z[z]


YR = {28: 'E', 29: 'F', 30: 'F#', 31: 'G', 32: 'G#', 33: 'A', 34: 'A#', 35: 'B', 36: 'C', 37: 'C#', 38: 'D', 39: 'D#', 40: 'E2'}
_e = {}


def echt(z, bewerk):
    """Opname van een echte basgitaar met plectrum (FreePats electric-bass-YR, CC0), op GBA-kwaliteit; zuiver gestemd."""
    if (z, bewerk) not in _e:
        f = g.FP + '/electric-bass-YR/samples/pick/' + YR[z] + '.flac'
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float); i = np.argmax(np.abs(x) > .05 * np.abs(x).max()); x = x[max(0, i - 60):][:int(1.6 * SR)]; x = x / np.abs(x).max()
        st = g.stemming(x, z)
        if bewerk: x = .55 * x / np.abs(x).max() + .45 * np.tanh(4 * ds.filt(x, 'highpass', 180, 1)); x = ds.piek(ds.filt(x, 'lowpass', 6000, 2), 1100, 3, .8)
        x = resample(x, SR, RATE); _e[z, bewerk] = np.round(x / np.abs(x).max() * 127) / 127, RATE, z + st, None
    return _e[z, bewerk]


def uit_game(naam):
    (x, sr, u), lus = g.lees_rom(naam); return lambda p: (x / np.abs(x).max(), sr, u, lus)


PLEK, _p = (37, 42, 47, 53), {}


def met_plectrum(sterkte):
    """Vingerbas uit de game met de aanslag van een echt plectrum ervoor gebakken (Jordi, 31 dec: "kan 2 ook met een plectrum gespeeld worden").
    Vier kopieen, want de tik verschuift mee met de toonhoogte; de lus van de sample blijft onaangeraakt."""
    (a, sr, u), lus = g.lees_rom('sc88pro_fingered_bass'); a = a / np.abs(a).max()
    def klank(p):
        z = min(PLEK, key=lambda q: abs(q - p))
        if (z, sterkte) not in _p:
            f = g.FP + '/electric-bass-YR/samples/pick/D.flac'
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).astype(float); i = np.argmax(np.abs(x) > .05 * np.abs(x).max()); x = ds.filt(x[max(0, i - 40):][:int(.06 * SR)], 'highpass', 700, 2)
            x *= np.exp(-np.arange(len(x)) / SR / .014); x /= np.abs(x).max(); rate = sr * 2 ** ((z - u) / 12)          # snelheid waarmee deze kopie afspeelt
            tik = np.interp(np.arange(int(.055 * rate)) * SR / rate, np.arange(len(x)), x); y = a.copy(); m = min(len(tik), lus[0]); y[:m] += sterkte * tik[:m]
            _p[z, sterkte] = np.round(y / np.abs(y).max() * 127) / 127 * np.abs(y).max()
        return _p[z, sterkte], sr, u, lus
    return klank


PLECTRUM = {'2a_vingers_zoals_hij_is': uit_game('sc88pro_fingered_bass'), '2b_met_licht_plectrum': met_plectrum(.8), '2c_met_stevig_plectrum': met_plectrum(1.7)}
BASSEN = {'1_zoals_nu': lambda p: (bas(min(ZONES, key=lambda q: abs(q - p))), RATE, min(ZONES, key=lambda q: abs(q - p)), None),
          '2_uit_de_game_vingers': uit_game('sc88pro_fingered_bass'), '3_die_van_bleb_florp': uit_game('fu/fu_dada_bas_38'),
          '4_echte_opname_plectrum': lambda p: echt(min((28, 31, 35, 38, 40), key=lambda q: abs(q - p)), False),
          '5_echte_opname_met_randje': lambda p: echt(min((28, 31, 35, 38, 40), key=lambda q: abs(q - p)), True)}


def speel_met(ev, n, klank):
    uit = np.zeros(n)
    for t, l, p in ev:
        a, sr, wortel, lus = klank(p); m = int((l * STAP + .012) * SR); pos = np.arange(m) * 2 ** ((p - wortel) / 12) * sr / SR
        if lus: pos = np.where(pos < lus[1], pos, lus[0] + (pos - lus[0]) % (lus[1] - lus[0]))
        y = np.interp(pos, np.arange(len(a)), a, right=0); q = int(.012 * SR); y[-q:] *= np.linspace(1, 0, q); y[:40] *= np.linspace(0, 1, 40)
        if lus: y *= np.exp(-np.arange(m) / SR * 1.2)                       # uitsterven zoals het programma in de game
        b = int(t * STAP * SR); y = y[:n - b]; uit[b:b + len(y)] += y
    return uit


def lees(txt):
    o, t = [], 0
    for w in txt.replace('|', ' ').split():
        n, l = w.split('/'); l = int(l)
        if n != '-': o.append((t, l, NAAM[n[:-1]] + 12 * int(n[-1]) + 12))
        t += l
    assert t == 128, t
    return o


def speel(ev, n):
    uit = np.zeros(n)
    for t, l, p in ev:
        z = min(ZONES, key=lambda q: abs(q - p)); a = bas(z); m = int((l * STAP + .012) * SR)
        y = np.interp(np.arange(m) * 2 ** ((p - z) / 12) * RATE / SR, np.arange(len(a)), a, right=0); q = int(.012 * SR); y[-q:] *= np.linspace(1, 0, q); y[:40] *= np.linspace(0, 1, 40)
        b = int(t * STAP * SR); y = y[:n - b]; uit[b:b + len(y)] += y
    return uit


M = d.motor
DR = [{**M, **crash}, M, {**M, 's': '..9. ..9. ..9. .39.'}, {**M, 's': '..9. ..93 ..9. ..99'}, {**M, **crash}, M, {**M, 's': '..9. ..93 ..9. ..9.'},
      {'k': '9.9. 9.9. 9.9. 9.9.', 's': '..9. ..9. 9999 ....', 'h': '.... .... .... bbdd', 'o': '8.5. 8.5. .... ....'}, d.SLOT(16)]
RIFF = {
    '1_lopend': 'E2/3 E2/3 G2/2 A2/2 B2/2 D3/2 B2/2 | A2/3 G2/3 A2/2 C3/4 B2/4 | E2/3 E2/3 G2/2 A2/2 B2/2 D3/2 E3/2 | D3/3 B2/3 A2/2 G2/4 F#2/4 | '
                'E2/3 E2/3 G2/2 A2/2 B2/2 D3/2 B2/2 | A2/3 G2/3 A2/2 C3/4 B2/4 | C3/3 B2/3 A2/2 G2/2 A2/2 B2/2 D3/2 | C3/4 A2/4 B1/4 D#2/4',
    '2_met_gaten': 'E2/6 -/2 D3/2 E3/4 -/2 | -/4 G2/2 A2/2 A#2/2 A2/4 G2/2 | E2/6 -/2 D3/2 E3/4 -/2 | -/4 B2/2 A2/2 G2/2 D2/6 | '
                   'E2/6 -/2 D3/2 E3/4 -/2 | -/4 G2/2 A2/2 A#2/2 A2/4 G2/2 | C2/6 -/2 B2/2 C3/4 -/2 | -/4 B1/2 D#2/2 F#2/2 A2/2 B2/4',
    '3_dalende_trap': 'E2/3 E3/3 B2/2 E2/3 E3/3 G2/2 | D2/3 D3/3 A2/2 D2/3 D3/3 F#2/2 | C2/3 C3/3 G2/2 C2/3 C3/3 E2/2 | B1/3 B2/3 F#2/2 B1/4 D#2/4 | '
                      'E2/3 E3/3 B2/2 E2/3 E3/3 G2/2 | G2/3 G3/3 D3/2 G2/3 F#3/3 D3/2 | A2/3 A3/3 E3/2 A2/3 G3/3 E3/2 | B2/3 A3/3 F#3/2 B2/4 D#3/4',
    '4_galop': 'E2/2 E2/1 E2/1 E2/2 E2/1 E2/1 G2/2 G2/1 G2/1 A2/2 A2/1 A2/1 | C3/2 C3/1 C3/1 C3/2 C3/1 C3/1 D3/4 B2/4 | '
               'E2/2 E2/1 E2/1 E2/2 E2/1 E2/1 G2/2 G2/1 G2/1 A2/2 A2/1 A2/1 | F#2/2 F#2/1 F#2/1 G2/2 G2/1 G2/1 A2/4 D2/4 | '
               'E2/2 E2/1 E2/1 E2/2 E2/1 E2/1 G2/2 G2/1 G2/1 A2/2 A2/1 A2/1 | C3/2 C3/1 C3/1 C3/2 C3/1 C3/1 D3/4 E3/4 | '
               'C3/2 C3/1 C3/1 B2/2 B2/1 B2/1 A2/2 A2/1 A2/1 G2/2 G2/1 G2/1 | A2/4 C3/4 B2/4 D#2/4'}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True); dr, _ = d.speel(DR, 16, BPM); n = len(dr) + SR // 2; dr = np.pad(dr, (0, n - len(dr))); dr /= np.sqrt((dr ** 2).mean())
    klanken = sys.argv[1:] in (['klank'], ['plectrum']); keus = PLECTRUM if sys.argv[1:] == ['plectrum'] else BASSEN; map_ = UIT + ('klank/' if klanken else ''); os.makedirs(map_, exist_ok=True)
    for naam, txt in ({k: RIFF['3_dalende_trap'] for k in keus} if klanken else RIFF).items():
        ev = lees(txt); x = speel_met(ev + [(128, 12, 40)], n, keus[naam]) if klanken else speel(ev + [(128, 12, 40)], n); x /= np.sqrt((x ** 2).mean()); mix = dr * .62 + x * .85; mix *= .13 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', map_ + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        S = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(n, 1 / SR); fout = 0
        for t, l, p in ev:
            y = x[int((t * STAP + .01) * SR):int((t + l) * STAP * SR)]; c = np.fft.irfft(np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 16)) ** 2); T = SR / (440 * 2 ** ((p - 69) / 12)); q = c[int(T * .94):int(T * 1.06)]
            fout += l > 1 and abs(1200 * np.log2((int(T * .94) + q.argmax()) / T)) > 50
        print(f'{naam}: {n/SR:.1f} s, {len(ev)/8:.1f} noten/maat, bereik {min(e[2] for e in ev)}-{max(e[2] for e in ev)}, vals {fout}, piek {piek:.2f}, bas <150/150-1k/1k+', [int(100 * S[(f >= a) & (f < b)].sum() / S.sum()) for a, b in ((0, 150), (150, 1000), (1000, 20000))])
