#!/usr/bin/env python3
"""Fully Ungrounded: battle themes van Bleb Florp, in de stijl van Angine de Poitrine (docs/concept/muziek/ANGINE_STUDIE.md).
Zelfverzonnen riffs; wat we overnemen is de werkwijze: een lus van vaste lengte, een truc met de telling, stapelen, leegmaken,
climax = iedereen dezelfde riff + roffel + landing.
Gebruik: python3.11 tools/grounded/fu_bleb.py [grunt]  -> sound/songs/midi/mus_fu_<naam>.mid"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mido
import fu_themes
from fu_themes import Arr, drums

KICK, SNARE, TOMH, TOML, HAT, OPEN, CRASH = 76, 77, 78, 79, 71, 72, 53
CRASH2, RUIS = 80, 81                                               # echte lange bekkens (25 dec)
R = V = None                                                        # rust; de vorige noot klinkt door


class Kwart(Arr):
    """Arr met kwarttonen: een noot als 63.5 wordt noot 63 met een bend van een halve toonafstand (bereik 2)."""

    GITAAR = {'git': 0, 'haak': 1, 'oct': 2, 'akk': 3}               # begint elk bij een andere aanslag: samen spelen blijft levend

    def q(self, part, bar, pos, ln, note, vel, hard=None):
        ev = self.n(part, bar, pos, ln, math.floor(note), vel)
        if part in self.GITAAR:                                    # elke aanslag een andere opname; zacht alleen laag en naast de tel
            t = self.__dict__.setdefault('beurt', dict(self.GITAAR))
            hard = pos % 8 == 0 or note > 60 if hard is None else hard
            self.extra[part].append((ev[0], mido.Message('program_change', program=(88 if hard else 94) + t[part] % 4)))
            t[part] += 1
        self.__dict__.setdefault('kw', {}).setdefault(part, []).append((ev[0], note - math.floor(note)))

    def build(self, *a, **k):
        for part, ev in getattr(self, 'kw', {}).items():
            x, cur = [(0, mido.Message('control_change', control=20, value=2)), (0, mido.Message('pitchwheel', pitch=0))], 0
            for t, f in sorted(ev):
                if f != cur:
                    x.append((t, mido.Message('pitchwheel', pitch=int(4096 * f))))
                    cur = f
            self.extra[part] += x
        oud = fu_themes.releases                                   # musiclib rekent voor keysplits met release 200 en knipt dan elke
        fu_themes.releases = lambda vg: {**oud(vg), **{p: 50 for p in (*range(88, 92), *range(94, 98))}}   # toon kort af (v1-v3!)
        try:
            super().build(*a, **k)
        finally:
            fu_themes.releases = oud


# ---- grunt: 4/4. Riff van proefclip 56 (Jordi, 25 dec: "ja 56 klopt! en specifiek dat stukje op 4-5 sec [...] voelt echt als angine
# de poitrine"): drie keer dezelfde maat, de vierde eindigt met een trapje van kwarttonen. Dicht bij huis, geen rust, geen tritonus.
D, G = 47, 12                                                       # B; de gitaar speelt een octaaf boven D, de bas een eronder
CEL = [0, -2, 0, 0, 3, 2, 0, 0]
TRAP = [2, 2.5, 3, 3.5]
STAART = [CEL[:4] + TRAP,                                           # het trapje
          CEL[:4] + [10, 10.5, 11, 11.5],                           # hetzelfde trapje hoog, naar een nieuw deel toe
          [7, 5, 3, 2] + TRAP,
          TRAP + TRAP]                                              # twee keer: aanjagen


def riff(st=0):
    return CEL * 3 + STAART[st]


def thuis(x):
    """Brengt een toon naar de open ladder van de riff (1 2 b3 4 5 6 b7); kwarttonen blijven staan."""
    return x + {1: 1, 4: -1, 6: -1, 8: 1, 11: -1}.get(x % 12, 0)


_kop = [0, V, 0, -2, 0, V, 3, 2]
RIFF2 = _kop + [0, V, 0, -2] + TRAP                                  # eindstuk: dezelfde riff zwaarder, trapje om de twee maten
SLOT2 = [_kop + [0, V, -2, V, -5, V, -2, V],                         # het slot om en om laag en hoog
         _kop + [12, V, 10, V, 7, 5, 3, 2],
         _kop + [7, 5, 3, 2] + TRAP,
         CEL + TRAP + TRAP]


SPOREN = [('git', 88, 104, 44, 'ds'), ('haak', 89, 80, 98, 'ds'), ('oct', 90, 84, 82, 'ds'),
          ('akk', 91, 78, 30, 'ds'), ('bas', 92, 74, 64, 'ds'),
          ('kreet', 93, 127, 64, 'ds'), ('kreet2', 93, 127, 64, 'ds'), ('kick', 127, 127, 64, 'drum'),
          ('snare', 127, 120, 64, 'drum'), ('hat', 127, 66, 78, 'drum'), ('tom', 127, 116, 52, 'drum'),
          ('crash', 127, 84, 64, 'drum'), ('ruis', 127, 84, 64, 'drum'), ('psg', 6, 40, 64, 'psg')]
VOLGORDE = ['kreet', 'kreet2', 'snare', 'kick', 'git', 'bas', 'haak', 'oct', 'akk', 'tom', 'crash', 'ruis', 'hat']


def lang_drums(a, d, roffel):
    """Lange versie (25 dec, Jordi: "bij Angine de Poitrine gaan drums sneller en voor het gehoor harder spelen, met veel bekkens ook
    erbij"). De riff herhaalt, de drums klimmen: 0 gewone beat, 1 open hihat, 2 dubbel zo snel (snare op elke tel ertussen), 3 zestienden.
    ruis = om de hoeveel zestienden het crash-ride-bekken; zo valt het hoog niet meer stil, zoals gemeten in Yor Zarad en Sarniezz."""
    P = {0: ([(0, 118), (6, 92), (8, 112)], [(4, 112), (12, 116)]),
         1: ([(0, 120), (3, 90), (6, 100), (8, 114), (11, 90)], [(4, 116), (12, 120), (7, 50), (10, 56), (15, 62)]),
         2: ([(0, 122), (4, 116), (8, 122), (12, 116), (15, 88)], [(2, 116), (6, 120), (10, 116), (14, 122)]),
         3: ([(0, 124), (3, 92), (4, 118), (8, 124), (11, 92), (12, 118), (15, 96)],
             [(2, 120), (6, 124), (10, 120), (14, 127), (5, 60), (7, 66), (9, 70), (13, 78)])}

    def wis(b, n, delen=('kick', 'snare', 'hat')):
        s, e = a.t(b, 0), a.t(b + n, 0)
        for k in delen:
            a.parts[k] = [x for x in a.parts[k] if not s <= x[0] < e]

    def trap(b, n, stand, ruis=0, vast=()):
        for m in range(b, b + n):
            if m in vast:                                          # deze maat heeft een eigen roffel
                continue
            wis(m, 1)
            drums(a, 'kick', m, P[stand][0], KICK); drums(a, 'snare', m, P[stand][1], SNARE)
            if ruis:
                for p in range(0, 16, ruis):
                    a.n('ruis', m, p, ruis, RUIS, 118 if p % 8 == 0 else 98)
                if stand > 1 and ruis > 2:
                    drums(a, 'hat', m, [(p, 74) for p in range(2, 16, 4)], HAT)
            elif stand == 1:
                drums(a, 'hat', m, [(p, 92) for p in range(2, 16, 4)], OPEN); drums(a, 'hat', m, [(p, 70) for p in range(0, 16, 4)], HAT)
            else:
                drums(a, 'hat', m, [(p, 90 if p % 4 == 0 else 62) for p in range(0, 16, 2)], HAT)

    trap(d['C2'], 4, 1); trap(d['C2'] + 4, 4, 2)                       # tweede lijn: halverwege dubbel zo snel
    trap(d['T'], 4, 1, 4); trap(d['T'] + 4, 4, 2, 4); trap(d['T'] + 8, 4, 3, 4)
    for k, (st, r) in enumerate(((0, 0), (1, 0), (2, 4), (3, 4))):     # dronen: zestien maten dezelfde riff, elke vier een trap op
        trap(d['J'] + 4 * k, 4, st, r)
        if k:                                                      # elke trap wordt aangekondigd
            b = d['J'] + 4 * k - 1
            s = a.t(b, 12)
            a.parts['snare'] = [x for x in a.parts['snare'] if not s <= x[0] < s + a.t(0, 4)]
            roffel(b, 12, 16, 70 + 10 * k, 112 + 5 * k)
    trap(d['K'], 2, 3, 2)
    trap(d['M'], 4, 1, 4); trap(d['M'] + 4, 4, 2, 4); trap(d['M'] + 8, 4, 3, 2)
    f = d['X'] + 2                                                  # tweede climax: kick en snare blijven, het bekken komt erbovenop
    wis(f, 8, ('hat',))
    for m in range(8):
        for p in range(0, 16, 4 if m < 4 else 2):
            a.n('ruis', f + m, p, 4 if m < 4 else 2, RUIS, 120 if p % 8 == 0 else 104)
    trap(f + 12, 4, 2, 4); trap(f + 16, 4, 3, 2)
    # vroeg in het nummer slaan ze zachter, zodat er iets te groeien valt
    for van, tot, g in (('L', 'B', .80), ('B', 'C', .85), ('C', 'C2', .9), ('E', 'F', .92), ('F', 'T', .94), ('J', 'K', None)):
        s, e = a.t(d[van], 0), a.t(d[tot], 0)
        for k in ('kick', 'snare', 'hat', 'tom'):
            for x in a.parts[k]:
                if s <= x[0] < e:
                    x[3] = int(x[3] * (g or .84 + .16 * ((x[0] - s) // a.t(4, 0)) / 3))
    for x in a.parts['crash']:                                      # het echte bekken, dat mag uitklinken
        x[2] = CRASH2
        x[1] = x[0] + a.t(0, 10)
    a.parts['crash'].sort()
    for x, y in zip(a.parts['crash'], a.parts['crash'][1:]):
        x[1] = min(x[1], y[0])


# v13 (Jordi: "het is of 5,41 of 5,58. de laatste noot voor de bleh moet hetzelfde zijn als in de originele intro en daar moet die zo
# natuurlijk mogelijk en kort mogelijk naar toe werken"): (laatste noot van het origineel, [(plaats, lengte, toon)], plaats van de slotnoot)
ROUTES = {'a1': (47, [], 32),                                      # 5,41: C# en meteen B
          'a2': (46, [(30, 4, 14)], 34),                           # C# twee keer zo lang, dan B: zo eindigt ook de lange intro
          'a3': (46, [(30, 1, 15.5), (31, 1, 15), (32, 1, 14.5), (33, 1, 14)], 34),  # het trapje van de lange intro, vier keer zo snel
          'b1': (48, [], 34),                                      # 5,58: G# en meteen B
          'b2': (48, [(34, 2, 17)], 36),                           # G# E B: zo zakt het loopje zelf ook (3,1-3,5 s)
          'b3': (48, [(34, 4, 14)], 38),                     # G#, lange C#, B
          # v14 (Jordi over a2: "daar zit net een stilte voor de lage b die wat gek klinkt"): de bas en de kick sloegen midden in de lange C#
          # aan en stopten vlak voor de slotnoot; nu loopt de bas door en sluit de C# aan. Vierde getal: slotnoot zo lang op volle sterkte
          # (zestienden) zonder wegzakken, dan 0,35 s stilte, zoals in de lange intro (16)
          'c1': (46, [(30, 4, 14)], 34, 0), 'c2': (46, [(30, 4, 14)], 34, 12), 'c3': (46, [(30, 4, 14)], 34, 16),
          'd1': (47, [], 32, 12), 'd2': (47, [], 32, 16),
          # v15 (Jordi over v14: "de noot voor de bleh [blijft] langer [...] hangen, iets te lang", bij clip 2 = d2): slotnoot 0,52-1,31 s
          'e1': (47, [], 32, 6), 'e2': (47, [], 32, 8), 'e3': (47, [], 32, 10),
          'e4': (47, [], 32, 13), 'e5': (47, [], 32, 14), 'e6': (47, [], 32, 15)}


# flarden van het hoge deuntje: (noten, eind) van vraag, antwoord en lange lijn. Jordi: "ik zie korte flarden zitten, maar dan de flarden iets langer"
FLARD = {'flarden': ((5, 14), (5, 11), (3, 22)), 'flarden2': ((6, 18), (7, 15), (4, 32)), 'flarden3': ((8, 23), (7, 15), (5, 42))}


def grunt(naam='vs_bleb', versie='basis', knop=0, kort=False, slot=47, deun='flarden3', na=None):
    """versie: basis; funk = break en daarna een funky bas in plaats van het lege stuk; extra = na de landing nog een climax eroverheen.
    na: functie(a, L) die het nummer na de intro overneemt (fu_klunp.py); zo blijft de intro van het hele team dezelfde code."""
    a = Kwart(naam, 172, SPOREN)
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
        reeks(part, bar, riff(st), shift, vel, 2, range(0, 32, 8), dubbel)

    def lijn(part, bar, noten, eind, shift=0, vel=108):
        for (p, x), (q, _) in zip(noten, noten[1:] + [(eind, 0)]):
            a.q(part, bar, p, q - p, D + thuis(x) + shift, vel)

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

    def tutti(b, p, x, ln=2, v=116):
        for part, sh in (('git', G), ('bas', -12), ('oct', 24)):
            a.q(part, b, p, ln, D + sh + x, v)
        a.n('kick', b, p, .75, KICK, 122); a.n('snare', b, p, .75, SNARE, 112)

    def funk(b0):
        """Break van twee maten, dan 28 maten met een nieuwe bas: korte tonen, octaafsprongen, gaten waar de kick in valt, en elke
        vier maten het kwarttoontrapje naar huis. Laag voor laag voller; op het laatst komt onze riff er weer overheen."""
        for p, x in ((0, 3), (3, 2), (6, 0)):
            tutti(b0, p, x)
        knal(b0); knal(b0, 6)
        a.n('kreet', b0 + 1, 4, 7, 60, 127); a.n('kreet2', b0 + 1, 4, 7, 56, 127)
        een = [(0, 0, 2), (3, 0, 1), (4, 12, 1), (6, 10, 1), (7, 12, 1), (10, 0, 1), (11, 3, 1), (12, 5, 1), (14, 3, 1)]
        twee = [(0, 0, 2), (3, 0, 1), (4, 12, 1), (7, 10, 1), (8, 7, 1), (10, 5, 1), (12, 2, 1), (13, 2.5, 1), (14, 3, 1), (15, 3.5, 1)]
        vier = [(0, 0, 2), (3, 0, 1), (4, 12, 1), (6, 15, 1), (7, 12, 1), (9, 10, 1), (10, 7, 1), (12, 10, 1), (13, 10.5, 1), (14, 11, 1), (15, 11.5, 1)]
        if versie.startswith('lang'):                              # v6 (Jordi over v5: "doet nu weer het doom ding", "afgekapt"): tonen lopen
            trapje = [(8, 2, 2), (10, 2.5, 2), (12, 3, 2), (14, 3.5, 2)]                        # door tot de volgende, trapje in achtsten
            hoogtrap = [(8, 10, 2), (10, 10.5, 2), (12, 11, 2), (14, 11.5, 2)]
            if versie == 'lang':                                   # A: dezelfde noten als v5
                een = [(0, 0, 3), (3, 0, 1), (4, 12, 2), (6, 10, 1), (7, 12, 2), (10, 0, 1), (11, 3, 1), (12, 5, 2), (14, 3, 2)]
                twee = [(0, 0, 3), (3, 0, 1), (4, 12, 3), (7, 10, 1)] + trapje
                vier = [(0, 0, 3), (3, 0, 1), (4, 12, 2), (6, 15, 1), (7, 12, 1)] + hoogtrap
                if knop:                                           # v7 (Jordi over A: "al erg goed", doom "heeeeeel licht nog te horen"):
                    een, twee, vier = [[(0, 0, 4)] + x[2:] for x in (een, twee, vier)]    # 1: geen tweede tik op de lage grondtoon
                if knop > 1:                                       # 2: ook niet terugspringen naar laag midden in de maat
                    een = [(p, 7 if p == 10 else x, n) for p, x, n in een]
            else:                                                  # B: niet telkens terug naar de lage grondtoon, maar lopen
                een = [(0, 0, 3), (3, 3, 1), (4, 5, 2), (6, 7, 3), (10, 5, 2), (12, 3, 2), (14, 2, 2)]
                twee = [(0, 0, 3), (3, 7, 1), (4, 12, 2), (6, 10, 2)] + trapje
                vier = [(0, 0, 3), (3, 3, 1), (4, 5, 2), (6, 7, 2)] + hoogtrap
        f = b0 + 2
        for m in range(28):
            pat = (een, twee, een, vier)[m % 4]
            if versie.startswith('lang') and m >= 12 and m % 2:    # zodra de riff eroverheen speelt eindigt de bas met de riff mee
                pat = [(p, x, min(n, 8 - p)) for p, x, n in pat if p < 8] + (trapje if m % 4 == 3 else [(8, 3, 2), (10, 2, 2), (12, 0, 2), (14, 0, 2)])
            sh = 3 if m >= 12 and m % 8 == 6 else 0                  # een uitstapje naar de kleine terts, zoals hun bas ook even weggaat
            for p, x, ln in pat:
                a.q('bas', f + m, p, ln, D - 12 + x + (sh if p < (8 if versie.startswith('lang') else 12) else 0), 122 if p in (0, 4) else 104)
            drums(a, 'kick', f + m, [(0, 122), (3, 96), (10, 110)] + ([(13, 88)] if m % 2 else []), KICK)
            drums(a, 'hat', f + m, [(p, 88 if p % 4 == 2 else 60) for p in range(0, 16, 1 if m >= 20 else 2)], HAT)
            if m >= 4:
                drums(a, 'snare', f + m, [(4, 118), (12, 120)] + ([(7, 44), (9, 48), (15, 56)] if m >= 8 else []), SNARE)
            if m >= 8:                                             # gitaar prikt in de gaten van de bas
                if versie.startswith('lang'):
                    for p, x in ((2, 12), (5, 15), (9, 14), (13, 12))[:2 if m % 2 else 4]:
                        a.q('haak', f + m, p, 2, D + 12 + x, 104)
                for p, x in () if versie.startswith('lang') else ((2, 12), (5, 15), (9 if m % 4 < 3 else 8, 14), (13, 12))[:3 if m % 2 or m % 4 == 3 else 4]:
                    a.q('haak', f + m, p, 1, D + 12 + x, 104)
        for k in range(4):                                         # de riff komt terug, eerst zacht
            speel('git', f + 12 + 4 * k, 0, G, 74 + 8 * k)
        lijn('oct', f + 20, [(0, 19), (6, 22), (12, 24), (22, 22), (28, 19), (32, 24), (38, 27), (44, 29), (50, 27), (56, 26), (58, 26.5), (60, 27), (62, 27.5)], 64, 0, 100)
        lijn('oct', f + 24, [(0, 31), (6, 29), (12, 27), (22, 29), (28, 31), (32, 34), (38, 31), (44, 29), (50, 27), (56, 26), (58, 26.5), (60, 27), (62, 27.5)], 64, 0, 108)
        for m in range(0, 28, 4):
            knal(f + m, v=90 + m)
        for m in range(3, 28, 4):
            drums(a, 'tom', f + m, [(13, 88), (14, 98), (15, 108)], TOMH)
        return f + 28

    def tekeer(b0):
        """Nog een climax over de climax: eerst gaten (Yor Zarad), dan alles twee keer zo snel aangeslagen op dezelfde riff, dan een
        trap van een heel octaaf in kwarttonen met een roffel eronder, en een laatste landing. De klok blijft gelijk."""
        for p, x in ((0, 0), (3, 3), (6, 2)):
            tutti(b0, p, x)
        knal(b0)
        tutti(b0 + 1, 0, 0); drums(a, 'snare', b0 + 1, [(12, 60), (13, 84), (14, 104), (15, 124)], SNARE)
        f = b0 + 2
        hoog = ((24, 27), (26, 29), (27, 31), (31, 34))
        for m in range(8):
            if versie.startswith('lang'):                          # v6: alleen de drums zijn dubbel zo snel, de gitaren klinken door
                for i, x in enumerate(CEL[:4] + TRAP if m % 4 == 3 else CEL):
                    a.q('git', f + m, 2 * i, 2, D + G + x, 118 if i % 4 == 0 else 106); a.q('bas', f + m, 2 * i, 2, D - 12 + x, 122 if i % 4 == 0 else 110)
                if m % 4 == 3:                                     # het trapje spelen ze samen
                    for i, x in enumerate(TRAP):
                        a.q('oct' if m >= 4 else 'haak', f + m, 8 + 2 * i, 2, D + 24 + x, 110)
                for i in range(4 if m % 4 == 3 else 8):            # drie achtsten rond: lang, kort
                    q = (i + 8 * m) % 3
                    ln = 4 if q == 0 and i not in (3, 7) else 2
                    if q != 1 or i == 0:
                        a.q('oct' if m >= 4 else 'haak', f + m, 2 * i, ln, D + thuis(hoog[m // 2][q > 1]), 114 if q == 0 else 96)
            for i, x in () if versie.startswith('lang') else enumerate(CEL[:4] + TRAP if m % 4 == 3 else CEL):
                for q in (0, 1):
                    a.q('git', f + m, 2 * i + q, 1, D + G + x, 118 - 16 * q); a.q('bas', f + m, 2 * i + q, 1, D - 12 + x, 122 - 14 * q)
            for p in () if versie.startswith('lang') else range(16):   # drie zestienden rond over de vier heen
                x = hoog[m // 2][(p + 16 * m) % 3 > 1]
                a.q('oct' if m >= 4 else 'haak', f + m, p, 1, D + thuis(x), 116 if (p + 16 * m) % 3 == 0 else 84)
            drums(a, 'kick', f + m, [(p, 122 if p % 4 == 0 else 104) for p in range(0, 16, 2)], KICK)
            drums(a, 'snare', f + m, [(p, 118 if p % 8 == 4 else 80 + 3 * m) for p in (range(2, 16, 4) if m < 4 else range(1, 16, 2))] + [(4, 122), (12, 122)], SNARE)
            drums(a, 'hat', f + m, [(p, 96) for p in range(0, 16, 4)], OPEN)
            if m % 2 == 1:
                drums(a, 'tom', f + m, [(10, 96), (11, 100), (13, 108), (14, 114)], TOMH if m % 4 == 1 else TOML)
            if m % 2 == 0:
                knal(f + m, v=104)
        t = f + 8
        for i in range(24):                                        # de lange trap: elke achtste een kwarttoon hoger, drie maten
            for part, sh in (('git', G), ('bas', -12), ('oct', 24)):
                a.q(part, t, 2 * i, 2, D + sh + i * .5, 92 + i)
        for i in range(8):
            for part, sh in (('git', G), ('bas', -12), ('oct', 24)):
                a.q(part, t + 3, 2 * i, 2, D + sh + 12, 116)
        for i in range(64):
            a.n('snare', t, i, .75, SNARE, 40 + 86 * i / 63)
            if i % 4 == 0:
                a.n('kick', t, i, .75, KICK, 84 + 38 * i / 63)
            if i >= 32 and i % 2 == 0:
                a.n('tom', t, i, .75, TOMH if i % 4 else TOML, 70 + 50 * i / 63)
        knal(t, v=84)
        w = t + 4
        a.n('kreet', w, 0, 8, 60, 127); a.n('kreet2', w, 0, 8, 56, 127)
        for k, slot in enumerate((1, 3)):
            b = w + 4 * k
            zwaar(b, slot, 112); reeks('oct', b, RIFF2 + SLOT2[slot], 24, 108); dreun(b, 4); knal(b); knal(b + 2, v=100)
        return w + 8

    # ---- intro (8 maten): het vallende loopje (maat 0-1 zoals in v1), maar het breekt niet meer af: dezelfde figuur in drieen
    # gaat steeds trager, van zestienden naar achtsten naar kwarten, tot alleen de grondtoon overblijft; dan de kreet
    if kort:                                                       # v8 (Jordi over v7: het loopje "afgemaakt", de kreet "pas zodra die
        val = [thuis(24 - g + k) for g in range(32) for k in (0, 7, 5)]                     # stilvalt zoals bij de originele intro")
        for i in range(32):                                        # maat 0-1: het loopje, precies als in de lange intro
            a.q('git' if i % 2 == 0 else 'haak', i // 16, i % 16, 1, D + val[i], 112 if i % 3 == 0 else 88)
        VOL = {'git': 104, 'bas': 74, 'haak': 80}                  # gelijk aan SPOREN
        for b in range(2):
            a.q('bas', b, 0, 12, D - 12, 114); drums(a, 'kick', b, [(0, 116), (4, 96), (8, 110), (12, 96)], KICK)
        knal(0)
        L, kb, kp = 5, 4, 0                                            # plaats van de kreet in maat 4
        route = ROUTES.get(slot)
        if slot in ('thuis', 'eigen') or isinstance(slot, int) or route:                             # v11 (Jordi: in de originele intro "gaat die dan allerlei kanten op
            stop = slot if isinstance(slot, int) else route[0] + 1 if route else 41           # v12 (Jordi: "net te vroeg", "op diverse momente stoppen"): 42-47
            for i in range(32, stop):                                # terwijl ik denk dat die daar zou kunnen stoppen", tussen 4 en 5 s):
                b, p = 2 + (i - 32) // 8, (i - 32) % 8 * 2         # noot voor noot het origineel, tot het accent op 4,36 s
                a.q('git', b, p, 2, D + val[i] + 12 * (val[i] < 10), 112 if i % 3 == 2 else 92)
                if i % 3 == 2:
                    a.q('haak', b, p, 5 if not route else min(5, route[2] - (i - 32) * 2), D + 12 + val[i], 92)
            drums(a, 'kick', 2, [(0, 114), (6, 88), (12, 96)], KICK); drums(a, 'tom', 2, [(3, 70), (9, 82)], TOML)
            a.q('bas', 2, 0, 16, D - 12, 114)
            hb, hp, hl = 3, 2, 10
            if stop > 41:                                          # posities in zestienden vanaf maat 2, zoals in de lange intro
                w = route[2] if route else (stop - 32) * 2
                for p, ln, x in route[1] if route else ():
                    a.q('git', 2, p, ln + .3 * (len(route) > 3), D + x, 108, True)
                    if p == 30 and ln == 4:                                 # het accent op 5,41 s houdt de tweede gitaar
                        a.q('haak', 2, p, w - p, D + 12 + val[47], 92)
                door = route and len(route) > 3
                if door:
                    a.q('bas', 2, 16, w - 16 + .3, D - 12, 114)
                for m in range(16, min(w, 32) if door else w, 16):
                    if not door:
                        a.q('bas', 2, m, min(16, w - m), D - 12, 114)
                    drums(a, 'kick', 2, [(m + p, v) for p, v in ((0, 114), (6, 88), (12, 96)) if m + p < w - 1], KICK)
                    drums(a, 'tom', 2, [(m + p, v) for p, v in ((3, 70), (9, 82)) + (((14, 92),) if m > 16 else ()) if m + p < w - 1], TOML)
                kr = w + 10 if route or stop == 47 else w + 12                  # kreet na het uitsterven; de riff op de eerste halve maat daarna
                vol = route[3] if door else 0
                kr = w + vol + 4 if vol else kr
                L = 2 + -(-(kr + 7) // 8) * .5
                kb, kp, hb, hp, hl = 2, kr, 2, w, vol or kr - w - 2
        else:                                                      # v10: zijn laatste vier noten uitlopend (A) of in tempo (B)
            tempo = slot == 'tempo'
            drums(a, 'tom', 1, [(11, 78), (14, 90)], TOML)
            LN = (1, 1, 1, 1) if tempo else (3, 4, 4, 5)                # tempo: in hetzelfde tempo naar huis; anders uitlopend
            p = 0
            for i, ln in enumerate(LN):
                a.q('git' if i % 2 == 0 else 'haak', 2, p, ln, D + val[32 + i], (112 if (32 + i) % 3 == 0 else 88) if tempo else 104)
                p += ln
            a.q('bas', 2, 0, 4 if tempo else 12, D - 12, 114); a.n('kick', 2, 0, .75, KICK, 112)
            if not tempo:
                a.n('kick', 2, 7, .75, KICK, 96); a.n('tom', 2, 11, .75, TOML, 84)
            hb, hp, hl = (2, 4, 24) if tempo else (3, 0, 12)
        eind = [('git', 12), ('bas', -12)]                         # thuis, laag; maat 4: de kreet, alleen
        if slot == 'eigen' or isinstance(slot, int):               # stoppen op de noot die het origineel daar speelt
            eind = [('git', val[stop] + 12 * (val[stop] < 10)), ('bas', -12)] + ([('haak', 12 + val[stop])] if stop % 3 == 2 else [])
        for part, sh in eind:
            a.q(part, hb, hp, hl, D + sh, 114, True if route else None)
            if route and len(route) > 3 and route[3]:
                continue
            van, duur = (hp + 16 * (hb - 3), hl) if hl < 12 else (0, 12)         # uitsterven in plaats van dichtknijpen
            for k in range(duur):
                a.cc(part, a.t(3, 0) + (a.t(3, 1) - a.t(3, 0)) * (van + k), 7, round(VOL[part] * (1 - k / duur) ** .7) if k else VOL[part])
            a.cc(part, a.t(L, 0) - (a.t(3, 1) - a.t(3, 0)) * 2, 7, VOL[part])
        a.n('kick', hb, hp, .75, KICK, 118); knal(hb, hp, 100)
        a.n('kreet', kb, kp, 7, 60, 127); a.n('kreet2', kb, kp, 7, 56, 127)
        drums(a, 'snare', L - 1, [(13, 90), (14, 104), (15, 120)], SNARE)
    else:
        knal(0)
        val = [thuis(24 - g + k) for g in range(32) for k in (0, 7, 5)]
        for i in range(32):
            a.q('git' if i % 2 == 0 else 'haak', i // 16, i % 16, 1, D + val[i], 112 if i % 3 == 0 else 88)
        for i in range(32, 56):                                        # achtsten, maat 2-4
            p = (i - 32) * 2
            a.q('git', 2, p, 2, D + val[i] + 12 * (val[i] < 10), 112 if i % 3 == 2 else 92)
            if i % 3 == 2:                                             # het accent van de groep: tweede gitaar klinkt door
                a.q('haak', 2, p, 5, D + 12 + val[i], 92)
        for i, x in enumerate((3.5, 3, 2.5, 2)):                       # het trapje omlaag: vooraankondiging
            a.q('git', 5, 4 * i, 4, D + G + x, 108)
        a.q('git', 6, 0, 16, D + G, 112)
        for b in range(6):
            a.q('bas', b, 0, 12 if b < 2 else 16, D - 12, 114)
            drums(a, 'kick', b, [(0, 116), (4, 96), (8, 110), (12, 96)] if b < 2 else [(0, 114), (6, 88), (12, 96)], KICK)
            if b >= 2:
                drums(a, 'tom', b, [(3, 70), (9, 82)] + ([(14, 92)] if b > 3 else []), TOML)
        a.q('bas', 6, 0, 16, D - 12, 118); a.n('kick', 6, 0, .75, KICK, 118); knal(6)
        a.n('kreet', 7, 4, 7, 60, 127); a.n('kreet2', 7, 4, 7, 56, 127)              # twee stemmen, een grote terts uit elkaar
        drums(a, 'snare', 7, [(13, 90), (14, 104), (15, 120)], SNARE)

    if na:
        for k in ('kick', 'snare', 'hat', 'tom'):                  # wat lang_drums achteraf met de intro doet: opmaat zachter, echt bekken
            for x in a.parts[k]:
                if x[0] >= a.t(5, 0):
                    x[3] = int(x[3] * .8)
        for x in a.parts['crash']:
            x[1:3] = x[0] + a.t(0, 10), CRASH2
        return na(a, L)
    schuif = L - 5 if kort else 0                                  # langere korte intro: het hele nummer erna schuift als een blok op
    bak = lambda: [d for d in (a.parts, a.ccs, a.extra, a.kw)]
    voor = [{p: len(v) for p, v in d.items()} for d in bak()]
    L = 5 if kort else 8
    # ---- A: de riff alleen met bas en kick, na vier maten de hele beat
    for k in range(2):
        speel('git', L + 4 * k, k, G, 100); speel('bas', L + 4 * k, k, -12, 108)
    beat(L, 4, 0); beat(L + 4, 4, 1); knal(L); knal(L + 4, v=96)

    # ---- B: tweede gitaar antwoordt hoog zodra de riff thuis is (laatste twee achtsten van de maat); het trapje spelen ze samen
    B = L + 8

    def gaten(b, vel=108):
        for m, (x, y) in enumerate(((24, 22), (24, 27), (24, 22))):
            for p, z in ((12, x), (13, x), (14, y), (15, y)):
                a.q('haak', b + m, p, 1, D + z, vel - 14 * (p % 2))
        for i, x in enumerate(TRAP):
            a.q('haak', b + 3, 8 + 2 * i, 2, D + 24 + x, vel)

    for k in range(2):
        speel('git', B + 4 * k, 0, G, 96); speel('bas', B + 4 * k, 0, -12, 108); gaten(B + 4 * k)
        if k:
            for g in range(8):
                a.q('oct', B + 7, g * 2, 2, D + G + STAART[2][g], 100)
    beat(B, 8, 2); knal(B)

    # ---- C: eigen lijn in vieren boven de drieen van de riff (vraag octaver, antwoord tweede gitaar)
    C = B + 8
    vraag = [(0, 19), (2, 19), (6, 22), (8, 24), (12, 25), (14, 24), (18, 22), (20, 19), (24, 18), (26, 18), (28, 19)]
    vraag2 = [(0, 24), (2, 24), (6, 27), (8, 30), (12, 31), (14, 30), (18, 27), (20, 25), (24, 24), (26, 25), (28, 24)]
    antw = [(0, 30), (1, 30), (4, 27), (6, 26.5), (8, 25), (9, 25), (12, 24), (16, 30), (17, 30), (20, 31), (22, 30), (24, 26), (26, 26.5), (28, 27), (30, 27.5)]      # eindigt samen met het trapje
    for k in range(2):
        speel('git', C + 4 * k, 0, G, 88); speel('bas', C + 4 * k, 0, -12, 110)
        # deun: proeven met het hoge deuntje van 0:30-0:52 (Jordi, 25 dec: "het typische deuntje waar ik me telkens aan erg"); 'flarden3' gekozen (Jordi: "7, maak het nummer definitief complet"); None = de oude doorlopende lijn
        if deun in FLARD:                                          # alleen het begin van elke zin, dan rust
            (n1, e1), (n2, e2), _ = FLARD[deun]
            lijn('oct', C + 4 * k, (vraag2 if k else vraag)[:n1], e1, 0, 112)
            lijn('haak', C + 4 * k + 2, antw[:n2], e2, 0 if k else -12, 108)
        elif deun != 'zonder':
            lijn('oct', C + 4 * k, vraag2 if k else vraag, 32, -12 if deun == 'laag' and k else 0, 96 if deun == 'laag' else 112)
            lijn('haak', C + 4 * k + 2, antw, 32, 0 if k and deun != 'laag' else -12, 96 if deun == 'laag' else 108)
    beat(C, 8, 3); knal(C); knal(C + 4, v=96)

    # ---- C2: nog acht maten door. Het antwoord van de tweede gitaar komt terug, de octaver draagt een lange lijn
    C2 = C + 8
    lang = [[(0, 31), (12, 30), (18, 27), (24, 30), (36, 31), (42, 34), (48, 33), (54, 31), (56, 26), (58, 26.5), (60, 27), (62, 27.5)],
            [(0, 34), (12, 36), (18, 34), (24, 31), (36, 30), (42, 27), (48, 27), (54, 24), (56, 26), (58, 26.5), (60, 27), (62, 27.5)]]
    for k in range(2):
        b = C2 + 4 * k
        speel('git', b, 3 if k else 0, G, 92); speel('bas', b, 3 if k else 0, -12, 110); gaten(b, 100)
        if deun in FLARD:
            lijn('oct', b, lang[k][:FLARD[deun][2][0]], FLARD[deun][2][1], 0, 108)
        elif deun not in ('zonder', 'vraag'):
            lijn('oct', b, lang[k], 64, -12 if deun == 'laag' else 0, 92 if deun == 'laag' else 108)
    beat(C2, 4, 3, False); beat(C2 + 4, 4, 4, False); knal(C2); knal(C2 + 4)
    for b in range(8):
        drums(a, 'hat', C2 + b, [(p, 84) for p in (2, 6, 10, 14)], OPEN)

    E = C2 + 8
    F = E + 16
    if versie in ('funk', 'lang', 'lang_b'):
        F = funk(E)
    else:
        # ---- D: leeg, zestien maten. Bas met een halve riff, toms; de gitaar legt lange tonen die langs de ladder klimmen en telkens
        # met het trapje eindigen; na acht maten tikt de tweede gitaar erdoorheen
        for k in range(4):
            reeks('bas', E + 4 * k, [0, V, 0, V, 3, 2, 0, V] * 3 + STAART[0], -12, 110)
            for m, x in enumerate(((0, 3, 5), (5, 7, 5), (7, 10, 9), (10, 12, 14))[k]):
                a.q('akk', E + 4 * k + m, 0, 16, D + G + x, 92 + 4 * k)
            for i, x in enumerate([2, 2.5, 3, 3.5]):
                a.q('akk', E + 4 * k + 3, 8 + 2 * i, 2, D + G + x + (12 if k == 3 else 0), 96 + 4 * k)
            a.q('akk', E + 4 * k + 3, 0, 8, D + G + (0, 3, 7, 12)[k], 92 + 4 * k)
        for b in range(16):
            drums(a, 'tom', E + b, [(0, 104), (3, 78), (6, 92), (11, 80), (14, 88)], TOML if b % 2 == 0 else TOMH)
            drums(a, 'kick', E + b, [(0, 110)] + ([(8, 100)] if b >= 8 else []), KICK)
            if b >= 8:
                drums(a, 'hat', E + b, [(p, 50 + 3 * b) for p in range(2, 16, 4)], OPEN)
                for p in (4, 5, 12, 13):
                    a.q('haak', E + b, p, 1, D + 24 + (0, 3, 5, 7)[b // 2 - 4], 60 + 3 * b)
        knal(E, v=90); knal(E + 8, v=84)

    # ---- E: opbouw. Zelfde riff, elke twee maten meer slagen; laatste maat alleen riff + roffel van zacht naar hard
    for k in range(2):
        speel('git', F + 4 * k, 3 * k, G, 86 + 6 * k, dubbel=bool(k)); speel('bas', F + 4 * k, 3 * k, -12, 108)
    speel('oct', F + 4, 3, 24, 88)
    beat(F, 2, 0); beat(F + 2, 2, 1); beat(F + 4, 2, 3)
    drums(a, 'kick', F + 6, [(p, 104) for p in range(0, 16, 2)], KICK)
    drums(a, 'hat', F + 6, [(p, 80) for p in range(0, 16, 2)], OPEN)
    roffel(F + 6, 0, 16, 30, 70); roffel(F + 7, 0, 16, 66, 112)
    drums(a, 'kick', F + 7, [(0, 110), (4, 112), (8, 116), (12, 120)], KICK)

    # ---- F: eerste top (12 maten). Landing met kreet; iedereen de riff, elke vier maten een ander slot
    T = F + 8
    a.n('kreet', T, 0, 8, 60, 127); a.n('kreet2', T, 0, 8, 56, 127)
    for k, st in enumerate((2, 1, 0)):
        b = T + 4 * k
        speel('git', b, st, G, 100, dubbel=k > 0); speel('bas', b, st, -12, 114)
        if k == 0:
            speel('oct', b, st, 24, 104)
        top = ([(0, 24), (4, 25), (8, 27), (12, 30), (16, 31), (24, 30), (28, 27), (32, 30), (36, 27), (40, 25), (44, 24)],
               [(0, 31), (4, 30), (8, 27), (12, 30), (16, 34), (24, 33), (28, 30), (32, 31), (36, 30), (40, 27), (44, 25)],
               [(0, 36), (4, 34), (8, 31), (12, 34), (16, 36), (24, 37), (28, 36), (32, 34), (36, 31), (40, 30), (44, 27)])[k]
        for i, (p, x) in enumerate(top):                          # snel aangeslagen eigen lijn hoog erboven
            if k == 0 and p < 12:                                 # de landing is voor de kreet
                continue
            for t in range((top[i + 1][0] if i + 1 < len(top) else 48) - p):
                a.q('haak', b, p + t, 1, D + thuis(x) - (12 if x > 33 else 0), 112 if t % 4 == 0 else 86)
            a.n('psg', b, p, 3.6, D + thuis(x), 100)
        beat(b, 3, 4 if k else 3, False)
        for m in range(4):
            drums(a, 'hat', b + m, [(p, 92) for p in (2, 6, 10, 14) if m % 2 or p > 2], OPEN)
        beat(b + 3, 1, 3 if k < 2 else 2, False)
        drums(a, 'tom', b + 3, [(8, 90), (9, 94), (10, 100), (12, 104), (13, 108), (14, 114)], TOMH)
        knal(b); knal(b + 2, v=92)

    # ---- G: afbreken (4 maten): stoten met gaten, dan een loopje
    H = T + 12
    for b in range(3):
        ps = ((0, 3, 6), (0, 3, 6, 9), (0, 2, 4, 6, 8, 10, 12, 14))[b]
        for i, p in enumerate(ps):
            x = (0, 2, 0, 3)[i % 4]
            a.q('bas', H + b, p, 2, D - 12 + x, 116); a.q('git', H + b, p, 2, D + G + x, 112); a.q('oct', H + b, p, 2, D + 24 + x, 104)
            a.n('kick', H + b, p, .75, KICK, 118); a.n('snare', H + b, p, .75, SNARE, 104)
        knal(H + b, v=100)
    drums(a, 'tom', H, [(10, 84), (11, 92), (12, 100), (14, 108), (15, 112)], TOMH)
    drums(a, 'tom', H + 1, [(12, 96), (13, 100), (14, 108), (15, 114)], TOML)
    for i in range(16):
        a.q('git' if i % 2 else 'haak', H + 3, i, 1, D + G + thuis(15 - i + (0, 7, 5)[i % 3]), 92 + i)
        a.n('snare', H + 3, i, .75, SNARE, 60 + 4 * i)
    drums(a, 'kick', H + 3, [(0, 112), (4, 112), (8, 112), (12, 118)], KICK)
    for p in (0, 6, 12):
        a.q('bas', H + 3, p, 4, D - 12, 112)

    # ==== eindstuk (nieuw in v2, volgorde van gebeurtenissen zoals in het slot van Sarniezz, eigen noten) ====
    # ---- I: dun. De bas valt weg, alleen de nieuwe riff op een gitaar en een hihat
    I = H + 4
    a.q('git', I, 0, 16, D + G, 112); a.n('kick', I, 0, .75, KICK, 118); knal(I)
    reeks('git', I + 1, RIFF2[8:], G, 84)
    reeks('git', I + 2, RIFF2, G, 88)
    for b in range(1, 4):
        drums(a, 'hat', I + b, [(p, 72) for p in range(0, 16, 4)], HAT)
        drums(a, 'kick', I + b, [(0, 84)] if b < 3 else [(0, 92), (8, 96), (12, 100), (14, 104)], KICK)
    drums(a, 'snare', I + 3, [(12, 88), (14, 100), (15, 112)], SNARE)

    # ---- J: dronen. Zware riff op de tel, zestien maten lang; slot om en om laag en hoog; aparte gitaar erboven in drieen
    def zwaar(b, slot, vel=104):
        """Vier maten: riff, dan riff met een van de sloten."""
        for m, t in ((0, RIFF2), (2, SLOT2[slot])):
            reeks('git', b + m, t, G, vel, 2, (0, 6)); reeks('bas', b + m, t, -12, vel + 12, 2, (0,))

    def dreun(b, maten, open_=True):
        for m in range(b, b + maten):
            drums(a, 'kick', m, [(0, 122), (6, 104), (8, 118)], KICK); drums(a, 'snare', m, [(4, 118), (12, 122)], SNARE)
            drums(a, 'hat', m, [(p, 90 if p % 4 == 0 else 70) for p in range(0 if m > b else 2, 16, 2)], OPEN if open_ else HAT)

    J = I + 4
    for k in range(4):
        b = J + 4 * k
        zwaar(b, k % 2); dreun(b, 4, k % 2 == 1); knal(b, v=100)
        if k:                                                      # drie achtsten rond, tegen de vier van de drums in
            fig = [19, 17, V] if k % 2 else [24, 26, V]
            t = (fig * 10 + [fig[0], 27])
            reeks('oct', b, t, 0, 90 + 4 * k, 2, range(0, 30, 3))
            if k > 1:
                reeks('haak', b, [V if y is V else thuis(y + (3 if k == 2 else 7)) for y in t], 0, 84, 2)

    # ---- K: de bovenste gitaren stoppen, iedereen dezelfde riff; roffel in zestienden, ruim een maat, van zacht naar hard
    K = J + 16
    zwaar(K, 2, 106); reeks('oct', K, RIFF2 + SLOT2[2], 24, 98)
    dreun(K, 2, False)
    drums(a, 'kick', K + 2, [(0, 118), (6, 100), (8, 114)], KICK); drums(a, 'snare', K + 2, [(4, 114)], SNARE)
    roffel(K + 2, 11, 16, 26, 52, False); roffel(K + 3, 0, 16, 56, 127)
    drums(a, 'kick', K + 3, [(0, 100), (4, 106), (8, 112), (12, 120)], KICK)

    # ---- M: landing met kreet; de beat gaat gewoon door, de riff krijgt elke vier maten een ander slot
    M = K + 4
    a.n('kreet', M, 0, 8, 60, 127); a.n('kreet2', M, 0, 8, 56, 127)
    for k, slot in enumerate((1, 0, 3)):
        b = M + 4 * k
        zwaar(b, slot, 110); reeks('oct', b, RIFF2 + SLOT2[slot], 24, 104); dreun(b, 4, k != 1); knal(b)
        if k:
            knal(b + 2, v=94)
    # ---- slot: vier keer raken, stilte, terug naar de kale riff
    N = tekeer(M + 12) if versie in ('extra', 'lang', 'lang_b') else M + 12
    for i, p in enumerate((0, 6, 12, 18)):
        x = (0, 3, 2, 0)[i]                                       # komt thuis
        for part, sh in (('git', G), ('bas', -12), ('oct', 24)):
            a.q(part, N, p, 4 if i < 3 else 6, D + sh + x, 116)
        a.n('kick', N, p, .75, KICK, 122); a.n('snare', N, p, .75, SNARE, 114); knal(N, p, 100)
    drums(a, 'snare', N + 1, [(13, 84), (14, 100), (15, 116)], SNARE)
    END = N + 2
    if versie.startswith('lang'):
        lang_drums(a, dict(L=L, B=B, C=C, C2=C2, E=E, F=F, T=T, H=H, I=I, J=J, K=K, M=M, X=M + 12, N=N, END=END), roffel)
    m = 240 / a.bpm
    print('  tijden:', ' '.join('%s %d:%04.1f' % ((n,) + divmod(b * m, 60)) for n, b in zip(
        'intro riff gaten lijn lijn2 leeg opbouw top1 afbreken dun dronen unisono landing slot einde'.split(),
        (0, L, B, C, C2, E, F, T, H, I, J, K, M, N, END))))
    if schuif:
        dt = a.t(schuif, 0)
        for d, n0 in zip(bak(), voor):
            for p, v in d.items():
                for i in range(n0.get(p, 0), len(v)):
                    e = v[i]
                    v[i] = [e[0] + dt, e[1] + dt, *e[2:]] if d is a.parts else (e[0] + dt, *e[1:])
        L, END = L + schuif, END + schuif
    a.build(L, END, VOLGORDE)


SONGS = {'lang': lambda: grunt('vs_bleb', 'lang', 2, True, 'd1'), 'tempo': lambda: grunt('bleb_tempo', 'lang', 2, True, 'tempo'), 'uitloop': lambda: grunt('bleb_uitloop', 'lang', 2, True, 'uitloop'), 'thuis': lambda: grunt('bleb_thuis', 'lang', 2, True, 'thuis'), 'eigen': lambda: grunt('bleb_eigen', 'lang', 2, True, 'eigen'), 'lang_b': lambda: grunt('bleb_lang_b', 'lang_b'), 'basis': lambda: grunt('bleb_basis'), 'funk': lambda: grunt('bleb_funk', 'funk'), 'extra': lambda: grunt('bleb_extra', 'extra')}
SONGS.update({f's{n}': (lambda n=n: grunt(f'bleb_s{n}', 'lang', 2, True, n)) for n in range(42, 54)})
SONGS.update({n: (lambda n=n: grunt(f'bleb_{n}', 'lang', 2, True, n)) for n in ROUTES})
SONGS.update({n: (lambda n=n: grunt(f'bleb_{n}', 'lang', 2, True, 'd1', n)) for n in ('zonder', 'vraag', 'laag', *FLARD)})   # intro stopt bij noot n
if __name__ == '__main__':
    for n in sys.argv[1:] or SONGS:
        SONGS[n]()
