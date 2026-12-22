#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer. Ronde 15 (22 dec, standaard): intro 9a ("perfect!") + een gewoon
trainergevecht: elk deel twee lijnen, de tweede sluit net wat hoger af (zoals Johto en Emerald). Geen eindbaasklank.
Ronde 6 (argument `heel`): het hele nummer uit de intro gevormd.

Jordi over ronde 5: "Na de intro lijkt het een heel ander nummer te worden. Geef die intro eens een paar maten meer, je hebt
dan de percussie en die trompet, dan moet je eigenlijk nog een lijn percussie en dan de trompetten iets epischer, en dan komt de
hoofdmoot en probeer de rest van het nummer uit de intro te vormen." Ronde 5 was "te whimsical", "Banjo game muziek".
Bouwstenen, allemaal uit de goedgekeurde intro (ronde 4, eerste 4 maten ongewijzigd):
  X  het motief D D D - F E Eb D        G  de groove (bas in achtsten, drums, pauken, orgel op de offbeat, stoten)
  R  de loop van 16en omlaag en omhoog
Vorm (één tempo, geen tempowissel):
  intro 10  R | X | G G | tweede slagwerklijn 2 | trompetten in akkoorden op X 4
  A 8       hoofdthema = X twee keer zo langzaam (trompet) + strijkers
  A2 8      thema hoger verder op strijkers + hoorn
  B 8       breed, halve tijd: hoorn + strijkers, dan trompet + hoorn; het staartje F E Eb D keert terug
  C 8       niemand leidt: G met X laag in bas en trombone, tweede slagwerklijn eroverheen
  D 8       X op eigen snelheid gaat rond (trompet, strijkers, hoorn) + doorlopende orgellijn
  E 8       de epische trompetten uit de intro, thema hoog, en R als terugloop
Klanken: alleen die van de intro + trombone (geen xylofoon, pizzicato, accordeon of nylongitaar).
  624 MUS_FU_VS_TRAINER_A  188 bpm (tempo van de goedgekeurde intro)
  625 MUS_FU_VS_TRAINER_B  zelfde noten, 172 bpm (ook de intro)
Gebruik: python3 tools/grounded/fu_trainer_battle.py [a b] | heel"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, KICK, SNARE, CRASH, CONGA_S, CONGA_O, BONGO_H, BOMBO

CH = {
    'Dm': (2, (2, 5, 9)), 'Bb': (10, (10, 2, 5)), 'C': (0, (0, 4, 7)), 'A7': (9, (9, 1, 4, 7)),
    'Eb': (3, (3, 7, 10)), 'Gm': (7, (7, 10, 2)), 'F': (5, (5, 9, 0)),
}
TRACKS = [   # (naam, programma, volume, pan, soort); intro-instrumenten zoals ronde 4
    ('tpt', 56, 104, 70, 'ds'), ('tpt2', 56, 96, 88, 'ds'), ('horn', 60, 100, 58, 'ds'), ('trb', 57, 96, 46, 'ds'),
    ('str', 48, 96, 40, 'ds'), ('organ', 17, 72, 88, 'ds'), ('bass', 33, 114, 64, 'ds'),
    ('kit', 127, 100, 64, 'drum'), ('perc', 127, 76, 52, 'drum'), ('timp', 47, 96, 60, 'ds'), ('tom', 117, 88, 70, 'ds'),
    ('sqA', 4, 36, 84, 'psg'), ('sqB', 6, 30, 44, 'psg'), ('hat', 122, 32, 64, 'psg'),
]
ORDER = ['tpt', 'str', 'horn', 'tpt2', 'bass', 'kit', 'trb', 'timp', 'organ', 'tom', 'perc']

A_CH = ['Dm', 'Dm', 'Bb', 'C', 'Eb', 'Dm', 'Gm', 'A7']
A2_CH = ['Dm', 'C', 'Bb', 'F', 'Gm', 'Eb', 'A7', 'A7']
B_CH = ['Bb', 'C', 'Dm', 'Dm', 'Bb', 'C', 'F', 'A7']
C_CH = ['Dm', 'Dm', 'Eb', 'Eb', 'Dm', 'Dm', 'Bb', 'A7']
D_CH = ['Dm', 'C', 'Bb', 'A7', 'Dm', 'Eb', 'Gm', 'A7']
E_CH = ['Dm', 'Bb', 'Eb', 'A7', 'Dm', 'Bb', 'Gm', 'A7']

# hoofdthema: X (D D D - | F E Eb D) op halve snelheid, daarna in sequens
A_M1 = ['D5:4 D5:4 D5:8', 'F5:4 E5:2 Eb5:2 D5:8', 'F5:4 F5:4 F5:8', 'A5:4 G5:2 F5:2 G5:8',
        'Bb5:4 Bb5:4 Bb5:6 G5:2', 'A5:4 G5:2 F5:2 A5:8', 'D6:6 C6:2 Bb5:4 G5:4', 'A5:4 G5:2 F5:2 E5:4 C#5:4']
A_M2 = ['r:4 A4:2 Bb4:2 A4:2 G4:2 F4:2 E4:2', 'D4:4 A4:4 r:2 F4:2 A4:2 C5:2', 'D5:4 Bb4:4 r:2 C5:2 D5:2 C5:2',
        'C5:4 E4:4 E5:2 D5:2 C5:2 Bb4:2', 'G4:4 Bb4:4 Eb5:2 D5:2 C5:2 Bb4:2', 'A4:6 D5:2 F5:2 E5:2 D5:2 C5:2',
        'Bb4:2 A4:2 G4:2 A4:2 Bb4:4 D5:4', 'C#5:2 D5:2 E5:2 D5:2 C#5:2 Bb4:2 A4:4']
A2_M1 = ['A5:4 A5:4 A5:8', 'C6:4 Bb5:2 A5:2 G5:8', 'F5:4 F5:4 D6:8', 'C6:4 Bb5:2 A5:2 C6:8',
         'Bb5:4 Bb5:4 D6:8', 'Eb6:4 D6:2 C6:2 Bb5:8', 'A5:4 G5:4 C#6:8', 'E6:4 D6:2 C#6:2 A5:8']
A2_M2 = ['D4:6 E4:2 F4:4 A4:4', 'G4:6 E4:2 C4:4 E4:4', 'D4:2 F4:2 Bb4:6 A4:2 F4:4', 'A4:6 G4:2 F4:4 A4:4',
         'G4:2 A4:2 Bb4:6 A4:2 G4:4', 'G4:6 F4:2 Eb4:4 G4:4', 'C#4:4 E4:4 G4:6 F4:2', 'E4:4 G4:4 E4:2 F4:2 C#4:4']
B_M1 = ['D4:12 F4:4', 'E4:12 G4:4', 'A4:8 F4:2 E4:2 Eb4:2 D4:2', 'D4:12 r:4',                    # hoorn
        'D5:12 F5:4', 'G5:8 E5:4 G5:4', 'A5:8 C6:8', 'Bb5:4 A5:4 G5:4 E5:4']                     # trompet
B_M2 = ['F5:4 D5:4 Bb4:4 D5:4', 'G5:6 E5:2 C5:4 E5:4', 'F5:6 D5:2 r:4 A5:4', 'F5:4 E5:2 Eb5:2 D5:8',   # strijkers
        'F4:4 D4:4 Bb4:8', 'C5:6 Bb4:2 G4:8', 'F4:4 A4:4 C5:4 A4:4', 'E4:6 G4:2 C#5:4 A4:4']     # hoorn
D_M1 = [('tpt', 'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4'), ('str', 'E5:2 E5:2 E5:2 r:2 G5:2 F5:1 E5:1 C5:4'),
        ('horn', 'Bb4:2 Bb4:2 Bb4:2 r:2 D5:2 C5:1 Bb4:1 F4:4'), ('str', 'A5:2 A5:2 A5:2 r:2 C#6:2 Bb5:1 A5:1 G5:4'),
        ('tpt', 'F5:2 F5:2 F5:2 r:2 A5:2 G5:1 F5:1 D5:4'), ('str', 'G5:2 G5:2 G5:2 r:2 Bb5:2 A5:1 G5:1 Eb5:4'),
        ('tpt', 'Bb5:2 Bb5:2 Bb5:2 r:2 D6:2 C6:1 Bb5:1 G5:4'), ('tpt', 'A5:4 C#6:4 E6:8')]
D_M2 = ['r:4 A4:4 Bb4:4 A4:4', 'G4:6 C5:2 Bb4:4 G4:4', 'F4:4 D4:4 F4:4 D4:4', 'C#5:6 E5:2 D5:2 C#5:2 A4:4',
        'A4:4 D5:4 C5:4 A4:4', 'Bb4:6 C5:2 D5:4 Bb4:4', 'D5:4 Bb4:4 A4:4 D5:4', 'C#5:8 G4:4 A4:4']
# trompetten op X in akkoorden: (eerste trompet, tweede trompet, hoorn, trombone)
EPIC = [('A5:2 A5:2 A5:2 r:2 D6:2 C6:1 Bb5:1 A5:4', 'F5:2 F5:2 F5:2 r:2 A5:2 G5:1 G5:1 F5:4',
         'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4', 'A3:2 A3:2 A3:2 r:2 D4:4 A3:4'),
        ('Bb5:2 Bb5:2 Bb5:2 r:2 D6:6 C6:2', 'F5:2 F5:2 F5:2 r:2 Bb5:6 A5:2',
         'D5:2 D5:2 D5:2 r:2 F5:6 F5:2', 'Bb3:2 Bb3:2 Bb3:2 r:2 Bb3:8'),
        ('Bb5:2 Bb5:2 Bb5:2 r:2 Eb6:4 D6:2 C6:2', 'G5:2 G5:2 G5:2 r:2 G5:4 F5:2 Eb5:2',
         'Eb5:2 Eb5:2 Eb5:2 r:2 Bb4:4 Bb4:2 G4:2', 'Bb3:2 Bb3:2 Bb3:2 r:2 Eb4:8'),
        ('C#6:8 r:8', 'A5:8 r:8', 'E5:8 r:8', 'A3:8 r:8')]
E_STR = ['F4:4 A4:4 D5:4 F5:4', 'D5:6 C5:2 Bb4:4 F4:4', 'G4:4 Bb4:4 Eb5:4 G5:4']
RUN = ['D6', 'C#6', 'Bb5', 'A5', 'G5', 'F5', 'E5', 'D5', 'C#5', 'D5', 'E5', 'F5', 'G5', 'A5', 'Bb5', 'C#6']


# ---- ronde 10: elk deel = twee lijnen van 4 maten; lijn 2 herhaalt lijn 1 en sluit net wat hoger af (Jordi 22 dec) ----------
# Slot van de groovelijnen: lijn 1 A4 A4 A4 (trompet) / D4 (hoorn), lijn 2: (plek, trompet, hoorn). 9a: "perfect!"
SLOT = [(0, 'D5', 'F4'), (3, 'D5', 'F4'), (6, 'D5', 'F4')]


def lijnen(regel, slot):
    """regel = 4 maten, slot = laatste maat van lijn 2."""
    return regel + regel[:3] + [slot]


# A (ronde 11): alleen akkoordtonen, tweede stem in tertsen/sexten ("dissonant [...] vals" in ronde 10: E+G op Dm, A+C op Bb, G tegen C#)
R_A_CH = lijnen(['Dm', 'Dm', 'Bb', 'C'], 'A7')
R_A_M1 = lijnen(['D5:6 F5:6 D5:4', 'D5:2 D5:2 F5:4 A4:8', 'Bb4:6 D5:6 F5:4', 'E5:8 C5:8'], 'C#5:8 E5:8')
R_A_M2 = lijnen(['F5:6 A5:6 F5:4', 'F5:2 F5:2 A5:4 F5:4 D5:4', 'D5:6 F5:6 Bb5:4', 'G5:8 E5:4 G5:4'], 'E5:4 G5:4 A5:8')
# B: vraag laag (het intromotief op hoorn + trombone), antwoord hoog (strijkers)
R_B_CH = lijnen(['Dm', 'Dm', 'C', 'C'], 'A7')
R_B_LAAG = lijnen(['D4:2 D4:2 D4:2 r:2 F4:2 E4:1 Eb4:1 D4:4', '', 'C4:2 C4:2 C4:2 r:2 E4:2 D4:1 C#4:1 C4:4', ''], '')
R_B_HOOG = lijnen(['', 'A5:4 F5:2 G5:2 A5:8', '', 'G5:4 E5:2 F5:2 G5:8'], 'G5:4 A5:2 Bb5:2 C#6:8')
R_B_TPT = lijnen(['r:6 A4:2 D5:8', 'F5:6 D5:2 A4:4 D5:4', 'r:6 G4:2 C5:8', 'E5:6 C5:2 G4:4 C5:4'], 'E5:6 C#5:2 A4:4 E5:4')
# Ronde 13: na A en B telkens een NIEUWE melodie met een andere begeleiding, zoals Emerald en FRLG (tools/grounded/opbouw.py)
# C: strijkersduet, lange tonen; hoorn loopt ertussen
R_C_CH = lijnen(['Gm', 'F', 'Eb', 'Dm'], 'A7')
R_C_M1 = lijnen(['Bb4:8 D5:8', 'C5:12 A4:4', 'G4:8 Bb4:8', 'A4:16'], 'C#5:10 E5:6')
R_C_M2 = lijnen(['r:4 G4:4 D4:4 G4:4', 'F4:4 A4:4 F4:4 C4:4', 'r:4 Eb4:4 G4:4 Eb4:4', 'F4:4 D4:4 F4:4 D4:4'], 'E4:4 G4:4 A4:8')
# D: niemand leidt; basriff (halve tonen boven de grondtoon) + trombone, toms, stoten
R_D_CH = ['Dm', 'Dm', 'Dm', 'Dm', 'F', 'F', 'Gm', 'A7']
R_D_RIFF = [(0, 0, 3, 0, 5, 0, 3, 0), (0, 0, 7, 0, 5, 3, 0, -2)]
R_D_RIFF_MAJ = [(0, 0, 4, 0, 7, 0, 4, 0), (0, 0, 7, 0, 4, 7, 4, 0)]
# F: hoornmelodie, strijkers antwoorden in de gaten, blokgolf-achtsten
R_F_CH = lijnen(['Bb', 'F', 'Gm', 'Dm'], 'A7')
R_F_M1 = lijnen(['D4:6 F4:6 Bb4:4', 'A4:12 F4:4', 'G4:6 Bb4:6 G4:4', 'F4:12 r:4'], 'A4:6 C#5:10')
R_F_M2 = lijnen(['r:8 D5:4 F5:4', 'C5:8 r:8', 'r:8 D5:4 Bb4:4', 'A4:8 D5:8'], 'r:8 E5:8')

# G: climax voor de lus: het hoornmotief van F klimt per maat (Bb-C-Dm), dan de stoot uit de intro en een aanloop
R_G_CH = ['Bb', 'C', 'Dm', 'A7']
R_G_M1 = ['D4:6 F4:6 Bb4:4', 'E4:6 G4:6 C5:4', 'F4:6 A4:6 D5:4', 'E5:3 E5:3 E5:10']
R_G_M2 = ['F4:6 Bb4:6 D5:4', 'G4:6 C5:6 E5:4', 'A4:6 D5:6 F5:4', 'r:8 A4:1 C#5:1 E5:1 G5:1 A5:1 G5:1 A5:1 C#6:1']
R_G_M3 = ['Bb3:6 D4:6 F4:4', 'C4:6 E4:6 G4:4', 'D4:6 F4:6 A4:4', 'C#4:3 C#4:3 C#4:10']


def build(name, bpm, intro=None):
    a = Arr('vs_trainer_' + name, bpm, TRACKS)
    a.ccs['tpt'] += [(6 * BAR - 1, 7, 122)]                   # epische trompetten en alles daarna voller
    lead = {}

    def root(ch, lo=26):
        return place(CH[ch][0], lo)

    def tones(ch, lo):
        return sorted(place(t, lo) for t in CH[ch][1][:3])

    def mel(part, b, text, vel=108, shift=0, legato=0.92, who=True):
        if who:
            lead.setdefault(b, []).append(part)
        return a.line(part, b, text, vel=vel, shift=shift, legato=legato, accent=6)

    def comp(b, ch, pat=((2, 1), (6, 1), (10, 1), (14, 1)), part='organ', vel=74, lo=60, pick=(1, 2)):
        t = tones(ch, lo)
        if intro and b >= 10 and (b - 10) % 4 == 3:           # roffelmaat: de roffel krijgt de stemmen
            pat = [x for x in pat if x[0] < 8]
        for pos, ln in pat:
            for i in pick:
                a.n(part, b, pos, ln, t[i], vel)

    # ---- de groove van de intro (ronde 4), op elk akkoord ----------------------------------------------------------------
    def bass(b, ch, nxt, vel=100, leid=True):               # leid = halve toon boven de volgende grondtoon als laatste achtste
        r, t = root(ch), root(nxt)
        line = [r, r, r + 12, r, r + 7, r, r + (10 if ch == 'A7' else 12), t + 1 if leid and t + 1 != r else r + 7]
        for k, n in enumerate(line):
            a.n('bass', b, k * 2, 1.5, n, vel + (18 if k in (0, 4) else 0))

    def drive(b, fill=False, crash=False):
        drums(a, 'kit', b, [(0, 118), (3, 84), (8, 110), (10, 90)], KICK, ln=1)
        drums(a, 'kit', b, [(4, 112), (12, 112)], SNARE)
        if not fill:
            drums(a, 'kit', b, [(9, 38), (15, 46)], SNARE)
        else:
            for k, (pos, n) in enumerate(((8, 57), (10, 53), (11, 50), (12, 47))):
                if intro and b >= 10:                         # onder twee melodieën is geen stem vrij voor toms
                    a.n('kit', b, pos, 0.75, SNARE, 84 + k * 8) if pos != 12 else None
                else:
                    a.n('tom', b, pos, 0.9, n, 100 + k * 5)
            drums(a, 'kit', b, [(13, 100), (14, 110), (15, 120)], SNARE)
        if crash:
            a.n('kit', b, 0, 2, CRASH, 96)
        for k in range(8):
            a.n('hat', b, k * 2 + 1, 0.5, 88, 54 if k % 2 else 44)
        for pos, n, v in ((2, CONGA_S, 70), (6, CONGA_O, 90), (10, CONGA_S, 66), (14, CONGA_O, 84), (15, BONGO_H, 58)):
            if intro and b >= 10 and pos in (10, 14):
                continue
            a.n('perc', b, pos, 0.75, n, v)

    def half(b, fill=False):
        drums(a, 'kit', b, [(0, 112), (6, 84), (10, 92)], KICK, ln=1)
        drums(a, 'kit', b, [(8, 110)], SNARE)
        for pos in (2, 6, 10, 14):
            a.n('hat', b, pos, 0.5, 88, 48)
        a.n('perc', b, 0, 2, BOMBO, 96)
        if fill:
            for k, (pos, n) in enumerate(((10, 57), (11, 57), (12, 53), (13, 50), (14, 47), (15, 47))):
                a.n('tom', b, pos, 0.9, n, 92 + k * 6)

    def timp(b, ch, pat=((0, 0, 112), (8, 7, 96))):
        r = root(ch, 38)
        r = r - 12 if r > 49 else r
        for pos, iv, v in pat:
            a.n('timp', b, pos, 1, r + iv, v)

    def line2(b, ch, k, vel=0):
        """De tweede slagwerklijn: pauken en toms geven elkaar antwoord, mars-snare en bombo eronder."""
        timp(b, ch, [(q, iv, v + vel) for q, iv, v in ((0, 0, 118), (3, 0, 96), (6, 0, 108), (8, 7, 100), (11, 7, 92), (14, 0, 110))])
        for q, n, v in (((4, 57, 100), (5, 57, 88), (7, 53, 104), (12, 53, 100), (13, 50, 104), (15, 47, 112)) if k % 2 == 0 else
                        ((4, 57, 100), (5, 53, 92), (7, 50, 104), (10, 57, 100), (12, 53, 104), (13, 50, 108), (15, 47, 114))):
            a.n('tom', b, q, 0.9, n, v + vel)
        drums(a, 'perc', b, [(0, 116), (6, 100), (11, 92)] if not intro or k % 4 != 3 else [(6, 100), (11, 92)], BOMBO, ln=1.5)

    def march(b, v0, v1):
        for q in (0, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 14, 15):
            a.n('kit', b, q, 0.75, SNARE, v0 + (v1 - v0) * q // 15 + (14 if q % 4 == 0 else 0))

    def stabs(b, ch, pat, vel=96):
        t = tones(ch, 62)
        for pos in pat:
            a.n('tpt', b, pos, 1.2, t[2], vel)
            a.n('horn', b, pos, 1.2, t[0], vel - 6)

    def run(b, notes=RUN, vel=98, timpani=True):
        for j, nm in enumerate(notes):
            a.n('str', b, j, 0.9, p(nm), vel + j)
            if j % 2 == 0:
                a.n('organ', b, j, 0.9, p(nm) - 12, 80)
            if timpani:
                a.n('timp', b, j, 0.9, p('A1'), 60 + j * 3)

    def epic(b, k, v=112):
        for part, text, dv in zip(('tpt', 'tpt2', 'horn', 'trb'), EPIC[k], (0, -4, -22, -10)):
            mel(part, b, text, v + dv, legato=0.8, who=part == 'tpt')

    # ---- ronde 7: alleen de intro; het stuk van 2-4 s herhaalt ------------------------------------------------------------
    def motif(b, first=True):                                             # maat 2 van de goedgekeurde intro
        for part, sh, v in (('tpt', 0, 114), ('horn', -12, 108), ('str', 12, 100)):
            a.line(part, b, 'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4', vel=v, shift=sh, legato=0.7)
        for pos in ((2, 4, 12) if first else (0, 2, 4, 12)):
            a.n('timp', b, pos, 1, p('D2'), 112)
        drums(a, 'kit', b, [(0, 116), (2, 110), (4, 116), (12, 116)], KICK, ln=1)
        a.n('kit', b, 12, 2, CRASH, 96)

    def groove(b, second, fill=False, slot=False):                        # maat 3 / 4 van de goedgekeurde intro
        bass(b, 'Dm', 'Dm'); drive(b, fill=fill); timp(b, 'Dm')
        comp(b, 'Dm', vel=76)
        if slot:
            for q, hi, lo in SLOT:
                a.n('tpt', b, q, 1.2, p(hi), 96); a.n('horn', b, q, 1.2, p(lo), 90)
        elif second:
            stabs(b, 'Dm', (0, 3, 6))
        else:
            stabs(b, 'Bb', (12,)); stabs(b, 'C', (14,))

    def answer(b, k, in_motif=False):                                         # tweede slagwerklijn: toms antwoorden in de gaten van de drums
        if in_motif:                                          # in de rust na D D D
            a.n('tom', b, 6, 0.9, 53, 104); a.n('tom', b, 7, 0.9, 50, 108)
            return
        for q, n, v in (((2, 57, 96), (3, 57, 88), (6, 53, 104), (7, 53, 92)) if k % 2 == 0 else
                        ((9, 57, 96), (10, 53, 100), (11, 50, 104))):
            a.n('tom', b, q, 0.9, n, v)

    if intro:
        a.strict = True
        run(0, timpani=False)
        for j in range(15):
            a.n('timp', 0, j, 0.9, p('A1'), 60 + j * 3)
        a.n('kit', 0, 0, 2, CRASH, 100)
        motif(1)
        for k in range(4):                                    # groove (2 maten), een keer herhaald met de toms erbij
            groove(2 + k, k % 2 == 1, fill=k == 3, slot=k == 3)
            if k == 2:
                answer(4, 0)

        def onder(b, ch, nx, fill=False, leid=True, off=((2, 1), (6, 1), (10, 1), (14, 1))):   # de groove, licht: geen toms of bekkens
            bass(b, ch, nx, 96, leid)
            drums(a, 'kit', b, [(0, 112), (8, 104), (10, 86)], KICK, ln=1)
            drums(a, 'kit', b, [(4, 108), (12, 108)] + ([(8, 70), (10, 84), (13, 92), (14, 100), (15, 108)] if fill else [(15, 44)]), SNARE)
            for k in range(8):
                a.n('hat', b, k * 2 + 1, 0.5, 88, 54 if k % 2 else 44)
            a.n('perc', b, 2, 0.75, CONGA_S, 70); a.n('perc', b, 6, 0.75, CONGA_O, 88)
            timp(b, ch, ((0, 0, 96),))
            comp(b, ch, off, vel=70)

        def achtsten(b, ch, v=58, lo=60):                     # blokgolf: gebroken akkoord (PSG, kost geen stem)
            t = tones(ch, lo) + [tones(ch, lo)[0] + 12]
            for j in range(8):
                a.n('sqA', b, j * 2, 1.4, t[(0, 1, 2, 3, 2, 1, 2, 1)[j]], v + (12 if j % 4 == 0 else 0))

        def hats(b, v=48):
            for k in range(8):
                a.n('hat', b, k * 2 + 1, 0.5, 88, v if k % 2 else v - 8)

        delen = [('A', R_A_CH), ('B', R_B_CH), ('C', R_C_CH), ('D', R_D_CH), ('F', R_F_CH), ('G', R_G_CH)]
        ch_all = [c for _, x in delen for c in x] + ['Dm']
        for i, ch in enumerate(ch_all[:-1]):
            b, k, deel, nx = 6 + i, i % 8, delen[i // 8][0], ch_all[i + 1]
            if deel == 'A':                                   # lage lijn op hoorn: een trompet op A3-F4 komt verder niet voor en mengt niet (Jordi, ronde 14)
                mel('horn', b, R_A_M1[k], 78, -12); mel('str', b, R_A_M2[k], 104, -12)
                onder(b, ch, nx, fill=k == 7, leid=False)
            elif deel == 'B':
                for part, v in (('horn', 88), ('trb', 100)):
                    mel(part, b, R_B_LAAG[k], v, legato=0.8, who=part == 'horn' and k % 2 == 0)
                mel('str', b, R_B_HOOG[k], 112, who=k % 2 == 1)
                mel('tpt', b, R_B_TPT[k], 96)
                onder(b, ch, nx, fill=k == 7, leid=k != 7)
            elif deel == 'C':                                 # geen orgel, geen snare op 4: ruimte
                mel('str', b, R_C_M1[k], 114, legato=0.97); mel('horn', b, R_C_M2[k], 88)
                bass(b, ch, nx, 92, False)
                drums(a, 'kit', b, [(0, 104), (6, 72), (8, 98)], KICK, ln=1)
                drums(a, 'kit', b, [(12, 96)] if k < 7 else [(8, 70), (10, 84), (12, 92), (14, 100), (15, 108)], SNARE)
                hats(b, 44); timp(b, ch, ((0, 0, 100), (6, 0, 78)))
            elif deel == 'D':                                 # ronde 14: koper alleen als vaste stoot (0-3-6, zoals de intro), elke tweede maat
                rif = (R_D_RIFF if ch in ('Dm', 'Gm') else R_D_RIFF_MAJ)[k % 2]
                for j, iv in enumerate(rif):
                    a.n('bass', b, j * 2, 1.5, root(ch) + iv, 116 if j % 4 == 0 else 104)
                    a.n('sqB', b, j * 2, 1.2, place(CH[ch][0], 45) + iv, 104 if j % 4 == 0 else 90)
                    if k % 2 == 0 or j >= 4:                  # trombone speelt de hele riff mee, behalve waar de stoot valt
                        a.n('trb', b, j * 2, 1.2, place(CH[ch][0], 45) + iv, 100)
                timp(b, ch, [(0, 0, 112), (3, 0, 90), (6, 0, 102), (8, 7, 94), (11, 7, 86), (14, 0, 104)])   # elke maat dezelfde
                for q, n, v in ((4, 57, 94), (5, 57, 82), (12, 53, 94), (13, 50, 98)):
                    a.n('tom', b, q, 0.9, n, v)
                drums(a, 'perc', b, [(6, 100), (11, 92)], BOMBO, ln=1.5)
                drums(a, 'kit', b, [(0, 112), (8, 104)], KICK, ln=1); hats(b)
                if k % 2:
                    stabs(b, ch, (0, 3, 6), 98)
                    for q in (0, 3, 6):
                        a.n('trb', b, q, 1.2, tones(ch, 50)[1], 98)
                if k >= 4:
                    achtsten(b, ch, 62)
                    drums(a, 'kit', b, [(4, 100), (12, 104)] if k < 7 else [(4, 100), (8, 70), (10, 84), (12, 92), (14, 100), (15, 108)], SNARE)
            elif deel == 'G':                                 # climax: trompet erbij, slagwerk elke maat dichter
                mel('tpt', b, R_G_M1[k], 100 + 5 * k, legato=0.85); mel('str', b, R_G_M2[k], 104 + 5 * k)
                mel('horn', b, R_G_M3[k], 90 + 4 * k, legato=0.85)
                bass(b, ch, nx, 100 + 4 * k, False); achtsten(b, ch, 64 + 4 * k, 62)
                drums(a, 'kit', b, [(q, 112 if q % 8 == 0 else 96) for q in (0, 4, 8, 12)], KICK, ln=1)
                sn = [(4, 12), (4, 6, 12, 14), (2, 4, 6, 8, 10, 12, 14), range(8, 16)][k]
                drums(a, 'kit', b, [(q, (60 if k < 3 else 28) + 6 * k + (q * 4 if k == 3 else 28 if q % 8 == 4 else 0)) for q in sn], SNARE)
                if k < 3:
                    hats(b, 52); timp(b, ch, [((0, 0, 104), (12, 0, 88)), ((0, 0, 108), (6, 0, 90), (12, 0, 96)),
                                              ((0, 0, 112), (4, 0, 92), (8, 0, 104), (12, 0, 104))][k])
                else:
                    timp(b, ch, [(q, 0, 104) for q in (0, 3, 6)] + [(q, 0, 40 + q * 5) for q in (8, 9, 14, 15)])
            else:                                             # F: stampende kwarten eronder
                mel('horn', b, R_F_M1[k], 98, legato=0.95); mel('str', b, R_F_M2[k], 106)
                bass(b, ch, nx, 96, False); achtsten(b, ch, 60, 62)
                drums(a, 'kit', b, [(0, 110), (4, 88), (8, 104), (12, 88)], KICK, ln=1)
                drums(a, 'kit', b, [(4, 92), (12, 96)] + ([(13, 84), (14, 96), (15, 106)] if k == 7 else []), SNARE)
                hats(b); timp(b, ch, ((0, 0, 100), (12, 0, 84)))
        e = 6 + len(ch_all) - 1                               # de intro hoort niet in de lus (Jordi, ronde 13)
        a.build(6, e, ORDER)
        print('  ' + ', '.join('%s %.1f s' % (n, b * 240 / bpm) for n, b in
                               [(d[0], 6 + 8 * i) for i, d in enumerate(delen)] + [('loop', e)]))
        return

    # ---- intro 1-4: ronde 4, ongewijzigd ---------------------------------------------------------------------------------
        run(0)
        a.n('kit', 0, 0, 2, CRASH, 100)
        for part, sh, v in (('tpt', 0, 114), ('horn', -12, 108), ('str', 12, 100)):
            a.line(part, 1, 'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4', vel=v, shift=sh, legato=0.7)
        for pos in (0, 2, 4, 12):
            a.n('timp', 1, pos, 1, p('D2'), 112)
        drums(a, 'kit', 1, [(0, 116), (2, 110), (4, 116), (12, 116)], KICK, ln=1)
        a.n('kit', 1, 12, 2, CRASH, 96)
        for b in (2, 3):
            bass(b, 'Dm', 'Dm'); drive(b, fill=b == 3); timp(b, 'Dm'); comp(b, 'Dm', vel=76)
        stabs(2, 'Bb', (12,)); stabs(2, 'C', (14,)); stabs(3, 'Dm', (0, 3, 6))

        # ---- intro 5-6: tweede slagwerklijn over de doorlopende bas; hoorn zwelt laag aan ---------------------------------------
        for k, b in enumerate((4, 5)):
            bass(b, 'Dm', 'Dm')
            line2(b, 'Dm', k)
            march(b, 44 + k * 22, 64 + k * 40)
            drums(a, 'kit', b, [(0, 118), (6, 96), (8, 108)], KICK, ln=1)
            a.n('horn', b, 0, 15.6, p('D4') if k == 0 else p('F4'), 62 + k * 16)
            a.n('trb', b, 0, 15.6, p('D3') if k == 0 else p('A3'), 72 + k * 16)
        a.n('kit', 4, 0, 2, CRASH, 90)

        # ---- intro 7-10: de trompetten, episch: X in akkoorden, klimt Dm - Bb - Eb - A7, R omhoog naar het thema -----------------
        for k in range(4):
            b, ch = 6 + k, E_CH[k]
            epic(b, k)
            bass(b, ch, (E_CH + ['Dm'])[k + 1] if k < 3 else 'Dm')
            if k < 3:
                drive(b, crash=k == 0)
                timp(b, ch, ((0, 0, 118), (2, 0, 104), (4, 0, 112), (8, 0, 108), (14, 7, 96)))
                comp(b, ch, vel=70)
            else:
                drums(a, 'kit', b, [(0, 118)], KICK, ln=1)
                a.n('kit', b, 0, 2, CRASH, 100)
                for j in range(8):
                    a.n('str', b, 8 + j, 0.9, p(['A4', 'C#5', 'E5', 'G5', 'A5', 'Bb5', 'C#6', 'E6'][j]), 98 + j * 2)
                    a.n('timp', b, 8 + j, 0.9, p('A1'), 76 + j * 6)
                    a.n('kit', b, 8 + j, 0.75, SNARE, 76 + j * 6)

    A, A2, B, C, D, E, END = 10, 18, 26, 34, 42, 50, 58
    chords = A_CH + A2_CH + B_CH + C_CH + D_CH + E_CH

    def nxt(b):
        if intro and b == B - 1:
            return 'Dm'
        return chords[(b - A + 1) % len(chords)]

    # ---- A: hoofdthema (X op halve snelheid) op trompet, strijkers de tweede melodie; exact de groove van de intro -----------
    for k, ch in enumerate(A_CH):
        b = A + k
        mel('tpt', b, A_M1[k], 120)
        mel('horn', b, A_M1[k], 84, -12, who=False)           # trompet + hoorn in octaven, zoals X in de intro
        mel('str', b, A_M2[k], 122, legato=0.88)
        if k >= 4:                                            # tweede helft: akkoord eronder op trombone
            a.n('trb', b, 0, 7.4, tones(ch, 50)[1], 84); a.n('trb', b, 8, 7.4, tones(ch, 50)[2], 84)
        bass(b, ch, nxt(b)); drive(b, fill=k in (3, 7), crash=k == 0); comp(b, ch, vel=70)
        timp(b, ch, ((8, 7, 96),) if intro and k == 0 else ((0, 0, 112), (8, 7, 96)))
        if k in (1, 3):                                       # de stoten van intromaat 3-4, laag op trombone
            for q in (10, 12):
                a.n('trb', b, q, 1.2, tones(ch, 50)[1], 96)

    # ---- A2: thema hoger verder op strijkers, hoorn de tweede melodie, orgel gesyncopeerd; trompet alleen als stoot ---------------
    for k, ch in enumerate(A2_CH):
        b = A2 + k
        mel('str', b, A2_M1[k], 114)
        mel('horn', b, A2_M2[k], 92)
        bass(b, ch, nxt(b)); drive(b, fill=k in (3, 7), crash=k == 0); timp(b, ch, ((0, 0, 112), (6, 0, 88), (8, 7, 96)))
        comp(b, ch, ((3, 1), (6, 1), (11, 1), (14, 1)), 'organ', 74, 60)
        if k in (3, 7):
            for q in (8, 11, 14):
                a.n('tpt', b, q, 1.2, tones(ch, 62)[2], 98); a.n('trb', b, q, 1.2, tones(ch, 50)[1], 96)

    if intro:
        a.build(A, B, ORDER)
        return

    # ---- B: halve tijd, breed ------------------------------------------------------------------------------------------------
    for k, ch in enumerate(B_CH):
        b = B + k
        mel('horn' if k < 4 else 'tpt', b, B_M1[k], 94 if k < 4 else 114, legato=0.95)
        mel('str' if k < 4 else 'horn', b, B_M2[k], 106 if k < 4 else 88, legato=0.92)
        r, t = root(ch), tones(ch, 38)
        for q, n in ((0, r), (4, r + 7), (6, r + 12), (8, r), (12, r + 7), (14, root(nxt(b)) + 1)):
            a.n('bass', b, q, 3.4 if q in (0, 8) else 1.6, n, 108)
        half(b, fill=k in (3, 7)); timp(b, ch, ((0, 0, 108), (14, 0, 84)))
        if k >= 4:
            t = tones(ch, 57)
            for i in (0, 2):
                a.n('str', b, 0, 15, t[i], 62)
        for j in range(8):                                    # zachte blokgolf-achtsten: de beweging van de groove loopt door
            t = tones(ch, 62) + [tones(ch, 62)[0] + 12]
            a.n('sqB', b, j * 2, 1.4, t[(0, 2, 1, 2, 3, 2, 1, 2)[j]], 74 if j % 4 == 0 else 58)
    a.n('kit', B, 0, 2, CRASH, 88); a.n('kit', B + 4, 0, 2, CRASH, 84)

    # ---- C: niemand leidt: de percussie van de intro, X laag in bas en trombone, stoten eromheen --------------------------------
    for k, ch in enumerate(C_CH):
        b = C + k
        r = root(ch)
        if k % 2 == 0:                                        # X laag
            third = 3 if ch == 'Dm' else 4
            for q, l, iv in ((0, 1.4, 0), (2, 1.4, 0), (4, 1.4, 0), (8, 1.4, third), (10, .8, 2), (11, .8, 1), (12, 3, 0)):
                a.n('bass', b, q, l, r + iv, 116)
                a.n('trb', b, q, l, place(CH[ch][0], 50) + iv, 116)
                a.n('horn', b, q, l, place(CH[ch][0], 50) + iv, 96)
        else:
            bass(b, ch, nxt(b))
            stabs(b, ch, (0, 3, 6) if k in (1, 5) else (8, 11, 14), 98)
        line2(b, ch, k)
        if k < 4:
            drums(a, 'kit', b, [(0, 116), (8, 104)], KICK, ln=1)
            march(b, 34, 56)
        else:
            drums(a, 'kit', b, [(0, 118), (3, 84), (8, 110), (10, 90)], KICK, ln=1)
            drums(a, 'kit', b, [(4, 112), (12, 112)], SNARE)
            for j in range(8):
                a.n('hat', b, j * 2 + 1, 0.5, 88, 50)
            t = tones(ch, 62)                                 # R als blokgolf-figuur
            for j in range(16):
                a.n('sqA', b, j, 0.7, ([t[0] + 12, t[2], t[1], t[0]] * 2 + [t[0], t[1], t[2], t[0] + 12] * 2)[j], 76 if j % 4 == 0 else 60)
            comp(b, ch, vel=72)
    a.n('kit', C, 0, 2, CRASH, 96); a.n('kit', C + 4, 0, 2, CRASH, 84)
    for j in range(8):                                        # aanloop naar D
        a.n('str', C + 7, 8 + j, 0.9, p(['A4', 'C#5', 'E5', 'G5', 'A5', 'G5', 'E5', 'C#5'][j]), 96 + j * 2)

    # ---- D: X op eigen snelheid gaat per maat rond; orgel speelt de doorlopende tweede melodie ---------------------------------
    for k, ch in enumerate(D_CH):
        b = D + k
        part, text = D_M1[k]
        mel(part, b, text, 98 if part == 'horn' else 114, legato=0.8)
        mel('organ', b, D_M2[k], 122, legato=0.95)
        if k in (6, 7):
            mel('horn', b, text, 84, -12, 0.8, who=False)
        bass(b, ch, nxt(b)); drive(b, fill=k in (3, 7), crash=k == 0)
        timp(b, ch, ((0, 0, 116), (2, 0, 96), (4, 0, 108), (12, 7, 96)))
        t = tones(ch, 62) + [tones(ch, 62)[0] + 12]
        for j in range(8):
            a.n('sqB', b, j * 2, 1.4, t[(0, 2, 1, 2, 3, 2, 1, 2)[j]], 72 if j % 4 == 0 else 56)

    # ---- E: de epische trompetten uit de intro met strijkers ertegen; thema hoog; R loopt terug naar A --------------------------
    for k, ch in enumerate(E_CH):
        b = E + k
        if k < 4:
            epic(b, k, 114)
            if k < 3:
                mel('str', b, E_STR[k], 106)
            else:
                for j, nm in enumerate(['A4', 'C#5', 'E5', 'G5', 'A5', 'Bb5', 'C#6', 'E6']):
                    a.n('str', b, 8 + j, 0.9, p(nm), 98 + j * 2)
            bass(b, ch, nxt(b)); drive(b, fill=k == 3, crash=k == 0)
            timp(b, ch, ((0, 0, 118), (2, 0, 104), (4, 0, 112), (8, 0, 108), (14, 7, 96)))
        elif k < 7:
            m1 = ['D6:4 D6:4 D6:8', 'F6:4 E6:2 Eb6:2 D6:8', 'D6:4 C6:4 Bb5:8'][k - 4]
            mel('str', b, m1, 114); mel('tpt', b, m1, 104, -12, who=False)
            mel('horn', b, ['D4:4 F4:4 A4:8', 'Bb4:6 A4:2 F4:4 D4:4', 'G4:4 A4:4 D5:8'][k - 4], 94)
            bass(b, ch, nxt(b)); drive(b, crash=k == 4); timp(b, ch, ((0, 0, 116), (6, 0, 92), (8, 7, 104), (14, 0, 96)))
            comp(b, ch, vel=74)
        else:
            run(b)
            for q in (0, 4, 8, 12):
                a.n('bass', b, q, 3, root('A7') + (0, 7, 0, 4)[q // 4], 112)
            drums(a, 'kit', b, [(0, 118), (4, 100), (8, 108), (12, 112)], KICK, ln=1)
            for j in range(8):
                a.n('kit', b, 8 + j, 0.75, SNARE, 72 + j * 7)

    a.build(A, END, ORDER)
    s = lambda b: b * 240 / bpm
    print('  %d bpm; delen vanaf' % bpm, ', '.join('%s %.0f s' % (n, s(b)) for n, b in zip(
        ('slagwerk 2', 'trompetten', 'A', 'A2', 'B', 'C', 'D', 'E', 'loop'), (4, 6, A, A2, B, C, D, E, END))))
    print('  melodie per maat:', ' | '.join('+'.join(lead.get(b, ['-'])) for b in range(END)))


SONGS = {'a': (188, True)}                                    # ronde 10; song 625 = afgevallen slot B van ronde 9
HEEL = {'a': 188, 'b': 172}                                   # ronde 6: het hele nummer (argument `heel`)

if __name__ == '__main__':
    if 'heel' in sys.argv:
        for n in HEEL:
            build(n, HEEL[n])
    else:
        for n in (sys.argv[1:] or SONGS):
            build(n, *SONGS[n])
