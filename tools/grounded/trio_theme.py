#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Realm Trio, nieuwe poging (22 dec): drie schetsen, van scratch na schets 6.

Jordi over schets 6: "ok de methodiek klopt, maar ik weet niet of ik fan ben van dit nummer, ik begin binnenkort wel
opnieuw". Zijn eisen (18 dec): snel, episch, krachtig; elektrische gitaren met Andes-fluiten en percussie, "de gitaar is
de hoofdmoot en de fluiten ondersteunen"; past bij alle drie; laatste refrein een octaaf hoger; intro 10-20 s.
Werkwijze: docs/lessen/MUZIEK_MELODIE.md. Alles natuurlijk mineur (geen dominant: "geen andes", v1).
  a  630 E-mineur, 4/4, 172: de goedgekeurde intro (0-12 s) + een nieuw nummer: riff en antwoord, refrein, stil deel
  b  631 A-mineur, 12/8, 152: tinku (Boliviaanse strijddans): galop, 6 tegen 4 (hemiola)
  c  632 D-mineur, 4/4, 168: zwaar en breed: riff 3+3+3+3+2+2, koperblokken in kwinten, koor
Gebruik: python3 tools/grounded/trio_theme.py [a b c]"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_themes as F
from fu_themes import Arr, p, place, CHORD, BOMBO, ARO, CRASH, CAIXA

KICK, SNARE = F.ROCK_KICK, F.ROCK_SNARE
TRACKS = [('gtr', 29, 106, 48, 'ds'), ('gtr2', 30, 92, 84, 'ds'), ('hoorn', 60, 104, 56, 'ds'), ('tpt', 56, 84, 74, 'ds'),
          ('str', 48, 90, 80, 'ds'), ('koor', 52, 92, 64, 'ds'), ('ira', 75, 100, 34, 'ds'), ('arca', 75, 98, 94, 'ds'),
          ('char', 25, 84, 88, 'ds'), ('strum', 26, 82, 44, 'ds'), ('rl', 31, 94, 36, 'ds'), ('rh', 30, 74, 92, 'ds'),
          ('bass', 33, 108, 64, 'ds'), ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'),
          ('chaj', 122, 44, 80, 'psg')]
ORDER = ['drum', 'gtr', 'hoorn', 'bass', 'rl', 'str', 'gtr2', 'bombo', 'ira', 'arca', 'koor', 'tpt', 'strum', 'char', 'rh']


class Band:
    """Arrangement in eenheden: `n` per maat (16 = 16en in 4/4, 12 = achtsten in 12/8)."""

    def __init__(self, name, bpm, n, scale):
        self.a, self.N, self.u, self.scale = Arr(name, bpm, TRACKS), n, 16 / n, scale

    def n(self, part, bar, pos, ln, note, vel):
        self.a.n(part, bar, pos * self.u, ln * self.u, note, vel)

    def seg(self, spec):
        """Akkoorden van een maat -> [(akkoord, start, lengte)]."""
        c = spec if isinstance(spec, tuple) else (spec,)
        return [(ch, i * self.N // len(c), self.N // len(c)) for i, ch in enumerate(c)]

    def at(self, spec, pos):
        return [c for c, s, l in self.seg(spec) if s <= pos][-1]

    def parse(self, text):
        pos, out = 0, []
        for tok in text.split():
            nm, d = tok.split(':')
            d = int(d)
            if nm != 'r':
                out.append((pos, d, p(nm)))
            pos += d
        assert pos == self.N, (pos, text)
        return out

    def harm(self, note, steps):
        """Diatonisch `steps` toontrappen omlaag."""
        if not steps:
            return note
        k = self.scale.index(note % 12)
        for _ in range(steps):
            k -= 1
            note -= (self.scale[(k + 1) % 7] - self.scale[k % 7]) % 12
        return note

    def mel(self, b0, lines, *parts):
        """parts: (partij, octaafverschuiving, vel, toontrappen omlaag)."""
        beat = 4 if self.N == 16 else 3
        for i, t in enumerate(lines):
            for pos, d, nt in self.parse(t):
                for part, sh, vel, st in parts:
                    self.n(part, b0 + i, pos, d * 0.94 if d > 1 else 0.85, self.harm(nt, st) + sh,
                           vel + (6 if pos % beat == 0 else 0))

    def sikuri(self, b0, lines, vel=102, sh=0, fourths=False):
        """Zampoña's: om en om over links/rechts, of samen in kwarten."""
        for i, t in enumerate(lines):
            for k, (pos, d, nt) in enumerate(self.parse(t)):
                ln = d * 0.9
                if fourths:
                    self.n('ira', b0 + i, pos, ln, nt + sh, vel)
                    self.n('arca', b0 + i, pos, ln, self.harm(nt, 3) + sh, vel - 10)
                else:
                    self.n('ira' if k % 2 == 0 else 'arca', b0 + i, pos, ln, nt + sh, vel)

    def riff(self, bar, spec, pat, vel=106, pedal=None, fifth=True, bass=True):
        """Powerchord-riff: pat = [(pos, lengte, halve tonen boven de grondtoon)]; gitaar links/rechts + bas."""
        for pos, ln, off in pat:
            pc = p(pedal) % 12 if pedal else CHORD[self.at(spec, pos)][0]
            r = place(pc, 40) + off
            v = vel if ln > 1 or pos % 4 == 0 else vel - 14
            self.n('rl', bar, pos, ln * 0.85, r + 12, v)                    # 31 klinkt een octaaf lager
            if fifth:
                self.n('rh', bar, pos, ln * 0.85, r + 7, v - 8)
            if self.N == 12 and ln == 1:                     # galop: bas alleen op de tel (kanalen)
                if pos % 3 == 0:
                    self.n('bass', bar, pos, 2.2, place(pc, 28) + off, v)
            elif bass:
                lo = place(pc, 28) + off
                self.n('bass', bar, pos, ln * 0.85, lo if lo >= 28 else lo + 12, v)

    def pad(self, part, bar, spec, tones=(1,), lo=60, vel=80):
        for ch, s, l in self.seg(spec):
            for t in tones:
                self.n(part, bar, s, l - 0.4, place(CHORD[ch][1][t], lo), vel)

    def ost(self, bar, spec, shape, lo=57, vel=74, parts=('ira', 'arca'), acc=(0, 3), start=0):
        """Ostinato uit akkoordtonen; shape = index per eenheid (None = rust)."""
        for ch, s, l in self.seg(spec):
            t = sorted(place(x, lo) for x in CHORD[ch][1][:3])
            t += [x + 12 for x in t]
            for k in range(l):
                i = shape[(s + k) % len(shape)]
                if i is not None and s + k >= start:
                    self.n(parts[(s + k) % len(parts)], bar, s + k, 0.8, t[i], vel + (12 if (s + k) % 4 in acc else 0))

    def hits(self, part, bar, note, pat, ln=0.75):
        for x in pat:
            pos, v = x if isinstance(x, tuple) else (x, 104)
            self.n(part, bar, pos, ln, note, v)

    def shake(self, bar, vel=56):
        step = 2 if self.N == 16 else 1
        for k in range(0, self.N, step):
            self.a.n('chaj', bar, k * self.u, 0.5, 88, vel + (10 if k % (self.N // 4) == 0 else 0))

    def roll(self, bar, start, v0=66, note=SNARE):
        for k in range(start, self.N):
            self.n('drum', bar, k, 0.75, note, v0 + (k - start) * (52 // (self.N - start)))

    def finish(self, loop, end):
        rnd = random.Random(2)
        for part in ('ira', 'arca', 'hoorn', 'tpt', 'str', 'char', 'strum', 'gtr2'):
            for ev in self.a.parts.get(part, []):
                ev[3] = max(1, min(127, ev[3] + rnd.randint(-5, 5)))
        self.a.build(loop, end, ORDER)


def beat16(b, bar, mode='full', bombo=True, rand=False):
    if mode == 'full':
        b.hits('drum', bar, KICK, [(0, 116), (3, 96), (6, 104), (10, 106), (11, 92), (14, 98)])
        b.hits('drum', bar, SNARE, [(4, 112), (12, 114)])
    elif mode == 'drive':                                   # dubbel tempo voor het laatste refrein
        b.hits('drum', bar, KICK, [(k, 112 if k % 4 == 0 else 92) for k in (0, 2, 4, 6, 8, 10, 11, 12, 14, 15)])
        b.hits('drum', bar, SNARE, [(4, 114), (12, 116)])
    elif mode == 'half':
        b.hits('drum', bar, KICK, [(0, 112), (10, 96)])
        b.hits('drum', bar, SNARE, [(8, 108)])
    if bombo:
        b.hits('bombo', bar, BOMBO, [(0, 112), (8, 104)], 2.5)
        if mode != 'full' or rand:
            b.hits('bombo', bar, ARO, [(3, 66), (6, 78), (11, 66), (14, 78)])
    b.shake(bar)


# ======================================================================================================================
def song_a():
    """Goedgekeurde intro (fu_themes.trio, maat 0-7) + nieuw: V riff/antwoord | R refrein | S stil | O opbouw | R' hoog."""
    old = {}
    orig = Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts) or old.update(_wind=self.parts['wind'])
    F.trio()
    Arr.build = orig
    b = Band('vs_trio_a', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a
    end = a.t(8, 0)
    ren = {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'strum', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
           'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}
    for o, nw in ren.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.tempo_changes = [(8, 172)]
    a.cc('chaj', 0, 'prog', 123)                             # de wind van de intro op hetzelfde ruisspoor
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    V, R, S, O, R2 = 8, 16, 24, 32, 36
    END = R2 + 8
    r1 = [(0, 2, 0), (2, 1, 0), (3, 1, 0), (4, 2, 3), (6, 2, 0), (8, 2, 5), (10, 2, 0), (12, 2, 7), (14, 2, 5)]
    r2 = [(0, 2, 0), (2, 1, 0), (3, 1, 0), (4, 2, 3), (6, 2, 0), (8, 6, -2)]
    drv = [(0, 2, 0), (2, 1, 0), (3, 1, 0), (4, 2, 0), (6, 2, 0), (8, 2, 0), (10, 1, 0), (11, 1, 0), (12, 2, 0), (14, 2, 0)]
    # V: gitaarriff als hoofdzin, fluiten antwoorden; tweede helft hoorn + trompet lang erboven
    for i in range(8):
        b.riff(V + i, 'Em', r1 if i % 2 == 0 else r2, pedal='E3') if i < 6 else \
            b.riff(V + i, ('C', 'D')[i - 6], drv, fifth=False)
        beat16(b, V + i, rand=i < 4)
    for i, t in ((1, 'r:8 B5:1 D6:1 E6:2 D6:1 B5:1 A5:2'), (3, 'r:8 E6:1 D6:1 B5:2 A5:1 G5:1 E5:2')):
        b.sikuri(V + i, [t], 106, fourths=True)
    b.mel(V + 4, ['E4:12 G4:4', 'A4:6 G4:2 B4:8', 'C5:8 E5:4 D5:4', 'D5:8 A4:4 D5:4'], ('hoorn', 0, 106, 0), ('tpt', 0, 84, 0))
    b.hits('drum', V, CRASH, [(0, 80)], 4)
    b.roll(V + 7, 8)
    # R: refrein: hoorn + leadgitaar samen, strijkers als tegenlijn, zampoña-hoquetus eronder
    REF = ['G5:6 E5:2 G5:4 A5:4', 'A5:6 F#5:2 D5:4 A5:4', 'B5:12 A5:2 B5:2', 'G5:4 F#5:4 E5:8',
           'G5:6 E5:2 G5:4 A5:4', 'A5:4 B5:4 D6:8', 'D6:6 B5:2 A5:4 D6:4', 'E6:16']
    RCH = ['C', 'D', 'Em', 'Em', 'C', 'D', ('G', 'D'), 'Em']
    CNT = ['r:8 C5:4 E5:4', 'F#5:8 D5:8', 'r:4 G5:4 E5:4 D5:4', 'B4:8 D5:4 B4:4',
           'C5:8 E5:8', 'F#5:8 A5:8', 'G5:8 F#5:8', 'r:4 G5:4 A5:4 B5:4']
    def refrain(b0, high):
        for i in range(8):
            b.riff(b0 + i, RCH[i], drv, fifth=False)
            beat16(b, b0 + i, 'drive' if high else 'full', bombo=not high)
            if not high:
                b.ost(b0 + i, RCH[i], [0, 2, 1, None, 3, 2, 1, None], 55, 74)
        if not high:
            b.mel(b0, REF, ('hoorn', -12, 106, 0), ('gtr', -12, 88, 0))
            b.mel(b0, CNT, ('str', 0, 72, 0))
        else:
            b.mel(b0, REF, ('str', 12, 96, 0), ('hoorn', 0, 104, 0), ('gtr', -12, 102, 0), ('gtr2', -12, 88, 2))
        b.hits('drum', b0, CRASH, [(0, 82)], 4)
    refrain(R, False)
    # S: stil: charango-arpeggio, zampoña's in kwarten, strijkers; bombo als hartslag; vanaf maat 5 komt de band terug
    SCH = ['Am', 'Em', 'C', 'G', 'Am', 'Em', 'C', 'D']
    SM = ['E5:6 D5:2 C5:4 A4:4', 'B4:12 D5:4', 'E5:6 G5:2 A5:4 G5:4', 'D5:16',
          'E5:6 D5:2 E5:4 A5:4', 'G5:8 B5:8', 'C6:6 B5:2 G5:4 E5:4', 'A5:16']
    for i in range(8):
        b.ost(S + i, SCH[i], [0, 1, 2, 3, 2, 1, 2, 1] if i < 4 else [0, None, 2, None, 1, None, 2, None], 64, 74, ('char',))
        b.pad('str', S + i, SCH[i], (0, 2) if i < 4 else (2,), 55, 66 + i * 3)
        b.n('bass', S + i, 0, 14, place(CHORD[SCH[i]][0], 28), 92)
        b.hits('bombo', S + i, BOMBO, [(0, 112), (6, 76), (8, 98)], 2.5)
        if i >= 4:
            b.pad('koor', S + i, SCH[i], (1,), 57, 70 + i * 3)
            beat16(b, S + i, 'half', bombo=False)
    b.sikuri(S, SM[:4], 100, fourths=True)
    b.mel(S + 4, SM[4:], ('gtr', -12, 104, 0), ('gtr2', -12, 84, 2))
    # O: opbouw: riff komt terug op één toon, trompet-oproep stijgt, roffel, een tel stilte vóór het refrein
    for i in range(4):
        ch = ['C', 'D', 'Em', 'D'][i]
        stop = 12 if i == 3 else 16
        b.riff(O + i, ch, [x for x in drv if x[0] < stop], fifth=False)
        if i < 3:
            beat16(b, O + i)
        b.pad('koor', O + i, ch, (0, 2), 57, 80 + i * 6) if i < 3 else None
    b.mel(O, ['G4:4 C5:4 E5:8', 'F#4:4 A4:4 D5:8', 'G4:4 B4:4 E5:4 G5:4', 'A5:12 r:4'], ('hoorn', 0, 104, 0), ('tpt', 0, 92, 0))
    for k in range(12):
        b.n('drum', O + 3, k, 0.75, SNARE, 66 + k * 4)
    refrain(R2, True)
    b.roll(END - 1, 8)
    b.finish(V, END)


# ======================================================================================================================
def song_b():
    """Tinku in 12/8. Intro | T thema | T2 thema voller | H hemiola-riff | Z zampoña's/charango | T3 octaaf hoger."""
    b = Band('vs_trio_b', 152, 12, [9, 11, 0, 2, 4, 5, 7])
    a = b.a
    T, T2, H, Z, T3 = 8, 16, 24, 32, 40
    END = T3 + 8
    TH = ['A4:3 A4:2 C5:1 D5:2 E5:4', 'E5:3 D5:2 C5:1 A4:6', 'G4:3 B4:2 D5:1 G5:6', 'E5:3 D5:2 C5:1 A4:6',
          'E5:3 E5:2 G5:1 A5:6', 'G5:3 E5:2 D5:1 B4:6', 'C5:3 D5:3 E5:3 G5:3', 'A5:9 r:3']
    TCH = ['Am', 'Am', 'G', 'Am', 'C', 'G', ('F', 'G'), 'Am']
    gal = [(k, 1, 0) for k in (0, 2, 3, 5, 6, 8, 9, 11)]             # galop: lang-kort per tel
    hem = [(k, 2, o) for k, o in zip(range(0, 12, 2), (0, 3, 5, 0, 3, -2))]       # zes slagen tegen vier

    def tinku(bar, ch, vel=100, hemi=False, drums='full'):
        for q in range(4):
            for x, l, v in ((0, 1.2, vel), (2, 0.5, vel - 20)):
                if drums == 'full' and x == 2 and q % 2 == 0:
                    continue
                b.n('strum', bar, q * 3 + x, l, place(CHORD[b.at(ch, q * 3)][0], 57), v)
        b.hits('bombo', bar, BOMBO, [(0, 118), (5, 84), (6, 108)] if drums != 'full' else [(0, 118), (6, 108)], 1)
        if drums != 'full':
            b.hits('bombo', bar, ARO, [(2, 66), (3, 78), (8, 66), (9, 78), (11, 66)])
        if drums == 'full':
            b.hits('drum', bar, KICK, [(k, 112 if k % 3 == 0 else 92) for k in ((0, 4, 8) if hemi else (0, 2, 5, 6, 8, 11))])
            b.hits('drum', bar, SNARE, [(k, 112) for k in ((2, 6, 10) if hemi else (3, 9))])
        b.shake(bar)

    # intro (12,6 s): hartslag en charango alleen; roep van de zampoña's; gitaren zwellen; hemiola-slagen naar het thema
    CALL = ['r:3 E5:3 A5:6', 'G5:3 E5:3 D5:3 E5:3', 'r:3 E5:3 A5:3 C6:3', 'B5:3 G5:3 A5:6']
    for i in range(4):
        b.hits('bombo', i, BOMBO, [(0, 100 + i * 5), (2, 70 + i * 4), (6, 92 + i * 5)], 2.5)
        b.ost(i, 'Am', [0, None, 2, 1, None, 2], 57, 66 + i * 5, ('char',))
    b.a.cc('chaj', 0, 'prog', 123)
    b.a.cc('chaj', a.t(4, 0), 'prog', 122)
    b.a.parts['chaj'] += [[0, a.t(3, 12), 60, 74]]
    b.sikuri(0, CALL, 104, fourths=True)
    b.n('rl', 2, 0, 23.5, p('A3'), 70)
    for i, ch in enumerate(['Am', 'G', 'F']):
        tinku(4 + i, ch, 92 + i * 5, drums='full' if i == 2 else '')
        b.riff(4 + i, ch, gal, 90 + i * 7, fifth=i == 1)
    b.mel(4, ['A3:9 C4:3', 'D4:9 B3:3', 'C4:6 F4:6'], ('hoorn', 0, 100, 0), ('koor', 12, 78, 0))
    b.riff(7, 'G', [(k, 2, 0) for k in range(0, 10, 2)], 112, fifth=False)
    b.hits('drum', 7, KICK, [(k, 112) for k in range(0, 10, 2)])
    b.hits('drum', 7, SNARE, [(k, 96 + k * 2) for k in range(0, 12, 2)] + [(11, 116)])
    b.mel(7, ['D5:2 D5:2 D5:2 G5:2 G5:2 B5:2'], ('ira', 0, 108, 0), ('arca', 0, 98, 3))
    # T: hoorn + leadgitaar; strijkers lang; T2: trompet + tweede gitaar in tertsen, zampoña-antwoorden in de gaten
    for b0, full in ((T, False), (T2, True)):
        for i in range(8):
            tinku(b0 + i, TCH[i], hemi=i % 4 == 3)
            b.riff(b0 + i, TCH[i], gal if i % 4 != 3 else [(k, 2, 0) for k in range(0, 12, 2)], fifth=False)
            if full and i >= 4:                              # koor zwelt aan onder de tweede helft
                b.pad('koor', b0 + i, TCH[i], (0,), 57, 72 + i * 3)
        b.hits('drum', b0, CRASH, [(0, 80)], 3)
        if not full:
            b.mel(b0, TH, ('hoorn', 0, 106, 0), ('str', 0, 84, 0))
        else:
            b.mel(b0, TH, ('gtr', 0, 106, 0), ('gtr2', 0, 90, 2))
            for i, t in ((1, 'r:6 E5:1 G5:1 A5:1 C6:3'), (3, 'r:6 C6:1 A5:1 G5:1 E5:3'), (7, 'r:3 E5:1 G5:1 A5:1 C6:3 A5:3')):
                b.sikuri(b0 + i, [t], 100)
    # H: geen melodie: hemiola-riff als hoofdzaak, dan koor + hoorn in lange blokken erboven
    HCH = ['Am', 'Am', 'F', 'G'] * 2
    for i in range(8):
        b.riff(H + i, HCH[i], hem if HCH[i] == 'Am' else [(k, 2, 0) for k in range(0, 12, 2)], 112)
        b.hits('drum', H + i, KICK, [(0, 114), (4, 100), (8, 106)])
        b.hits('drum', H + i, SNARE, [(2, 88), (6, 114), (10, 92)])
        b.hits('bombo', H + i, BOMBO, [(0, 112), (6, 100)], 2)
        b.shake(H + i)
    b.hits('drum', H, CRASH, [(0, 82)], 3)
    b.sikuri(H + 1, ['r:6 A5:1 C6:1 A5:1 G5:1 E5:2'], 106, fourths=True)
    b.sikuri(H + 3, ['B5:2 B5:2 D6:2 B5:2 G5:2 D5:2'], 106, fourths=True)
    b.mel(H + 4, ['A4:6 E5:6', 'D5:3 C5:3 A4:6', 'C5:6 F5:6', 'G5:9 D5:3'], ('koor', 0, 104, 0), ('hoorn', 0, 98, 0), ('tpt', -12, 84, 0))
    # Z: zampoña's dragen de melodie (hoquetus), charango eronder, dan nemen de strijkers over
    ZM = ['A5:6 G5:3 F5:3', 'G5:6 D5:6', 'E5:6 G5:3 A5:3', 'G5:3 E5:3 B4:6', 'A5:6 C6:3 A5:3', 'B5:6 D6:6', 'C6:6 B5:3 A5:3', 'B5:12']
    ZCH = ['F', 'G', 'Am', 'Em', 'F', 'G', 'Am', 'G']
    for i in range(8):
        tinku(Z + i, ZCH[i], 84 + i * 2, drums='' if i < 4 else 'full')
        b.riff(Z + i, ZCH[i], gal, 100, fifth=False) if i >= 4 else b.n('bass', Z + i, 0, 11, place(CHORD[ZCH[i]][0], 28), 98)
        b.pad('koor', Z + i, ZCH[i], (0,), 53, 72 + i * 3)
    b.sikuri(Z, ZM[:4], 106)
    b.mel(Z, ['C5:12', 'B4:12', 'C5:12', 'G4:12'], ('str', 0, 74, 0))
    b.mel(Z + 4, ZM[4:], ('str', 0, 98, 0), ('tpt', -12, 90, 0))
    b.roll(Z + 7, 6)
    # T3: laatste refrein een octaaf hoger: strijkers hoog, twee gitaren in tertsen eronder (geen hoorn: kanalen)
    for i in range(8):
        tinku(T3 + i, TCH[i], hemi=i % 4 == 3)
        b.riff(T3 + i, TCH[i], gal if i % 4 != 3 else [(k, 2, 0) for k in range(0, 12, 2)], fifth=False)
    b.mel(T3, TH, ('str', 12, 100, 0), ('gtr', 0, 108, 0), ('gtr2', 0, 86, 2))
    b.hits('drum', T3, CRASH, [(0, 84)], 3)
    b.sikuri(T3 + 7, ['r:9 E5:1 G5:1 A5:1'], 100)
    b.finish(T, END)


# ======================================================================================================================
def song_c():
    """Zwaar en breed. Intro | A blok-thema | B gitaarsolo in tertsen | C fluiten/charango in F | D riff + koor | A' hoog."""
    b = Band('vs_trio_c', 168, 16, [2, 4, 5, 7, 9, 10, 0])
    a = b.a
    A, B, C, D, A2 = 9, 17, 25, 33, 37
    END = A2 + 8
    acc = [(0, 3), (3, 3), (6, 3), (9, 3), (12, 2), (14, 2)]
    r1 = [(p_, l, o) for (p_, l), o in zip(acc, (0, 0, 3, 0, 5, 3))]
    r2 = [(p_, l, o) for (p_, l), o in zip(acc, (0, 0, 3, 0, -2, -2))]
    flat = [(p_, l, 0) for p_, l in acc]
    TH = ['D5:6 A5:6 G5:4', 'E5:12 C5:4', 'D5:6 F5:6 A5:4', 'G5:12 F5:2 G5:2',
          'A5:6 D6:6 C6:4', 'G5:8 E5:8', 'F5:4 D5:4 E5:4 G5:4', 'A5:16']
    TCH = ['Dm', 'C', 'Bb', 'Gm', 'Dm', 'C', ('Bb', 'C'), 'Dm']

    def heavy(bar, mode='full'):
        if mode == 'full':
            b.hits('drum', bar, KICK, [(k, 110) for k in (0, 3, 6, 9, 14)])
            b.hits('drum', bar, SNARE, [(4, 110), (12, 116)])
        else:
            b.hits('drum', bar, KICK, [(k, 112 if k % 4 == 0 else 92) for k in (0, 2, 3, 6, 8, 10, 11, 14)])
            b.hits('drum', bar, SNARE, [(4, 112), (12, 116)])
        b.hits('bombo', bar, BOMBO, [(0, 116), (6, 92), (9, 92)], 2.5)
        b.shake(bar)

    # intro (12,9 s): één diepe toon, wind, een eenzame roep; koor zwelt; dan de riff steeds voller; stop op de laatste tel
    b.a.cc('chaj', 0, 'prog', 123)
    b.a.cc('chaj', a.t(4, 0), 'prog', 122)
    b.a.parts['chaj'] += [[0, a.t(3, 12), 60, 78]]
    b.n('bass', 0, 0, 62, p('D2'), 84)
    b.sikuri(0, ['r:4 D5:2 F5:2 A5:8', 'G5:4 F5:2 G5:2 D5:8', 'r:4 D5:2 F5:2 A5:4 C6:4', 'D6:14 r:2'], 104)
    for i in range(4):
        b.hits('bombo', i, BOMBO, [(0, 92 + i * 7)] + ([(8, 88 + i * 7)] if i > 1 else []), 4)
        if i > 1:
            b.pad('koor', i, 'Dm', (0, 2), 50, 54 + i * 10)
    b.hits('bombo', 3, BOMBO, [(k, 60 + k * 4) for k in range(10, 16)], 1)
    for i in range(4):
        b.riff(4 + i, 'Dm', r1 if i % 2 == 0 else r2, 92 + i * 6, fifth=i < 2)
        heavy(4 + i) if i > 1 else b.hits('bombo', 4 + i, BOMBO, [(k, 108) for k, _ in acc], 1.5)
    b.mel(6, ['D4:6 F4:6 G4:4', 'A4:12 C5:4'], ('hoorn', 0, 104, 0), ('tpt', 0, 88, 0))
    b.riff(8, 'C', [(0, 3, 0), (3, 3, 0), (6, 6, 0)], 116)
    b.hits('drum', 8, KICK, [0, 3, 6])
    b.hits('drum', 8, SNARE, [(0, 110), (3, 110), (6, 112), (12, 92), (13, 98), (14, 106), (15, 114)])
    b.mel(8, ['E5:3 E5:3 G5:6 r:4'], ('hoorn', 0, 106, 0), ('str', 0, 90, 0))
    # A: het thema als blok (hoorn + trompet, kwart eronder strijkers), charango-tremolo als beweging
    for i in range(8):
        b.riff(A + i, TCH[i], flat, 106, fifth=False)
        heavy(A + i)
        b.ost(A + i, TCH[i], [0, 1, 2, 3, 2, 1], 64, 64, ('char',))
    b.mel(A, TH, ('hoorn', -12, 110, 0), ('tpt', -12, 90, 0), ('str', -12, 80, 3))
    b.hits('drum', A, CRASH, [(0, 82)], 4)
    b.sikuri(A + 3, ['r:8 D6:1 C6:1 A5:2 G5:2 F5:2'], 100)
    b.sikuri(A + 7, ['r:4 D5:1 F5:1 G5:1 A5:1 C6:2 D6:2 C6:2 A5:2'], 104)
    # B: twee gitaren in tertsen, strijkers en koor als vlak
    BM = ['F5:4 G5:4 A5:8', 'G5:4 F5:4 C5:8', 'D5:4 F5:4 G5:4 A5:4', 'C6:8 A5:8', 'Bb5:6 A5:2 G5:4 F5:4', 'E5:4 G5:4 C6:8',
          'D6:6 C6:2 A5:4 F5:4', 'G5:4 F5:4 E5:4 C5:4']
    BCH = ['F', 'C', 'Dm', 'F', 'Gm', 'C', 'Dm', 'C']
    for i in range(8):
        b.riff(B + i, BCH[i], [(k, 1 if k % 4 else 2, 0) for k in (0, 2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 15)], 102, fifth=False)
        heavy(B + i, 'fast')
        b.pad('str', B + i, BCH[i], (0, 1), 57, 74)
    b.mel(B, BM, ('gtr', -12, 108, 0), ('gtr2', -12, 94, 2))
    # C: licht: zampoña's in hoquetus, charango-slag, strijkers antwoorden
    CM = ['A5:8 C6:4 A5:4', 'G5:12 E5:4', 'F5:8 A5:4 D6:4', 'C6:4 Bb5:4 A5:4 F5:4', 'D5:4 F5:4 Bb5:8', 'A5:4 G5:4 E5:4 C5:4',
          'D5:4 E5:4 F5:4 A5:4', 'G5:16']
    CCH = ['F', 'C', 'Dm', 'Bb', 'Bb', 'C', 'Dm', 'C']
    for i in range(8):
        for q in range(4):
            for x, l, v in ((0, 1.6, 96), (2, 0.9, 72), (3, 0.9, 84)):
                b.n('strum', C + i, q * 4 + x, l, place(CHORD[CCH[i]][0], 57), v)
        b.n('bass', C + i, 0, 7, place(CHORD[CCH[i]][0], 28), 100)
        b.n('bass', C + i, 8, 7, place(CHORD[CCH[i]][0] + 7, 28), 92)
        b.hits('bombo', C + i, BOMBO, [(0, 112), (8, 100)], 2.5)
        b.hits('bombo', C + i, ARO, [(3, 66), (6, 78), (11, 66), (14, 78)])
        b.shake(C + i)
        if i >= 4:
            b.pad('koor', C + i, CCH[i], (0,), 57, 66 + i * 4)
            b.hits('drum', C + i, KICK, [(0, 104), (8, 100)])
    b.sikuri(C, CM[:4], 106)
    b.mel(C + 4, CM[4:], ('str', 0, 98, 0), ('hoorn', -12, 88, 0))
    b.roll(C + 7, 8)
    # D: alleen riff, koor in kwinten; fluitroep uit de intro; stop
    for i in range(4):
        b.riff(D + i, 'Dm', (r1, r2, r1)[i] if i < 3 else [(0, 3, 3), (3, 3, 3), (6, 6, 5)], 114)
        if i < 3:
            heavy(D + i)
            b.pad('koor', D + i, ('Dm', 'C', 'Gm')[i], (0, 2), 60, 90 + i * 6)
    b.hits('drum', D, CRASH, [(0, 80)], 4)
    b.sikuri(D + 1, ['r:4 D5:2 F5:2 A5:8'], 108)
    b.hits('drum', D + 3, KICK, [0, 3, 6])
    b.hits('drum', D + 3, SNARE, [(0, 110), (3, 110), (6, 112), (12, 92), (13, 98), (14, 106), (15, 114)])
    # A': octaaf hoger, dubbele drums
    for i in range(8):
        b.riff(A2 + i, TCH[i], flat, 108, fifth=False)
        heavy(A2 + i, 'fast')
    b.mel(A2, TH, ('str', 12, 98, 0), ('hoorn', 0, 106, 0), ('gtr', -12, 100, 0), ('gtr2', -12, 88, 2))
    b.mel(A2 + 4, TH[4:], ('koor', 0, 92, 0))
    b.hits('drum', A2, CRASH, [(0, 84)], 4)
    b.roll(END - 1, 12)
    b.finish(A, END)


# ======================================================================================================================
def song_kern():
    """Kern (633), na docs/concept/muziek/LAGEN_STUDIE.md: geen nummer maar partijen. G-mineur, 160. Elke partij los (8 maten),
    dan samen, dan een deel zonder leidende melodie, dan samen met de melodieën omgewisseld (strijkers hoog, gitaar laag)."""
    global ORDER
    tracks, order = list(TRACKS), ORDER
    tracks[tracks.index(next(t for t in tracks if t[0] == 'koor'))] = ('pauk', 47, 108, 64, 'ds')
    b = Band('vs_trio_kern', 160, 16, [7, 9, 10, 0, 2, 3, 5])
    b.a = Arr('vs_trio_kern', 160, tracks)
    ORDER = ['gtr', 'ira', 'arca', 'bass', 'str', 'pauk', 'hoorn', 'drum', 'gtr2', 'rl', 'char', 'bombo', 'tpt', 'strum', 'rh']
    # melodie 1: traag en breed; melodie 2: huayno-frasering, beweegt vooral waar melodie 1 blijft liggen
    M1 = ['D4:6 G4:6 A4:4', 'Bb4:12 A4:2 G4:2', 'G4:8 Bb4:8', 'C5:6 A4:6 F4:4',
          'Eb5:8 D5:4 C5:4', 'Bb4:12 G4:4', 'A4:6 C5:6 F5:4', 'D5:16']
    M2 = ['r:4 D5:2 F5:1 G5:1 Bb5:2 G5:2 F5:4', 'G5:3 F5:1 D5:2 F5:2 G5:2 Bb5:2 D6:4', 'Bb5:3 G5:1 F5:2 G5:2 Eb5:4 D5:2 Eb5:2',
          'F5:3 G5:1 A5:2 C6:2 A5:4 G5:2 F5:2', 'G5:3 F5:1 Eb5:2 G5:2 C6:4 Bb5:2 G5:2', 'Bb5:3 C6:1 Bb5:2 G5:2 F5:2 G5:2 Bb5:4',
          'A5:3 F5:1 G5:2 A5:2 C6:2 A5:2 F5:2 A5:2', 'D6:4 Bb5:2 A5:2 G5:2 F5:2 D5:2 F5:2']
    BAS = ['G1 D2 F2 G2 D2 F2 Bb1 C2', 'G1 D2 F2 G2 Bb2 A2 F2 D2', 'Eb2 Bb1 Eb2 G2 F2 Eb2 D2 Bb1', 'F1 C2 F2 A2 G2 F2 C2 A1',
           'C2 G1 C2 Eb2 D2 C2 Bb1 G1', 'Eb2 Bb1 Eb2 G2 Bb2 G2 F2 Eb2', 'F1 C2 F2 A2 C3 A2 G2 F2', 'G1 D2 G2 F2 D2 C2 Bb1 A1']
    ROOT = ['G2', 'G2', 'Eb2', 'F2', 'C3', 'Eb2', 'F2', 'G2']

    def bas(b0, lines=BAS):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 114 if k in (0, 3) else 102)

    def slag(b0, n=8, riff=True):
        """Pauken met een vast eigen figuur; gitaarstoten vallen in de gaten van bas en pauken."""
        for i in range(n):
            for pos, nm, v in ((0, 'G2', 118), (3, 'G2', 92), (6, 'D3', 108), (10, 'G2', 96), (12, 'F2', 104), (14, 'D3', 100)):
                b.n('pauk', b0 + i, pos, 1.5, p(nm), v)
            if riff:
                r = p(ROOT[i % 8])
                for pos, ln, off in ((4, 1, 0), (5, 1, 0), (8, 2, 3 if i % 8 in (0, 1, 4) else 0), (13, 1, 0)):
                    b.n('rl', b0 + i, pos, ln * 0.8, r + 12 + off, 108)

    def kit(b0, n=8):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(0, 112), (6, 98), (10, 100)])
            b.hits('drum', b0 + i, SNARE, [(4, 106), (12, 112)])
            b.shake(b0 + i)

    b.mel(0, M1, ('gtr', 0, 88, 0))
    b.sikuri(8, M2, 116)
    bas(16)
    slag(24)
    T, Z, T2 = 32, 40, 48
    b.mel(T, M1, ('gtr', 0, 88, 0))
    b.sikuri(T, M2, 116)
    bas(T); slag(T); kit(T)
    b.hits('drum', T, CRASH, [(0, 80)], 4)
    # Z: niemand leidt: charango in groepjes van drie, bas-riff, pauken, korte zampoña-roepen links/rechts, hoorn van onder
    for i in range(8):
        hi = ['G4 Bb4 D5', 'G4 Bb4 D5', 'F4 A4 C5', 'F4 A4 C5', 'G4 Bb4 Eb5', 'G4 Bb4 Eb5', 'A4 C5 F5', 'A4 C5 F5'][i].split()
        for k in range(16):
            b.n('char', Z + i, k, 0.8, p(hi[k % 3 if k < 12 else [0, 2, 1, 2][k - 12]]), 116 if k in (0, 3, 6, 9, 12) else 92)
        if i % 2 == 1:
            b.n('ira', Z + i, 4, 1.7, p(['D6', 'C6', 'Bb5', 'C6'][i // 2]), 112)
            b.n('arca', Z + i, 6, 1.7, p(['Bb5', 'A5', 'G5', 'A5'][i // 2]), 112)
            b.n('ira', Z + i, 10, 4, p(['G5', 'F5', 'Eb5', 'F5'][i // 2]), 112)
        if i >= 4:
            b.n('hoorn', Z + i, 0, 15, p(['Bb3', 'Eb4', 'F4', 'A4'][i - 4]), 88 + i * 3)
    bas(Z, ['G1 G1 D2 G1 F2 G1 D2 Bb1', 'G1 G1 D2 G1 Bb2 A2 F2 D2', 'F1 F1 C2 F1 Eb2 F1 C2 A1', 'F1 F1 C2 F1 A2 G2 Eb2 C2',
            'Eb2 Bb1 Eb2 G2 Eb2 D2 Bb1 G1', 'Eb2 Bb1 Eb2 G2 Bb2 A2 G2 Eb2', 'F1 C2 F2 C2 A2 F2 C2 A1', 'F1 G1 A1 Bb1 C2 D2 Eb2 F2'])
    slag(Z, riff=False)
    b.roll(Z + 7, 8)
    # T2: omgewisseld: strijkers melodie 1 een octaaf hoger, gitaar melodie 2 een octaaf lager
    b.mel(T2, M1, ('str', 12, 116, 0))
    b.mel(T2, M2, ('gtr', -12, 104, 0))
    bas(T2); slag(T2, riff=False); kit(T2)
    b.hits('drum', T2, CRASH, [(0, 80)], 4)
    b.finish(T, T2 + 8)
    ORDER = order


# ======================================================================================================================
def song_d(heel=False):
    """D (634): compleet nummer uit de kern (22 dec, Jordi: "Het is lastig om echt goed te horen hoe het klinkt als het geen
    geheel is"). E-mineur (kern 3 halve tonen lager, zodat de goedgekeurde intro ongewijzigd past), 160 -> 168 bpm.
    Per deel een andere samenstelling: intro | X riff zonder melodie | T gitaar + zampoña's | N duet hoorn/strijkers,
    Andes-slagwerk | Z niemand leidt | G twin-gitaarriff + trompet | O motief gaat rond | T2 omgewisseld, octaaf hoger."""
    # heel=True (E, 635; Jordi over D: "Het zijn leuke stukken, maar het voelt niet echt als een geheel meer"): dezelfde
    # stukken, maar bas in achtsten + pauken lopen overal door (zoals mus_vs_trainer), de kop van melodie 1 (B-E-F#, 6+6+4)
    # en het ritme van melodie 2 (3-1-2-2) zitten in elk deel, melodie 1 keert terug in G, en elk deel begint met een
    # opmaat van het instrument dat het overneemt terwijl het vorige nog naklinkt.
    global ORDER
    order = ORDER
    naam = 'vs_trio_e' if heel else 'vs_trio_d'
    tracks = [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS]
    b = Band(naam, 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr(naam, 160, tracks)
    ORDER = ['gtr', 'ira', 'arca', 'bass', 'str', 'hoorn', 'pauk', 'drum', 'tpt', 'gtr2', 'rl', 'bombo', 'koor', 'char', 'rh']
    names = 'C C# D D# E F F# G G# A A# B'.split()

    def tr(text, d=-3):
        out = []
        for tok in text.split():
            nm, *ln = tok.split(':')
            if nm != 'r':
                k = p(nm) + d
                nm = names[k % 12] + str(k // 12 - 1)
            out.append(':'.join([nm] + ln))
        return ' '.join(out)

    # ---- intro 0-7: goedgekeurd (fu_themes.trio), noot voor noot; charango-rasgueo en -tokkel delen een spoor ----
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 168)]
    X, T, N, Z, G, O, T2 = 8, 12, 20, 28, 36, 44, 48
    END = T2 + 8

    def bas(b0, lines, ln=1.7):
        for i, t in enumerate(lines):
            toks = t.split()
            st = 16 // len(toks)
            for k, nm in enumerate(toks):
                if nm != '-':
                    n = p(nm)
                    b.n('bass', b0 + i, k * st, ln * st / 2, n if n >= 28 else n + 12, 114 if k in (0, 3) else 102)

    def slag(b0, roots, vel=0):
        """Pauken met een vast eigen figuur; gitaarstoten in de gaten van bas en pauken (roots: None = geen gitaar)."""
        for i, r in enumerate(roots):
            for pos, nm, v in ((0, 'E2', 118), (3, 'E2', 92), (6, 'B2', 108), (10, 'E2', 96), (12, 'D2', 104), (14, 'B2', 100)):
                b.n('pauk', b0 + i, pos, 1.5, p(nm), v + vel)
            if r:
                for pos, ln, off in ((4, 1, 0), (5, 1, 0), (8, 2, 3 if r in ('E2', 'A2') else 0), (13, 1, 0)):
                    b.n('rl', b0 + i, pos, ln * 0.8, p(r) + 12 + off, 108)

    def kit(b0, n, drive=False):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(0, 112), (6, 98), (10, 100)] + ([(3, 92), (8, 100), (14, 94)] if drive else []))
            b.hits('drum', b0 + i, SNARE, [(4, 106), (12, 112)])
            b.shake(b0 + i)

    M1 = [tr(x) for x in ('D4:6 G4:6 A4:4', 'Bb4:12 A4:2 G4:2', 'G4:8 Bb4:8', 'C5:6 A4:6 F4:4',
                          'Eb5:8 D5:4 C5:4', 'Bb4:12 G4:4', 'A4:6 C5:6 F5:4', 'D5:16')]
    M2 = [tr(x) for x in ('r:4 D5:2 F5:1 G5:1 Bb5:2 G5:2 F5:4', 'G5:3 F5:1 D5:2 F5:2 G5:2 Bb5:2 D6:4',
                          'Bb5:3 G5:1 F5:2 G5:2 Eb5:4 D5:2 Eb5:2', 'F5:3 G5:1 A5:2 C6:2 A5:4 G5:2 F5:2',
                          'G5:3 F5:1 Eb5:2 G5:2 C6:4 Bb5:2 G5:2', 'Bb5:3 C6:1 Bb5:2 G5:2 F5:2 G5:2 Bb5:4',
                          'A5:3 F5:1 G5:2 A5:2 C6:2 A5:2 F5:2 A5:2', 'D6:4 Bb5:2 A5:2 G5:2 F5:2 D5:2 F5:2')]
    BAS = [tr(x) for x in ('G1 D2 F2 G2 D2 F2 Bb1 C2', 'G1 D2 F2 G2 Bb2 A2 F2 D2', 'Eb2 Bb1 Eb2 G2 F2 Eb2 D2 Bb1',
                           'F1 C2 F2 A2 G2 F2 C2 A1', 'C2 G1 C2 Eb2 D2 C2 Bb1 G1', 'Eb2 Bb1 Eb2 G2 Bb2 G2 F2 Eb2',
                           'F1 C2 F2 A2 C3 A2 G2 F2', 'G1 D2 G2 F2 D2 C2 Bb1 A1')]
    ROOT = ['E2', 'E2', 'C2', 'D2', 'A2', 'C2', 'D2', 'E2']

    # X: bas, pauken en gitaarstoten alleen; in maat 3-4 een korte roep
    bas(X, BAS[:2] * 2)
    slag(X, ['E2'] * 4)
    kit(X + 2, 2)
    b.sikuri(X + 3, ['r:4 E5:2 G5:2 A5:2 B5:2 D6:4'], 110, fourths=True)
    # T: melodie 1 op gitaar, melodie 2 op zampoña's, even sterk
    b.mel(T, M1, ('gtr', 0, 90, 0))
    b.sikuri(T, M2, 116)
    bas(T, BAS)
    slag(T, ROOT)
    kit(T, 8)
    b.hits('drum', T, CRASH, [(0, 80)], 4)
    # N: duet, geen gitaren en geen drumstel: hoorn en strijkers met elk een eigen melodie, charango, bombo; bas in kwarten
    N1 = ['E4:4 G4:4 C5:8', 'B4:4 A4:4 F#4:8', 'F#4:6 B4:6 D5:4', 'E5:8 B4:8', 'C5:4 B4:4 G4:8', 'A4:6 D5:6 F#5:4', 'D5:12 B4:4',
          'A4:12 r:4']
    N2 = ['r:8 E5:2 D5:2 E5:2 G5:2', 'F#5:6 E5:2 D5:2 E5:2 F#5:4', 'D5:4 B4:4 F#5:2 E5:2 B4:4', 'G5:6 F#5:2 E5:2 G5:2 B5:4',
          'E5:4 G5:4 C6:2 B5:2 G5:4', 'F#5:4 A5:2 F#5:2 D5:4 A5:4', 'B5:6 A5:2 G5:4 D5:4', 'F#5:4 E5:2 D5:2 A5:8']
    NB = ['C2 G2 E2 G1', 'D2 A1 F#2 A2', 'B1 F#2 D2 F#1', 'E2 B1 G2 E2', 'C2 E2 G2 E2', 'D2 F#2 A2 F#2', 'G1 B1 D2 G2', 'D2 A2 F#2 D2']
    if heel:
        N1 = ['G4:6 C5:6 D5:4', 'D5:8 A4:4 F#4:4', 'F#4:6 B4:6 D5:4', 'E5:12 B4:4', 'G4:6 C5:6 E5:4', 'D5:6 F#5:6 E5:4', 'D5:12 B4:4',
              'A4:6 D5:6 E5:4']
        N2 = ['E5:4 E5:2 G5:1 A5:1 G5:2 E5:2 G5:4', 'F#5:3 G5:1 A5:2 F#5:2 D5:2 E5:2 D5:4', 'D5:4 D5:2 F#5:1 G5:1 F#5:2 D5:2 F#5:4',
              'G5:3 A5:1 B5:2 A5:2 G5:2 F#5:2 G5:4', 'E5:4 E5:2 G5:1 A5:1 C6:2 B5:2 G5:4', 'A5:3 B5:1 A5:2 F#5:2 D5:2 F#5:2 A5:4',
              'B5:3 A5:1 G5:2 A5:2 B5:2 G5:2 D5:4', 'F#5:3 E5:1 F#5:2 A5:2 B5:2 A5:2 F#5:4']
        NB = ['C2 G1 C2 E2 D2 C2 B1 G1', 'D2 A1 D2 F#2 E2 D2 A1 F#1', 'B1 F#1 B1 D2 F#2 D2 B1 A1', 'E1 B1 D2 E2 B1 D2 G1 A1',
              'C2 G1 C2 E2 G2 E2 D2 C2', 'D2 A1 D2 F#2 A2 F#2 E2 D2', 'G1 D2 G2 F#2 D2 B1 A1 G1', 'D2 A1 D2 F#2 A2 F#2 E2 D2']
        slag(N, [None] * 8, vel=-14)
        for i in range(8):
            b.hits('drum', N + i, KICK, [(0, 100), (6, 84), (10, 88)])
        b.mel(T + 7, ['r:8 B4:2 D5:2 E5:4'], ('str', 0, 100, 0))     # opmaat strijkers; gitaar klinkt na
        b.n('gtr', N, 0, 14, p('G4'), 66)
        b.sikuri(N + 7, ['r:8 A4:2 D5:2 E5:4'], 104)                 # opmaat zampoña's naar Z
    b.mel(N, N1, ('hoorn', 0, 108, 0))
    b.mel(N, N2, ('str', 0, 112, 0))
    bas(N, NB, 1.7 if heel else 1.8)
    NCH = ['C', 'D', 'Bm', 'Em', 'C', 'D', 'G', 'D']
    CHORD.setdefault('Bm', (11, (11, 2, 6)))
    for i in range(8):
        b.ost(N + i, NCH[i], [0, None, 1, 2, None, 1, 2, None], 57, 84, ('char',), acc=(0, 3))
        b.hits('bombo', N + i, BOMBO, [(0, 116), (6, 84), (8, 104)], 2.5)
        b.hits('bombo', N + i, ARO, [(3, 72), (11, 72), (14, 80)])
        b.shake(N + i)
    # Z: niemand leidt: charango in groepjes van drie, bas, pauken, korte zampoña-roepen, hoorn van onder
    for i in range(8):
        hi = tr(['G4 Bb4 D5', 'G4 Bb4 D5', 'F4 A4 C5', 'F4 A4 C5', 'G4 Bb4 Eb5', 'G4 Bb4 Eb5', 'A4 C5 F5', 'A4 C5 F5'][i]).split()
        for k in range(16):
            b.n('char', Z + i, k, 0.8, p(hi[k % 3 if k < 12 else [0, 2, 1, 2][k - 12]]), 116 if k in (0, 3, 6, 9, 12) else 92)
        if i % 2 == 1:
            roep = [('B4', 'E5', 'F#5'), ('A4', 'D5', 'E5'), ('G4', 'C5', 'D5'), ('A4', 'D5', 'F#5')][i // 2] if heel else \
                (['B5', 'A5', 'G5', 'A5'][i // 2], ['G5', 'F#5', 'E5', 'F#5'][i // 2], ['E5', 'D5', 'C5', 'D5'][i // 2])
            b.n('ira', Z + i, 4, 1.7 if not heel else 2.7, p(roep[0]), 112)
            b.n('arca', Z + i, 6 if not heel else 7, 1.7 if not heel else 2.7, p(roep[1]), 112)
            b.n('ira', Z + i, 10, 4, p(roep[2]), 112)
        if i >= 4:
            b.n('hoorn', Z + i, 0, 15, p(['G3', 'C4', 'D4', 'F#4'][i - 4]), 88 + i * 3)
    bas(Z, [tr(x) for x in ('G1 G1 D2 G1 F2 G1 D2 Bb1', 'G1 G1 D2 G1 Bb2 A2 F2 D2', 'F1 F1 C2 F1 Eb2 F1 C2 A1', 'F1 F1 C2 F1 A2 G2 Eb2 C2',
                            'Eb2 Bb1 Eb2 G2 Eb2 D2 Bb1 G1', 'Eb2 Bb1 Eb2 G2 Bb2 A2 G2 Eb2', 'F1 C2 F2 C2 A2 F2 C2 A1',
                            'F1 G1 A1 Bb1 C2 D2 Eb2 F2')])
    slag(Z, [None] * 8)
    b.roll(Z + 7, 8)
    if heel:
        for i in range(8):
            b.hits('drum', Z + i, KICK, [(0, 104), (6, 90), (10, 94)])
            if i >= 4:
                b.hits('drum', Z + i, SNARE, [(4, 88 + i * 3)] + ([(12, 88 + i * 3)] if i < 7 else []))
            b.shake(Z + i)
        b.mel(Z, ['F#5:14 r:2', 'E5:12 r:4'], ('str', -12, 76, 0))     # de strijkers van N klinken door
        b.mel(Z + 7, ['r:8 D4:2 E4:2 F#4:2 A4:2'], ('gtr', 0, 88, 0))  # opmaat gitaar naar G
    # G: de gitaren zelf zijn de riff (twee stemmen in tertsen), de trompet zingt er lang overheen; bas springt in octaven
    GR = ['E4:2 E4:1 G4:1 A4:2 G4:2 B4:4 A4:2 G4:2', 'E4:2 E4:1 G4:1 A4:2 B4:2 D5:4 B4:4',
          'C4:2 C4:1 E4:1 F#4:2 E4:2 G4:4 F#4:2 E4:2', 'D4:2 D4:1 F#4:1 A4:2 F#4:2 D5:4 A4:4']
    GR += GR[:2] + ['C5:2 C5:1 B4:1 A4:2 G4:2 A4:4 B4:2 C5:2', 'D5:2 D5:1 C5:1 B4:2 A4:2 F#4:4 D4:4']
    GT = ['E5:12 D5:4', 'B4:16', 'E5:8 G5:8', 'F#5:12 E5:2 D5:2', 'E5:12 D5:4', 'G5:8 B5:8', 'A5:6 F#5:6 E5:4', 'F#5:8 A5:8']
    GB = ['E1 - E2 E1 - E1 D2 E2', 'E1 - E2 E1 - G1 A1 B1', 'C2 - C2 G1 - C2 B1 G1', 'D2 - D2 A1 - D2 E2 F#2',
          'E1 - E2 E1 - E1 D2 E2', 'E1 - E2 E1 - G1 A1 B1', 'A1 - A2 A1 - G1 A1 B1', 'D2 - D2 A1 - A1 B1 C2']
    if heel:                                                 # melodie 1 keert terug op de trompet, op dezelfde akkoorden en bas
        GR = GR[:4] + ['A3:2 A3:1 C4:1 E4:2 C4:2 A4:4 G4:2 E4:2', 'C4:2 C4:1 E4:1 G4:2 E4:2 C5:4 B4:2 G4:2',
                       'D4:2 D4:1 F#4:1 A4:2 F#4:2 D5:4 A4:4', 'E4:2 E4:1 G4:1 B4:2 G4:2 D5:4 B4:2 G4:2']
        GT, GB = M1, BAS
        slag(G, [None] * 8, vel=-10)
    b.mel(G, GR, ('gtr', 0, 92, 0), ('gtr2', 0, 88, 2))
    b.mel(G, GT, ('tpt', 0, 116, 0))
    bas(G, GB)
    kit(G, 8, drive=True)
    b.hits('drum', G, CRASH, [(0, 80)], 4)
    # O: de kop van melodie 1 gaat rond (hoorn, zampoña's, trompet, allen), pauken; stop vóór het laatste refrein
    b.mel(O, ['B3:6 E4:6 F#4:4'], ('hoorn', 0, 112, 0))
    b.sikuri(O + 1, ['B4:6 E5:6 G5:4'], 114, fourths=True)
    b.mel(O + 2, ['D5:6 G5:6 A5:4'], ('tpt', 0, 114, 0), ('hoorn', -12, 104, 0))
    b.mel(O + 3, ['B5:3 B5:3 A5:6 r:4'], ('str', 0, 114, 0), ('tpt', -12, 106, 0), ('gtr', -12, 92, 0))
    slag(O, [None] * 3)
    bas(O, ['E1 B1 D2 E2 B1 D2 G1 A1', 'E1 B1 D2 E2 G2 F#2 D2 B1', 'G1 D2 G2 F#2 D2 B1 A1 G1'] if heel else ['E1 - - - E1 - G1 A1', 'E1 - - - E1 - G1 B1', 'G1 - - - G1 - A1 B1'])
    for i in range(3):
        b.pad('koor', O + i, ('Em', 'Em', 'G')[i], (0, 2), 52, 78 + i * 10)
    b.n('bass', O + 3, 0, 2.5, p('G1'), 116); b.n('bass', O + 3, 3, 2.5, p('G1'), 112); b.n('bass', O + 3, 6, 5, p('D2'), 116)
    if heel:
        kit(O, 3)
    b.hits('drum', O + 3, KICK, [0, 3, 6])
    b.hits('drum', O + 3, SNARE, [(0, 110), (3, 110), (6, 112), (12, 92), (13, 98), (14, 106), (15, 114)])
    # T2: laatste refrein: strijkers melodie 1 een octaaf hoger, gitaar melodie 2 een octaaf lager, hoorn een derde lijn
    H3 = ['r:8 G4:4 F#4:4', 'E4:8 D4:4 B3:4', 'C4:4 E4:4 G4:8', 'F#4:8 A4:8', 'E4:4 A4:4 C5:8', 'G4:4 E4:4 C4:8', 'D4:8 A4:4 F#4:4', 'G4:8 B4:8']
    b.mel(T2, M1, ('str', 12, 120, 0))
    b.mel(T2, M2, ('gtr', -12, 98, 0))
    b.mel(T2, H3, ('hoorn', 0, 92, 0))
    bas(T2, BAS)
    slag(T2, [None] * 8)
    kit(T2, 8, drive=True)
    b.hits('drum', T2, CRASH, [(0, 84)], 4)
    b.roll(END - 1, 12)
    b.finish(X, END)
    ORDER = order


# ======================================================================================================================
def song_f():
    """F (636), na de intro helemaal opnieuw. Jordi over E (22 dec): "Aan het einde van de intro komt er dus een stuk
    elektrische gitaar maar die kapt gelijk af naar alleen een baslijn. Dat is een beetje een drop teasen die uitblijft.
    Schrap alles na de intro en begin opnieuw". Het gitaarloopje (LOOPJE) uit maat 7 landt nu direct in het volle
    gitaarrefrein, en is daarna de aanloop naar elk refrein. E-mineur, 172 bpm:
    A refrein gitaar | A2 herhaling met eigen zampoña-melodie | B zampoña's + strijkers, gitaar antwoordt |
    C lage gitaarriff, pauken, koper | O loopje klimt, stop | R refrein octaaf hoger | terug naar A."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_f', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_f', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'hoorn', 'rl', 'gtr2', 'tpt', 'pauk', 'bombo', 'rh', 'koor', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, O, R = 8, 16, 24, 32, 40, 44
    END = R + 8

    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    HOOK = ['E5:3 E5:3 D5:2 B4:4 A4:2 B4:2', 'G4:3 A4:3 B4:2 E4:8', 'E5:3 E5:3 D5:2 G5:4 F#5:2 E5:2', 'D5:3 E5:3 F#5:2 D5:4 A4:4',
            'E5:3 E5:3 D5:2 B4:4 A4:2 B4:2', 'G4:3 A4:3 B4:2 D5:8', 'C5:3 B4:3 A4:2 C5:4 E5:4', 'D5:8 ' + LOOPJE]
    HOOK2 = ['B4:3 B4:3 A4:2 G4:4 E4:2 G4:2', 'E4:3 E4:3 G4:2 B3:8', 'C5:3 C5:3 A4:2 E5:4 D5:2 C5:2', 'A4:3 A4:3 D5:2 A4:4 F#4:4',
             'B4:3 B4:3 A4:2 G4:4 E4:2 G4:2', 'D4:3 D4:3 G4:2 B4:8', 'A4:3 G4:3 E4:2 A4:4 C5:4', 'A4:8 r:8']
    HCH = ['E2', 'E2', 'C2', 'D2', 'E2', 'G2', 'A2', 'D2']
    HBAS = ['E1 E1 B1 E1 G1 E1 A1 B1', 'E1 E1 B1 D2 E2 D2 B1 G1', 'C2 C2 G1 C2 E2 C2 B1 G1', 'D2 D2 A1 D2 F#2 D2 A1 F#1',
            'E1 E1 B1 E1 G1 E1 A1 B1', 'G1 G1 D2 G1 B1 D2 G2 D2', 'A1 A1 E2 A1 C2 E2 A2 E2', 'D2 D2 A1 D2 F#2 E2 D2 B1']
    HOORN = ['B3:12 D4:4', 'E4:16', 'G4:12 E4:4', 'F#4:16', 'B3:12 D4:4', 'G4:16', 'E4:8 A4:8', 'A4:8 r:8']
    FLUIT = ['B5:8 G5:8', 'E5:4 r:4 E5:2 G5:2 A5:2 B5:2', 'C6:8 G5:8', 'A5:4 r:4 F#5:2 A5:2 B5:2 D6:2', 'E6:8 B5:8',
             'D6:4 r:4 B5:2 A5:2 G5:2 D5:2', 'E5:6 A5:6 C6:4', 'D6:8 A5:8']

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=108, kwint=True):
        """Powerchords op 3+3+2, tweede helft open: de motor onder het hele nummer."""
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                b.n('rl', b0 + i, pos, ln, p(r) + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, p(r) + 7, vel - 12)

    def kit(b0, n, snel=False):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    def refrein(b0, hoog=False):
        b.mel(b0, HOOK, ('gtr', 12 if hoog else 0, 108, 0))
        b.mel(b0, HOOK if hoog else HOOK2, ('gtr2', 0, 98, 0))
        bas(b0, HBAS)
        kracht(b0, HCH, kwint=b0 == A)
        kit(b0, 8, snel=hoog)
        b.hits('drum', b0, CRASH, [(0, 96)], 4)
        if b0 == A:
            b.hits('pauk', b0, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)

    # A: de drop
    refrein(A)
    b.mel(A, HOORN, ('hoorn', 0, 92, 0))
    b.sikuri(A + 1, ['r:8 E5:2 G5:2 A5:2 B5:2'], 108)
    b.sikuri(A + 5, ['r:8 B5:2 A5:2 G5:2 D5:2'], 108)
    # A2: zelfde refrein, de zampoña's zingen er hun eigen melodie boven
    refrein(A2)
    b.sikuri(A2, FLUIT, 118)
    b.mel(A2, HOORN, ('hoorn', 0, 84, 0))
    # B: zampoña's en strijkers elk een melodie; de gitaren houden 3+3+2 vast en antwoorden met het loopje
    b.sikuri(B, ['E5:3 G5:3 E5:2 C5:4 D5:4', 'F#5:3 A5:3 F#5:2 D5:8', 'G5:3 B5:3 A5:2 G5:4 F#5:4', 'E5:16',
                 'E5:3 G5:3 A5:2 G5:4 E5:4', 'F#5:3 A5:3 B5:2 A5:8', 'C6:3 B5:3 A5:2 E5:4 A5:4', 'F#5:16'], 118)
    b.mel(B, ['G4:8 E4:8', 'A4:12 B4:4', 'B4:8 D5:8', 'B4:12 A4:4', 'G4:8 C5:8', 'D5:12 E5:4', 'E5:8 C5:8', 'D5:12 B4:4'],
          ('str', 0, 108, 0))
    b.mel(B + 3, ['r:8 ' + LOOPJE], ('gtr', 0, 104, 0))
    b.mel(B + 7, ['r:8 B4:1 D5:1 E5:1 F#5:1 A5:1 F#5:1 E5:1 D5:1'], ('gtr', 0, 106, 0))
    kracht(B, ['C2', 'D2', 'E2', 'E2', 'C2', 'D2', 'A2', 'B2'], 96, kwint=False)
    bas(B, ['C2 C2 G1 C2 E2 C2 G1 B1', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'E1 E1 B1 E1 G1 B1 E2 B1', 'E1 E1 B1 E1 D2 B1 A1 G1',
            'C2 C2 G1 C2 E2 C2 G1 B1', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'A1 A1 E2 A1 C2 E2 A2 E2', 'B1 B1 F#1 B1 D2 F#2 D2 B1'])
    kit(B, 8)
    for i, ch in enumerate(('C', 'D', 'Em', 'Em', 'C', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 84, ('char',), acc=(0, 3))
    # C: gitaren laag en samen (kop van het refrein als riff), pauken; koper zingt lang
    b.mel(C, ['E4:3 E4:3 D4:2 E4:2 G4:2 A4:2 G4:2', 'E4:3 E4:3 D4:2 B3:4 D4:4', 'C4:3 C4:3 B3:2 C4:2 E4:2 G4:2 E4:2',
              'D4:3 D4:3 C4:2 D4:4 F#4:4'] * 2, ('gtr', 0, 108, 0))
    b.mel(C, ['B3:3 B3:3 A3:2 B3:2 D4:2 E4:2 D4:2', 'B3:3 B3:3 A3:2 G3:4 A3:4', 'G3:3 G3:3 E3:2 G3:2 C4:2 E4:2 C4:2',
              'A3:3 A3:3 G3:2 A3:4 D4:4'] * 2, ('gtr2', 0, 96, 0))
    KOP = ['B4:12 A4:2 G4:2', 'A4:4 B4:4 D5:8', 'C5:12 B4:2 A4:2', 'A4:4 B4:4 F#4:8']
    KOP2 = ['E5:12 D5:2 B4:2', 'D5:4 E5:4 G5:8', 'E5:12 D5:2 C5:2', 'D5:4 E5:4 F#5:8']
    b.mel(C, KOP, ('hoorn', 0, 112, 0))
    b.mel(C + 4, KOP2, ('tpt', 0, 114, 0), ('hoorn', -12, 100, 0))
    b.sikuri(C + 5, ['r:8 B5:2 A5:2 G5:2 A5:2'], 108)
    bas(C, ['E1 E1 E2 E1 E1 G1 A1 B1', 'E1 E1 E2 E1 G1 E1 D2 B1', 'C2 C2 G1 C2 C2 B1 G1 B1', 'D2 D2 A1 D2 D2 C2 A1 F#1'] * 2)
    for i in range(8):
        for pos, nm, v in ((0, 'E2', 120), (3, 'E2', 100), (6, 'B2', 110), (10, 'E2', 100), (12, 'D2', 106), (14, 'B2', 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 8)
    # O: het loopje klimt, gitaar en zampoña's om en om; dan stop en precies de aanloop uit de intro
    b.mel(O, ['E5:1 C5:1 B4:1 G4:1 E4:1 G4:1 B4:1 C5:1 E5:8', 'F#5:1 D5:1 C5:1 A4:1 F#4:1 A4:1 C5:1 D5:1 F#5:8',
              'G5:1 E5:1 D5:1 B4:1 G4:1 B4:1 D5:1 E5:1 G5:8', 'A5:6 r:2 ' + LOOPJE], ('gtr', 0, 108, 0))
    b.sikuri(O, ['r:8 G5:2 E5:2 G5:2 C6:2', 'r:8 A5:2 F#5:2 A5:2 D6:2', 'r:8 B5:2 G5:2 B5:2 E6:2'], 116)
    b.mel(O, ['G4:16', 'A4:16', 'B4:16', 'D5:6 r:10'], ('str', 0, 104, 0), ('hoorn', -12, 96, 0))
    kracht(O, ['C2', 'D2', 'E2'], 104)
    bas(O, ['C2 C2 C2 C2 C2 C2 B1 C2', 'D2 D2 D2 D2 D2 D2 C2 D2', 'E2 E2 E2 E2 E2 E2 F#2 G2'])
    kit(O, 3)
    b.n('bass', O + 3, 0, 5.5, p('D2'), 118); b.n('rl', O + 3, 0, 5.5, p('D3'), 112); b.n('rh', O + 3, 0, 5.5, p('A2'), 100)
    b.hits('drum', O + 3, KICK, [(0, 118)]); b.hits('drum', O + 3, CRASH, [(0, 90)], 4)
    b.roll(O + 3, 8, 70)
    # R: refrein, gitaar een octaaf hoger, met de zampoña-melodie op de strijkers en de hoorn eronder
    refrein(R, hoog=True)
    b.mel(R, FLUIT, ('str', 0, 112, 0))
    b.mel(R, HOORN, ('hoorn', 0, 100, 0))
    b.roll(END - 1, 8, 70)
    b.finish(A, END)
    ORDER = order


# ======================================================================================================================
CHORD.setdefault('Bm', (11, (11, 2, 6)))


def song_g():
    """G (637). Jordi (22 dec): "De melodie in de eerste 4 seconden. Die mag het worden, maar dan gespeeld door elektrische
    gitaar, meer instrumenten etc. En we bouwen het nummer op zoals we afgesproken hebben, dus rijker, niet 1 instrument
    die alles bepaalt". Hoofdthema = de zampoña-roep van de intro (F.TR_CALL): E G A B A G | E ; D E G A G E | E.
    E-mineur, 172 bpm: A roep op gitaren (kwarten, zoals de sikuri) + eigen strijkersmelodie | A2 roep terug bij de
    zampoña's, gitaar speelt een eigen riff | B hoorn/strijkers met het ritme van de roep, gitaar antwoordt |
    C canon: gitaar, zampoña's, koper zetten de roep na elkaar in; stop + loopje | R roep op gitaar, octaaf hoger."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_g', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_g', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'gtr2', 'hoorn', 'tpt', 'pauk', 'rl', 'rh', 'koor', 'bombo', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, R = 8, 16, 24, 32, 40
    END = R + 8
    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    # maat 0-3 = de roep zelf; 4-7 = de roep verder omhoog, eindigend op dezelfde E
    ROEP = F.TR_CALL + ['E5:4 G5:2 A5:2 B5:4 D6:2 B5:2', 'A5:12 r:4', 'G5:4 A5:2 B5:2 D6:4 B5:2 A5:2', 'E5:8 r:8']
    ONDER = ['B4:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'C5:12 r:4', 'A4:4 B4:2 D5:2 F#5:4 D5:2 B4:2', 'B4:12 r:4',
             'B4:4 D5:2 E5:2 G5:4 B5:2 G5:2', 'F#5:12 r:4', 'D5:4 F#5:2 G5:2 B5:4 G5:2 F#5:2', 'C5:8 r:8']
    CHS = ['E2', 'C2', 'D2', 'E2', 'E2', 'D2', 'G2', ('C2', 'D2')]
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'E1 E1 B1 E2 D2 B1 A1 G1',
           'E1 E1 B1 E1 G1 E1 B1 E2', 'D2 D2 A1 D2 F#2 E2 D2 A1', 'G1 G1 D2 G1 B1 D2 G2 D2', 'C2 C2 G1 C2 D2 D2 A1 D2']
    TEGEN = ['B5:12 A5:4', 'G5:4 E5:2 G5:2 C6:4 B5:2 A5:2', 'F#5:12 G5:4', 'G5:4 F#5:2 E5:2 B5:4 A5:2 G5:2',
             'B5:8 G5:8', 'F#5:4 E5:2 F#5:2 A5:4 B5:2 C6:2', 'D6:8 B5:8', 'G5:4 E5:4 F#5:4 A5:4']

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=106, kwint=False):
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                x = p(r if isinstance(r, str) else r[pos // 8])
                b.n('rl', b0 + i, pos, ln, x + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, x + 7, vel - 12)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de roep op twee gitaren, een octaaf lager dan de zampoña's; de strijkers hebben hun eigen melodie
    b.mel(A, ROEP, ('gtr', -12, 110, 0))
    b.mel(A, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A, TEGEN, ('str', 0, 112, 0))
    b.sikuri(A + 3, ['r:8 E5:2 G5:2 A5:2 B5:2'], 108)
    bas(A, BAS)
    kracht(A, CHS)
    kit(A, 8)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.hits('pauk', A, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)
    # A2: de zampoña's nemen hun roep terug (in kwarten, zoals de intro); de gitaar heeft een eigen riff, hoorn lange tonen
    for part, lines, v in (('ira', ROEP, 118), ('arca', ONDER, 108)):
        b.mel(A2, lines, (part, 0, v, 0))
    b.mel(A2, ['E4:3 E4:3 D4:2 E4:2 G4:2 E4:2 D4:2', 'C4:3 C4:3 E4:2 G4:4 E4:2 D4:2', 'D4:3 D4:3 F#4:2 A4:4 F#4:2 E4:2',
               'E4:3 E4:3 G4:2 B4:4 A4:2 G4:2', 'E4:3 E4:3 D4:2 E4:2 G4:2 E4:2 D4:2', 'D4:3 D4:3 F#4:2 A4:2 F#4:2 D4:2 F#4:2',
               'G4:3 G4:3 B4:2 D5:4 B4:2 A4:2', 'C5:4 B4:2 A4:2 ' + LOOPJE], ('gtr', 0, 100, 0))
    b.mel(A2, ['G4:16', 'E4:8 G4:8', 'F#4:16', 'G4:8 E4:8', 'G4:8 B4:8', 'A4:16', 'B4:16', 'G4:8 F#4:8'], ('hoorn', 0, 96, 0))
    bas(A2, BAS)
    kracht(A2, CHS, 96)
    kit(A2, 8)
    # B: hoorn (ritme van de roep) en strijkers samen; de gitaar antwoordt als de hoorn aanhoudt
    b.mel(B, ['G4:4 A4:2 B4:2 C5:4 B4:2 A4:2', 'F#4:12 r:4', 'F#4:4 A4:2 B4:2 D5:4 B4:2 A4:2', 'G4:12 r:4',
              'E4:4 G4:2 A4:2 C5:4 D5:2 E5:2', 'D5:12 r:4', 'D5:4 E5:2 D5:2 B4:4 D5:2 B4:2', 'A4:16'], ('hoorn', 0, 114, 0))
    b.mel(B, ['E5:8 G5:8', 'A5:4 F#5:4 D5:4 E5:4', 'F#5:8 D5:8', 'E5:8 G5:4 B5:4', 'C6:8 G5:8', 'A5:4 B5:4 A5:4 F#5:4',
              'G5:8 B5:8', 'A5:8 D6:8'], ('str', 0, 110, 0))
    for i, t in ((1, 'r:4 F#4:2 A4:2 D5:4 A4:2 F#4:2'), (3, 'r:4 E4:2 G4:2 B4:4 A4:2 G4:2'),
                 (5, 'r:4 A4:2 D5:2 F#5:4 E5:2 D5:2'), (7, 'r:8 D4:2 F#4:2 A4:2 D5:2')):
        b.mel(B + i, [t], ('gtr', 0, 106, 0))
    for i, ch in enumerate(('C', 'D', 'Bm', 'Em', 'C', 'D', 'G', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(B, ['C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'B1 B1 F#1 B1 D2 F#2 D2 B1', 'E1 E1 B1 E1 G1 B1 E2 D2',
            'C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'G1 G1 D2 G1 B1 D2 G2 D2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    kracht(B, ['C2', 'D2', 'B1', 'E2', 'C2', 'D2', 'G2', 'D2'], 88)
    kit(B, 8)
    # C: canon op de roep: gitaar, halve maat later de zampoña's, een maat later het koper; pauken en bas eronder
    b.mel(C, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:12 r:4', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:12 r:4',
              'E4:4 G4:2 A4:2 C5:4 A4:2 G4:2', 'E4:8 G4:8', 'F#4:4 A4:2 B4:2 D5:4 B4:2 A4:2', 'D5:6 r:2 ' + LOOPJE],
          ('gtr', 0, 108, 0))
    b.sikuri(C, ['r:8 E5:4 G5:2 A5:2', 'B5:4 A5:2 G5:2 E5:8', 'r:8 D5:4 E5:2 G5:2', 'A5:4 G5:2 E5:2 E5:8', 'r:8 E5:4 G5:2 A5:2',
                 'C6:4 A5:2 G5:2 E5:8', 'r:8 F#5:4 A5:2 B5:2', 'D6:6 r:10'], 118)
    b.mel(C + 1, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:16', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:16',
                  'E4:4 G4:2 A4:2 C5:4 A4:2 G4:2', 'F#4:16', 'A4:6 r:10'], ('hoorn', 0, 112, 0))
    b.mel(C + 3, ['D5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'E5:16', 'E5:4 G5:2 A5:2 C6:4 A5:2 G5:2', 'F#5:16', 'F#5:6 r:10'],
          ('tpt', 0, 104, 0))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2', 'E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2',
            'C2 C2 G1 C2 C2 E2 C2 G1', 'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 D2 F#2 D2 A1'])
    for i, (g, k) in enumerate((('E2', 'B2'),) * 4 + (('C2', 'G2'),) * 2 + (('D2', 'A2'),)):
        for pos, nm, v in ((0, g, 120), (3, g, 100), (6, k, 110), (10, g, 100), (12, g, 106), (14, k, 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 7, bombo=False)
    b.n('bass', C + 7, 0, 5.5, p('D2'), 118); b.n('rl', C + 7, 0, 5.5, p('D3'), 112)
    b.hits('drum', C + 7, KICK, [(0, 118)]); b.hits('drum', C + 7, CRASH, [(0, 90)], 4)
    b.roll(C + 7, 8, 70)
    # R: de roep op de gitaren in het oorspronkelijke register (octaaf hoger dan A); hoorn + strijkers de tegenmelodie
    b.mel(R, ROEP, ('gtr', 0, 112, 0))
    b.mel(R, ONDER, ('gtr2', 0, 100, 0))
    b.mel(R + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(R, TEGEN, ('hoorn', -12, 112, 0), ('str', -12, 104, 0))
    for i in (1, 3, 5):                                      # zampoña's in de lange tonen
        b.sikuri(R + i, [{1: 'r:4 E5:2 G5:2 C6:4 G5:4', 3: 'r:4 E5:2 G5:2 B5:4 G5:4', 5: 'r:4 F#5:2 A5:2 D6:4 A5:4'}[i]], 114)
    bas(R, BAS)
    kracht(R, CHS)
    kit(R, 8, snel=True)
    b.hits('drum', R, CRASH, [(0, 96)], 4)
    b.roll(END - 1, 8, 70)
    b.finish(A, END)
    ORDER = order


CHORD.setdefault('Eb', (3, (3, 7, 10)))
CHORD.setdefault('Cm', (0, (0, 3, 7)))


def song_h():
    """H (638) = G met spannender harmonie. Jordi over G (22 dec): "Beter. Alleen nu is de akkoordprogressie te veilig. De
    eerste lijn klopt, maar de rest is daarna net teveel hetzelfde voor de 3 lijnen erna (of noem je dat maten)".
    Lijn = 2 maten. Lijn 1 (de roep, Em C) ongewijzigd; lijn 2 Am F (klimt), lijn 3 Dm Bb (daalt, verst van huis),
    lijn 4 C D (hoogste noot, terug). B in G-mineur (Gm Eb Bb F | Cm Eb F D); C: canon die per lijn hoger klimt
    (Em F G Am D). Opbouw, bezetting en intro als G."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_h', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_h', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'gtr2', 'hoorn', 'tpt', 'pauk', 'rl', 'rh', 'koor', 'bombo', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, R = 8, 16, 24, 32, 40
    END = R + 8
    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    ROEP = F.TR_CALL[:2] + ['A5:6 B5:2 C6:4 B5:2 A5:2', 'F5:6 A5:2 C6:8', 'D6:6 C6:2 A5:4 F5:4', 'D5:4 F5:4 Bb5:8',
                            'C6:3 B5:3 C6:2 E6:4 D6:4', 'D6:8 r:8']
    ONDER = ['B4:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'C5:12 r:4', 'E5:6 G5:2 A5:4 G5:2 E5:2', 'C5:6 F5:2 A5:8',
             'A5:8 F5:4 D5:4', 'Bb4:4 D5:4 F5:8', 'G5:3 G5:3 G5:2 C6:4 B5:4', 'A5:8 r:8']
    CHS = ['E2', 'C2', 'A2', 'F2', 'D2', 'Bb1', 'C2', 'D2']
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'A1 A1 E2 A1 C2 A1 E2 G2', 'F1 F1 C2 F1 A1 C2 F2 C2',
           'D2 D2 A1 D2 F2 D2 A1 C2', 'Bb1 Bb1 F1 Bb1 D2 F2 D2 Bb1', 'C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 E2 D2 B1']
    TEGEN = ['B5:12 A5:4', 'G5:4 E5:2 G5:2 C6:4 B5:2 A5:2', 'E5:8 A5:8', 'C6:4 A5:4 F5:2 G5:2 A5:4', 'F5:8 A5:8',
             'F5:2 G5:2 A5:2 Bb5:2 D6:4 C6:2 Bb5:2', 'E5:8 G5:8', 'F#5:4 A5:4 C6:4 B5:4']

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=106, kwint=False):
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                x = p(r if isinstance(r, str) else r[pos // 8])
                b.n('rl', b0 + i, pos, ln, x + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, x + 7, vel - 12)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de roep op twee gitaren, een octaaf lager dan de zampoña's; de strijkers hebben hun eigen melodie
    b.mel(A, ROEP, ('gtr', -12, 110, 0))
    b.mel(A, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A, TEGEN, ('str', 0, 112, 0))
    b.sikuri(A + 3, ['r:8 F5:2 A5:2 C6:2 D6:2'], 108)
    bas(A, BAS)
    kracht(A, CHS)
    kit(A, 8)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.hits('pauk', A, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)
    # A2: de zampoña's nemen hun roep terug (in kwarten, zoals de intro); de gitaar heeft een eigen riff, hoorn lange tonen
    for part, lines, v in (('ira', ROEP, 118), ('arca', ONDER, 108)):
        b.mel(A2, lines, (part, 0, v, 0))
    b.mel(A2, ['E4:3 E4:3 D4:2 E4:2 G4:2 E4:2 D4:2', 'C4:3 C4:3 E4:2 G4:4 E4:2 D4:2', 'A4:3 A4:3 G4:2 E4:4 C4:2 D4:2',
               'F4:3 F4:3 A4:2 C5:4 A4:2 G4:2', 'D4:3 D4:3 F4:2 A4:4 F4:2 E4:2', 'Bb3:3 Bb3:3 D4:2 F4:4 D4:2 C4:2',
               'C4:3 C4:3 E4:2 G4:4 C5:2 B4:2', 'D5:4 C5:2 A4:2 ' + LOOPJE], ('gtr', 0, 100, 0))
    b.mel(A2, ['G4:16', 'E4:8 G4:8', 'E4:16', 'F4:16', 'F4:8 A4:8', 'F4:16', 'G4:16', 'F#4:16'], ('hoorn', 0, 96, 0))
    bas(A2, BAS)
    kracht(A2, CHS, 96)
    kit(A2, 8)
    # B: hoorn (ritme van de roep) en strijkers samen; de gitaar antwoordt als de hoorn aanhoudt
    b.mel(B, ['G4:4 Bb4:2 C5:2 D5:4 C5:2 Bb4:2', 'G4:12 r:4', 'F4:6 Bb4:6 D5:4', 'C5:12 r:4', 'Eb5:6 D5:2 C5:4 G4:4',
              'Bb4:8 G4:8', 'A4:6 C5:6 F5:4', 'D5:4 A4:4 F#4:8'], ('hoorn', 0, 114, 0))
    b.mel(B, ['D5:8 G5:8', 'Bb5:4 G5:4 Eb5:4 F5:4', 'D5:8 F5:8', 'A5:4 G5:4 F5:4 A5:4', 'C6:8 G5:8', 'G5:4 Bb5:4 Eb6:8',
              'C6:8 A5:8', 'A5:8 D6:8'], ('str', 0, 110, 0))
    for i, t in ((1, 'r:4 G4:2 Bb4:2 Eb5:4 D5:2 Bb4:2'), (3, 'r:4 F4:2 A4:2 C5:4 A4:2 G4:2'),
                 (5, 'r:4 Eb4:2 G4:2 Bb4:4 C5:2 D5:2'), (7, 'r:8 D4:2 F#4:2 A4:2 D5:2')):
        b.mel(B + i, [t], ('gtr', 0, 106, 0))
    for i, ch in enumerate(('Gm', 'Eb', 'Bb', 'F', 'Cm', 'Eb', 'F', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(B, ['G1 G1 D2 G1 Bb1 D2 G2 F2', 'Eb2 Eb2 Bb1 Eb2 G2 Eb2 Bb1 G1', 'Bb1 Bb1 F1 Bb1 D2 Bb1 F2 D2', 'F1 F1 C2 F1 A1 C2 F2 Eb2',
            'C2 C2 G1 C2 Eb2 C2 G1 Bb1', 'Eb2 Eb2 Bb1 Eb2 G2 Eb2 Bb1 G1', 'F1 F1 C2 F1 A1 C2 F2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    kracht(B, ['G2', 'Eb2', 'Bb1', 'F2', 'C2', 'Eb2', 'F2', 'D2'], 88)
    kit(B, 8)
    # C: canon op de roep: gitaar, halve maat later de zampoña's, een maat later het koper; pauken en bas eronder
    b.mel(C, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:12 r:4', 'F4:4 A4:2 C5:2 D5:4 C5:2 A4:2', 'F4:12 r:4',
              'G4:4 B4:2 D5:2 E5:4 D5:2 B4:2', 'G4:12 r:4', 'A4:4 C5:2 D5:2 E5:4 D5:2 C5:2', 'D5:6 r:2 ' + LOOPJE],
          ('gtr', 0, 108, 0))
    b.sikuri(C, ['r:8 E5:4 G5:2 A5:2', 'B5:4 A5:2 G5:2 E5:8', 'r:8 F5:4 A5:2 C6:2', 'D6:4 C6:2 A5:2 F5:8', 'r:8 G5:4 B5:2 D6:2',
                 'E6:4 D6:2 B5:2 G5:8', 'r:8 A5:4 C6:2 D6:2', 'D6:6 r:10'], 118)
    b.mel(C + 1, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'C4:16', 'F4:4 A4:2 C5:2 D5:4 C5:2 A4:2', 'D4:16',
                  'G4:4 B4:2 D5:2 E5:4 D5:2 B4:2', 'E4:16', 'A4:6 r:10'], ('hoorn', 0, 112, 0))
    b.mel(C + 3, ['C5:16', 'B4:16', 'D5:16', 'E5:8 C5:8', 'F#5:6 r:10'], ('tpt', 0, 104, 0))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2', 'F1 F1 F2 F1 F1 C2 F2 C2', 'F1 F1 F2 F1 A1 C2 D2 F2',
            'G1 G1 G2 G1 G1 D2 G2 D2', 'G1 G1 G2 G1 B1 D2 E2 G2', 'A1 A1 A2 A1 C2 E2 A2 C2'])
    for i, (g, k) in enumerate((('E2', 'B2'),) * 2 + (('F2', 'C2'),) * 2 + (('G2', 'D2'),) * 2 + (('A2', 'E2'),)):
        for pos, nm, v in ((0, g, 120), (3, g, 100), (6, k, 110), (10, g, 100), (12, g, 106), (14, k, 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 7, bombo=False)
    b.n('bass', C + 7, 0, 5.5, p('D2'), 118); b.n('rl', C + 7, 0, 5.5, p('D3'), 112)
    b.hits('drum', C + 7, KICK, [(0, 118)]); b.hits('drum', C + 7, CRASH, [(0, 90)], 4)
    b.roll(C + 7, 8, 70)
    # R: de roep op de gitaren in het oorspronkelijke register (octaaf hoger dan A); hoorn + strijkers de tegenmelodie
    b.mel(R, ROEP, ('gtr', 0, 112, 0))
    b.mel(R, ONDER, ('gtr2', 0, 100, 0))
    b.mel(R + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(R, TEGEN, ('hoorn', -12, 112, 0), ('str', -12, 104, 0))
    for i in (1, 3, 5):                                      # zampoña's in de lange tonen
        b.sikuri(R + i, [{1: 'r:4 E5:2 G5:2 C6:4 G5:4', 3: 'r:4 F5:2 A5:2 C6:4 A5:4', 5: 'r:4 F5:2 Bb5:2 D6:4 Bb5:4'}[i]], 114)
    bas(R, BAS)
    kracht(R, CHS)
    kit(R, 8, snel=True)
    b.hits('drum', R, CRASH, [(0, 96)], 4)
    b.roll(END - 1, 8, 70)
    b.finish(A, END)
    ORDER = order


def song_i():
    """I (639) = G met logische harmonie. Jordi over H (22 dec): "1e lijn is telkens goed en dan gaat het een onlogische
    kant op. Instrumentatie is wel prima, dus het is nu de akkoorden. Het is te willekeurig". Alles in E-mineur; elke
    stap trekt naar de volgende (kwintval): Em C | Am D | G C | Am Bm-D | (Em). Lijn 2 daalt als antwoord op lijn 1,
    lijn 3 is de piek, lijn 4 pakt het ritme van de roep terug. B: C D Bm Em | Am Bm C D (klimt naar C). C als G."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_i', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_i', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'gtr2', 'hoorn', 'tpt', 'pauk', 'rl', 'rh', 'koor', 'bombo', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, R = 8, 16, 24, 32, 40
    END = R + 8
    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    ROEP = F.TR_CALL[:2] + ['C6:6 B5:2 A5:4 G5:2 E5:2', 'F#5:8 A5:8', 'G5:3 A5:3 B5:2 D6:6 B5:2', 'C6:6 B5:2 G5:8',
                            'A5:4 G5:2 A5:2 C6:4 B5:2 A5:2', 'B5:8 r:8']
    ONDER = ['B4:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'C5:12 r:4', 'A5:6 G5:2 E5:4 E5:2 C5:2', 'D5:8 F#5:8',
             'D5:3 D5:3 G5:2 B5:6 G5:2', 'G5:6 G5:2 E5:8', 'E5:4 E5:2 E5:2 A5:4 G5:2 E5:2', 'F#5:8 r:8']
    CHS = ['E2', 'C2', 'A1', 'D2', 'G2', 'C2', 'A1', ('B1', 'D2')]
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'A1 A1 E2 A1 C2 B1 A1 C2', 'D2 D2 A1 D2 F#2 D2 A1 F#1',
           'G1 G1 D2 G1 B1 D2 G2 B1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'A1 A1 E2 A1 C2 A1 G1 A1', 'B1 B1 F#1 B1 D2 D2 A1 D2']
    TEGEN = ['B5:12 A5:4', 'G5:4 E5:2 G5:2 C6:4 B5:2 A5:2', 'E5:4 A5:4 C6:8', 'D6:8 B5:4 A5:4',
             'B5:8 G5:8', 'E5:4 G5:4 C6:4 D6:4', 'E6:8 C6:8', 'D6:8 A5:4 F#5:4']

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=106, kwint=False):
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                x = p(r if isinstance(r, str) else r[pos // 8])
                b.n('rl', b0 + i, pos, ln, x + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, x + 7, vel - 12)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de roep op twee gitaren, een octaaf lager dan de zampoña's; de strijkers hebben hun eigen melodie
    b.mel(A, ROEP, ('gtr', -12, 110, 0))
    b.mel(A, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A, TEGEN, ('str', 0, 112, 0))
    b.sikuri(A + 3, ['r:8 F#5:2 A5:2 B5:2 D6:2'], 108)
    bas(A, BAS)
    kracht(A, CHS)
    kit(A, 8)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.hits('pauk', A, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)
    # A2: de zampoña's nemen hun roep terug (in kwarten, zoals de intro); de gitaar heeft een eigen riff, hoorn lange tonen
    for part, lines, v in (('ira', ROEP, 118), ('arca', ONDER, 108)):
        b.mel(A2, lines, (part, 0, v, 0))
    b.mel(A2, ['E4:3 E4:3 D4:2 E4:2 G4:2 E4:2 D4:2', 'C4:3 C4:3 E4:2 G4:4 E4:2 D4:2', 'A4:3 A4:3 G4:2 E4:4 C4:2 D4:2',
               'D4:3 D4:3 F#4:2 A4:4 F#4:2 A4:2', 'G4:3 G4:3 B4:2 D5:4 B4:2 A4:2', 'C4:3 C4:3 E4:2 G4:4 E4:2 G4:2',
               'A4:3 A4:3 C5:2 E5:4 C5:2 A4:2', 'B4:4 A4:2 F#4:2 ' + LOOPJE], ('gtr', 0, 100, 0))
    b.mel(A2, ['G4:16', 'E4:8 G4:8', 'A4:16', 'F#4:16', 'B4:16', 'G4:16', 'A4:8 C5:8', 'B4:8 A4:8'], ('hoorn', 0, 96, 0))
    bas(A2, BAS)
    kracht(A2, CHS, 96)
    kit(A2, 8)
    # B: hoorn (ritme van de roep) en strijkers samen; de gitaar antwoordt als de hoorn aanhoudt
    b.mel(B, ['G4:4 A4:2 B4:2 C5:4 B4:2 A4:2', 'F#4:12 r:4', 'F#4:4 A4:2 B4:2 D5:4 B4:2 A4:2', 'G4:12 r:4',
              'C5:4 D5:2 E5:2 E5:4 D5:2 C5:2', 'D5:12 r:4', 'E5:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'D5:8 A4:8'], ('hoorn', 0, 114, 0))
    b.mel(B, ['E5:8 G5:8', 'A5:4 F#5:4 D5:4 E5:4', 'F#5:8 D5:8', 'E5:8 G5:4 B5:4', 'A5:8 C6:8', 'B5:4 D6:4 B5:4 F#5:4',
              'G5:8 C6:8', 'A5:8 D6:8'], ('str', 0, 110, 0))
    for i, t in ((1, 'r:4 F#4:2 A4:2 D5:4 A4:2 F#4:2'), (3, 'r:4 E4:2 G4:2 B4:4 A4:2 G4:2'),
                 (5, 'r:4 B4:2 D5:2 F#5:4 D5:2 B4:2'), (7, 'r:8 D4:2 F#4:2 A4:2 D5:2')):
        b.mel(B + i, [t], ('gtr', 0, 106, 0))
    for i, ch in enumerate(('C', 'D', 'Bm', 'Em', 'Am', 'Bm', 'C', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(B, ['C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'B1 B1 F#1 B1 D2 F#2 D2 B1', 'E1 E1 B1 E1 G1 B1 E2 D2',
            'A1 A1 E2 A1 C2 E2 A1 A1', 'B1 B1 F#1 B1 D2 F#2 D2 B1', 'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    kracht(B, ['C2', 'D2', 'B1', 'E2', 'A1', 'B1', 'C2', 'D2'], 88)
    kit(B, 8)
    # C: canon op de roep: gitaar, halve maat later de zampoña's, een maat later het koper; pauken en bas eronder
    b.mel(C, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:12 r:4', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:12 r:4',
              'E4:4 G4:2 A4:2 C5:4 A4:2 G4:2', 'E4:8 G4:8', 'F#4:4 A4:2 B4:2 D5:4 B4:2 A4:2', 'D5:6 r:2 ' + LOOPJE],
          ('gtr', 0, 108, 0))
    b.sikuri(C, ['r:8 E5:4 G5:2 A5:2', 'B5:4 A5:2 G5:2 E5:8', 'r:8 D5:4 E5:2 G5:2', 'A5:4 G5:2 E5:2 E5:8', 'r:8 E5:4 G5:2 A5:2',
                 'C6:4 A5:2 G5:2 E5:8', 'r:8 F#5:4 A5:2 B5:2', 'D6:6 r:10'], 118)
    b.mel(C + 1, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:16', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:16',
                  'E4:4 G4:2 A4:2 C5:4 A4:2 G4:2', 'F#4:16', 'A4:6 r:10'], ('hoorn', 0, 112, 0))
    b.mel(C + 3, ['D5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'E5:16', 'E5:4 G5:2 A5:2 C6:4 A5:2 G5:2', 'F#5:16', 'F#5:6 r:10'],
          ('tpt', 0, 104, 0))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2', 'E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2',
            'C2 C2 G1 C2 C2 E2 C2 G1', 'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 D2 F#2 D2 A1'])
    for i, (g, k) in enumerate((('E2', 'B2'),) * 4 + (('C2', 'G2'),) * 2 + (('D2', 'A2'),)):
        for pos, nm, v in ((0, g, 120), (3, g, 100), (6, k, 110), (10, g, 100), (12, g, 106), (14, k, 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 7, bombo=False)
    b.n('bass', C + 7, 0, 5.5, p('D2'), 118); b.n('rl', C + 7, 0, 5.5, p('D3'), 112)
    b.hits('drum', C + 7, KICK, [(0, 118)]); b.hits('drum', C + 7, CRASH, [(0, 90)], 4)
    b.roll(C + 7, 8, 70)
    # R: de roep op de gitaren in het oorspronkelijke register (octaaf hoger dan A); hoorn + strijkers de tegenmelodie
    b.mel(R, ROEP, ('gtr', 0, 112, 0))
    b.mel(R, ONDER, ('gtr2', 0, 100, 0))
    b.mel(R + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(R, TEGEN, ('hoorn', -12, 112, 0), ('str', -12, 104, 0))
    for i in (1, 3, 5):                                      # zampoña's in de lange tonen
        b.sikuri(R + i, [{1: 'r:4 E5:2 G5:2 C6:4 G5:4', 3: 'r:4 F#5:2 A5:2 D6:4 A5:4', 5: 'r:4 E5:2 G5:2 C6:4 G5:4'}[i]], 114)
    bas(R, BAS)
    kracht(R, CHS)
    kit(R, 8, snel=True)
    b.hits('drum', R, CRASH, [(0, 96)], 4)
    b.roll(END - 1, 8, 70)
    b.finish(A, END)
    ORDER = order


def song_j():
    """J (640) = I met een andere vorm. Jordi over I (22 dec): "Betere melodie maar is nu weer gek dat het continu van
    instrumenten switcht maar niet van melodie, dat moet misschien wat minder. Dus twee keer dat doen en naar de andere
    fase van het nummer en terugkeren oid, wat doen andwre nummers?" (vorm_studie.py). Het thema is altijd de gitaar:
    A A2 (twee keer) | B hoorn/strijkers, C zampoña's met een eigen melodie | R R2 (twee keer, octaaf hoger) | lus naar B."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_j', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_j', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'gtr2', 'hoorn', 'tpt', 'pauk', 'rl', 'rh', 'koor', 'bombo', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, R, R2 = 8, 16, 24, 32, 40, 48
    END = R2 + 8
    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    ROEP = F.TR_CALL[:2] + ['C6:6 B5:2 A5:4 G5:2 E5:2', 'F#5:8 A5:8', 'G5:3 A5:3 B5:2 D6:6 B5:2', 'C6:6 B5:2 G5:8',
                            'A5:4 G5:2 A5:2 C6:4 B5:2 A5:2', 'B5:8 r:8']
    ONDER = ['B4:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'C5:12 r:4', 'A5:6 G5:2 E5:4 E5:2 C5:2', 'D5:8 F#5:8',
             'D5:3 D5:3 G5:2 B5:6 G5:2', 'G5:6 G5:2 E5:8', 'E5:4 E5:2 E5:2 A5:4 G5:2 E5:2', 'F#5:8 r:8']
    CHS = ['E2', 'C2', 'A1', 'D2', 'G2', 'C2', 'A1', ('B1', 'D2')]
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'A1 A1 E2 A1 C2 B1 A1 C2', 'D2 D2 A1 D2 F#2 D2 A1 F#1',
           'G1 G1 D2 G1 B1 D2 G2 B1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'A1 A1 E2 A1 C2 A1 G1 A1', 'B1 B1 F#1 B1 D2 D2 A1 D2']
    TEGEN = ['B5:12 A5:4', 'G5:4 E5:2 G5:2 C6:4 B5:2 A5:2', 'E5:4 A5:4 C6:8', 'D6:8 B5:4 A5:4',
             'B5:8 G5:8', 'E5:4 G5:4 C6:4 D6:4', 'E6:8 C6:8', 'D6:8 A5:4 F#5:4']

    VUL = {1: 'r:4 E5:2 G5:2 C6:4 G5:4', 3: 'r:4 F#5:2 A5:2 D6:4 A5:4', 5: 'r:4 E5:2 G5:2 C6:4 G5:4'}

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=106, kwint=False):
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                x = p(r if isinstance(r, str) else r[pos // 8])
                b.n('rl', b0 + i, pos, ln, x + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, x + 7, vel - 12)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de roep op twee gitaren, een octaaf lager dan de zampoña's; de strijkers hebben hun eigen melodie
    b.mel(A, ROEP, ('gtr', -12, 110, 0))
    b.mel(A, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A, TEGEN, ('str', 0, 112, 0))
    b.sikuri(A + 3, ['r:8 F#5:2 A5:2 B5:2 D6:2'], 108)
    bas(A, BAS)
    kracht(A, CHS)
    kit(A, 8)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.hits('pauk', A, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)
    # A2: zelfde melodie op dezelfde gitaren; nieuw zijn de hoorn (lange tonen) en de zampoña's in de lange tonen
    b.mel(A2, ROEP, ('gtr', -12, 112, 0))
    b.mel(A2, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A2 + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A2, TEGEN, ('str', 0, 106, 0))
    b.mel(A2, ['G4:16', 'E4:8 G4:8', 'A4:16', 'F#4:16', 'B4:16', 'G4:16', 'A4:8 C5:8', 'B4:8 A4:8'], ('hoorn', 0, 96, 0))
    for i, t in VUL.items():
        b.sikuri(A2 + i, [t], 110)
    bas(A2, BAS)
    kracht(A2, CHS, 96)
    kit(A2, 8)
    # B: hoorn (eigen, brede melodie, niet het ritme van de roep) en strijkers samen; de gitaar antwoordt als de hoorn aanhoudt
    b.mel(B, ['E4:6 G4:2 C5:8', 'D5:6 C5:2 A4:4 r:4', 'D5:6 B4:2 F#4:8', 'G4:6 A4:2 B4:4 r:4',
              'E5:6 D5:2 C5:8', 'D5:6 F#5:2 D5:4 r:4', 'G5:6 E5:2 C5:8', 'D5:8 A4:8'], ('hoorn', 0, 114, 0))
    b.mel(B, ['E5:8 G5:8', 'A5:4 F#5:4 D5:4 E5:4', 'F#5:8 D5:8', 'E5:8 G5:4 B5:4', 'A5:8 C6:8', 'B5:4 D6:4 B5:4 F#5:4',
              'G5:8 C6:8', 'A5:8 D6:8'], ('str', 0, 110, 0))
    for i, t in ((1, 'r:4 F#4:2 A4:2 D5:4 A4:2 F#4:2'), (3, 'r:4 E4:2 G4:2 B4:4 A4:2 G4:2'),
                 (5, 'r:4 B4:2 D5:2 F#5:4 D5:2 B4:2'), (7, 'r:8 D4:2 F#4:2 A4:2 D5:2')):
        b.mel(B + i, [t], ('gtr', 0, 106, 0))
    for i, ch in enumerate(('C', 'D', 'Bm', 'Em', 'Am', 'Bm', 'C', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(B, ['C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'B1 B1 F#1 B1 D2 F#2 D2 B1', 'E1 E1 B1 E1 G1 B1 E2 D2',
            'A1 A1 E2 A1 C2 E2 A1 A1', 'B1 B1 F#1 B1 D2 F#2 D2 B1', 'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    kracht(B, ['C2', 'D2', 'B1', 'E2', 'A1', 'B1', 'C2', 'D2'], 88)
    kit(B, 8)
    # C: de zampoña's met een eigen, gesyncopeerde melodie; gitaar een vast riff eronder, koper bouwt op naar de stop
    b.sikuri(C, ['r:2 B5:2 B5:2 D6:2 B5:4 A5:4', 'G5:6 A5:2 B5:8', 'r:2 D6:2 D6:2 B5:2 D6:4 B5:4', 'A5:6 F#5:2 A5:8',
                 'r:2 C6:2 C6:2 E6:2 C6:4 B5:4', 'G5:6 A5:2 C6:8', 'B5:3 B5:3 D6:2 B5:4 F#5:4', 'A5:6 r:10'], 118)
    b.mel(C, ['%s:2 %s:1 %s:1 %s:2 %s:2 %s:2 %s:2 %s:2 %s:2' % (x, x, x, y, x, z, y, w, x) for x, y, z, w in (
        ('E4', 'G4', 'B4', 'F#4'), ('E4', 'G4', 'B4', 'F#4'), ('G4', 'B4', 'D5', 'A4'), ('D4', 'F#4', 'A4', 'E4'),
        ('A4', 'C5', 'E5', 'B4'), ('C4', 'E4', 'G4', 'D4'), ('B3', 'D4', 'F#4', 'A3'))] + ['D4:6 r:2 ' + LOOPJE],
          ('gtr', 0, 100, 0))
    b.mel(C, ['G4:16', 'B4:16', 'B4:16', 'A4:16', 'E4:8 A4:8', 'G4:16', 'F#4:8 B4:8', 'A4:6 r:10'], ('hoorn', 0, 104, 0))
    b.mel(C + 4, ['E5:16', 'E5:16', 'D5:8 F#5:8', 'F#5:6 r:10'], ('tpt', 0, 102, 0))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'E1 E1 E2 E1 G1 A1 B1 D2', 'G1 G1 G2 G1 B1 D2 G2 D2', 'D2 D2 A1 D2 F#2 D2 A1 G1',
            'A1 A1 A2 A1 C2 E2 A2 E2', 'C2 C2 G1 C2 E2 G2 E2 C2', 'B1 B1 F#1 B1 D2 F#2 B1 A1'])
    for i, (g, k) in enumerate((('E2', 'B2'), ('E2', 'B2'), ('G2', 'D2'), ('D2', 'A2'), ('A2', 'E2'), ('C2', 'G2'), ('B2', 'F#2'))):
        for pos, nm, v in ((0, g, 120), (3, g, 100), (6, k, 110), (10, g, 100), (12, g, 106), (14, k, 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 7, bombo=False)
    b.n('bass', C + 7, 0, 5.5, p('D2'), 118); b.n('rl', C + 7, 0, 5.5, p('D3'), 112)
    b.hits('drum', C + 7, KICK, [(0, 118)]); b.hits('drum', C + 7, CRASH, [(0, 90)], 4)
    b.roll(C + 7, 8, 70)
    # R, R2: het thema weer twee keer op de gitaren, nu een octaaf hoger; R2 met de zampoña's erbij
    for x in (R, R2):
        b.mel(x, ROEP, ('gtr', 0, 112, 0))
        b.mel(x, ONDER, ('gtr2', 0, 100, 0))
        b.mel(x + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
        b.mel(x, TEGEN, ('hoorn', -12, 112, 0), ('str', -12, 104, 0))
        bas(x, BAS)
        kracht(x, CHS)
        kit(x, 8, snel=True)
        b.hits('drum', x, CRASH, [(0, 96)], 4)
    for i, t in VUL.items():
        b.sikuri(R2 + i, [t], 114)
    b.roll(END - 1, 8, 70)
    b.finish(B, END)
    ORDER = order


def song_k():
    """K (641) = J, heldhaftiger en lager. Jordi over J (22 dec): "Let op hoge tonen later in het nummer, daarnaast vind
    ik de akkoordprogressie nog net wat te melancholisch voor zon episch cool uitziend goden trio denk ik." Em is het
    enige mineurakkoord: thema Em C | G D | C D | G C-D (VI-VII-i terug naar huis); B C D G Em | C G C D; C Em D C D | Em G C D.
    Na de intro niets boven B5; het laatste thema blijft in het register van A, de kracht komt uit de bezetting."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_k', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_k', 160, [('pauk', 47, 108, 64, 'ds') if t[0] == 'strum' else t for t in TRACKS])
    ORDER = ['gtr', 'drum', 'bass', 'ira', 'arca', 'str', 'gtr2', 'hoorn', 'tpt', 'pauk', 'rl', 'rh', 'koor', 'bombo', 'char']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    a.cc('char', 0, 'prog', 26)
    a.cc('char', end, 'prog', 25)
    a.cc('chaj', 0, 'prog', 123)
    a.cc('chaj', a.t(4, 0), 'prog', 122)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, R, R2 = 8, 16, 24, 32, 40, 48
    END = R2 + 8
    LOOPJE = 'D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1'
    ROEP = F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8', 'G5:3 A5:3 B5:2 C6:6 B5:2', 'D6:6 B5:2 A5:8',
                            'B5:4 A5:2 G5:2 B5:4 A5:2 G5:2', 'E5:4 G5:4 r:8']
    ONDER = ['B4:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'C5:12 r:4', 'G5:6 D5:2 D5:4 D5:2 G5:2', 'D5:8 F#5:8',
             'E5:3 E5:3 G5:2 G5:6 G5:2', 'F#5:6 F#5:2 F#5:8', 'G5:4 D5:2 D5:2 G5:4 D5:2 D5:2', 'C5:4 E5:4 r:8']
    CHS = ['E2', 'C2', 'G2', 'D2', 'C2', 'D2', 'G2', ('C2', 'D2')]
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'G1 G1 D2 G1 B1 D2 G2 D2', 'D2 D2 A1 D2 F#2 D2 A1 B1',
           'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2', 'G1 G1 D2 G1 B1 D2 G2 B1', 'C2 C2 G1 C2 D2 D2 A1 D2']
    TEGEN = ['B5:12 A5:4', 'G5:4 E5:2 G5:2 G5:4 A5:2 G5:2', 'D5:4 G5:4 B5:8', 'A5:8 F#5:4 A5:4',
             'G5:8 E5:8', 'D5:4 F#5:4 A5:4 F#5:4', 'D5:8 G5:8', 'G5:4 E5:4 F#5:4 A5:4']

    VUL = {1: 'r:4 C5:2 E5:2 G5:4 E5:4', 3: 'r:4 D5:2 F#5:2 A5:4 F#5:4', 5: 'r:4 D5:2 F#5:2 A5:4 F#5:4'}

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def kracht(b0, roots, vel=106, kwint=False):
        for i, r in enumerate(roots):
            for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 3.6), (12, 1.7), (14, 1.7)):
                x = p(r if isinstance(r, str) else r[pos // 8])
                b.n('rl', b0 + i, pos, ln, x + 12, vel if pos in (0, 8) else vel - 8)
                if kwint:
                    b.n('rh', b0 + i, pos, ln, x + 7, vel - 12)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de roep op twee gitaren, een octaaf lager dan de zampoña's; de strijkers hebben hun eigen melodie
    b.mel(A, ROEP, ('gtr', -12, 110, 0))
    b.mel(A, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A, TEGEN, ('str', 0, 112, 0))
    b.sikuri(A + 3, ['r:8 D5:2 F#5:2 A5:2 B5:2'], 108)
    bas(A, BAS)
    kracht(A, CHS)
    kit(A, 8)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.hits('pauk', A, p('E2'), [(0, 120), (3, 104), (6, 112)], 2)
    # A2: zelfde melodie op dezelfde gitaren; nieuw zijn de hoorn (lange tonen) en de zampoña's in de lange tonen
    b.mel(A2, ROEP, ('gtr', -12, 112, 0))
    b.mel(A2, ONDER, ('gtr2', -12, 100, 0))
    b.mel(A2 + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
    b.mel(A2, TEGEN, ('str', 0, 106, 0))
    b.mel(A2, ['G4:16', 'E4:8 G4:8', 'B4:16', 'A4:16', 'G4:16', 'F#4:8 A4:8', 'B4:16', 'G4:8 A4:8'], ('hoorn', 0, 96, 0))
    for i, t in VUL.items():
        b.sikuri(A2 + i, [t], 110)
    bas(A2, BAS)
    kracht(A2, CHS, 96)
    kit(A2, 8)
    # B: hoorn (eigen, brede melodie, niet het ritme van de roep) en strijkers samen; de gitaar antwoordt als de hoorn aanhoudt
    b.mel(B, ['E4:6 G4:2 C5:8', 'D5:6 C5:2 A4:4 r:4', 'D5:6 B4:2 G4:8', 'G4:6 A4:2 B4:4 r:4',
              'E5:6 D5:2 C5:8', 'D5:6 B4:2 D5:4 r:4', 'C5:6 D5:2 E5:8', 'D5:8 A4:8'], ('hoorn', 0, 114, 0))
    b.mel(B, ['E5:8 G5:8', 'A5:4 F#5:4 D5:4 E5:4', 'B5:8 G5:8', 'E5:8 G5:4 B5:4', 'G5:8 E5:8', 'B5:4 G5:4 D5:4 G5:4',
              'E5:8 G5:8', 'A5:8 F#5:8'], ('str', 0, 110, 0))
    for i, t in ((1, 'r:4 F#4:2 A4:2 D5:4 A4:2 F#4:2'), (3, 'r:4 E4:2 G4:2 B4:4 A4:2 G4:2'),
                 (5, 'r:4 B4:2 D5:2 G5:4 D5:2 B4:2'), (7, 'r:8 D4:2 F#4:2 A4:2 D5:2')):
        b.mel(B + i, [t], ('gtr', 0, 106, 0))
    for i, ch in enumerate(('C', 'D', 'G', 'Em', 'C', 'G', 'C', 'D')):
        b.ost(B + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(B, ['C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'G1 G1 D2 G1 B1 D2 G2 F#2', 'E1 E1 B1 E1 G1 B1 E2 D2',
            'C2 C2 G1 C2 E2 D2 C2 B1', 'G1 G1 D2 G1 B1 D2 G2 B1', 'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    kracht(B, ['C2', 'D2', 'G2', 'E2', 'C2', 'G2', 'C2', 'D2'], 88)
    kit(B, 8)
    # C: de zampoña's met een eigen, gesyncopeerde melodie; gitaar een vast riff eronder, koper bouwt op naar de stop
    b.sikuri(C, ['r:2 G5:2 G5:2 B5:2 G5:4 E5:4', 'A5:6 F#5:2 D5:8', 'r:2 E5:2 E5:2 G5:2 E5:4 G5:4', 'F#5:6 G5:2 A5:8',
                 'r:2 B5:2 B5:2 A5:2 B5:4 G5:4', 'B5:6 A5:2 G5:8', 'G5:3 A5:3 B5:2 G5:4 E5:4', 'A5:6 r:10'], 118)
    b.mel(C, ['%s:2 %s:1 %s:1 %s:2 %s:2 %s:2 %s:2 %s:2 %s:2' % (x, x, x, y, x, z, y, w, x) for x, y, z, w in (
        ('E4', 'G4', 'B4', 'F#4'), ('D4', 'F#4', 'A4', 'E4'), ('C4', 'E4', 'G4', 'D4'), ('D4', 'F#4', 'A4', 'E4'),
        ('E4', 'G4', 'B4', 'F#4'), ('G4', 'B4', 'D5', 'A4'), ('C4', 'E4', 'G4', 'D4'))] + ['D4:6 r:2 ' + LOOPJE],
          ('gtr', 0, 100, 0))
    b.mel(C, ['G4:16', 'F#4:16', 'G4:16', 'A4:16', 'G4:8 B4:8', 'B4:16', 'C5:8 G4:8', 'A4:6 r:10'], ('hoorn', 0, 104, 0))
    b.mel(C + 4, ['E5:16', 'D5:16', 'E5:16', 'F#5:6 r:10'], ('tpt', 0, 102, 0))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2',
            'E1 E1 E2 E1 G1 B1 E2 D2', 'G1 G1 G2 G1 B1 D2 G2 D2', 'C2 C2 G1 C2 E2 G2 E2 C2'])
    for i, (g, k) in enumerate((('E2', 'B2'), ('D2', 'A2'), ('C2', 'G2'), ('D2', 'A2'), ('E2', 'B2'), ('G2', 'D2'), ('C2', 'G2'))):
        for pos, nm, v in ((0, g, 120), (3, g, 100), (6, k, 110), (10, g, 100), (12, g, 106), (14, k, 102)):
            b.n('pauk', C + i, pos, 1.6, p(nm), v)
    kit(C, 7, bombo=False)
    b.n('bass', C + 7, 0, 5.5, p('D2'), 118); b.n('rl', C + 7, 0, 5.5, p('D3'), 112)
    b.hits('drum', C + 7, KICK, [(0, 118)]); b.hits('drum', C + 7, CRASH, [(0, 90)], 4)
    b.roll(C + 7, 8, 70)
    # R, R2: het thema weer twee keer op de gitaren, zelfde register als A (niet te hoog); vollere bezetting
    for x in (R, R2):
        b.mel(x, ROEP, ('gtr', -12, 114, 0))
        b.mel(x, ONDER, ('gtr2', -12, 102, 0))
        b.mel(x + 7, ['r:8 ' + LOOPJE], ('gtr', 0, 106, 0))
        b.mel(x, TEGEN, ('str', 0, 112, 0), ('hoorn', -12, 104, 0))
        bas(x, BAS)
        kracht(x, CHS)
        kit(x, 8, snel=True)
        b.hits('drum', x, CRASH, [(0, 96)], 4)
    for i, t in VUL.items():
        b.sikuri(R2 + i, [t], 114)
    b.roll(END - 1, 8, 70)
    b.finish(B, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit, er mag niets meer wegvallen
    a.build(B, END, ORDER)
    ORDER = order


def song_l():
    """L (642), nieuw arrangement. Jordi over K (22 dec): "nu wil de elektrische gitaar weer veel te veel doen en dat klinkt
    onnatuurlijk, omdat het een gitaar sound is die als een soort keyboard/blazer gebruikt wordt en dus niet echt
    gitaarachtig klinkt, en wederom is het samenspel met de blazers niet zo mooi, het is nog steeds niet echt een legendary
    theme". Gitaar speelt wat een gitarist speelt: een riff van powerchords met gedempte aanslagen ertussen (het ritme van
    de roep zit in de riff) en korte droge riffjes met bends, zoals in Keccles (Jordi: "wat die gitaar wil doen, dat is in de
    goedgekeurde nummers niet toch?"; Altiplano en Mamallpa hebben geen elektrische gitaar). Geen koper. De roep is van zampoña's + koor.
    Jordi: "geen instrument dat heel het nummer wil dragen", dus per deel andere dragers:
    A gitaarriff + pauken + koor | A2 roep zampoña's + koor, charango/strijkers, gitaar alleen akkoordslagen | B koor +
    strijkers + pauken, geen gitaar | C zampoña's + charango, geen gitaar | Z gitaarriffjes en fluitantwoorden | R riff,
    roep door strijkers + koor. Lus naar B."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_l', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_l', 160, [
        ('gtr', 29, 106, 64, 'ds'), ('rl', 31, 98, 30, 'ds'), ('rh', 36, 80, 98, 'ds'), ('mute', 32, 100, 44, 'ds'),
        ('koor', 52, 104, 64, 'ds'), ('koor2', 52, 92, 78, 'ds'), ('str', 48, 88, 84, 'ds'), ('ira', 75, 100, 34, 'ds'),
        ('arca', 75, 98, 94, 'ds'), ('char', 25, 84, 88, 'ds'), ('pauk', 47, 112, 64, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'), ('chaj', 122, 44, 80, 'psg')])
    ORDER = ['drum', 'rl', 'rh', 'gtr', 'mute', 'bass', 'ira', 'arca', 'koor', 'pauk', 'koor2', 'str', 'char', 'bombo']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    for part, t, v in (('char', 0, 26), ('char', end, 25), ('chaj', 0, 123), ('chaj', a.t(4, 0), 122), ('gtr', end, 35),
                       ('rl', end, 34)):
        a.cc(part, t, 'prog', v)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A, A2, B, C, Z, R = 8, 16, 24, 32, 40, 48
    END = R + 8
    BEND = {'gtr': [], 'rl': [], 'rh': []}

    def buig(part, bar, pos, van, duur, stappen=5):
        """Van `van` halve tonen naar 0 in `duur` 16en (slide of opgetrokken snaar)."""
        t0 = a.t(bar, pos)
        for k in range(stappen + 1):
            BEND[part].append((t0 + int(duur * F.S * k / stappen), van * (1 - k / stappen)))

    def riff(b0, lines, vel=108):
        """'E2:2' = open powerchord, 'm' = gedempte 16e op de laatst genoemde grondtoon van de maat, 'r:n' = rust."""
        for i, t in enumerate(lines):
            pos, ped = 0, None
            for tok in t.split():
                if tok == 'm':
                    b.n('mute', b0 + i, pos, 0.8, ped + 12, vel - (10 if pos % 2 else 2))
                    pos += 1
                    continue
                nm, d = tok.split(':')
                d = int(d)
                if nm != 'r':
                    x = p(nm)
                    ped = ped or x
                    v = vel + (8 if pos % 8 == 0 else 0)
                    b.n('rl', b0 + i, pos, d * 0.92, x + 12, v)
                    b.n('rh', b0 + i, pos, d * 0.92, x + 7, v - 10)
                    if d >= 4 and pos == 0:
                        for part in ('rl', 'rh'):
                            buig(part, b0 + i, pos, -2, 0.8, 4)
                pos += d
            assert pos == 16, (pos, t)

    RIFF = ['E2:2 m m G2:2 A2:2 B2:2 m m A2:2 G2:2', 'C3:4 m m C3:2 m m C3:2 B2:2 G2:2',
            'G2:2 m m A2:2 C3:2 D3:2 m m C3:2 A2:2', 'D3:4 m m D3:2 m m D3:2 A2:2 F#2:2',
            'C3:2 m m C3:2 D3:2 E3:2 m m D3:2 C3:2', 'D3:4 m m D3:2 m m D3:2 E3:2 F#3:2',
            'G2:2 m m A2:2 D3:2 G2:2 m m A2:2 D3:2', 'C3:4 m m C3:2 D3:4 m m D3:2']
    BAS = ['E1 E1 B1 E1 G1 E1 B1 G1', 'C2 C2 G1 C2 E2 D2 C2 B1', 'G1 G1 D2 G1 B1 D2 G2 D2', 'D2 D2 A1 D2 F#2 D2 A1 B1',
           'C2 C2 G1 C2 E2 G2 E2 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2', 'G1 G1 D2 G1 B1 D2 G2 B1', 'C2 C2 G1 C2 D2 D2 A1 D2']
    ROEP = F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8', 'G5:3 A5:3 G5:2 B5:6 A5:2', 'B5:6 A5:2 F#5:8',
                            'B5:4 A5:2 G5:2 B5:4 A5:2 G5:2', 'E5:8 F#5:8']
    PAUK = ['E2', 'C2', 'G2', 'D2', 'C2', 'D2', 'G2', 'D2']

    def bas(b0, lines):
        for i, t in enumerate(lines):
            for k, nm in enumerate(t.split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)

    def pauk(b0, roots, pat=((0, 122), (6, 108), (12, 104), (14, 112))):
        for i, r in enumerate(roots):
            for pos, v in pat:
                b.n('pauk', b0 + i, pos, 1.6, p(r), v)

    def kit(b0, n, snel=False, bombo=True):
        for i in range(n):
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                          ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            if bombo:
                b.hits('bombo', b0 + i, BOMBO, [(0, 112), (8, 100)], 2.5)
            b.shake(b0 + i)

    # A: de klap na de intro. Riff, pauken en koor; bewust geen melodie erboven
    riff(A, RIFF)
    bas(A, BAS)
    pauk(A, PAUK)
    kit(A, 8, bombo=False)
    b.hits('drum', A, CRASH, [(0, 96)], 4)
    b.mel(A, ['E4:16', 'E4:12 G4:4', 'D4:16', 'F#4:12 A4:4', 'G4:16', 'A4:16', 'B4:16', 'C5:8 A4:8'], ('koor', 0, 104, 0))
    b.mel(A, ['B3:16', 'C4:16', 'B3:16', 'D4:16', 'E4:16', 'F#4:16', 'G4:16', 'G4:8 F#4:8'], ('koor2', 0, 92, 0))
    # A2: de roep (zampoña's, koor een octaaf lager) op charango en strijkers; de gitaar slaat alleen akkoorden aan
    riff(A2, ['E2:4 r:12', 'r:16', 'G2:4 r:12', 'r:16', 'C3:4 r:12', 'r:16', 'G2:4 r:12', 'C3:4 r:4 D3:4 r:4'], 100)
    for i, ch in enumerate(('Em', 'C', 'G', 'D', 'C', 'D', 'G', ('C', 'D'))):
        b.ost(A2 + i, ch, [None, None, 1, None, 2, None, 1, None], 57, 92, ('char',), acc=(2,))
    b.mel(A2, ['E4:8 G4:8', 'G4:4 E4:4 C4:8', 'D4:8 G4:8', 'F#4:4 A4:4 D4:8', 'E4:8 G4:8', 'F#4:8 A4:8', 'G4:8 B4:8',
               'G4:8 F#4:8'], ('str', 0, 92, 0))
    bas(A2, BAS)
    pauk(A2, PAUK, ((0, 122), (8, 108)))
    kit(A2, 8, bombo=False)
    b.mel(A2, ROEP, ('ira', 0, 116, 0), ('koor', -12, 100, 0))
    b.hits('drum', A2, CRASH, [(0, 92)], 4)
    b.roll(A2 + 7, 12, 76)
    # B: half tempo, geen gitaar. Koor in twee stemmen, strijkers als onrust eronder, pauken
    b.mel(B, ['G4:8 C5:8', 'A4:12 F#4:4', 'B4:16', 'B4:8 G4:8', 'C5:8 E5:8', 'D5:12 A4:4', 'B4:8 D5:8', 'D5:8 A4:8'],
          ('koor', 0, 116, 0))
    b.mel(B, ['E4:16', 'F#4:8 D4:8', 'G4:16', 'G4:8 E4:8', 'G4:16', 'A4:8 F#4:8', 'G4:8 B4:8', 'A4:8 F#4:8'], ('koor2', 0, 104, 0))
    for i, ch in enumerate(('C', 'D', 'Em', 'Em', 'C', 'D', 'G', 'D')):
        b.ost(B + i, ch, [0, None, 1, None, 2, None, 1, None], 64, 88, ('str',), acc=(0,))
        b.hits('drum', B + i, KICK, [(0, 116), (10, 100)])
        b.hits('drum', B + i, SNARE, [(8, 116)])
        b.shake(B + i)
    pauk(B, ['C2', 'D2', 'E2', 'E2', 'C2', 'D2', 'G2', 'D2'], ((0, 122), (3, 96), (6, 104), (8, 116), (14, 100), (15, 106)))
    bas(B, ['C2 C2 C2 C2 G1 C2 C2 C2', 'D2 D2 D2 D2 A1 D2 D2 D2', 'E2 E2 E2 E2 B1 E2 E2 E2', 'E2 E2 E2 E2 B1 D2 B1 G1',
            'C2 C2 C2 C2 G1 C2 C2 C2', 'D2 D2 D2 D2 A1 D2 D2 D2', 'G1 G1 G1 G1 D2 G1 G1 G1', 'D2 D2 D2 D2 A1 D2 A1 D2'])
    for i in (3, 7):
        b.sikuri(B + i, ['r:8 E5:2 G5:2 A5:2 B5:2' if i == 3 else 'r:8 D5:2 F#5:2 A5:2 B5:2'], 106)
    b.hits('drum', B, CRASH, [(0, 96)], 4)
    # C: zampoña's met een eigen melodie, charango en bombo; geen gitaar tot de stop
    b.sikuri(C, ['r:2 G5:2 G5:2 B5:2 G5:4 E5:4', 'A5:6 F#5:2 D5:8', 'r:2 E5:2 E5:2 G5:2 E5:4 G5:4', 'F#5:6 G5:2 A5:8',
                 'r:2 B5:2 B5:2 A5:2 B5:4 G5:4', 'B5:6 A5:2 G5:8', 'G5:3 A5:3 B5:2 G5:4 E5:4', 'A5:6 r:10'], 118)
    riff(C + 7, ['D3:3 D3:3 D3:2 r:8'], 106)
    for i, ch in enumerate(('Em', 'D', 'C', 'D', 'Em', 'G', 'C')):
        b.ost(C + i, ch, [0, None, 1, 2, None, 1, 2, None], 57, 88, ('char',), acc=(0, 3))
    bas(C, ['E1 E1 E2 E1 E1 D2 E2 B1', 'D2 D2 A1 D2 F#2 D2 A1 D2', 'C2 C2 G1 C2 E2 C2 G1 C2', 'D2 D2 A1 D2 F#2 A2 F#2 D2',
            'E1 E1 E2 E1 G1 B1 E2 D2', 'G1 G1 G2 G1 B1 D2 G2 D2', 'C2 C2 G1 C2 E2 G2 E2 C2'])
    kit(C, 7)
    for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.8)):
        b.n('bass', C + 7, pos, ln, p('D2'), 118)
        b.n('pauk', C + 7, pos, ln, p('D2'), 120)
        b.hits('drum', C + 7, KICK, [(pos, 116)])
    b.roll(C + 7, 10, 70)
    # Z: vraag en antwoord. Gitaar korte, droge riffjes met bends (zoals in Keccles), fluiten antwoorden in achtsten
    LICK = {0: 'E3:1 E3:1 G3:1 E3:1 A3:2 G3:1 E3:1 B3:2 A3:1 G3:1 E3:2 D3:2',
            2: 'C3:1 C3:1 E3:1 C3:1 G3:2 E3:1 C3:1 A3:2 G3:1 E3:1 D3:2 E3:2',
            4: 'E3:1 E3:1 G3:1 E3:1 B3:2 A3:1 G3:1 D4:2 B3:1 A3:1 G3:2 E3:2',
            6: 'C3:1 C3:1 E3:1 G3:1 A3:2 G3:1 E3:1 C4:2 A3:1 G3:1 E3:2 G3:2'}
    for i, t in LICK.items():
        for pos, d, nt in b.parse(t):
            b.n('gtr', Z + i, pos, d * 0.8, nt, 118 if d > 1 else 104)
            if d == 2 and pos in (4, 8):
                buig('gtr', Z + i, pos, -2, 1.0, 5)
    riff(Z, ['E2:2 r:14', 'E2:2 m m m m m m E2:2 m m m m m m', 'C3:2 r:14', 'D3:2 m m m m m m D3:2 m m m m m m',
             'E2:2 r:14', 'E2:2 m m m m m m E2:2 m m m m m m', 'C3:2 r:14', 'D3:3 D3:3 D3:2 r:8'], 104)
    for i, t in {1: 'E5:2 G5:2 A5:2 B5:2 A5:2 G5:2 E5:2 D5:2', 3: 'F#5:2 A5:2 B5:2 A5:2 F#5:2 E5:2 D5:2 E5:2',
                 5: 'B5:2 A5:2 G5:2 A5:2 B5:2 G5:2 E5:2 G5:2', 7: 'A5:2 B5:2 A5:2 F#5:2 r:8'}.items():
        b.sikuri(Z + i, [t], 118)
    b.mel(Z, ['G5:16', 'G5:16', 'E5:16', 'F#5:16', 'G5:16', 'B5:16', 'G5:16', 'F#5:8 A5:8'], ('str', 0, 80, 0))
    bas(Z, ['E1 E1 B1 E1 G1 E1 B1 G1', 'E1 E1 B1 E1 G1 E1 B1 D2', 'C2 C2 G1 C2 E2 D2 C2 E2', 'D2 D2 A1 D2 F#2 D2 A1 D2',
            'E1 E1 B1 E1 G1 E1 B1 G1', 'E1 E1 B1 E1 G1 A1 B1 D2', 'C2 C2 G1 C2 E2 D2 C2 E2', 'D2 D2 A1 D2 F#2 A2 F#2 D2'])
    pauk(Z, ['E2', 'E2', 'C2', 'D2', 'E2', 'E2', 'C2', 'D2'], ((0, 118), (6, 100), (12, 104)))
    kit(Z, 8, bombo=False)
    b.hits('drum', Z, CRASH, [(0, 96)], 4)
    b.roll(Z + 7, 8, 70)
    # R: riff terug, de roep nu door strijkers + koor; zampoña's alleen als antwoord in de lange tonen
    riff(R, RIFF, 112)
    bas(R, BAS)
    pauk(R, PAUK)
    kit(R, 8, snel=True, bombo=False)
    b.mel(R, ROEP, ('str', 0, 118, 0), ('koor', -12, 110, 0))
    for i, t in {1: 'r:4 E5:2 G5:2 A5:2 G5:2 E5:2 G5:2', 3: 'r:4 D5:2 F#5:2 A5:2 B5:2 A5:2 F#5:2',
                 5: 'r:8 D5:2 F#5:2 A5:2 B5:2'}.items():
        b.sikuri(R + i, [t], 114)
    b.hits('drum', R, CRASH, [(0, 98)], 4)
    b.roll(END - 1, 8, 70)
    for part, ev in BEND.items():
        a.extra[part] += [(0, F.mido.Message('control_change', control=20, value=12)), (0, F.mido.Message('pitchwheel', pitch=0))]
        a.extra[part] += [(t, F.mido.Message('pitchwheel', pitch=max(-8192, round(8192 * x / 12)))) for t, x in ev]
    keep = {k: list(v) for k, v in a.extra.items()}
    b.finish(B, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit
    a.build(B, END, ORDER)
    assert {k: len(v) for k, v in a.extra.items()} == {k: len(v) for k, v in keep.items()}
    ORDER = order


def song_m():
    """M (643). Jordi over L (22 dec): "ik ben bang dat ik je met heroisch telkens de verkeerde richting op heb gestuurd",
    koren vallen "niet lekker erin, tot aan 24 sec, waar het juist wel weer werkt", "rond 29 sec wil de fluit denk ik weer
    iets teveel de melodie dragen", vanaf 34 s "de koren die teveel willen doen", banjo "past niet", gitaar "klinkt als een
    scheet", "op 1 onderliggend ritme na is het echt een troep".
    Opzet zoals Groudon/Kyogre: een ritme (pauken + bas + drums) dat nooit stopt, en daarop een kort motief van 2 maten dat
    strijkers en fluiten SAMEN in blok spelen (kale kwinten/kwarten), daarna hetzelfde een kwart hoger. In de maten waarin
    het blok zwijgt, spreekt de riff. Een ensemble voor het hele nummer; geen charango, geen solo-gitaar, geen koormelodie.
    A2 roep, direct na de intro (eerste 4 maten gelijk aan L maat 16-19) | B motief Em, dan Am | C klimmen, stop | D riff + stoten | R roep | motief
    Am | roep | klimmen. Lus naar A2."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_m', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_m', 160, [
        ('gtr', 29, 106, 64, 'ds'), ('rl', 34, 98, 30, 'ds'), ('rh', 36, 80, 98, 'ds'), ('mute', 32, 100, 44, 'ds'),
        ('koor', 52, 104, 64, 'ds'), ('str', 48, 92, 76, 'ds'), ('str2', 48, 86, 44, 'ds'), ('ira', 75, 100, 34, 'ds'),
        ('arca', 75, 98, 94, 'ds'), ('char', 25, 84, 88, 'ds'), ('pauk', 46, 112, 64, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'), ('chaj', 122, 44, 80, 'psg')])
    ORDER = ['drum', 'rl', 'rh', 'gtr', 'mute', 'bass', 'pauk', 'str', 'str2', 'ira', 'arca', 'koor', 'char', 'bombo']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    for part, t, v in (('rl', 0, 31), ('pauk', 0, 47), ('char', 0, 26), ('char', end, 25), ('chaj', 0, 123), ('chaj', a.t(4, 0), 122), ('gtr', end, 35), ('pauk', end, 46),
                       ('rl', end, 34)):
        a.cc(part, t, 'prog', v)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A2, B, C, D, R, B2, R2, K = 8, 16, 24, 28, 32, 36, 40, 44
    END = K + 4
    BEND = {'gtr': [], 'rl': [], 'rh': []}

    def buig(part, bar, pos, van, duur, stappen=5):
        """Van `van` halve tonen naar 0 in `duur` 16en (slide of opgetrokken snaar)."""
        t0 = a.t(bar, pos)
        for k in range(stappen + 1):
            BEND[part].append((t0 + int(duur * F.S * k / stappen), van * (1 - k / stappen)))

    def riff(b0, lines, vel=108, kaal=()):
        """'E2:2' = open powerchord, 'm' = gedempte 16e op de laatst genoemde grondtoon van de maat, 'r:n' = rust.
        kaal = maten zonder kwint: daar speelt het blok de kwinten al (stemmen)."""
        for i, t in enumerate(lines):
            pos, ped = 0, None
            for tok in t.split():
                if tok == 'm':
                    b.n('mute', b0 + i, pos, 0.8, ped + 12, vel - (10 if pos % 2 else 2))
                    pos += 1
                    continue
                nm, d = tok.split(':')
                d = int(d)
                if nm != 'r':
                    x = p(nm)
                    ped = ped or x
                    v = vel + (8 if pos % 8 == 0 else 0)
                    b.n('rl', b0 + i, pos, d * 0.92, x + 12, v)
                    if i not in kaal:
                        b.n('rh', b0 + i, pos, d * 0.92, x + 7, v - 10)
                    if d >= 4 and pos == 0:
                        for part in ('rl', 'rh'):
                            buig(part, b0 + i, pos, -2, 0.8, 4)
                pos += d
            assert pos == 16, (pos, t)

    EM, EE = 'E2:2 m m G2:2 A2:2 B2:2 m m A2:2 G2:2', 'E2:4 m m E2:2 m m E2:2 G2:2 A2:2'
    CC, AM = 'C3:4 m m C3:2 m m C3:2 B2:2 G2:2', 'A2:2 m m C3:2 D3:2 E3:2 m m D3:2 C3:2'
    BAS = {'E': 'E1 E1 B1 E1 G1 E1 B1 G1', 'C': 'C2 C2 G1 C2 E2 D2 C2 B1', 'A': 'A1 A1 E2 A1 C2 A1 E2 C2',
           'G': 'G1 G1 D2 G1 B1 D2 G2 D2', 'D': 'D2 D2 A1 D2 F#2 D2 A1 B1'}

    def motor(b0, roots, stop=()):
        """Het ritme dat het hele nummer doorloopt: bas in achtsten, pauken in twee tonen (zoals Groudon), vaste drums."""
        for i, r in enumerate(roots):
            if i in stop:
                continue
            for k, nm in enumerate(BAS[r].split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
            lo, hi = {'E': ('E2', 'B2'), 'C': ('C2', 'G2'), 'A': ('A2', 'E2'), 'G': ('G2', 'D2'), 'D': ('D2', 'A2')}[r]
            for pos in range(0, 16, 2):
                b.n('pauk', b0 + i, pos, 1.2, p(hi if pos in (2, 8, 14) else lo), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in (0, 3, 6, 10, 11)])
            b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def blok(b0, hoog, laag, vel=116, fluit=True):
        """Strijkers en fluiten samen, zelfde ritme, twee stemmen; fluiten een octaaf hoger."""
        b.mel(b0, hoog, ('str', 0, vel, 0), *([('ira', 12, vel - 4, 0)] if fluit else []))
        b.mel(b0, laag, ('str2', 0, vel - 6, 0), *([('arca', 12, vel - 10, 0)] if fluit else []))

    def crash(bar):
        b.hits('drum', bar, CRASH, [(0, 96)], 4)

    # A2: direct na de intro (Jordi, 22 dec: "wat begint op 23 sec mag meteen na de intro komen"); noot voor noot zoals L maat 16-19 (Jordi: "waar het juist wel weer werkt")
    riff(A2, ['E2:4 r:12', 'r:16', 'G2:4 r:12', 'r:16'], 100)
    for i, ch in enumerate(('Em', 'C', 'G', 'D')):
        b.ost(A2 + i, ch, [None, None, 1, None, 2, None, 1, None], 57, 92, ('char',), acc=(2,))
        for k, nm in enumerate(BAS['ECGD'[i]].split()):
            b.n('bass', A2 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
        for pos, v in ((0, 122), (8, 108)):
            b.n('pauk', A2 + i, pos, 1.6, p(('E2', 'C2', 'G2', 'D2')[i]), v)
        b.hits('drum', A2 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in (0, 3, 6, 10, 11)])
        b.hits('drum', A2 + i, SNARE, [(4, 112), (12, 114)])
        b.shake(A2 + i)
    b.mel(A2, ['E4:8 G4:8', 'G4:4 E4:4 C4:8', 'D4:8 G4:8', 'F#4:4 A4:4 D4:8'], ('str', 0, 92, 0))
    b.mel(A2, F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8'], ('ira', 0, 116, 0), ('koor', -12, 100, 0))
    crash(A2)
    # daarna neemt het ensemble over: strijkers de roep laag, fluiten alleen een kort antwoord in twee stemmen
    riff(A2 + 4, ['E2:4 r:12', CC, 'A2:4 r:12', EE], 104, kaal=(0, 2))
    motor(A2 + 4, 'ECAE')
    b.mel(A2 + 4, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:4 r:12', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:4 r:12'], ('str', 0, 116, 0))
    b.mel(A2 + 4, ['B3:4 D4:2 E4:2 E4:4 E4:2 D4:2', 'C4:4 r:12', 'A3:4 B3:2 D4:2 E4:4 D4:2 B3:2', 'B3:4 r:12'], ('str2', 0, 108, 0))
    for i in (1, 3):
        b.mel(A2 + 4 + i, ['r:6 G5:2 r:2 A5:2 G5:2 E5:2'], ('ira', 0, 112, 0))
        b.mel(A2 + 4 + i, ['r:6 E5:2 r:2 E5:2 D5:2 B4:2'], ('arca', 0, 104, 0))
    b.roll(A2 + 7, 12, 76)

    def motief(b0, am=False, slot=False):
        """Twee maten: blok op de kop van de roep, dan de riff alleen. Tweede keer eindigt hoger."""
        q = 5 if am else 0
        hoog = ['E4:6 E4:2 G4:4 F#4:4', 'E4:4 r:12', 'E4:6 E4:2 G4:4 A4:4', 'B4:4 r:12']
        laag = ['B3:6 B3:2 D4:4 B3:4', 'B3:4 r:12', 'B3:6 B3:2 D4:4 E4:4', 'E4:4 r:12']
        if am:
            hoog = ['A4:6 A4:2 C5:4 B4:4', 'A4:4 r:12', 'A4:6 A4:2 C5:4 D5:4', 'E5:4 r:12']
            laag = ['E4:6 E4:2 G4:4 E4:4', 'E4:4 r:12', 'E4:6 E4:2 G4:4 A4:4', 'A4:4 r:12']
        b.mel(b0, hoog, ('str', 0, 118, 0), ('ira', 0 if am else 12, 112, 0))
        b.mel(b0, laag, ('str2', 0, 110, 0), ('arca', 0 if am else 12, 104, 0))
        riff(b0, ['A2:4 r:12', AM, 'A2:4 r:12', AM] if am else ['E2:4 r:12', EE, 'E2:4 r:12', EM], 106, kaal=(0, 2))
        motor(b0, 'AAAA' if am else 'EEEE')
        crash(b0)

    def klim(b0):
        """Zelfde blok, elke maat hoger boven een liggende E; de laatste maat is een stop."""
        blok(b0, ['E4:12 F#4:4', 'G4:12 A4:4', 'B4:12 A4:4', 'B4:3 B4:3 B4:2 r:8'],
             ['B3:12 B3:4', 'D4:12 E4:4', 'E4:12 E4:4', 'E4:3 E4:3 E4:2 r:8'], 112)
        riff(b0, ['E2:2 m m m m m m E2:2 m m m m m m'] * 3 + ['E2:3 E2:3 E2:2 r:8'], 104, kaal=(0, 1, 2, 3))
        motor(b0, 'EEEE', stop=(3,))
        for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.8)):
            b.n('bass', b0 + 3, pos, ln, p('E1'), 118)
            b.n('pauk', b0 + 3, pos, ln, p('E2'), 120)
            b.hits('drum', b0 + 3, KICK, [(pos, 116)])
        b.roll(b0 + 3, 8, 70)

    motief(B)
    motief(B + 4, am=True)
    klim(C)
    # D: riff alleen; fluiten en strijkers samen als korte stoten tussen de slagen
    riff(D, [EM, CC, EM, EE], 110)
    motor(D, 'ECEE')
    blok(D, ['r:16', 'r:6 G4:2 r:4 G4:2 r:2', 'r:16', 'r:6 B4:2 r:4 A4:2 G4:2'], ['r:16', 'r:6 E4:2 r:4 E4:2 r:2', 'r:16', 'r:6 E4:2 r:4 D4:2 r:2'], 108)
    crash(D)
    b.roll(D + 3, 12, 76)

    def roep(b0, om=False):
        """De roep, verdeeld: zin 1 fluiten + strijkers samen, zin 2 andersom een octaaf lager; lange tonen zijn van de riff."""
        riff(b0, [EM, CC, AM, EE], 108, kaal=(0, 2))
        motor(b0, 'ECAE')
        z1, z2 = ['E5:4 G5:2 A5:2 B5:4 A5:2 G5:2', 'E5:6 r:10'], ['D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:6 r:10']
        l1, l2 = ['B4:4 D5:2 E5:2 E5:4 E5:2 D5:2', 'C5:6 r:10'], ['A3:4 B3:2 D4:2 E4:4 D4:2 B3:2', 'B3:6 r:10']
        b.mel(b0, z1, ('ira', 0, 114, 0), ('str', -12, 110, 0))
        b.mel(b0, l1, ('str2', -12, 104, 0))
        b.mel(b0 + 2, z2, ('str', 0, 118, 0), *([('ira', 12, 108, 0)] if om else []))
        b.mel(b0 + 2, l2, ('str2', 0, 110, 0))
        crash(b0)

    roep(R)
    motief(B2, am=True)
    roep(R2, om=True)
    klim(K)
    for part, ev in BEND.items():
        a.extra[part] += [(0, F.mido.Message('control_change', control=20, value=12)), (0, F.mido.Message('pitchwheel', pitch=0))]
        a.extra[part] += [(t, F.mido.Message('pitchwheel', pitch=max(-8192, round(8192 * x / 12)))) for t, x in ev]
    keep = {k: list(v) for k, v in a.extra.items()}
    b.finish(A2, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit
    a.build(A2, END, ORDER)
    assert {k: len(v) for k, v in a.extra.items()} == {k: len(v) for k, v in keep.items()}
    ORDER = order


def song_n():
    """N (644). Jordi over M ronde 2 (22 dec): "tot 20 sec is het goed en daarna wordt het onsamenhangend, telkens een paar
    deuntjes gespeeld door andere instrumenten, het is geen samenhangend nummer, het bouwt nergens naar op, voelt niet als een
    legendary theme". Tot 20 s gelijk aan M. Daarna een doorlopende melodie van 32 maten door steeds hetzelfde ensemble (fluiten
    boven, strijkers een octaaf lager, tweede stem eronder), een vast gitaarpatroon, en alleen lagen erbij:
    Jordi: "de meeste legendary themes bouwen op naar iets rond de minuut waar er een flinke climax in komt" (Regi's, dogs,
    Giratina; gemeten met boog_studie.py: eerst een dal van 30-45%, dan de klim).
    Opzet na 0:20 volgens Deoxys (Jordi: "kijk vooral naar deoxys", "die doet het uitstekend"): een loopje (gedempte gitaar +
    PSG) dat nooit stopt en alleen van toon verandert, met daarover lange noten.
    Vorm volgens Jordi: hoofdmelodie, die ontwikkelt, climax "rond de 50sec-1 minuut", "dan even tot rust", "dan hoor je de
    melodie op een andere manier terugkomen en dan krijg je een soort reset".
    A2 thema | V hetzelfde thema een toon hoger (F#m), fluiten een kwint boven de strijkers | H 0:34 thema nog een keer op volle
    sterkte (Am), dan slagen samen (Bm) als aanloop | T climax 0:45-0:59 (Em): de roep op halve snelheid | Q rust: loopje, pauken, lange noten | R de roep terug met
    andere akkoorden, eerst kaal, dan met de motor | S stop, reset naar A2."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_n', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_n', 160, [
        ('gtr', 29, 106, 64, 'ds'), ('rl', 34, 98, 30, 'ds'), ('rh', 36, 80, 98, 'ds'), ('mute', 32, 100, 44, 'ds'),
        ('koor', 52, 104, 64, 'ds'), ('str', 48, 92, 76, 'ds'), ('str2', 48, 86, 44, 'ds'), ('ira', 75, 100, 34, 'ds'),
        ('arca', 75, 98, 94, 'ds'), ('char', 25, 84, 88, 'ds'), ('pauk', 46, 112, 64, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'), ('chaj', 122, 44, 80, 'psg'), ('puls', 82, 52, 44, 'psg')])
    ORDER = ['drum', 'rl', 'rh', 'gtr', 'mute', 'bass', 'pauk', 'ira', 'str', 'str2', 'arca', 'koor', 'char', 'bombo']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    for part, t, v in (('rl', 0, 31), ('pauk', 0, 47), ('char', 0, 26), ('char', end, 25), ('chaj', 0, 123), ('chaj', a.t(4, 0), 122), ('gtr', end, 35), ('pauk', end, 46),
                       ('rl', end, 34)):
        a.cc(part, t, 'prog', v)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A2, V, H, T, Q, R, S = 8, 16, 24, 32, 42, 46, 54     # thema, toon hoger, slagen, climax (0:45), rust, terugkeer, stop
    END = S + 1
    BEND = {'gtr': [], 'rl': [], 'rh': []}

    def buig(part, bar, pos, van, duur, stappen=5):
        """Van `van` halve tonen naar 0 in `duur` 16en (slide of opgetrokken snaar)."""
        t0 = a.t(bar, pos)
        for k in range(stappen + 1):
            BEND[part].append((t0 + int(duur * F.S * k / stappen), van * (1 - k / stappen)))

    def riff(b0, lines, vel=108, kaal=()):
        """'E2:2' = open powerchord, 'm' = gedempte 16e op de laatst genoemde grondtoon van de maat, 'r:n' = rust.
        kaal = maten zonder kwint: daar speelt het blok de kwinten al (stemmen)."""
        for i, t in enumerate(lines):
            pos, ped = 0, None
            for tok in t.split():
                if tok == 'm':
                    b.n('mute', b0 + i, pos, 0.8, ped + 12, vel - (10 if pos % 2 else 2))
                    pos += 1
                    continue
                nm, d = tok.split(':')
                d = int(d)
                if nm != 'r':
                    x = p(nm)
                    ped = ped or x
                    v = vel + (8 if pos % 8 == 0 else 0)
                    b.n('rl', b0 + i, pos, d * 0.92, x + 12, v)
                    if i not in kaal:
                        b.n('rh', b0 + i, pos, d * 0.92, x + 7, v - 10)
                    if d >= 4 and pos == 0:
                        for part in ('rl', 'rh'):
                            buig(part, b0 + i, pos, -2, 0.8, 4)
                pos += d
            assert pos == 16, (pos, t)

    EM, EE = 'E2:2 m m G2:2 A2:2 B2:2 m m A2:2 G2:2', 'E2:4 m m E2:2 m m E2:2 G2:2 A2:2'
    CC, AM = 'C3:4 m m C3:2 m m C3:2 B2:2 G2:2', 'A2:2 m m C3:2 D3:2 E3:2 m m D3:2 C3:2'
    BAS = {'E': 'E1 E1 B1 E1 G1 E1 B1 G1', 'C': 'C2 C2 G1 C2 E2 D2 C2 B1', 'A': 'A1 A1 E2 A1 C2 A1 E2 C2',
           'B': 'B1 B1 F#1 B1 D2 B1 F#1 A1',
           'G': 'G1 G1 D2 G1 B1 D2 G2 D2', 'D': 'D2 D2 A1 D2 F#2 D2 A1 B1'}

    GR = {'E': 'E2', 'C': 'C3', 'G': 'G2', 'D': 'D3', 'A': 'A2', 'B': 'B2'}

    def slag(r, soort='vol'):
        """Een vast gitaarpatroon voor het hele nummer, alleen de grondtoon beweegt mee."""
        x = GR[r]
        return {'dicht': f'{x}:2 m m m m m m {x}:2 m m m m m m', 'vol': f'{x}:4 m m {x}:2 m m m m {x}:2 m m',
                'open': f'{x}:6 m m {x}:4 m m m m'}[soort]

    def motor(b0, roots, stop=(), snare=None, snel=False, kick=True):
        """Het ritme dat het hele nummer doorloopt: bas in achtsten, pauken in twee tonen (zoals Groudon), vaste drums."""
        for i, r in enumerate(roots):
            if i in stop:
                continue
            for k, nm in enumerate(BAS[r].split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
            lo, hi = {'E': ('E2', 'B2'), 'C': ('C2', 'G2'), 'A': ('A2', 'E2'), 'G': ('G2', 'D2'), 'D': ('D2', 'A2'), 'B': ('B1', 'F#2')}[r]
            for pos in range(0, 16, 2):
                b.n('pauk', b0 + i, pos, 1.2, p(hi if pos in (2, 8, 14) else lo), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if kick:
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                              ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            if snare is None or i in snare:
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def blok(b0, hoog, laag, vel=116, fluit=True):
        """Strijkers en fluiten samen, zelfde ritme, twee stemmen; fluiten een octaaf hoger."""
        b.mel(b0, hoog, ('str', 0, vel, 0), *([('ira', 12, vel - 4, 0)] if fluit else []))
        b.mel(b0, laag, ('str2', 0, vel - 6, 0), *([('arca', 12, vel - 10, 0)] if fluit else []))

    def crash(bar):
        b.hits('drum', bar, CRASH, [(0, 96)], 4)

    # A2: direct na de intro (Jordi, 22 dec: "wat begint op 23 sec mag meteen na de intro komen"); noot voor noot zoals L maat 16-19 (Jordi: "waar het juist wel weer werkt")
    riff(A2, ['E2:4 r:12', 'r:16', 'G2:4 r:12', 'r:16'], 100)
    for i, ch in enumerate(('Em', 'C', 'G', 'D')):
        b.ost(A2 + i, ch, [None, None, 1, None, 2, None, 1, None], 57, 92, ('char',), acc=(2,))
        for k, nm in enumerate(BAS['ECGD'[i]].split()):
            b.n('bass', A2 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
        for pos, v in ((0, 122), (8, 108)):
            b.n('pauk', A2 + i, pos, 1.6, p(('E2', 'C2', 'G2', 'D2')[i]), v)
        b.hits('drum', A2 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in (0, 3, 6, 10, 11)])
        b.hits('drum', A2 + i, SNARE, [(4, 112), (12, 114)])
        b.shake(A2 + i)
    b.mel(A2, ['E4:8 G4:8', 'G4:4 E4:4 C4:8', 'D4:8 G4:8', 'F#4:4 A4:4 D4:8'], ('str', 0, 92, 0))
    b.mel(A2, F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8'], ('ira', 0, 116, 0), ('koor', -12, 100, 0))
    crash(A2)
    # daarna neemt het ensemble over: strijkers de roep laag, fluiten alleen een kort antwoord in twee stemmen
    riff(A2 + 4, ['E2:4 r:12', CC, 'A2:4 r:12', 'D3:4 r:12'], 104, kaal=(0, 2, 3))
    motor(A2 + 4, 'ECAD')
    b.mel(A2 + 4, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:4 r:12', 'D4:4 E4:2 G4:2 A4:4 G4:2 E4:2', 'E4:8 F#4:4 A4:4'], ('str', 0, 116, 0))
    b.mel(A2 + 4, ['B3:4 D4:2 E4:2 E4:4 E4:2 D4:2', 'C4:4 r:12', 'A3:4 B3:2 D4:2 E4:4 D4:2 B3:2', 'B3:8 D4:4 F#4:4'], ('str2', 0, 108, 0))
    for i in (1,):
        b.mel(A2 + 4 + i, ['r:6 G5:2 r:2 A5:2 G5:2 E5:2'], ('ira', 0, 112, 0))
        b.mel(A2 + 4 + i, ['r:6 E5:2 r:2 E5:2 D5:2 B4:2'], ('arca', 0, 104, 0))

    def lijn(b0, regels, vel=112, fluit=True, koor=False):
        """De melodie, altijd door dezelfde groep: fluiten, strijkers een octaaf lager, tweede stem een terts eronder."""
        b.mel(b0, regels, ('str', -12, vel + 4, 0), ('str2', -12, vel - 8, 2), *([('ira', 0, vel, 0)] if fluit else []),
              *([('koor', -12, vel - 8, 0)] if koor else []))

    MIN = 'E A B F# G#'.split()                              # mineur; C, D en G krijgen een kwint waar mineur de septiem heeft

    def loop(b0, roots, vel=94, hoog=False, gitaar=True):
        """Het loopje: noten en ritme van onze eigen riff EM (E . e e G A B e e A G), alleen de grondtoon beweegt. Alleen de
        werkwijze komt van Deoxys, geen noten (Jordi: "niet kopieren he, ons ritme aanhouden")."""
        for i, r in enumerate(roots):
            lo = F.place(p(r + '4') % 12, 48)
            t = [lo + o for o in ((0, 3, 5, 7) if r in MIN else (0, 2, 4, 7))]
            for pos, k in zip((0, 2, 3, 4, 6, 8, 10, 11, 12, 14), (0, 0, 0, 1, 2, 3, 0, 0, 2, 1)):
                if gitaar:
                    b.n('mute', b0 + i, pos, 0.8, t[k], vel + (12 if pos in (0, 8) else 0))
                b.n('puls', b0 + i, pos, 0.8, t[k] + (12 if hoog else 0), vel)

    def drijf(b0, roots, bas=True, drums='vol', pauk=range(0, 16, 2)):
        """Vaste bas, pauken en drums onder het loopje."""
        for i, r in enumerate(roots):
            lo, pl = F.place(p(r + '4') % 12, 28), F.place(p(r + '4') % 12, 36)
            for k, o in enumerate((0, 0, 12, 0, 0, 10, 12, 7) if r in MIN else (0, 0, 12, 0, 0, 7, 12, 7)):
                if bas:
                    b.n('bass', b0 + i, k * 2, 1.7, lo + o, 118 if k in (0, 3, 6) else 104)
            for pos in pauk:
                b.n('pauk', b0 + i, pos, 1.2, pl + (7 if pos in (2, 8, 14) else 0), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if drums:
                kick = (0, 2, 3, 6, 8, 10, 11, 14) if drums == 'snel' else (0, 3, 6, 10, 11)
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in kick])
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    loop(A2 + 6, 'AD', 84)                                  # het loopje komt er zacht onder en stopt daarna niet meer
    # V: hetzelfde thema, een toon hoger, strijkers met de fluiten er een kwint boven
    V1 = ['F#4:4 A4:2 B4:2 C#5:4 B4:2 A4:2', 'F#4:16', 'E4:4 F#4:2 A4:2 B4:4 A4:2 F#4:2', 'F#4:16']
    V2 = ['C#5:4 E5:2 F#5:2 G#5:4 F#5:2 E5:2', 'C#5:16', 'B4:4 C#5:2 E5:2 F#5:4 E5:2 C#5:2', 'C#5:16']
    for k in (0, 4):
        b.mel(V + k, V1, ('str', 0, 120, 0), *([('koor', 0, 100, 0)] if k else []))
        b.mel(V + k, V2, ('ira', 0, 112, 0))
    loop(V, ['F#'] * 8)
    drijf(V, ['F#'] * 8)
    riff(V, ['F#2:6 r:10', 'r:16'] * 4, 104)
    crash(V)
    b.roll(V + 7, 8, 66)
    # H (0:34): Jordi over Deoxys: "35 sec is idd nog de melodie 1 keer op de climax en dan rond 45 sec de ultieme climax".
    # Vier maten het thema, weer hoger (Am), met powerchords; dan vier maten slagen, iedereen in hetzelfde ritme (Bm)
    b.mel(H, ['A4:4 C5:2 D5:2 E5:4 D5:2 C5:2', 'A4:16', 'G4:4 A4:2 C5:2 D5:4 C5:2 A4:2', 'A4:16'], ('str', 0, 124, 0), ('koor', 0, 106, 0))
    b.mel(H, ['E5:4 G5:2 A5:2 B5:4 A5:2 G5:2', 'E5:16', 'D5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'E5:16'], ('ira', 0, 118, 0))
    riff(H, ['A2:6 r:2 A2:4 r:4', 'A2:6 r:2 A2:4 G2:4', 'A2:6 r:2 A2:4 r:4', 'A2:3 A2:3 A2:2 r:8'], 114, kaal=(0, 2))
    loop(H, 'AAAA', 104, gitaar=False)
    drijf(H, 'AAAA', drums='snel')
    crash(H)
    b0, r = H + 4, 'B'
    for i, t in enumerate(['B4:4 D5:2 E5:2 F#5:4 r:4', 'D5:4 E5:2 F#5:2 A5:4 r:4', 'B4:4 D5:2 E5:2 F#5:2 E5:2 F#5:4',
                           'A5:4 A5:4 A5:2 A5:2 A5:2 A5:2']):
        for pos, d, nt in b.parse(t):                       # de kop van de roep als korte slagen, iedereen samen
            for part, sh, v in (('ira', 0, 118), ('str', -12, 124), ('rl', -12, 114), ('rh', -17, 102)):
                b.n(part, b0 + i, pos, d * 0.7, nt + sh, v)
    loop(b0, [r] * 4, 104, gitaar=False)
    drijf(b0, [r] * 4, pauk=(0, 4, 8, 12))
    crash(b0)
    b.roll(H + 7, 8, 70)
    # T: de climax. De roep op halve snelheid; daaronder loopt alles door
    lijn(T, ['E5:8 G5:4 A5:4', 'B5:8 A5:4 G5:4', 'E5:16', 'F#5:8 G5:4 A5:4', 'B5:8 G5:4 A5:4', 'A5:8 F#5:8', 'G5:8 A5:4 B5:4',
             'A5:12 F#5:4', 'G5:8 F#5:8', 'E5:16'], 110, koor=True)
    riff(T, [f'{GR[r]}:6 r:2 {GR[r]}:4 r:4' for r in 'EGCDEDCDCE'], 106, kaal=range(10))
    loop(T, 'EGCDEDCDCE', 96, hoog=True)
    drijf(T, 'EGCDEDCDCE', drums='snel')
    for k in (0, 4, 8):
        crash(T + k)
    # Q: rust. Loopje en pauken blijven, bas en drums weg, lange lage noten
    b.mel(Q, ['E4:16', 'F#4:16', 'G4:16', 'F#4:16'], ('str', 0, 96, 0), ('koor', 0, 84, 0))
    b.mel(Q, ['B3:16', 'B3:16', 'B3:16', 'B3:16'], ('str2', 0, 88, 0))
    loop(Q, 'EEEE', 84)
    drijf(Q, 'EEEE', bas=False, drums=None)
    crash(Q)
    # R: de roep komt terug met andere akkoorden (Am C G D); eerst kaal, daarna met bas en drums en een tweede stem
    R1 = F.TR_CALL[:1] + ['E5:16', 'D5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'F#5:16']
    b.mel(R, R1, ('ira', 0, 104, 0))
    b.mel(R, ['A3:16', 'G4:16', 'D4:16', 'F#4:16'], ('str', 0, 96, 0))
    b.mel(R + 4, R1[:3] + ['F#5:8 A5:8'], ('ira', 0, 116, 0), ('str', -12, 114, 0))
    b.mel(R + 4, ['A4:4 C5:2 E5:2 E5:4 E5:2 C5:2', 'C5:16', 'B4:4 B4:2 D5:2 D5:4 D5:2 B4:2', 'A4:8 F#4:8'], ('str2', -12, 104, 0), ('koor', -12, 92, 0))
    loop(R, 'ACGDACGD', 92)
    drijf(R, 'ACGD', bas=False, drums=None)
    drijf(R + 4, 'ACGD')
    crash(R + 4)
    b.roll(R + 7, 8, 70)
    # S: een stop, dan reset
    for pos, ln in ((0, 2.6), (3, 2.6), (6, 1.8)):
        b.n('bass', S, pos, ln, p('E1'), 118)
        b.n('pauk', S, pos, ln, p('E2'), 120)
        b.hits('drum', S, KICK, [(pos, 116)])
    riff(S, ['E2:3 E2:3 E2:2 r:8'], 116)
    b.roll(S, 8, 70)
    for part, ev in BEND.items():
        a.extra[part] += [(0, F.mido.Message('control_change', control=20, value=12)), (0, F.mido.Message('pitchwheel', pitch=0))]
        a.extra[part] += [(t, F.mido.Message('pitchwheel', pitch=max(-8192, round(8192 * x / 12)))) for t, x in ev]
    keep = {k: list(v) for k, v in a.extra.items()}
    b.finish(A2, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit
    a.build(A2, END, ORDER)
    assert {k: len(v) for k, v in a.extra.items()} == {k: len(v) for k, v in keep.items()}
    ORDER = order


def song_o():
    """O (646). Jordi over N (22 dec): "nee, hij is saai, nog steeds onsamenhangend, incompleet, vallen telkens noten weg en er
    ontstaan motieven die bijna meteen weer stoppen, aan de kale kant ook", "ik heb het gevoel dat er ideeen worden gepitched en
    meteen abandoned". Gemeten (drager/lijn_studie): N had 4,3 aanslagen per maat in het hoge register en 38% bijna lege maten,
    Battle! Trainer 6,7 en 4%, Mamallpa 13,8 en 2%: de roep speelt een maat en ligt dan een maat stil.
    Daarom eerst de melodie: zinnen van 8 maten die worden afgemaakt.
    Jordi over de climax van N: "het is gewoon dezelfde melodie, lijkt bijna langzamer in een iets andere toon", "niet dat die nog
    1 keer vol erin klapt en daarna overschakelt op een andere melodie die volledig als climax dient voor zo'n vette legendary
    fight met letterlijke goden".
    A2 thema (tot 20 s gelijk) | B thema doorgeschreven, vol | C tweede thema (strijkers + koor), fluiten in hoquetus | D opbouw,
    elke maat een trap hoger | K 0:51 het hoofdthema klapt er nog een keer vol in | T climax 0:57: een eigen melodie die nergens
    anders voorkomt (3+3+2, sprongen, strijkers nu hoog), gitaar, bas en pauken slaan het ritme mee | Q rust: het tweede thema
    zacht terug, dan het hoofdthema, loopt door naar A2."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_o', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_o', 160, [
        ('gtr', 29, 106, 64, 'ds'), ('rl', 34, 98, 30, 'ds'), ('rh', 36, 80, 98, 'ds'), ('mute', 32, 100, 44, 'ds'),
        ('koor', 52, 104, 64, 'ds'), ('str', 48, 92, 76, 'ds'), ('str2', 48, 86, 44, 'ds'), ('ira', 75, 100, 34, 'ds'),
        ('arca', 75, 98, 94, 'ds'), ('char', 25, 84, 88, 'ds'), ('pauk', 46, 112, 64, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'), ('chaj', 122, 44, 80, 'psg'), ('puls', 82, 52, 44, 'psg')])
    ORDER = ['drum', 'rl', 'rh', 'gtr', 'mute', 'bass', 'pauk', 'ira', 'str', 'str2', 'arca', 'koor', 'char', 'bombo']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    for part, t, v in (('rl', 0, 31), ('pauk', 0, 47), ('char', 0, 26), ('char', end, 25), ('chaj', 0, 123), ('chaj', a.t(4, 0), 122), ('gtr', end, 35), ('pauk', end, 46),
                       ('rl', end, 34)):
        a.cc(part, t, 'prog', v)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    a.tempo_changes = [(8, 172)]
    A2, B, C, D, K, T, Q = 8, 16, 24, 32, 36, 40, 52         # thema, vol, tweede thema, opbouw, thema klapt erin, climax (0:57), rust
    END = Q + 8
    BEND = {'gtr': [], 'rl': [], 'rh': []}

    def buig(part, bar, pos, van, duur, stappen=5):
        """Van `van` halve tonen naar 0 in `duur` 16en (slide of opgetrokken snaar)."""
        t0 = a.t(bar, pos)
        for k in range(stappen + 1):
            BEND[part].append((t0 + int(duur * F.S * k / stappen), van * (1 - k / stappen)))

    def riff(b0, lines, vel=108, kaal=()):
        """'E2:2' = open powerchord, 'm' = gedempte 16e op de laatst genoemde grondtoon van de maat, 'r:n' = rust.
        kaal = maten zonder kwint: daar speelt het blok de kwinten al (stemmen)."""
        for i, t in enumerate(lines):
            pos, ped = 0, None
            for tok in t.split():
                if tok == 'm':
                    b.n('mute', b0 + i, pos, 0.8, ped + 12, vel - (10 if pos % 2 else 2))
                    pos += 1
                    continue
                nm, d = tok.split(':')
                d = int(d)
                if nm != 'r':
                    x = p(nm)
                    ped = ped or x
                    v = vel + (8 if pos % 8 == 0 else 0)
                    b.n('rl', b0 + i, pos, d * 0.92, x + 12, v)
                    if i not in kaal:
                        b.n('rh', b0 + i, pos, d * 0.92, x + 7, v - 10)
                    if d >= 4 and pos == 0:
                        for part in ('rl', 'rh'):
                            buig(part, b0 + i, pos, -2, 0.8, 4)
                pos += d
            assert pos == 16, (pos, t)

    EM, EE = 'E2:2 m m G2:2 A2:2 B2:2 m m A2:2 G2:2', 'E2:4 m m E2:2 m m E2:2 G2:2 A2:2'
    CC, AM = 'C3:4 m m C3:2 m m C3:2 B2:2 G2:2', 'A2:2 m m C3:2 D3:2 E3:2 m m D3:2 C3:2'
    BAS = {'E': 'E1 E1 B1 E1 G1 E1 B1 G1', 'C': 'C2 C2 G1 C2 E2 D2 C2 B1', 'A': 'A1 A1 E2 A1 C2 A1 E2 C2',
           'B': 'B1 B1 F#1 B1 D2 B1 F#1 A1',
           'G': 'G1 G1 D2 G1 B1 D2 G2 D2', 'D': 'D2 D2 A1 D2 F#2 D2 A1 B1'}

    GR = {'E': 'E2', 'C': 'C3', 'G': 'G2', 'D': 'D3', 'A': 'A2', 'B': 'B2'}

    def slag(r, soort='vol'):
        """Een vast gitaarpatroon voor het hele nummer, alleen de grondtoon beweegt mee."""
        x = GR[r]
        return {'dicht': f'{x}:2 m m m m m m {x}:2 m m m m m m', 'vol': f'{x}:4 m m {x}:2 m m m m {x}:2 m m',
                'open': f'{x}:6 m m {x}:4 m m m m'}[soort]

    def motor(b0, roots, stop=(), snare=None, snel=False, kick=True):
        """Het ritme dat het hele nummer doorloopt: bas in achtsten, pauken in twee tonen (zoals Groudon), vaste drums."""
        for i, r in enumerate(roots):
            if i in stop:
                continue
            for k, nm in enumerate(BAS[r].split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
            lo, hi = {'E': ('E2', 'B2'), 'C': ('C2', 'G2'), 'A': ('A2', 'E2'), 'G': ('G2', 'D2'), 'D': ('D2', 'A2'), 'B': ('B1', 'F#2')}[r]
            for pos in range(0, 16, 2):
                b.n('pauk', b0 + i, pos, 1.2, p(hi if pos in (2, 8, 14) else lo), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if kick:
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                              ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            if snare is None or i in snare:
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def blok(b0, hoog, laag, vel=116, fluit=True):
        """Strijkers en fluiten samen, zelfde ritme, twee stemmen; fluiten een octaaf hoger."""
        b.mel(b0, hoog, ('str', 0, vel, 0), *([('ira', 12, vel - 4, 0)] if fluit else []))
        b.mel(b0, laag, ('str2', 0, vel - 6, 0), *([('arca', 12, vel - 10, 0)] if fluit else []))

    def crash(bar):
        b.hits('drum', bar, CRASH, [(0, 96)], 4)

    # A2: direct na de intro (Jordi, 22 dec: "wat begint op 23 sec mag meteen na de intro komen"); noot voor noot zoals L maat 16-19 (Jordi: "waar het juist wel weer werkt")
    riff(A2, ['E2:4 r:12', 'r:16', 'G2:4 r:12', 'r:16'], 100)
    for i, ch in enumerate(('Em', 'C', 'G', 'D')):
        b.ost(A2 + i, ch, [None, None, 1, None, 2, None, 1, None], 57, 92, ('char',), acc=(2,))
        for k, nm in enumerate(BAS['ECGD'[i]].split()):
            b.n('bass', A2 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
        for pos, v in ((0, 122), (8, 108)):
            b.n('pauk', A2 + i, pos, 1.6, p(('E2', 'C2', 'G2', 'D2')[i]), v)
        b.hits('drum', A2 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in (0, 3, 6, 10, 11)])
        b.hits('drum', A2 + i, SNARE, [(4, 112), (12, 114)])
        b.shake(A2 + i)
    b.mel(A2, ['E4:8 G4:8', 'G4:4 E4:4 C4:8', 'D4:8 G4:8', 'F#4:4 A4:4 D4:8'], ('str', 0, 92, 0))
    b.mel(A2, F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8'], ('ira', 0, 116, 0), ('koor', -12, 100, 0))
    crash(A2)
    # daarna neemt het ensemble over: strijkers de roep laag, fluiten alleen een kort antwoord in twee stemmen
    riff(A2 + 4, ['E2:4 r:12', CC, 'A2:4 r:12', 'D3:4 r:12'], 104, kaal=(0, 2, 3))
    motor(A2 + 4, 'ECAD')
    b.mel(A2 + 4, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:4 r:12', 'C5:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'F#5:4 E5:2 D5:2 F#5:2 G5:2 A5:4'], ('str', 0, 116, 0))
    b.mel(A2 + 4, ['B3:4 D4:2 E4:2 E4:4 E4:2 D4:2', 'C4:4 r:12', 'A4:8 C5:8', 'A4:8 D5:8'], ('str2', 0, 104, 0))
    b.mel(A2 + 6, ['C5:4 D5:2 E5:2 G5:4 E5:2 D5:2', 'F#5:4 E5:2 D5:2 F#5:2 G5:2 A5:4'], ('ira', 0, 112, 0))
    for i in (1,):
        b.mel(A2 + 4 + i, ['r:6 G5:2 r:2 A5:2 G5:2 E5:2'], ('ira', 0, 112, 0))
        b.mel(A2 + 4 + i, ['r:6 E5:2 r:2 E5:2 D5:2 B4:2'], ('arca', 0, 104, 0))

    def lijn(b0, regels, vel=112, fluit=True, koor=False):
        """De melodie, altijd door dezelfde groep: fluiten, strijkers een octaaf lager, tweede stem een terts eronder."""
        b.mel(b0, regels, ('str', -12, vel + 4, 0), ('str2', -12, vel - 8, 2), *([('ira', 0, vel, 0)] if fluit else []),
              *([('koor', -12, vel - 8, 0)] if koor else []))

    MIN = 'E A B F# G#'.split()                              # mineur; C, D en G krijgen een kwint waar mineur de septiem heeft

    def loop(b0, roots, vel=94, hoog=False, gitaar=True):
        """Het loopje: noten en ritme van onze eigen riff EM (E . e e G A B e e A G), alleen de grondtoon beweegt. Alleen de
        werkwijze komt van Deoxys, geen noten (Jordi: "niet kopieren he, ons ritme aanhouden")."""
        for i, r in enumerate(roots):
            lo = F.place(p(r + '4') % 12, 48)
            t = [lo + o for o in ((0, 3, 5, 7) if r in MIN else (0, 2, 4, 7))]
            for pos, k in zip((0, 2, 3, 4, 6, 8, 10, 11, 12, 14), (0, 0, 0, 1, 2, 3, 0, 0, 2, 1)):
                if gitaar:
                    b.n('mute', b0 + i, pos, 0.8, t[k], vel + (12 if pos in (0, 8) else 0))
                b.n('puls', b0 + i, pos, 0.8, t[k] + (12 if hoog else 0), vel)

    def drijf(b0, roots, bas=True, drums='vol', pauk=range(0, 16, 2)):
        """Vaste bas, pauken en drums onder het loopje."""
        for i, r in enumerate(roots):
            lo, pl = F.place(p(r + '4') % 12, 28), F.place(p(r + '4') % 12, 36)
            for k, o in enumerate((0, 0, 12, 0, 0, 10, 12, 7) if r in MIN else (0, 0, 12, 0, 0, 7, 12, 7)):
                if bas:
                    b.n('bass', b0 + i, k * 2, 1.7, lo + o, 118 if k in (0, 3, 6) else 104)
            for pos in pauk:
                b.n('pauk', b0 + i, pos, 1.2, pl + (7 if pos in (2, 8, 14) else 0), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if drums:
                kick = (0, 2, 3, 6, 8, 10, 11, 14) if drums == 'snel' else (0, 3, 6, 10, 11)
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in kick])
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def figuur(b0, roots, vel=92, lo=64):
        """Doorlopend figuur in achtsten op de PSG (kost geen stem): akkoordtonen op en neer, zoals het klavecimbel van de Regi's."""
        for i, r in enumerate(roots):
            ch = {'E': 'Em', 'A': 'Am', 'B': 'Bm'}.get(r, r)
            t = sorted(F.place(q, lo) for q in ({'Bm': (11, 2, 6)}.get(ch) or CHORD[ch][1][:3]))
            t += [x + 12 for x in t]
            for k, o in enumerate((0, 1, 2, 3, 4, 3, 2, 1) if i % 2 == 0 else (0, 2, 1, 3, 2, 4, 3, 2)):
                b.n('puls', b0 + i, k * 2, 1.6, t[o], vel + (12 if k % 4 == 0 else 0))

    def hoquet(b0, roots, vel=100):
        """Zampona's om en om, achtsten, akkoordtonen."""
        for i, r in enumerate(roots):
            ch = {'E': (4, 7, 11), 'A': (9, 0, 4), 'B': (11, 2, 6), 'C': (0, 4, 7), 'D': (2, 6, 9), 'G': (7, 11, 2)}[r]
            t = sorted(F.place(q, 71) for q in ch)
            for k, o in enumerate((0, 1, 2, 1, 0, 2, 1, 2)):
                b.n(('ira', 'arca')[k % 2], b0 + i, k * 2, 1.5, t[o], vel + (10 if k in (0, 3, 6) else 0))

    figuur(A2 + 4, 'ECAD', 84)
    # B: het thema doorgeschreven, geen stilstaande maten
    TH = ['E5:4 G5:2 A5:2 B5:4 A5:2 G5:2', 'E5:6 D5:2 E5:4 G5:4', 'B5:6 A5:2 G5:4 A5:2 B5:2', 'A5:6 G5:2 F#5:4 D5:4',
          'E5:4 G5:2 A5:2 B5:4 A5:2 G5:2', 'G5:6 A5:2 G5:4 E5:4', 'A5:4 G5:2 E5:2 G5:4 E5:2 D5:2', 'D5:4 F#5:4 A5:4 G5:2 F#5:2']
    b.mel(B, TH, ('ira', 0, 116, 0), ('str', -12, 118, 0))
    b.mel(B, ['B3:16', 'C4:16', 'D4:16', 'D4:8 F#4:8', 'E4:16', 'E4:16', 'E4:16', 'F#4:16'], ('str2', 0, 100, 0))
    riff(B, [slag(r) for r in 'ECGDECAD'], 108, kaal=range(8))
    motor(B, 'ECGDECAD')
    figuur(B, 'ECGDECAD')
    crash(B)
    crash(B + 4)
    b.roll(B + 7, 12, 78)
    # C: tweede thema, gepunteerd ritme; strijkers en koor zingen, de fluiten houden het figuur gaande
    T2 = ['G5:6 E5:2 G5:4 A5:4', 'F#5:6 E5:2 D5:4 A4:4', 'G5:6 F#5:2 E5:4 B4:4', 'E5:4 F#5:4 G5:4 A5:4',
          'G5:6 E5:2 G5:4 B5:4', 'A5:6 G5:2 F#5:4 A5:4', 'B5:6 A5:2 F#5:4 D5:4', 'F#5:4 E5:4 F#5:4 A5:4']
    b.mel(C, T2, ('str', -12, 122, 0), ('koor', -12, 104, 0))
    hoquet(C, 'CDEECDBB')
    riff(C, [slag(r, 'open') for r in 'CDEECDBB'], 104, kaal=range(8))
    motor(C, 'CDEECDBB')
    figuur(C, 'CDEECDBB', 84)
    crash(C)
    b.roll(C + 7, 8, 68)
    # D: opbouw uit de kop van het thema: elke maat een trap hoger, dan in achtsten
    b.mel(D, ['A4:4 C5:2 D5:2 E5:4 D5:2 C5:2', 'B4:4 D5:2 E5:2 F#5:4 E5:2 D5:2', 'C5:2 E5:2 G5:2 E5:2 G5:2 B5:2 G5:2 E5:2',
              'D5:2 F#5:2 A5:2 F#5:2 A5:2 A5:2 A5:2 A5:2'], ('ira', 0, 110, 0), ('str', -12, 116, 0))
    b.mel(D, ['E4:16', 'F#4:16', 'G4:16', 'A4:16'], ('str2', 0, 100, 0))
    riff(D, [slag(r, 'dicht') for r in 'AB'] + [f'{GR[r]}:2 m m ' * 4 for r in 'CD'], 106, kaal=range(4))
    motor(D, 'AB')
    motor(D + 2, 'CD', snel=True)
    figuur(D, 'ABCD')
    crash(D)
    b.roll(D + 3, 0, 56)
    # K: het hoofdthema nog een keer, iedereen erop
    b.mel(K, TH[:3] + ['A5:6 G5:2 F#5:4 B5:4'], ('ira', 0, 120, 0), ('str', -12, 124, 0), ('koor', -12, 108, 0))
    riff(K, [slag(r) for r in 'ECGD'], 114, kaal=range(4))
    motor(K, 'ECGD', snel=True)
    figuur(K, 'ECGD', 96)
    crash(K)
    crash(K + 2)
    b.roll(K + 3, 8, 70)
    # T: de climax. Eigen melodie, eigen ritme (6+6+4), eigen kleur; niets hiervan komt elders voor
    TOP = ['E5:6 G5:6 C6:4', 'A5:6 F#5:6 A5:4', 'B5:12 G5:2 A5:2', 'B5:6 A5:6 G5:4', 'E5:6 G5:6 C6:4', 'A5:6 B5:6 D6:4',
           'D6:6 B5:6 F#5:4', 'G5:10 F#5:2 E5:4', 'C6:6 B5:6 A5:4', 'G5:6 A5:6 C6:4', 'D6:6 A5:6 F#5:4', 'B5:6 B5:6 B5:4']
    AK = 'CDEGCDBEACDB'
    b.mel(T, TOP, ('str', 0, 124, 0), ('koor', -12, 118, 0))
    b.mel(T, ['G4:16', 'A4:16', 'B4:16', 'B4:16', 'G4:16', 'A4:16', 'B4:16', 'B4:16', 'A4:16', 'G4:16', 'A4:16', 'F#4:16'], ('str2', 0, 104, 0))
    hoquet(T, AK[:8], 96)
    b.mel(T + 8, TOP[8:], ('ira', -12, 118, 0))
    riff(T, [f'{GR[r]}:6 {GR[r]}:6 {GR[r]}:4' for r in AK], 116, kaal=range(12))
    figuur(T, AK, 96)
    for i, r in enumerate(AK):
        lo, pl = F.place(p(r + '4') % 12, 28), F.place(p(r + '4') % 12, 36)
        for k in range(8):
            b.n('bass', T + i, k * 2, 1.7, lo + (12 if k in (2, 5, 7) else 0), 120 if k in (0, 3, 6) else 102)
        for pos, v in ((0, 124), (6, 116), (12, 116), (14, 100)):
            b.n('pauk', T + i, pos, 1.6, pl, v)
        b.hits('drum', T + i, KICK, [(0, 118), (2, 92), (6, 114), (8, 96), (12, 114), (14, 96)])
        b.hits('drum', T + i, SNARE, [(4, 114), (10, 100), (12, 116)])
        b.shake(T + i)
    for k in (0, 2, 4, 6, 8, 10):
        crash(T + k)
    b.roll(T + 11, 8, 74)
    # Q: rust. Het tweede thema komt zacht terug, daarna de kop van het hoofdthema; loopt zonder stop door naar A2
    b.mel(Q, T2[:4], ('ira', 0, 102, 0))
    b.mel(Q, ['E4:16', 'F#4:16', 'G4:16', 'B4:16'], ('str', 0, 92, 0))
    b.mel(Q + 4, ['E5:4 G5:2 A5:2 G5:4 E5:2 D5:2', 'E5:6 D5:2 C5:4 E5:4', 'G5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'F#5:4 G5:4 A5:4 F#5:4'],
          ('ira', 0, 110, 0), ('str', -12, 112, 0))
    b.mel(Q + 4, ['C4:16', 'C4:16', 'E4:16', 'D4:16'], ('str2', 0, 96, 0))
    riff(Q, [slag(r, 'dicht') for r in 'CDEEACED'], 94, kaal=range(8))
    motor(Q, 'CDEE', snare=(), kick=False)
    motor(Q + 4, 'ACED')
    figuur(Q, 'CDEEACED', 88)
    crash(Q)
    b.roll(END - 1, 8, 68)
    for part, ev in BEND.items():
        a.extra[part] += [(0, F.mido.Message('control_change', control=20, value=12)), (0, F.mido.Message('pitchwheel', pitch=0))]
        a.extra[part] += [(t, F.mido.Message('pitchwheel', pitch=max(-8192, round(8192 * x / 12)))) for t, x in ev]
    keep = {k: list(v) for k, v in a.extra.items()}
    b.finish(A2, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit
    a.build(A2, END, ORDER)
    assert {k: len(v) for k, v in a.extra.items()} == {k: len(v) for k, v in keep.items()}
    ORDER = order


def song_p():
    """P (650). De melodie is van Jordi: geneuried (docs/concept/muziek/neurie/neurie_realm_trio.ogg, 22 dec), omgezet met neurie.py; hij
    zat precies op 172 bpm. Vier regels van vier maten: E G A B A G E | hoge E, dan 6+6+4 omlaag naar F# | als regel 1 maar hoger
    (C), slot F# G | hoge E, E B G, slot op de HOGE F#. Daarna zijn percussiestuk: elke tel DRIE slagen (zestienden 0 1 2; in ronde 1 miste de
    derde: "trager tempo dan ik in gedachten had (tonen weggevallen?)"), dan een oplopende reeks achtsten, dan een op dezelfde toon, aan het eind een klim B C D E in halve noten.
    Over O: "tot aan 20 sec is alles perfect"; "tot aan 45 sec gaat het opeens alle kanten op"; het ritme van 0:45 "had graag die wat
    langer gewild"; hoofdthema "nog net niet hard genoeg" en "aan de melancholische kant"; "Rond 1:07 is wel een tof moment"; de
    climax niet "het idee dat je krijgt bij dat deoxys stuk".
    A2 thema 16 maten | P percussie | trom die steeds sneller gaat | K 0:45 het hele thema nog een keer, krachtiger, met fluiten die een eigen
    deuntje spelen (Jordi: "een partij krachtiger en wat meer ondersteuning van andere deuntjes die niet per se het zelfde meespelen") | T 1:08
    climax: ook van Jordi (zie bij T; eerste clip neurie_realm_trio_climax.ogg was een voorloper), een melodie in kwarten.
    Zijn eigen percussieritme hakt eronder door.
    Q rust: het thema zacht terug."""
    global ORDER
    order = ORDER
    b = Band('vs_trio_p', 160, 16, [4, 6, 7, 9, 11, 0, 2])
    a = b.a = Arr('vs_trio_p', 160, [
        ('gtr', 29, 106, 64, 'ds'), ('rl', 34, 98, 30, 'ds'), ('rh', 36, 80, 98, 'ds'), ('mute', 32, 100, 44, 'ds'),
        ('koor', 52, 104, 64, 'ds'), ('str', 48, 92, 76, 'ds'), ('str2', 48, 86, 44, 'ds'), ('ira', 75, 100, 34, 'ds'),
        ('arca', 75, 98, 94, 'ds'), ('char', 25, 84, 88, 'ds'), ('pauk', 46, 112, 64, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('drum', 127, 106, 64, 'drum'), ('bombo', 127, 110, 60, 'drum'), ('chaj', 122, 44, 80, 'psg'), ('puls', 82, 52, 44, 'psg')])
    ORDER = ['drum', 'rl', 'rh', 'bass', 'str', 'gtr', 'arca', 'pauk', 'ira', 'koor', 'str2', 'mute', 'char', 'bombo']
    old, orig = {}, Arr.build
    Arr.build = lambda self, *x, **k: old.update(self.parts)
    F.trio()
    Arr.build = orig
    end = a.t(8, 0)
    for o, nw in {'zamp': 'ira', 'zamp2': 'arca', 'lead': 'gtr', 'strum': 'char', 'rl': 'rl', 'bass': 'bass', 'kick': 'drum',
                  'snare': 'drum', 'bombo': 'bombo', 'chaj': 'chaj'}.items():
        a.parts[nw] += [list(e) for e in old[o] if e[0] < end]
    # geneuried thema (16 maten), percussie (3 lijnen van 2 maten + terugweg van 2), thema klapt erin, climax, rust
    A2, L3, P, K, T, Q = 8, 16, 24, 32, 48, 64
    for part, t, v in (('rl', 0, 31), ('pauk', 0, 47), ('char', 0, 26), ('char', end, 25), ('ira', a.t(T, 0), 60), ('ira', a.t(Q, 0), 75), ('mute', a.t(T, 0), 49), ('mute', a.t(Q, 0), 32), ('rh', a.t(T, 0), 117), ('arca', a.t(P, 0), 60), ('arca', a.t(K, 0), 75), ('rh', a.t(Q, 0), 36), ('char', a.t(P, 0), 26), ('char', a.t(Q, 0), 25), ('ira', a.t(K, 0), 60),  ('ira', a.t(K + 8, 0), 75), ('chaj', 0, 123), ('chaj', a.t(4, 0), 122), ('gtr', end, 49), ('arca', a.t(T, 0), 48), ('arca', a.t(Q, 0), 75), ('pauk', end, 46),
                       ('rl', end, 34)):
        a.cc(part, t, 'prog', v)
    for part, v0, v1 in (('str', 92, 110),):          # climax: de melodie duidelijk boven de band
        for t, v in ((0, v0), (end, v0), (a.t(T, 0), v1), (a.t(Q, 0), v0)):
            a.cc(part, t, 7, v)
    for t, v in ((0, 84), (end, 84), (a.t(P, 0), 112), (a.t(K, 0), 84), (a.t(Q, 0), 84)):          # charango voorop in het percussiestuk
        a.cc('char', t, 7, v)
    # toms van de climax
    for t, v in ((a.t(T, 0), 112), (a.t(Q, 0), 80)):
        a.cc('rh', t, 7, v)
    for t, v in ((0, 110), (end, 110), (a.t(P, 0), 124), (a.t(T, 0), 108)):
        a.cc('bombo', t, 7, v)
    for t, v in ((0, 112), (a.t(P, 0), 124), (a.t(K, 0), 112)):
        a.cc('pauk', t, 7, v)
    a.parts['chaj'] += [[0, a.t(3, 12), 60, 76]]
    # ronde 10: geen tempowisselingen in de climax ("nu vertraagt het tempo ipv dat de akkoorden langer vast gehouden worden"); de tonen liggen aan (breed)
    a.tempo_changes = [(8, 172)]
    END = Q + 8
    BEND = {'gtr': [], 'rl': [], 'rh': []}

    def buig(part, bar, pos, van, duur, stappen=5):
        """Van `van` halve tonen naar 0 in `duur` 16en (slide of opgetrokken snaar)."""
        t0 = a.t(bar, pos)
        for k in range(stappen + 1):
            BEND[part].append((t0 + int(duur * F.S * k / stappen), van * (1 - k / stappen)))

    def riff(b0, lines, vel=108, kaal=()):
        """'E2:2' = open powerchord, 'm' = gedempte 16e op de laatst genoemde grondtoon van de maat, 'r:n' = rust.
        kaal = maten zonder kwint: daar speelt het blok de kwinten al (stemmen)."""
        for i, t in enumerate(lines):
            pos, ped = 0, None
            for tok in t.split():
                if tok == 'm':
                    b.n('mute', b0 + i, pos, 0.8, ped + 12, vel - (10 if pos % 2 else 2))
                    pos += 1
                    continue
                nm, d = tok.split(':')
                d = int(d)
                if nm != 'r':
                    x = p(nm)
                    ped = ped or x
                    v = vel + (8 if pos % 8 == 0 else 0)
                    b.n('rl', b0 + i, pos, d * 0.92, x + 12, v)
                    if i not in kaal:
                        b.n('rh', b0 + i, pos, d * 0.92, x + 7, v - 10)
                    if d >= 4 and pos == 0:
                        for part in ('rl', 'rh'):
                            buig(part, b0 + i, pos, -2, 0.8, 4)
                pos += d
            assert pos == 16, (pos, t)

    EM, EE = 'E2:2 m m G2:2 A2:2 B2:2 m m A2:2 G2:2', 'E2:4 m m E2:2 m m E2:2 G2:2 A2:2'
    CC, AM = 'C3:4 m m C3:2 m m C3:2 B2:2 G2:2', 'A2:2 m m C3:2 D3:2 E3:2 m m D3:2 C3:2'
    BAS = {'E': 'E1 E1 B1 E1 G1 E1 B1 G1', 'C': 'C2 C2 G1 C2 E2 D2 C2 B1', 'A': 'A1 A1 E2 A1 C2 A1 E2 C2',
           'B': 'B1 B1 F#1 B1 D2 B1 F#1 A1',
           'G': 'G1 G1 D2 G1 B1 D2 G2 D2', 'D': 'D2 D2 A1 D2 F#2 D2 A1 B1'}

    GR = {'E': 'E2', 'C': 'C3', 'G': 'G2', 'D': 'D3', 'A': 'A2', 'B': 'B2', 'F': 'F#2'}

    def slag(r, soort='vol'):
        """Een vast gitaarpatroon voor het hele nummer, alleen de grondtoon beweegt mee."""
        x = GR[r]
        return {'dicht': f'{x}:2 m m m m m m {x}:2 m m m m m m', 'vol': f'{x}:4 m m {x}:2 m m m m {x}:2 m m',
                'open': f'{x}:6 m m {x}:4 m m m m'}[soort]

    def motor(b0, roots, stop=(), snare=None, snel=False, kick=True):
        """Het ritme dat het hele nummer doorloopt: bas in achtsten, pauken in twee tonen (zoals Groudon), vaste drums."""
        for i, r in enumerate(roots):
            if i in stop:
                continue
            for k, nm in enumerate(BAS[r].split()):
                b.n('bass', b0 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
            lo, hi = {'E': ('E2', 'B2'), 'C': ('C2', 'G2'), 'A': ('A2', 'E2'), 'G': ('G2', 'D2'), 'D': ('D2', 'A2'), 'B': ('B1', 'F#2')}[r]
            for pos in range(0, 16, 2):
                b.n('pauk', b0 + i, pos, 1.2, p(hi if pos in (2, 8, 14) else lo), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if kick:
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in
                                              ((0, 2, 3, 6, 8, 10, 11, 14) if snel else (0, 3, 6, 10, 11))])
            if snare is None or i in snare:
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def blok(b0, hoog, laag, vel=116, fluit=True):
        """Strijkers en fluiten samen, zelfde ritme, twee stemmen; fluiten een octaaf hoger."""
        b.mel(b0, hoog, ('str', 0, vel, 0), *([('ira', 12, vel - 4, 0)] if fluit else []))
        b.mel(b0, laag, ('str2', 0, vel - 6, 0), *([('arca', 12, vel - 10, 0)] if fluit else []))

    def crash(bar):
        b.hits('drum', bar, CRASH, [(0, 96)], 4)

    # A2: direct na de intro (Jordi, 22 dec: "wat begint op 23 sec mag meteen na de intro komen"); noot voor noot zoals L maat 16-19 (Jordi: "waar het juist wel weer werkt")
    riff(A2, ['E2:4 r:12', 'r:16', 'G2:4 r:12', 'r:16'], 100)
    for i, ch in enumerate(('Em', 'C', 'G', 'D')):
        b.ost(A2 + i, ch, [None, None, 1, None, 2, None, 1, None], 57, 92, ('char',), acc=(2,))
        for k, nm in enumerate(BAS['ECGD'[i]].split()):
            b.n('bass', A2 + i, k * 2, 1.7, p(nm), 116 if k in (0, 3, 6) else 102)
        for pos, v in ((0, 122), (8, 108)):
            b.n('pauk', A2 + i, pos, 1.6, p(('E2', 'C2', 'G2', 'D2')[i]), v)
        b.hits('drum', A2 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in (0, 3, 6, 10, 11)])
        b.hits('drum', A2 + i, SNARE, [(4, 112), (12, 114)])
        b.shake(A2 + i)
    b.mel(A2, ['E4:8 G4:8', 'G4:4 E4:4 C4:8', 'D4:8 G4:8', 'F#4:4 A4:4 D4:8'], ('str', 0, 92, 0))
    b.mel(A2, F.TR_CALL[:2] + ['B5:6 A5:2 G5:4 A5:2 B5:2', 'F#5:8 A5:8'], ('ira', 0, 116, 0), ('koor', -12, 100, 0))
    a.parts['koor'] = [e for e in a.parts['koor'] if e[0] != a.t(A2, 0)]      # zoals in O: de pauk heeft hier de stem
    crash(A2)
    # daarna neemt het ensemble over: strijkers de roep laag, fluiten alleen een kort antwoord in twee stemmen
    riff(A2 + 4, ['E2:4 r:12', CC, slag('A', 'dicht'), slag('D', 'dicht')], 104, kaal=(0, 1, 2, 3))
    motor(A2 + 4, 'ECAD')
    b.mel(A2 + 4, ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E5:12 r:4', 'E5:6 D5:6 A4:4', 'F#5:16'], ('str', 0, 114, 0))     # slot hoog, als 0:33 maar minder hard (Jordi)
    b.mel(A2 + 6, ['E5:6 D5:6 A4:4', 'F#5:16'], ('koor', -12, 100, 0))
    b.mel(A2 + 4, ['B3:4 D4:2 E4:2 E4:4 E4:2 D4:2', 'C4:4 r:12', 'C4:16', 'D4:16'], ('str2', 0, 104, 0))
    b.mel(A2 + 6, ['A5:6 G5:6 E5:4', 'D5:14 r:2'], ('ira', 0, 104, 0))
    for i in (1,):
        b.mel(A2 + 4 + i, ['r:6 G5:2 r:2 A5:2 G5:2 E5:2'], ('ira', 0, 112, 0))
        b.mel(A2 + 4 + i, ['r:6 E5:2 r:2 E5:2 D5:2 B4:2'], ('arca', 0, 104, 0))

    def lijn(b0, regels, vel=112, fluit=True, koor=False):
        """De melodie, altijd door dezelfde groep: fluiten, strijkers een octaaf lager, tweede stem een terts eronder."""
        b.mel(b0, regels, ('str', -12, vel + 4, 0), ('str2', -12, vel - 8, 2), *([('ira', 0, vel, 0)] if fluit else []),
              *([('koor', -12, vel - 8, 0)] if koor else []))

    MIN = 'E A B F# G#'.split()                              # mineur; C, D en G krijgen een kwint waar mineur de septiem heeft

    def loop(b0, roots, vel=94, hoog=False, gitaar=True):
        """Het loopje: noten en ritme van onze eigen riff EM (E . e e G A B e e A G), alleen de grondtoon beweegt. Alleen de
        werkwijze komt van Deoxys, geen noten (Jordi: "niet kopieren he, ons ritme aanhouden")."""
        for i, r in enumerate(roots):
            lo = F.place(p(r + '4') % 12, 48)
            t = [lo + o for o in ((0, 3, 5, 7) if r in MIN else (0, 2, 4, 7))]
            for pos, k in zip((0, 2, 3, 4, 6, 8, 10, 11, 12, 14), (0, 0, 0, 1, 2, 3, 0, 0, 2, 1)):
                if gitaar:
                    b.n('mute', b0 + i, pos, 0.8, t[k], vel + (12 if pos in (0, 8) else 0))
                b.n('puls', b0 + i, pos, 0.8, t[k] + (12 if hoog else 0), vel)

    def drijf(b0, roots, bas=True, drums='vol', pauk=range(0, 16, 2)):
        """Vaste bas, pauken en drums onder het loopje."""
        for i, r in enumerate(roots):
            lo, pl = F.place(p(r + '4') % 12, 28), F.place(p(r + '4') % 12, 36)
            for k, o in enumerate((0, 0, 12, 0, 0, 10, 12, 7) if r in MIN else (0, 0, 12, 0, 0, 7, 12, 7)):
                if bas:
                    b.n('bass', b0 + i, k * 2, 1.7, lo + o, 118 if k in (0, 3, 6) else 104)
            for pos in pauk:
                b.n('pauk', b0 + i, pos, 1.2, pl + (7 if pos in (2, 8, 14) else 0), 120 if pos == 0 else 108 if pos in (6, 12) else 94)
            if drums:
                kick = (0, 2, 3, 6, 8, 10, 11, 14) if drums == 'snel' else (0, 3, 6, 10, 11)
                b.hits('drum', b0 + i, KICK, [(k, 112 if k in (0, 8) else 96) for k in kick])
                b.hits('drum', b0 + i, SNARE, [(4, 112), (12, 114)])
            b.shake(b0 + i)

    def figuur(b0, roots, vel=92, lo=64):
        """Doorlopend figuur in achtsten op de PSG (kost geen stem): akkoordtonen op en neer, zoals het klavecimbel van de Regi's."""
        for i, r in enumerate(roots):
            ch = {'E': 'Em', 'A': 'Am', 'B': 'Bm', 'F': 'F#m'}.get(r, r)
            t = sorted(F.place(q, lo) for q in ({'Bm': (11, 2, 6), 'F#m': (6, 9, 1)}.get(ch) or CHORD[ch][1][:3]))
            t += [x + 12 for x in t]
            for k, o in enumerate((0, 1, 2, 3, 4, 3, 2, 1) if i % 2 == 0 else (0, 2, 1, 3, 2, 4, 3, 2)):
                b.n('puls', b0 + i, k * 2, 1.6, t[o], vel + (12 if k % 4 == 0 else 0))

    def hoquet(b0, roots, vel=100):
        """Zampona's om en om, achtsten, akkoordtonen."""
        for i, r in enumerate(roots):
            ch = {'E': (4, 7, 11), 'A': (9, 0, 4), 'B': (11, 2, 6), 'C': (0, 4, 7), 'D': (2, 6, 9), 'G': (7, 11, 2)}[r]
            t = sorted(F.place(q, 71) for q in ch)
            for k, o in enumerate((0, 1, 2, 1, 0, 2, 1, 2)):
                b.n(('ira', 'arca')[k % 2], b0 + i, k * 2, 1.5, t[o], vel + (10 if k in (0, 3, 6) else 0))

    figuur(A2 + 4, 'ECAD', 84)

    def dicht(b0, roots, vel=106, snel=False, fig=92):
        """Het ritme van 0:45 uit O: gedempte zestienden + achtstenfiguur + motor."""
        riff(b0, [slag(r, 'dicht') for r in roots], vel, kaal=range(len(roots)))
        motor(b0, roots, snel=snel)
        figuur(b0, roots, fig)

    GAL = (0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14)                          # Jordi's percussieritme

    def galop(b0, roots, vel=112, pos=None, snare=True):
        """Bas, powerchord, pauken en trom slaan samen Jordi's ritme; gedempte gitaar vult de zestienden ertussen."""
        for i, r in enumerate(roots):
            ps = pos[i] if pos and pos[i] else GAL
            x, lo, pl = p(GR[r]), F.place(p(GR[r]) % 12, 28), F.place(p(GR[r]) % 12, 36)
            for q, k in enumerate(ps):
                d = min(2, (ps[q + 1] if q + 1 < len(ps) else 16) - k)
                op = k % 4 == 0 or d == 2 and ps[q - 1] != k - 1            # op de tel, of een losse achtste uit het loopje
                b.n('bass', b0 + i, k, d * 0.85, lo, vel + (6 if op else 0))
                b.n('pauk', b0 + i, k, 0.8, pl, vel + (8 if op else -4))
                if op:
                    b.n('rl', b0 + i, k, 1.8, x + 12, vel)
                else:
                    b.n('mute', b0 + i, k, 0.8, x + 12, vel)
            b.hits('drum', b0 + i, KICK, [(k, 120 if k % 4 == 0 else 106) for k in ps])
            if snare:
                b.hits('drum', b0 + i, SNARE, [(k, 114) for k in ps if k in (4, 12)])
            b.shake(b0 + i)

    # regel 3 en 4 van het thema; het ritme van 0:45 loopt hier al en gaat door
    # regel 3 is regel 1 opnieuw, op andere akkoorden (in ronde 1-2 ging hij omhoog naar C en eindigde op G: "gaat de toon ook een andere kant op")
    R1 = ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E4:6 D4:2 E4:8', 'B4:6 A4:2 G4:4 B4:4', 'F#4:16']
    R3 = R1
    R4 = ['E4:4 G4:2 A4:2 B4:4 G4:2 D5:2', 'E5:16', 'E5:6 B4:6 G4:4', 'F#5:16']
    b.mel(L3, R3 + R4, ('str', 0, 120, 0), ('koor', 0, 100, 0))
    b.mel(L3, R3, ('ira', 12, 112, 0))
    b.mel(L3 + 4, [R4[0].replace(' D5:2', ' B4:2')], ('ira', 12, 112, 0))
    b.mel(L3 + 5, ['G5:4 A5:2 B5:2 A5:4 G5:4', 'G5:6 G5:6 B5:4', 'A5:16'], ('ira', 0, 112, 0))
    b.mel(L3, ['G3:16', 'C4:16', 'B3:16', 'D4:16', 'B3:16', 'C4:8 G4:8', 'D4:16', 'A4:16'], ('str2', 0, 98, 0))
    dicht(L3, 'GAEDECGD')
    crash(L3)
    crash(L3 + 4)
    b.roll(L3 + 7, 8, 68)
    # P: Jordi's percussiestuk, ronde 6: "ik bedoel gewoon de percussie die al in het nummer zit, vanaf 5/6 sec vanaf het begin van de goedgekeurde
    # intro"; "die was ik aan het nadoen"; "ja die vond ik zo goed dat die in mn hoofd kwam en ik die dus wilde laten terugkeren in het nummer".
    # Dus intro maat 4-7: charango-galop (0 2 3 per tel, sample 26), bombo met rand, bas in achtsten met octaafsprong, ruis op de tegentel, gitaar op de
    # tel, en de Emerald-kick en -snare van maat 6. Regeleinden zoals hij ze voordeed, met de snareroffel van intro maat 7.
    # Ronde 8: "elke lijn percussie sluit af met een klein beetje akkoordprogressie"; de galop blijft op E, alleen de slagen aan het eind bewegen.
    # Ronde 9: "percussie sound is veranderd voor mijn gevoel, de gitaar wil de eerste lijn te snel afsluiten en het zou sws geen gitaar moeten zijn,
    # tweede lijn is goed, derde lijn kapt ook te snel af, dus 1 en 3 zijn iets te kort [...] en dan is het laatste stuk ook net iets te kort voordat
    # die terug gaat". Klank weer die van de intro (charango, bombo met rand, Emerald-kick en -snare; toms weg).
    # Ronde 11-12, nieuwe clips (neurie_kaal.py), "percussie klopt zo": elke lijn is precies 8 tellen, zes tellen galop en vier achtsten; drie lijnen
    # ("alleen de 3e lijn moet dus helemaal af zijn voordat je terug gaat"). In tellen vanaf P: lijnen op 0, 8 en 16, terugweg 24-31.
    TOM = 4                                                     # sc55_tom klinkt 4 halve tonen lager dan zijn toets (climax)

    def galop(van, tot):
        """Tu-du-dum op 0 1 2 van elke tel, alles op E, klank van intro maat 4-7."""
        for q in range(van, tot):
            m = q % 8                                            # tel binnen de lijn
            for o, vc in ((0, 118), (1, 90), (2, 106)):
                b.n('char', P, q * 4 + o, 0.5, p('E4'), vc)
                if o:
                    a.n('chaj', P, q * 4 + o, 0.5, 88, 60)
            b.n('bass', P, q * 4, 1.1, p('E1'), 112)
            b.n('bass', P, q * 4 + 2, 1.1, p('E1'), 98)
            b.hits('bombo', P, 39 if m % 2 == 0 else 40, [(q * 4, 120 if m % 2 == 0 else 80)], 1.8)
            b.hits('bombo', P, 40, [(q * 4 + 2, 86)], 0.8)
            b.hits('drum', P, SNARE if m % 2 else KICK, [(q * 4, 110)])

    # Slot van elke lijn op de percussie zelf (ronde 10: "instrumenten die teveel verschillen en te langzaam zijn"): dezelfde charango, bombo, bas en
    # trom, vier achtsten op Jordi's tonen.
    for lijn, tonen in enumerate(('E4 E4 D4 B3', 'E4 F#4 G4 A4', 'E4 E4 D4 A3')):
        galop(lijn * 8, lijn * 8 + 6)
        for q, nm in enumerate(tonen.split()):
            k = lijn * 32 + 24 + q * 2
            b.n('char', P, k, 1.5, p(nm), 120)
            b.n('bass', P, k, 1.5, p(nm) - 24, 116)
            b.hits('bombo', P, 39, [(k, 120)], 1.8)
            b.hits('drum', P, SNARE, [(k, 104 + 4 * q)])
    crash(P)
    # terugweg: B en C rollend, D, dan E, het thema in; geen fluiten, geen gitaar. Ronde 14 (Jordi: "bij 45 sec [...] daar blijft die net iets te lang
    # halen, en die afsluitende drums mogen daarom overlappen en iets eerder inzetten"): E twee tellen in plaats van zes, versnelling al onder de D
    for h, d, nm, terts in ((96, 8, 'B3', 'D4'), (104, 8, 'C4', 'E4'), (112, 6, 'D4', 'F#4'), (120, 8, 'E4', 'G4')):
        v = 108 + (h - 96) // 2
        for part, nt, vv in (('str', p(nm), v), ('str2', p(nm) + 12, v - 6), ('arca', p(terts if h == 120 else nm), v), ('koor', p(terts), v - 8), ('bass', p(nm) - 24, v)):
            b.n(part, P, h, d * (0.8 if h == 112 else 0.95), nt, vv)
        if h < 112:
            for k in range(8):
                b.n('pauk', P, h + k, 0.7, p(nm) - 24, 88 + h - 96 + 2 * k)
                b.hits('drum', P, SNARE, [(h + k, 56 + 2 * (h - 96 + k))], 0.7)
        else:
            b.n('pauk', P, h, 3, p(nm) - 24, 118)
            b.hits('drum', P, CRASH, [(h, 90)], 3)
            b.hits('bombo', P, 39, [(h, 120)], 1.8)
    for q, k in enumerate((112, 116, 118, 120, 121, 122, 123, 124, 124.5, 125, 125.5, 126, 126.5, 127, 127.5)):
        b.hits('drum', P, SNARE, [(k, 76 + 3 * q)], 0.45 if k >= 124 else 0.8)
        if k % 1 == 0 and k not in (112, 120):          # daar slaat de pauk al met het akkoord mee
            b.n('pauk', P, k, 0.8, (p('D2') if k % 4 == 0 else p('A1')) if k < 120 else p('E2') if k % 4 == 0 else p('B1'), 88 + 2 * q)
    # K: het hele geneuriede thema, na een korte stilte, zo sterk mogelijk; strijkers samen op de melodie
    R2 = ['E4:4 G4:2 A4:2 B4:4 A4:2 G4:2', 'E5:16', 'E5:6 D5:6 A4:4', 'F#4:16']
    b.mel(K, R1 + R2 + R3 + R4, ('str', 0, 127, 0), ('str2', 0, 118, 0))
    # tegendeuntje: hoorns, een octaaf lager dan de fluiten van ronde 1-2 ("heel irritant fluitje op 46 sec"), beweegt waar de melodie stilligt en ligt stil waar die beweegt
    b.mel(K, ['B5:12 r:4', 'r:8 G5:2 A5:2 B5:2 A5:2', 'G5:12 r:4', 'r:4 A5:2 F#5:2 A5:2 B5:2 A5:2 F#5:2',
              'G5:12 r:4', 'r:4 G5:2 A5:2 B5:2 A5:2 G5:2 E5:2', 'C5:12 r:4', 'r:4 D5:2 F#5:2 A5:2 F#5:2 A5:2 B5:2'], ('ira', -12, 118, 0))
    # tweede helft: zampona's om en om in achtsten, koor eronder in lange tonen
    hoquet(K + 8, 'GAEDECGD', 100)
    b.mel(K + 8, ['G4:16', 'E4:16', 'G4:16', 'F#4:16', 'G4:16', 'G4:16', 'B4:16', 'A4:16'], ('koor', 0, 112, 0))
    dicht(K, 'ECGDECADGAEDECGD', 122, True, 104)
    for k in range(0, 16, 4):
        crash(K + k)
    b.roll(K + 7, 12, 84)
    b.roll(K + 15, 8, 72)
    # T: climax, melodie van Jordi (neurie_realm_trio_climax_2.ogg geneuried, _fluit.ogg gefloten; samen bepalen ze de tonen):
    # E- D E | D B D B- | G A B | A G F# E | E- F# G | F# D G E- | E! en door (brug van
    # Claude, in ronde 3 eruit); dan opnieuw, en de laatste vier maten
    # een terts hoger ("ik probeerde aan het einde ook te verhogen, maar mijn stem is aan de lage kant"), slot klimt.
    # "aan het einde van de maat versnelt de percussie, maar moet de melodie niet stoppen, maar dat kan ik eenstemmig natuurlijk niet nadoen".
    # Ronde 3 ("de climax herken ik niet goed terug"): de tonen klopten met zijn clips, maar de begeleiding lag eroverheen. Nu zingt het koor de
    # melodie mee met strijkers en hoorns, ligt het snelle figuur erboven, en zijn de eigen noten van Claude eruit: op de slagen houdt de melodie
    # zijn slottoon aan (E, tweede keer B) in plaats van een nieuw loopje.
    # Ronde 11-12, nieuwe clips: de eerste toon duurt drie tellen ("climax met 3 tellen"), en de slottoon van elke helft ligt aan een stuk. De frase is
    # dan 17 + 7 tellen, dus de slottoon begint precies op maat 6, waar de drums de lijn afsluiten. (toon, tellen)
    def rij_(t):
        return [(n, float(d)) for n, d in (x.split(':') for x in t.split())]
    C1 = rij_('E5:3 D5:1 E5:1 D5:1 B4:1 D5:1 B4:2 G4:1 A4:1 B4:1 A4:1 G4:1 F#4:1 E4:1')
    # Ronde 13 ("tussen 10 en 12 sec blijft die iets te lang in dezelfde toon hangen"): in zijn clip ligt de E 5,6 tellen, dan drie korte tonen
    # (F# D F#) en dan pas de herhaling. Stond: E 8 tellen en dan nog eens 3.
    C2 = rij_('E5:2 F#5:1 G5:1 F#5:1 E5:1 G5:1 E5:6 F#5:.5 D5:.5 F#5:1')
    C3 = rij_('G5:3 G5:1 G5:.5 A5:.5 F#5:1 G5:1 G5:8')
    # Ronde 5: Jordi over de kale melodie: "climax melodie dat is hem! Je had hem dus wel, maar hoezo kwam dit niet naar voren?" Ronde 6: "komt de
    # melodie nu weer niet meer naar voren [...] en de drums sluiten ook niet goed aan op het ritme". Gemeten (stemmeting.py): hoorns een octaaf
    # lager en het snelle figuur namen in de tweede helft 5-10 dB weg. Nu: strijkers dubbel en trompet op PRECIES dezelfde toon, niets in dat
    # register ernaast, en eronder het introritme (rechte achtsten met de galop van de charango), dat met de kwarten van de melodie meeloopt.
    # Ronde 8, Jordi over de lagen van ronde 7: "bij de climax zou vanaf 9 seconden er dus meer drums in moeten komen om de lijn af te sluiten, de
    # galop moet niet in de climax want leidt af". Dus: melodie, rechte bas, kick en snare op de tellen; geen charango, geen bombo met rand, geen ruis.
    # str2 speelt exact hetzelfde: dezelfde klank als de goedgekeurde kale melodie, alleen luider (climax was zachter dan het thema)
    for part, v in (('str', 122), ('str2', 100)):          # volle lengte, elke toon klinkt door tot de volgende
        tel = 0
        for nm, d in C1 + C2 + C1 + C3:
            b.n(part, T, tel * 4, d * 4, p(nm), v)
            tel += d
        assert tel == 64
    # Ronde 13 ("misschien kunnen de 3e en 4e lijn in de volledige climax nog wat instrumentale backing gebruiken, om het episch te maken"): vanaf de
    # herhaling hoorns en koor in lange tonen en lage strijkers in achtsten, allemaal onder de melodie (E3-C4), zodat die voorop blijft.
    for m, (h, k, w) in enumerate([('E3', 'B3', 'E3 E3 B3 E3 G3 E3 B3 E3')] * 4 + [('E3', 'C4', 'E3 E3 C4 E3 G3 E3 C4 E3')] * 2 + [('G3', 'B3', ''), ('E3', 'B3', '')]):
        v = 66 + 3 * m          # gemeten (mel.py): op 88 zakte de melodie van 90 naar 65 procent
        o = 4 if m == 0 else 0          # maat 8: een tel later, de eerste toon van de melodie heeft daar alle stemmen nodig
        b.n('ira', T + 8 + m, o, 15.5 - o, p(h), v)
        b.n('koor', T + 8 + m, o, 15.5 - o, p(k), v)
        for q, nm in enumerate(w.split()):
            b.n('mute', T + 8 + m, q * 2, 1.4, p(nm), 52 + 2 * m + (12 if q % 4 == 0 else 0))
    # "vanaf 17 sec lijken er ook wat hogere tonen weg zijn gevallen": gemeten was er niets weg; de laatste regel krijgt de melodie een octaaf hoger erbij
    # ("ik probeerde aan het einde ook te verhogen, maar mijn stem is aan de lage kant").
    tel = 17 + 32
    for nm, d in C3:
        b.n('arca', T, tel * 4, d * 4, p(nm) + 12, 88)          # op arca: die gaat bij stemgebrek voor hoorn, koor en str2
        tel += d
    for bar, v, v2 in ((7.5, 124, 96), (8, 118, 90), (14, 120, 88), (14.5, 123, 90), (15, 126, 92)):          # slottoon zwelt aan, door de drums heen
        a.cc('str', a.t(T, 0) + int(bar * 16 * F.S), 7, v)
        a.cc('str2', a.t(T, 0) + int(bar * 16 * F.S), 7, v2)
    a.cc('str2', a.t(Q, 0), 7, 86)
    for i in range(16):
        for k in range(0, 16, 2):
            b.n('bass', T + i, k, 1.1, p('E1') + 12 * (k % 8 == 6), 104 if k % 4 == 0 else 90)
        if i % 8 < 6:
            b.hits('drum', T + i, KICK, [(0, 108), (8, 104)])
            b.hits('drum', T + i, SNARE, [(4, 104), (12, 104)])
    # Afsluiting van de lijn (9-11 s en 20-22 s), melodie houdt zijn slottoon. Ronde 9: "de drum fill vult hem niet helemaal perfect". Zijn slagen uit
    # clip 2: klap op tel 9, klap op tel 11, dan per tel een steeds dichtere roffel. Nu zonder gaten ertussen: achtsten, zestienden, tweeendertigsten,
    # toms op elke achtste mee omlaag, klappen (kick, snare, pauk) op 4, 12, 16, 20, 24 en 28.
    for b0, slot in ((T + 6, False), (T + 14, True)):
        rij = [2, 4, 6, 8, 9, 10, 11] + list(range(12, 20)) + [20 + k / 2 for k in range(24)]
        for q, t in enumerate(rij):
            klap = t in (4, 12, 16, 20, 24, 28)
            b.hits('drum', b0 + int(t // 16), SNARE, [(t % 16, min(127, round((122 if klap else 80) + (6 if klap else 40) * q / len(rij))))], 0.45 if t >= 20 else 0.8)
            if klap:
                b.hits('drum', b0 + int(t // 16), KICK, [(t % 16, 116)])
                b.n('pauk', b0 + int(t // 16), t % 16, 3, p('E2'), 100 + int(t) // 4)
            if t % (4 if slot else 2) == 0 and (slot or t < 24):          # laatste keer minder toms: daar houden hoorn, koor en de hoge laag de slottoon aan
                b.n('rh', b0 + int(t // 16), t % 16, 0.9, (64, 62, 59, 57, 55, 52, 50, 47)[int(t / 2) % 8 if t < 24 else int(t - 24)] + TOM, round((86 if slot else 96) + 18 * t / 32))
    for bar in (0, 8):
        b.hits('drum', T + bar, CRASH, [(0, 92)], 4)
    # hoog, snel figuur heel zacht op de achtergrond vanaf 1:19 tot het eind van de climax (Jordi: "hoge achtergrond toon die snel speelt")
    for i in range(8):
        for k in range(16):
            b.n('gtr', T + 8 + i, k, 0.5, p('B5' if k % 2 == 0 else 'E6'), 38 + (6 if k % 4 == 0 else 0))
    # Q: rust: het geneuriede thema zacht, dezelfde melodie als regel 3 en 4; het ritme van 0:45 komt halverwege terug
    b.mel(Q, R3, ('ira', 12, 104, 0))
    b.mel(Q, ['D4:16', 'C4:16', 'B3:16', 'D4:16'], ('str', 0, 94, 0))
    riff(Q, [slag(r, 'open') for r in 'GAED'], 92, kaal=range(4))
    motor(Q, 'GAED', snare=(), kick=False)
    figuur(Q, 'GAED', 88)
    b.mel(Q + 4, R4[:3] + ['F#5:8 D5:8'], ('str', 0, 112, 0))
    b.mel(Q + 4, [R4[0].replace(' D5:2', ' B4:2')], ('ira', 12, 106, 0))
    b.mel(Q + 5, ['G5:4 A5:2 B5:2 A5:4 G5:4', 'G5:6 G5:6 B5:4', 'A5:8 F#5:8'], ('ira', 0, 106, 0))
    b.mel(Q + 4, ['B3:16', 'C4:16', 'D4:16', 'A4:16'], ('str2', 0, 96, 0))
    dicht(Q + 4, 'ECGD', 100)
    crash(Q)
    b.roll(END - 1, 8, 68)
    for part, ev in BEND.items():
        a.extra[part] += [(0, F.mido.Message('control_change', control=20, value=12)), (0, F.mido.Message('pitchwheel', pitch=0))]
        a.extra[part] += [(t, F.mido.Message('pitchwheel', pitch=max(-8192, round(8192 * x / 12)))) for t, x in ev]
    a.breed = {'char': (a.t(P, 0), 0), 'str': (a.t(T, 0), 0), 'str2': (a.t(T, 0), 0), 'arca': (a.t(T, 0), 0), 'gtr': (end, 6)}   # tonen aanhouden (Jordi: "tonen weg te vallen")
    a.tails = {'gtr': lambda s, d: 6 if s >= end else d, **{k: (lambda s, d, w=w: w if a.t(T, 0) <= s < a.t(Q, 0) else d) for k, w in
                                                               {'arca': 24, 'mute': 5, 'ira': 15, 'rh': 29}.items()}}          # uitklinktijd van de klank die daar speelt
    keep = {k: list(v) for k, v in a.extra.items()}
    b.finish(A2, END)
    a.strict = True                                          # tweede keer: wat wegviel is eruit
    a.build(A2, END, ORDER)
    assert {k: len(v) for k, v in a.extra.items()} == {k: len(v) for k, v in keep.items()}
    ORDER = order


SONGS = {'p': song_p, 'o': song_o, 'n': song_n, 'm': song_m, 'l': song_l, 'k': song_k, 'j': song_j, 'i': song_i, 'h': song_h, 'g': song_g, 'f': song_f, 'a': song_a, 'b': song_b, 'c': song_c, 'kern': song_kern, 'd': song_d, 'e': lambda: song_d(heel=True)}
if __name__ == '__main__':
    for k in sys.argv[1:] or SONGS:
        SONGS[k]()
