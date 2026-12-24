#!/usr/bin/env python3
"""Fully Ungrounded: ronde 2 van het motiefonderzoek (Jordi, 24 dec: "Ja dit zijn beide werkbare motieven, ga hier maar mee spelen als in
mijn eerdere verzoek"). Twee motieven, altijd compleet en in volgorde:
  THEMA  negen noten  B E G B | A G E D E   (LIJN34 = het echte vervolg uit het nummer: B E G B D | E)
  GALOP  32 zestienden van 8,0-12,0 s, met de snaren in lang-kort-kort
Regel: geen zelfbedachte melodieen; wat zingt komt uit haar nummer. Alleen genre, ritme, toonsoort, akkoorden en klank wisselen.
De noten worden bij het schrijven al gemerkt (TAGS: 1 = thema, 2 = galop) voor de luisterpagina.
Gebruik: python3.11 tools/grounded/motief_genres2.py [naam ...]; opnemen: motief_opnemen.py met MOTIEF=2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motief_genres as g1
from motief_genres import *
from motief_genres import K as K1
CLIPS, DUUR, TAGS = {}, g1.DUUR, {}
MAP = 'docs/concept/muziek/motief/r2/'
UIT = MAP + 'midi/'
g1.UIT = UIT

MIN = 'B4 E5 G5 B5 A5 G5 E5 D5 E5'.split(), 'B4 E5 G5 B5 D6 E6'.split()
MAJ = 'D5 G5 B5 D6 C6 B5 G5 F#5 G5'.split(), 'D5 G5 B5 D6 F#6 G6'.split()           # zelfde trappen in G majeur
DUI = 'B4 E5 G5 A#5 A5 G5 E5 D#5 E5'.split(), None                                  # donker: B en D een halve toon lager/hoger
GAL = 'E4 G4 A4 B4 A4 G4 E4 D4 E4 G4 A4 B4 D5 B4 A4 G4 E4 G4 A4 B4 D5 E5 D5 B4 A4 G4 E4 D4 B3 D4 F#4 D#4'.split()


def rijg(noten, ritme):
    """'2 2 2 10 | 2 r2 ...' + noten -> tekst voor K.m; elke noot moet precies een keer gebruikt worden."""
    it, uit = iter(noten), []
    for r in ritme.replace('|', ' ').split():
        uit.append('r:' + r[1:] if r[0] == 'r' else '%s:%s' % (next(it), r))
    assert next(it, None) is None, ritme
    return ' '.join(uit)


def T9(ritme, vorm=MIN): return rijg(vorm[0], ritme)
def L34(ritme, vorm=MIN): return rijg(vorm[1], ritme)
def GA(slot=False): return ' '.join('%s:1' % n for n in (GAL[:28] if slot else GAL)) + (' E4:4' if slot else '')


CH = {'Em': 'E3+G3+B3', 'Am': 'E3+A3+C4', 'C': 'E3+G3+C4', 'G': 'D3+G3+B3', 'D': 'D3+F#3+A3', 'B7': 'D#3+F#3+A3', 'Bm': 'D3+F#3+B3',
      'Em7': 'D3+G3+B3', 'C7': 'E3+G3+B3', 'G6': 'D3+E3+B3', 'Am7': 'E3+G3+C4', 'F#o': 'E3+A3+C4'}
BA = {'Em': 'E2 B1', 'Am': 'A1 E2', 'C': 'C2 G1', 'G': 'G1 D2', 'D': 'D2 A1', 'B7': 'B1 F#2', 'Bm': 'B1 F#2', 'Em7': 'E2 B1', 'C7': 'C2 G1',
      'G6': 'G1 D2', 'Am7': 'A1 E2', 'F#o': 'F#2 C2'}
P1, P2 = ['Em', 'C', 'G', 'C/D'], ['Em', 'Am', 'C', 'Em']
PG = ['Em/D', 'C/B7']                                                               # de akkoorden onder het galopstukje


class K(K1):
    tag = 0

    def n(self, part, b, x, ln, note, vel):
        s = self.pos(b, x); nt = p(note) if isinstance(note, str) else note
        if self.tag: TAGS.setdefault(self.naam, {})[(self.a.t(0, s), nt)] = self.tag
        self.a.n(part, 0, s, max(0.3, ln), nt, vel)

    def t(self, part, b, text, *a, **k):                                             # motief 1
        self.tag = 1; self.m(part, b, text, *a, **k); self.tag = 0

    def g(self, part, b, text=None, *a, **k):                                        # motief 2 op een partij
        self.tag = 2; self.m(part, b, text or GA(), *a, **k); self.tag = 0

    def hk(self, p1, p2, b, text=None, vel=92, leg=1.7, tr=0):
        """galop om de beurt over twee partijen (zoals de panfluiten): elke noot mag doorklinken."""
        x = 0.0; self.tag = 2
        for i, tok in enumerate((text or GA()).split()):
            nm, d = tok.split(':'); d = float(d)
            if nm != 'r': self.n((p1, p2)[i % 2], b + int(x // self.bl), x % self.bl, d * (leg if d == 1 else .95), p(nm) + tr, vel + (7 if x % 4 == 0 else 0))
            x += d
        self.tag = 0

    def b(self, part, b0, prog, pat, vel=84, leg=.85, tr=0, acc=4):
        """begeleiding: {c} {r} {q} = akkoord, grondtoon, kwint van de eerste helft; {c2} {r2} {q2} van de tweede."""
        for i, a in enumerate(prog):
            x, y = (a.split('/') * 2)[:2]
            (r, q), (r2, q2) = BA[x].split(), BA[y].split()
            self.m(part, b0 + i, pat.format(c=CH[x], c2=CH[y], r=r, q=q, r2=r2, q2=q2), vel, leg, tr, acc)


def clip(titel, groep, uitleg):
    def deco(f):
        CLIPS[f.__name__.lstrip('_')] = (f, titel, groep, uitleg)
        return f
    return deco


TH, GG, BE = 'Haar thema (negen noten)', 'Het galopstukje', 'Allebei tegelijk'


# ------------------------------------------------------------------------------------------------ thema
@clip('Cumbia', TH, 'Alle negen noten, met de lange noten iets korter zodat het danst. De trombone vult de gaten met het begin van het galopstukje.')
def cumbia():
    k = K('cumbia', 96, [('acc', 21, 104, 72, 'ds'), ('trb', 57, 84, 46, 'ds'), ('chd', 22, 44, 90, 'ds'), ('bass', 33, 112, 64, 'ds'),
                         ('gui', 127, 66, 84, 'drum'), ('con', 127, 86, 50, 'drum'), ('bel', 127, 56, 64, 'drum')])
    for b in (0, 4):
        k.t('acc', b, T9('2 2 2 6 r4 | 2 2 2 4 4 r2'), 100, .85); k.t('acc', b + 2, L34('2 2 2 6 4 | 10 r6'), 100, .85)
    k.t('trb', 4, T9('2 2 2 6 r4 | 2 2 2 4 4 r2'), 92, .85, -12); k.t('trb', 6, L34('2 2 2 6 4 | 10 r6'), 92, .85, -12)
    k.g('trb', 0, 'r:12 E3:1 G3:1 A3:1 B3:1', 90); k.g('trb', 3, 'r:12 B3:1 A3:1 G3:1 E3:1', 90)
    k.b('chd', 0, P1[:3], 'r:2 {c}:2 r:2 {c}:2 r:2 {c2}:2 r:2 {c2}:2', 84, .6); k.m('chd', 3, 'r:2 E3+C4:2 r:2 E3+C4:2 r:2 F#3+A3:2 r:4', 84, .6)
    k.b('chd', 4, P2, 'r:2 {c}:2 r:2 {c}:2 r:2 {c2}:2 r:2 {c2}:2', 84, .6)
    k.b('bass', 0, P1 + P2, '{r}:7 r:1 {q2}:4 {r2}:4', 104)
    k.d('gui', range(8), {GUIRO_L: 'x...x...x...x...', GUIRO_S: '..oo..oo..oo..oo'})
    k.d('con', range(8), {TUMBA: 'x...............', CONGA_S: '....x...o...x...', CONGA_O: '......x.......xx'})
    k.d('bel', range(8), {COWBELL: '....x.......x...'})
    k.af(8, ['acc', 'bass', 'trb', 'con', 'gui', 'chd', 'bel'])


@clip('Bossa nova', TH, 'De noten vallen net naast de tel en de akkoorden eronder zijn jazzy. Eerst gitaar, dan vibrafoon.')
def bossa():
    k = K('bossa', 122, [('vib', 11, 88, 76, 'ds'), ('solo', 28, 106, 54, 'ds'), ('gtr', 22, 62, 40, 'ds'), ('bass', 33, 102, 64, 'ds'),
                         ('rim', 127, 96, 76, 'drum'), ('shk', 127, 78, 88, 'drum')])
    for b, q in ((0, 'solo'), (4, 'vib')):
        k.t(q, b, T9('r2 2 2 4 6 | 3 3 2 4 4'), 94, .95); k.t(q, b + 2, L34('r2 2 2 2 4 4 | 12 r4'), 94, .95)
    pr = ['Em7', 'C7', 'G6', 'F#o/B7', 'Em7', 'Am7', 'C7', 'Em7']; pr[3] = 'C7/Am7'
    for b, c in enumerate(pr):
        k.b('gtr', b, [c], '{c}:3 r:3 {c}:3 r:3 {c2}:3 r:1' if b % 2 == 0 else 'r:4 {c}:4 r:2 {c2}:4 r:2', 82, .9)
    k.b('bass', 0, pr, '{r}:6 {q}:2 {q2}:6 r:2', 98)
    for b in range(8): k.d('rim', [b], {RIM: 'x.....x.....x...' if b % 2 == 0 else '....x.....x.....', CAJ_B: 'x.....o.x.....o.'}, -14)
    k.d('shk', range(8), {SHAKER: 'x.o.x.o.x.o.x.o.'})
    k.af(8, ['solo', 'vib', 'bass', 'gtr', 'rim', 'shk'])


@clip('Tango', TH, 'De drie korte noten twee keer zo snel, als een sleep naar de lange noot. Lijn 2 komt streng op de tel terug.')
def tango():
    k = K('tango', 112, [('ban', 21, 104, 74, 'ds'), ('str', 49, 104, 44, 'ds'), ('pno', 0, 44, 88, 'ds'), ('bass', 33, 114, 64, 'ds'), ('piz', 45, 88, 56, 'ds')])
    A, B = T9('r1 1 1 1 12 | 3 1 4 4 4'), L34('r1 1 1 1 8 4 | 8 r8')
    k.t('ban', 0, A, 102, .85); k.t('ban', 2, B, 102, .85)
    k.t('str', 4, A, 104, .85); k.t('ban', 4, A, 86, .8, -12); k.t('str', 6, B, 104, .85); k.t('ban', 6, B, 86, .8, -12)
    pr = P1 + ['Em', 'Am/Em', 'C', None]
    k.b('pno', 0, pr[:7], '{c}:4 {c}:4 {c2}:4 {c2}:4', 92, .3, acc=0)
    for q, v, o in (('bass', 108, 0), ('piz', 92, 12)): k.b(q, 0, pr[:7 if q == 'bass' else 4], '{r}:4 {q}:4 {r2}:4 {q2}:4', v, .45, o)
    k.m('pno', 7, 'E3+G3+B3:4 r:4 D#3+F#3+A3:4 E3+G3+B3:4', 104, .3); k.m('bass', 7, 'E2:4 r:4 B1:4 E2:4', 114, .45)
    k.af(8, ['ban', 'str', 'bass', 'pno', 'piz'], 1.2)


@clip('Bachata', TH, 'Bijna het ritme van het origineel. De gitaar plukt haar thema, met strijkers erbij in de tweede ronde.')
def bachata():
    k = K('bachata', 126, [('req', 25, 127, 74, 'ds'), ('gtr', 22, 46, 42, 'ds'), ('str', 48, 46, 60, 'ds'), ('bass', 33, 80, 64, 'ds'),
                           ('bon', 127, 74, 56, 'drum'), ('gui', 127, 54, 88, 'drum')])
    for b in (0, 4):
        k.t('req', b, T9('2 2 2 8 r2 | 2 2 2 4 6'), 112, .95); k.t('req', b + 2, L34('2 2 2 6 4 | 12 r4'), 112, .95)
    k.t('str', 4, T9('2 2 2 10 | 2 2 2 4 6'), 84, .97, -12); k.t('str', 6, L34('2 2 2 6 4 | 12 r4'), 84, .97, -12)
    pr = P1[:3] + ['D'] + P2
    AR = {'Em': 'E3 B3 E4 G4', 'C': 'C3 G3 C4 E4', 'G': 'G3 B3 D4 G4', 'D': 'D3 A3 D4 F#4', 'Am': 'A3 C4 E4 A4'}
    for b, c in enumerate(pr):
        x = AR[c].split(); k.m('gtr', b, ' '.join('%s:2' % x[i] for i in (0, 1, 2, 3, 2, 1, 2, 1)), 84, 1.0)
    k.b('bass', 0, pr, '{r}:6 r:2 {q}:4 {r}:4', 104)
    k.d('bon', range(8), {BONGO_H: 'x.o.x.o.x.o.....', BONGO_L: '............X.x.'}); k.d('gui', range(8), {GUIRO_S: 'x.oox.oox.oox.oo'})
    k.af(8, ['req', 'bass', 'bon', 'gtr', 'str', 'gui'])


@clip('Festejo (Peru)', TH, 'In twaalven. De drie korte noten van beide lijnen vullen precies een tel. Gitaar begint, het koor neemt het over.')
def festejo():
    k = K('festejo', 171, [('gtr', 28, 110, 54, 'ds'), ('mar', 12, 80, 78, 'ds'), ('kor', 52, 92, 64, 'ds'), ('bass', 33, 110, 64, 'ds'),
                           ('caj', 127, 112, 64, 'drum'), ('bel', 127, 58, 84, 'drum'), ('clp', 127, 54, 44, 'drum')], bl=24)
    A, B = T9('2 2 2 12 r6 | 2 2 2 6 6 r6'), L34('2 2 2 12 6 | 18 r6')
    k.t('gtr', 0, A, 106); k.t('gtr', 2, B, 106); k.t('mar', 2, B, 88, .8, -12)
    k.t('kor', 4, A, 104, .95, -12); k.t('kor', 6, B, 104, .95, -12); k.t('gtr', 4, A, 92); k.t('gtr', 6, B, 92)
    k.b('bass', 0, P1 + P2, '{r}:6 r:4 {r}:2 {q}:6 {r2}:6', 104, .75)
    k.d('caj', range(8), {CAJ_B: 'X.........x.X.........o.', CAJ_S: '......x.o.......X...x...'})
    k.d('bel', range(8), {COWBELL: 'x.....o.....x.....o.....'}); k.d('clp', range(8), {CLAP: '......x...........x.....'})
    k.af(8, ['gtr', 'kor', 'caj', 'bass', 'mar', 'clp', 'bel'])


@clip('Reggae', TH, 'Traag en lui, met het orgel tussen de tellen. Trombone, daarna accordeon.')
def reggae():
    k = K('reggae', 76, [('trb', 57, 108, 56, 'ds'), ('acc', 21, 96, 76, 'ds'), ('org', 17, 40, 88, 'ds'), ('gtr', 22, 58, 40, 'ds'), ('bass', 33, 122, 64, 'ds'),
                         ('kit', 127, 92, 64, 'drum'), ('hat', 122, 38, 80, 'psg')], swing=.35)
    for b, q, o in ((0, 'trb', -12), (4, 'acc', 0)):
        k.t(q, b, T9('2 2 2 8 r2 | 2 2 2 4 4 r2'), 102, .85, o); k.t(q, b + 2, L34('2 2 2 6 4 | 8 r8'), 102, .85, o)
    pr = ['Em', 'Am', 'G', 'D', 'Em', 'Am', 'C', 'Em']
    k.b('org', 0, pr, 'r:2 {c}:2 r:2 {c}:2 r:2 {c}:2 r:2 {c}:2', 84, .5); k.b('gtr', 0, pr, 'r:4 {c}:4 r:4 {c}:4', 92, .3, 12)
    k.b('bass', 0, pr, '{r}:3 {r}:1 {q}:2 {r}:4 r:2 {q}:2 {r}:2', 110)
    k.d('kit', range(8), {KICK: '........X.......', RIM: '........x.....o.'}); k.d('hat', range(8), {HAT: 'x.o.x.o.x.o.x.o.'})
    k.af(8, ['trb', 'acc', 'bass', 'kit', 'org', 'gtr'])


@clip('Jazz', TH, 'Swing met lopende bas. Eerst vibrafoon, dan trompet. Haar noten blijven gelijk, de akkoorden eronder worden rijker.')
def jazz():
    k = K('jazz', 138, [('vib', 11, 98, 76, 'ds'), ('tpt', 56, 127, 50, 'ds'), ('rho', 0, 46, 88, 'ds'), ('bass', 33, 90, 64, 'ds'), ('hat', 122, 38, 80, 'psg'), ('kit', 127, 56, 64, 'drum')], swing=.67)
    for b, q, o in ((0, 'vib', 0), (4, 'tpt', -12)):
        k.t(q, b, T9('r2 2 2 2 6 r2 | 2 2 2 4 4 r2'), 96, .9, o); k.t(q, b + 2, L34('r2 2 2 2 4 4 | 6 r10'), 96, .9, o)
    pr = ['Em7', 'Am7', 'C7', 'G6', 'Em7', 'Am7', 'C7', 'Em7']
    for b, c in enumerate(pr[:7]): k.b('rho', b, [c], 'r:6 {c}:2 r:6 {c}:2' if b % 2 else '{c}:3 r:3 {c}:4 r:6', 78, .8, acc=0)
    for b, w in enumerate(['E2 G2 A2 B2', 'A2 G2 E2 D2', 'C2 E2 G2 E2', 'G2 F#2 E2 D2', 'E2 D2 C2 B1', 'A1 C2 E2 D2', 'C2 E2 D2 B1']):
        k.m('bass', b, ' '.join('%s:4' % x for x in w.split()), 108, .8)
    k.m('rho', 7, 'D3+G3+B3+C#4:3 r:13', 92); k.m('bass', 7, 'E2:3 r:13', 112)
    k.d('hat', range(7), {HAT: 'x...x.x.x...x.x.'}); k.d('kit', range(7), {RIM: '....o.......o...', KICK: 'o.......o.......'})
    k.af(8, ['vib', 'tpt', 'bass', 'rho', 'kit'], 1.4)


@clip('Western', TH, 'Traag en wijd. Eén gitaar alleen, daarna trompet met koor. Het origineel zit hier al dichtbij.')
def western():
    k = K('western', 92, [('gtr', 28, 118, 52, 'ds'), ('tpt', 56, 127, 72, 'ds'), ('kor', 52, 32, 64, 'ds'), ('nyl', 22, 72, 86, 'ds'), ('bass', 33, 104, 64, 'ds'),
                          ('timp', 47, 80, 60, 'ds'), ('gal', 127, 86, 80, 'drum'), ('bom', 127, 88, 60, 'drum')])
    k.t('gtr', 0, T9('2 2 2 10 | 2 2 2 4 6'), 108, .98); k.t('gtr', 2, L34('2 2 2 6 4 | 14 r2'), 108, .98)
    k.t('tpt', 4, T9('2 2 2 10 | 2 2 2 4 6'), 106, .95, -12); k.t('tpt', 6, L34('2 2 2 6 4 | 12 r4'), 106, .95, -12)
    k.m('bass', 0, 'E2:14 r:2 E2:14 r:2', 92)
    pr = ['G', 'C/D', 'Em', 'Am', 'C']
    k.b('bass', 2, pr, '{r}:6 {r}:2 {q}:4 {r2}:4', 104, .8); k.m('bass', 7, 'E2:14 r:2', 100)
    k.m('nyl', 4, ' '.join('r:2 {0}:1 {0}:1'.format(n) for n in ('B3',) * 4 + ('C4',) * 4 + ('G3',) * 4), 90, .7)
    k.b('nyl', 2, pr[:2], 'r:2 {c}:1 {c}:1 r:2 {c}:1 {c}:1 r:2 {c2}:1 {c2}:1 r:2 {c2}:1 {c2}:1', 84, .7)
    k.m('kor', 4, 'G4+B4:16 E4+A4:16 E4+G4:16 G4+B4:12 r:4', 84, .97)
    k.d('gal', range(2, 7), {RIM: 'x.oox.oox.oox.oo'}); k.d('bom', range(2, 7), {SBOM: 'x.......x.......'})
    for b in (0, 1, 7): k.n('timp', b, 0, 3, 'E2', 92)
    k.af(8, ['gtr', 'tpt', 'bass', 'kor', 'bom', 'gal', 'nyl', 'timp'])


@clip('Wals, speeldoos', TH, 'In majeur en in drieën. Dezelfde negen stappen van de toonladder, maar nu lief in plaats van groots.')
def wals():
    k = K('wals', 144, [('vib', 11, 92, 76, 'ds'), ('kal', 108, 80, 52, 'ds'), ('piz', 45, 84, 60, 'ds'), ('str', 48, 60, 44, 'ds')], bl=12)
    A, B = T9('4 4 4 | 12 | 4 4 4 | 4 8', MAJ), L34('4 4 4 | 8 4 | 12 | r12', MAJ).replace(' r:12', '')
    for b in (0, 8):
        k.t('vib', b, A, 92, .95); k.t('vib', b + 4, B, 92, .95)
        k.t('kal', b, A, 80, .9, 0 if b == 0 else -12); k.t('kal', b + 4, B, 80, .9, -12)
    pr = ['G', 'G', 'C', 'G', 'G', 'D', 'C', 'G'] * 2
    for b, c in enumerate(pr[:15]): k.m('piz', b, '%s:4 %s:4 %s:4' % (BA[c].split()[0], *['+'.join(CH[c].split('+')[1:])] * 2), 84, .45, 0, 14)
    k.m('piz', 15, 'G1:4 r:8', 96)
    for b, n in enumerate('B4 B4 E4 D4 D4 F#4 G4 G4'.split()): k.m('str', 8 + b, n + ':12', 80, .95)
    k.af(16, ['vib', 'kal', 'piz', 'str'], 2)


@clip('Fanfare', TH, 'Majeur, koper en marstrommels, met een gepunt ritme. Voor een overwinning of een stoet.')
def fanfare():
    k = K('fanfare', 126, [('tpt', 56, 112, 72, 'ds'), ('hrn', 60, 92, 50, 'ds'), ('trb', 57, 80, 80, 'ds'), ('tub', 58, 88, 64, 'ds'), ('timp', 47, 84, 60, 'ds'), ('cax', 127, 74, 70, 'drum')])
    A, B = T9('3 1 4 8 | 3 1 4 4 4', MAJ), L34('3 1 4 4 4 | 12 r4', MAJ)
    for b in (0, 4):
        k.t('tpt', b, A, 106, .85, -12); k.t('tpt', b + 2, B, 106, .85, -12)
    k.t('hrn', 4, A, 98, .9, -12); k.t('hrn', 6, B, 98, .9, -12)
    pr = ['G', 'C/G', 'G/D', 'C/D', 'G', 'C/D', 'G/D', 'G']
    k.b('trb', 0, pr, '{c}:7 r:1 {c2}:7 r:1', 84, .9); k.b('tub', 0, pr, '{r}:4 {q}:4 {r2}:4 {q2}:4', 98, .7)
    k.b('timp', 0, pr, '{r}:4 r:4 {r2}:4 r:4', 90, .7, 12)
    k.d('cax', range(4), {CAIXA: 'x..ox.oox..ox.oo'}, -6); k.d('cax', range(4, 8), {CAIXA: 'x..o..oox..o..oo'}, -6)
    k.af(8, ['tpt', 'hrn', 'trb', 'tub', 'timp', 'cax'])


@clip('Bedreiging', TH, 'De lange noot een halve toon lager en de D een halve toon hoger. Je herkent haar, maar er klopt iets niet.')
def dreiging():
    k = K('dreiging', 76, [('low', 49, 104, 50, 'ds'), ('hrn', 60, 96, 76, 'ds'), ('kor', 52, 74, 64, 'ds'), ('bass', 33, 80, 64, 'ds'), ('timp', 47, 104, 60, 'ds'), ('bom', 127, 92, 64, 'drum')])
    A = T9('2 2 2 10 | 2 2 2 4 6', DUI)
    k.t('low', 0, A, 104, .97, -12); k.t('hrn', 2, A, 104, .97, -12); k.t('low', 2, A, 92, .97, -24)
    k.m('kor', 0, 'r:8 E4+G4:8 r:8 D#4+F#4:8 E4+G4:16 D#4+A4:10 E4+G4:6', 84, .97)
    k.m('bass', 0, 'E2:16 E2:10 E2:6 E2:16 F2:10 E2:6', 96, .95)
    for b in range(4): k.m('timp', b, 'E2:2 r:4 E2:2 r:8' if b % 2 == 0 else 'E2:1 E2:1 r:8 E2:2 r:4', 92, .8)
    k.d('bom', range(4), {SBOM: 'X.......o.......'})
    k.af(4, ['low', 'hrn', 'kor', 'timp', 'bass', 'bom'], 2)


@clip('Tempel', TH, 'Half zo snel, als een koraal: orgel en koor, met onder bijna elke noot een eigen akkoord.')
def tempel():
    k = K('tempel', 92, [('org', 17, 78, 64, 'ds'), ('kor', 52, 58, 54, 'ds'), ('str', 48, 50, 76, 'ds'), ('ped', 17, 54, 64, 'ds')])
    A, B = T9('4 4 4 20 | 4 4 4 8 12'), L34('4 4 4 12 8 | 24 r8')
    k.t('org', 0, A, 92, .98); k.t('org', 4, B, 92, .98); k.t('kor', 4, B, 92, .98, -12)
    k.m('kor', 0, 'G4:4 G4:4 B4:4 G4:12 F#4:8 E4:4 E4:4 C4:4 F#4:8 G4:12', 84, .98)
    k.m('str', 0, 'E4:12 D4:12 D4:8 C4:8 A3:4 A3:8 B3:12 E4:12 C4:12 F#4:8 G4:24 r:8', 84, .98)
    k.m('ped', 0, 'E3:8 E3:4 G2:12 B2:8 C3:4 C3:4 A2:4 D3:8 E3:12 E3:12 C3:12 D3:8 E3:24 r:8', 88, .98)
    k.af(8, ['org', 'kor', 'ped', 'str'], 2.4)


# ------------------------------------------------------------------------------------------------ galop
@clip('Kabbelend water', GG, 'De noten rustig en doorklinkend, zonder trommels. De galop verdwijnt en wordt een golf. Voor een lagune of een bron.')
def water():
    k = K('water', 80, [('v1', 11, 92, 44, 'ds'), ('v2', 108, 100, 84, 'ds'), ('str', 48, 48, 64, 'ds'), ('kor', 52, 40, 64, 'ds'), ('bass', 33, 70, 64, 'ds')])
    k.hk('v1', 'v2', 0, None, 88, 2, 12); k.hk('v1', 'v2', 2, GA(True), 88, 2, 12)
    k.m('str', 0, 'G4:8 F#4:8 E4:8 F#4:8 B4:8 A4:8 G4:16', 80, .98); k.m('kor', 2, 'E4:8 F#4:8 E4:8 B3:8', 80, .98)
    k.m('bass', 0, 'E2:8 D2:8 C2:8 B1:8 E2:8 D2:8 C2:8 E2:8', 90, .95)
    k.af(4, ['v1', 'v2', 'str', 'bass', 'kor'], 2.4)


@clip('Samba', GG, 'De marimba speelt het stukje tussen de trommels. Daarna valt de trombone in met de hoogste noten van elke golf.')
def samba():
    k = K('samba', 104, [('ma', 12, 116, 74, 'ds'), ('mb', 12, 116, 54, 'ds'), ('trb', 57, 82, 50, 'ds'), ('cav', 27, 92, 92, 'ds'), ('bass', 33, 92, 64, 'ds'),
                         ('sur', 127, 120, 64, 'drum'), ('tam', 127, 82, 84, 'drum'), ('cax', 122, 44, 70, 'psg')])
    for b, s in ((1, 0), (3, 0), (5, 0), (7, 1)): k.hk('ma', 'mb', b, GA(s), 100, 1.4, 12)
    k.m('trb', 5, 'r:3 B3:5 r:4 D4:4 r:5 E4:7 r:4 r:3 B3:5 r:4 D4:4 r:5 E4:3 r:4 E4:4', 96, .9)
    k.b('cav', 1, (PG * 4)[:7] + ['C/Em'], 'r:2 {r}:1 r:3 {r}:1 r:3 {r2}:1 r:3 {r2}:1 r:1', 92, .8, 24)
    k.b('bass', 1, (PG * 4)[:7] + ['C/Em'], '{r}:3 {r}:1 {q}:4 {r2}:3 {r2}:1 {q2}:4', 100, .8)
    k.d('sur', range(9), {SUR_H: 'o.......o.......', SUR_L: '....X.......X..o'}); k.d('tam', range(9), {TAMB: 'x.x.xx.x.x.xx.x.'})
    k.d('cax', range(9), {CAIXA: 'xooxooxoxooxooxo'}, -12)
    k.af(9, ['ma', 'mb', 'sur', 'trb', 'bass', 'tam', 'cav'])


@clip('Joropo (Venezuela)', GG, 'In drieën. De golven vallen nu steeds op een andere plek in de maat, daardoor blijft het draaien.')
def joropo():
    k = K('joropo', 208, [('a1', 25, 127, 78, 'ds'), ('a2', 25, 127, 50, 'ds'), ('cua', 23, 68, 88, 'ds'), ('bass', 33, 84, 64, 'ds'), ('mrc', 127, 82, 84, 'drum'), ('caj', 127, 76, 54, 'drum')], bl=12)
    X = GA().replace(':1', ':2') + ' E4:8'                                          # 64 + 8 = zes maten van twaalf
    pr = ['Em', 'Em', 'G', 'Am', 'C', 'B7'] * 2 + ['Em']; pr[5] = pr[11] = 'Em'
    k.hk('a1', 'a2', 0, X, 108, 1, 12)
    k.g('a1', 6, ' '.join(X.split()), 108, .95, 12)
    k.m('a1', 12, 'E5:8 r:4', 100)
    for b, c in enumerate(pr):
        r, q = BA[c].split(); k.m('bass', b, '%s:4 r:4 %s:4' % (r, q), 108, .8)
        k.m('cua', b, 'r:2 {0}:2 {0}:2 r:2 {0}:2 {0}:2'.format({'Em': 'E4', 'Am': 'A3', 'B7': 'B3', 'G': 'G4', 'C': 'C4'}[c]), 84, .6)
    k.d('mrc', range(13), {SHAKER: 'x.o.o.x.o.o.'}); k.d('caj', range(13), {CAJ_B: 'x...........', CAJ_S: '....o...x...'})
    k.af(13, ['a1', 'a2', 'bass', 'mrc', 'cua', 'caj'], 1.2)


@clip('Achtervolging', GG, 'Felle strijkers op hoog tempo, koper hakt lang-kort-kort eronder. De laatste vier noten duwen je steeds terug naar het begin.')
def jacht():
    k = K('jacht', 152, [('s1', 49, 112, 50, 'ds'), ('s2', 49, 112, 78, 'ds'), ('hrn', 60, 82, 64, 'ds'), ('trb', 57, 66, 64, 'ds'), ('bass', 33, 96, 64, 'ds'), ('timp', 47, 96, 60, 'ds'), ('bom', 127, 92, 64, 'drum'), ('cax', 122, 44, 70, 'psg')])
    for b in (0, 2, 4, 6): k.hk('s1', 's2', b, GA(b == 6), 104, 1.1, 12 if b >= 4 else 0)
    pr = (PG * 4)[:7] + ['C/Em']
    k.b('bass', 0, pr, ' '.join(['{r}:2 {r}:1 {r}:1'] * 2 + ['{r2}:2 {r2}:1 {r2}:1'] * 2), 100, .7)
    for q, v in (('hrn', 96), ('trb', 90)): k.b(q, 4, pr[4:], '{q}:2 {q}:1 {q}:1 r:4 {q2}:2 {q2}:1 {q2}:1 r:4' if q == 'hrn' else '{r}:2 {r}:1 {r}:1 r:4 {r2}:2 {r2}:1 {r2}:1 r:4', v, .7, 12)
    k.b('timp', 0, pr, '{r}:4 r:4 {r2}:4 r:4', 100, .7, 12)
    k.d('bom', range(8), {SBOM: 'X.....x.X.....x.'}); k.d('cax', range(8), {CAIXA: 'x.oox.oox.oox.oo'}, -6)
    k.af(8, ['s1', 's2', 'bass', 'timp', 'bom', 'trb', 'hrn'], 1.2)


@clip('Funk', GG, 'Het stukje als baslijn, in het lang-kort-kort van de snaren. Zelfde noten, twee keer zo weinig haast.')
def funk():
    k = K('funk', 104, [('b1', 33, 127, 64, 'ds'), ('gtr', 22, 72, 88, 'ds'), ('rho', 5, 38, 44, 'ds'), ('tpt', 56, 112, 74, 'ds'), ('trb', 57, 96, 54, 'ds'), ('kit', 127, 104, 64, 'drum'), ('hat', 122, 40, 80, 'psg')])
    it = [n[:-1] + str(int(n[-1]) - 2) for n in GAL]
    lijn = ' '.join('%s:%d' % (n, (2, 1, 1)[i % 3]) for i, n in enumerate(it[:30]))  # 30 noten = tien keer lang-kort-kort
    k.g('b1', 0, lijn + ' F#2:4 D#2:4 E2:16', 112, .8); k.g('b1', 4, lijn + ' F#2:4 D#2:4 E2:16', 112, .8)
    for b in range(8):
        k.m('gtr', b, 'r:4 G4+B4:1 r:5 G4+B4:1 r:1 G4+B4:1 r:3', 92, .6)
        if b % 4 != 3: k.m('rho', b, 'r:2 D4+G4+B4:6 r:8', 84, .9)
    for b in (3, 7): k.g('tpt', b, 'r:4 E4:1 G4:1 A4:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:3 r:1', 102, .8); k.g('trb', b, 'r:4 E3:1 G3:1 A3:1 B3:1 A3:1 G3:1 E3:1 D3:1 E3:3 r:1', 96, .8)
    k.d('kit', range(8), {KICK: 'X......o..X.....', SNARE: '....X.......X..o'}); k.d('hat', range(8), {HAT: 'x.xxx.xxx.xxx.xx'})
    k.af(8, ['b1', 'kit', 'tpt', 'trb', 'gtr', 'rho'], 1.2)


@clip('Oude spelcomputer', GG, 'Alleen piepjes, met een echo erachteraan. Loopjes als deze klinken op oude hardware meteen thuis.')
def arcade():
    k = K('arcade', 138, [('sq', 82, 92, 80, 'psg'), ('ec', 80, 44, 48, 'psg'), ('bass', 38, 74, 64, 'ds'), ('pl', 87, 32, 64, 'ds'), ('kit', 127, 92, 64, 'drum'), ('hat', 122, 44, 64, 'psg')])
    for b in (0, 2, 4, 6):
        s = GA(b == 6); k.g('sq', b, s, 100, .8, 12)
        x = s.split(); k.m('ec', b, 'r:2 ' + ' '.join(x[:-2] if b != 6 else x[:-1] + ['E4:2']), 84, .7, 12)
    pr = (PG * 4)[:7] + ['C/Em']
    k.b('bass', 0, pr, '{r}:2 {r}:1 {r}:1 {r}:2 {r}:1 {r}:1 {r2}:2 {r2}:1 {r2}:1 {r2}:2 {r2}:1 {r2}:1', 100, .7)
    k.b('pl', 4, pr[4:], 'r:2 {c}:2 r:2 {c}:2 r:2 {c2}:2 r:2 {c2}:2', 80, .6, 12)
    k.d('kit', range(8), {KICK: 'X.......X.......', SNARE: '....X.......X...'}); k.d('hat', range(8), {HAT: 'x.oox.oox.oox.oo'})
    k.af(8, ['bass', 'kit', 'pl'], 1.2)


# ------------------------------------------------------------------------------------------------ allebei
@clip('Over elkaar, eigen klank', BE, 'Haar eigen instrumenten: eerst alleen het galopstukje op panfluiten, dan haar thema er op de quena overheen.')
def samen():
    k = K('samen', 120, [('z1', 75, 84, 40, 'ds'), ('z2', 75, 84, 88, 'ds'), ('q1', 73, 118, 64, 'ds'), ('q2', 73, 118, 64, 'ds'), ('cha', 26, 52, 84, 'ds'), ('bass', 33, 92, 64, 'ds'), ('bom', 127, 92, 64, 'drum')])
    for b in (0, 2, 4): k.hk('z1', 'z2', b, GA(b == 4), 88, 1.1, 12)
    hoe(k, 'q1', 'q2', 2, T9('2 2 2 10 | 2 2 2 4 6'), 108); hoe(k, 'q1', 'q2', 4, L34('2 2 2 6 4 | 14 r2'), 108)
    pr = PG * 2 + ['Em/G', 'C/Em']
    for b, c in enumerate(pr):
        x, y = c.split('/'); f = {'Em': 'E4', 'D': 'D4', 'C': 'C4', 'B7': 'B3', 'G': 'G4'}
        k.m('cha', b, '{0}:2 {0}:1 {0}:1 {0}:2 {0}:1 {0}:1 {1}:2 {1}:1 {1}:1 {1}:2 {1}:1 {1}:1'.format(f[x], f[y]), 84, .7)
    k.b('bass', 0, pr, '{r}:4 {q}:4 {r2}:4 {q2}:4', 98, .8)
    k.d('bom', range(6), {BOMBO: 'X...o...X...o...', ARO: '..o...oo..o...oo'})
    k.af(6, ['q1', 'q2', 'z1', 'z2', 'bass', 'bom', 'cha'], 2)


def hoe(k, p1, p2, b, text, vel, tr=0):
    """thema om de beurt over twee partijen met dezelfde klank, zodat de noten in elkaar overlopen."""
    x = 0.0; k.tag = 1; i = 0
    for tok in text.split():
        nm, d = tok.split(':'); d = float(d)
        if nm != 'r': k.n((p1, p2)[i % 2], b + int(x // k.bl), x % k.bl, d * .96, p(nm) + tr, vel + (5 if x % 4 == 0 else 0)); i += 1
        x += d
    k.tag = 0


@clip('Route overdag', BE, 'Dezelfde noten als het origineel, maar met vrolijke akkoorden eronder (G en C). Aan de melodie is niets veranderd.')
def route():
    k = K('route', 132, [('n1', 22, 62, 84, 'ds'), ('n2', 25, 74, 44, 'ds'), ('tpt', 56, 108, 60, 'ds'), ('str', 48, 74, 64, 'ds'), ('bass', 33, 102, 64, 'ds'), ('kit', 127, 80, 64, 'drum'), ('hat', 122, 36, 80, 'psg')])
    for b in (0, 2, 4, 6): k.hk('n1', 'n2', b, ' '.join(GA().split()[:28]) + ' B3:1 D4:1 G4:2' if b < 6 else GA(True), 84, 1.5, 0)
    k.t('tpt', 0, T9('2 2 2 8 r2 | 2 2 2 4 6'), 104, .9, -12); k.t('tpt', 2, L34('2 2 2 6 4 | 12 r4'), 104, .9, -12)
    for q, o, v in (('tpt', -12, 104), ('str', 0, 96)): k.t(q, 4, T9('2 2 2 8 r2 | 2 2 2 4 6'), v, .92, o); k.t(q, 6, L34('2 2 2 6 4 | 12 r4'), v, .92, o)
    pr = ['G', 'C', 'G', 'C', 'G', 'C', 'G/D', 'C']
    k.b('bass', 0, pr, '{r}:3 {r}:1 {q}:4 {r2}:3 {r2}:1 {q2}:4', 102, .8)
    k.d('kit', range(8), {KICK: 'X.....o.X.......', SNARE: '....x.......x...'}, -4); k.d('hat', range(8), {HAT: 'x.oox.oox.oox.oo'})
    k.af(8, ['tpt', 'str', 'n1', 'n2', 'bass', 'kit'])


@clip('Metal', BE, 'Lang-kort-kort is ook het bekendste gitaarritme van de metal. De gitaren doen dus haar galop, hoorn en strijkers haar thema.')
def metal():
    k = K('metal', 152, [('gl', 34, 104, 34, 'ds'), ('gr', 34, 104, 94, 'ds'), ('hrn', 60, 108, 56, 'ds'), ('str', 49, 92, 72, 'ds'), ('ld', 29, 88, 64, 'ds'), ('ld2', 29, 88, 64, 'ds'), ('bass', 33, 92, 64, 'ds'), ('kit', 127, 104, 64, 'drum'), ('hat', 122, 36, 80, 'psg')])
    k.hk('ld', 'ld2', 0, GA().rsplit(' ', 1)[0] + ' D#4:0.5 r:0.5', 100, .95, 0)
    pr = PG + ['Em', 'C', 'G', 'C/D', 'Em', 'Am', 'C', 'Em']
    R = ' '.join(['{r}:2 {r}:1 {r}:1'] * 2 + ['{r2}:2 {r2}:1 {r2}:1'] * 2)
    for q in ('gl', 'gr'): k.b(q, 0, pr, R, 104, .75, 12)
    BP = '{r}:2 r:2 {r}:2 r:2 {r2}:2 r:2 {r2}:2 r:2'
    k.b('bass', 0, pr[:2], BP, 104, .8); k.b('bass', 2, ['Em'], 'r:4 {r}:2 r:2 {r2}:2 r:2 {r2}:2 r:2', 104, .8); k.b('bass', 3, pr[3:], BP, 104, .8)
    for b in (2, 6):
        for q, o, v in (('hrn', -12, 108), ('str', 0, 100)):
            k.t(q, b, T9('2 2 2 10 | 2 2 2 4 6'), v, .95, o); k.t(q, b + 2, L34('2 2 2 6 4 | 14 r2'), v, .95, o)
    k.d('kit', range(10), {RKICK: 'X.xx..xxX.xx..xx', RSNARE: '....X.......X...'}); k.d('hat', range(10), {HAT_O: 'x...x...x...x...'})
    k.d('kit', [0, 6], {CRASH: 'x...............'})
    k.af(10, ['hrn', 'str', 'ld', 'ld2', 'kit', 'gl', 'gr', 'bass'], 1.4)


@clip('Techno', BE, 'Het galopstukje als machientje dat blijft draaien, haar thema er half zo snel overheen.')
def techno():
    k = K('techno', 132, [('p1', 87, 68, 44, 'ds'), ('p2', 87, 68, 84, 'ds'), ('saw', 81, 88, 64, 'ds'), ('sub', 38, 78, 64, 'ds'), ('kick', 127, 112, 64, 'drum'), ('clp', 127, 70, 64, 'drum'), ('hat', 122, 44, 80, 'psg')])
    for b in (0, 2, 4, 6, 8): k.hk('p1', 'p2', b, GA(b == 8), 90, 1.1, 0 if b < 6 else 12)
    k.t('saw', 2, T9('4 4 4 20 | 4 4 4 8 12'), 98, .95); k.t('saw', 6, L34('4 4 4 12 8 | 28 r4'), 98, .95)
    pr = PG * 4 + ['Em/D', 'C/Em']
    k.b('sub', 0, pr, 'r:2 {r}:2 r:2 {r}:2 r:2 {r2}:2 r:2 {r2}:2', 104, .8)
    k.d('kick', range(10), {TUM: 'X...X...X...X...'}, 0, .8); k.d('clp', range(2, 10), {CLAP: '....x.......x...'}); k.d('hat', range(2, 10), {HAT_O: '..x...x...x...x.'})
    k.af(10, ['p1', 'p2', 'saw', 'kick', 'sub', 'clp'], 1.6)


@clip('Diep in de jungle', BE, 'Haar thema ligt laag en traag onderin op hoorn. Het galopstukje druppelt er hoog overheen, zonder dat iemand het aankondigt.')
def jungle():
    k = K('jungle', 88, [('ka', 108, 92, 84, 'ds'), ('kb', 12, 80, 44, 'ds'), ('hrn', 60, 104, 60, 'ds'), ('kor', 52, 40, 64, 'ds'), ('bass', 33, 70, 64, 'ds'), ('tum', 127, 78, 54, 'drum'), ('shk', 127, 52, 88, 'drum')])
    for b in (0, 2, 4, 6): k.hk('ka', 'kb', b, GA(b == 6), 80, 1.6, 12 if b in (2, 6) else 0)
    k.t('hrn', 1, T9('4 4 4 20 | 4 4 4 8 12'), 100, .98, -12)
    k.m('kor', 4, 'E4+G4:16 G4+B4:16 E4+G4:16 E4+G4:12 r:4', 80, .97)
    k.m('bass', 0, 'E2:16 E2:16 E2:16 C2:16 E2:16 C2:16 A1:16 E2:12 r:4', 88, .95)
    k.d('tum', range(8), {TUMBA: 'x.........o.....', CONGA_O: '......o.......x.'}); k.d('shk', range(8), {SHAKER: 'x..o..x...o.x...'})
    k.af(8, ['hrn', 'ka', 'kb', 'bass', 'kor', 'tum', 'shk'], 2)


@clip('Samengesmolten', BE, 'De negen noten van haar thema, gespeeld in het lang-kort-kort van de galop. Het hele thema past dan in één maat.')
def smelt():
    k = K('smelt', 112, [('cha', 25, 127, 80, 'ds'), ('q', 73, 104, 56, 'ds'), ('z', 75, 86, 40, 'ds'), ('str', 26, 48, 88, 'ds'), ('bass', 33, 102, 64, 'ds'), ('bom', 127, 100, 64, 'drum'), ('chj', 122, 40, 84, 'psg')])
    A, B = T9('2 1 1 4 2 1 1 2 2'), L34('2 1 1 4 4 4')
    for b in range(0, 8, 2):
        k.t('cha', b, A, 108, .95); k.t('cha', b + 1, A if b in (0, 4) else B, 108, .95)
        if b >= 2: k.t('q', b, A, 100, .92); k.t('q', b + 1, A if b == 4 else B, 100, .92)
        if b >= 4: k.t('z', b, A, 90, .85, -12); k.t('z', b + 1, A if b == 4 else B, 90, .85, -12)
    pr = ['Em', 'C/Em', 'Em', 'G/C', 'Am/Em', 'C/Em', 'G/Em', 'C/Em']
    f = {'Em': 'E4', 'D': 'D4', 'C': 'C4', 'G': 'G4', 'Am': 'A3'}
    for b, c in enumerate(pr):
        x, y = (c.split('/') * 2)[:2]; k.m('str', b, ('{0}:2 {0}:1 {0}:1 {0}:2 {0}:1 {0}:1 {1}:2 {1}:1 {1}:1 {1}:2 {1}:1 {1}:1' if b < 4 else '{0}:2 r:2 {0}:2 {0}:1 r:1 {1}:2 r:2 {1}:2 {1}:1 r:1').format(f[x], f[y]), 84, .7)
    k.b('bass', 0, pr, '{r}:4 {q}:4 {r2}:4 {q2}:4', 100, .8)
    k.d('bom', range(8), {BOMBO: 'X...x...X...x...', ARO: '..oo..oo..oo..oo'}); k.d('chj', range(4, 8), {SHAKER: 'x.oox.oox.oox.oo'})
    k.af(8, ['cha', 'q', 'z', 'bass', 'bom', 'str'], 1.8)

# ------------------------------------------------------------------------------------------------ trucjes
# Jordi (24 dec): "En doe daarnaast maar spelen met dingen waar je in de 9 noten een trucje gaat toepassen, bijv iets veranderen, wat
# motieven soms ook doen he". Steeds dezelfde aankleding: eerst twee maten origineel, dan de verandering, zodat alleen het trucje opvalt.
TR = 'Trucjes met de negen noten'
R0 = '2 2 2 10 | 2 2 2 4 6'


def truc(naam, stukken, pr, begin=2, bpm=112, extra=None, uitklank=2):
    """stukken = [(maat, partij, tekst, transpositie)] na de twee maten origineel op quena; pr = akkoorden per maat."""
    k = K(naam, bpm, [('q1', 73, 112, 60, 'ds'), ('q2', 73, 112, 60, 'ds'), ('v', 11, 96, 78, 'ds'), ('low', 60, 100, 54, 'ds'), ('gtr', 22, 66, 40, 'ds'), ('str', 48, 46, 88, 'ds'), ('bass', 33, 84, 64, 'ds'), ('bom', 127, 70, 64, 'drum')])
    if begin: hoe(k, 'q1', 'q2', 0, T9(R0), 104)
    for b, q, txt, tr in stukken:
        if q == 'q': hoe(k, 'q1', 'q2', b, txt, 104, tr)
        else: k.t(q, b, txt, 100, .96, tr)
    k.b('gtr', 0, pr, '{r}:2 {q}:2 {c}:4 {r2}:2 {q2}:2 {c2}:4', 80, .95, 0)
    k.b('bass', 0, pr, '{r}:8 {r2}:8', 90, .95)
    k.d('bom', range(len(pr)), {BOMBO: 'x.......x.......'})
    if extra: extra(k)
    k.af(len(pr), ['q1', 'q2', 'v', 'low', 'bass', 'gtr', 'str', 'bom'], uitklank)


CH.update({'E': 'E3+G#3+B3', 'F': 'F3+A3+C4', 'A': 'E3+A3+C#4', 'Cm': 'D#3+G3+C4', 'F#m': 'F#3+A3+C#4', 'Gm': 'D3+G3+A#3', 'C#m': 'E3+G#3+C#4'})
BA.update({'E': 'E2 B1', 'F': 'F2 C2', 'A': 'A1 E2', 'Cm': 'C2 G1', 'F#m': 'F#2 C#2', 'Gm': 'G1 D2', 'C#m': 'C#2 G#1'})


@clip('Ondersteboven', TR, 'Alles wat omhoog ging, gaat nu omlaag, en andersom. Het ritme blijft gelijk. Klinkt als haar spiegelbeeld of tegenpool.')
def spiegel():
    s = rijg('B5 G5 E5 B4 D5 E5 G5 A5 G5'.split(), R0)                                # diatonisch gespiegeld rond het Em-akkoord
    truc('spiegel', [(2, 'q', s, 0), (4, 'v', s, 0), (4, 'low', rijg('B4 E5 G5 B5 A5 G5 E5 D5 E5'.split(), R0), -12)], ['Em', 'C/Em', 'Em', 'G/Em', 'Em', 'G/Em'])


@clip('Achterstevoren', TR, 'De negen noten van achter naar voren. Je herkent de sfeer, niet meer de melodie. Handig als geheim, bijvoorbeeld in een raadsel.')
def terug():
    s = rijg('E5 D5 E5 G5 A5 B5 G5 E5 B4'.split(), '6 4 2 2 2 | 10 2 2 2')
    truc('terug', [(2, 'q', s, 0), (4, 'v', s, 0)], ['Em', 'C/Em', 'Em/D', 'G/Em', 'Em/D', 'G/Em'])


@clip('Eén noot anders: hoop', TR, 'Alleen de G wordt een G# (allebei de keren). Daarmee klapt mineur om naar majeur, terwijl al het andere gelijk blijft. Voor een moment waarop het goed komt.')
def hoop():
    s = rijg('B4 E5 G#5 B5 A5 G#5 E5 D5 E5'.split(), R0)
    truc('hoop', [(2, 'q', s, 0), (4, 'q', s, 0), (4, 'low', s, -12)], ['Em', 'C/Em', 'E', 'A/E', 'E', 'A/E'], extra=lambda k: k.m('str', 4, 'E4+G#4:16 E4+A4:8 E4+G#4:8', 80, .97))


@clip('Eén noot anders: twijfel', TR, 'De allerlaatste noot gaat niet terug naar huis, maar omlaag naar de B. De zin blijft een vraag. Voor een verhaal dat nog niet af is.')
def vraag():
    s = rijg('B4 E5 G5 B5 A5 G5 E5 D5 B4'.split(), R0)
    truc('vraag', [(2, 'q', s, 0), (4, 'v', s, 0)], ['Em', 'C/Em', 'Em', 'C/G', 'Em', 'C/B7'])


@clip('Afgebroken', TR, 'De laatste noot komt niet. Je oor vult hem zelf in. Werkt pas als mensen haar thema kennen, en dan juist heel sterk.')
def breek():
    s = 'B4:2 E5:2 G5:2 B5:10 A5:2 G5:2 E5:2 D5:4 r:6'
    k = K('breek', 104, [('q1', 73, 112, 60, 'ds'), ('q2', 73, 112, 60, 'ds'), ('v', 11, 100, 70, 'ds'), ('gtr', 22, 66, 40, 'ds'), ('str', 48, 50, 88, 'ds'), ('bass', 33, 84, 64, 'ds')])
    hoe(k, 'q1', 'q2', 0, T9(R0), 104); k.t('v', 2, s, 100, .96)
    k.b('gtr', 0, ['Em', 'C/Em', 'Em'], '{r}:2 {q}:2 {c}:4 {r2}:2 {q2}:2 {c2}:4', 80, .95); k.b('bass', 0, ['Em', 'C/Em', 'Em'], '{r}:8 {r2}:8', 90, .95)
    k.m('gtr', 3, 'C2:2 G2:2 C3+G3:4 r:8', 80); k.m('bass', 3, 'C2:6 B1:4 r:6', 90); k.m('str', 2, 'E4+G4:16 E4+G4:6 D4+F#4:4 r:6', 80, .97)
    k.af(4, ['q1', 'q2', 'v', 'gtr', 'bass', 'str'], 1.6)


@clip('Trap omhoog', TR, 'Dezelfde negen noten drie keer, elke keer een stap hoger. De spanning loopt vanzelf op. Goed voor de aanloop naar iets groots.')
def trap():
    truc('trap', [(2, 'q', T9(R0), 2), (2, 'low', T9(R0), -10), (4, 'q', T9(R0), 3), (4, 'low', T9(R0), -9), (4, 'v', T9(R0), 3)], ['Em', 'C/Em', 'F#m', 'D/F#m', 'Gm', 'D/Gm'],
         extra=lambda k: k.m('str', 2, 'F#4+A4:16 F#4+A4:16 G4+A#4:16 G4+A#4:16', 80, .97))


@clip('Canon', TR, 'De tweede stem begint een halve maat later met precies dezelfde noten. Dat past bijna overal, omdat haar thema bijna alleen noten uit een akkoord gebruikt.')
def canon():
    s = T9(R0)
    truc('canon', [(2, 'q', s + ' ' + s, 0), (2, 'v', 'r:8 ' + s + ' B4:2 E5:2 G5:2 B5:10 A5:2 G5:2 E5:4', 0), (4, 'low', s, -12)], ['Em', 'C/Em', 'Em', 'Em', 'Em', 'Em'])


@clip('Drie snelheden', TR, 'Vibrafoon dubbel zo snel, quena gewoon, hoorn half zo snel. Alles is haar thema, en toch klinkt het als een heel arrangement.')
def snel():
    s = T9(R0); v = T9('1 1 1 5 | 1 1 1 2 3')
    truc('snel', [(2, 'low', T9('4 4 4 20 | 4 4 4 8 12'), -12), (2, 'v', ' '.join([v] * 4), 0), (4, 'q', s, 0)], ['Em', 'C/Em', 'Em', 'Em', 'Em', 'C/Em'])


@clip('Lang wordt kort', TR, 'Dezelfde noten op dezelfde volgorde, maar de lange noten staan nu vooraan. Bijna een nieuwe melodie, en rustiger van karakter.')
def ruil():
    s = T9('6 4 4 2 | 6 2 4 2 2')
    truc('ruil', [(2, 'q', s, 0), (4, 'v', s, 0)], ['Em', 'C/Em', 'Em', 'Am/Em', 'C', 'Am/Em'])


@clip('Versierd', TR, 'De negen noten blijven staan, met kleine noten ertussen zoals een fluitist uit de Andes zou doen. Voor een tweede keer dat je haar hoort.')
def sier():
    s = 'B4:2 D5:1 E5:1 F#5:1 G5:1 B5:4 A5:1 B5:1 D6:1 B5:3 A5:1 B5:1 G5:1 A5:1 E5:1 G5:1 D5:2 B4:1 D5:1 E5:6'
    truc('sier', [(2, 'q', s, 0), (4, 'q', s, 0), (4, 'v', T9(R0), 0)], ['Em', 'C/Em', 'Em', 'C/Em', 'G', 'C/Em'])


@clip('Zelfde noten, ander licht', TR, 'Aan de melodie verandert niets. Alleen de akkoorden eronder: eerst haar eigen, dan warm (C en G), dan somber (A mineur en F).')
def licht():
    truc('licht', [(2, 'q', T9(R0), 0), (4, 'q', T9(R0), 0)], ['Em', 'C/Em', 'G', 'C', 'Am', 'F/Am'],
         extra=lambda k: k.m('str', 2, 'D4+G4:16 E4+G4:16 E4+A4:16 F4+A4:8 E4+A4:8', 80, .97))


@clip('Alleen het staartje', TR, 'Alleen de laatste vijf noten: A G E D E. Juist dit stuk maakt haar herkenbaar, dus misschien is dit genoeg als korte knipoog.')
def staart():
    s = 'A5:2 G5:2 E5:2 D5:4 E5:6'
    truc('staart', [(2, 'v', s, 0), (3, 'low', s, -12), (4, 'q', s, 0), (5, 'v', 'A5:1 G5:1 E5:1 D5:2 E5:11', 0)], ['Em', 'C/Em', 'C/Em', 'Am/Em', 'C/Em', 'Em'])


@clip('Andere hoogte, zelfde noten', TR, 'Elke noot blijft dezelfde letter, maar springt een octaaf omhoog of omlaag. Grillig en wijd, bijna onherkenbaar. Voor de ruimte of een droom.')
def sprong():
    s = rijg('B5 E5 G4 B5 A4 G5 E4 D5 E6'.split(), R0)
    truc('sprong', [(2, 'v', s, 0), (4, 'v', s, 0), (4, 'low', rijg('B3 E4 G4 B3 A3 G4 E3 D4 E4'.split(), R0), 0)], ['Em', 'C/Em', 'Em', 'C/Em', 'C', 'Am/Em'])


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    os.makedirs(UIT, exist_ok=True)
    fout = []
    for nm in sys.argv[1:] or CLIPS:
        try:
            CLIPS[nm][0]()
        except (SystemExit, AssertionError) as e:
            fout.append('%s: %s' % (nm, e))
    print('\n'.join('%-10s %.1f s' % x for x in DUUR.items()))
    print('FOUT:' if fout else 'alles past op de GBA', '\n'.join(fout))
