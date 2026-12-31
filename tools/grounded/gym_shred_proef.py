#!/usr/bin/env python3
"""Battle! Gym Leader: shredintro's (Jordi, 31 dec: "beginnen met een shreddende gitaar die helemaal los gaat"; "de drums rollen goed"). Gitaarklank 2, eigen
noten, buiten de ROM. Oordelen: docs/concept/muziek/gymleader/README.md. Gebruik: python3.11 tools/grounded/gym_shred_proef.py [nr ...]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gym_gitaar_proef as g
import gym_drum_proef as d
import gym_solo_proef as s

UIT, SR = 'docs/concept/muziek/gymleader/shred/', 44100
LAD = [p for p in range(40, 92) if p % 12 in (4, 6, 7, 9, 11, 0, 2)]                  # E-mineur
HARM = [p for p in range(40, 92) if p % 12 in (4, 6, 7, 9, 11, 0, 3)]                 # met D#: naar de landing toe
def P(n): return s.NAAM[n[:-1]] + 12 * int(n[-1]) + 12
def loop(van, n, stap=1, lad=LAD): i = lad.index(P(van)); return [lad[i + k * stap] for k in range(n)]
def golf(van, groepen, grootte, stap=1, lad=LAD):                                      # trapje: elke groep begint een toon verder
    i = lad.index(P(van)); return [lad[i + a * stap + b * (1 if stap > 0 else -1)] for a in range(groepen) for b in range(grootte)]
def akk(txt, keer): return [P(x) for x in txt.split()] * keer


class Solo:
    """Raster van 48 per maat. n = snelle reeks, h = lange toon ('gil' = duik en terug aan het begin, 'duik' = omlaag aan het eind)."""
    def __init__(self): self.t, self.ev = 0, []
    def n(self, noten, l):
        for p in noten: self.ev.append([self.t, l, p, '']); self.t += l
        return self
    def h(self, noot, l, soort=''): self.ev.append([self.t, l, P(noot), soort]); self.t += l; return self
    def r(self, l): self.t += l; return self


def speel(ev, bpm, tot, klank='opname'):
    st = 240 / bpm / 48; uit = np.zeros(int((tot * st + 1) * SR)); i = k = 0
    while i < len(ev):
        t, l, p, soort = ev[i]; lijn = [(t, p)]; eind = t + l; i += 1
        # hammer-on: om de andere snelle toon op dezelfde snaar gegrepen, alleen bij kleine stappen (grotere sprongen klinken opgerekt)
        if l <= 4 and i < len(ev) and ev[i][1] == l and ev[i][0] == eind and 0 < abs(ev[i][2] - p) <= 2: lijn.append((ev[i][0], ev[i][2])); eind += l; i += 1
        z = min(g.ZONES, key=lambda q: abs(q - p)); a, rate, wortel = g.sample(klank, z, k); k += 1
        m = int((eind - t) * st * SR) + int(.02 * SR); x = np.arange(m) / SR; toon = np.full(m, float(p)); lang = (eind - t) * st
        for tt, q in lijn[1:]: toon[int((tt - t) * st * SR):] = q
        if lang > .35: toon += .35 * np.sin(2 * np.pi * 6.2 * x) * np.clip((x - .15) / .2, 0, 1)
        if soort == 'gil': toon -= 5 * np.sin(np.pi * np.clip((x - .12) / (lang * .5), 0, 1))
        if soort == 'duik': toon -= 14 * np.clip((x - lang * .45) / (lang * .55), 0, 1) ** 1.6
        y = np.interp(np.cumsum(2 ** ((toon - wortel) / 12) * rate / SR), np.arange(len(a)), a, right=0)
        q = int(.02 * SR); y[-q:] *= np.linspace(1, 0, q); y[:30] *= np.linspace(0, 1, 30); b = int(t * st * SR); uit[b:b + m] += y[:len(uit) - b]
    return uit


f = s.fijn; crash = s.crash
def tap(akkoorden, l=2, keer=4): return [n for a in akkoorden for n in akk(a, keer)]
tapping = (Solo().n(tap(['B5 G5 E5', 'C6 G5 E5']), 2).n(tap(['C6 A5 E5', 'B5 A5 D#5']), 2).n(tap(['B5 G5 E5', 'D6 A5 F#5']), 2)
           .n(loop('E4', 15, lad=HARM), 2).h('E6', 18, 'duik').h('E5', 48))
motor16 = [f({**d.motor, **crash}, 16), f(d.motor, 16), f({**d.motor, **crash}, 16), f(s.fill, 16)] + [f(x, 16) for x in s.beat]
tremolo = (Solo().h('E5', 12).n(golf('E5', 6, 3), 4).h('C6', 12).n([P('B5')] * 3 + [P('A5')] * 3 + [P('G5')] * 3, 4)
           .h('A5', 12).n(golf('A5', 4, 3, -1), 4)
           .n(sum([[P(x)] * 4 for x in ('E4', 'G4', 'B4', 'E5')], []), 3).n(sum([[P(x)] * 4 for x in ('F#4', 'A4', 'C5', 'F#5')], []), 3)
           .n(sum([[P(x)] * 4 for x in ('G4', 'B4', 'E5', 'G5')], []), 3).n(sum([[P(x)] * 4 for x in ('A5', 'B5', 'D#6')], []), 3).h('E6', 12).h('E6', 48, 'duik'))
alleen = (Solo().h('B5', 24, 'gil').n(loop('E6', 16, -1), 1.5).n(golf('E4', 6, 4), 1.5).h('D5', 12)
          .n(tap(['E5 B4 G4 B4'], keer=2) + tap(['E5 C5 G4 C5'], keer=2) + tap(['F#5 C5 A4 C5'], keer=2) + tap(['F#5 D#5 B4 D#5'], keer=2), 1.5)
          .n(golf('G4', 6, 4, lad=HARM), 1.5).h('E6', 12, 'duik').h('E5', 48))
stil = {'c': '9' + '.' * 47, 'k': '9' + '.' * 47}
alleen_dr = [{**stil}, f({**d.motor, **crash}, 16), f(d.motor, 16), f({'k': '9.9. 9.9. 9.9. 9.9.', 's': '4455 6677 8899 9999'}, 16)] + [f(x, 16) for x in s.beat]
alles = (Solo().n(loop('E5', 8, lad=HARM), 3).h('E6', 24, 'gil').n(tap(['B5 G5 E5', 'C6 G5 E5'], keer=2), 4).n(tap(['C6 A5 E5', 'B5 A5 D#5'], keer=2), 4)
         .n(loop('B5', 8, -1), 3).h('E5', 24).n(golf('E4', 4, 4), 3).n(golf('A4', 4, 4), 3)
         .n(golf('D5', 4, 4), 3).n([P(x) for x in 'E6 B5 E6 B5 D#6 B5 D#6 B5'.split()], 3).h('E6', 24, 'duik').h('E5', 48))
CLIPS = {'1_tapping': (tapping, motor16, 124), '2_tremolo_steeds_hoger': (tremolo, s.SLOTSTUK, 210), '3_gitaar_begint_alleen': (alleen, alleen_dr, 124), '4_alles_tegelijk_los': (alles, s.SLOTSTUK, 210)}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for naam, (so, dr, bpm) in CLIPS.items():
        if sys.argv[1:] and naam[0] not in sys.argv[1:]: continue
        ev = so.ev; land = ev[-1][0]; assert land in (192, 384), (naam, land)
        x, _ = d.speel(dr, 48, bpm); n = len(x) + SR // 2; mix = np.zeros(n); mix[:len(x)] = x / np.sqrt((x ** 2).mean()) * .7
        gt = speel(ev, bpm, land + 48)[:n]; sch = 1 / np.sqrt((gt[gt != 0] ** 2).mean()); mix[:len(gt)] += gt * sch * .95
        for p in (40, 47, 52): y = speel([[land, 72, p, '']], bpm, land + 72)[:n]; mix[:len(y)] += y * sch * .28
        mix *= .1 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95 if piek > .95 else mix
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        sec = land * 5 / bpm; m = [e for e in ev if e[0] < land]
        print(f'{naam}: gevecht op {sec:.1f} s, {len(m)/sec:.1f} noten/s, snelste {bpm/5/min(e[1] for e in m):.1f}/s, hoogste {max(e[2] for e in m)}, piek {piek:.2f}')
        fout = []                                                             # controle: klinkt elke rechte toon van minstens 70 ms zoals bedoeld?
        for t, l, p, so_ in m:
            a, b = int((t * 5 / bpm + .006) * SR), int((t + l) * 5 / bpm * SR); y = gt[a:b]
            if so_ or len(y) < .06 * SR: continue
            c = np.fft.irfft(np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 16)) ** 2); T = SR / (440 * 2 ** ((p - 69) / 12)); q = c[int(T * .92):int(T * 1.08) + 2]
            if abs(1200 * np.log2((int(T * .92) + q.argmax()) / T)) > 60: fout.append((t, p))
        print('   verkeerde tonen:', fout)
