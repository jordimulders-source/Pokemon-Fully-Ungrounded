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
R = V = None                                                        # rust; de vorige noot klinkt door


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


RIFF2 = [0, V, 0, 3, V, 0, 6, V, 5, V, 3, 2.5, 1, V, 0, V]             # eindstuk: zware riff van twee maten op de tel
SLOT2 = [[0, V, 0, 3, V, 0, 6, V, -2, V, 0, 1, V, -4, -2, V],         # het slot om en om laag en hoog
         [0, V, 0, 3, V, 0, 6, V, 12, V, 10, 7, V, 6, 3, 1],
         [0, V, 0, 3, V, 0, 6, V, 7, 6, V, 3, 2.5, V, 1, 0],
         [0, 1, 0, 3, 0, 6, 0, 7, 0, 10, 0, 7, 0, 6, 3, 1]]


def grunt():
    a = Kwart('vs_bleb', 172, [('git', 88, 100, 40, 'ds'), ('haak', 89, 82, 98, 'ds'), ('oct', 90, 88, 82, 'ds'),
                              ('akk', 91, 82, 46, 'ds'), ('akk2', 91, 76, 88, 'ds'), ('bas', 92, 74, 64, 'ds'),
                              ('kreet', 93, 127, 64, 'ds'), ('kreet2', 93, 127, 64, 'ds'), ('kick', 127, 127, 64, 'drum'),
                              ('snare', 127, 120, 64, 'drum'), ('hat', 127, 66, 78, 'drum'), ('tom', 127, 116, 52, 'drum'),
                              ('crash', 127, 84, 64, 'drum'), ('psg', 6, 40, 64, 'psg')])
    a.strict = True

    def reeks(part, bar, tonen, shift=0, vel=100, stap=2, accent=(), dubbel=False):
        """Noten op een vast raster; R of V = de vorige noot klinkt door (Jordi: gitaar en bas "wat langer aangeslagen")."""
        i = 0
        while i < len(tonen):
            if tonen[i] is V:
                i += 1
                continue
            j = i + 1
            while j < len(tonen) and tonen[j] is V:
                j += 1
            v = vel + (12 if i in accent else 0)
            n = (j - i) * stap
            if dubbel:                                             # twee keer zo snel aangeslagen
                for k in range(n):
                    a.q(part, bar, i * stap + k, 1, D + shift + tonen[i], v - 14 * (k % 2))
            else:
                a.q(part, bar, i * stap, n, D + shift + tonen[i], v)
            i = j

    def speel(part, bar, st=0, shift=0, vel=100, dubbel=False):
        reeks(part, bar, riff(st), shift, vel, 2, range(0, 24, 3), dubbel)

    def lijn(part, bar, noten, eind, shift=0, vel=108):
        for (p, x), (q, _) in zip(noten, noten[1:] + [(eind, 0)]):
            a.q(part, bar, p, min(q - p, 6), D + x + shift, vel)

    def beat(bar, maten, niveau, hat=True):
        """0 = kick op elke tel; 1 = + snare en hihat; 2 = + extra kicks; 3 = + zestienden; 4 = + toms."""
        for b in range(bar, bar + maten):
            drums(a, 'kick', b, [(0, 118), (4, 100), (8, 112), (12, 100)] if niveau in (0, 4) else
                  [(0, 118), (6, 92), (8, 112)] + ([(14, 96)] if niveau >= 2 else []), KICK)
            if niveau >= 1:
                drums(a, 'snare', b, [(4, 112), (12, 116)] + ([(7, 52), (10, 58), (15, 60)] if niveau >= 3 else []), SNARE)
                if hat:
                    drums(a, 'hat', b, [(p, 96 if p % 4 == 0 else 66) for p in range(0, 16, 1 if niveau >= 3 else 2)], HAT)
            if niveau >= 4:
                drums(a, 'tom', b, [(2, 84), (3, 96), (9, 80), (11, 100)], TOMH if b % 2 else TOML)

    def roffel(bar, van=0, tot=16, v0=40, v1=126, toms=True):
        for p in range(van, tot):
            v = v0 + (v1 - v0) * (p - van) / max(1, tot - van - 1)
            a.n('snare', bar, p, .75, SNARE, v)
            if toms and p % 2 == 0:
                a.n('tom', bar, p, .75, TOML if p % 4 == 0 else TOMH, v * .85)

    def knal(bar, pos=0, v=112):
        a.n('crash', bar, pos, 3, CRASH, v)

    # ---- intro (8 maten): het vallende loopje (maat 0-1 zoals in v1), maar het breekt niet meer af: dezelfde figuur in drieen
    # gaat steeds trager, van zestienden naar achtsten naar kwarten, tot alleen de grondtoon overblijft; dan de kreet
    knal(0)
    val = [24 - g + k for g in range(32) for k in (0, 7, 6)]
    for i in range(32):
        a.q('git' if i % 2 == 0 else 'haak', i // 16, i % 16, 1, D + val[i], 112 if i % 3 == 0 else 88)
    for i in range(32, 56):                                        # achtsten, maat 2-4
        p = (i - 32) * 2
        a.q('git', 2, p, 2, D + val[i] + (12 if val[i] < 0 else 0), 112 if i % 3 == 2 else 92)
        if i % 3 == 2:                                             # het accent van de groep: tweede gitaar klinkt door
            a.q('haak', 2, p, 5, D + 12 + val[i], 92)
    lijn('git', 5, [(0, 6), (4, 3), (8, 2.5), (12, 1)], 16, 0, 108)
    a.n('git', 6, 0, 16, D, 112)
    for b in range(6):
        a.n('bas', b, 0, 12 if b < 2 else 16, D - 12, 114)
        drums(a, 'kick', b, [(0, 116), (4, 96), (8, 110), (12, 96)] if b < 2 else [(0, 114), (6, 88), (12, 96)], KICK)
        if b >= 2:
            drums(a, 'tom', b, [(3, 70), (9, 82)] + ([(14, 92)] if b > 3 else []), TOML)
    a.n('bas', 6, 0, 16, D - 12, 118); a.n('kick', 6, 0, .75, KICK, 118); knal(6)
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

    def gaten(b, vel=108):
        for g, x in enumerate(trap):
            a.q('haak', b, g * 6 + 4, 1, D + x, vel); a.q('haak', b, g * 6 + 5, 1, D + x - (5 if g % 2 else 3), vel - 16)

    for k in range(2):
        speel('git', B + 4 * k, k, 0, 96); speel('bas', B + 4 * k, k, -12, 108); gaten(B + 4 * k)
        if k:
            for g in range(8):
                a.q('oct', B + 7, g * 2, 2, D + 12 + STAART[1][g], 100)
    beat(B, 8, 2); knal(B)

    # ---- C: eigen lijn in vieren boven de drieen van de riff (vraag octaver, antwoord tweede gitaar)
    C = B + 8
    vraag = [(0, 19), (2, 19), (6, 22), (8, 24), (12, 25), (14, 24), (18, 22), (20, 19), (24, 18), (26, 18), (28, 19)]
    vraag2 = [(0, 24), (2, 24), (6, 27), (8, 30), (12, 31), (14, 30), (18, 27), (20, 25), (24, 24), (26, 25), (28, 24)]
    antw = [(0, 30), (1, 30), (4, 27), (6, 26.5), (8, 25), (9, 25), (12, 24), (16, 30), (17, 30), (20, 31), (22, 30), (24, 27), (26, 25), (28, 24)]
    for k in range(2):
        speel('git', C + 4 * k, 2 * k, 0, 88); speel('bas', C + 4 * k, 2 * k, -12, 110)
        lijn('oct', C + 4 * k, vraag2 if k else vraag, 32, 0, 112)
        lijn('haak', C + 4 * k + 2, antw, 32, 0 if k else -5, 108)
    beat(C, 8, 3); knal(C); knal(C + 4, v=96)

    # ---- C2 (nieuw in v2): nog acht maten door. De gatenfiguur komt terug, de octaver draagt een lange lijn, en een vierde
    # gitaar slaat het begin van elk groepje open aan
    C2 = C + 8
    lang = [[(0, 31), (12, 30), (18, 27), (24, 30), (36, 31), (42, 34), (48, 33), (54, 31), (60, 30)],
            [(0, 34), (12, 36), (18, 34), (24, 31), (36, 30), (42, 27), (48, 26.5), (54, 25), (60, 24)]]
    for k in range(2):
        b = C2 + 4 * k
        speel('git', b, 3 if k else 0, 0, 92); speel('bas', b, 3 if k else 0, -12, 110); gaten(b, 100)
        lijn('oct', b, lang[k], 64, 0, 108)
        for g in range(8):
            a.q('akk2', b, g * 6, 4, D + (0, 0, 0, 1, 0, 0, 0, 3)[g], 78 + 14 * k)
    beat(C2, 4, 3, False); beat(C2 + 4, 4, 4, False); knal(C2); knal(C2 + 4)
    for b in range(8):
        drums(a, 'hat', C2 + b, [(p, 84) for p in (2, 6, 10, 14)], OPEN)

    # ---- D: leeg, nu zestien maten. Bas met een halve riff, toms; open akkoorden kruipen per twee maten een kwarttoon omhoog
    E = C2 + 8
    for k in range(4):
        half = [x if i % 3 == 0 and x is not R else V for i, x in enumerate(riff(0)[:24])]
        reeks('bas', E + 4 * k, half + STAART[k % 2], -12, 110)
    for b in range(16):
        drums(a, 'tom', E + b, [(0, 104), (3, 78), (6, 92), (11, 80), (14, 88)], TOML if b % 2 == 0 else TOMH)
        drums(a, 'kick', E + b, [(0, 110)] + ([(8, 100)] if b >= 8 else []), KICK)
        x = b // 2 * .5
        a.q('akk' if b % 2 == 0 else 'akk2', E + b, 2, 8, D + x, 92 + b)
        if b >= 4:
            a.q('akk2' if b % 2 == 0 else 'akk', E + b, 10, 6, D + x + (.5 if b % 2 else 0), 84 + b)
        if b >= 8:
            drums(a, 'hat', E + b, [(p, 50 + 3 * b) for p in range(2, 16, 4)], OPEN)
            for p in (4, 5, 12, 13):
                a.q('haak', E + b, p, 1, D + 24 + x, 60 + 3 * b)
    knal(E, v=90); knal(E + 8, v=84)

    # ---- E: opbouw. Zelfde riff, elke twee maten meer slagen; laatste maat alleen riff + roffel van zacht naar hard
    F = E + 16
    for k in range(2):
        speel('git', F + 4 * k, 3 * k, 0, 86 + 6 * k, dubbel=bool(k)); speel('bas', F + 4 * k, 3 * k, -12, 108)
    speel('oct', F + 4, 3, 12, 88)
    beat(F, 2, 0); beat(F + 2, 2, 1); beat(F + 4, 2, 3)
    drums(a, 'kick', F + 6, [(p, 104) for p in range(0, 16, 2)], KICK)
    drums(a, 'hat', F + 6, [(p, 80) for p in range(0, 16, 2)], OPEN)
    roffel(F + 6, 0, 16, 30, 70); roffel(F + 7, 0, 16, 66, 112)
    drums(a, 'kick', F + 7, [(0, 110), (4, 112), (8, 116), (12, 120)], KICK)

    # ---- F: eerste top (12 maten). Landing met kreet; iedereen de riff, elke vier maten een ander slot
    G = F + 8
    a.n('kreet', G, 0, 8, 60, 127); a.n('kreet2', G, 0, 8, 56, 127)
    for k, st in enumerate((2, 1, 0)):
        b = G + 4 * k
        speel('git', b, st, 0, 100, dubbel=k > 0); speel('bas', b, st, -12, 114)
        if k == 0:
            speel('oct', b, st, 12, 104)
        for g in range(8 if k else 0)[k == 1:]:                     # open akkoorden op het begin van elk groepje
            a.q('akk2', b, g * 6, 4, D + (0, 0, 0, 1, 0, 0, 0, 3)[g], 104)
        for p in (0, 4, 8, 12) if k else ():
            a.q('akk2', b + 3, p, 4, D + (6, 5, 3.5, 1)[p // 4], 108)
        top = ([(0, 24), (4, 25), (8, 27), (12, 30), (16, 31), (24, 30), (28, 27), (32, 30), (36, 27), (40, 25), (44, 24)],
               [(0, 31), (4, 30), (8, 27), (12, 30), (16, 34), (24, 33), (28, 30), (32, 31), (36, 30), (40, 27), (44, 25)],
               [(0, 36), (4, 34), (8, 31), (12, 34), (16, 36), (24, 37), (28, 36), (32, 34), (36, 31), (40, 30), (44, 27)])[k]
        for i, (p, x) in enumerate(top):                          # snel aangeslagen eigen lijn hoog erboven
            if k == 0 and p < 12:                                 # de landing is voor de kreet
                continue
            for t in range((top[i + 1][0] if i + 1 < len(top) else 48) - p):
                a.q('haak', b, p + t, 1, D + x - (12 if x > 33 else 0), 112 if t % 4 == 0 else 86)
            a.n('psg', b, p, 3.6, D + x, 100)
        beat(b, 3, 4 if k else 3, False)
        for m in range(4):
            drums(a, 'hat', b + m, [(p, 92) for p in (2, 6, 10, 14) if m % 2 or p > 2], OPEN)
        beat(b + 3, 1, 3 if k < 2 else 2, False)
        drums(a, 'tom', b + 3, [(8, 90), (9, 94), (10, 100), (12, 104), (13, 108), (14, 114)], TOMH)
        knal(b); knal(b + 2, v=92)

    # ---- G: afbreken (4 maten): stoten met gaten, dan een loopje
    H = G + 12
    for b in range(3):
        ps = ((0, 3, 6), (0, 3, 6, 9), (0, 2, 4, 6, 8, 10, 12, 14))[b]
        for i, p in enumerate(ps):
            x = (0, 1, 0, 3)[i % 4] + b
            a.n('bas', H + b, p, 2, D - 12 + x, 116); a.q('akk', H + b, p, 2, D + x, 112); a.q('oct', H + b, p, 2, D + 12 + x, 104)
            a.n('kick', H + b, p, .75, KICK, 118); a.n('snare', H + b, p, .75, SNARE, 104)
        knal(H + b, v=100)
    drums(a, 'tom', H, [(10, 84), (11, 92), (12, 100), (14, 108), (15, 112)], TOMH)
    drums(a, 'tom', H + 1, [(12, 96), (13, 100), (14, 108), (15, 114)], TOML)
    for i in range(16):
        a.q('git' if i % 2 else 'haak', H + 3, i, 1, D + 15 - i + (0, 7, 6)[i % 3], 92 + i)
        a.n('snare', H + 3, i, .75, SNARE, 60 + 4 * i)
    drums(a, 'kick', H + 3, [(0, 112), (4, 112), (8, 112), (12, 118)], KICK)
    for p in (0, 6, 12):
        a.n('bas', H + 3, p, 4, D - 12, 112)

    # ==== eindstuk (nieuw in v2, volgorde van gebeurtenissen zoals in het slot van Sarniezz, eigen noten) ====
    # ---- I: dun. De bas valt weg, alleen de nieuwe riff op een gitaar en een hihat
    I = H + 4
    a.n('git', I, 0, 16, D, 112); a.n('kick', I, 0, .75, KICK, 118); knal(I)
    reeks('git', I + 1, RIFF2[8:], 0, 84)
    reeks('git', I + 2, RIFF2, 0, 88)
    for b in range(1, 4):
        drums(a, 'hat', I + b, [(p, 72) for p in range(0, 16, 4)], HAT)
        drums(a, 'kick', I + b, [(0, 84)] if b < 3 else [(0, 92), (8, 96), (12, 100), (14, 104)], KICK)
    drums(a, 'snare', I + 3, [(12, 88), (14, 100), (15, 112)], SNARE)

    # ---- J: dronen. Zware riff op de tel, zestien maten lang; slot om en om laag en hoog; aparte gitaar erboven in drieen
    def zwaar(b, slot, vel=104, akk=True):
        """Vier maten: riff, dan riff met een van de sloten."""
        for m, t in ((0, RIFF2), (2, SLOT2[slot])):
            reeks('git', b + m, t, 0, vel, 2, (0, 6)); reeks('bas', b + m, t, -12, vel + 12, 2, (0,))
            if akk:
                a.q('akk', b + m, 0, 4, D, vel - 4); a.q('akk', b + m, 12, 4, D + 6, vel - 8)

    def dreun(b, maten, open_=True):
        for m in range(b, b + maten):
            drums(a, 'kick', m, [(0, 122), (6, 104), (8, 118)], KICK); drums(a, 'snare', m, [(4, 118), (12, 122)], SNARE)
            drums(a, 'hat', m, [(p, 90 if p % 4 == 0 else 70) for p in range(0 if m > b else 2, 16, 2)], OPEN if open_ else HAT)

    J = I + 4
    for k in range(4):
        b = J + 4 * k
        zwaar(b, k % 2); dreun(b, 4, k % 2 == 1); knal(b, v=100)
        if k:                                                      # drie achtsten rond, tegen de vier van de drums in
            fig = [19, 18, V] if k % 2 else [24, 25, V]
            t = (fig * 10 + [fig[0], 27])
            reeks('oct', b, t, 0, 90 + 4 * k, 2, range(0, 30, 3))
            if k > 1:
                reeks('haak', b, [V if y is V else y + (6 if k == 2 else 7) for y in t], 0, 84, 2)

    # ---- K: de bovenste gitaren stoppen, iedereen dezelfde riff; roffel in zestienden, ruim een maat, van zacht naar hard
    K = J + 16
    zwaar(K, 2, 106); reeks('oct', K, RIFF2 + SLOT2[2], 12, 98)
    dreun(K, 2, False)
    drums(a, 'kick', K + 2, [(0, 118), (6, 100), (8, 114)], KICK); drums(a, 'snare', K + 2, [(4, 114)], SNARE)
    roffel(K + 2, 11, 16, 26, 52, False); roffel(K + 3, 0, 16, 56, 127)
    drums(a, 'kick', K + 3, [(0, 100), (4, 106), (8, 112), (12, 120)], KICK)

    # ---- M: landing met kreet; de beat gaat gewoon door, de riff krijgt elke vier maten een ander slot
    M = K + 4
    a.n('kreet', M, 0, 8, 60, 127); a.n('kreet2', M, 0, 8, 56, 127)
    for k, slot in enumerate((1, 0, 3)):
        b = M + 4 * k
        zwaar(b, slot, 110, akk=True); reeks('oct', b, RIFF2 + SLOT2[slot], 12, 104); dreun(b, 4, k != 1); knal(b)
        if k:
            knal(b + 2, v=94)
    # ---- slot: vier keer raken, stilte, terug naar de kale riff
    N = M + 12
    for i, p in enumerate((0, 6, 12, 18)):
        x = (0, 6, 3, 1)[i]
        for part, sh in (('git', 0), ('bas', -12), ('akk', 0), ('oct', 12)):
            a.q(part, N, p, 4 if i < 3 else 6, D + sh + x, 116)
        a.n('kick', N, p, .75, KICK, 122); a.n('snare', N, p, .75, SNARE, 114); knal(N, p, 100)
    drums(a, 'snare', N + 1, [(13, 84), (14, 100), (15, 116)], SNARE)
    END = N + 2
    m = 240 / a.bpm
    print('  tijden:', ' '.join('%s %d:%04.1f' % ((n,) + divmod(b * m, 60)) for n, b in zip(
        'intro riff gaten lijn lijn2 leeg opbouw top1 afbreken dun dronen unisono landing slot einde'.split(),
        (0, L, B, C, C2, E, F, G, H, I, J, K, M, N, END))))
    a.build(L, END, ['kreet', 'kreet2', 'snare', 'kick', 'git', 'bas', 'haak', 'oct', 'akk', 'akk2', 'tom', 'crash', 'hat'])


SONGS = {'grunt': grunt}
if __name__ == '__main__':
    for n in sys.argv[1:] or SONGS:
        SONGS[n]()
