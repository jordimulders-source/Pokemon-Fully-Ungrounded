#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Huacasa, ronde 2 (27 dec): vier genreproeven. Jordi: "ik wil vrolijk, iets van muziek wat past bij de andes, maar toch
mysterieus en historisch klinkend"; "maak wat samples". Eigen noten, geen bestaande melodie; het motief van Mamallpa zit er nog niet in.
Gebruik: python3.11 tools/grounded/fu_huacasa2.py [naam ...]; opnemen: MOTIEF=huacasa2 python3.11 tools/grounded/motief_opnemen.py <werkmap>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
import motief_genres2 as g2
from motief_genres2 import *
CLIPS, DUUR = {}, g1.DUUR
MAP = 'docs/concept/muziek/huacasa/r2/'
UIT = MAP + 'midi/'
g1.UIT = UIT
g2.CLIPS = CLIPS

DANS = '{r}:4 {q}:2 {r}:2 {r2}:4 {q2}:2 {r2}:2'                        # bas
AR = {'G': 'G4 B4 D5 B4', 'D': 'A4 D5 F#5 D5', 'C': 'G4 C5 E5 C5', 'Am': 'A4 C5 E5 C5', 'Em': 'G4 B4 E5 B4', 'B7': 'A4 B4 D#5 B4'}
CA, CB = ['G', 'D/G', 'C/G', 'D/Em'], ['Em', 'G/Em', 'C/G', 'B7/Em']


def tokkel(k, b, prog):
    """charango: gebroken akkoord in lang-kort-kort (een noot tegelijk, dus een of twee stemmen)"""
    for i, a in enumerate(prog):
        x, y = (a.split('/') * 2)[:2]
        n = [q for h in (x, y) for q in (AR[h].split()[2], AR[h].split()[0], AR[h].split()[1], AR[h].split()[2], AR[h].split()[1], AR[h].split()[0])]
        k.m('cha', b + i, ' '.join('%s:%d' % z for z in zip(n, [2, 1, 1, 2, 1, 1] * 2)), 88, 1.0)


def maten(k, part, b, regels, *a, **kw):
    for i, r in enumerate(regels):
        if r: k.m(part, b + i, r, *a, **kw)


@clip('Cachua', '', 'Rondedans: snel, in tweeen.')
def cachua():
    k = K('cachua', 126, [('gtr', 28, 84, 48, 'ds'), ('vio', 49, 84, 78, 'ds'), ('kor', 52, 60, 56, 'ds'), ('cha', 25, 112, 92, 'ds'), ('hrn', 60, 58, 40, 'ds'),
                          ('bass', 33, 116, 64, 'ds'), ('bom', 127, 100, 64, 'drum'), ('shk', 122, 18, 88, 'psg')])
    A = ['D5:4 B4:2 D5:2 G5:4 G5:4', 'F#5:2 E5:2 D5:4 B4:8', 'C5:4 C5:2 E5:2 D5:4 B4:4', 'A4:2 B4:2 F#4:4 E4:8']
    B = ['E5:4 E5:2 E5:2 G5:4 E5:4', 'D5:4 B4:4 E5:8', 'G5:4 E5:4 D5:4 B4:4', 'A4:4 F#4:4 E4:8']
    maten(k, 'gtr', 2, A, 104, .97); maten(k, 'gtr', 14, A, 104, .97)
    maten(k, 'vio', 6, A, 96, .96); maten(k, 'gtr', 6, ['r:4 G4:4 r:4 B4:4', 'r:4 A4:4 r:2 G4:2 D4:4', 'r:4 G4:4 r:4 G4:4', 'r:4 D4:4 r:2 G4:2 B4:4'], 92, .97)
    maten(k, 'vio', 10, B, 98, .96); maten(k, 'gtr', 10, ['r:8 B4:2 G4:2 E4:4', 'r:8 G4:2 B4:2 D5:4', 'r:8 G4:2 A4:2 G4:4', 'r:8 G4:2 F#4:2 E4:4'], 96, .97)
    maten(k, 'kor', 10, ['G4:16', 'G4:8 B4:8', 'E4:8 G4:8', 'D#4:8 E4:8'], 86, .98)
    maten(k, 'vio', 14, ['B4:16', 'A4:8 G4:8', 'G4:12 F#4:4', 'F#4:8 G4:8'], 90, .98); maten(k, 'hrn', 14, ['G3:12 D4:4', 'D4:8 B3:8', 'E4:8 D4:8', 'A3:8 B3:8'], 92, .98)
    tokkel(k, 0, ['Em', 'Em'] + CA + CA + CB + CA)
    k.b('bass', 0, ['Em', 'Em'] + CA + CA + CB + CA, DANS, 104, .95)
    k.d('bom', range(18), {SBOM: 'X.......X.......', ARO: '....x.xx....x.xx'}); k.d('shk', range(2, 18), {SHAKER: 'x.oox.oox.oox.oo'})
    k.af(18, ['gtr', 'vio', 'bass', 'bom', 'cha', 'hrn', 'kor'], 2)


@clip('Diablada', '', 'Duivelsdans: koper en zware trommels.')
def diablada():
    k = K('diablada', 116, [('tpt', 56, 96, 56, 'ds'), ('trb', 57, 74, 80, 'ds'), ('hrn', 60, 46, 40, 'ds'), ('tuba', 58, 104, 64, 'ds'), ('kor', 52, 40, 64, 'ds'),
                            ('bom', 127, 112, 64, 'drum'), ('cra', 127, 44, 84, 'drum'), ('cax', 122, 30, 70, 'psg')])
    A = ['B4:3 B4:1 E5:4 G5:3 F#5:1 E5:4', 'D5:3 E5:1 D5:4 B4:8', 'C5:3 C5:1 E5:4 D5:3 C5:1 B4:4', 'A4:3 G4:1 F#4:4 E4:8']
    B = ['D5:3 D5:1 G5:4 B5:3 A5:1 G5:4', 'F#5:3 G5:1 A5:4 D5:8', 'E5:3 E5:1 G5:4 F#5:3 E5:1 D5:4', 'C5:3 B4:1 A4:4 G4:8']
    PA, PB = ['Em', 'G', 'C/G', 'B7/Em'], ['G', 'D', 'C/D', 'D/G']
    k.m('kor', 0, 'E4+B4:14 r:2 F4+C5:8 E4+B4:6 r:2', 84, .98); k.m('trb', 0, 'E3:6 F3:2 E3:8 r:8 B2:2 D3:2 E3:4', 96, .95)
    maten(k, 'trb', 2, A, 100, .93, -12)
    maten(k, 'tpt', 6, A, 98, .93)
    maten(k, 'trb', 6, ['G3:8 B3:8', 'r:6 G3:2 B3:4 D4:4', 'E4:8 D4:4 B3:4', 'D#4:4 B3:4 r:2 G3:2 E3:4'], 96, .95)
    maten(k, 'tpt', 10, B, 98, .93)
    maten(k, 'trb', 10, ['B3:12 D4:4', 'A3:6 F#3:2 F#3:4 A3:4', 'C4:8 A3:8', 'F#3:4 D3:4 r:2 B3:2 G3:4'], 96, .95)
    maten(k, 'kor', 10, ['G4:16', 'F#4:16', 'G4:8 A4:8', 'F#4:8 G4:8'], 84, .98)
    P = PA + PA + PB
    k.b('hrn', 2, P, 'r:2 {c}:2 r:2 {c}:2 r:2 {c2}:2 r:2 {c2}:2', 90, .8)
    k.m('tuba', 0, 'E2:16 E2:12 B1:4', 96, .97); k.b('tuba', 2, P, '{r}:3 {r}:1 {q}:4 {r2}:3 {r2}:1 {q2}:4', 102, .93)
    k.d('bom', range(14), {SBOM: 'X.......X.......'}); k.d('bom', range(2, 14), {BOMBO: '......o.......oo'})
    k.d('cax', range(2, 14), {CAIXA: 'x.oxx.oxx.oxxoox'}); k.d('cra', range(6, 14, 4), {CRASH: 'X...............'})
    k.af(14, ['tpt', 'trb', 'tuba', 'bom', 'hrn', 'kor', 'cra'], 2)


SOP = ['G4:8 A4:4 B4:4', 'D5:6 C5:2 B4:8', 'C5:4 B4:4 A4:4 G4:4', 'A4:4 F#4:4 G4:8', 'B4:8 C5:4 B4:4', 'A4:6 G4:2 F#4:8', 'G4:4 A4:4 B4:4 G4:4', 'F#4:8 E4:8']
ALT = ['D4:8 F#4:4 G4:4', 'F#4:8 G4:8', 'E4:4 E4:4 E4:4 D4:4', 'E4:4 D4:4 D4:8', 'G4:8 E4:4 E4:4', 'E4:8 D#4:8', 'E4:4 D4:4 D4:4 E4:4', 'D#4:8 B3:8']
TEN = ['B3:8 A3:4 D4:4', 'A3:8 B3:8', 'G3:4 G3:4 C4:4 B3:4', 'C4:4 A3:4 B3:8', 'B3:8 G3:4 G3:4', 'C4:8 B3:8', 'B3:4 A3:4 B3:4 C4:4', 'B3:4 A3:4 G3:8']
BAS = ['G2:8 D3:4 G3:4', 'D3:8 G2:8', 'C3:4 E3:4 A2:4 G2:4', 'C3:4 D3:4 G2:8', 'E3:8 C3:4 E3:4', 'A2:8 B2:8', 'E3:4 F#3:4 G3:4 C3:4', 'B2:8 E2:8']
HARM = ['G', 'D/G', 'C/Am', 'Am/G', 'Em/C', 'Am/B7', 'Em/G', 'B7/Em']


@clip('Andesbarok', '', 'Processie: vier stemmen, daarna komt de stoet in beweging.')
def barok():
    k = K('barok', 104, [('sop', 52, 70, 64, 'ds'), ('alt', 52, 50, 46, 'ds'), ('ten', 17, 82, 82, 'ds'), ('bas', 17, 104, 64, 'ds'), ('vio', 48, 86, 84, 'ds'),
                         ('cha', 25, 124, 40, 'ds'), ('bom', 127, 100, 64, 'drum'), ('shk', 122, 18, 88, 'psg')])
    for b in (0, 8):
        maten(k, 'sop', b, SOP, 98, .98); maten(k, 'alt', b, ALT, 90, .98); maten(k, 'ten', b, TEN, 90, .98); maten(k, 'bas', b, BAS, 94, .98)
    maten(k, 'vio', 8, ['r:4 G5:4 F#5:4 D5:4', 'r:6 A5:2 G5:4 D5:4', 'E5:2 G5:2 G5:4 E5:4 D5:4', 'E5:2 C5:2 A4:4 B4:8',
                        'r:4 G5:4 G5:4 E5:4', 'r:6 E5:2 D#5:4 B4:4', 'E5:4 F#5:4 G5:4 E5:4', 'B4:4 D#5:4 E5:8'], 92, .97)
    for i, c in enumerate(HARM):
        x, y = (c.split('/') * 2)[:2]
        k.m('cha', 8 + i, ' '.join('%s:2' % n for n in (AR[x] + ' ' + AR[y]).split()), 92, 1.0)
    k.d('bom', range(8), {SBOM: 'X...........o...'}); k.d('bom', range(8, 16), {SBOM: 'X.......X...o...', ARO: '....x.xx....x.xx'})
    k.d('shk', range(8, 16), {SHAKER: 'x.oox.oox.oox.oo'})
    k.af(16, ['sop', 'bas', 'vio', 'cha', 'bom', 'ten', 'alt'], 2.4)


@clip('Mengsel', '', 'Schelphoorn, koor, en dan dezelfde koorzin als dans.')
def meng():
    k = K('meng', 122, [('put', 60, 92, 64, 'ds'), ('kor', 52, 68, 60, 'ds'), ('org', 17, 50, 64, 'ds'), ('gtr', 28, 84, 46, 'ds'), ('vio', 49, 84, 80, 'ds'),
                        ('cha', 25, 112, 92, 'ds'), ('bass', 33, 116, 64, 'ds'), ('bom', 127, 104, 64, 'drum'), ('shk', 122, 18, 88, 'psg')])
    k.m('put', 0, 'E3:3 B3:13 r:4 E3:2 B3:10', 104, .98); k.m('org', 0, 'E3+B3:32', 70, .98)
    Z, H = SOP[4:], ['Em/C', 'Am/B7', 'Em/G', 'B7/Em']
    maten(k, 'kor', 2, Z, 98, .98)
    maten(k, 'org', 2, ['E3+B3:8 C3+G3:4 E3+G3:4', 'A2+E3:8 B2+D#3:8', 'E3+B3:4 D3+F#3:4 G3+B3:4 C3+G3:4', 'B2+F#3:8 E2+B2:8'], 84, .98)
    D = ['B4:4 B4:2 B4:2 C5:4 B4:4', 'A4:4 A4:2 G4:2 F#4:8', 'G4:4 A4:4 B4:2 A4:2 G4:4', 'F#4:4 F#4:2 D#4:2 E4:8']
    maten(k, 'gtr', 6, D, 106, .97)
    maten(k, 'vio', 10, D, 98, .96, 12); maten(k, 'gtr', 10, ['r:4 G4:4 r:4 E4:4', 'r:4 E4:4 r:2 D#4:2 B3:4', 'r:4 E4:4 r:4 D4:4', 'r:4 A4:4 r:2 G4:2 E4:4'], 96, .97)
    maten(k, 'vio', 14, D, 98, .96, 12); maten(k, 'kor', 14, ['E4:16', 'E4:8 D#4:8', 'E4:8 G4:8', 'F#4:8 E4:8'], 94, .98)
    maten(k, 'put', 14, ['r:8 E3:2 B3:6', 'A3:8 B3:8', 'r:8 G3:2 B3:6', 'B3:8 E3:8'], 92, .97); maten(k, 'gtr', 14, ['r:8 G4:2 B4:2 E4:4', 'r:8 A4:2 F#4:2 D#4:4', 'r:8 D4:2 G4:2 B4:4', 'r:8 G4:2 B4:2 E4:4'], 96, .97)
    tokkel(k, 6, H * 3); k.b('bass', 6, H * 3, DANS, 104, .95)
    k.d('bom', range(6), {SBOM: 'X...........o...'}); k.d('bom', range(6, 18), {SBOM: 'X.......X.......', ARO: '....x.xx....x.xx'}); k.d('shk', range(6, 18), {SHAKER: 'x.oox.oox.oox.oo'})
    k.af(18, ['gtr', 'vio', 'bass', 'bom', 'kor', 'put', 'cha', 'org'], 2.2)


if __name__ == '__main__':
    for n in sys.argv[1:] or CLIPS: CLIPS[n][0](); print(n, round(DUUR[n], 1), 's')
