#!/usr/bin/env python3
"""Fully Ungrounded: andere versies van Battle! Bleb Florp (25 dec, op verzoek van Jordi: "Probeer wat speelse dingen en meerdere versies").
  essentie   alleen uit de lessen in docs/concept/muziek/ANGINE_STUDIE.md, los van de riff die Jordi koos: 7/8, een lus van vaste lengte,
             een melodie in 2/4 erboven, stapelen, halverwege leeg en een nieuwe basriff, climax = alleen de drums versnellen
  vormen     vrije versie van Claude: vier vormen, vier lussen van verschillende lengte (3, 4, 5 en 7 achtsten) die steeds uit elkaar
             lopen en samen landen; bij de climax spelen ze eindelijk allemaal hetzelfde
  tafel      rondetafel van drie agents (bas, gitaar, drums); noten uit docs/concept/muziek/rondetafel/nummer.json
Gebruik: python3.11 tools/grounded/fu_bleb_vrij.py [essentie|vormen|tafel]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_bleb import Kwart, SPOREN, VOLGORDE, KICK, SNARE, TOMH, TOML, HAT, OPEN, CRASH
from fu_themes import drums

V = None


class Band:
    """Alles in achtsten vanaf het begin van het nummer; D = grondtoon van de riff, gitaar +12, bas -12."""

    def __init__(self, naam, bpm, D):
        self.a, self.D = Kwart(naam, bpm, SPOREN), D
        self.a.strict = True

    def rij(self, part, t, tonen, sh, vel=104, stap=1.0, accent=(0,)):
        """Tonen op een vast raster; V = de vorige loopt door; 'R' = rust."""
        i = 0
        while i < len(tonen):
            if tonen[i] is V or tonen[i] == 'R':
                i += 1
                continue
            j = i + 1
            while j < len(tonen) and tonen[j] is V:
                j += 1
            self.a.q(part, 0, 2 * (t + i * stap), 2 * (j - i) * stap, self.D + sh + tonen[i], vel + (12 if i in accent else 0))
            i = j

    def slag(self, part, t, ps, noot):
        drums(self.a, part, 0, [(2 * (t + p), v) for p, v in ps], noot)

    def kreet(self, t, ln=4):
        self.a.n('kreet', 0, 2 * t, 2 * ln, 60, 127); self.a.n('kreet2', 0, 2 * t, 2 * ln, 56, 127)

    def knal(self, t, v=108):
        self.a.n('crash', 0, 2 * t, 3, CRASH, v)

    def roffel(self, t, n, v0, v1, toms=True):
        for i in range(2 * n):
            v = v0 + (v1 - v0) * i / (2 * n - 1)
            self.a.n('snare', 0, 2 * t + i, .75, SNARE, v)
            if toms and i % 2 == 0:
                self.a.n('tom', 0, 2 * t + i, .75, TOML if i % 4 == 0 else TOMH, v * .85)

    def klaar(self, lus, eind):
        assert lus % 8 == 0 and eind % 8 == 0, (lus, eind)
        self.a.build(lus // 8, eind // 8, VOLGORDE)


def essentie():
    z = Band('bleb_essentie', 178, 45)                               # A; achtste = 0,169 s, lus = 28 achtsten = 4,7 s
    a, L = z.a, 28
    # vier maten 7/8: hoog beginnen, met drie stappen naar huis, daar blijven hangen; de vierde maat klimt in kwarttonen naar het octaaf
    RIF = [7, 5, V, 3, 0, V, 0,  7, 5, V, 3, 0, -2, 0,  7, 5, V, 3, 0, V, 0,  10, V, 10.5, 11, 11.5, 12, V]
    LAAG = RIF[:21] + [5, V, 3, 2, 0, -2, V]                         # het andere slot: om en om laag en hoog (Sarniezz)
    ECHO = ['R', 'R', 12, 'R', 'R', 12, 10,  'R', 'R', 12, 'R', 'R', 15, 12,  'R', 'R', 12, 'R', 'R', 12, 10,  7, 9, V, 10, V, 12, V]
    # melodie in 2/4 (14 x 2 achtsten) over de vier maten 7/8
    MEL = [12, V, 12, 14, 15, V, 14, 12, 10, V, 12, V, V, 7, 9, V, 10, 12, 14, V, 12, 10, 9, V, 10, V, 12, V]
    MEL2 = [19, V, 19, 17, 15, V, 17, 19, 22, V, 19, V, V, 17, 15, V, 14, 15, 17, V, 15, 14, 12, V, 10, 11, 12, V]
    # tweede deel: nieuwe basriff, zelfde lengte, in tweeen gedacht, met een uitstapje naar b3 en 4
    BAS2 = [0, 'R', 12, 0, 'R', 10, 12, 'R', 0, 'R', 7, 5, 3, 2,  0, 'R', 12, 0, 'R', 10, 3, 3, 5, 5, 2, 2.5, 3, 3.5]
    GIT2 = ['R', 12, 'R', 'R', 12, 'R', 10, 'R', 'R', 12, 'R', 'R', 15, 14,  'R', 12, 'R', 'R', 12, 'R', 15, 'R', 17, 'R', 14, 14.5, 15, 15.5]

    def zeven(t, n, hat=1, ghost=False):                             # 7/8 geteld als 2 + 2 + 3
        for m in range(n):
            b = t + 7 * m
            z.slag('kick', b, [(0, 120), (4, 110)] + ([(5.5, 88)] if ghost else []), KICK)
            z.slag('snare', b, [(2, 114), (6, 108)] + ([(3.5, 46), (4.5, 50)] if ghost else []), SNARE)
            z.slag('hat', b, [(p / hat, 84 if p % hat == 0 else 54) for p in range(7 * hat)], HAT)

    def vier(t, hat=1, vol=False):                                   # 14 tellen van twee achtsten: de drums kiezen de melodie
        for m in range(14):
            b = t + 2 * m
            z.slag('kick', b, [(0, 118 if m % 2 == 0 else 86)] + ([(1, 92)] if vol else []), KICK)
            if m % 2:
                z.slag('snare', b, [(0, 118)] + ([(1.5, 58)] if vol else []), SNARE)
            z.slag('hat', b, [(p / hat, 86 if p == 0 else 58) for p in range(2 * hat)], OPEN if vol and hat == 1 else HAT)

    def hoofd(t, slot=0, vel=104, bas=True):
        r = LAAG if slot else RIF
        z.rij('git', t, r, 12, vel, 1, (0, 7, 14, 21))
        if bas:
            z.rij('bas', t, r, -12, 112, 1, (4, 11, 18))

    t = 0
    hoofd(t, 0, 104, False)                                          # 1 alleen de riff: niemand weet waar de een zit
    t += L; hoofd(t, 0, 106, False)                                  # 2 de drums slaan precies de riff mee
    for i, x in enumerate(RIF):
        if x is not V:
            z.slag('tom', t, [(i, 96 if i % 7 == 0 else 74)], TOMH if x > 4 else TOML)
            if x == 0:
                z.slag('kick', t, [(i, 104)], KICK)
    z.slag('snare', t, [(26, 96), (26.5, 104), (27, 112), (27.5, 122)], SNARE)
    t += L; begin = t                                                # hier begint de lus (maat 7)
    for k in range(2):                                               # 3-4 bas erbij, in octaven
        hoofd(t, k); zeven(t, 4); z.knal(t); t += L
    for k in range(2):                                               # 5-6 tweede gitaar in de rusten
        hoofd(t, k, 98); z.rij('haak', t, ECHO, 12, 100); zeven(t, 4, 2 if k else 1, True); z.knal(t, 92); t += L
    for k in range(4):                                               # 7-10 melodie in 2/4 erover; de drums lopen met de melodie mee
        hoofd(t, k % 2, 90); z.rij('oct', t, MEL2 if k > 1 else MEL, 12, 106, 1, range(0, 28, 4)); vier(t, 1, k == 3)
        if k in (1, 3):
            z.rij('haak', t, ECHO, 12, 88)
        z.knal(t, 96); t += L
    for i, p in enumerate((0, 3, 7, 10, 14, 15.5)):                  # 11 gaten: samen slaan, dan bijna niets
        for part, sh in (('git', 12), ('bas', -12), ('oct', 24)):
            z.rij(part, t + p, [(7, 5, 7, 5, 3, 0)[i]] + [V] * (0 if i < 5 else 2), sh, 112)
        z.slag('kick', t, [(p, 120)], KICK); z.slag('snare', t, [(p, 110)], SNARE)
    z.knal(t); z.knal(t + 15.5); z.kreet(t + 21)
    t += L
    for k in range(6):                                               # 12-17 opnieuw beginnen: kick, nieuwe basriff, elke ronde een laag erbij
        z.rij('bas', t, BAS2, -12, 112, 1, (0, 14))
        z.slag('kick', t, [(p, 118) for p in range(0, 28, 2 if k > 1 else 4)] + [(p, 90) for p in ((3, 11, 17, 25) if k > 2 else ())], KICK)
        if k > 0:
            z.slag('snare', t, [(p, 112) for p in range(2, 28, 4)], SNARE); z.rij('git', t, GIT2, 12, 98)
        if k > 1:
            z.slag('hat', t, [(p / 2, 80 if p % 2 == 0 else 52) for p in range(0, 56, 1 if k > 3 else 2)], HAT)
        if k > 2:
            z.rij('haak', t, [x if x in (V, 'R') else x + 7 if x % 1 == 0 and x < 14 else x + 12 for x in GIT2], 12, 78)
        if k > 3:
            z.rij('oct', t, MEL2 if k == 5 else MEL, 12, 108, 1, range(0, 28, 4))
        if k == 5:
            z.slag('tom', t, [(p, 84 + p) for p in (5, 9, 13, 17, 21, 23, 25, 26, 27)], TOMH)
        z.knal(t, 84 + 4 * k); t += L
    for k in range(6):                                               # 18-23 dronen: iedereen de hoofdriff, elke ronde meer slagen, de riff even snel
        hoofd(t, k % 2, 108); z.rij('oct', t, LAAG if k % 2 else RIF, 24, 84 + 5 * k)
        z.slag('kick', t, [(p * (4, 2, 1, 1, 1, .5)[k], 116) for p in range(int(28 / (4, 2, 1, 1, 1, .5)[k])) if k < 5 or p < 32], KICK)
        if k < 5:
            z.slag('snare', t, [(p, 114) for p in range(2, 28, (4, 4, 4, 2, 2)[k])] + [(p + .5, 60 + 6 * k) for p in range(1, 28, 3 if k < 3 else 1) if k > 1], SNARE)
        else:                                                        # ruim een maat roffel van zacht naar hard, bijna leeg ervoor
            z.slag('snare', t, [(2, 116), (6, 116), (10, 116)], SNARE); z.roffel(t + 16, 12, 34, 127)
        if k > 0:
            z.slag('hat', t, [(p, 84) for p in range(0, 28 if k < 5 else 16, 2 if k < 3 else 1)], OPEN if k > 2 else HAT)
        z.knal(t, 90 + 3 * k); t += L
    for k in range(4):                                               # 24-27 landing: de beat gaat gewoon door, het slot krijgt steeds een draai
        hoofd(t, k % 2, 112); z.rij('oct', t, LAAG if k % 2 else RIF, 24, 104)
        if k:
            z.rij('haak', t, MEL2, 12, 100, 1, range(0, 28, 4))
        vier(t, 1, True); z.knal(t); z.knal(t + 14, 92)
        if k == 0:
            z.kreet(t)
        t += L
    for p, x in ((0, 7), (3, 3), (6, 2), (9, 0)):                    # slot: vier klappen, een halve lus lucht
        for part, sh in (('git', 12), ('bas', -12), ('oct', 24)):
            z.rij(part, t + p, [x, V] if p < 9 else [x, V, V, V], sh, 116)
        z.slag('kick', t, [(p, 122)], KICK); z.slag('snare', t, [(p, 114)], SNARE); z.knal(t + p, 98)
    z.slag('snare', t, [(12, 70), (12.5, 84), (13, 100), (13.5, 118)], SNARE)
    t += 14
    while t % 8:                                                     # de lus moet op een hele maat van 8 achtsten eindigen
        t += 1
    z.klaar(begin, t)


def vormen():
    z = Band('bleb_vormen', 160, 47)
    a, W = z.a, 32                                                   # elke 32 achtsten (6 s) landen de vier vormen samen
    PIRAMIDE = [12, 14, 15]                                          # 3 achtsten: loopt omhoog en valt terug
    KUBUS = [0, V, -2, 0]                                            # 4: staat op zijn plek
    BOL = [0, 3, 5, 3, 2]                                            # 5: rolt
    CILINDER = [7, V, 10, 9, 7, V, 5]                                # 7: lang en rond
    TRAP8 = [0, V, 1.5, 2, 2.5, 3, 3.5, V]                           # samen de trap op naar de landing (grote stap, dan kwarttonen)

    def rond(fig, n):
        """Herhaalt een vorm tot n achtsten, zonder een noot die over het einde heen hangt."""
        return [fig[i % len(fig)] for i in range(n)]

    def laag(part, t, fig, sh, vel, trap=True, tsh=None):
        z.rij(part, t, rond(fig, 24 if trap else 32), sh, vel, 1, range(0, 32, len(fig)))
        if trap:
            z.rij(part, t + 24, TRAP8, sh if tsh is None else tsh, vel + 6)

    def beat(t, k):
        z.slag('kick', t, [(p, 118) for p in range(0, 24, 4)] + ([(p + 2.5, 88) for p in range(0, 24, 8)] if k else []), KICK)
        if k:
            z.slag('snare', t, [(p, 114) for p in range(2, 24, 4)] + ([(p + .5, 50) for p in (3, 8, 13, 18)] if k > 1 else []), SNARE)
        if k > 1:
            z.slag('hat', t, [(p / 2, 82 if p % 3 == 0 else 54) for p in range(48)], HAT)     # hihat in drieen: hoort bij de piramide
        z.slag('tom', t, [(p, 84 + 4 * (p - 24)) for p in range(24, 32)], TOML)
        z.slag('kick', t, [(24, 112), (28, 112)], KICK)

    t = 0
    # voorstellen: elke vorm komt alleen op, buigt (een klap) en krijgt een kreet als commentaar
    for i, (part, fig, sh) in enumerate((('bas', KUBUS, -12), ('git', BOL, 12), ('haak', PIRAMIDE, 12), ('oct', CILINDER, 24))):
        z.rij(part, t, rond(fig, 12), sh, 108, 1, range(0, 12, len(fig)))
        z.slag('kick', t, [(0, 118)], KICK); z.slag('hat', t, [(p, 70) for p in range(0, 12, len(fig))], HAT)
        z.rij('bas', t + 12, [0, V], -12, 118); z.slag('kick', t, [(12, 122)], KICK); z.slag('snare', t, [(12, 116)], SNARE)
        z.knal(t + 12, 90)
        t += 16
    begin = t
    for k in range(4):                                               # stapelen, en elke keer samen de trap op
        laag('bas', t, KUBUS, -12, 110); beat(t, min(k, 2)); z.knal(t, 88 + 5 * k)
        if k > 0:
            laag('git', t, BOL, 12, 100)
        if k > 1:
            laag('haak', t, PIRAMIDE, 12, 88, tsh=24)
        if k > 2:
            laag('oct', t, CILINDER, 24, 92)
        t += W
    for k in range(2):                                               # ruzie: om en om twee vormen, de rest zwijgt
        for m, (p1, f1, s1, p2, f2, s2) in enumerate((('git', BOL, 12, 'haak', PIRAMIDE, 12), ('bas', KUBUS, -12, 'oct', CILINDER, 24))):
            b = t + 16 * m
            z.rij(p1, b, rond(f1, 14), s1, 108, 1, range(0, 14, len(f1))); z.rij(p2, b, rond(f2, 14), s2, 96, 1, range(0, 14, len(f2)))
            z.slag('tom', b, [(p, 92) for p in range(0, 14, len(f1))], TOML); z.slag('tom', b, [(p + .5, 72) for p in range(0, 14, len(f2))], TOMH)
            z.slag('kick', b, [(p, 108) for p in range(0, 14, 4)], KICK)
        t += W
    z.kreet(t); z.slag('kick', t, [(0, 120)], KICK); z.knal(t); z.rij('bas', t, [0, V, V, V], -12, 116)   # iemand grijpt in
    z.slag('hat', t, [(p, 74) for p in range(4, 16, 2)], HAT); z.slag('snare', t, [(14, 90), (14.5, 100), (15, 110), (15.5, 122)], SNARE)
    t += 16
    # dans: op een rechte beat een liedje van de cilinder; de bol en de piramide klappen mee
    LIED = [12, V, 12, 14, 15, V, 12, V, 10, V, 12, 10, 7, V, V, V, 9, V, 9, 10, 12, V, 9, V, 10, 10.5, 11, 11.5, 12, V, V, V]
    BASD = [0, 'R', 0, 12, 'R', 0, 10, 12, 0, 'R', 0, 12, 'R', 7, 5, 3, 5, 'R', 5, 17, 'R', 5, 3, 5, 3, 'R', 3, 2, 0, 'R', -2, 'R']
    for k in range(4):
        z.rij('bas', t, BASD, -12, 112, 1, (0, 8, 16, 24)); z.rij('oct', t, LIED, 12 if k < 2 else 24, 104, 1, range(0, 32, 8))
        z.slag('kick', t, [(p, 118) for p in range(0, 32, 2)], KICK); z.slag('snare', t, [(p, 116) for p in range(2, 32, 4)], SNARE)
        z.slag('hat', t, [(p + 1, 82) for p in range(0, 32, 2)], OPEN)
        if k % 2:
            z.rij('git', t, ['R', 0, 'R', 0, 'R', 3, 'R', 0] * 4, 12, 92)
        if k > 1:
            z.rij('haak', t, [x if x in (V, 'R') else x + (3 if x % 12 in (0, 7, 9) else 5) if x % 1 == 0 else x + 5 for x in LIED], 12, 80)
        z.knal(t, 92); t += W
    # climax: de vormen lopen weer uit elkaar, elke ronde krimpt de tijd tot de landing: 32, 16, 8, 8 achtsten
    for k, n in enumerate((32, 16, 8, 8)):
        for part, fig, sh, v in (('bas', KUBUS, -12, 114), ('git', BOL, 12, 108), ('haak', PIRAMIDE, 12, 96), ('oct', CILINDER, 24, 96)):
            z.rij(part, t, rond(fig, n - (2 if k < 3 else 0)), sh, v, 1, range(0, n, len(fig)))
            if k < 3:
                z.rij(part, t + n - 2, [0, 'R'], {'haak': 24}.get(part, sh), 120)
        z.slag('kick', t, [(p, 118) for p in range(0, n - 2, 2 if k < 1 else 1)] + [(n - 2, 124)], KICK)
        z.slag('snare', t, [(p, 114) for p in range(1, n - 2, 2)] + [(n - 2, 120)] if k < 3 else [], SNARE)
        z.slag('hat', t, [(p / 2, 86 if p % 3 == 0 else 58) for p in range(2 * n - 4)], HAT)
        if k == 3:
            z.roffel(t, 8, 50, 127)
        z.knal(t, 100); t += n
    # eindelijk allemaal dezelfde vorm: een riff van 16 waarin alle vier de lengtes na elkaar zitten (3 + 4 + 5 + 4)
    SAMEN = [0, 2, 3, 0, V, -2, 0, 0, 3, 5, 3, 2, 2, 2.5, 3, 3.5]
    SAMEN2 = [0, 2, 3, 0, V, -2, 0, 12, 10, 7, 5, 3, 2, 2.5, 3, 3.5]
    for k in range(8):
        r = SAMEN2 if k % 2 else SAMEN
        for part, sh, v in (('git', 12, 112), ('bas', -12, 118), ('oct', 24, 100)):
            z.rij(part, t, r, sh, v, 1, (0, 3, 7, 12))
        if k > 3:
            z.rij('haak', t, [24, V, V, 27, V, V, V, 29, V, V, V, V, 26, 26.5, 27, 27.5], 12 if k < 6 else 12, 104)
        z.slag('kick', t, [(0, 122), (3, 118), (7, 118), (12, 118)] + ([(p, 96) for p in (1, 5, 9, 10, 14)] if k > 1 else []), KICK)
        z.slag('snare', t, [(p, 116) for p in (2, 6, 10, 14)] + ([(p + .5, 70) for p in (4, 8, 12, 13, 14, 15)] if k > 3 else []), SNARE)
        z.slag('hat', t, [(p, 84) for p in range(16)], OPEN if k > 3 else HAT)
        if k in (0, 4):
            z.kreet(t)
        if k % 2 == 0:
            z.knal(t)
        if k == 7:
            z.slag('tom', t, [(p, 90 + 3 * p) for p in (8, 9, 10, 11, 12, 13, 14, 15)], TOMH)
        t += 16
    for p in (0, 3, 7):                                              # drie buigingen, en dan nog een kreet uit het niets
        for part, sh in (('git', 12), ('bas', -12), ('oct', 24)):
            z.rij(part, t + p, [0] + [V] * (1 if p < 7 else 2), sh, 118)
        z.slag('kick', t, [(p, 124)], KICK); z.slag('snare', t, [(p, 116)], SNARE); z.knal(t + p, 100)
    z.kreet(t + 12, 3)
    z.klaar(begin, t + 16)


def tafel():
    s = json.load(open('docs/concept/muziek/rondetafel/nummer.json'))
    a = Kwart('bleb_tafel', s['bpm'], SPOREN); a.strict = True
    naar = {'bass': 'bas', 'gtr1': 'git', 'gtr2': 'haak', 'gtr3': 'oct'}
    slag = {'kick': ('kick', KICK), 'snare': ('snare', SNARE), 'tomh': ('tom', TOMH), 'toml': ('tom', TOML), 'hat': ('hat', HAT),
            'open': ('hat', OPEN), 'crash': ('crash', CRASH)}
    t, lus = 0, 0
    for sec in s['sections']:
        if sec['name'] == s.get('loop_to'):
            lus = t
        for part, ev in sec['parts'].items():
            for e in ev:
                if part in naar:
                    a.q(naar[part], 0, t + e[0], e[1], e[2], e[3])
                elif part == 'bleh':
                    a.n('kreet', 0, t + e[0], 8, 60, 127); a.n('kreet2', 0, t + e[0], 8, 56, 127)
                else:
                    p, n = slag[part]; a.n(p, 0, t + e[0], 3 if part == 'crash' else .75, n, e[1])
        t += sec['bars'] * sec['beats16']
    a.build(lus / 16, t / 16, VOLGORDE)


SONGS = {'essentie': essentie, 'vormen': vormen, 'tafel': tafel}
if __name__ == '__main__':
    for n in sys.argv[1:] or SONGS:
        SONGS[n]()
