#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Klunp, de leider van Bleb Florp. 7/8 tegen 2/4 (Jordi, 25 dec).
De intro is letterlijk die van de grunts (Jordi, 26 dec: "belangrijkste is dat de intro hetzelfde blijft"): dezelfde code, grunt(..., na=...).
Riffproef: vier riffs in dezelfde aankleding, zodat alleen de riff verschilt.
  ronde 1 gitaar en kick | 2 bas en beat in 7/8 | 3-4 een kort loopje in 2/4 eroverheen, de drums tellen met dat loopje mee | 5 iedereen
Gebruik: python3.11 tools/grounded/fu_klunp.py [a|b|c|d ...]  -> sound/songs/midi/mus_fu_klunp_<x>.mid
Opnemen: python3.11 tools/grounded/bleb_opnemen.py <werkmap> klunp_a:36 klunp_b:36 ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_bleb import grunt, D, TRAP, KICK, SNARE, TOMH, TOML, HAT, OPEN, CRASH2, RUIS, VOLGORDE
from fu_themes import drums

V = None
LUS = 28                                                            # achtsten: 4 x 7/8 = 7 x 2/4 = 4,9 s
RIFFS = {
    'a': [0, -2, 0, 0, 3, 2, 0] * 3 + [0, -2, 0] + TRAP,             # de riff van de grunts met een achtste eraf
    'b': [3, 2, 0, 0, -2, 0, V] * 3 + [3, 2, 0] + TRAP,              # valt naar huis en blijft daar hangen
    'c': [0, V, 0, 3, V, 2, 0] * 3 + [0, V, -2] + TRAP,              # zwaarder: lang-kort, geteld als 3 + 2 + 2
    'd': [7, 5, V, 3, 0, V, 0, 7, 5, V, 3, 0, -2, 0, 7, 5, V, 3, 0, V, 0, 10, V, 10.5, 11, 11.5, 12, V]}      # de riff van v4 versie 4


def proef(x):
    rif = RIFFS[x]

    def na(a, L):
        def tonen(part, t, rij, sh, vel, acc=7):
            i = 0
            while i < len(rij):
                j = i + 1
                while j < len(rij) and rij[j] is V:
                    j += 1
                if rij[i] is not V:
                    a.q(part, L, 2 * (t + i), 2 * (j - i), D + sh + rij[i], vel + (12 if i % acc == 0 else 0))
                i = j

        def slag(part, t, ps, noot):
            drums(a, part, L, [(2 * (t + p), v) for p, v in ps], noot)

        def bekken(t, v=104):
            a.n('crash', L, 2 * t, 10, CRASH2, v)

        def loopje(part, t, fig, sh, vel):                          # vier achtsten, zes keer; de laatste vier spelen ze samen het trapje
            tonen(part, t, fig * 6, sh, vel, 4)
            tonen(part, t + 24, TRAP, 24, vel, 4)

        def zeven(t):                                              # 2 + 2 + 3
            for m in range(4):
                b = t + 7 * m
                slag('kick', b, [(0, 120), (4, 110)], KICK); slag('snare', b, [(2, 112), (6, 112)], SNARE)
                slag('hat', b, [(p, 88 if p in (0, 2, 4) else 60) for p in range(7)], HAT)
            slag('tom', t, [(25, 92), (26, 100), (27, 108)], TOMH)

        def twee(t, vol):                                          # de voet telt gewoon door, de riff draait eronderdoor
            for m in range(7):
                b = t + 4 * m
                slag('kick', b, [(0, 122), (2, 100)] + ([(3.5, 84)] if vol else []), KICK)
                slag('snare', b, [(1, 60), (2, 118)] + ([(3, 72), (3.5, 60)] if vol else []), SNARE)
                if vol:
                    for p in range(0, 4, 2):
                        a.n('ruis', L, 2 * (b + p), 4, RUIS, 116 if p == 0 else 98)
                else:
                    slag('hat', b, [(1, 92), (3, 92)], OPEN)
                    slag('hat', b, [(0, 72), (2, 72)], HAT)

        for k in range(5):
            t = LUS * k
            tonen('git', t, rif, 12, 104 if k in (0, 1, 4) else 94)
            bekken(t, 104 if k else 92)
            if k == 0:
                slag('kick', t, [(7 * m + p, 116) for m in range(4) for p in (0, 4)], KICK)
                slag('snare', t, [(26, 84), (26.5, 96), (27, 106), (27.5, 118)], SNARE)
                continue
            tonen('bas', t, rif, -12, 108)
            if k == 1:
                zeven(t)
            else:
                twee(t, k > 2)
            if k in (2, 3):
                loopje('haak', t, [12, V, 7, 10], 12, 104)
            if k == 3:
                loopje('oct', t, [15, V, 10, 12], 12, 96)
            if k == 4:
                tonen('oct', t, rif, 24, 100)
        t = LUS * 5                                                # thuis
        for part, sh in (('git', 12), ('bas', -12), ('oct', 24)):
            a.q(part, L, 2 * t, 8, D + sh, 116)
        slag('kick', t, [(0, 122)], KICK); slag('snare', t, [(0, 114)], SNARE); bekken(t, 112)
        a.build(L, L + (LUS * 5 + 8) / 8, VOLGORDE)
    grunt('klunp_' + x, 'lang', 2, True, 'd1', na=na)


if __name__ == '__main__':
    for x in sys.argv[1:] or RIFFS:
        proef(x)
