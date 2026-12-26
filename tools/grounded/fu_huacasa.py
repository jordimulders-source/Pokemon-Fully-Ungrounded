#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Huacasa, ronde 1 (26 dec): drie ondergronden (motoren), nog geen nummer en geen eigen melodie.
Jordi: "laten we een theme voor huacasa maken, ik wil het motief van mamallpa later in het nummer terug laten komen ook",
"huacasa is geen legendary". Elke proef: eerst alleen de motor, daarna schuiven haar negen noten er langzaam overheen.
Gebruik: python3.11 tools/grounded/fu_huacasa.py [naam ...]; opnemen: MOTIEF=huacasa python3.11 tools/grounded/motief_opnemen.py <werkmap>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
import motief_genres2 as g2
from motief_genres2 import *
CLIPS, DUUR = {}, g1.DUUR
MAP = 'docs/concept/muziek/huacasa/'
UIT = MAP + 'midi/'
g1.UIT = UIT
g2.CLIPS = CLIPS                                                      # `clip` uit motief_genres2 schrijft hierheen


@clip('Steen op steen', '', 'Zwaar en traag, met gaten.')
def steen():
    k = K('steen', 92, [('tuba', 58, 104, 64, 'ds'), ('timp', 47, 116, 50, 'ds'), ('piz', 45, 124, 88, 'ds'), ('org', 17, 66, 64, 'ds'),
                        ('hrn', 60, 76, 76, 'ds'), ('kor', 52, 48, 52, 'ds'), ('bom', 127, 100, 64, 'drum')])
    for b in range(0, 10, 2):
        k.m('tuba', b, 'E2:3 r:1 E2:2 F2:2 r:2 D2:2 E2:4 r:4 E2:2 G2:2 F2:3 D2:3 r:2', 106, .85)
        if b >= 2: k.m('timp', b, 'E2:2 r:6 B1:2 r:2 E2:1 E2:1 r:2 r:6 B1:2 E2:2 r:6', 96, .9)
        if b >= 2: k.m('piz', b, 'r:10 B3:2 A#3:2 B3:2 r:2 B3:2 r:8 F3:2 E3:2', 100, .8, 12)
    k.m('org', 4, 'E3+B3:14 r:2 E3+B3:8 F3+C4:6 r:2', 84, .97)
    k.m('org', 6, 'E3+G3:16 D3+G3:16 C3+G3:16 E3+G3:16', 80, .97)
    A = T9('4 4 4 20 | 4 4 4 8 12')
    k.t('hrn', 6, A, 104, .98, -12); k.t('kor', 6, A, 90, .98, -12)
    k.d('bom', range(10), {SBOM: 'X.......o.......'}); k.d('bom', range(1, 10, 2), {ARO: '..........x..x..'})
    k.af(10, ['hrn', 'tuba', 'timp', 'bom', 'piz', 'kor', 'org'], 2.4)


@clip('Er leeft iets binnen', '', 'Rollend in twaalven, houten klanken (currulao).')
def binnen():
    k = K('binnen', 132, [('ma', 12, 112, 44, 'ds'), ('mb', 12, 100, 88, 'ds'), ('bass', 33, 124, 64, 'ds'), ('str', 48, 62, 70, 'ds'),
                          ('kor', 52, 70, 56, 'ds'), ('trb', 57, 80, 74, 'ds'), ('trm', 127, 96, 64, 'drum'), ('shk', 127, 54, 88, 'drum')], bl=24)
    MA = '{0}:2 r:2 {1}:2 r:2 {2}:2 {1}:2 {0}:2 r:2 {1}:2 r:2 {3}:2 {1}:2'
    MB = 'r:4 {0}:2 r:4 {1}:2 r:4 {2}:2 r:4 {0}:2'
    AK = {'E': (('E3', 'B3', 'G3', 'A3'), ('E4', 'G4', 'F4'), 'E2:5 r:13 B1:4 r:2', 'E3+B3:22 r:2'),
          'D': (('D3', 'A3', 'F3', 'G3'), ('D4', 'F4', 'E4'), 'D2:5 r:13 F2:2 D2:2 r:2', 'F3+A3:22 r:2'),
          'C': (('C3', 'G3', 'E3', 'A3'), ('E4', 'G4', 'D4'), 'C2:5 r:13 G1:4 r:2', 'E3+G3:22 r:2')}
    for b, c in enumerate('EDEDEDEDCE'):
        a, m, bs, st = AK[c]
        k.m('ma', b, MA.format(*a), 100, 1.0)
        if b >= 1: k.m('mb', b, MB.format(*m), 92, 1.0, 12)
        if b >= 2: k.m('bass', b, bs, 104, .95)
        if b >= 4: k.m('str', b, st, 84, .98)
    A = T9('4 2 6 30 r6 | 4 2 6 12 18 r6')
    k.t('kor', 6, A, 104, .98, -12); k.t('trb', 6, A, 92, .98, -24)
    k.d('trm', range(2, 10), {SBOM: 'X.................x.....', CONGA_O: '....x.....x.....x...x...', TUMBA: '..........o.......x...o.'})
    k.d('shk', range(4, 10), {SHAKER: 'x.o.o.x.o.o.x.o.o.x.o.o.'})
    k.af(10, ['kor', 'ma', 'bass', 'trm', 'mb', 'trb', 'str', 'shk'], 2.4)


@clip('De muur komt los', '', 'Feller: trommels van de maracatu; haar noten vier keer zo langzaam eroverheen.')
def muur():
    k = K('muur', 116, [('bass', 33, 112, 64, 'ds'), ('trb', 57, 92, 84, 'ds'), ('str', 48, 84, 44, 'ds'), ('hrn', 60, 78, 76, 'ds'), ('kor', 52, 58, 52, 'ds'),
                        ('sur', 127, 127, 64, 'drum'), ('ago', 127, 62, 88, 'drum'), ('cax', 122, 28, 70, 'psg')])
    BS = {'E': 'E2:3 E2:3 G2:2 r:2 E2:1 D2:1 E2:2 B1:2', 'F': 'E2:3 E2:3 F2:2 r:2 G2:1 F2:1 D2:2 B1:2',
          'C': 'C2:3 C2:3 E2:2 r:2 C2:1 B1:1 C2:2 G1:2', 'D': 'D2:3 D2:3 F2:2 r:2 D2:1 C2:1 D2:2 A1:2'}
    TR = {'E': 'r:6 E3+B3:1 r:5 E3+B3:3 r:1', 'F': 'r:6 E3+B3:1 r:5 F3+C4:3 r:1', 'C': 'r:6 E3+C4:1 r:5 E3+C4:3 r:1', 'D': 'r:6 F3+A3:1 r:5 F3+A3:3 r:1'}
    ST = {'E': 'E3:2 r:2 E3:2 B3:2 r:2 A3:2 G3:2 r:2', 'F': 'E3:2 r:2 E3:2 B3:2 r:2 A3:2 F3:2 r:2', 'C': 'E3:2 r:2 E3:2 C4:2 r:2 B3:2 G3:2 r:2',
          'D': 'D3:2 r:2 D3:2 A3:2 r:2 G3:2 F3:2 r:2'}
    for b, c in enumerate('EFEFEFEEEECDEE'):
        if b >= 2: k.m('bass', b, BS[c], 106, .85)
        if b >= 4: k.m('trb', b, TR[c], 100, .8)
        if b >= 3: k.m('str', b, ST[c], 92, .75)
    A = T9('8 8 8 40 | 8 8 8 16 24')
    k.t('hrn', 6, A, 104, .98, -12); k.t('kor', 6, A, 92, .98, -12)
    k.d('sur', range(14), {SUR_L: 'X..X..X...X.....', SUR_H: '............X.x.'})
    k.d('ago', range(1, 14), {AGO_H: 'x...x.....x...x.', AGO_L: '..x...x.x...x...'})
    k.d('cax', range(1, 14), {CAIXA: 'xoxXooxoxoxXooxo'}, -10)
    k.af(14, ['hrn', 'sur', 'bass', 'trb', 'kor', 'str', 'ago'], 2.4)


if __name__ == '__main__':
    for n in sys.argv[1:] or CLIPS: CLIPS[n][0](); print(n, round(DUUR[n], 1), 's')
