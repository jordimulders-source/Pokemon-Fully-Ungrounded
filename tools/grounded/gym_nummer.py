#!/usr/bin/env python3
"""Battle! Gym Leader, het hele nummer (Jordi, 31 dec: "voor 1 had ik het idee voor de main gitaar rif en 4 en 5 is dan waar het nummer daarna heen gaat",
"bloodpumping moet deze theme zijn"). Buiten de ROM. Intro = goedgekeurde clip 12 (gym_boss_proef.py 7), bas = 2b op de dalende trap.
Riff = zijn opname 1, melodie = zijn opnames 4 en 5; tweede stem, orgel, koor, solo's en slot zijn van Claude.
Gebruik: python3.11 tools/grounded/gym_nummer.py"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds
import gym_bas_proef as b
import gym_boss_proef as boss
import gym_drum_proef as d
import gym_shred_proef as h
import gym_solo_proef as s

UIT, SR, BPM, ST = 'docs/concept/muziek/gymleader/nummer/', 44100, 124, 240 / 124 / 48
P, LAD, HARM = h.P, h.LAD, h.HARM
AKK = {'E': (4, 7, 11), 'D': (2, 6, 9), 'C': (0, 4, 7), 'B': (11, 3, 6), 'G': (7, 11, 2), 'A': (9, 0, 4)}
LAAG = {'E': 40, 'G': 43, 'A': 45, 'B': 47, 'C': 48, 'D': 50}
TRAP = 'E D C B E G A B'.split()

# Jordi: "je mag de opnames aanpassen he", "ze zijn verre van perfect". Gebleven: riff valt elke maat van F# op E; melodie zakt G D C B en klimt dan.
RIFF = ('F#3/2 E3/4 E3/2 B2/2 A2/1 B2/1 D3/2 E3/2 | F#3/2 E3/4 D3/2 A2/2 B2/1 D3/1 A2/2 B2/2 | F#3/2 E3/4 E3/2 C3/2 B2/1 C3/1 D3/2 E3/2 | F#3/3 F#3/3 D#3/2 B2/1 D#3/1 F#3/2 A3/4 | '
        'F#3/2 E3/4 E3/2 B2/2 A2/1 B2/1 D3/2 E3/2 | F#3/2 G3/4 G3/2 D3/2 B2/1 D3/1 E3/2 F#3/2 | F#3/2 E3/4 E3/2 C3/2 B2/1 C3/1 E3/2 G3/2 | B2/2 D#3/2 F#3/2 A3/2 B3/2 A3/2 F#3/2 D#3/2')
ZANG_LAAG = 'G4/3 G4/3 B4/2 A4/2 B4/2 A4/1 G4/1 F#4/2 | F#4/3 D4/9 C4/1 D4/1 E4/2 | E4/3 C4/9 B3/1 C4/1 D4/2 | D#4/3 B3/5 D#4/2 F#4/2 A4/4'
KLIM = 'G4/3 G4/3 A4/2 B4/2 A4/2 G4/2 A4/2 | B4/3 B4/9 A4/2 B4/2 | C5/3 C5/5 B4/2 A4/2 C5/4 | D5/3 D#5/13'
ZANG_HOOG = ('G5/3 G5/3 B5/2 A5/2 B5/2 A5/1 G5/1 F#5/2 | F#5/3 D5/9 C5/1 D5/1 E5/2 | E5/3 C5/9 B4/1 C5/1 D5/2 | D#5/3 F#5/5 D#5/2 F#5/2 A5/4 | '
             'G5/3 G5/3 A5/2 B5/2 A5/2 G5/2 A5/2 | B5/3 B5/9 A5/1 G5/1 F#5/2 | A5/3 A5/5 G5/2 E5/2 A5/4 | B5/3 B5/13')
SLOT = 'G5/8 A5/8 | B5/16 | G5/8 A5/8 | B5/12 A5/2 F#5/2'


def lees(txt, maat):
    o = []
    for m, z in enumerate(txt.split('|')):
        t = 0
        for w in z.split():
            n, l = w.split('/'); l = int(l)
            if n != '-': o.append([(maat + m) * 48 + t * 3, l * 3, P(n), ''])
            t += l
        assert t == 16, (z, t)
    return o


def onder(ev, akk, maat):
    """Tweede gitaar: lange tonen op de dichtste akkoordtoon eronder, korte een terts lager in de ladder."""
    o = []
    for t, l, p, q in ev:
        m = int(t // 48) - maat; w = akk[m][0 if t % 48 < 24 else -1]; lad = HARM if w == 'B' else LAD
        o.append([t, l, max(x for x in range(p - 12, p - 2) if x % 12 in AKK[w]) if l >= 12 or p not in lad else lad[lad.index(p) - 2], q])
    return o


def arp(akk, maat, laagst):
    o = []
    for m, a in enumerate(akk):
        for k in range(16):
            w = a[0] if k < 8 else a[-1]; ton = [x for x in range(laagst, laagst + 24) if x % 12 in AKK[w]][:5]
            o.append([(maat + m) * 48 + k * 3, 3, ton[(0, 2, 1, 3, 2, 4, 3, 2)[k % 8]], ''])
    return o


def hak(akk, maat, vorm=((0, 6), (6, 6), (12, 4))):
    return [[(maat + m) * 48 + t * 3, l * 3, LAAG[a[0] if t < 8 else a[-1]], ''] for m, a in enumerate(akk) for t, l in vorm]


f = h.f; M = d.motor; KL = s.crash
def D(txt): return f(txt, 16)
fill1 = {'k': '9.9. 9.9. 9.9. 9999', 's': '..9. ..9. 9999 ....', 'h': '.... .... .... aacd', 'o': '8.5. 8.5. .... ....'}
fill2 = {'k': '9.9. 9.9. 9.9. 9.9.', 's': '9599 .... .... ..99', 'h': '.... aaaa bbcc dd..', 'c': '9...............'}
rol = d.t; rol2 = d.t2
groei = {'k': '9.9. 9.9. 9999 9999', 's': '5566 6677 7788 9999', 'c': '9... .... 9... ....'}
stop = lambda toms: {'k': '9..9 ..9. 9.9. 9.9.', 's': '9..9 ..9. .... ....', 'c': '9..9 ..9. .... ....', 'h': '.... .... ' + toms}
ZO = {k: v for k, v in M.items() if k != 'o'}
VORM = [('riff', 8), ('melodie', 8), ('melodie_hoog', 8), ('klappen', 4), ('solo', 8), ('climax', 8), ('slot', 4)]


def bouw():
    """Alle partijen van een ronde: {naam: noten op raster 48 per maat} en de drummaten."""
    p = {k: [] for k in 'riff hak lead lead2 orgel koor bas'.split()}; dr = []; m = 0; trap = b.RIFF['3_dalende_trap']; V = [(a,) for a in TRAP]
    # riff: opname 1, eerst gitaar, bas en drums, daarna antwoordt het orgel in de lange toon
    p['riff'] += lees(RIFF, m); p['bas'] += lees(trap, m)
    p['orgel'] += lees('-/3 E5/1 G5/2 E5/2 D5/2 B4/6 | -/3 D5/1 G5/2 B5/2 A5/2 G5/6 | -/3 E5/1 A5/2 B5/2 G5/2 A5/6 | B4/2 D#5/2 F#5/2 A5/2 B5/8', m + 4)
    dr += [D({**M, **KL}), D(M), D({**M, 's': '..9. ..93 ..9. ..9.'}), D(fill1), D({**M, **KL}), D(M), D({**M, 's': '..9. ..93 ..9. .399'}), D(fill2)]; m += 8
    # melodie: opnames 4 en 5; gitaar zingt de daling, orgel neemt de klim over en de gitaar antwoordt
    p['lead'] += lees(ZANG_LAAG, m) + lees('E5/12 D5/2 E5/2 | G5/10 F#5/2 D5/4 | E5/8 G5/4 A5/4 | F#5/3 F#5/13', m + 4)
    p['orgel'] += lees('B4/6 E5/10 | F#5/6 A5/10 | G5/6 E5/10 | F#5/8 A5/8', m) + lees(KLIM, m + 4)
    p['hak'] += hak(V, m); p['bas'] += lees(trap, m)
    dr += [D({**M, **KL}), D(M), D(M), D(fill1), D({**rol, **KL}), D(rol2), D(rol), D(fill2)]; m += 8
    # melodie hoog: twee sologitaren samen, orgel in zestienden, koor erbij in de klim
    z = lees(ZANG_HOOG, m); p['lead'] += z; p['lead2'] += onder(z, V, m); p['orgel'] += arp(V, m, 59); p['hak'] += hak(V, m); p['bas'] += lees(trap, m)
    p['koor'] += lees('B4/16 | D5/16 | E5/16 | D#5/16', m + 4)
    dr += [D({**M, **KL}), D({**M, 's': '..9. ..93 ..9. ..9.'}), D(M), D(fill2), D({**ZO, **KL}), D(ZO), D({**ZO, 'c': '9... .... 9... ....'}), D(groei)]; m += 8
    # klappen: hele band samen, de drums rollen in de gaten
    for i, a in enumerate('EGAB'):
        p['hak'] += [[(m + i) * 48 + t * 3, l * 3, LAAG[a], ''] for t, l in ((0, 3), (3, 3), (6, 10))]; w = LAAG[a]
        p['bas'] += [[(m + i) * 48 + t * 3, l * 3, w, ''] for t, l in ((0, 3), (3, 3), (6, 10))]
        top = {'E': 'E5 G5 B4', 'G': 'G5 B5 D5', 'A': 'A5 B5 E5', 'B': 'B5 A5 F#5'}[a].split(); p['lead'] += [[(m + i) * 48 + t * 3, l * 3, P(n), ''] for (t, l), n in zip(((0, 3), (3, 3), (6, 10)), top)]
        p['orgel'] += [[(m + i) * 48 + t * 3, l * 3, x, ''] for (t, l), x in zip(((0, 3), (3, 3), (6, 10)), [min(q for q in range(59, 80) if q % 12 == AKK[a][j]) for j in (1, 0, 2)])]
    dr += [D(stop('aaaa bbcc')), D(stop('abab cdcd')), D(stop('aabb ccdd')), D({'k': '9.9. 9.9. 9999 9999', 's': '9..9 ..9. 9999 9999', 'c': '9..9 ..9. .... ....', 'h': '.... .... aabb ccdd'})]; m += 4
    # solo: gitaar, orgel, gitaar, dan samen omhoog
    S = [(a,) for a in 'A C E D A C B B'.split()]; tap = h.tap
    g1 = h.Solo(); g1.t = m * 48; g1.n(tap(['E5 C5 A4', 'A5 E5 C5', 'G5 E5 C5', 'B5 G5 E5']), 2); g1.h('B5', 24).h('G5', 24).h('F#5', 48)
    g1.n(h.golf('C4', 8, 4), 1.5).n(tap(['G5 E5 C5 E5', 'B5 G5 E5 G5'], keer=2), 3).n(h.golf('D#4', 4, 4, lad=HARM), 3).n(h.golf('A4', 4, 4, lad=HARM), 3); p['lead'] += g1.ev
    o = h.Solo(); o.t = m * 48; o.h('E4', 48).h('G4', 48).n(h.golf('B4', 4, 4), 3).n(h.golf('A5', 4, 4, -1), 3).h('C5', 48).h('E5', 48)
    o.n(h.golf('F#4', 4, 4, lad=HARM), 3).n(h.golf('C5', 4, 4, lad=HARM), 3); p['orgel'] += o.ev; p['hak'] += hak(S, m)
    LG = {'A': 'A2/2 A2/2 E3/2 A2/2 G3/2 E3/2 C3/2 E3/2', 'C': 'C3/2 C3/2 G2/2 C3/2 E3/2 D3/2 C3/2 B2/2', 'E': 'E2/2 E2/2 B2/2 E3/2 D3/2 B2/2 G2/2 F#2/2', 'D': 'D3/2 D3/2 A2/2 D3/2 F#3/2 E3/2 D3/2 C3/2',
          'B': 'B2/2 B2/2 F#2/2 B2/2 A2/2 B2/2 D#3/2 F#3/2'}
    p['bas'] += lees(' | '.join(LG[a[0]] for a in S), m)
    dr += [D({**M, **KL}), D(M), D({**rol, **KL}), D(rol2), D({**M, **KL}), D(M), D({**groei, 's': '3344 4455 5566 6677'}), D({'k': '9999 9999 9999 9999', 's': '7788 8899 9999 ....', 'h': '.... .... .... abcd', 'c': '9... .... 9... ....'})]; m += 8
    # climax: riff van opname 1 en melodie van opnames 4 en 5 tegelijk, met tweede gitaar en koor
    z = lees(ZANG_HOOG, m); p['lead'] += z; p['lead2'] += onder(z, V, m); p['riff'] += lees(RIFF, m); p['bas'] += lees(trap, m)
    p['koor'] += lees('E5/16 | F#5/16 | G5/16 | F#5/16 | E5/16 | G5/16 | E5/16 | D#5/8 F#5/8', m); p['orgel'] += arp(V, m, 59)
    dk = {**ZO, 'c': '9.......9.......'}; dr += [D(dk), D(dk), D(dk), D(fill2), D(dk), D({**rol, 'c': dk['c']}), D({**rol2, 'c': dk['c']}), D(groei)]; m += 8
    # slot: twee keer omhoog, laatste maat rolt terug de riff in
    E_ = [('C', 'D'), ('E',), ('C', 'D'), ('B',)]; z = lees(SLOT, m); p['lead'] += z; p['lead2'] += onder(z, E_, m); p['hak'] += hak(E_, m, ((0, 3), (3, 3), (6, 2), (8, 3), (11, 3), (14, 2)))
    p['koor'] += lees('E5/8 F#5/8 | G5/16 | E5/8 F#5/8 | F#5/16', m); p['orgel'] += arp(E_, m, 59)
    p['bas'] += lees('C3/3 C3/3 G2/2 D3/3 D3/3 A2/2 | E2/3 E3/3 B2/2 E2/3 E3/3 B2/2 | C3/3 C3/3 G2/2 D3/3 D3/3 A2/2 | B2/3 B2/3 F#2/2 B2/2 A2/2 F#2/2 D#3/2', m)
    dr += [D(dk), D(dk), D({**dk, 's': '..9. ..93 ..9. .399'}), D({'k': '9.9. 9.9. 9999 9999', 's': '9999 .... .... 9999', 'h': '.... aabb ccdd ....', 'c': '9...............'})]; m += 4
    return p, dr, m


def orgelklank(x): x = x / np.abs(x).max(); return np.tanh(2.2 * ds.piek(x, 1400, 4, .8))
KOOR, ORG = boss.gm(52, 2.2), boss.gm(18, 2.2, orgelklank)


def speel(naam, ev, tot):
    n = int((tot * ST + 1) * SR); vol = lambda x: np.pad(x, (0, max(0, n - len(x))))[:n]; ev = sorted(ev)
    if naam in ('lead', 'lead2'): return vol(h.speel(ev, BPM, tot))
    if naam in ('riff', 'hak'):                                                  # powerchord: op de GBA een sample; op D# geen kwint
        return sum(vol(h.speel([[t, l, p + i, q] for t, l, p, q in ev if i != 7 or p % 12 != 3], BPM, tot)) for i in (0, 7, 12))
    if naam == 'bas': return b.speel_met([(t / 3, l / 3, p) for t, l, p, _ in ev], n, b.PLECTRUM['2b_met_licht_plectrum'])
    uit = np.zeros(n)
    for t, l, p, _ in ev:
        x = (KOOR if naam == 'koor' else ORG)(p); m = min(len(x), int(l * ST * SR) + int(.02 * SR)); y = x[:m].copy(); q = int(.02 * SR); y[-q:] *= np.linspace(1, 0, q); a = int(t * ST * SR); y = y[:n - a]; uit[a:a + len(y)] += y
    return uit


def begrens(x, top=.8):
    """Vangt pieken op zonder ze plat te drukken (anders kraken de drums en gitaar samen)."""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    k = int(.006 * SR); return x * uniform_filter1d(np.minimum(1, top / np.maximum(maximum_filter1d(np.abs(x), 2 * k + 1), 1e-9)), k)


STERK = {'riff': .62, 'hak': .42, 'lead': .8, 'lead2': .5, 'orgel': .36, 'koor': .3, 'bas': .5, 'drums': .78}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True); boss.NIET_SCHRIJVEN = True; boss.ronde7(); intro, staart, land = boss.DEEL
    p, dr, maten = bouw(); extra = 8; tot = (maten + extra) * 48                 # na een ronde nog de riff: zo hoor je de herhaling
    assert len(dr) == maten; top = max(e[2] for k in ('lead', 'lead2', 'orgel', 'koor') for e in p[k]); assert top <= 83, top
    dr = dr + dr[:extra]; L = {}
    for k, ev in p.items(): L[k] = speel(k, ev + [[t + maten * 48, l, q, x] for t, l, q, x in ev if t < extra * 48], tot)
    x, _ = d.speel(dr, 48, BPM); n = len(L['bas']); L['drums'] = np.pad(x, (0, max(0, n - len(x))))[:n]
    L = {k: v / np.sqrt((v[v != 0] ** 2).mean()) * STERK[k] for k, v in L.items()}; stap = np.arange(n) / SR / ST; grens = [0]
    for _, l in VORM: grens.append(grens[-1] + l)
    assert grens[-1] == maten
    # verloop: melodie iets ruimte onder orgel en koor, climax het sterkst
    niveau = dict(riff=1.32, melodie=1.12, melodie_hoog=1.14, klappen=1.22, solo=1.14, climax=1.3, slot=1.36); lijf = sum(L.values()); lijf = lijf / np.sqrt((lijf ** 2).mean()) * .19
    kr = np.concatenate([[niveau[v]] * l for v, l in VORM] + [[1.32] * (extra + 1)]); lijf *= kr[np.minimum(stap // 48, len(kr) - 1).astype(int)]
    einde = (maten + 4) * 48; lijf *= np.clip((tot - 6 - stap) / (tot - einde), 0, 1)
    lijf = begrens(lijf); a = int(round(land * SR)); mix = np.zeros(a + n); mix[a:] = lijf; q = int(.03 * SR); mix[:a] += intro[:a]; mix[a:a + q] += (intro - staart)[a:a + q] * np.linspace(1, 0, q); e = min(len(staart), a + int(2.2 * SR)); mix[a:e] += staart[a:e]
    print('intro gelijk aan goedgekeurd: %.6f' % np.abs(mix[:a] - intro[:a]).max(), 'piek %.2f' % np.abs(mix).max()); mix = np.tanh(mix / .95) * .95
    f_ = UIT + 'gym_leader_v1.mp3'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', f_], input=mix.astype(np.float32).tobytes(), check=True)
    db = lambda v: 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-9)
    print('intro 0:00, sterkte laatste 3 s %.1f dB; totaal %.1f s' % (db(mix[a - 3 * SR:a]), len(mix) / SR))
    trom = np.zeros(tot)                                                        # stemmen op de GBA: schatting, elke slag klinkt ~0,3 s, een stem per trommel
    for i, mt in enumerate(dr):
        for c, r in mt.items():
            ks = [r] if c != 'h' else [''.join('9' if ch in t else '.' for ch in r) for t in ('ae', 'bf', 'cg', 'dh')]
            for r2 in ks:
                z = np.zeros(tot, bool)
                for j, ch in enumerate(r2):
                    if ch != '.': z[i * 48 + j:i * 48 + j + (24 if c == 'c' else 7)] = True
                trom += z
    for (naam, l), g0 in zip(VORM, grens):
        i, j = a + int(g0 * 48 * ST * SR), a + int((g0 + l) * 48 * ST * SR); i2, j2 = i - a, j - a; st = np.zeros(tot)
        for k, ev in p.items():
            for t, dl, _, _ in ev: st[int(t):int(np.ceil(t + dl))] += 1
        som = (st + trom)[g0 * 48:(g0 + l) * 48]
        print('%-13s %d:%04.1f  %5.1f dB  stemmen max %d gem %.1f | ' % (naam, i / SR // 60, i / SR % 60, db(mix[i:j]), som.max(), som.mean()), ' '.join('%s %.0f' % (k, db(v[i2:j2])) for k, v in L.items() if np.abs(v[i2:j2]).max() > .01))
    print('herhaling %d:%04.1f' % ((a / SR + maten * 48 * ST) // 60, (a / SR + maten * 48 * ST) % 60))
    for k, ev in p.items():
        ev = sorted(ev); print('%-6s %3d noten, %d-%d, overlappend %d' % (k, len(ev), min(e[2] for e in ev), max(e[2] for e in ev), sum(1 for u, v in zip(ev, ev[1:]) if v[0] < u[0] + u[1] - .01)))
