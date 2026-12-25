#!/usr/bin/env python3
"""Fully Ungrounded: battle themes van Bleb Florp, in de stijl van Angine de Poitrine (docs/concept/muziek/ANGINE_STUDIE.md).
Zelfverzonnen riffs; wat we overnemen is de werkwijze: een lus van vaste lengte, een truc met de telling, stapelen, leegmaken,
climax = iedereen dezelfde riff + roffel + landing.
Gebruik: python3.11 tools/grounded/fu_bleb.py [grunt]  -> sound/songs/midi/mus_fu_<naam>.mid"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mido
from fu_themes import Arr, drums

KICK, SNARE, TOMH, TOML, HAT, OPEN, CRASH = 76, 77, 78, 79, 71, 72, 53
R = None


class Kwart(Arr):
    """Arr met kwarttonen: een noot als 63.5 wordt noot 63 met een bend van een halve toonafstand (bereik 2)."""

    def q(self, part, bar, pos, ln, note, vel):
        ev = self.n(part, bar, pos, ln, math.floor(note), vel)
        self.__dict__.setdefault('kw', {}).setdefault(part, []).append((ev[0], note - math.floor(note)))

    def build(self, *a, **k):
        for part, ev in getattr(self, 'kw', {}).items():
            x, cur = [(0, mido.Message('control_change', control=20, value=2)), (0, mido.Message('pitchwheel', pitch=0))], 0
            for t, f in sorted(ev):
                if f != cur:
                    x.append((t, mido.Message('pitchwheel', pitch=int(4096 * f))))
                    cur = f
            self.extra[part] += x
        super().build(*a, **k)


# ---- grunt: 4/4, de riff loopt in groepjes van drie achtsten, na vier maten een trapje terug naar de een ----------------
D = 50
CEL = [(0, 7, R), (0, 6, R), (0, 3, R), (1, 0, R), (0, 7, R), (0, 10, R), (0, 6, R), (3, R, 1)]
STAART = [[6, 5, 3, 2.5, 1, R, 0, 0],                             # trapje met een kwarttoon tussen gewone buren
          [6, 7, 6, 3, 1, 3, 2.5, 1],
          [10, 7, 6, 3, 10, 7, 6, 3],
          [0, 1, 0, 3, 0, 6, 0, 7]]


def riff(st=0):
    return [x for c in CEL for x in c] + STAART[st]


def grunt():
    a = Kwart('vs_bleb', 172, [('git', 88, 76, 40, 'ds'), ('haak', 88, 66, 96, 'ds'), ('oct', 90, 78, 84, 'ds'),
                              ('akk', 91, 72, 46, 'ds'), ('akk2', 91, 66, 88, 'ds'), ('bas', 92, 88, 64, 'ds'),
                              ('kreet', 93, 127, 64, 'ds'), ('kreet2', 93, 127, 64, 'ds'), ('kick', 127, 127, 64, 'drum'), ('snare', 127, 120, 64, 'drum'),
                              ('hat', 127, 66, 78, 'drum'), ('tom', 127, 116, 52, 'drum'), ('crash', 127, 84, 64, 'drum'),
                              ('psg', 6, 40, 64, 'psg')])
    a.strict = True

    def speel(part, bar, st=0, shift=0, vel=100, maten=4, dubbel=False):
        for i, x in enumerate(riff(st)[:maten * 8]):
            if x is R:
                continue
            v = vel + (12 if i < 24 and i % 3 == 0 else 0)
            for k in ((0, 1) if dubbel else (0,)):
                a.q(part, bar, i * 2 + k, .9 if dubbel else 1.6, D + shift + x, v - 14 * k)

    def beat(bar, maten, niveau, hat=True):
        """0 = kick op elke tel; 1 = + snare en hihat; 2 = + open hihat en extra kicks; 3 = + zestienden; 4 = + toms."""
        for b in range(bar, bar + maten):
            drums(a, 'kick', b, [(0, 118), (4, 100), (8, 112), (12, 100)] if niveau in (0, 4) else
                  [(0, 118), (6, 92), (8, 112)] + ([(14, 96)] if niveau >= 2 else []), KICK)
            if niveau >= 1:
                drums(a, 'snare', b, [(4, 112), (12, 116)] + ([(7, 52), (10, 58), (15, 60)] if niveau >= 3 else []), SNARE)
                if hat:
                    drums(a, 'hat', b, [(p, 96 if p % 4 == 0 else 66) for p in range(0, 16, 1 if niveau >= 3 else 2)], HAT)
            if niveau >= 4:
                drums(a, 'tom', b, [(2, 84), (3, 96), (9, 80), (11, 100)], TOMH if b % 2 else TOML)

    def roffel(bar, van=0, tot=16, v0=40, v1=126):
        for p in range(van, tot):
            v = v0 + (v1 - v0) * (p - van) / max(1, tot - van - 1)
            a.n('snare', bar, p, .75, SNARE, v)
            if p % 2 == 0:
                a.n('tom', bar, p, .75, TOML if p % 4 == 0 else TOMH, v * .85)

    def knal(bar, pos=0, v=112):
        a.n('crash', bar, pos, 3, CRASH, v)

    # ---- intro (8 maten): vallend trapje, stoten met gaten, stijgend trapje, stilte met de kreet
    knal(0)
    for b in (0, 1):
        for i in range(16):                                       # links en rechts om en om, in groepjes van drie
            g, k = divmod(b * 16 + i, 3)
            note = D + 24 - g + (0, 7, 6)[k]
            a.q('git' if i % 2 == 0 else 'haak', b, i, .9, note, 112 if k == 0 else 88)
        drums(a, 'kick', b, [(0, 116), (4, 96), (8, 110), (12, 96)], KICK)
        a.n('bas', b, 0, 12, D - 12, 116)
    for b, st in ((2, 0), (3, 1)):
        for p in ((0, 3, 6, 12) if b == 2 else (0, 3, 6, 8, 10, 12, 14)):
            a.q('akk', b, p, 2, D + (p % 5 == 3) + st * (p >= 8) * p / 8, 112)
            a.n('bas', b, p, 1.8, D - 12 + (p % 5 == 3), 114)
            a.n('kick', b, p, .75, KICK, 118); a.n('snare', b, p, .75, SNARE, 108)
        knal(b)
    for b in (4, 5, 6):
        for i in range(16):
            g, k = divmod((b - 4) * 16 + i, 3)
            a.q('git' if i % 2 else 'haak', b, i, .9, D + g * .5 * (1.5 if b == 6 else 1) + (0, 6, 7)[k], 80 + (b - 4) * 12 + (12 if k == 0 else 0))
        a.n('bas', b, 0, 3, D - 12, 112); a.n('bas', b, 6, 3, D - 12, 104); a.n('bas', b, 12, 3, D - 11, 108)
        drums(a, 'kick', b, [(0, 112), (4, 100), (8, 108), (12, 100)], KICK)
    roffel(5, 8, 16, 40, 76); roffel(6, 0, 16, 70, 124)
    for part in ('git', 'bas'):
        a.n(part, 7, 0, 2, D - (12 if part == 'bas' else 0), 120)
    a.n('kick', 7, 0, .75, KICK, 122); knal(7)
    a.n('kreet', 7, 4, 7, 60, 127); a.n('kreet2', 7, 4, 7, 56, 127)              # twee stemmen, een grote terts uit elkaar
    drums(a, 'snare', 7, [(13, 90), (14, 104), (15, 120)], SNARE)

    L = 8
    # ---- A: de riff alleen met bas en kick, na vier maten de hele beat
    for k in range(2):
        speel('git', L + 4 * k, k, 0, 100); speel('bas', L + 4 * k, k, -12, 108)
    beat(L, 4, 0); beat(L + 4, 4, 1); knal(L); knal(L + 4, v=96)

    # ---- B: tweede gitaar in de gaten van de riff (de derde achtste van elk groepje), in zestienden
    B = L + 8
    trap = [24, 24, 22, 21.5, 24, 24, 27, 25]
    for k in range(2):
        speel('git', B + 4 * k, k, 0, 96); speel('bas', B + 4 * k, k, -12, 108)
        for g, x in enumerate(trap):
            a.q('haak', B + 4 * k, g * 6 + 4, .9, D + x, 108); a.q('haak', B + 4 * k, g * 6 + 5, .9, D + x - (5 if g % 2 else 3), 92)
        if k:
            for g in range(8):
                a.q('oct', B + 7, g * 2, 1.4, D + 12 + STAART[1][g], 100)
    beat(B, 8, 2); knal(B)

    # ---- C: eigen lijn in vieren boven de drieen van de riff (vraag octaver, antwoord tweede gitaar)
    C = B + 8
    vraag = [(0, 19), (2, 19), (6, 22), (8, 24), (12, 25), (14, 24), (18, 22), (20, 19), (24, 18), (26, 18), (28, 19)]
    vraag2 = [(0, 24), (2, 24), (6, 27), (8, 30), (12, 31), (14, 30), (18, 27), (20, 25), (24, 24), (26, 25), (28, 24)]
    antw = [(0, 30), (1, 30), (4, 27), (6, 26.5), (8, 25), (9, 25), (12, 24), (16, 30), (17, 30), (20, 31), (22, 30), (24, 27), (26, 25), (28, 24)]
    for k in range(2):
        speel('git', C + 4 * k, 2 * k, 0, 88); speel('bas', C + 4 * k, 2 * k, -12, 110)
        for p, x in (vraag2 if k else vraag):
            a.q('oct', C + 4 * k, p, 1.7, D + x, 112)
        for p, x in antw:
            a.q('haak', C + 4 * k + 2, p, .9 if p % 2 else 1.5, D + x - (0 if k else 5), 108)
    beat(C, 8, 3); knal(C); knal(C + 4, v=96)

    # ---- D: leeg. Bas met een halve riff, toms, open akkoorden die in hun geheel per kwarttoon omhoog kruipen
    E = C + 8
    for k in range(2):
        for i, x in enumerate(riff(0)[:24]):
            if x is not R and i % 3 == 0:
                a.n('bas', E + 4 * k, i * 2, 3.4, D - 12 + x, 112)
        for i, x in enumerate(STAART[k]):
            if x is not R:
                a.q('bas', E + 4 * k + 3, i * 2, 1.6, D - 12 + x, 108)
    for b in range(8):
        drums(a, 'tom', E + b, [(0, 104), (3, 78), (6, 92), (11, 80), (14, 88)], TOML if b % 2 == 0 else TOMH)
        drums(a, 'kick', E + b, [(0, 110)] + ([(8, 100)] if b >= 4 else []), KICK)
        if b >= 4:
            drums(a, 'hat', E + b, [(p, 60 + 4 * b) for p in range(2, 16, 4)], OPEN)
        x = b * .5
        a.q('akk' if b % 2 == 0 else 'akk2', E + b, 2, 5, D + x, 96 + 2 * b)
        a.q('akk2' if b % 2 == 0 else 'akk', E + b, 10, 4, D + x + (.5 if b % 2 else 0), 88 + 2 * b)
        if b >= 4:
            for p in (4, 5, 12, 13):
                a.q('haak', E + b, p, .9, D + 24 + x, 74 + 5 * b)
    knal(E, v=90)

    # ---- E: opbouw. Zelfde riff, elke twee maten meer slagen; laatste maat alleen riff + roffel van zacht naar hard
    F = E + 8
    for k in range(2):
        speel('git', F + 4 * k, 3 * k, 0, 86 + 6 * k, dubbel=bool(k)); speel('bas', F + 4 * k, 3 * k, -12, 108)
    speel('oct', F + 4, 3, 12, 88)
    beat(F, 2, 0); beat(F + 2, 2, 1); beat(F + 4, 2, 3)
    drums(a, 'kick', F + 6, [(p, 104) for p in range(0, 16, 2)], KICK)
    drums(a, 'hat', F + 6, [(p, 80) for p in range(0, 16, 2)], OPEN)
    roffel(F + 6, 0, 16, 30, 70); roffel(F + 7, 0, 16, 66, 112)
    drums(a, 'kick', F + 7, [(0, 110), (4, 112), (8, 116), (12, 120)], KICK)

    # ---- F: climax (12 maten). Landing met kreet; iedereen de riff, elke vier maten een ander slot
    G = F + 8
    a.n('kreet', G, 0, 8, 60, 127); a.n('kreet2', G, 0, 8, 56, 127)
    for k, st in enumerate((2, 1, 0)):
        b = G + 4 * k
        speel('git', b, st, 0, 104, dubbel=k > 0); speel('bas', b, st, -12, 116)
        if k == 0:
            speel('oct', b, st, 12, 104)
        for g in range(8) if k else ():                                        # open akkoorden op het begin van elk groepje
            a.q('akk2', b, g * 6, 3, D + (0, 0, 0, 1, 0, 0, 0, 3)[g], 104)
        for p in (0, 4, 8, 12) if k else ():
            a.q('akk2', b + 3, p, 2.5, D + (6, 5, 3.5, 1)[p // 4], 108)
        lijn = ([(0, 24), (4, 25), (8, 27), (12, 30), (16, 31), (24, 30), (28, 27), (32, 30), (36, 27), (40, 25), (44, 24)],
                [(0, 31), (4, 30), (8, 27), (12, 30), (16, 34), (24, 33), (28, 30), (32, 31), (36, 30), (40, 27), (44, 25)],
                [(0, 36), (4, 34), (8, 31), (12, 34), (16, 36), (24, 37), (28, 36), (32, 34), (36, 31), (40, 30), (44, 27)])[k]
        for i, (p, x) in enumerate(lijn):                         # snel aangeslagen eigen lijn hoog erboven
            if k == 0 and p < 12:                                 # de landing is voor de kreet
                continue
            for t in range((lijn[i + 1][0] if i + 1 < len(lijn) else 48) - p):
                a.q('haak', b, p + t, .9, D + x - (12 if x > 33 else 0), 112 if t % 4 == 0 else 86)
            a.n('psg', b, p, 3.6, D + x, 100)
        beat(b, 3, 4 if k else 3, False)
        for m in range(4):
            drums(a, 'hat', b + m, [(p, 92) for p in (2, 6, 10, 14) if m or p > 2], OPEN)
        beat(b + 3, 1, 3 if k < 2 else 2, False)
        drums(a, 'tom', b + 3, [(8, 90), (9, 94), (10, 100), (12, 104), (13, 108), (14, 114)], TOMH)
        knal(b); knal(b + 2, v=92)

    # ---- G: afbreken naar de kop (4 maten): stoten met gaten, dan een loopje
    H = G + 12
    for b in range(3):
        for i, p in enumerate(((0, 3, 6), (0, 3, 6, 9), (0, 2, 4, 6, 8, 10, 12, 14))[b]):
            x = (0, 1, 0, 3)[i % 4] + b
            a.n('bas', H + b, p, 1.7, D - 12 + x, 116); a.q('akk', H + b, p, 2, D + x, 112); a.q('oct', H + b, p, 1.5, D + 12 + x, 104)
            a.n('kick', H + b, p, .75, KICK, 118); a.n('snare', H + b, p, .75, SNARE, 104)
        knal(H + b, v=100)
    drums(a, 'tom', H, [(10, 84), (11, 92), (12, 100), (14, 108), (15, 112)], TOMH)
    drums(a, 'tom', H + 1, [(12, 96), (13, 100), (14, 108), (15, 114)], TOML)
    for i in range(16):
        a.q('git' if i % 2 else 'haak', H + 3, i, .9, D + 15 - i + (0, 7, 6)[i % 3], 92 + i)
        a.n('snare', H + 3, i, .75, SNARE, 60 + 4 * i)
    drums(a, 'kick', H + 3, [(0, 112), (4, 112), (8, 112), (12, 118)], KICK)
    for p in (0, 6, 12):
        a.n('bas', H + 3, p, 3, D - 12, 112)
    m = 240 / a.bpm
    print('  tijden:', ' '.join('%s %.1f' % (n, b * m) for n, b in zip('intro A B C leeg opbouw climax afbreken einde'.split(), (0, L, B, C, E, F, G, H, H + 4))))
    a.build(L, H + 4, ['kreet', 'kreet2', 'snare', 'kick', 'git', 'bas', 'haak', 'oct', 'akk', 'akk2', 'tom', 'crash', 'hat'])


SONGS = {'grunt': grunt}
if __name__ == '__main__':
    for n in sys.argv[1:] or SONGS:
        SONGS[n]()
