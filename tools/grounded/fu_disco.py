#!/usr/bin/env python3
"""Fully Ungrounded: Discogrot, ronde 1 (27 dec): drie stijlen als korte clip, nog geen nummer.
Jordi: "Italo, space disco en pure jaren 80 disco, van die 10 min lange hits achtige nummers stijl, die 3 opties gaan we proberen".
Alles op 112 bpm: de lampen van de kaart lopen op een tel van 32 frames. De groove valt meteen in (na elk gevecht begint de kaartmuziek opnieuw).
Gebruik: python3.11 tools/grounded/fu_disco.py [naam ...]; opnemen: MOTIEF=disco python3.11 tools/grounded/motief_opnemen.py <werkmap>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
import motief_genres2 as g2
from motief_genres2 import *
CLIPS, DUUR = {}, g1.DUUR
MAP = 'docs/concept/muziek/discogrot/'
UIT = MAP + 'midi/'
g1.UIT = UIT
g2.CLIPS = CLIPS                                                      # `clip` uit motief_genres2 schrijft hierheen
DKICK, DSNARE, TOM_H, TOM_L = 76, 77, 78, 79
VIER = 'X...X...X...X...'


def arp(noten, stappen=16, start=0):
    """zestienden die door `noten` lopen; met een aantal dat niet op 16 deelt schuift het figuur langs de tel."""
    return ' '.join('%s:1' % noten[(start + i) % len(noten)] for i in range(stappen))


def zwel(k, part, b, maten, van, tot, stap=4):
    """volume laten groeien of zakken (CC7)."""
    n = maten * 16 // stap
    for i in range(n + 1): k.a.cc(part, k.a.t(b, i * stap), 7, int(van + (tot - van) * i / n))


@clip('Italo-disco', '', 'Pulserende synthbas in octaven, een tokkelend synthfiguur en een simpele, dromerige melodie.')
def italo():
    k = K('italo', 112, [('bas', 39, 84, 64, 'ds'), ('arp', 87, 68, 40, 'ds'), ('pad', 48, 58, 64, 'ds'), ('lead', 81, 104, 70, 'ds'), ('bel', 11, 86, 92, 'ds'),
                         ('ec', 83, 34, 100, 'psg'), ('kit', 127, 92, 64, 'drum'), ('oh', 127, 127, 72, 'drum'), ('hat', 122, 62, 76, 'psg')])
    PR = ['Am', 'F', 'G', 'Em', 'Am', 'F', 'G', 'E']
    R = {'Am': 'A1 A2', 'F': 'F1 F2', 'G': 'G1 G2', 'Em': 'E1 E2', 'E': 'E1 E2'}
    AR = {'Am': 'A4 C5 E5 A5 E5 C5', 'F': 'A4 C5 F5 A5 F5 C5', 'G': 'G4 B4 D5 G5 D5 B4', 'Em': 'G4 B4 E5 G5 E5 B4', 'E': 'G#4 B4 E5 G#5 E5 B4'}
    PD = {'Am': 'C4+E4', 'F': 'C4+F4', 'G': 'B3+D4', 'Em': 'B3+E4', 'E': 'B3+E4'}
    for b in range(16):
        c = PR[b % 8]; lo, hi = R[c].split()
        k.m('bas', b, ('{0}:2 {1}:1 {0}:1 {0}:2 {1}:2 {0}:2 {1}:1 {0}:1 {0}:2 {1}:2').format(lo, hi), 104, .95)
        a = arp(AR[c].split()); k.m('arp', b, a, 88, 1.0)
        if b >= 8: k.m('ec', b, 'r:3 ' + ' '.join(a.split()[:13]), 76, .8)
        if b >= 4: k.m('pad', b, PD[c] + ':16', 88, .97)
    L = ['E5:6 D5:2 C5:4 A4:4', 'C5:12 r:4', 'D5:6 C5:2 B4:4 G4:4', 'B4:12 r:4', 'E5:6 D5:2 C5:4 E5:4', 'A5:10 G5:2 F5:4', 'G5:6 D5:2 G5:4 A5:4', 'G#5:14 r:2']
    for i, t in enumerate(L): k.m('lead', 8 + i, t, 98, .97)
    for b in (4, 6): k.m('bel', b, 'r:6 E5:2 A5:2 B5:6' if b == 4 else 'r:6 D5:2 G5:2 B5:6', 92, .97)
    k.m('bel', 9, 'r:8 F5:2 A5:2 C6:4', 92, .97); k.m('bel', 11, 'r:8 E5:2 G5:2 B5:4', 92, .97)
    k.d('kit', range(16), {DKICK: VIER}); k.d('kit', range(2, 16), {CLAP: '....X.......X...'})
    k.d('oh', range(2, 16), {HAT_O: '..X...X...X...X.'}, 9); k.d('kit', (7, 15), {TOM_H: '..........xx....', TOM_L: '............x.xx'})
    k.d('kit', (8,), {CRASH: 'x...............'}); k.d('hat', range(16), {HAT: 'x.oox.oox.oox.oo'})
    k.af(16, ['lead', 'bas', 'kit', 'oh', 'bel', 'arp', 'pad'], 1.8)


@clip('Space disco', '', 'Een grondtoon, een bas die blijft draaien en echo; halverwege valt het ritme weg en komt het voller terug.')
def space():
    k = K('space', 112, [('bas', 33, 118, 64, 'ds'), ('arp', 87, 60, 30, 'ds'), ('ec', 83, 40, 104, 'psg'), ('pad', 48, 40, 64, 'ds'), ('rho', 5, 66, 84, 'ds'),
                         ('vib', 11, 88, 50, 'ds'), ('ve', 11, 42, 104, 'ds'), ('lead', 81, 84, 70, 'ds'), ('kit', 127, 108, 64, 'drum'), ('oh', 127, 122, 72, 'drum'), ('con', 127, 72, 46, 'drum'), ('hat', 122, 56, 76, 'psg')])
    BS = ['E2:4 E3:2 D3:2 E2:3 G2:3 B2:2', 'E2:4 E3:2 D3:2 B2:2 A2:2 G2:2 D2:2',
          'A1:4 A2:2 G2:2 A1:3 C#2:3 E2:2', 'A1:4 A2:2 G2:2 E2:2 D2:2 C#2:2 D2:2']   # elke toon klinkt door tot de volgende (les Klunp)
    A5 = 'E4 G4 B4 D5 E5'.split(), 'E4 G4 A4 C#5 E5'.split()           # vijf noten over zestien: schuift langs de tel
    st = 0
    for b in range(16):
        h = b % 4 // 2
        if b not in (8, 9): k.m('bas', b, BS[b % 4], 104, .98)
        a = arp(A5[h], 16, st); st += 16
        k.m('arp', b, a, 88, 1.0); k.m('ec', b, 'r:3 ' + ' '.join(a.split()[:13]), 80, .8, 12 if b >= 10 else 0)
        if b >= 4: k.m('pad', b, ('D4:16', 'D4:16', 'C#4:16', 'E4:16')[b % 4], 92, .98)
        if b >= 2 and b not in (8, 9): k.m('rho', b, 'r:6 {0}:2 r:6 {0}:2'.format(('D4+F#4', 'E4+C#4')[h]), 84, .95)
    zwel(k, 'pad', 4, 4, 28, 64); zwel(k, 'pad', 8, 2, 64, 100, 2); k.a.cc('pad', k.a.t(10, 0), 7, 62)
    V = {4: 'r:4 B4:4 D5:2 E5:6', 6: 'r:4 E5:4 C#5:2 A4:6', 8: 'r:4 F#5:4 E5:2 B4:6'}
    for b, t in V.items():
        k.m('vib', b, t, 96, .98); k.m('ve', b, 'r:7 ' + ' '.join(t.split()[1:]) + ' r:13', 84, .98)
    for b, t in {10: 'B4:10 D5:6', 11: 'E5:16', 12: 'E5:6 C#5:10', 13: 'A4:12 r:4', 14: 'B4:10 D5:6', 15: 'F#5:8 E5:8'}.items(): k.m('lead', b, t, 96, .98)
    voll = [b for b in range(16) if b not in (8, 9)]
    k.d('kit', voll, {DKICK: VIER}); k.d('oh', [b for b in voll if b >= 2], {HAT_O: '..X...X...X...X.'}, 9)
    k.d('kit', [b for b in voll if b >= 4], {DSNARE: '....x.......x...'})
    k.d('kit', (9,), {TOM_H: '........x.xx....', TOM_L: '............xxxx'}); k.d('kit', (10,), {CRASH: 'x...............'})
    k.d('con', [b for b in voll if b >= 4], {CONGA_O: '...x.....x.x....', TUMBA: '.x...x.......x.x'})
    k.d('hat', voll, {HAT: 'x.oox.oox.oox.oo'})
    k.af(16, ['lead', 'vib', 'bas', 'kit', 'oh', 'pad', 'arp', 'rho', 've', 'con'], 1.8)


@clip('Jaren 80-disco', '', 'Een band die laag voor laag aanschuift, zoals op een lange 12-inch: springende bas, ritmegitaar, strijkers en blazers.')
def tachtig():
    k = K('tachtig', 112, [('bas', 33, 122, 64, 'ds'), ('gtr', 94, 84, 98, 'ds'), ('gt2', 95, 92, 28, 'ds'), ('rho', 5, 66, 44, 'ds'), ('str', 48, 68, 52, 'ds'), ('tpt', 56, 118, 80, 'ds'),
                           ('trb', 57, 116, 60, 'ds'), ('kit', 127, 108, 64, 'drum'), ('oh', 127, 127, 72, 'drum'), ('hat', 122, 66, 76, 'psg')])
    BS = ['F1:3 F2:3 F1:2 F2:2 A1:2 C2:2 F#1:2', 'G1:3 G2:3 G1:2 G2:2 B1:2 D2:2 G#1:2',      # geen losse zestienden, geen gaten (les Klunp)
          'A1:3 A2:3 A1:2 A2:2 E2:2 G2:2 A2:2', 'A1:3 G2:3 E2:2 G2:2 E2:2 D2:2 E1:2']
    GT = ['E4+A4', 'D4+B4', 'E4+C5', 'E4+G4']; RH = ['E4', 'F4', 'C4', 'E4']
    for b in range(16):
        i = b % 4
        k.m('bas', b, BS[i], 106, .98)
        k.m('gtr', b, 'r:2 {0}:2 {0}:2 {0}:3 {0}:3 {0}:2 {0}:2'.format(GT[i]), 94, .98)
        if b >= 4 and i in (0, 2): k.m('gt2', b, 'r:3 A4:2 r:11' if b in (10, 14) else 'r:3 A4:2 r:4 G4:3 r:4', 90, .95)
        if b >= 4: k.m('rho', b, ('r:2 {0}:4 r:10' if b in (7, 10, 11, 14) else 'r:2 {0}:4 r:4 {0}:4 r:2').format(RH[i]), 84, .95)
    S1 = ['C5:16', 'B4:12 C5:2 D5:2', 'E5:16', 'G5:8 E5:4 D5:2 C5:2']
    S2 = ['A5:6 G5:2 E5:4 C5:4', 'D5:4 E5:2 G5:6 A5:4', 'C6:10 B5:2 A5:4', 'G5:8 r:4 E5:1 F5:1 G5:1 G#5:1']
    S3 = S2[:3] + ['E5:4 G5:4 A5:8']
    for j, blok in ((4, S1), (8, S2), (12, S3)):
        for i, t in enumerate(blok): k.m('str', j + i, t, 96, .98)
    ST = ['r:14 {h}:2', 'r:16', 'r:6 {h}:1 {h}:1 r:2 {h}:4 r:2', 'r:8 {h}:2 r:6']
    HT, HB = ['E5', 'D5', 'E5', 'D5'], ['A3', 'B3', 'C4', 'G3']
    for b in range(8, 16):
        i = b % 4
        k.m('tpt', b, ST[i].format(h=HT[i]), 98, .92); k.m('trb', b, ST[i].format(h=HB[i]), 96, .92)
    k.d('kit', range(16), {DKICK: VIER}); k.d('oh', range(16), {HAT_O: '..X...X...X...X.'}, 9); k.d('kit', range(2, 16), {DSNARE: '....x.......x...'})
    k.d('kit', range(4, 16), {CLAP: '....X.......X...'}); k.d('kit', (7, 11), {TOM_H: '..........xx....', TOM_L: '.............xxx'})
    k.d('kit', (8, 12), {CRASH: 'x...............'}); k.d('hat', range(16), {HAT: 'xoxoxoxoxoxoxoxo'})
    k.af(16, ['str', 'bas', 'kit', 'oh', 'tpt', 'trb', 'gtr', 'rho', 'gt2'], 1.8)


if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for n in sys.argv[1:] or CLIPS: CLIPS[n][0](); print(n, round(DUUR[n], 1), 's')
