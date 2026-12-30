#!/usr/bin/env python3
"""Fully Ungrounded: mogelijke nummers, ronde 1 (30 dec). Jordi: "ga alvast wat mogelijke nummers componeren. Begrijp dat je eerst goed research moet
doen naar genres en hoe themes moeten klinken en dat je het niet kan half assen". Hele lussen van 40-75 s, elk met een andere drager; niet in de ROM.
Per nummer eerst twee of drie zingbare lijnen en een bas met een eigen riff (GO_NOGO.md), maten uit THEMA_ONDERZOEK.md.
Gebruik: python3.11 tools/grounded/fu_kandidaten.py [naam ...]; opnemen: MOTIEF=kandidaten python3.11 tools/grounded/motief_opnemen.py <werkmap> [naam ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
import motief_genres2 as g2
from motief_genres2 import *
CLIPS, DUUR = {}, g1.DUUR
MAP = 'docs/concept/muziek/kandidaten/'
UIT = MAP + 'midi/'
g1.UIT = UIT
g2.CLIPS = CLIPS
BPM = {}                                                              # tempo omgerekend naar een maat van 4 tellen, voor solist_check
DKICK, DSNARE, TOM_H, TOM_L, LCRASH = 76, 77, 78, 79, 80


def R(k, part, b, noten, ritme, vel=88, leg=.95):
    """akkoord (of noot) op een ritme: 'x..x..x.'; elke slag klinkt door tot de volgende (of tot een -)."""
    i = 0; L = len(ritme)
    while i < L:
        if ritme[i] in 'xX':
            j = i + 1
            while j < L and ritme[j] == '.': j += 1
            for nt in noten.split('+'): k.n(part, b, i, (j - i) * leg, nt, vel + (10 if ritme[i] == 'X' else 0))
            i = j
        else: i += 1


def zwel(k, part, b, maten, van, tot, stap=4):
    n = maten * k.bl // stap
    for i in range(n + 1): k.a.cc(part, k.a.t(0, k.pos(b, i * stap)), 7, int(van + (tot - van) * i / n))


def motor(k, part, b, tonen, ritme, vel=84):
    """blokgolf (kost geen stem) die door akkoordtonen loopt op een ritme met een gat per maat."""
    t = tonen.split('+'); i = 0
    for x, c in enumerate(ritme):
        if c != '.': k.n(part, b, x, .9, t[i % len(t)], vel); i += 1


def trap(k, maat, **vol):
    """sterkte per partij vanaf een maat: het slotdeel moet echt groter zijn dan het begin."""
    for q, v in vol.items(): k.a.cc(q, k.a.t(0, k.pos(maat, 0)), 7, v)


def P(k, part, van, regels, vel=98, leg=.96, tr=0):
    """regels = maten onder elkaar vanaf `van`; '' = rust."""
    for i, t in enumerate(regels):
        if t: k.m(part, van + i, t, vel, leg, tr)


def BPMS(naam, bpm, bl=16): BPM[naam] = bpm * 16 / bl


# ================================================================================================ 1. wild gevecht (chicha)
@clip('Wild gevecht', 'gevecht', 'Drager: de basriff. Snelle chicha: twee schone gitaren vragen en antwoorden, orgel op de tegentel, koper in het tweede deel.')
def wild():
    k = K('wild', 188, [('bas', 33, 118, 64, 'ds'), ('g1', 94, 104, 40, 'ds'), ('g2', 95, 88, 92, 'ds'), ('org', 17, 104, 74, 'ds'), ('tpt', 56, 104, 72, 'ds'), ('trb', 57, 88, 50, 'ds'),
                        ('str', 48, 66, 64, 'ds'), ('kit', 127, 96, 64, 'drum'), ('con', 127, 84, 48, 'drum'), ('gui', 127, 62, 84, 'drum'), ('hat', 122, 56, 76, 'psg')]); BPMS('wild', 188)
    B = {'Dm': ['D2:2 D2:2 F2:2 G2:2 A2:4 C3:2 A2:2', 'G2:2 A2:2 F2:2 D2:2 C2:4 A1:2 C2:2'], 'F': ['F2:2 F2:2 A2:2 C3:2 D3:4 C3:2 A2:2', 'Bb2:2 C3:2 A2:2 F2:2 E2:4 F2:2 D2:2'],
         'C': ['C2:2 C2:2 E2:2 G2:2 A2:4 G2:2 E2:2', 'F2:2 G2:2 E2:2 C2:2 Bb1:4 C2:2 C#2:2'], 'Bb': ['Bb1:2 Bb1:2 D2:2 F2:2 G2:4 F2:2 D2:2', 'Eb2:2 F2:2 D2:2 Bb1:2 A1:4 Bb1:2 C2:2'],
         'A': ['A1:2 A1:2 C#2:2 E2:2 G2:4 E2:2 C#2:2', 'D2:2 E2:2 C#2:2 A1:2 G1:4 A1:2 C#2:2']}
    V = {'Dm': 'D5+F5', 'F': 'C5+F5', 'C': 'C5+E5', 'Bb': 'D5+F5', 'A': 'C#5+E5', 'Gm': 'D5+G5'}
    # intro: schaar van twee chromatische lijnen, dan drie stoten
    P(k, 'g1', 0, [' '.join('%s:1' % n for n in 'F5 E5 Eb5 D5 C#5 C5 B4 Bb4 A4 G#4 G4 F#4 F4 E4 Eb4 D4'.split())], 104, .98)
    P(k, 'g2', 0, [' '.join('%s:1' % n for n in 'D4 Eb4 E4 F4 F#4 G4 G#4 A4 Bb4 B4 C5 C#5 D5 Eb5 E5 F5'.split())], 100, .98)
    P(k, 'bas', 0, ['D2:16', 'Eb2:6 Eb2:6 A1:4'], 108); P(k, 'tpt', 1, ['Bb4:6 Bb4:6 C#5:4'], 108); P(k, 'trb', 1, ['G4:6 G4:6 G4:4'], 104); P(k, 'str', 1, ['Eb4:12 E4:4'], 100)
    PR = ['Dm', 'Dm'] + ['Dm', 'F', 'C', 'Dm'] + ['Bb', 'F', 'C', 'A'] + [None, None] + ['Dm', 'F', 'C', 'Dm']
    for i, c in enumerate(PR):
        if c: P(k, 'bas', 2 + 2 * i, B[c], 104, .97)
    P(k, 'bas', 22, ['G1:6 D2:6 G2:4', 'F2:6 D2:6 Bb1:4', 'A1:6 E2:6 A2:4', 'A1:2 A1:2 C#2:2 C#2:2 E2:2 E2:2 G2:2 A2:2'], 104, .97)
    for b in range(4, 22):                                              # tegentel: in A de tweede gitaar, in B om en om orgel en gitaar
        v = V[PR[(b - 2) // 2]].split('+')
        if b < 6: R(k, 'org', b, v[1], '..x-..x-..x-..xx' if b % 2 else '..x-..x-..x-..x-', 84)
        elif b < 14: R(k, 'g2', b, v[0], '..x-..x-..x-..x-' if b % 2 == 0 else '..x-..x---------', 78)
        elif b % 2 == 0: R(k, 'org', b, v[0], '..x-..x-..x-..xx', 84)
        else: R(k, 'g2', b, v[1], '..x-..x---------', 80)
    P(k, 'g2', 2, ['', 'r:8 C5:2 A4:2 G4:2 F4:2', '', 'r:8 F4:2 G4:2 A4:2 C5:2'], 96)
    # A: vraag (g1) en antwoord (g2)
    P(k, 'g1', 6, ['r:2 A4:2 D5:2 F5:4 D5:2 C5:4', 'D5:6 r:10', 'r:2 A4:2 C5:2 F5:4 C5:2 A4:4', 'C5:6 r:10', 'r:2 G4:2 C5:2 E5:4 C5:2 G4:4', 'D5:4 C5:4 r:8', 'r:2 A4:2 D5:2 F5:4 E5:2 C5:4', 'D5:8 r:8'], 104)
    P(k, 'org', 6, ['', 'r:6 F4:2 G4:2 A4:2 C5:2 A4:2', '', 'r:6 A4:2 G4:2 F4:2 G4:2 A4:2', '', 'r:8 E4:2 G4:2 A4:2 C5:2', '', 'r:8 A4:2 F4:2 E4:2 F4:2'], 104, .96, 12)
    # B: koper zingt, trombone antwoordt onder de lange noot, strijkers dalen
    P(k, 'tpt', 14, ['Bb4:6 D5:6 C5:4', 'Bb4:4 F4:12', 'A4:6 C5:6 Bb4:4', 'A4:4 F4:12', '', '', 'A4:6 C#5:6 D5:4', 'E5:8 r:8'], 104)
    P(k, 'trb', 14, ['', 'r:4 F3:2 Bb3:2 D4:4 C4:4', '', 'r:4 F3:2 A3:2 C4:4 D4:4', '', 'r:4 G3:2 C4:2 E4:4 D4:4', '', 'r:4 A3:2 C#4:2 E4:4 G4:4'], 104)
    P(k, 'str', 14, ['D5:16', 'C5:16', 'C5:16', 'Bb4:8 r:8', 'G4:6 C5:6 D5:4', 'E5:6 D5:2 C5:8', 'A4:16', 'G4:8 r:8'], 100)
    P(k, 'g1', 14, ['', 'r:8 D5:2 F5:2 D5:2 Bb4:2', '', 'r:8 C5:2 F5:2 C5:2 A4:2', '', 'r:8 C5:2 E5:2 C5:2 G4:2', '', 'r:8 C#5:2 E5:2 C#5:2 A4:2'], 88)
    # C: het zakt weg, orgel alleen met handtrommels, dan een loopje terug
    P(k, 'org', 22, ['D5:4 Bb4:4 G4:4 Bb4:4', 'D5:6 C5:2 Bb4:4 r:4', 'C#5:4 A4:4 E4:4 A4:4', 'C#5:6 r:10'], 104)
    P(k, 'g2', 22, ['', 'r:10 G4:2 A4:2 Bb4:2', '', ''], 100)
    P(k, 'str', 23, ['', 'E4:16', ' '.join('%s:1' % n for n in 'A3 Bb3 C#4 D4 E4 F4 G4 A4 Bb4 A4 Bb4 C#5 D5 E5 F5 G5'.split())], 104, .98); zwel(k, 'str', 24, 2, 40, 104, 2); k.a.cc('str', k.a.t(26, 0), 7, 66)
    # A2: thema terug, tweede gitaar er een terts onder, koperstoten, slot sluit hoger af
    P(k, 'g1', 26, ['r:2 A4:2 D5:2 F5:4 D5:2 C5:4', 'D5:6 r:10', 'r:2 A4:2 C5:2 F5:4 C5:2 A4:4', 'C5:6 r:10', '', 'r:8 E4:2 G4:2 A4:2 C5:2', 'r:2 A4:2 D5:2 F5:4 E5:2 D5:4', 'F5:8 r:8'], 106)
    P(k, 'tpt', 30, ['r:2 G4:2 C5:2 E5:4 C5:2 G4:4', 'D5:4 C5:4 r:8'], 106)      # de trompet neemt de zin over
    P(k, 'g2', 26, ['r:2 F4:2 A4:2 D5:4 A4:2 G4:4', 'F4:6 r:2 A4:2 C5:2 D5:4', 'r:2 F4:2 A4:2 C5:4 A4:2 F4:4', 'A4:6 r:2 F4:2 G4:2 A4:4', '', '', 'r:2 F4:2 A4:2 D5:4 C5:2 A4:4', 'D5:8 r:8'], 98)
    for b, (x, y) in {27: ('A4', 'F4'), 29: ('C5', 'A4')}.items(): R(k, 'tpt', b, x, '-------X-.X.....', 100); R(k, 'trb', b, y, '-------X-.X.....', 100)
    P(k, 'tpt', 33, ['r:8 Bb4:4 C#5:4'], 106); P(k, 'trb', 33, ['r:8 G4:4 G4:4'], 104)
    P(k, 'str', 26, ['D5:16', 'A4:16', 'C5:16', 'F4:8 r:8', 'E4:16', 'G4:16', 'F4:16', 'A4:8 G4:8'], 90)
    vol = [*range(2, 22), *range(26, 34)]
    k.d('gui', [b for b in range(2, 34) if b != 21], {GUIRO_L: 'x.......x.......'}); k.d('gui', [*range(2, 14), *range(22, 34)], {GUIRO_S: '....x.o.....x.o.'})
    k.d('kit', vol, {DKICK: 'X.....x.X.......', DSNARE: '....x.......x...'}); k.d('kit', (0, 2, 14, 26), {LCRASH: 'x...............'})
    k.d('kit', (13, 21, 33), {TIM_H: '........x.xx....', TIM_L: '............x.xx'}); k.d('kit', (25,), {TIM_H: 'x...x...x.x.xxxx'}); k.d('kit', (1,), {TIM_H: 'x.....x.....xxxx'})
    k.d('con', range(4, 33), {TUMBA: 'x.........x.....', CONGA_S: '....x.......x...', CONGA_O: '......x.x.....xx'}); k.d('hat', vol, {HAT: 'x.x.x.x.x.x.x.x.'})
    trap(k, 6, g1=94, g2=76, kit=86); trap(k, 14, kit=98, tpt=112, trb=96, g1=94); trap(k, 26, g1=118, g2=106, kit=116, str=88, tpt=122, trb=108, con=100, bas=124)
    k.af(34, ['g1', 'bas', 'tpt', 'g2', 'kit', 'trb', 'org', 'con', 'str', 'gui'], 1.6)


# ================================================================================================ 2. La Caltura (morenada)
@clip('La Caltura', 'stad', 'Drager: het tuba-en-trommelritme van een straatfanfare. Morenada: zware stap, ratel, hoorn en charango om en om, koper en panfluit als de hele straat meedoet.')
def caltura():
    k = K('caltura', 94, [('tub', 58, 112, 64, 'ds'), ('zam', 76, 96, 40, 'ds'), ('cha', 27, 127, 92, 'ds'), ('gtr', 22, 58, 84, 'ds'), ('tpt', 56, 92, 74, 'ds'), ('trb', 57, 72, 48, 'ds'),
                          ('hrn', 60, 74, 40, 'ds'), ('str', 48, 48, 84, 'ds'), ('bom', 127, 104, 64, 'drum'), ('cax', 127, 104, 72, 'drum'), ('mat', 127, 92, 40, 'drum'), ('rat', 122, 66, 40, 'psg')]); BPMS('caltura', 94)
    TB = {'D': 'D2:6 D2:2 A2:4 F#2:4', 'A': 'A1:6 A1:2 E2:4 C#2:4', 'Bm': 'B1:6 B1:2 F#2:4 D2:4', 'G': 'G1:6 G1:2 D2:4 B1:4', 'Em': 'E2:6 E2:2 B2:4 G2:4', 'F#m': 'F#2:6 F#2:2 C#2:4 A1:4',
          'G>': 'G1:4 B1:4 D2:4 G2:4', 'A>': 'A1:4 B1:4 C#2:4 E2:4', 'D.': 'D2:6 A1:2 D2:8', 'A7': 'A1:6 E2:2 G2:4 E2:4'}
    GT = {'D': 'F#3+A3', 'A': 'E3+A3', 'Bm': 'F#3+B3', 'G': 'G3+B3', 'Em': 'G3+B3', 'F#m': 'F#3+A3'}
    A_ = ['D', 'A', 'Bm', 'G', 'D', 'A', 'G>', 'D.']
    PR = ['D', 'A>'] + A_ + ['Bm', 'F#m', 'G', 'D', 'Em', 'D', 'G>', 'A7'] + ['G', 'D', 'Em', 'A7'] + A_
    for b, c in enumerate(PR):
        if not 18 <= b < 22: k.m('tub', b, TB[c], 104, .95)
        g = GT[c.rstrip('>.7')]
        if b >= 2 and not 18 <= b < 22: R(k, 'gtr', b, g, '-..x..xx-..x..x.' if b % 2 else '-..x..xx-..x..xx', 86)
    P(k, 'tpt', 0, ['r:4 A4:2 A4:2 D5:4 C#5:2 B4:2', 'A4:12 r:4'], 100); P(k, 'trb', 0, ['r:4 F#4:2 F#4:2 F#4:4 E4:2 D4:2', 'C#4:4 E4:4 A3:4 r:4'], 100)
    # A: hoorn zingt twee maten, charango maakt de zin af; strijkers houden een dalende lijn vast (geen fluit als drager, OST_PLAN)
    P(k, 'hrn', 2, ['F#4:6 G4:2 A4:4 F#4:4', 'E4:6 F#4:2 E4:4 r:4', '', '', 'F#4:6 G4:2 A4:4 D5:4', 'C#5:6 B4:2 A4:4 r:4', '', ''], 100)
    P(k, 'cha', 2, ['', 'r:12 A4:2 C#5:2', 'D5:3 C#5:3 B4:2 F#4:4 B4:4', 'D5:3 B4:3 A4:2 G4:4 r:4', '', 'r:12 E4:2 A4:2', 'B4:3 D5:3 B4:2 A4:3 G4:3 E4:2', 'F#4:6 A4:2 D5:4 r:4'], 100)
    P(k, 'str', 2, ['D4:16', 'C#4:16', 'B3:16', 'B3:8 r:8', 'A3:16', 'C#4:16', 'D4:8 B3:8', 'A3:8 r:8'], 88)
    # B: koper in tweeen, trombone met een eigen lijn, charango vult de gaten
    P(k, 'tpt', 10, ['B4:6 C#5:2 D5:4 B4:4', 'A4:6 B4:2 A4:4 F#4:4', 'G4:6 A4:2 B4:4 G4:4', 'A4:6 r:10', 'G4:6 A4:2 B4:4 G4:4', 'A4:6 B4:2 D5:4 A4:4', 'B4:6 A4:2 B4:4 D5:4', 'C#5:8 r:8'], 100)
    P(k, 'trb', 10, ['F#4:4 D4:4 F#4:8', 'C#4:4 F#4:4 C#4:8', 'D4:4 B3:4 D4:8', 'F#4:4 E4:2 D4:2 r:8', 'E4:4 B3:4 E4:8', 'F#4:4 D4:4 F#4:8', 'G4:4 D4:4 G4:4 B4:4', 'E4:4 G4:2 F#4:2 E4:8'], 100)
    P(k, 'cha', 10, ['', '', '', 'r:8 D5:2 A4:2 F#4:2 A4:2', '', '', '', 'r:8 E5:2 C#5:2 A4:2 G4:2'], 98)
    # C: de fanfare stopt, charango en gitaar bij elkaar op straat
    for b, c in zip(range(18, 22), ('G', 'D', 'Em', 'A')): R(k, 'gtr', b, GT[c], 'x...x...x...x...', 92)
    P(k, 'tub', 18, ['G2:16', 'F#2:16', 'E2:16', 'A1:8 C#2:8'], 92, .97)
    P(k, 'cha', 18, ['B4:3 D5:3 G5:2 F#5:4 D5:4', 'A4:8 r:8', 'G4:3 B4:3 E5:2 D5:4 B4:4', 'C#5:8 r:8'], 98)
    P(k, 'hrn', 18, ['D4:16', 'r:4 F#4:4 E4:4 D4:4', 'B3:16', 'r:4 E4:4 G4:4 A4:4'], 96)
    # A2: iedereen; koper neemt de vraag, panfluit alleen in het antwoord, met de charango
    P(k, 'tpt', 22, ['F#4:6 G4:2 A4:4 F#4:4', 'E4:6 F#4:2 E4:4 r:4', '', '', 'F#4:6 G4:2 A4:4 D5:4', 'C#5:6 B4:2 A4:4 r:4', '', 'r:8 D5:4 r:4'], 100)
    P(k, 'trb', 22, ['D4:4 A3:4 D4:4 A3:4', 'C#4:4 A3:4 C#4:8', 'r:8 D4:4 F#4:4', 'G4:4 D4:4 r:8', 'A3:4 D4:4 F#4:4 D4:4', 'E4:4 C#4:4 E4:8', 'D4:4 G4:4 E4:4 C#4:4', 'D4:12 r:4'], 100)
    P(k, 'cha', 22, ['', 'r:12 A4:2 C#5:2', 'D5:3 C#5:3 B4:2 F#4:4 B4:4', 'D5:3 B4:3 A4:2 G4:4 r:4', '', 'r:12 E4:2 A4:2', 'B4:3 D5:3 B4:2 A4:3 G4:3 E4:2', 'F#4:6 A4:2 D5:4 r:4'], 100)
    P(k, 'zam', 24, ['F#4:6 E4:2 D4:8', 'G4:6 F#4:2 D4:4 r:4', '', '', 'G4:6 B4:2 C#5:8', 'D5:12 r:4'], 96)
    m = [*range(0, 18), *range(22, 30)]
    k.d('bom', m, {SBOM: 'X.......x...x...'}); k.d('bom', (0, 10, 22), {CRASH: 'x...............'})
    k.d('cax', m, {CAIXA: 'x..ox.x.x..ox...'}); k.d('rat', range(2, 30), {HAT: 'xoooxoooxoooxooo'})
    k.d('mat', m, {GUIRO_L: '....x.......x...'})
    k.d('bom', range(18, 22), {RIM: 'x.....x...x.....'})
    k.a.parts['cax'] = [e for e in k.a.parts['cax'] if e[0] < k.a.t(29, 9)]
    k.af(30, ['zam', 'tpt', 'tub', 'cha', 'trb', 'bom', 'gtr', 'hrn', 'str', 'mat', 'cax'], 1.8)


# ================================================================================================ 3. eerste route (taquirari)
@clip('Eerste route', 'route', 'Drager: de galopperende gitaarslag van de taquirari. Gitaar, accordeon en marimba geven de melodie aan elkaar door.')
def route():
    k = K('route', 112, [('bas', 33, 112, 64, 'ds'), ('gtr', 22, 60, 88, 'ds'), ('sol', 28, 90, 48, 'ds'), ('cha', 27, 127, 96, 'ds'), ('acc', 21, 84, 36, 'ds'), ('mar', 12, 100, 84, 'ds'),
                         ('str', 48, 50, 64, 'ds'), ('bom', 127, 92, 64, 'drum'), ('shk', 122, 72, 84, 'psg')]); BPMS('route', 112)
    C = {'G': 'G3+B3', 'D': 'F#3+A3', 'C': 'G3+C4', 'Em': 'G3+B3', 'Am': 'A3+C4', 'Bm': 'F#3+B3', 'D7': 'F#3+C4'}
    BL = {'G': 'G2:3 B2:1 D3:4 E3:3 D3:1 B2:4', 'D': 'D2:3 F#2:1 A2:4 B2:3 A2:1 F#2:4', 'C': 'C2:3 E2:1 G2:4 A2:3 G2:1 E2:4', 'Em': 'E2:3 G2:1 B2:4 D3:3 B2:1 G2:4', 'Am': 'A1:3 C2:1 E2:4 G2:3 E2:1 C2:4',
          'Bm': 'B1:3 D2:1 F#2:4 A2:3 F#2:1 D2:4', 'D7': 'D2:3 F#2:1 A2:4 C3:3 A2:1 F#2:4'}
    A_ = ['G', 'D', 'D7', 'G', 'C', 'G', 'D7', 'G']; B_ = ['Em', 'Bm', 'C', 'G', 'Am', 'Em', 'C', 'D7']
    PR = ['G', 'G'] + A_ + B_ + ['C', 'C', 'D', 'D7'] + A_
    for b, c in enumerate(PR):
        if b >= 1 and not 18 <= b < 20: k.m('bas', b, BL[c], 104, .96)
        R(k, 'gtr', b, C[c] if b < 22 and b not in (3, 7, 17) else C[c].split('+')[1], ('x.Xxx.Xxx.X-----' if b % 2 else 'x.Xxx.Xxx.Xxx.Xx') if b not in (18, 19) else 'x.......x.......', 82)
    P(k, 'bas', 18, ['C2:16', 'E2:16'], 96)
    # A: gitaar vraagt met de lange syncope, charango antwoordt met een ander ritme
    P(k, 'sol', 2, ['B4:2 D5:3 G5:3 F#5:2 E5:3 D5:3', 'C5:2 E5:3 D5:3 A4:6 r:2', '', 'r:8 D5:2 B4:2 G4:2 r:2', 'E5:2 G5:3 E5:3 D5:2 C5:3 E5:3', 'D5:2 B4:3 D5:3 G4:6 r:2', '', ''], 104)
    P(k, 'cha', 2, ['', 'r:10 D5:2 E5:2 F#5:2', 'A5:4 F#5:2 D5:2 E5:4 C5:4', 'B4:6 r:10', '', 'r:10 B4:2 C5:2 C#5:2', 'D5:4 E5:2 F#5:2 A5:4 F#5:4', 'G5:6 r:10'], 100)
    P(k, 'acc', 2, ['D4:16', 'C4:16', 'A4:16', 'G4:8 r:8', 'G4:16', 'B4:16', 'A4:8 C5:8', 'B4:8 r:8'], 84)
    # B: accordeon zingt breed, marimba danst eromheen
    P(k, 'acc', 10, ['G4:6 B4:6 E5:4', 'D5:8 B4:4 r:4', 'C5:6 E5:6 D5:4', 'B4:8 r:8', 'C5:6 E5:6 A4:4', 'B4:8 G4:4 r:4', 'E5:6 D5:6 C5:4', 'D5:8 r:8'], 100)
    P(k, 'mar', 10, ['r:12 B4:2 G4:2', 'F#4:2 B4:2 D5:2 B4:2 r:8', 'r:12 G4:2 C5:2', 'D5:2 B4:2 G4:2 D4:2 r:8', 'r:12 C5:2 A4:2', 'G4:2 B4:2 E5:2 B4:2 r:8', 'r:12 G4:2 E4:2', 'F#4:2 A4:2 C5:2 A4:2 F#4:4 r:4'], 100)
    P(k, 'cha', 10, ['', 'r:10 F#5:2 D5:2 B4:2', '', 'r:10 G5:2 D5:2 B4:2', '', 'r:10 G5:2 E5:2 B4:2', '', ''], 88)
    # C: even stilstaan om te kijken, strijkers komen op
    P(k, 'str', 18, ['E5:16', 'G5:16', 'F#5:16', 'A5:8 F#5:8'], 96, .98); zwel(k, 'str', 18, 4, 40, 84); k.a.cc('str', k.a.t(22, 0), 7, 50)
    P(k, 'sol', 18, ['r:4 G4:2 C5:2 E5:8', 'r:4 G4:2 C5:2 D5:8', '', ''], 98); P(k, 'mar', 20, ['A4:3 D5:3 F#5:2 A4:3 D5:3 F#5:2', 'A4:3 C5:3 F#5:2 A5:4 r:4'], 98)
    # A2: gitaar en accordeon in sexten, charango en marimba samen het antwoord
    P(k, 'sol', 22, ['B4:2 D5:3 G5:3 F#5:2 E5:3 D5:3', 'C5:2 E5:3 D5:3 A4:6 r:2', '', 'r:8 D5:2 B4:2 G4:2 r:2', 'E5:2 G5:3 E5:3 D5:2 C5:3 E5:3', 'D5:2 B4:3 D5:3 G4:6 r:2', '', 'r:6 B4:2 D5:2 G5:4 r:2'], 104)
    P(k, 'acc', 22, ['D4:2 B4:3 D5:3 D5:2 C5:3 B4:3', 'A4:2 C5:3 B4:3 F#4:6 r:2', 'C5:16', 'B4:6 r:10', 'C5:2 E5:3 C5:3 B4:2 A4:3 C5:3', 'B4:2 G4:3 B4:3 D4:6 r:2', 'A4:8 C5:8', 'B4:12 r:4'], 90)
    P(k, 'cha', 22, ['', 'r:10 D5:2 E5:2 F#5:2', 'A5:4 F#5:2 D5:2 E5:4 C5:4', 'B4:6 r:10', '', 'r:10 B4:2 C5:2 C#5:2', 'D5:4 E5:2 F#5:2 A5:4 F#5:4', 'G5:6 r:10'], 100)
    P(k, 'mar', 24, ['F#4:4 A4:2 F#4:2 C5:4 A4:4', 'G4:6 r:10', '', '', 'F#4:4 C5:2 D5:2 F#5:4 C5:4', 'B4:6 r:10'], 96)
    v = [b for b in range(1, 30) if b not in (18, 19)]
    k.d('bom', v, {SBOM: 'X...x...X...x...', RIM: '...x..x....x..x.'}); k.d('bom', (18, 19), {RIM: 'x...............'}); k.d('bom', (2, 10, 22), {CRASH: 'o...............'})
    k.d('shk', range(30), {SHAKER: 'o.xoo.xoo.xoo.xo'}); k.d('bom', (9, 17), {TOM_H: '........x.x.....', TOM_L: '............x.x.'})
    k.af(30, ['sol', 'bas', 'acc', 'cha', 'mar', 'bom', 'gtr', 'str'], 1.8)


# ================================================================================================ 4. woestijnroute (western)
@clip('Woestijnroute', 'route', 'Drager: bas en stilte. Een losse gitaar roept, de bas loopt door; halverwege opent het landschap met koor en strijkers.')
def woestijn():
    k = K('woestijn', 100, [('bas', 33, 116, 64, 'ds'), ('sol', 28, 108, 50, 'ds'), ('gtr', 22, 58, 90, 'ds'), ('dob', 94, 104, 88, 'ds'), ('kor', 52, 62, 60, 'ds'), ('str', 48, 72, 72, 'ds'),
                            ('hrn', 60, 78, 48, 'ds'), ('vib', 11, 74, 96, 'ds'), ('kit', 127, 92, 64, 'drum'), ('shk', 122, 54, 84, 'psg')]); BPMS('woestijn', 100)
    BA_ = {'Am': 'A1:6 E2:2 A2:4 G2:2 E2:2', 'G': 'G1:6 D2:2 G2:4 F2:2 D2:2', 'F': 'F1:6 C2:2 F2:4 E2:2 C2:2', 'C': 'C2:6 G2:2 C3:4 B2:2 G2:2', 'Dm': 'D2:6 A2:2 D3:4 C3:2 A2:2', 'Em': 'E2:6 B1:2 E2:4 G2:2 B2:2'}
    CC = {'Am': 'A3+C4', 'G': 'G3+B3', 'F': 'A3+C4', 'C': 'G3+C4', 'Dm': 'A3+D4', 'Em': 'G3+B3'}
    PR = ['Am', 'Am'] + ['Am', 'Am', 'G', 'G', 'F', 'G', 'Am', 'Am'] + ['F', 'C', 'G', 'Am', 'F', 'C', 'G', 'G'] + ['Am', 'Am', 'Dm', 'Am', 'F', 'G', 'Am', 'Am']
    for b, c in enumerate(PR): k.m('bas', b, BA_[c], 102, .97)
    # A: de gitaar roept laag, de tweede gitaar antwoordt van ver; tussendoor is het stil
    P(k, 'sol', 2, ['A3:2 C4:2 E4:6 r:6', '', 'D4:2 E4:2 G4:6 r:6', '', 'A4:4 G4:2 E4:2 C4:8', 'D4:4 E4:2 D4:2 B3:8', 'A3:12 r:4', ''], 106)
    P(k, 'dob', 2, ['', 'r:4 E5:2 D5:2 C5:2 A4:6', '', 'r:4 D5:2 B4:2 G4:8', '', '', 'r:8 A4:2 C5:2 E5:4', 'D5:4 C5:2 A4:10'], 98)
    P(k, 'vib', 2, ['A5:16', '', 'B5:16', '', '', '', 'E5:16', ''], 90)
    # B: het landschap gaat open; koor en hoorn, galop in de gitaar, geen dominant maar een G terug naar Am
    P(k, 'kor', 10, ['C5:12 A4:4', 'E5:16', 'D5:12 B4:4', 'C5:8 r:8', 'C5:12 D5:4', 'E5:8 G5:8', 'D5:16', 'B4:16'], 98, .98)
    P(k, 'hrn', 10, ['r:8 F4:4 A4:4', 'G4:6 E4:2 C4:8', 'r:8 G4:4 B4:4', 'A4:6 G4:2 E4:8', 'r:8 F4:4 A4:4', 'C5:6 B4:2 G4:8', 'B4:6 A4:2 G4:4 D4:4', 'G4:8 r:8'], 98)
    P(k, 'str', 10, ['A4:16', 'G4:16', 'G4:16', 'E4:16', 'F4:16', 'G4:16', 'B4:8 A4:8', ''], 90, .98)
    for b in range(10, 18): R(k, 'gtr', b, CC[PR[b]], 'x.xxx.xxx.x-----' if b % 2 else 'x.xxx.xxx.xxx.xx', 86)
    P(k, 'dob', 17, ['r:8 D4:2 E4:2 G4:2 B4:2'], 98)
    # A2: terug naar twee gitaren, nu in elkaar; strijkers houden een toon vast
    P(k, 'sol', 18, ['A3:2 C4:2 E4:6 r:6', 'r:12 E4:2 G4:2', 'A4:6 G4:2 F4:4 D4:4', 'E4:10 r:6', 'A4:4 G4:2 E4:2 C4:8', 'D4:4 E4:2 D4:2 B3:8', 'A3:16', ''], 106)
    P(k, 'dob', 18, ['r:10 C5:2 E5:4', 'D5:2 C5:2 A4:8 r:4', '', 'r:8 E5:2 D5:2 C5:4', 'r:8 F4:4 A4:4', 'r:8 G4:4 B4:4', 'r:4 E5:2 D5:2 C5:2 A4:6', ''], 98)
    P(k, 'str', 18, ['', '', 'F4:16', 'E4:16', 'C5:16', 'B4:16', 'A4:16', 'A4:12 r:4'], 80, .98); P(k, 'vib', 18, ['A5:16', '', '', 'E5:16', '', '', 'A5:16', ''], 90)
    k.d('kit', [*range(2, 10), *range(18, 26)], {SBOM: 'x.........o.....', RIM: '........o.......'}); k.d('kit', range(10, 18), {SBOM: 'X.....x.X.....x.', RIM: '....x.......x...'})
    k.d('kit', (10,), {CRASH: 'x...............'}); k.d('kit', (9,), {TOM_L: '........x...x.xx'}); k.d('shk', range(26), {SHAKER: '....o.......o...'}); k.d('shk', range(10, 18), {SHAKER: 'x.oo..oox.oo..oo'})
    k.af(26, ['sol', 'bas', 'kor', 'dob', 'hrn', 'kit', 'gtr', 'str', 'vib'], 2.4)


# ================================================================================================ 5. jungle (kawina)
@clip('Jungle', 'gebied', 'Drager: de kawina-percussie die je goed vond (noot voor noot). Trombone roept, een groep antwoordt; marimba en kalimba schuiven er langs elkaar heen.')
def jungle():
    k = K('jungle', 126, [('bas', 33, 118, 64, 'ds'), ('trb', 57, 100, 46, 'ds'), ('hrn', 60, 76, 82, 'ds'), ('kor', 52, 66, 70, 'ds'), ('mar', 12, 100, 96, 'ds'), ('kal', 108, 108, 30, 'ds'),
                          ('p1', 127, 90, 64, 'drum'), ('p2', 127, 74, 44, 'drum'), ('p3', 127, 58, 86, 'drum'), ('shk', 122, 52, 86, 'psg')]); BPMS('jungle', 126)
    P1_ = {CLAVES: 'X.xX.xX.X.xX.xX.', TUMBA: 'X.....x.X..x....'}; P2_ = {CONGA_O: '..X...XX..X...XX', CONGA_S: '....X..o....X..o', BONGO_L: '...X......X..X..'}; P3_ = {BONGO_H: 'x.x..x.xx.x..x.x'}
    k.d('p1', range(32), P1_); k.d('p2', [b for b in range(1, 32)], P2_); k.d('p3', [*range(2, 18), *range(20, 32)], P3_); k.d('shk', range(32), {SHAKER: 'xx.xxx.xxx.xxx.x'})
    # bas: riff van twee maten in A dorisch, met een gat waar de trommel in valt
    BS = {'A': ['A1:4 r:2 E2:2 G2:2 r:2 A2:4', 'G2:2 E2:2 r:2 D2:2 E2:4 r:4'], 'D': ['D2:4 r:2 A2:2 C3:2 r:2 D3:4', 'C3:2 A2:2 r:2 G2:2 A2:4 r:4'], 'F': ['F2:4 r:2 C3:2 D3:2 r:2 C3:4', 'A2:2 G2:2 r:2 F2:2 G2:4 r:4']}
    for i, c in enumerate('A A A A D A A A F A D F A A A A'.split()):
        if i != 9 or 1: P(k, 'bas', 2 * i, BS[c], 106, .97) if i else P(k, 'bas', 1, BS[c][1:], 106, .97)
    # twee stokkenpartijen van drie en vijf zestienden: samen een golf, geen van beide speelt door
    def golf(part, van, tot, noten, periode, begin, vel, stil=()):
        x, i = van * 16 + begin, 0
        while x < tot * 16:
            if x // 16 not in stil: k.n(part, x // 16, x % 16, 1.95, noten[i % len(noten)], vel)
            x += periode; i += 1
    golf('mar', 2, 10, ['A4', 'E4', 'G4'], 3, 0, 92, (5, 7, 9)); golf('kal', 2, 6, ['E5', 'D5', 'B4', 'G5'], 5, 2, 96); golf('kal', 14, 18, ['E5', 'D5', 'B4', 'G5'], 5, 2, 96, (15,))
    # A: trombone roept, hoorn en koor antwoorden
    P(k, 'trb', 6, ['r:2 A3:2 C4:2 D4:4 E4:6', 'r:16', 'r:2 G4:2 E4:2 D4:4 C4:6', 'r:16', 'r:2 A3:2 D4:2 F4:4 E4:6', 'r:16', 'r:2 G4:2 E4:2 C4:4 A3:6', ''], 104)
    P(k, 'hrn', 6, ['', 'E4:3 E4:3 D4:2 C4:4 r:4', '', 'E4:3 E4:3 G4:2 A4:4 r:4', '', 'F4:3 F4:3 E4:2 D4:4 r:4', '', 'E4:3 D4:3 C4:2 A3:4 r:4'], 100)
    P(k, 'kor', 6, ['', 'C5:3 C5:3 B4:2 A4:4 r:4', '', 'C5:3 C5:3 D5:2 E5:4 r:4', '', 'D5:3 D5:3 C5:2 A4:4 r:4', '', 'C5:3 B4:3 G4:2 E4:4 r:4'], 100)
    # B: lichter; marimba en kalimba praten, koor ligt erachter
    P(k, 'mar', 14, ['E4:2 G4:2 A4:2 C5:4 A4:2 r:4', 'B4:3 A4:3 G4:6 r:4', 'E4:2 G4:2 A4:2 D5:4 C5:2 r:4', 'A4:8 r:8', 'C5:2 A4:2 F4:2 A4:4 C5:2 r:4', 'D5:3 C5:3 A4:6 r:4', 'E4:2 G4:2 A4:2 C5:4 E5:2 r:4', 'D5:3 C5:3 A4:6 r:4'], 104)
    P(k, 'kor', 16, ['E4:16', 'A4:16', 'F4:16', 'A4:16', 'G4:12 r:4', 'E4:16'], 84, .98); P(k, 'kal', 18, ['r:12 F5:2 A5:2', 'G5:4 r:12', 'r:12 E5:2 G5:2', 'A5:4 r:12'], 100)
    P(k, 'trb', 20, ['', 'r:8 E3:4 G3:4', 'F3:12 A3:4', 'D4:8 C4:8'], 98)
    # A2: roep en antwoord over elkaar, golven terug
    P(k, 'trb', 24, ['r:2 A3:2 C4:2 D4:4 E4:6', 'r:16', 'r:2 G4:2 E4:2 D4:4 C4:6', 'r:16', 'r:2 A3:2 C4:2 E4:4 G4:6', 'r:16', 'A4:6 G4:4 E4:6', 'r:8 D4:4 r:4'], 106)
    P(k, 'hrn', 24, ['', 'E4:3 E4:3 D4:2 C4:4 r:4', '', 'E4:3 E4:3 G4:2 A4:4 r:4', '', 'E4:3 E4:3 G4:2 B4:4 r:4', 'C4:16', 'E4:3 D4:3 B3:2 A3:4 r:4'], 100)
    P(k, 'kor', 24, ['', 'C5:3 C5:3 B4:2 A4:4 r:4', '', 'C5:3 C5:3 D5:2 E5:4 r:4', '', 'C5:3 C5:3 D5:2 G5:4 r:4', 'E5:12 r:4', 'C5:3 B4:3 G4:2 A4:4 r:4'], 100)
    golf('mar', 24, 31, ['A4', 'E4', 'G4'], 3, 0, 92, (25, 27, 29, 30))
    k.a.parts['p3'] = [e for e in k.a.parts['p3'] if not any(abs(e[0] - k.a.t(b, 0)) < 3 for b in (7, 9, 21, 25, 29))]      # tel 1 zit daar vol
    trap(k, 24, trb=116, hrn=92, kor=82, p1=104, p2=88, p3=72)
    k.af(32, ['trb', 'bas', 'kor', 'p1', 'hrn', 'mar', 'p2', 'kal', 'p3'], 1.8)


# ================================================================================================ 6. gym leader (maracatu)
@clip('Gym leader', 'gevecht', 'Drager: de grote maracatu-trommels met de klemtoon net na de tel. Orgel en koper gooien elkaar de riff toe; refrein in groot.')
def gym():
    k = K('gym', 116, [('bas', 33, 118, 64, 'ds'), ('org', 17, 124, 74, 'ds'), ('tpt', 56, 98, 78, 'ds'), ('trb', 57, 80, 48, 'ds'), ('hrn', 60, 62, 64, 'ds'), ('str', 49, 66, 60, 'ds'),
                       ('alf', 127, 108, 64, 'drum'), ('cax', 127, 98, 78, 'drum'), ('ago', 127, 78, 44, 'drum'), ('hat', 122, 66, 84, 'psg'), ('mot', 82, 40, 100, 'psg')]); BPMS('gym', 116)
    # een maat = twee maten van een snel gevecht (232 bpm): acht basnoten per 'gevechtsmaat'
    E_ = 'E2:2 E2:1 G2:1 A2:2 B2:2 E2:2 E2:1 D3:1 B2:2 A2:2'
    def rif(r): return ' '.join('%s%s' % (n, d) for n, d in ((['E2', 'E2', 'G2', 'A2', 'B2', 'E2', 'E2', 'D3', 'B2', 'A2'][i], d) for i, d in enumerate([':2', ':1', ':1', ':2', ':2', ':2', ':1', ':1', ':2', ':2'])))
    TR = {'Em': 0, 'G': 3, 'A': 5, 'C': -4, 'D': -2, 'B': -5}
    MAJ_ = {'G': 'G2:2 G2:1 B2:1 D3:2 B2:2 G2:2 G2:1 E3:1 D3:2 B2:2', 'D': 'D2:2 D2:1 F#2:1 A2:2 F#2:2 D2:2 D2:1 B2:1 A2:2 F#2:2', 'C': 'C2:2 C2:1 E2:1 G2:2 E2:2 C2:2 C2:1 A2:1 G2:2 E2:2', 'B': 'B1:2 B1:1 D#2:1 F#2:2 D#2:2 B1:2 B1:1 A2:1 F#2:2 D#2:2',
            'A': 'A1:2 A1:1 C2:1 E2:2 C2:2 A1:2 A1:1 G2:1 E2:2 C2:2', 'Em': rif(0)}
    PR = ['Em', 'Em'] + ['Em', 'Em', 'C', 'D', 'Em', 'Em', 'C', 'B'] + ['G', 'D', 'C', 'G', 'A', 'Em', 'C', 'B'] + ['Em', 'Em'] + ['Em', 'Em', 'C', 'D']
    for b, c in enumerate(PR):
        if b == 0: continue
        if b not in (18,): k.m('bas', b, MAJ_[c], 104, .97)
    P(k, 'bas', 0, ['E2:6 F2:4 B1:6'], 108); P(k, 'tpt', 0, ['B4:6 C5:4 B4:6'], 106); P(k, 'trb', 0, ['G4:6 A4:4 F#4:6'], 106); P(k, 'hrn', 0, ['E4:6 F4:4 D#4:6'], 100)
    P(k, 'str', 1, [' '.join('%s:1' % n for n in 'B4 C5 B4 A#4 B4 A4 G4 F#4 G4 F#4 E4 D#4 E4 F#4 G4 A4'.split())], 104, .98)
    # A: orgelriff (1 maat), koper antwoordt (1 maat)
    P(k, 'org', 2, ['E5:1 r:1 E5:1 G5:2 E5:1 D5:2 B4:2 r:6', '', 'E5:1 r:1 E5:1 G5:2 E5:1 C5:2 G4:2 r:6', '', 'E5:1 r:1 E5:1 G5:2 E5:1 D5:2 B4:2 r:6', '', 'G5:1 r:1 G5:1 E5:2 C5:1 E5:2 G5:2 r:6', ''], 104)
    P(k, 'tpt', 2, ['', 'r:3 B4:3 D5:2 B4:4 r:4', '', 'r:3 A4:3 D5:2 A4:4 r:4', '', 'r:3 B4:3 D5:2 E5:4 r:4', '', 'r:3 B4:3 A4:2 B4:6 r:2'], 104)
    P(k, 'trb', 2, ['r:10 E4:2 G4:2 A4:2', 'r:3 G4:3 A4:2 G4:4 r:4', 'r:10 C4:2 E4:2 G4:2', 'r:3 F#4:3 A4:2 F#4:4 r:4', 'r:10 E4:2 G4:2 A4:2', 'r:3 G4:3 A4:2 G4:4 r:4', 'r:10 G3:2 C4:2 E4:2', 'r:3 F#4:3 D#4:2 F#4:6 r:2'], 102)
    P(k, 'str', 2, ['', '', 'E5:16', 'D5:12 r:4', '', '', 'G5:16', 'F#5:12 r:4'], 88, .98)
    # B: refrein, breed en in groot; hoorn en trompet, trombone klimt ertegenin, orgel op de tegentel
    P(k, 'tpt', 10, ['B4:6 G4:2 D5:8', 'A4:6 F#4:2 A4:6 r:2', 'G4:6 E4:2 C5:8', 'B4:8 r:8', 'C5:6 A4:2 E5:8', 'B4:6 G4:2 B4:6 r:2', 'C5:4 B4:4 A4:4 G4:4', 'F#4:4 A4:4 r:8'], 104)
    P(k, 'trb', 10, ['D4:4 G4:4 B3:4 D4:4', 'F#4:4 D4:4 A3:4 D4:4', 'C4:4 E4:4 G4:4 E4:4', 'D4:4 E4:2 F#4:2 r:8', 'E4:4 C4:4 A3:4 C4:4', 'G4:4 E4:4 B3:4 E4:4', 'E4:4 G4:4 C4:4 E4:4', 'D#4:4 F#4:4 B4:4 r:4'], 100)
    for b, c in zip(range(10, 18), ('B4+D5', 'A4+D5', 'G4+C5', 'B4+D5', 'A4+C5', 'B4+E5', 'G4+C5', 'A4+D#5')): R(k, 'org', b, c.split('+')[1], '--x---x---x---xx', 84)
    # C: alleen trommels en kreten van het koper, dan het loopje terug
    P(k, 'tpt', 18, ['r:3 B4:1 r:4 B4:2 r:6', 'r:3 B4:1 r:4 B4:2 D5:2 E5:4'], 108); P(k, 'trb', 18, ['r:3 E4:1 r:4 E4:2 r:6', 'r:3 E4:1 r:4 G4:2 A4:2 G4:4'], 106)
    P(k, 'org', 20, ['E5:1 r:1 E5:1 G5:2 E5:1 D5:2 B4:2 r:6', 'r:8 B4:1 r:1 D5:1 E5:3 r:2', 'E5:1 r:1 E5:1 G5:2 E5:1 C5:2 G4:2 r:6', 'r:8 A4:1 r:1 D5:1 F#5:3 r:2'], 104)
    P(k, 'tpt', 20, ['', 'r:3 B4:3 D5:2 B4:4 r:4', '', 'r:3 A4:3 D5:2 C5:4 r:4'], 106); P(k, 'trb', 20, ['r:10 E4:2 G4:2 A4:2', 'r:3 G4:3 A4:2 G4:4 r:4', 'r:10 C4:2 E4:2 G4:2', 'r:3 F#4:3 A4:2 A4:4 r:4'], 104)
    P(k, 'hrn', 20, ['B4:8 G4:8', 'E4:16', 'G4:8 E4:8', 'F#4:8 D#4:8'], 96, .98); P(k, 'hrn', 10, ['G4:16', 'F#4:16', 'E4:16', 'G4:16'], 84, .98)
    alles = [b for b in range(1, 24)]
    k.d('alf', alles, {SUR_L: 'X..x..x...x.....', TOM_L: '.X...X...X..X...'}); k.d('alf', [b for b in alles if b >= 2], {TOM_H: '.........x....xx'}); k.d('alf', (2, 10, 20), {CRASH: 'x...............'})
    k.d('cax', alles, {CAIXA: 'xXooxXooxXooxXox'}); k.d('ago', [b for b in alles if b >= 2 and b != 20], {AGO_H: 'x...x...........', AGO_L: '......x.........'}); k.d('hat', [b for b in range(2, 18)], {HAT: 'x.x.x.x.x.x.x.x.'})
    k.d('alf', (0,), {SUR_L: 'X.....X...X.....'}); k.d('alf', (17, 19), {TOM_H: '...........x.x.x'})
    MT = {'Em': 'E4+B4+G4', 'C': 'E4+C5+G4', 'D': 'F#4+D5+A4', 'B': 'F#4+B4+D#4', 'G': 'G4+D5+B4', 'A': 'E4+C5+A4'}
    for b in [*range(2, 18), *range(20, 24)]: motor(k, 'mot', b, MT[PR[b]], '.x.xx.xxx.x.x...' if b < 10 or b >= 20 else 'xxx.xxx.xxx.x...')
    trap(k, 10, tpt=114, trb=92, hrn=80, alf=122, org=127); trap(k, 20, tpt=118, trb=98, hrn=88, alf=127, org=127, cax=108)
    k.af(24, ['tpt', 'bas', 'org', 'alf', 'trb', 'hrn', 'cax', 'str', 'ago'], 1.6)


# ================================================================================================ 7. Helado Heights (wals)
@clip('Helado Heights', 'stad', 'Drager: een wals van losse klokjes; steeds een ander klein geluid zegt een paar noten. Warm van binnen, koud van buiten.')
def helado():
    k = K('helado', 138, [('bas', 33, 96, 64, 'ds'), ('piz', 45, 84, 64, 'ds'), ('kal', 108, 120, 40, 'ds'), ('vib', 11, 84, 90, 'ds'), ('kor', 52, 50, 64, 'ds'), ('str', 48, 56, 56, 'ds'), ('sol', 28, 84, 80, 'ds'),
                          ('cel', 48, 84, 72, 'ds'), ('shk', 127, 68, 84, 'drum')], bl=12); BPMS('helado', 138, 12)
    CH = {'F': ('F2', 'A3+C4'), 'G/F': ('F2', 'B3+D4'), 'Am': ('A2', 'A3+C4'), 'Bb': ('Bb2', 'Bb3+D4'), 'C': ('C3', 'G3+E4'), 'Dm': ('D3', 'A3+D4'), 'Gm': ('G2', 'Bb3+D4'), 'Db': ('Db3', 'Ab3+F4'), 'F/A': ('A2', 'A3+C4'), 'C7': ('C3', 'Bb3+E4'), 'Eb': ('Eb3', 'G3+Bb3')}
    A_ = ['F', 'G/F', 'F', 'G/F', 'Dm', 'Am', 'Bb', 'C7']; A2 = ['F', 'G/F', 'F', 'G/F', 'Dm', 'Bb', 'C7', 'F']
    B_ = ['Bb', 'F/A', 'Gm', 'Dm', 'Bb', 'F/A', 'Db', 'C7']; PR = ['F', 'G/F'] + A_ + A2 + B_ + ['Eb', 'Bb', 'Eb', 'C7'] + A2
    LOOP = {'F': 'F3', 'Dm': 'A3'}
    for b, c in enumerate(PR):
        lo, hi = CH[c]
        r_ = {'F2': ('F2', 'C3'), 'A2': ('A2', 'C3'), 'Bb2': ('Bb1', 'F2'), 'C3': ('C2', 'G2'), 'D3': ('D2', 'A2'), 'G2': ('G1', 'D2'), 'Db3': ('Db2', 'Ab2'), 'Eb3': ('Eb2', 'Bb2')}[lo]
        if c == 'G/F': r_ = ('F2', 'G2')                                    # geen C onder de B
        if 26 <= b < 30: k.m('bas', b, '%s:12' % r_[0], 96, .97); continue
        k.m('bas', b, '%s:8 %s:4' % r_ if b % 2 == 0 else '%s:6 %s:2 %s:4' % (r_[1], r_[0], r_[1]), 98, .97)
        k.m('piz', b, 'r:4 {0}:4 {0}:4'.format(hi) if b % 2 == 0 else 'r:4 %s:4 r:4' % hi, 92, .85)
    # A: kalimba begint, vibrafoon maakt af; de B natuurlijk boven F geeft het zwevende
    P(k, 'kal', 2, ['C5:4 F5:4 A5:4', 'G5:8 r:4', 'C5:4 F5:4 A5:4', 'B5:8 r:4', '', '', 'r:4 D5:4 F5:4', 'E5:8 r:4', 'C5:4 F5:4 A5:4', 'G5:8 r:4', 'C5:4 F5:4 A5:4', 'B5:8 r:4', '', '', 'G5:4 E5:4 C5:4', 'F5:8 r:4'], 104, .98)
    P(k, 'vib', 2, ['', 'r:4 D5:4 B4:4', '', 'r:4 G5:4 D5:4', 'A5:6 G5:2 F5:4', 'E5:6 D5:2 C5:4', 'D5:8 r:4', '', '', 'r:4 D5:4 B4:4', '', 'r:4 G5:4 D5:4', 'A5:6 G5:2 F5:4', 'D5:6 F5:2 Bb5:4', 'G5:8 r:4', ''], 100, .98)
    P(k, 'str', 10, ['A4:12', 'B4:12', 'C5:12', 'D5:12', 'D5:12', 'D5:12', 'Bb4:12', 'A4:8 r:4'], 88, .98)
    # B: gitaar bij de haard, cello-achtige strijkers laag ertegenin
    P(k, 'sol', 18, ['D4:4 F4:4 Bb4:4', 'A4:8 C5:4', 'Bb4:6 A4:2 G4:4', 'F4:6 r:6', 'D4:4 F4:4 Bb4:4', 'C5:8 A4:4', 'Ab4:6 Bb4:2 C5:4', 'C5:6 r:6'], 104, .98)
    P(k, 'cel', 18, ['r:4 Bb3:8', 'C4:8 F4:4', 'D4:12', 'A3:6 r:6', 'Bb3:12', 'A3:4 C4:4 F4:4', 'F4:12', 'E4:12'], 98, .98)
    P(k, 'kal', 18, ['', 'r:8 F5:2 C5:2', '', 'r:4 A5:4 F5:4', '', 'r:8 F5:2 A5:2', '', ''], 92, .98)
    # C: sneeuw; koor alleen boven lange tonen, klokjes vallen
    P(k, 'kor', 26, ['Bb4:12', 'D5:12', 'G5:12', 'E5:12'], 98, .98); P(k, 'vib', 26, ['r:4 G5:4 Eb5:4', 'r:4 F5:4 D5:4', 'r:4 Bb5:4 G5:4', 'C6:4 G5:4 E5:4'], 96, .98); P(k, 'str', 26, ['G4:12', 'F4:12', 'Bb4:12', 'Bb4:12'], 80, .98)
    # A2: alles samen, koor zingt een eigen lijn
    P(k, 'kal', 30, ['C5:4 F5:4 A5:4', 'G5:8 r:4', 'C5:4 F5:4 A5:4', 'B5:8 r:4', '', '', 'G5:4 E5:4 C5:4', 'F5:8 r:4'], 104, .98)
    P(k, 'vib', 30, ['', 'r:4 D5:4 B4:4', '', 'r:4 G5:4 D5:4', 'A5:6 G5:2 F5:4', 'D5:6 F5:2 Bb5:4', 'G5:8 r:4', 'r:4 A5:4 C6:4'], 100, .98)
    P(k, 'kor', 30, ['A4:12', 'B4:12', 'C5:8 A4:4', 'D5:12', 'F5:12', 'D5:8 Bb4:4', 'C5:12', 'A4:8 r:4'], 96, .98); P(k, 'cel', 30, ['F4:12', 'D4:8 G4:4', 'F4:8 E4:4', 'D4:12', 'D4:8 A3:4', 'Bb3:8 D4:4', 'E4:8 C4:4', 'F4:8 r:4'], 92, .98)
    P(k, 'sol', 30, ['', 'r:8 G4:2 B4:2', 'C5:4 r:8', 'r:8 B4:2 D5:2', 'F5:4 r:8', '', 'r:8 E4:2 G4:2', 'A4:8 r:4'], 90, .98)
    k.d('shk', [b for b in range(2, 38) if not 26 <= b < 30], {SHAKER: 'o...o...o.o.'})
    k.af(38, ['kal', 'vib', 'sol', 'bas', 'piz', 'kor', 'cel', 'str', 'shk'], 2.4)


# ================================================================================================ 8. El presidente (tango nuevo)
@clip('El presidente', 'gevecht', 'Drager: de hoekige 3-3-2 van piano en lage strijkers. Accordeon en strijkers jagen elkaar na (dezelfde zin, om de beurt ingezet), met een koud stil midden.')
def presidente():
    k = K('presidente', 146, [('bas', 33, 116, 64, 'ds'), ('pia', 0, 92, 60, 'ds'), ('str', 49, 76, 86, 'ds'), ('acc', 21, 116, 42, 'ds'), ('cel', 48, 78, 72, 'ds'), ('sol', 28, 88, 92, 'ds'), ('trb', 57, 70, 50, 'ds'),
                              ('kit', 127, 98, 64, 'drum'), ('prc', 127, 92, 84, 'drum'), ('mot', 83, 38, 30, 'psg')]); BPMS('presidente', 146)
    # dalende bas (C Bb Ab G) met een lopende tweede helft
    BB = {'Cm': 'C2:3 C2:3 G2:2 Eb2:4 D2:4', 'Bb': 'Bb1:3 Bb1:3 F2:2 D2:4 C2:4', 'Ab': 'Ab1:3 Ab1:3 Eb2:2 C2:4 Bb1:4', 'G': 'G1:3 G1:3 D2:2 F2:4 B1:4', 'Fm': 'F2:3 F2:3 C2:2 Ab2:4 G2:4', 'Gm': 'G2:3 G2:3 D2:2 Bb2:4 A2:4', 'Db': 'Db2:3 Db2:3 Ab2:2 F2:4 Eb2:4', 'Eb': 'Eb2:3 Eb2:3 Bb2:2 G2:4 F2:4'}
    PC = {'Cm': 'Eb4+G4', 'Bb': 'D4+F4', 'Ab': 'Eb4+Ab4', 'G': 'D4+F4', 'Fm': 'F4+Ab4', 'Gm': 'D4+Bb4', 'Db': 'F4+Ab4', 'Eb': 'Eb4+Bb4'}
    MOT = ['Cm', 'Bb', 'Ab', 'G']
    PR = MOT + MOT * 2 + ['Fm', 'Cm', 'Db', 'G', 'Fm', 'Eb', 'Db', 'G'] + [None] * 8 + MOT * 2
    for b, c in enumerate(PR):
        if c is None: continue
        k.m('bas', b, BB[c], 104, .95)
        R(k, 'pia', b, PC[c] if b < 4 else PC[c].split('+')[0], 'X..X..X.-.-.X...' if b % 4 != 3 else 'X..X..X.X..X..X.', 88, .85)
    # A: het onderwerp (4 maten) eerst accordeon, dan strijkers een kwint hoger/lager terwijl de accordeon een tegenstem speelt
    S_ = ['r:1 G4:1 Ab4:1 G4:1 F#4:2 G4:2 C5:6 r:2', 'r:1 F4:1 G4:1 F4:1 E4:2 F4:2 Bb4:6 r:2', 'r:1 Eb4:1 F4:1 Eb4:1 D4:2 Eb4:2 Ab4:4 C5:2 r:2', 'B4:6 D5:2 r:8']
    T_ = ['r:1 C5:1 D5:1 C5:1 B4:2 C5:2 G5:6 r:2', 'r:1 Bb4:1 C5:1 Bb4:1 A4:2 Bb4:2 F5:6 r:2', 'r:1 Ab4:1 Bb4:1 Ab4:1 G4:2 Ab4:2 Eb5:4 F5:2 r:2', 'D5:6 F5:2 r:8']
    P(k, 'acc', 4, S_, 104); P(k, 'cel', 2, ['r:12 Eb4:4', 'D4:12 r:4'], 96)
    P(k, 'str', 8, T_, 104)
    P(k, 'acc', 8, ['Eb4:8 r:4 G4:2 F4:2', 'D4:8 r:4 F4:2 Eb4:2', 'C4:8 r:8', 'r:8 G4:2 A4:2 B4:2 D5:2'], 96)
    P(k, 'cel', 4, ['', 'r:12 F3:4', 'r:8 C4:8', 'B3:12 r:4', 'r:8 C4:4 Eb4:4', 'D4:8 r:8', 'Eb4:8 Ab3:8', 'G3:12 r:4'], 96)
    # B: feller; strijkers en trombone, accordeon hijgt op de tegentel
    P(k, 'str', 12, ['', 'r:12 C5:2 Eb5:2', 'F5:6 Db5:6 Ab4:4', 'G4:6 r:10', '', 'r:12 Eb5:2 E5:2', 'F5:3 Eb5:3 Db5:2 Ab4:3 Bb4:3 Db5:2', 'D5:8 r:8'], 104)
    P(k, 'acc', 16, ['C5:6 F5:6 Ab5:4', 'G5:6 F5:2 Eb5:4 r:4'], 106)                 # de accordeon neemt de zin over
    P(k, 'trb', 12, ['Ab3:6 C4:6 F4:4', 'Eb4:6 D4:2 C4:4 r:4', 'r:12 Ab3:2 F3:2', 'D4:6 r:10', 'r:12 Ab3:2 C4:2', 'Bb3:6 r:10', 'F4:8 Db4:8', 'B3:8 G3:4 r:4'], 100)
    for b, c in zip(range(12, 20), ('C4+F4', 'C4+Eb4', 'Db4+F4', 'B3+F4', 'C4+Ab4', 'G4+Bb4', 'Ab4+Db4', 'B3+F4')):
        if b in (14, 15, 18, 19): R(k, 'acc', b, c.split('+')[1], '--x---x---x---x-', 82, .7)
    # C: stil; gitaar en cello, alleen een klok-achtige piano op tel 1. Wie praat hier eigenlijk?
    P(k, 'pia', 20, ['C3+G3:16', 'Bb2+F3:16', 'Ab2+Eb3:16', 'G2+D3:16', 'F2+C3:16', 'C3+G3:16', 'Db3+Ab3:16', 'G2+D3:12 r:4'], 92, .98)
    P(k, 'sol', 20, ['r:4 Eb4:4 G4:4 C5:4', 'Bb4:8 Ab4:4 F4:4', 'r:4 C4:4 Eb4:4 Ab4:4', 'G4:12 r:4', '', '', 'r:4 Ab4:4 F4:4 Db4:4', 'D4:12 r:4'], 104, .98)
    P(k, 'cel', 20, ['G4:16', 'r:8 D4:8', 'Eb4:16', 'r:8 B3:4 D4:4', 'C4:16', 'r:8 G4:8', 'F4:16', 'F4:8 B3:8'], 92, .98); P(k, 'acc', 24, ['r:4 Ab4:4 C5:4 F5:4', 'Eb5:8 D5:4 C5:4', 'r:16', 'r:8 G4:1 Ab4:1 G4:1 F#4:1 G4:1 A4:1 B4:1 D5:1'], 100)
    # A2: onderwerp in de strijkers, accordeon valt twee tellen later in (jacht), koper eronder; slot blijft hangen op G
    J_ = ['r:9 G4:1 Ab4:1 G4:1 F#4:2 G4:2', 'C5:4 r:5 F4:1 G4:1 F4:1 E4:2 F4:2', 'Bb4:4 r:5 Eb4:1 F4:1 Eb4:1 D4:2 Eb4:2', 'Ab4:4 r:4 B4:2 D5:2 B4:2 G4:2']     # jacht: zelfde zin, halve maat later
    P(k, 'str', 28, T_ + J_[:2] + ['r:1 Ab4:1 Bb4:1 Ab4:1 C5:2 Eb5:2 Ab5:4 F5:4', 'G5:8 r:8'], 106)
    P(k, 'acc', 28, J_ + T_[:2] + ['r:8 Ab4:2 C5:2 Eb5:4', 'B4:8 r:8'], 104)       # halverwege wisselen de rollen
    P(k, 'trb', 28, ['C4:12 r:4', 'Bb3:12 r:4', 'Ab3:12 r:4', 'G3:4 B3:4 r:8', 'C4:12 r:4', 'Bb3:12 r:4', 'Ab3:8 C4:8', 'D4:3 D4:3 D4:2 G3:4 r:4'], 98)
    v = [*range(0, 20), *range(28, 36)]
    k.d('kit', v, {DKICK: 'X..x..x.........'}); k.d('kit', [b for b in v if b >= 4], {DSNARE: '............x...'}); k.d('kit', (4, 12, 28), {CRASH: 'x...............'})
    k.d('prc', [b for b in v if b >= 4 and b != 7], {GUIRO_S: '........x..x..x.'}); k.d('kit', (19, 27), {TOM_H: '........x.x.....', TOM_L: '............xxxx'})
    MT = {'Cm': 'C4+G4+Eb4', 'Bb': 'D4+F4+Bb4', 'Ab': 'C4+Eb4+Ab4', 'G': 'B3+F4+D4', 'Fm': 'C4+Ab4+F4', 'Db': 'Db4+Ab4+F4', 'Eb': 'Bb3+G4+Eb4'}
    for b in [*range(4, 20), *range(28, 36)]: motor(k, 'mot', b, MT[PR[b]], '.xx.xx.xxx.x....' if b < 12 else '.xxxxx.xxxxx...x')
    trap(k, 12, trb=104); trap(k, 14, trb=74); trap(k, 28, str=88, acc=127, trb=86, kit=116, prc=104, bas=124)
    k.af(36, ['str', 'acc', 'bas', 'pia', 'sol', 'trb', 'kit', 'cel', 'prc'], 1.8)


if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for n in sys.argv[1:] or CLIPS: CLIPS[n][0]()
