#!/usr/bin/env python3
"""Battle! Gym Leader: intro-solo's op gitaarklank 2 (Jordi, 31 dec: "veruit het meest gitaar") met de drums van gym_drum_proef.py. Eigen noten.
Per clip: solo, roffel, landing met een powerchord en twee maten beat. Buiten de ROM. Oordelen: docs/concept/muziek/gymleader/README.md.
Notatie: noot/lengte in stappen, ~ = gegrepen zonder aanslag, - = rust. Gebruik: python3.11 tools/grounded/gym_solo_proef.py [nr ...]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gym_gitaar_proef as g
import gym_drum_proef as d

UIT, SR = 'docs/concept/muziek/gymleader/solo/', 44100
NAAM = {'C': 0, 'D': 2, 'D#': 3, 'E': 4, 'F#': 6, 'G': 7, 'A': 9, 'A#': 10, 'B': 11}
ONDER = {'E': 5, 'G': 3, 'B': 4, 'D': 3, 'C': 3, 'A': 5, 'F#': 4, 'D#': 4}          # tweede gitaar: dichtstbijzijnde akkoordtoon eronder


def lijn(txt, per_tel, tweede=False):
    o, t = [], 0
    for w in txt.replace('|', ' ').split():
        n, l = w.split('/') if '/' in w else (w, 1); l = float(l)
        if n != '-':
            h = n[0] == '~'; n = n.lstrip('~'); p = NAAM[n[:-1]] + 12 * int(n[-1]) + 12 - (ONDER[n[:-1]] if tweede else 0)
            o.append((t / per_tel, l / per_tel, p, 'h' if h else 'p'))
        t += l
    return o, t / per_tel


def gitaar(ev, tot, bpm):
    g.T, g.zin = 60 / bpm, lambda: (ev, tot); return g.speel('opname')


K, H = '9687 9687 9687 9687', '8.5. 8.5. 8.5. 8.5.'
crash = {'c': '9...............'}
beat = [{**d.motor, **crash}, {**d.motor, 's': '..9. ..93 ..9. .39.'}]
fill = {'k': '9.9. 9.9. 9.9. 9.9.', 'h': 'aaaa bbbb cccc dddd'}
half = {'k': '9... ..9. 9... 9.9.', 's': '.... 9... .... ....', 'h': '.... .... bfbf dhdh'}
d5 = {**d.d1, 'c': '9...........'}


def fijn(maat, stappen):
    """Maat van 12 of 16 stappen op een raster van 48, zodat triolen en zestienden in een clip kunnen."""
    return {n: ''.join(c + '.' * (48 // stappen - 1) for c in p.replace(' ', '')) for n, p in maat.items()}


# clip 5: opbouw van het slot van Song for the Dead (Jordi, 31 dec: "gaat vooral om het eind stuk"): triolen, dan een groeiende snareroffel; eigen slagen
trio = {'k': '..9 ..9 ..9 ..9', 's': '9.. .8. 9.. ...', 'h': '.a. d.. .b. cd.', 'o': '4.. 4.. 4.. 4..'}
trio2 = {'k': '..9 ..9 ..9 ..9', 's': '98. ... 98. ...', 'h': '... da. ... dc.', 'o': '4.. 4.. 4.. 4..'}
def rol(a, b): return {'k': '9... 9... 9... 9...', 's': ''.join(str(round(a + (b - a) * i / 15)) for i in range(16))}
snel = {'k': '9.8. ..8. 9.8. ..8.', 's': '.... 9... .... 9...', 'r': '9... 9... 9... 9...'}
SLOTSTUK = [fijn({**trio, 'c': '9...........'}, 12), fijn(trio2, 12), fijn(trio, 12), fijn(trio2, 12), fijn(rol(3, 4), 16), fijn(rol(4, 6), 16), fijn(rol(6, 7), 16),
            fijn(rol(8, 9), 16), fijn({**snel, **crash}, 16), fijn(snel, 16), fijn({**snel, 's': '.... 9... .... 9.99'}, 16)]
SOLO = {
    '5_slotstuk': ('B4/12 E5/24 D5/12 | B4/4 D5/4 ~B4/4 A4/12 G4/24 | A4/12 C5/24 E5/12 | D5/4 E5/4 ~D5/4 B4/12 -/24 | '
                   'G4/12 B4/12 E5/24 | A4/12 C5/12 F#5/24 | B4/12 E5/12 G5/24 | A5/24 F#5/12 D#5/12 | E5/48', 48, 210, False, SLOTSTUK),
    '1_roepend': ('E5/10 D5/2 ~E5/2 G5/2 | F#5/8 D5/4 B4/4 | C5/6 ~B4/2 C5/4 E5/4 | A5/8 ~G5/2 F#5/2 D#5/4 | E5/16', 16, 124, False,
                  [{**d.t, **crash}, d.t, d.t2, fill] + beat),
    '2_snelle_loop': ('E4 ~F#4 G4 B4 G4 ~A4 B4 D5 B4 ~C5 D5 F#5 E5/4 | E5 ~D#5 E5 B4 E5 B4 D5 B4 C5 ~B4 A4 B4 G4/4 | '
                      'A4 ~B4 C5 E5 C5 ~D5 E5 G5 E5 ~F#5 G5 A5 B5/4 | B5 G5 E5 A5 F#5 D#5 G5 E5 B4 ~C5 D#5 E5 F#5/4 | E5/16', 16, 124, False,
                      [{**d.motor, **crash}, d.motor, {**d.motor, **crash}, {'k': '9..9 ..9. 9.9. 9.9.', 's': '9..9 ..9. .... 9999', 'c': '9..9..9.........'}] + beat),
    '3_vraag_en_antwoord': ('E3/2 E3 G3 A3/2 A#3 ~A3 G3/2 E3/2 -/4 | -/2 B4/2 D5/2 E5/6 ~D5/2 B4/2 | E3/2 E3 G3 A3/2 C4 ~B3 A3/2 G3/2 -/4 | '
                            'E5/2 G5/2 A5/4 F#5/2 D#5/2 -/4 | E5/16', 16, 124, False,
                            [{'k': '9.99 9.99 9.9. ....', 's': '.... .... .... 6789', 'c': '9...............'}, d.s1,
                             {'k': '9.99 9.99 9.9. ....', 's': '.... .... .... ....', 'h': '.... .... .... abcd'}, {**d.s1, 's': '3339 3393 3393 9999'}] + beat),
    '4_twee_gitaren_in_drieen': ('E4 G4 B4 E5/6 D5 B4 D5 | C5/6 B4/2 ~A4 G4/3 | A4 C5 E5 A5/6 G5 E5 G5 | F#5/6 E5/2 ~D5 B4/3 | G5/3 F#5/3 E5/3 D5/3 | '
                                 'C5/2 D5 F#5/3 -/6 | E5/12', 12, 165, True,
                                 [d5, d.d1, d5, d.d2, d.d1, {'k': '9.. 9.. 9.. 9..', 's': '... ... 999 ...', 'h': '... ... ... bcd'}, d5, d.d2]),
}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for naam, (txt, st, bpm, twee, maten) in SOLO.items():
        if sys.argv[1:] and naam[0] not in sys.argv[1:]: continue
        ev, tot = lijn(txt, st // 4); n_solo = len(txt.split('|')) - 1; assert abs(tot - 4 * (n_solo + 1)) < .01, (naam, tot)
        dr, _ = d.speel(maten, st, bpm); n = len(dr) + SR // 2; mix = np.zeros(n); mix[:len(dr)] = dr / np.sqrt((dr ** 2).mean()) * .8
        def bij(x, v):
            x = x[:n]; mix[:len(x)] += x * v
        solo = gitaar(ev, tot, bpm); sch = 1 / np.sqrt((solo[solo != 0] ** 2).mean())
        bij(solo * sch, .62 if twee else .8)
        if twee: bij(gitaar(lijn(txt, st // 4, True)[0], tot, bpm) * sch, .5)
        for p in (40, 47, 52): bij(gitaar([(4 * n_solo, 6, p, 'p')], 4 * n_solo + 6, bpm) * sch, .28)   # powerchord op de landing
        mix *= .1 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95 if piek > .95 else mix
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        print(f'{naam}: landing op {4*n_solo*60/bpm:.1f} s, totaal {n/SR:.1f} s, piek {piek:.2f}, hoogste noot {max(e[2] for e in ev)}, {len(ev)} noten')
