#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Wild, ronde 1 (31 dec): vier begeleidingen zonder melodie, elk rond een ander pianoritme.
Jordi: "die salsa piano, maar dan daar een opzwepende battle theme van maken", "dansbaar, ritmisch, opzwepend", "denk breed", "niet mixen om het mixen",
"keccles is lager tempo dan wat ik hier van plan ben". Dus per clip een idee, en sneller dan Keccles (190). Eigen noten; geen riff uit Dry Bones Burnout.
Gebruik: python3.11 tools/grounded/fu_wild.py [naam ...]; opnemen: MOTIEF=wild python3.11 tools/grounded/motief_opnemen.py <werkmap> [naam ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
from motief_genres import *
CLIPS, DUUR = {}, g1.DUUR
g1.CLIPS = CLIPS
MAP = 'docs/concept/muziek/wild/r1/'
UIT = MAP + 'midi/'
g1.UIT = UIT
DKICK, DSNARE, TOM_H, TOM_L, LCRASH = 76, 77, 78, 79, 80
BPM = {'drieen': 176 * 16 / 12, 'salsa': 236, 'boogaloo': 172, 'neworleans': 212, 'piano_studie': 130 * 16 / 12, 'piano_riff': 138 * 16 / 12, 'piano_montuno': 200, 'piano_montuno2': 200, 'piano_montuno3': 220, 'piano_montuno4': 220, 'piano_montuno5': 220}


def slag(k, part, b, tekst, vel=96, vast=None):
    """'0:G3 3:Bb3+D4 ...' = positie:noten; elke slag klinkt tot de volgende, of `vast` zestienden."""
    q = [(float(a), nt) for a, nt in (x.split(':') for x in tekst.split())]
    for i, (x, nt) in enumerate(q):
        ln = (q[i + 1][0] if i + 1 < len(q) else k.bl) - x
        for z in nt.split('+'): k.n(part, b, x, (min(ln, vast) if vast else ln) * .95, z, vel + (8 if i == 0 else (0, -5, 3)[i % 3]))


# ------------------------------------------------------------------ 1. in drieen: maat 1 telt 4 x 3, maat 2 telt 3 x 4
@clip('In drieën', 'wild', 'Een maat van vier groepjes van drie, dan een van drie groepjes van vier. Piano, bas en trommels schakelen samen om.')
def drieen():
    k = K('drieen', 176, [('pia', 1, 127, 72, 'ds'), ('bas', 33, 124, 64, 'ds'), ('tpt', 56, 84, 84, 'ds'), ('trb', 57, 84, 44, 'ds'), ('kit', 127, 104, 64, 'drum'), ('con', 127, 92, 48, 'drum'), ('bel', 127, 70, 84, 'drum')], bl=12)
    H = {'Gm': ('D4', 'G4+Bb4', 'F4+A4', 'G2', 'D3'), 'Cm': ('Eb4', 'G4+C5', 'F4+Bb4', 'C2', 'G2'), 'Ab': ('Eb4', 'Ab4+C5', 'G4+Bb4', 'Ab1', 'Eb2'), 'D': ('D4', 'F#4+C5', 'F#4+A4', 'D2', 'A2')}
    PR = ['Gm', 'Gm', 'Cm', 'D', 'Gm', 'Gm', 'Ab', 'D', 'Gm', 'Gm', 'Cm', 'D', 'Gm', 'Cm', 'Ab', 'D', 'Gm', 'Cm', 'Ab', 'D']
    for b, c in enumerate(PR):
        L, A, B, r, v = H[c]
        slag(k, 'pia', b, ('0:%s 2:%s 3:%s 5:%s 6:%s 8:%s 9:%s 11:%s' % (L, A, L, A, L, B, L, A)) if b % 2 == 0 else ('0:%s 2:%s 4:%s 6:%s 8:%s' % (A, L, B, L, A)), 100)
        if b >= 4: slag(k, 'bas', b, ('0:%s 3:%s 6:%s 9:%s' % (r, v, r, v)) if b % 2 == 0 else ('2:%s 4:%s 8:%s' % (r, v, r)), 108)
    full = range(4, 20)
    k.d('bel', range(2, 20), {COWBELL: 'x.x.xx.x.x.x'})
    k.d('con', [b for b in full if b % 2 == 0], {CONGA_S: '..x..x..x..x', TUMBA: 'x.....x.....'}); k.d('con', [b for b in full if b % 2], {CONGA_O: '..x...x...x.', TUMBA: '....x...x...'})
    k.d('kit', [b for b in full if b % 2 == 0], {DKICK: 'X.....X.....', DSNARE: '...X.....X..'}); k.d('kit', [b for b in full if b % 2 and b not in (3, 11, 19)], {DKICK: 'X.......x...', DSNARE: '....X.......'})
    k.d('kit', (3, 11, 19), {TIM_H: 'X.x.X.x.....', TIM_L: '........X.xx'}); k.d('kit', (4, 12), {LCRASH: 'x...........'})
    for b, hi, lo in ((13, 'G4', 'Eb4'), (15, 'A4', 'F#4'), (17, 'G4', 'Eb4'), (19, 'C5', 'F#4')):
        slag(k, 'tpt', b, '4:%s 8:%s' % (hi, hi), 104, 3); slag(k, 'trb', b, '4:%s 8:%s' % (lo, lo), 104, 3)
    for b in (8, 10): slag(k, 'trb', b, '0:G3 3:Bb3 6:D4 9:C4' if b == 8 else '0:C4 3:Bb3 6:G3 9:Eb4', 100)
    k.af(20, ['pia', 'bas', 'kit', 'tpt', 'trb', 'con', 'bel'], 1.4)


# ------------------------------------------------------------------ 2. echte salsa, clave 2-3, hoog tempo
@clip('Salsa, hoog tempo', 'wild', 'De echte salsapiano: maat 1 op de tel beginnen, maat 2 helemaal ernaast. De bas zet het volgende akkoord te vroeg in.')
def salsa():
    k = K('salsa', 236, [('pia', 1, 127, 76, 'ds'), ('bas', 33, 124, 64, 'ds'), ('tpt', 56, 92, 60, 'ds'), ('tp2', 56, 74, 80, 'ds'), ('kit', 127, 96, 64, 'drum'), ('con', 127, 98, 48, 'drum'), ('cla', 127, 74, 84, 'drum')])
    H = {'Fm': ('F', 'Ab', 'C', 'F2', 'C2'), 'Db': ('F', 'Ab', 'Db', 'Db2', 'Ab1'), 'Bbm': ('F', 'Bb', 'Db', 'Bb1', 'F2'), 'C': ('E', 'G', 'Bb', 'C2', 'G1')}
    PR = ['Fm', 'Fm', 'Bbm', 'C'] * 2 + ['Fm', 'Db', 'Bbm', 'C'] * 4
    for b, c in enumerate(PR):
        a, m, h, r, v = H[c]; nx = H[PR[(b + 1) % len(PR)]]
        o = lambda x: '%s4+%s5' % (x, x) if x[0] != 'C' or x == 'C' and 0 else '%s4+%s5' % (x, x)
        slag(k, 'pia', b, '0:%s4 2:%s4+%s5 4:%s4 6:%s4+%s5 10:%s4 14:%s4+%s5' % (a, m, 'C' if h == 'C' else h, a, m, h, a, nx[1], nx[2]) if b % 2 == 0
             else '2:%s4 6:%s4+%s5 10:%s4 14:%s4+%s5' % (a, m, h, a, nx[1], nx[2]), 102)
        if b >= 4: slag(k, 'bas', b, ('0:%s ' % r if b == 4 else '') + '6:%s 12:%s' % (v, nx[3]), 112, 6)
    full = range(4, 24)
    k.d('cla', [b for b in range(0, 24) if b % 2 == 0], {CLAVES: '....x...x.......'}); k.d('cla', [b for b in range(0, 24) if b % 2], {CLAVES: 'x.....x.....x...'})
    k.d('con', full, {CONGA_S: '....x...........', CONGA_O: '............x.x.'}); k.d('con', [b for b in full if b % 2], {TUMBA: '......x.x.......'})
    k.d('kit', range(8, 24), {COWBELL: 'x...x.x.x.x.x.x.'}); k.d('kit', full, {DKICK: 'X.......X.......'}); k.d('kit', range(16, 24), {DSNARE: '....x.......x...'})
    k.d('kit', (3, 15), {TIM_H: '....X.x.X.x.....', TIM_L: '............X.xx'}); k.d('kit', (4, 16), {LCRASH: 'x...............'})
    for b, (t, u) in {9: ('Ab4', 'F4'), 11: ('G4', 'E4'), 13: ('Ab4', 'F4'), 15: ('Bb4', 'G4')}.items(): slag(k, 'tpt', b, '6:%s 10:%s' % (t, t), 104, 3); slag(k, 'tp2', b, '6:%s 10:%s' % (u, u), 104, 3)
    for b in (16, 20):
        for part, t in (('tpt', ('C5', 'Db5', 'Bb4', 'C5')), ('tp2', ('Ab4', 'Ab4', 'F4', 'G4'))):
            slag(k, part, b, '0:%s 6:%s 12:%s' % (t[0], t[0], t[1]), 104, 4); slag(k, part, b + 1, '2:%s 6:%s' % (t[1], t[1]), 104, 4)
            slag(k, part, b + 2, '0:%s 6:%s 12:%s' % (t[2], t[2], t[3]), 104, 4); slag(k, part, b + 3, '2:%s 6:%s' % (t[3], t[3]), 104, 4)
    k.af(24, ['pia', 'bas', 'tpt', 'kit', 'con', 'tp2', 'cla'], 1.4)


# ------------------------------------------------------------------ 3. boogaloo: piano in blokken, klappen op 2 en 4
@clip('Boogaloo', 'wild', 'New York, jaren 60: salsapiano op een soulbeat. Piano in korte blokken, handklappen op 2 en 4, de bas loopt er een eigen riff onder.')
def boogaloo():
    k = K('boogaloo', 172, [('pia', 1, 127, 64, 'ds'), ('bas', 92, 120, 64, 'ds'), ('trb', 57, 96, 44, 'ds'), ('org', 17, 60, 90, 'ds'), ('kit', 127, 112, 64, 'drum'), ('klp', 127, 104, 72, 'drum'), ('con', 127, 88, 48, 'drum')])
    V, W = 'Eb4+G4+C5', 'Eb4+A4+C5'
    PR = ['i', 'IV'] * 6 + ['VI', 'V'] + ['i', 'IV'] * 2
    for b, c in enumerate(PR):
        if c in ('i', 'IV'): slag(k, 'pia', b, '0:%s 3:%s 6:%s 10:%s 12:%s' % (V, V, V, W, W) if c == 'i' else '2:%s 4:%s 8:%s 11:%s' % (W, W, 'D4+G4+Bb4', 'D4+G4+Bb4'), 102, 2)
        else: slag(k, 'pia', b, '0:{0} 3:{0} 6:{0} 8:{0} 11:{0} 14:{0}'.format('Eb4+Gb4+C5' if c == 'VI' else 'F4+B4+D5'), 106, 2)
        if b >= 2: k.m('bas', b, {'i': 'C2:3 C2:1 r:2 Eb2:2 F2:2 r:2 G2:2 Bb2:2', 'IV': 'A2:4 G2:2 F2:4 Eb2:2 D2:2 B1:2', 'VI': 'Ab1:4 C2:2 Eb2:4 Gb2:2 Eb2:2 C2:2', 'V': 'G1:4 B1:2 D2:4 F2:2 G2:2 B1:2'}[c], 110, .95)
    k.d('klp', range(0, 18), {CLAP: '....X.......X...'}); k.d('kit', [b for b in range(2, 18) if b != 13], {DKICK: 'X.x...x...X.....', DSNARE: '....X..o.o..X...'})
    k.d('kit', range(4, 18), {HAT: 'x.x.x.x.x.x.x.x.'}); k.d('con', [b for b in range(4, 18) if b != 14], {CONGA_O: '......x.......xx'})   # geen slap: de klap zit daar al
    k.d('kit', (13,), {DSNARE: 'X..X..X.X..X.XXX', DKICK: 'X..X..X.X..X....'}); k.d('kit', (2, 14), {LCRASH: 'x...............'})
    for b in (6, 8, 10, 14, 16): slag(k, 'trb', b, '8:G3 10:Bb3 12:C4', 106); slag(k, 'trb', b + 1, '0:A3', 104, 5)
    for b in (8, 10, 12, 14, 16): slag(k, 'org', b, '0:%s' % ('Ab4' if b == 12 else 'G4'), 90); slag(k, 'org', b + 1, '0:%s' % ('B4' if b == 12 else 'A4'), 90, 12)
    k.af(18, ['pia', 'bas', 'kit', 'trb', 'klp', 'org', 'con'], 1.4)


# ------------------------------------------------------------------ 4. New Orleans: rumba in de linkerhand, straatparade eronder
@clip('New Orleans', 'wild', 'Rumba in de linkerhand (3+3+2), rollende triolen rechts, eronder de snaredrum en tuba van een straatparade. Licht swingend.')
def neworleans():
    k = K('neworleans', 212, [('lh', 1, 124, 56, 'ds'), ('rh', 1, 118, 80, 'ds'), ('tub', 58, 122, 64, 'ds'), ('tpt', 56, 80, 84, 'ds'), ('trb', 57, 90, 44, 'ds'), ('trm', 127, 116, 64, 'drum'), ('bom', 127, 108, 64, 'drum')], swing=.5)
    H = {'Dm': ('D3', 'F3', 'A3', 'D2', 'A1', 'D5+F5'), 'Gm': ('G3', 'Bb3', 'D4', 'G1', 'D2', 'D5+G5'), 'A': ('A3', 'C#4', 'E4', 'A1', 'E2', 'C#5+G5'), 'Bb': ('Bb3', 'D4', 'F4', 'Bb1', 'F2', 'D5+F5')}
    PR = ['Dm'] * 4 + ['Gm', 'Gm', 'Dm', 'Dm', 'Bb', 'A', 'Dm', 'A'] + ['Dm', 'Dm', 'Gm', 'Gm', 'Bb', 'A', 'Dm', 'Dm']
    for b, c in enumerate(PR):
        a, t, q, r, v, rh = H[c]
        slag(k, 'lh', b, '0:%s 6:%s 12:%s' % (a, t, q), 108)
        if b % 2: slag(k, 'rh', b, ' '.join('%.3f:%s' % (x * 4 / 3, n) for x, n in enumerate([rh] * 2 + [rh.split('+')[0]] + [rh] * 2 + [rh.split('+')[0]])) + ' 8:%s 12:%s' % (rh, rh.split('+')[0]), 98, 3.4)
        elif b >= 2: slag(k, 'rh', b, '4:%s 10:%s' % (rh, rh), 94, 2)
        if b >= 4: slag(k, 'tub', b, '0:%s 6:%s 12:%s' % (r, v, r) if b % 2 == 0 else '0:%s 8:%s 12:%s' % (v, r, v), 112, 5)
    k.d('trm', [b for b in range(2, 20) if b % 2 == 0 and b != 11], {CAIXA: 'X.o.o.X.o.o.X.o.'}); k.d('trm', [b for b in range(2, 20) if b % 2 and b != 11], {CAIXA: 'o.o.X.o.X.o.oooo'})
    k.d('trm', (11,), {CAIXA: 'X.X.X.XXX.XXXXXX'}); k.d('bom', range(4, 20), {DKICK: 'X.....x.....X...'}); k.d('bom', range(4, 20), {TAMB: '....x.......x...'}); k.d('bom', (4, 12), {LCRASH: 'x...............'})
    for b, (x, y) in {13: ('A4', 'F4'), 15: ('Bb4', 'G4'), 17: ('A4', 'E4'), 19: ('A4', 'F4')}.items(): slag(k, 'tpt', b, '2:%s 6:%s' % (x, x), 104, 4); slag(k, 'trb', b, '2:%s 6:%s' % (y, y), 104, 4)
    for b, t in {8: '0:D4 6:Bb3 12:F3', 9: '0:E3 8:G3', 12: '0:D4 6:A3 12:F3', 14: '0:D4 6:Bb3 12:G3', 16: '0:F4 6:D4 12:Bb3', 18: '0:A3 6:F3 12:A3'}.items(): slag(k, 'trb', b, t, 100, 5)
    k.af(20, ['lh', 'tub', 'rh', 'trm', 'trb', 'tpt', 'bom'], 1.4)



# ------------------------------------------------------------------ ronde 2, stap 1: alleen de piano (Jordi: "in eerste instantie het piano ritme want dat is de ruggengraat")
@clip('Pianoritme, studie', 'wild', 'Oefening, niet voor de game: linkerhand van de piano-intro van Dry Bones Burnout, 5+5+2 zestienden per maat (THEORIE.md), D en Es.')
def piano_studie():
    k = K('piano_studie', 130, [('pia', 1, 127, 64, 'ds')], bl=12)
    for b in range(8):
        g, t, v = ('D3', 'F#3', 'A3') if b % 4 < 2 else ('Eb3', 'G3', 'Bb3')          # volgorde van de akkoorden is een aanname
        for x, ln, nt, vel in ((0, 2, g, 124), (2, 1, t, 84), (3, 2, v, 98), (5, 2, g, 118), (7, 1, t, 82), (8, 2, v, 96), (10, 2, g, 112)): k.n('pia', b, x, ln * .97, nt, vel)
    k.af(8, ['pia'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1b: eigen riff, zelfde scheve ritme (5+5+2), gespeeld als salsapiano (THEORIE.md)
@clip('Pianoriff', 'wild', 'Alleen piano: octaven op de zware aanslagen (0 5 10), twee binnennoten ertussen, links hetzelfde een octaaf lager. Om de maat valt tel 1 weg: het akkoord is er dan al.')
def piano_riff():
    k = K('piano_riff', 138, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 112, 54, 'ds')], bl=12)
    C = {'Gm': 'G Bb D', 'Cm': 'C Eb G', 'D': 'D F# A C', 'Eb': 'Eb G Bb'}
    R = [('Gm', 'D4 D4 F4'), ('Gm', '- G4 Eb4'), ('Cm', 'Eb4 Eb4 F#4'), ('D', '- A4 D4'), ('Gm', 'D4 D4 G4'), ('Eb', '- Bb4 G4'), ('Cm', 'G4 Eb4 D4'), ('D', '- F#4 D4')] * 2
    oct_ = lambda n, d: n[:-1] + str(int(n[-1]) + d)
    laatste = None
    def octaaf(b, x, ln, n, v):
        k.n('rh', b, x, ln, n, v); k.n('rh', b, x, ln, oct_(n, 1), v); k.n('lh', b, x, ln, oct_(n, -1), v)
    def binnen(b, x, ln, c, onder, v):
        q = sorted(p(t + str(o)) for t in C[c].split() for o in (4, 5)); q = [m for m in q if p(onder) + 1 < m < p(onder) + 11][:2]
        for m in q: k.n('rh', b, x, ln, m, v); k.n('lh', b, x, ln, m - 12, v - 8)
    for b, (c, rij) in enumerate(R):
        a, m, z = rij.split(); laatste = a if a != '-' else laatste
        if a != '-': octaaf(b, 0, 1.6, a, 122)
        binnen(b, 2, .8, c, laatste, 78); binnen(b, 3, 1.5, c, laatste, 96)
        octaaf(b, 5, 1.6, m, 116); binnen(b, 7, .8, c, m, 78); binnen(b, 8, 1.5, c, m, 94)
        octaaf(b, 10, 3.4 if b % 2 == 0 else 1.6, z, 124); laatste = z          # even maat: klinkt over de maatstreep heen
    octaaf(16, 0, 6, 'G4', 124)
    k.af(17, ['rh', 'lh'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1c: echt montunopatroon (Jordi over 1b: "nog niet genoeg salsa, het stuitert teveel en te snel")
@clip('Pianomontuno', 'wild', 'Alleen piano, 4/4, clave 2-3: maat 1 op 1 2 2& 3& 4&, maat 2 op 1& 2& 3& 4&. Octaaf en binnennoten om en om, noten klinken door tot de volgende.')
def piano_montuno():
    k = K('piano_montuno', 200, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 112, 54, 'ds')])
    k.a.ring = ('rh', 'lh')                                        # niet afknippen: de stiltes tussen de noten gaven het stuiteren
    C = {'Gm': 'G Bb D', 'Cm': 'C Eb G', 'D': 'D F# A C'}
    R = [('Gm', 'D4 D4 Eb4'), ('Cm', 'Eb4 D4'), ('D', 'D4 C4 D4'), ('Gm', 'D4 D4'), ('Gm', 'D4 F4 G4'), ('Cm', 'G4 F#4'), ('D', 'F#4 A4 F#4'), ('D', 'F#4 D4')] * 2
    oct_ = lambda n, d: n[:-1] + str(int(n[-1]) + d)
    ev = []                                                        # (maat, zestiende, octaafnoot of None, akkoord, ligging)
    for b, (c, rij) in enumerate(R):
        q = rij.split()
        if b % 2 == 0: ev += [(b, 0, q[0], c, q[0]), (b, 4, None, c, q[0]), (b, 6, q[1], c, q[1]), (b, 10, None, c, q[1]), (b, 14, q[2], c, q[2])]
        else: ev += [(b, 2, None, c, R[b - 1][1].split()[2]), (b, 6, q[0], c, q[0]), (b, 10, None, c, q[0]), (b, 14, q[1], c, q[1])]
    ev.append((16, 0, 'G4', 'Gm', 'G4'))
    for i, (b, x, n, c, lig) in enumerate(ev):
        ln = 12 if i + 1 == len(ev) else ((ev[i + 1][0] - b) * 16 + ev[i + 1][1] - x) * .97
        v = 118 if x in (0, 14) else 106                            # zware accenten op 1 en op de "en" van 4
        if n: k.n('rh', b, x, ln, n, v); k.n('rh', b, x, ln, oct_(n, 1), v); k.n('lh', b, x, ln, oct_(n, -1), v)
        else:
            q = [m for m in sorted(p(t + str(o)) for t in C[c].split() for o in (4, 5)) if p(lig) + 1 < m < p(lig) + 11][:2]
            for m in q: k.n('rh', b, x, ln, m, 96); k.n('lh', b, x, ln, m - 12, 90)
    k.af(17, ['rh', 'lh'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1d: ritme en bouw van de montuno in Aguanile (blad van Jordi, zie THEORIE.md), eigen akkoorden en noten
@clip('Pianomontuno 2', 'wild', 'Alleen piano: een lage lijn die in kleine stapjes loopt, met af en toe een tweeklank erboven. Twee maten per akkoord.')
def piano_montuno2():
    k = K('piano_montuno2', 200, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 104, 54, 'ds')])
    k.a.ring = ('rh', 'lh')
    # per akkoord: tweeklank | lijn maat 1 (tel 1, 2&, 3&, 4&) | lijn maat 2 (2&, 3, 4)
    R = [('Bb4+D5', 'G4 F#4 F4 E4', 'G4 F4 D4'), ('Bb4+Eb5', 'Eb4 D4 Eb4 G4', 'G4 G4 B4'), ('Eb5+G5', 'C5 B4 Bb4 A4', 'C5 Bb4 G4'), ('A4+C5', 'F#4 G4 F#4 D4', 'D4 E4 F#4')] * 2
    def lijn(b, x, ln, n, v): k.n('rh', b, x, ln * .97, n, v); k.n('lh', b, x, ln * .97, p(n) - 12, v)
    for i, (twee, een, tw) in enumerate(R):
        b = i * 2; e = een.split(); t = tw.split()
        lijn(b, 0, 4, e[0], 118); lijn(b, 6, 4, e[1], 104); lijn(b, 10, 2.6, e[2], 100); lijn(b, 14, 4, e[3], 116)          # 4& blijft over de maatstreep liggen
        lijn(b + 1, 6, 2, t[0], 104); lijn(b + 1, 8, 4, t[1], 110); lijn(b + 1, 12, 4, t[2], 106)
        for z in twee.split('+'): k.n('rh', b, 4, 1.9, z, 100); k.n('rh', b + 1, 2, 2.6, z, 108)
    lijn(16, 0, 10, 'G4', 120); k.n('rh', 16, 0, 9.7, 'Bb4', 104); k.n('rh', 16, 0, 9.7, 'D5', 104)
    k.af(17, ['rh', 'lh'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1e (Jordi over 1d: "ik mis er iets in, het mag meer battle theme, iets vrolijker, opzwepender")
@clip('Pianomontuno 3', 'wild', 'Alleen piano, 220: korte aanloop, dan klimt elke maat een akkoord omhoog (Gm Bb C D Eb F) tot G-majeur; tweede keer voller.')
def piano_montuno3():
    k = K('piano_montuno3', 220, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 108, 54, 'ds')])
    k.a.ring = ('rh', 'lh')
    def lijn(b, x, ln, n, v): k.n('rh', b, x, ln * .97, n, v); k.n('lh', b, x, ln * .97, p(n) - 12, v - 4)
    def greep(b, x, ln, t, v):
        for z in t.split('+'): k.n('rh', b, x, ln * .97, z, v)
    # aanloop: gebroken akkoord omhoog, twee klappen, opstapje
    for i, n in enumerate('G3 Bb3 D4 G4 Bb4 D5 G5 Bb5'.split()): k.n('rh', 0, i, .97, n, 92 + 4 * i)
    greep(0, 8, 4, 'C5+E5+G5', 122); k.n('lh', 0, 8, 3.8, 'C4', 118); greep(0, 14, 8, 'D5+F#5+A5', 126); k.n('lh', 0, 14, 7.7, 'D4', 122)
    for i, n in enumerate('D4 E4 F4 F#4'.split()): lijn(1, 8 + 2 * i, 2, n, 100 + 6 * i)
    # klim: (lijn maat 1 op 0 3 5 7, greep op 2) (greep op 1, lijn maat 2 op 3 4 6)
    A = [('G4 G4 A4 Bb4', 'Bb4+D5', 'G4'), ('C5 C5 C#5 D5', 'E5+G5', 'C5'), ('Eb5 Eb5 E5 F5', 'G5+Bb5', 'Eb5')]
    B = [('D5+F5', 'Bb4 Bb4 B4', 'Bb4'), ('F#5+A5', 'D5 D5 D5', 'D5'), ('A5+C6', 'F5 F5 F#5', 'F5')]
    for ronde in (0, 1):
        for i in range(3):
            b = 2 + ronde * 8 + i * 2; e = A[i][0].split(); t = B[i][1].split(); vol = ronde * 4
            lijn(b, 0, 4, e[0], 118 + vol); lijn(b, 6, 4, e[1], 104 + vol); lijn(b, 10, 3, e[2], 106 + vol); lijn(b, 14, 4, e[3], 120 + vol)
            lijn(b + 1, 6, 2, t[0], 104 + vol); lijn(b + 1, 8, 4, t[1], 112 + vol); lijn(b + 1, 12, 4, t[2], 112 + vol)
            greep(b, 4, 2, A[i][1], 112 + vol); greep(b + 1, 2, 3, B[i][0], 118 + vol)
            if ronde: greep(b, 12, 2, A[i][1], 100); greep(b + 1, 10, 2, B[i][0], 104)          # tweede keer: extra grepen op de open plekken
        b = 8 + ronde * 8                                          # top: G-majeur, dan naar beneden en met een opstapje terug
        lijn(b, 0, 4, 'G5', 124); greep(b, 4, 2, 'B5+D6', 122)
        for x, n in zip((6, 8, 10, 12, 14), 'D6 B5 G5 F5 D5'.split()): lijn(b, x, 2, n, 114)
        if ronde == 0:
            greep(b + 1, 2, 3, 'B4+D5+F5', 122); k.n('lh', b + 1, 2, 2.9, 'G3', 116); greep(b + 1, 6, 2, 'B4+D5+F5', 118); k.n('lh', b + 1, 6, 1.9, 'G3', 112)
            for i, n in enumerate('D4 E4 F4 F#4'.split()): lijn(b + 1, 8 + 2 * i, 2, n, 104 + 6 * i)
        else:
            for x, ln in ((2, 3), (6, 3), (12, 12)): greep(b + 1, x, ln, 'B4+D5+G5', 126); k.n('lh', b + 1, x, ln * .97, 'G3', 122)
    k.af(19, ['rh', 'lh'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1f = 1e een kwart lager en dunner (Jordi: "de piano klinkt dof, verder wel een goed idee, al wordt die soms iets te hoog en iets too much")
@clip('Pianomontuno 4', 'wild', 'Alleen piano, 220: korte aanloop, dan klimt elke maat een akkoord omhoog (Dm F G A Bes C) tot D-majeur.')
def piano_montuno4():
    k = K('piano_montuno4', 220, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 108, 54, 'ds')])
    k.a.ring = ('rh', 'lh')
    T = -5                                                         # genoteerd in G, klinkt in D
    def lijn(b, x, ln, n, v): k.n('rh', b, x, ln * .97, p(n) + T, v); k.n('lh', b, x, ln * .97, p(n) - 12 + T, v - 4)
    def greep(b, x, ln, t, v):
        for z in t.split('+'): k.n('rh', b, x, ln * .97, p(z) + T, v)
    # aanloop: gebroken akkoord omhoog, twee klappen, opstapje
    for i, n in enumerate('G3 Bb3 D4 G4 Bb4 D5 G5 Bb5'.split()): k.n('rh', 0, i, .97, p(n) + T, 92 + 4 * i)
    greep(0, 8, 4, 'C5+E5+G5', 122); k.n('lh', 0, 8, 3.8, p('C4') + T, 118); greep(0, 14, 8, 'D5+F#5+A5', 126); k.n('lh', 0, 14, 7.7, p('D4') + T, 122)
    for i, n in enumerate('D4 E4 F4 F#4'.split()): lijn(1, 8 + 2 * i, 2, n, 100 + 6 * i)
    # klim: (lijn maat 1 op 0 3 5 7, greep op 2) (greep op 1, lijn maat 2 op 3 4 6)
    A = [('G4 G4 A4 Bb4', 'Bb4+D5', 'G4'), ('C5 C5 C#5 D5', 'E5+G5', 'C5'), ('Eb5 Eb5 E5 F5', 'G5+Bb5', 'Eb5')]
    B = [('D5+F5', 'Bb4 Bb4 B4', 'Bb4'), ('F#5+A5', 'D5 D5 D5', 'D5'), ('A5+C6', 'F5 F5 F#5', 'F5')]
    for ronde in (0, 1):
        for i in range(3):
            b = 2 + ronde * 8 + i * 2; e = A[i][0].split(); t = B[i][1].split(); vol = 0
            lijn(b, 0, 4, e[0], 118 + vol); lijn(b, 6, 4, e[1], 104 + vol); lijn(b, 10, 3, e[2], 106 + vol); lijn(b, 14, 4, e[3], 120 + vol)
            lijn(b + 1, 6, 2, t[0], 104 + vol); lijn(b + 1, 8, 4, t[1], 112 + vol); lijn(b + 1, 12, 4, t[2], 112 + vol)
            greep(b, 4, 2, A[i][1], 112 + vol); greep(b + 1, 2, 3, B[i][0], 118 + vol)
        b = 8 + ronde * 8                                          # top: G-majeur, dan naar beneden en met een opstapje terug
        lijn(b, 0, 4, 'G5', 124); greep(b, 4, 2, 'B5+D6', 122)
        for x, n in zip((6, 10, 14), 'B5 G5 D5'.split()): lijn(b, x, 4 if x < 14 else 2, n, 114)
        if ronde == 0:
            greep(b + 1, 2, 3, 'B4+D5+F5', 122); k.n('lh', b + 1, 2, 2.9, p('G3') + T, 116); greep(b + 1, 6, 2, 'B4+D5+F5', 118); k.n('lh', b + 1, 6, 1.9, p('G3') + T, 112)
            for i, n in enumerate('D4 E4 F4 F#4'.split()): lijn(b + 1, 8 + 2 * i, 2, n, 104 + 6 * i)
        else:
            for x, ln in ((2, 3), (6, 3), (12, 12)): greep(b + 1, x, ln, 'B4+D5+G5', 126); k.n('lh', b + 1, x, ln * .97, p('G3') + T, 122)
    k.af(19, ['rh', 'lh'], 1.2)



# ------------------------------------------------------------------ ronde 2, stap 1g = 1f met liggende hand (Jordi: "ik twijfel of maat 3 en 4 niet te hoog worden"); bovenste noot A A B C# D E F#
@clip('Pianomontuno 5', 'wild', 'Alleen piano, 220: zelfde akkoorden en ritme als 4, maar de hand blijft liggen; de bovenste noot klimt in kleine stapjes.')
def piano_montuno5():
    k = K('piano_montuno5', 220, [('rh', 1, 122, 72, 'ds'), ('lh', 1, 108, 54, 'ds')])
    k.a.ring = ('rh', 'lh')
    def lijn(b, x, ln, n, v): k.n('rh', b, x, ln * .97, n, v); k.n('lh', b, x, ln * .97, p(n) - 12, v - 4)
    def greep(b, x, ln, t, v, laag=None):
        for z in t.split('+'): k.n('rh', b, x, ln * .97, z, v)
        if laag: k.n('lh', b, x, ln * .97, laag, v - 4)
    for i, n in enumerate('D3 F3 A3 D4 F4 A4 D5 F5'.split()): k.n('rh', 0, i, .97, n, 92 + 4 * i)
    greep(0, 8, 4, 'G4+B4+D5', 122, 'G3'); greep(0, 14, 8, 'A4+C#5+E5', 126, 'A3')
    for i, n in enumerate('A3 B3 C4 C#4'.split()): lijn(1, 8 + 2 * i, 2, n, 100 + 6 * i)
    # (lijn op 0 3 5 7, greep op 2) (greep op 1, lijn op 3 4 6): Dm F | G A | Bb C
    A = [('D4 D4 C#4 C4', 'F4+A4'), ('D4 D4 D#4 E4', 'G4+B4'), ('F4 F4 F#4 G4', 'Bb4+D5')]
    B = [('F4+A4', 'C4 C4 C#4'), ('A4+C#5', 'E4 E4 E4'), ('C5+E5', 'G4 G4 G#4')]
    for ronde in (0, 1):
        for i in range(3):
            b = 2 + ronde * 8 + i * 2; e = A[i][0].split(); t = B[i][1].split()
            lijn(b, 0, 4, e[0], 118); lijn(b, 6, 4, e[1], 104); lijn(b, 10, 3, e[2], 106); lijn(b, 14, 4, e[3], 120)
            lijn(b + 1, 6, 2, t[0], 104); lijn(b + 1, 8, 4, t[1], 112); lijn(b + 1, 12, 4, t[2], 112)
            greep(b, 4, 2, A[i][1], 112); greep(b + 1, 2, 3, B[i][0], 118)
        b = 8 + ronde * 8
        lijn(b, 0, 4, 'A4', 124); greep(b, 4, 2, 'D5+F#5', 122); lijn(b, 6, 4, 'F#5', 114); lijn(b, 10, 4, 'D5', 114); lijn(b, 14, 2, 'A4', 114)
        if ronde == 0:
            greep(b + 1, 2, 3, 'F#4+A4+C5', 122, 'D3'); greep(b + 1, 6, 2, 'F#4+A4+C5', 118, 'D3')
            for i, n in enumerate('A3 B3 C4 C#4'.split()): lijn(b + 1, 8 + 2 * i, 2, n, 104 + 6 * i)
        else:
            for x, ln in ((2, 3), (6, 3), (12, 12)): greep(b + 1, x, ln, 'F#4+A4+D5', 126, 'D3')
    k.af(19, ['rh', 'lh'], 1.2)


if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for n in sys.argv[1:] or CLIPS: CLIPS[n][0]()
