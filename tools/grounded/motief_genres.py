#!/usr/bin/env python3
"""Fully Ungrounded: het motief van Mamallpa (B E G B: drie korte noten omhoog en een lange) in twintig genres.
Jordi (24 dec): "Ga eens in allerlei genres en ritmes en instrumenten het Mamallpa motief maken. Wil onderzoeken wat ik er wel en
niet mee kan". Onderzoek, geen nummers: elk proefje duurt 10-22 s en staat niet in de ROM. Per proefje staat in INFO wat er met het
motief gebeurt. De MIDI's gaan naar docs/concept/muziek/motief/midi/; opnemen = motief_opnemen.py.
Gebruik: python3.11 tools/grounded/motief_genres.py [naam ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_themes
from fu_themes import Arr, p, S, BAR
UIT = 'docs/concept/muziek/motief/midi/'
(KICK, SNARE, CLAP, BOMBO, ARO, CAJ_B, CAJ_S, BONGO_H, BONGO_L, CONGA_S, CONGA_O, TUMBA, GUIRO_L, GUIRO_S, SHAKER, CLAVES, COWBELL,
 CRASH, CAIXA, HH_C, HH_O, SUR_L, SUR_H, TAMB, AGO_H, AGO_L, APITO, RKICK, RSNARE, SBOM, RIM, TUM, PA, TAK, PA2, HAT, HAT_O, TIM_H,
 TIM_L, OUD) = range(36, 76)
VEL = {'X': 118, 'x': 98, 'o': 74, '.': 0}
CLIPS, DUUR = {}, {}


class K:
    """Een proefje: maten van `bl` zestienden (16 = 4/4, 12 = 3/4, 24 = 12/8, 14 = 7/8), optioneel met swing."""

    def __init__(self, naam, bpm, sporen, bl=16, swing=0.0):
        self.a, self.bl, self.sw, self.naam, self.bpm = Arr('motief_' + naam, bpm, sporen), bl, swing, naam, bpm

    def pos(self, b, x):
        if self.sw and x % 4 >= 2:                              # offbeat-achtste later
            x += self.sw
        return b * self.bl + x

    def n(self, part, b, x, ln, note, vel):
        s = self.pos(b, x)
        self.a.n(part, 0, s, max(0.3, ln), p(note) if isinstance(note, str) else note, vel)

    def m(self, part, b, text, vel=96, leg=0.92, tr=0, acc=6):
        """'B4:2 E5+G5:4 r:2': noten achter elkaar vanaf maat b; + stapelt."""
        x = 0.0
        for i, tok in enumerate(text.split()):
            nm, d = tok.split(':'); d = float(d)
            if nm != 'r':
                bb, xx = b + int(x // self.bl), x % self.bl
                for nt in nm.split('+'):
                    self.n(part, bb, xx, d * leg, p(nt) + tr, vel + (acc if xx % 4 == 0 else 0) + (0, -3, 2, -2)[i % 4])
            x += d
        assert abs(x / self.bl - round(x / self.bl)) < 1e-6, (self.naam, part, b, x, text)

    def d(self, part, maten, pat, v=0, ln=0.8):
        """pat = {klank: 'X..x'} over een maat."""
        for b in maten:
            for nt, s in pat.items():
                if self.a.kind[part] == 'psg': nt = 88             # hihat als PSG-ruis: kost geen stem
                s = s.replace(' ', '')
                assert len(s) == self.bl, (self.naam, nt, len(s))
                for x, c in enumerate(s):
                    if VEL[c]:
                        self.n(part, b, x, ln if nt not in (SUR_L, SUR_H, SBOM, CRASH, TUM) else ln * 3, nt, VEL[c] + v)

    def af(self, maten, orde, uitklank=1.6):
        eind = maten * self.bl
        end = -(-(eind + 24) // 16)
        DUUR[self.naam] = eind * S / 48 * 60 / self.bpm + uitklank
        self.a.strict = True
        fu_themes.MID = UIT
        self.a.build(0, end, orde)


def clip(titel, groep, uitleg):
    def deco(f):
        CLIPS[f.__name__.lstrip('_')] = (f, titel, groep, uitleg)
        return f
    return deco


LA, WE, PK = 'Latijns-Amerika', 'Andere stijlen', 'Plekken en momenten'


# ---------------------------------------------------------------------------------------------------------------- Latijns-Amerika
@clip('Cumbia', LA, 'Zelfde noten, zelfde ritme. De lange noot is ingekort, zodat er een dansmelodie uit rolt. Accordeon, met trombone in de herhaling.')
def cumbia():
    k = K('cumbia', 96, [('acc', 21, 104, 70, 'ds'), ('trb', 57, 78, 46, 'ds'), ('chd', 22, 44, 90, 'ds'), ('bass', 33, 112, 64, 'ds'),
                         ('gui', 127, 70, 84, 'drum'), ('con', 127, 88, 50, 'drum'), ('bel', 127, 60, 64, 'drum')])
    A = ['B4:2 E5:2 G5:2 B5:4 B5:2 A5:2 G5:2', 'A5:2 G5:2 F#5:2 D5:4 r:6', 'B4:2 E5:2 G5:2 B5:4 D6:2 B5:2 G5:2', 'A5:2 F#5:2 D#5:2 F#5:4 r:6',
         'B4:2 E5:2 G5:2 B5:4 B5:2 A5:2 G5:2', 'A5:2 G5:2 F#5:2 A5:4 r:6', 'G5:2 E5:2 G5:2 C6:2 B5:2 A5:2 F#5:2 D#5:2', 'E5:10 r:6']
    T = [None, 'r:10 F#3:2 A3:2 D4:2', None, 'r:10 F#3:2 A3:2 B3:2', 'G3:4 r:2 B3:6 r:4', 'F#3:4 r:2 D4:4 A3:2 F#3:2 D3:2', 'E3:4 G3:4 A3:4 B3:4', 'E3:6 r:10']
    CH = ['E3+G3+B3', 'F#3+A3+D4', 'E3+G3+B3', 'F#3+A3+D#4', 'E3+G3+B3', 'F#3+A3+D4', 'G3+C4+E4', 'E3+G3+B3']
    BS = [('E2', 'B1'), ('D2', 'A1'), ('E2', 'B1'), ('B1', 'F#2'), ('E2', 'B1'), ('D2', 'A1'), ('C2', 'B1'), ('E2', 'B1')]
    for b in range(8):
        k.m('acc', b, A[b], 100, .85)
        if T[b]: k.m('trb', b, T[b], 92, .85)
        k.m('chd', b, ' '.join('r:2 %s:2' % CH[b] for _ in range(4)), 84, .6)
        k.m('bass', b, '%s:7 r:1 %s:4 %s:4' % (BS[b][0], BS[b][1], BS[b][1]), 104, .85)
    k.d('gui', range(8), {GUIRO_L: 'x...x...x...x...', GUIRO_S: '..oo..oo..oo..oo'})
    k.d('con', range(8), {TUMBA: 'x...............', CONGA_S: '....x...o...x...', CONGA_O: '......x.......xx'})
    k.d('bel', range(8), {COWBELL: '....x.......x...'})
    k.af(8, ['acc', 'bass', 'trb', 'con', 'gui', 'chd', 'bel'])


@clip('Samba', LA, 'In majeur (D G B D) en verschoven tegen de tel. Eerst de trommels, dan koor en trombone samen.')
def samba():
    k = K('samba', 104, [('kor', 52, 104, 74, 'ds'), ('trb', 57, 88, 50, 'ds'), ('cav', 27, 116, 92, 'ds'), ('bass', 33, 96, 64, 'ds'),
                         ('sur', 127, 127, 64, 'drum'), ('tam', 127, 92, 84, 'drum'), ('cax', 127, 74, 70, 'drum'), ('ago', 127, 84, 44, 'drum')])
    M = ['D4:3 G4:3 B4:2 D5:6 r:2', 'D5:3 B4:3 G#4:2 B4:6 r:2', 'E4:3 A4:3 C5:2 E5:6 r:2', 'E5:3 D5:3 C5:2 A4:6 r:2',
         'D4:3 G4:3 B4:2 D5:6 r:2', 'D5:3 E5:3 D5:2 B4:6 r:2', 'C5:3 E5:3 D5:2 C5:3 A4:3 F#4:2', 'G4:10 r:6']
    CH = ['G4+B4', 'G#4+B4', 'A4+C5', 'F#4+C5', 'G4+B4', 'G#4+D5', 'A4+C5', 'G4+B4']
    BS = ['G2 D2', 'E2 B1', 'A1 E2', 'D2 A1', 'G2 D2', 'E2 B1', 'A1 D2', 'G2 G1']
    for b in range(8):
        k.m('kor', b + 2, M[b], 98, .95)
        k.m('trb', b + 2, M[b], 84, .85, -12 if b in (1, 3, 5) else 0)
        k.m('cav', b + 2, 'r:1 {0}:2 {0}:1 r:2 {0}:1 {0}:1 r:1 {0}:2 {0}:1 r:1 {0}:1 {0}:2'.format(CH[b].split('+')[1]), 96, .5)
        r, q = BS[b].split()
        k.m('bass', b + 2, '%s:3 %s:1 %s:4 %s:3 %s:1 %s:4' % (r, q, q, r, q, q), 100, .8)
    k.d('sur', range(10), {SUR_H: 'o.......o.......', SUR_L: '....X.......X..o'})
    k.d('tam', range(10), {TAMB: 'x.x.xx.x.x.xx.x.'})
    k.d('cax', range(2), {CAIXA: 'xooxooxoxooxooxo'}, -8); k.d('cax', range(2, 10), {CAIXA: '.oox..x..oox..x.'}, -8)
    k.d('ago', [1], {AGO_H: 'x.x...x...x.x...', AGO_L: '....x..x......x.'}); k.d('ago', range(2, 10), {AGO_H: '.......x..x.....', AGO_L: '.............x..'})
    k.af(10, ['kor', 'sur', 'trb', 'bass', 'tam', 'cav', 'cax', 'ago'])


@clip('Bossa nova', LA, 'Twee keer exact dezelfde vier noten op een ander akkoord: de melodie blijft staan, het gevoel verschuift. De derde keer schuift een noot mee met het akkoord.')
def bossa():
    k = K('bossa', 122, [('vib', 11, 84, 76, 'ds'), ('solo', 28, 104, 54, 'ds'), ('gtr', 22, 66, 40, 'ds'), ('bass', 33, 104, 64, 'ds'),
                         ('rim', 127, 104, 76, 'drum'), ('shk', 127, 84, 88, 'drum')])
    M = ['r:2 B4:2 E5:2 G5:4 B5:6', 'A5:4 F#5:2 D5:6 r:4', 'r:2 B4:2 E5:2 G5:4 B5:6', 'A5:4 F#5:2 E5:6 r:4',
         'r:2 B4:2 D5:2 G5:4 B5:6', 'B5:4 G#5:2 E5:6 r:4', 'r:2 A4:2 C5:2 E5:4 F#5:6', 'D5:14 r:2']
    CH = ['E3+G3+B3', 'F#3+A3+D4', 'G3+C4+E4', 'F#3+C4+E4', 'F#3+B3+D4', 'G#3+D4+E4', ('G3+C4+E4', 'F#3+C4+E4'), 'F#3+B3+D4']
    BS = ['C2 G1', 'B1 F#2', 'A1 E2', 'D2 A1', 'G1 D2', 'E2 B1', 'A1 D2', 'G1 D2']
    for b in range(8):
        c = CH[b] if isinstance(CH[b], tuple) else (CH[b], CH[b])
        k.m('gtr', b, ('{0}:3 r:3 {0}:3 r:3 {1}:3 r:1' if b % 2 == 0 else 'r:4 {0}:4 r:2 {1}:4 r:2').format(*c), 82, .9)
        r, q = BS[b].split()
        k.m('bass', b, '%s:6 %s:2 %s:6 r:2' % (r, q, q), 98, .85)
        k.m('solo' if b < 4 else 'vib', b, M[b], 92, .95)
        if b < 4: k.m('vib', b, ['r:16', 'r:10 A5:2 F#5:4', 'r:16', 'r:10 B4:2 E5:4'][b], 74)
        else: k.m('solo', b, ['D4:10 G4:6', 'G#4:12 r:4', 'C4:10 A4:6', 'B4:14 r:2'][b - 4], 64)
    k.d('rim', range(8), {RIM: '................'})
    for b in range(8): k.d('rim', [b], {RIM: 'x.....x.....x...' if b % 2 == 0 else '....x.....x.....', CAJ_B: 'x.....o.x.....o.'}, -14)
    k.d('shk', range(8), {SHAKER: 'x.o.x.o.x.o.x.o.'})
    k.af(8, ['solo', 'vib', 'bass', 'gtr', 'rim', 'shk'])


@clip('Tango', LA, 'De drie korte noten twee keer zo snel, als een sleep naar de lange noot. Bandoneon tegen felle strijkers.')
def tango():
    k = K('tango', 112, [('ban', 21, 100, 74, 'ds'), ('str', 49, 104, 44, 'ds'), ('pno', 0, 46, 88, 'ds'), ('bass', 33, 116, 64, 'ds'),
                         ('piz', 45, 100, 56, 'ds')])
    B = ['r:1 B4:1 E5:1 G5:1 B5:6 A#5:1 B5:1 C6:2 B5:2', 'G5:3 F#5:1 E5:4 r:8', 'r:1 C5:1 E5:1 A5:1 C6:6 B5:1 C6:1 B5:2 A5:2', 'F#5:3 G5:1 F#5:4 r:8',
         'r:1 B4:1 E5:1 G5:1 B5:6 A#5:1 B5:1 D6:2 B5:2', 'C6:3 B5:1 A5:4 G5:4 E5:4', 'F#5:2 G5:2 F#5:2 E5:2 D#5:2 F#5:2 A5:2 B5:2', 'E5:4 r:12']
    V = [None, 'r:8 B4:1 E5:1 G5:1 F#5:1 E5:2 D5:2', None, 'r:8 B4:1 D#5:1 F#5:1 A5:1 G5:2 F#5:2',
         'B3:4 r:4 G4:4 E4:4', 'E4:4 r:4 C4:4 E4:4', 'A4:1 r:1 A4:1 r:1 A4:1 r:1 G4:1 r:1 F#4:1 r:1 A4:1 r:1 B4:1 r:1 D#5:1 r:1', 'r:8 D#5:2 r:2 E5:2 r:2']
    CH = ['E3+G3+B3', 'E3+G3+B3', 'E3+A3+C4', 'F#3+A3+D#4', 'E3+G3+B3', 'E3+G3+C4', 'F#3+A3+D#4', None]
    BS = ['E2 B1 E2 B1', 'E2 D2 C2 B1', 'A1 E2 A1 E2', 'B1 F#2 B1 A1', 'E2 B1 E2 B1', 'C2 G1 C2 E2', 'B1 B1 F#2 B1', None]
    for b in range(8):
        k.m('ban', b, B[b], 100, .85)
        if V[b]: k.m('str', b, V[b], 100, .8)
        if CH[b]:
            k.m('pno', b, ' '.join(['%s:4' % CH[b]] * 4), 92, .3, acc=0)
            k.m('bass', b, ' '.join('%s:4' % x for x in BS[b].split()), 108, .45)
            k.m('piz', b, ' '.join('%s:4' % (x if (b, i) != (4, 3) else 'r') for i, x in enumerate(BS[b].split())), 96, .45, 12)
    k.m('pno', 7, 'r:8 F#3+A3+D#4:4 E3+G3+B3:4', 104, .3)
    k.m('bass', 7, 'E2:4 r:4 B1:4 E2:4', 114, .45)
    k.af(8, ['ban', 'str', 'bass', 'pno', 'piz'], 1.2)


@clip('Bachata', LA, 'Het motief als doorlopende gitaarloop: omhoog en meteen weer terug. Twee gitaren, bongó en güira.')
def bachata():
    k = K('bachata', 126, [('req', 25, 127, 74, 'ds'), ('gtr', 22, 48, 42, 'ds'), ('str', 48, 30, 60, 'ds'), ('bass', 33, 92, 64, 'ds'),
                           ('bon', 127, 96, 56, 'drum'), ('gui', 127, 58, 88, 'drum')])
    M = ['B4:2 E5:2 G5:2 B5:4 A5:2 G5:2 A5:2', 'G5:2 E5:2 C5:2 E5:4 r:2 G5:2 A5:2', 'B5:2 G5:2 B5:2 D6:4 C6:2 B5:2 G5:2', 'A5:2 F#5:2 D5:2 A5:6 r:4',
         'B4:2 E5:2 G5:2 B5:4 A5:2 G5:2 A5:2', 'G5:2 E5:2 G5:2 C6:4 B5:2 A5:2 G5:2', 'A5:2 B5:2 A5:2 F#5:2 D#5:2 F#5:2 A5:2 F#5:2', 'E5:12 r:4']
    AR = ['E3 B3 E4 G4', 'C3 G3 C4 E4', 'G3 B3 D4 G4', 'D3 A3 D4 F#4', 'E3 B3 E4 G4', 'C3 G3 C4 E4', 'B2 A3 D#4 F#4', 'E3 B3 E4 G4']
    BS = ['E2 B1 E2', 'C2 G1 C2', 'G1 D2 G1', 'D2 A1 D2', 'E2 B1 E2', 'C2 G1 C2', 'B1 F#1 B1', 'E2 B1 E2']
    for b in range(8):
        k.m('req', b, M[b], 112, .95)
        x = AR[b].split()
        k.m('gtr', b, ' '.join('%s:2' % x[i] for i in (0, 1, 2, 3, 2, 1, 2, 1)), 84, 1.0)
        r, q, s = BS[b].split()
        k.m('bass', b, '%s:6 r:2 %s:4 %s:4' % (r, q, s), 104, .85)
        if b >= 4: k.m('str', b, ['B4:16', 'C5:16', 'A4:16', 'G4:12 r:4'][b - 4], 80)
    k.d('bon', range(8), {BONGO_H: 'x.o.x.o.x.o.....', BONGO_L: '............X.x.'})
    k.d('gui', range(8), {GUIRO_S: 'x.oox.oox.oox.oo'})
    k.af(8, ['req', 'bass', 'bon', 'gtr', 'str', 'gui'])


@clip('Festejo (Peru)', LA, 'In twaalven. De drie korte noten vullen precies een tel, dus het motief ligt hier vanzelf goed. Cajón en gitaar, het koor antwoordt.')
def festejo():
    k = K('festejo', 171, [('gtr', 28, 110, 54, 'ds'), ('mar', 12, 84, 78, 'ds'), ('kor', 52, 78, 64, 'ds'), ('bass', 33, 112, 64, 'ds'),
                           ('caj', 127, 116, 64, 'drum'), ('bel', 127, 64, 84, 'drum'), ('clp', 127, 58, 44, 'drum')], bl=24)
    M = ['B4:2 E5:2 G5:2 B5:6 r:2 A5:2 G5:2 A5:4 G5:2', 'E5:2 D5:2 B4:2 E5:6 r:12', 'C5:2 E5:2 A5:2 C6:6 r:2 B5:2 A5:2 B5:4 A5:2', 'G5:2 F#5:2 E5:2 B4:6 r:12',
         'B4:2 E5:2 G5:2 B5:6 r:2 A5:2 G5:2 A5:4 G5:2', 'G5:2 E5:2 G5:2 C6:6 r:12', 'B5:2 A5:2 F#5:2 D#5:2 F#5:2 A5:2 B5:4 A5:2 F#5:4 D#5:2', 'E5:6 r:18']
    KO = {1: 'r:12 B4+G4:2 E4+G4:2 G4+B4:2 B4+E5:6', 3: 'r:12 B4+G4:2 E4+G4:2 G4+B4:2 B4+E5:6', 5: 'r:12 G4+C5:2 E4+G4:2 G4+C5:2 C5+E5:6'}
    BS = ['E2:6 r:4 E2:2 G2:6 B2:6', 'E2:6 r:4 E2:2 D2:6 B1:6', 'A1:6 r:4 A1:2 C2:6 E2:6', 'E2:6 r:4 E2:2 D2:6 B1:6',
          'E2:6 r:4 E2:2 G2:6 B2:6', 'C2:6 r:4 C2:2 G1:6 C2:6', 'B1:6 r:4 B1:2 D#2:6 F#2:6', 'E2:6 r:18']
    for b in range(8):
        k.m('gtr', b, M[b], 104, .9)
        if b in (0, 2, 4, 6): k.m('mar', b, M[b], 88, .8, -12)
        if b in KO: k.m('kor', b, KO[b], 100, .9)
        k.m('bass', b, BS[b], 104, .75)
    k.d('caj', range(7), {CAJ_B: 'X.........x.X.........o.', CAJ_S: '......x.o.......X...x...'})
    k.d('caj', [7], {CAJ_B: 'X.......................', CAJ_S: '......x.X...............'})
    k.d('bel', range(7), {COWBELL: 'x.....o.....x.....o.....'})
    k.d('clp', range(7), {CLAP: '......x...........x.....'})
    k.af(8, ['gtr', 'caj', 'bass', 'kor', 'mar', 'clp', 'bel'])


@clip('Joropo (Venezuela)', LA, 'Snel en in drieën. Het motief schuift mee met elk akkoord, zoals een harp dat doet.')
def joropo():
    k = K('joropo', 208, [('arp', 25, 127, 78, 'ds'), ('nyl', 28, 48, 48, 'ds'), ('acc', 21, 86, 64, 'ds'), ('cua', 23, 76, 88, 'ds'),
                          ('bass', 33, 112, 64, 'ds'), ('mrc', 127, 88, 84, 'drum'), ('caj', 127, 80, 54, 'drum')], bl=12)
    M = ['B4:2 E5:2 G5:2 B5:4 G5:2', 'C6:4 B5:2 A5:4 E5:2', 'D#5:2 F#5:2 A5:2 C6:4 A5:2', 'B5:4 A5:2 F#5:4 D#5:2',
         'B4:2 E5:2 G5:2 B5:4 G5:2', 'C6:4 B5:2 A5:4 C6:2', 'B5:2 A5:2 G5:2 F#5:2 A5:2 D#5:2', 'E5:8 r:4']
    N = ['D4:2 G4:2 B4:2 D5:4 B4:2', 'C5:4 A4:2 F#4:4 D4:2', 'D4:2 F#4:2 A4:2 C5:4 A4:2', 'B4:4 A4:2 G4:4 r:2']
    RT = ['E', 'A', 'B', 'B', 'E', 'A', 'B', 'E', 'G', 'D', 'D', 'G', 'E', 'A', 'B', 'E']
    LO = {'E': 'E2 B1', 'A': 'A1 E2', 'B': 'B1 F#2', 'G': 'G1 D2', 'D': 'D2 A1'}
    for b in range(16):
        if b < 8: k.m('arp', b, M[b], 112, .95)
        elif b < 12: k.m('acc', b, N[b - 8], 98, .85)
        else: k.m('arp', b, M[b - 8], 112, .95)
        if b in (0, 1, 2, 3, 12, 13, 14, 15): k.m('nyl', b, M[b % 8 if b < 4 else b - 8], 84, .9, -12)
        elif b >= 8: k.m('nyl', b, ['G3:2 B3:2 D4:2 G4:2 D4:2 B3:2', 'F#3:2 A3:2 D4:2 F#4:2 D4:2 A3:2'][RT[b] == 'D'], 84)
        r, q = LO[RT[b]].split()
        k.m('bass', b, '%s:4 r:4 %s:4' % (r, q), 108, .8)
        k.m('cua', b, 'r:2 {0}:2 {0}:2 r:2 {0}:2 {0}:2'.format({'E': 'E4', 'A': 'A3', 'B': 'B3', 'G': 'G4', 'D': 'D4'}[RT[b]]), 88, .6)
    k.d('mrc', range(16), {SHAKER: 'x.o.o.x.o.o.'})
    k.d('caj', range(16), {CAJ_B: 'x...........', CAJ_S: '....o...x...'})
    k.af(16, ['arp', 'bass', 'acc', 'mrc', 'nyl', 'cua', 'caj'], 1.2)


@clip('Dembow', LA, 'De noten vallen precies in de gaten van de beat, laag op koper met de zaagsynth als antwoord. Dembow is van La Banda; dit is alleen om te horen of het past.')
def dembow():
    k = K('dembow', 95, [('kick', 127, 112, 64, 'drum'), ('snare', 127, 122, 64, 'drum'), ('li', 127, 60, 64, 'drum'), ('re', 127, 60, 64, 'drum'),
                         ('hat', 127, 58, 82, 'drum'), ('trb', 57, 88, 50, 'ds'), ('hrn', 60, 78, 78, 'ds'), ('saw', 81, 62, 72, 'ds'), ('sub', 38, 74, 64, 'ds'), ('reese', 39, 52, 64, 'ds')])
    BS = ['E2 E2 B1 D2', 'E2 E2 G2 D2', 'C2 C2 G1 C2', 'B1 B1 D#2 B1'] * 2
    A = {0: 'B3:1 r:1 E4:1 r:1 G4:1 r:3 B4:2 r:6', 2: 'B3:1 r:1 E4:1 r:1 G4:1 r:3 B4:2 r:2 G4:1 r:3', 4: 'B3:1 r:1 E4:1 r:1 G4:1 r:3 B4:2 r:2 D5:1 r:3',
         5: 'C5:1 r:1 B4:1 r:1 G4:1 r:3 E4:2 r:6', 6: 'B3:1 r:1 E4:1 r:1 G4:1 r:3 C5:2 r:2 B4:1 r:3', 7: 'A4:1 r:1 F#4:1 r:1 D#4:1 r:3 B3:2 r:6'}
    Z = {1: 'A4:1 r:1 G4:1 r:1 E4:1 r:3 D4:2 r:2 E4:1 r:3', 3: 'A4:1 r:1 F#4:1 r:1 D#4:1 r:3 F#4:2 r:2 B4:1 r:3', 4: 'r:4 E5:1 r:3 G5:1 r:3 B5:1 r:3',
         5: 'r:4 E5:1 r:3 C5:1 r:3 G5:1 r:3', 6: 'r:4 E5:1 r:3 G5:1 r:3 E5:1 r:3', 7: 'D#5:1 r:3 F#5:1 r:3 A5:1 r:3 r:4'}
    for b in range(8):
        for x, v in ((0, 127), (4, 118), (8, 125), (12, 118)): k.n('kick', b, x, 2.9, TUM, v)
        for x, v in ((3, 116), (6, 127), (11, 116), (14, 127)):
            k.n('snare', b, x, 1.9, TAK if b < 4 else PA, v); k.n('li', b, x, 2.4, OUD, v); k.n('re', b, x + .12, 2.3, PA2, v)
        for i, (x, ln, v) in enumerate(((0, 2.6, 118), (4, 1.6, 104), (8, 2.6, 114), (12, 1.6, 104))):
            k.n('sub', b, x, ln, BS[b].split()[i], v); k.n('reese', b, x, ln, BS[b].split()[i], v - 6)
        if b in A: k.m('trb', b, A[b], 112, .9); k.m('hrn', b, A[b], 96, .9)
        if b in Z: k.m('saw', b, Z[b], 98, .9)
    k.d('hat', range(8), {HAT: '..o.......o.....'})
    k.af(8, ['kick', 'snare', 'li', 're', 'trb', 'sub', 'saw', 'reese', 'hrn', 'hat'])


# ---------------------------------------------------------------------------------------------------------------- andere stijlen
@clip('Wals, speeldoos', WE, 'Majeur en in drieën: drie gelijke noten, de vierde blijft een hele maat hangen. Past bij sneeuw of een kindertijd.')
def wals():
    k = K('wals', 144, [('vib', 11, 88, 76, 'ds'), ('kal', 108, 84, 52, 'ds'), ('piz', 45, 92, 60, 'ds'), ('str', 48, 74, 44, 'ds'), ('rho', 5, 40, 84, 'ds')], bl=12)
    M = ['D5:4 G5:4 B5:4', 'D6:12', 'C6:4 B5:4 G5:4', 'A5:12', 'B4:4 E5:4 G5:4', 'B5:12', 'A5:4 G5:4 F#5:4', 'G5:12',
         'D5:4 G5:4 B5:4', 'D6:8 B5:4', 'C6:4 G5:4 E5:4', 'C6:4 G5:4 D#5:4', 'D5:4 G5:4 B5:4', 'C6:8 A5:4', 'G5:12', 'G5:12']
    ST = ['r:12'] * 8 + ['B4:12', 'F#4:12', 'E4:12', 'D#4:12', 'D4:12', 'F#4:12', 'G4:12', 'G4:12']
    BS = 'G2 G2 C3 D3 E2 E2 D3 G2 G2 B2 C3 C3 D3 D3 G2 G2'.split()
    CH = ['B3+D4', 'B3+D4', 'E4+G4', 'F#4+A4', 'G3+B3', 'G3+B3', 'F#4+C5', 'B3+D4', 'B3+D4', 'D4+F#4', 'E4+G4', 'D#4+G4', 'G3+B3', 'F#4+C5', 'B3+D4', None]
    for b in range(16):
        if b < 15:
            k.m('vib', b, M[b], 90, .95)
            k.m('kal', b, M[b], 78, .9, 0 if b < 8 else -12)
        k.m('piz', b, '%s:4 r:8' % BS[b], 100, .5)
        if CH[b]: k.m('piz', b, 'r:4 {0}:4 {0}:4'.format(CH[b]), 72, .4, acc=0)
        if 8 <= b < 15: k.m('str', b, ST[b], 78, .95)
    k.m('kal', 15, 'G4:2 B4:2 D5:2 G5:6', 74)
    k.af(16, ['vib', 'kal', 'piz', 'str', 'rho'], 2)


@clip('Western', WE, 'Traag en leeg: het motief met veel stilte eromheen, eerst op één gitaar, dan breed met trompet en koor.')
def western():
    k = K('western', 92, [('gtr', 28, 116, 52, 'ds'), ('tpt', 56, 112, 72, 'ds'), ('kor', 52, 46, 64, 'ds'), ('nyl', 22, 78, 86, 'ds'), ('bass', 33, 108, 64, 'ds'),
                          ('timp', 47, 84, 60, 'ds'), ('gal', 127, 92, 80, 'drum'), ('bom', 127, 92, 60, 'drum')])
    G = ['B4:2 E5:2 G5:2 B5:10', 'r:4 A5:1 B5:1 A5:2 G5:2 E5:6', 'B4:2 E5:2 G5:2 B5:10', 'A5:2 F#5:2 D5:12', 'r:16', 'r:8 G4:2 A4:2 B4:4', 'r:16', 'r:4 B4:1 E5:1 G5:1 B5:9']
    k.m('bass', 0, 'E2:14 r:2 E2:14 r:2', 92)
    for b in range(8):
        k.m('gtr', b, G[b], 106, .98)
        if b >= 2: k.m('bass', b, ['C2:6 C2:2 G1:4 C2:4', 'D2:6 D2:2 A1:4 D2:4', 'E2:6 E2:2 B1:4 E2:4', 'C2:6 C2:2 G1:4 C2:4', 'B1:6 B1:2 F#2:4 B1:4', 'E2:14 r:2'][b - 2], 104, .8)
        if 2 <= b < 7: k.m('nyl', b, ' '.join('r:2 %s:1 %s:1' % (c, c) for c in [['E3+C4', 'F#3+D4', 'B3', 'C4', 'D#4'][b - 2]] * 4), 84, .7)
    k.m('tpt', 4, 'B3:2 E4:2 G4:2 B4:6 D5:4 C5:4 B4:2 G4:2 E4:8 F#4:4 G4:2 A4:2 B4:8 E4:12 r:4', 104, .95)
    k.m('kor', 4, 'G4+B4:16 E4+G4:16 F#4+B4:16 G4+B4:12 r:4', 84, .97)
    k.d('gal', range(2, 7), {RIM: 'x.oox.oox.oox.oo'})
    k.d('bom', range(2, 7), {SBOM: 'x.......x.......'})
    k.n('timp', 0, 0, 3, 'E2', 90); k.n('timp', 1, 0, 3, 'E2', 80); k.n('timp', 7, 0, 3, 'E2', 100)
    k.af(8, ['gtr', 'tpt', 'bass', 'kor', 'bom', 'gal', 'nyl', 'timp'])


@clip('Jazz', WE, 'Met swing en een antwoord vol blue notes. De noten van het motief zijn een gewoon mineurakkoord, dus elke jazzkleur past eronder.')
def jazz():
    k = K('jazz', 138, [('vib', 11, 92, 76, 'ds'), ('tpt', 56, 116, 50, 'ds'), ('rho', 0, 62, 88, 'ds'), ('bass', 33, 118, 64, 'ds'), ('hat', 122, 40, 80, 'psg'), ('kit', 127, 60, 64, 'drum')], swing=.67)
    M = ['r:2 B4:2 E5:2 G5:2 B5:4 r:4', 'A#5:2 A5:2 G5:2 E5:4 r:6', 'r:2 C5:2 E5:2 G5:2 B5:4 r:4', 'A5:2 G5:2 E5:2 D5:4 r:6',
         'r:2 A#4:2 E5:2 G5:2 A#5:4 r:4', 'A5:2 F#5:2 D#5:2 C5:4 r:6', 'r:2 B4:2 E5:2 G5:2 B5:2 D6:2 B5:2 G5:2', 'E5:2 r:14']
    T = {1: 'r:10 B3:2 D4:2 E4:2', 3: 'r:10 G4:2 E4:2 D4:2', 4: 'A#3:12 r:4', 5: 'A3:8 r:2 B3:2 C4:2 D#4:2', 6: 'E4:8 G4:6 r:2', 7: 'E4:2 r:14'}
    CH = ['D3+G3+B3', 'D3+G3+B3', 'C3+G3+B3', 'D3+G3+B3', 'E3+G3+A#3', 'D#3+A3+C4', 'D3+G3+B3', 'D3+G3+C#4']
    BS = ['E2 G2 A2 B2', 'E2 D2 C#2 B1', 'A1 C2 E2 G2', 'E2 G2 D2 C#2', 'C2 E2 G2 E2', 'B1 D#2 F#2 A2', 'E2 F#2 G2 B1', None]
    for b in range(8):
        k.m('vib', b, M[b], 94, .9)
        if b in T: k.m('tpt', b, T[b], 88, .85)
        if b < 7:
            k.m('rho', b, ('r:6 {0}:2 r:6 {0}:2' if b % 2 else '{0}:3 r:3 {0}:4 r:6').format(CH[b]), 78, .8, acc=0)
            k.m('bass', b, ' '.join('%s:4' % x for x in BS[b].split()), 108, .8)
    k.m('rho', 7, CH[7] + ':3 r:13', 92); k.m('bass', 7, 'E2:3 r:13', 112)
    k.d('hat', range(7), {HH_C: 'x...x.o.x...x.o.'})
    k.d('kit', range(7), {RIM: '............o...'})
    k.d('kit', [7], {KICK: 'x...............'})
    k.af(8, ['vib', 'bass', 'tpt', 'rho', 'kit'], 1.2)


@clip('Funk', WE, 'Het motief is hier de baslijn. Je hoort het als groove in plaats van als melodie; het koper haalt het er later weer uit.')
def funk():
    k = K('funk', 104, [('bass', 33, 116, 64, 'ds'), ('org', 17, 58, 88, 'ds'), ('gtr', 27, 104, 40, 'ds'), ('tpt', 56, 112, 74, 'ds'), ('trb', 57, 88, 54, 'ds'),
                        ('kit', 127, 104, 64, 'drum'), ('hat', 122, 40, 82, 'psg')])
    R = ['E2:2 r:1 B1:1 E2:1 r:1 G2:1 r:1 B2:2 r:1 A2:1 G2:1 E2:1 D2:1 r:1', 'E2:2 r:1 B1:1 E2:1 r:1 G2:1 r:1 B2:2 r:2 D3:1 B2:1 A2:1 G2:1',
         'A1:2 r:1 E2:1 A2:1 r:1 C3:1 r:1 E3:2 r:1 D3:1 C3:1 A2:1 G2:1 r:1', 'B1:2 r:1 F#2:1 B2:1 r:1 A2:1 r:1 F#2:2 r:2 B1:1 C2:1 C#2:1 D#2:1']
    BR = {4: 'r:4 B3:1 E4:1 G4:1 B4:3 r:6', 5: 'r:10 D5:1 B4:1 r:1 A4:1 G4:1 r:1', 6: 'r:4 C4:1 E4:1 A4:1 C5:3 r:6', 7: 'B4:1 r:2 B4:1 r:2 A4:2 F#4:2 r:6'}
    SEQ = [0, 1, 0, 1, 0, 1, 2, 3]
    CH = {0: 'G4+B4+D5', 1: 'G4+B4+D5', 2: 'G4+C5+E5', 3: 'A4+D#5+F#5'}
    for b in range(8):
        k.m('bass', b, R[SEQ[b]], 114, .85)
        if b >= 2: k.m('org', b, 'r:4 {0}:1 r:5 {0}:1 r:5'.format(CH[SEQ[b]]), 90, .9)
        g = {0: 'E5', 1: 'E5', 2: 'E5', 3: 'D#5'}[SEQ[b]]
        k.m('gtr', b, 'r:2 {0}:1 {0}:1 r:2 {0}:1 r:3 {0}:1 {0}:1 r:2 {0}:1 r:1'.format(g), 84, .45, acc=0)
        if b in BR: k.m('tpt', b, BR[b], 100, .8); k.m('trb', b, BR[b], 100, .8, -12 if b != 6 else 0)
    k.d('kit', range(8), {RKICK: 'X..x......x..x..', RSNARE: '....X..o.o..X..o'}, -10)
    k.d('hat', range(8), {HH_C: 'x.x.x.x.x.x.x.x.'})
    k.n('bass', 8, 0, 3, 'E2', 118); k.n('kit', 8, 0, 1, RKICK, 110); k.m('tpt', 8, 'G4:3 r:13', 100); k.m('trb', 8, 'E4:3 r:13', 100)
    k.af(9, ['bass', 'kit', 'tpt', 'trb', 'org', 'gtr'], -1.0)


@clip('Metal', WE, 'Hoorn en strijkers spelen het motief breed over een galop van zware gitaren.')
def metal():
    k = K('metal', 156, [('str', 48, 100, 44, 'ds'), ('hrn', 60, 100, 78, 'ds'), ('chug', 32, 104, 50, 'ds'), ('pow', 34, 84, 88, 'ds'), ('bass', 33, 104, 64, 'ds'),
                         ('kit', 127, 108, 64, 'drum'), ('hat', 127, 58, 84, 'drum'), ('cr', 127, 62, 60, 'drum')])
    M = ['B4:2 E5:2 G5:2 B5:10', 'A5:2 G5:2 E5:2 D5:4 E5:6', 'B4:2 E5:2 G5:2 B5:6 C6:4', 'A5:12 r:4', 'B4:2 E5:2 G5:2 B5:10', 'D6:4 C6:4 B5:4 G5:4', 'A5:4 G5:4 F#5:4 D#5:4', 'E5:14 r:2']
    RT = ['E', 'E', 'C', 'D', 'E', 'G', 'B', 'E']
    N = {'E': ('E2', 'E3'), 'C': ('C2', 'C3'), 'D': ('D2', 'D3'), 'G': ('G2', 'G3'), 'B': ('B1', 'B2')}
    for b in range(2): k.m('chug', b, 'E3:2 E3:1 E3:1 E3:2 E3:1 E3:1 E3:2 E3:1 E3:1 G3:2 A3:2', 108, .8); k.m('bass', b, 'E2:2 E2:1 E2:1 E2:2 E2:1 E2:1 E2:2 E2:1 E2:1 G2:2 A2:2', 104, .7)
    for b in range(8):
        lo, hi = N[RT[b]]
        k.m('str', b + 2, M[b], 104, .95)
        k.m('hrn', b + 2, M[b], 104, .95, -12)
        if b < 7:
            k.m('chug', b + 2, ' '.join(['{0}:2 {0}:1 {0}:1'.format(hi)] * 4), 100, .8)
            k.m('bass', b + 2, ' '.join(['{0}:2 {0}:1 {0}:1'.format(lo)] * 4), 100, .7)
        k.m('pow', b + 2, '%s:14 r:2' % hi, 92)
    k.m('chug', 9, 'E3:2 r:14', 112); k.m('bass', 9, 'E2:12 r:4', 108)
    k.d('kit', range(9), {RKICK: 'x.oox.oox.oox.oo', RSNARE: '....X.......X...'}, -8)
    k.d('kit', [9], {RKICK: 'X...............'})
    k.d('cr', [2, 6, 9], {CRASH: 'x...............'}, -10)
    k.af(10, ['hrn', 'str', 'kit', 'chug', 'bass', 'pow', 'cr', 'hat'])


@clip('Techno', WE, 'Twee snelheden tegelijk: het motief als machientje van zestienden, en erboven dezelfde vier noten heel langzaam. Kil, dus een kandidaat voor de corporatie.')
def techno():
    k = K('techno', 130, [('plk', 87, 60, 84, 'ds'), ('saw', 81, 88, 52, 'ds'), ('kor', 52, 36, 70, 'ds'), ('ree', 39, 96, 64, 'ds'), ('kick', 127, 112, 64, 'drum'),
                          ('clp', 127, 62, 64, 'drum'), ('hat', 127, 54, 84, 'drum')])
    BS = ['E2', 'E2', 'C2', 'C2', 'A1', 'A1', 'F2', 'B1', 'E2']
    for b in range(9):
        nt = ('B4 E5 G5 B5' if b != 7 else 'B4 D#5 F#5 B5').split()
        k.m('plk', b, ' '.join('%s:1' % nt[i % 4] for i in range(16)) if b < 8 else 'B4:1 E5:1 G5:1 B5:5 r:8', 92, .75)
        k.m('ree', b, ' '.join(['r:2 %s:2' % BS[b]] * 4) if b < 8 else 'E2:8 r:8', 104, .8)
    for i, nt in enumerate(('B3', 'E4', 'G4')): k.m('saw', 2 + 2 * i - (i > 1) * 0, '%s:16 r:16' % nt, 92, 1.9)
    k.m('saw', 8, 'B4:10 r:6', 96)
    k.m('kor', 4, 'E4+A4:16 E4+A4:16 F4+A4:16 F#4+D#4:16 G4+E4:10 r:6', 84, .95)
    k.d('kick', range(8), {TUM: 'X...X...X...X...'})
    k.d('kick', [8], {TUM: 'X...............'})
    k.d('clp', range(2, 8), {CLAP: '....x.......x...'})
    k.d('hat', range(1, 8), {HAT: '..x...x...x...x.'})
    k.af(9, ['plk', 'kick', 'ree', 'saw', 'kor', 'clp', 'hat'], .4)


@clip('Zeven tellen', WE, 'In 7/8: kort-kort-lang-lang. Je mist steeds net een tel, waardoor het opgejaagd klinkt. Pizzicato, toms en strijkers.')
def zeven():
    k = K('zeven', 160, [('str', 49, 100, 48, 'ds'), ('hrn', 60, 88, 78, 'ds'), ('piz', 45, 108, 60, 'ds'), ('bass', 33, 100, 64, 'ds'), ('tom', 117, 96, 70, 'ds'), ('rim', 127, 64, 84, 'drum')], bl=14)
    M = ['B4:2 E5:2 G5:4 B5:6', 'A5:2 G5:2 E5:4 D5:6', 'B4:2 E5:2 G5:4 B5:6', 'C6:4 B5:4 F#5:6', 'B4:2 E5:2 G5:4 B5:6', 'D6:4 C6:4 G5:6', 'A5:2 G5:2 F#5:2 D#5:2 F#5:2 A5:2 B5:2', 'E5:10 r:4']
    RT = ['E', 'E', 'C', 'B', 'E', 'C', 'B', 'E']
    OST = {'E': 'E3 B3 E3 B3 E3 G3 B3', 'C': 'C3 G3 C3 G3 C3 E3 G3', 'B': 'B2 F#3 B2 F#3 B2 D#3 A3'}
    LO = {'E': 'E2', 'C': 'C2', 'B': 'B1'}
    for b in range(12):
        r = 'E' if b < 4 else RT[b - 4]
        if b < 11:
            k.m('piz', b, ' '.join('%s:2' % x for x in OST[r].split()), 98, .7)
            k.m('tom', b, 'A2:4 E2:4 A2:2 E2:4', 92, .5)
            if b >= 2: k.m('bass', b, '{0}:4 {0}:4 {0}:6'.format(LO[r]), 104, .7)
        if b >= 4:
            k.m('str', b, M[b - 4], 108, .85)
            if b >= 8 or b in (5, 7): k.m('hrn', b, {5: 'E4:8 G4:6', 7: 'F#4:8 D#4:6', 8: 'E4:8 G4:6', 9: 'G4:8 E4:6', 10: 'A4:8 F#4:6', 11: 'E4:10 r:4'}[b], 92, .9)
    k.m('bass', 11, 'E2:10 r:4', 108); k.m('piz', 11, 'E3:2 r:12', 108)
    k.d('rim', range(2, 11), {RIM: 'x...x...x.o.o.'})
    k.af(12, ['str', 'piz', 'bass', 'hrn', 'tom', 'rim'])


# ---------------------------------------------------------------------------------------------------------------- plekken en momenten
@clip('Fanfare', PK, 'Majeur, koper en marstrommels. Kandidaat voor een overwinning of de League.')
def fanfare():
    k = K('fanfare', 116, [('tpt', 56, 127, 72, 'ds'), ('hrn', 60, 62, 48, 'ds'), ('trb', 57, 72, 84, 'ds'), ('tub', 58, 104, 64, 'ds'), ('str', 48, 72, 40, 'ds'),
                           ('timp', 47, 92, 60, 'ds'), ('cax', 127, 78, 70, 'drum'), ('cr', 127, 66, 60, 'drum')])
    T = ['D4:2 G4:2 B4:2 D5:10', 'C5:2 B4:2 G4:2 A4:10', 'D4:2 G4:2 B4:2 D5:6 E5:4', 'D5:4 C5:4 A4:8', 'D4:2 G4:2 B4:2 D5:10', 'E5:4 D5:4 C5:4 B4:4', 'A4:4 B4:4 C5:4 A4:4', 'G4:12 r:4']
    H = ['B3:6 B4:10', 'E4:6 F#4:10', 'B3:6 G4:10', 'F#4:4 A4:4 F#4:8', 'B3:6 B4:10', 'G4:8 G4:8', 'E4:8 F#4:8', 'D4:12 r:4']
    B = ['G3:6 G3:10', 'C3:6 D3:10', 'E3:6 E3:6 C3:4', 'D3:12 D3:4', 'G3:6 G3:10', 'C3:8 G3:8', 'A3:8 D3:8', 'G3:12 r:4']
    ST = ['r:16', 'r:16', 'r:16', 'r:12 A4:2 B4:2', 'D5:4 B4:4 G4:4 B4:4', 'C5:4 G4:4 E4:4 G4:4', 'C5:8 D5:8', 'B4:12 r:4']
    for b in range(8):
        k.m('tpt', b, T[b], 104, .92); k.m('hrn', b, H[b], 96, .92)
        k.m('trb', b, B[b], 98, .88); k.m('tub', b, B[b], 100, .85, -12)
        if 'r:16' != ST[b]: k.m('str', b, ST[b], 88)
    for b, n in zip(range(8), 'G2 D2 E2 D2 G2 C2 D2 G2'.split()): k.n('timp', b, 0, 2, n, 104)
    k.m('timp', 3, 'r:12 D2:1.5 D2:1.5 r:1', 100, .8)
    k.d('cax', range(7), {CAIXA: 'x..ox.oox..ox.oo'})
    k.d('cax', [7], {CAIXA: 'X...............'})
    k.d('cr', [0, 7], {CRASH: 'x...............'}, -8)
    k.af(8, ['tpt', 'trb', 'hrn', 'tub', 'cax', 'str', 'timp', 'cr'])


@clip('Bedreiging', PK, 'De laatste noot een halve toon lager (Bb in plaats van B). Je herkent het nog, maar er klopt iets niet. Lage strijkers, pauken en koor.')
def dreiging():
    k = K('dreiging', 104, [('hrn', 60, 104, 74, 'ds'), ('trb', 57, 96, 52, 'ds'), ('str', 49, 127, 42, 'ds'), ('kor', 52, 70, 64, 'ds'), ('tub', 58, 104, 64, 'ds'), ('timp', 46, 112, 60, 'ds'), ('tam', 127, 62, 60, 'drum')])
    M = ['B3:2 E4:2 G4:2 A#4:10', 'A4:2 G4:2 E4:2 D#4:10', 'B3:2 E4:2 G4:2 A#4:6 C5:4', 'B4:12 r:4', 'B3:2 E4:2 G4:2 A#4:10', 'C5:4 A#4:4 G4:4 E4:4', 'F4:2 A4:2 C5:2 E5:4 D#5:6', 'E4:10 r:6']
    KO = ['E4+G4', 'D#4+G4', 'E4+G4', 'D#4+F#4', 'E4+A#4', 'E4+G4', 'F4+A4', 'E4+B4']
    for b in range(9):
        i = b - 1
        o = 'E3 E3 F3 E3 E3 A#3 A3 E3' if b % 2 == 0 else 'E3 E3 F3 E3 G3 F3 E3 D#3'
        if b == 7: o = 'F3 F3 F#3 F3 C4 B3 A3 F3'
        if b < 8:
            k.m('str', b, ' '.join('%s:2' % x for x in o.split()), 104, .55)
            k.m('timp', b, 'E2:6 E2:2 A#2:4 E2:2 E2:2' if b != 7 else 'F2:6 F2:2 C2:4 F2:2 F2:2', 108, .6)
        if b >= 1:
            k.m('hrn', b, M[i], 106, .93); k.m('trb', b, M[i], 96, .9, -12 if i in (1, 3) else 0)
            if i % 2 or i > 3: k.m('kor', b, ('%s:4 r:4 %s:4 r:4' % (KO[i], KO[i])) if i < 7 else KO[i] + ':10 r:6', 98, .8)
            k.m('tub', b, 'E2:14 r:2' if i != 6 else 'F2:14 r:2', 96, .9)
    k.d('tam', [8], {CRASH: 'x...............'}, -10); k.n('timp', 8, 0, 3, 'E2', 118); k.n('str', 8, 0, 1, 'E3', 110)
    k.af(9, ['hrn', 'timp', 'str', 'trb', 'tub', 'kor', 'tam'])


@clip('Tempel', PK, 'Heel langzaam, als koraal: orgel en koor in vier stemmen, elke noot van het motief krijgt een eigen akkoord.')
def tempel():
    k = K('tempel', 72, [('kor', 52, 104, 64, 'ds'), ('org', 17, 74, 64, 'ds'), ('tub', 58, 74, 64, 'ds'), ('arp', 22, 66, 84, 'ds')])
    k.m('kor', 0, 'B4:4 E5:4 G5:4 B5:4 A5:4 G5:4 F#5:8 B4:4 E5:4 G5:4 B5:4 C6:4 A5:4 G#5:8', 98, .97, acc=0)
    k.m('org', 0, 'G4+E4:4 B4+G4:4 E5+C5:4 F#5+D5:4 E5+C5:4 E5+B4:4 D#5+B4:8 G4+E4:4 B4+G4:4 E5+C5:4 F#5+D5:4 E5+A4:4 E5+C5:4 E5+B4:8', 90, .97, acc=0)
    k.m('tub', 0, 'E3:4 E3:4 C3:4 B2:4 A2:4 E3:4 B2:8 E3:4 E3:4 C3:4 B2:4 A2:4 A2:4 E2:8', 88, .95, acc=0)
    k.m('arp', 3, 'r:8 E4:1 G#4:1 B4:1 E5:5', 74, 1)
    k.af(4, ['kor', 'org', 'tub', 'arp'], 2.2)


@clip('Diep in de jungle', PK, 'Het motief ligt onderin, een noot per maat. Er wordt niets van aangekondigd; je hoort het pas als je het kent. Kalimba en marimba lopen er los overheen.')
def jungle():
    k = K('jungle', 84, [('bass', 33, 127, 64, 'ds'), ('hrn', 60, 58, 60, 'ds'), ('kal', 108, 92, 84, 'ds'), ('mar', 12, 76, 42, 'ds'), ('kor', 52, 36, 64, 'ds'), ('shk', 127, 60, 84, 'drum'), ('tum', 127, 78, 50, 'drum')])
    for b, nt in enumerate(('B1', 'E2', 'G2', 'B2', 'A2', 'G2', 'E2')):
        k.m('bass', b, '%s:14 r:2' % nt, 112, 1); k.m('hrn', b, '%s:15 r:1' % nt, 92, 1, 12)
    pk, pm = ['E5', 'B4', 'D5', 'G4', 'A4', 'D5', 'B4'], ['E4', 'G4', 'D4', 'B3', 'A4']
    for i in range(52): k.n('kal', 0, i * 2 + (4 if i > 40 else 0) * 0, 1.8, pk[i % 7], (88, 66, 74)[i % 3])
    for i in range(33): k.n('mar', 1, i * 3 - 0, 1.6, pm[i % 5], (80, 62)[i % 2])
    k.m('kor', 3, 'D4+F#4:16 E4+G4:16 D4+G4:16 G4+B4:14 r:2', 78, .97)
    k.d('shk', range(7), {SHAKER: 'x..o..x...o.x...'})
    k.d('tum', range(1, 7), {TUMBA: 'x.........o.....', CONGA_O: '......o.......x.'})
    k.af(7, ['bass', 'kal', 'mar', 'hrn', 'kor', 'tum', 'shk'], 2)


@clip('Deuntje: nieuwe skill', PK, 'Alleen de vier noten, in majeur, met een slotakkoord. Zo kort kan het en het is nog steeds haar thema.')
def deuntje():
    k = K('deuntje', 132, [('kal', 108, 112, 76, 'ds'), ('hrp', 22, 92, 50, 'ds'), ('kor', 52, 52, 64, 'ds'), ('tpt', 56, 74, 64, 'ds'), ('sq', 82, 40, 80, 'psg'), ('bass', 33, 92, 64, 'ds')])
    k.m('kal', 0, 'D5:2 G5:2 B5:2 D6:10 r:4 G5:1 B5:1 D6:1 G6:9', 106)
    k.m('sq', 0, 'D5:2 G5:2 B5:2 D6:8 r:2 r:16', 80, .8)
    k.m('hrp', 0, 'G3:2 D4:2 G4:2 B4:6 E4:2 G4:2 C5:4 r:12', 92, 1)
    k.m('tpt', 0, 'r:6 G4:6 A4:4 B4:12 r:4', 88, .95)
    k.m('kor', 0, 'r:6 G4+B4:6 G4+C5:4 G4+B4:14 r:2', 92, .97)
    k.m('bass', 0, 'G2:6 E2:6 C2:4 G1:14 r:2', 96, .9)
    k.af(2, ['kal', 'kor', 'tpt', 'hrp', 'bass'], 1.6)


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    os.makedirs(UIT, exist_ok=True)
    fout = []
    for nm in sys.argv[1:] or CLIPS:
        try:
            CLIPS[nm][0]()
        except SystemExit as e:
            fout.append(str(e))
    print('\n'.join(['%-10s %.1f s' % x for x in DUUR.items()]))
    print('FOUT:' if fout else 'alles past op de GBA', fout or '')
