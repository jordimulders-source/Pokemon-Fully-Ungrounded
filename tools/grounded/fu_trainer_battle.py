#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer, ronde 5 (22 dec, van scratch volgens docs/lessen/MUZIEK_MELODIE.md).

Ronde 1-4 zijn afgekeurd (docs/concept/muziek/TRAINER_BATTLE.md). Van ronde 4 blijft alleen de intro: "Alles tot 5 sec
is top". De rest was "veel te snel" en "elke keer dezelfde instrument die veel te lang dezelfde melodie aanhoudt".
Wat hier anders is (docs/concept/muziek/LAGEN_STUDIE.md: "Wederom is het 1 toon die de algemene melodie drijft"):
  - de loop is langzamer dan de intro (188): 141 bpm. De roffel aan het eind van de intro speelt achtste triolen; die
    zijn even lang als de 16en op 141, dus de puls loopt door terwijl de maat zwaarder wordt.
  - in A, B, D en E klinken steeds TWEE zelfstandige melodieën tegelijk (M1/M2), ongeveer even sterk, met een eigen ritme
    en register en zonder verdubbeling; ze verhuizen om de 4 maten naar andere instrumenten
  - C en X hebben geen leidende melodie (basriff, pauken en patronen die in elkaar grijpen)
  - de bas speelt overal een eigen riff; elk deel heeft een andere bezetting, ook in het slagwerk
  - het motief van de intro (D D D - F E Eb D) keert terug in C en als slotloop
Vorm: intro 4 | A 8 | B 8 | C 8 | D 8 | X 4 | E 8 = loop van 44 maten.
  624 MUS_FU_VS_TRAINER_A  loop op 141 bpm
  625 MUS_FU_VS_TRAINER_B  zelfde noten, loop op 160 bpm
Gebruik: python3 tools/grounded/fu_trainer_battle.py [a b]"""
import os, sys
import mido
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, CRASH, CONGA_S, CONGA_O, BOMBO, SHAKER
KICK, SNARE = 63, 64                                          # rock-kick en -snare (Emerald); intro: 36/37 zoals ronde 4

CH = {
    'Dm': (2, (2, 5, 9)), 'Bb': (10, (10, 2, 5)), 'C': (0, (0, 4, 7)), 'A7': (9, (9, 1, 4, 7)),
    'Eb': (3, (3, 7, 10)), 'Gm': (7, (7, 10, 2)), 'F': (5, (5, 9, 0)),
}
TRACKS = [   # (naam, programma, volume, pan, soort)
    ('tpt', 56, 104, 70, 'ds'), ('horn', 60, 100, 58, 'ds'), ('str', 48, 96, 40, 'ds'), ('piano', 0, 104, 78, 'ds'),
    ('acc', 17, 72, 88, 'ds'), ('xylo', 13, 100, 90, 'ds'), ('gtr', 29, 92, 72, 'ds'), ('nyl', 24, 112, 84, 'ds'),
    ('trb', 57, 92, 46, 'ds'), ('pizz', 45, 96, 88, 'ds'), ('bass', 33, 114, 64, 'ds'), ('kit', 127, 100, 64, 'drum'),
    ('timp', 47, 96, 60, 'ds'), ('tom', 117, 88, 70, 'ds'), ('sqA', 6, 30, 30, 'psg'), ('hat', 122, 32, 64, 'psg'),
]
ORDER = ['tpt', 'horn', 'str', 'acc', 'gtr', 'piano', 'bass', 'kit', 'timp', 'nyl', 'tom', 'trb', 'xylo', 'pizz']

A_CH = ['Dm', 'Bb', 'Eb', 'C', 'Gm', 'Dm', 'Eb', 'A7']
B_CH = ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Gm', 'A7']
C_CH = ['Dm', 'Dm', 'Eb', 'Eb', 'Dm', 'Dm', 'Bb', 'A7']
D_CH = ['Bb', 'C', 'Dm', 'Dm', 'Bb', 'C', 'Eb', 'A7']
X_CH = ['Dm', 'Dm', 'Bb', 'A7']
E_CH = ['Dm', 'Bb', 'C', 'A7', 'Dm', 'Eb', 'Gm', 'A7']

# M1 en M2 klinken tegelijk; elk los te zingen
A_M1 = ['D5:6 A4:6 F5:4', 'F5:2 D5:2 Bb4:4 D5:4 F5:4', 'G5:10 F5:2 Eb5:2 F5:2', 'E5:6 C5:2 G5:8',          # trompet
        'Bb5:6 A5:6 G5:4', 'F5:4 A5:4 D5:8', 'Eb5:4 G5:4 Bb5:6 C6:2', 'C#6:10 A5:2 E5:4']                  # strijkers
A_M2 = ['r:2 A4:2 F4:2 E4:2 D4:4 F4:2 G4:2', 'D4:2 F4:2 G4:2 F4:2 Bb4:2 A4:2 G4:2 A4:2',                   # strijkers
        'Bb4:4 G4:2 Eb4:2 F4:2 G4:2 Bb4:2 C5:2', 'C5:2 Bb4:2 G4:2 E4:2 r:2 C4:2 E4:2 G4:2',
        'D5:3 G4:3 Bb4:2 D5:2 C5:2 Bb4:2 A4:2', 'A4:3 D5:3 F4:2 r:2 A4:2 F4:2 E4:2',                       # xylofoon
        'G4:3 Bb4:3 Eb5:2 D5:2 Bb4:2 G4:2 F4:2', 'E4:3 A4:3 C#5:2 E5:2 C#5:2 A4:2 G4:2']
B_M1 = ['C6:4 A5:2 C6:2 F5:6 G5:2', 'E5:3 G5:3 C6:6 Bb5:2 A5:2', 'A5:3 F5:3 D5:4 r:2 F5:2 A5:2', 'Bb5:6 D6:2 F5:6 r:2',
        'C6:4 A5:2 C6:2 F6:6 E6:2', 'E6:3 D6:3 C6:6 G5:2 A5:2', 'Bb5:4 D6:4 G5:6 A5:2', 'C#6:10 r:6']      # accordeon, dan piano
B_M2 = ['r:4 F4:2 G4:2 A4:2 C5:2 A4:2 F4:2', 'G4:4 E4:2 C4:2 r:2 E4:2 G4:2 C5:2', 'D5:2 C5:2 A4:2 F4:2 A4:4 D5:2 C5:2',
        'Bb4:6 F4:2 D4:2 F4:2 Bb4:2 C5:2', 'A4:4 C5:4 r:2 F4:2 A4:2 C5:2', 'G4:6 E4:2 G4:2 C5:2 Bb4:2 G4:2',
        'D4:2 G4:2 Bb4:4 A4:2 G4:2 F4:2 E4:2', 'r:2 E4:2 A4:2 G4:2 E4:2 C#5:2 E5:2 G5:2']                  # nylongitaar, dan accordeon
D_M1 = ['D4:6 F4:2 Bb4:8', 'G4:6 E4:2 C5:8', 'A4:8 F4:4 G4:4', 'A4:12 r:4',                                # hoorn
        'Bb4:3 D5:3 F5:6 D5:2 F5:2', 'G5:3 E5:3 C5:6 D5:2 E5:2', 'G5:6 F5:2 Eb5:4 Bb4:4', 'C#5:4 E5:4 G5:4 E5:4']   # gitaar
D_M2 = ['F5:4 D5:2 F5:2 r:2 G5:2 F5:2 D5:2', 'E5:4 G5:4 r:2 C5:2 E5:2 G5:2', 'F5:2 A5:2 D6:6 C6:2 Bb5:2 G5:2',
        'F5:4 E5:2 D5:2 F5:4 A5:4',                                                                       # strijkers
        'r:8 D5:2 F5:2 Bb5:4', 'G5:2 r:6 E5:2 G5:2 C6:4', 'Bb5:4 G5:4 r:2 G5:2 Bb5:2 C6:2', 'A5:8 C#6:4 A5:4']       # trompet
E_M1 = ['D5:6 A4:6 F5:4', 'F5:2 D5:2 Bb4:4 D5:4 F5:4', 'G5:6 E5:6 C6:4', 'Bb5:4 A5:4 C#5:4 E5:4',          # trompet
        'F5:4 E5:2 D5:2 A5:8', 'Bb5:6 G5:2 Eb6:8', 'D6:4 Bb5:4 G5:4 D6:4']                                 # strijkers
E_M2 = ['r:2 A5:2 F5:2 E5:2 D5:4 F5:2 G5:2', 'D5:2 F5:2 G5:2 F5:2 Bb5:2 A5:2 G5:2 A5:2',                   # piano
        'C5:2 E5:2 G4:2 C5:2 E5:2 G5:2 E5:2 C5:2', 'C#5:2 E5:2 G5:2 E5:2 A5:2 G5:2 E5:2 C#5:2',
        'D4:2 F4:2 A4:4 r:2 C5:2 A4:2 F4:2', 'G4:4 Bb4:2 Eb4:2 G4:2 Bb4:2 C5:2 Bb4:2', 'G4:2 A4:2 Bb4:4 D5:4 C5:2 A4:2']  # hoorn

def build(name, loop_bpm):
    a = Arr('vs_trainer_' + name, loop_bpm, TRACKS)             # stemverdeler rekent met het looptempo
    a.start_bpm, a.tempo_changes = 188, [(4, loop_bpm)]
    # spoor 'acc': orgel in de intro (ronde 4), accordeon vanaf de loop
    a.extra['acc'] += [(4 * BAR - 1, mido.Message('program_change', program=21))]
    a.ccs['tpt'] += [(4 * BAR - 1, 7, 124)]                   # balans na solo-opnames uit de game (22 dec)
    a.ccs['acc'] += [(4 * BAR - 1, 7, 118), (4 * BAR - 1, 10, 50)]
    lead = {}                                                 # maat -> melodiedragers (voor het overzicht)

    def root(ch, lo=28):
        return place(CH[ch][0], lo)

    def tones(ch, lo):
        return sorted(place(t, lo) for t in CH[ch][1][:3])

    def mel(part, b, text, vel=108, shift=0, legato=0.92, who=True):
        if who:
            for k in range(int(sum(float(t.split(':')[1]) for t in text.split()) // 16) or 1):
                lead.setdefault(b + k, []).append(part)
        return a.line(part, b, text, vel=vel, shift=shift, legato=legato, accent=6)

    def chord(part, b, ch, hits, vel, lo, pick=(0, 1, 2)):
        t = tones(ch, lo)
        for pos, ln in hits:
            for i in pick:
                a.n(part, b, pos, ln, t[i], vel)

    def fig(part, b, ch, idx, vel, lo, step=1, ln=0.8, skip=()):
        """Ostinato: idx = akkoordtonen (3 = grondtoon + octaaf), herhaald tot de maat vol is."""
        t = tones(ch, lo)
        t += [n + 12 for n in t]
        for k in range(int(16 / step)):
            if k % len(idx) not in skip:
                a.n(part, b, k * step, ln * step, t[idx[k % len(idx)]], vel + (10 if k * step % 4 == 0 else 0))

    def bass(b, ch, pat, vel=108):
        for pos, ln, iv in pat:
            a.n('bass', b, pos, ln, root(ch) + iv, vel + (8 if pos == 0 else 0))

    def bass8(b, ch, steps, vel=106):
        """Doorlopende achtsten met een eigen lijn: r = grondtoon, t = terts, q = kwint, s = septiem, o = octaaf,
        n = nadering van beneden, - = rust."""
        t3 = (CH[ch][1][1] - CH[ch][0]) % 12
        iv = {'r': 0, 't': t3, 'q': 7, 's': 10, 'o': 12, 'n': -1}
        for k, c in enumerate(steps):
            if c != '-':
                ln = 3.4 if steps[k + 1:k + 2] == '-' else 1.6
                a.n('bass', b, k * 2, ln, root(ch) + iv[c], vel + (8 if k == 0 else 0))

    def kit(b, kick, snare, ghost=(), hats=(), extra=()):
        drums(a, 'kit', b, kick, KICK, 108, ln=1)
        drums(a, 'kit', b, snare, SNARE, 106)
        drums(a, 'kit', b, ghost, SNARE, 42)
        for pos in hats:
            a.n('hat', b, pos, 0.5, 88, 58 if pos % 4 == 2 else 42)
        for pos, n, v in extra:
            a.n('kit', b, pos, 0.9, n, v)

    E8 = tuple(range(0, 16, 2))

    def fill(b, start=12, toms=((57, 96), (53, 102), (50, 108), (47, 116))):
        for k, (n, v) in enumerate(toms):
            a.n('tom', b, start + k, 0.9, n, v)

    def timp(b, ch, pat):
        r = place(CH[ch][0], 36)
        for pos, iv, v in pat:
            a.n('timp', b, pos, 1, r + iv, v)

    # ---- intro (ronde 4, goedgekeurd); alleen de laatste twee tellen zijn de roffel naar het nieuwe tempo --------------
    run = ['D6', 'C#6', 'Bb5', 'A5', 'G5', 'F5', 'E5', 'D5', 'C#5', 'D5', 'E5', 'F5', 'G5', 'A5', 'Bb5', 'C#6']
    for j, nm in enumerate(run):
        a.n('str', 0, j, 0.9, p(nm), 98 + j)
        if j % 2 == 0:
            a.n('acc', 0, j, 0.9, p(nm) - 12, 80)
        a.n('timp', 0, j, 0.9, p('A1'), 60 + j * 3)
    a.n('kit', 0, 0, 2, CRASH, 100)
    for part, sh, v in (('tpt', 0, 114), ('horn', -12, 108), ('str', 12, 100)):
        a.line(part, 1, 'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4', vel=v, shift=sh, legato=0.7)
    for pos in (0, 2, 4, 12):
        a.n('timp', 1, pos, 1, p('D2'), 112)
    drums(a, 'kit', 1, [(0, 116), (2, 110), (4, 116), (12, 116)], 36, ln=1)
    a.n('kit', 1, 12, 2, CRASH, 96)
    for b in (2, 3):
        r = place(2, 26)
        for k, iv in enumerate((0, 0, 12, 0, 7, 0, 12, 1)):
            a.n('bass', b, k * 2, 1.5, r + iv, 118 if k in (0, 4) else 100)
        half = 16 if b == 2 else 8                            # maat 4, tel 3-4: roffel (zie onder)
        drums(a, 'kit', b, [x for x in ((0, 118), (3, 84), (8, 110), (10, 90)) if x[0] < half], 36, ln=1)
        drums(a, 'kit', b, [x for x in ((4, 112), (12, 112), (9, 38), (15, 46)) if x[0] < half], 37)
        for pos, n, v in ((2, CONGA_S, 54), (6, CONGA_O, 70), (10, CONGA_S, 50), (14, CONGA_O, 64)):
            if pos < half:
                a.n('kit', b, pos, 0.75, n, v)
        for k in range(half // 2):
            a.n('hat', b, k * 2 + 1, 0.5, 88, 54 if k % 2 else 44)
        timp(b, 'Dm', ((0, 0, 112), (8, 7, 96)) if b == 2 else ((0, 0, 112),))
        chord('acc', b, 'Dm', [(2, 1), (6, 1), (10, 1), (14, 1)] if b == 2 else [(2, 1), (6, 1)], 76, 60, (1, 2))
    for b, ch, hits in ((2, 'Bb', (12,)), (2, 'C', (14,)), (3, 'Dm', (0, 3, 6))):
        for pos in hits:
            a.n('tpt', b, pos, 1.2, tones(ch, 62)[2], 96)
            a.n('horn', b, pos, 1.2, tones(ch, 62)[0], 90)
    for k in range(6):                                        # achtste triolen op 188 = 16en op 141
        pos = 8 + k * 4 / 3
        a.n('kit', 3, pos, 1, 37, 84 + k * 8)
        a.n('tom', 3, pos, 1, (57, 57, 53, 53, 50, 47)[k], 88 + k * 6)

    A, B, C, D, X, E, END = 4, 12, 20, 28, 36, 40, 48

    def duo(b0, m1, m2, first, second, v1=108, v2=108):       # v = getal of (maat 1-4, maat 5-8)
        """Twee melodieën tegelijk; first/second = (M1, M2)-instrument voor maat 1-4 en 5-8."""
        for k, (x, y) in enumerate(zip(m1, m2)):
            p1, p2 = first if k < 4 else second
            va, vb = [v[k >= 4] if isinstance(v, tuple) else v for v in (v1, v2)]
            mel(p1, b0 + k, x, va)
            mel(p2, b0 + k, y, vb, legato=0.85)

    # ---- A: trompet (lange tonen) + strijkers (lopend); dan strijkers (hoog) + xylofoon (3-3-2) ----------------------------
    duo(A, A_M1, A_M2, ('tpt', 'str'), ('str', 'xylo'), 110, 112)
    for k, ch in enumerate(A_CH):
        b = A + k
        bass8(b, ch, ('rrqrtrqs', 'rqorqrtn', 'rrqrtqrq', 'rqtrqrsn')[k % 4])
        kit(b, [0, 6, 10], [4, 12], [15], E8)
        timp(b, ch, ((0, 0, 112), (6, 0, 96)) if k % 2 == 0 else ((0, 0, 108), (6, 7, 92), (14, 0, 100)))
        if k >= 4:                                            # koper als ritme, geen melodie
            chord('trb', b, ch, [(3, 1), (11, 1)], 84, 50, (1,))
    a.n('kit', A, 0, 2, CRASH, 92)
    fill(A + 3, 14, ((53, 100), (47, 108))); fill(A + 7)

    # ---- B: andere band: accordeon + nylongitaar (dan piano + accordeon), conga's en bombo in plaats van drumstel en pauken ----------------------
    duo(B, B_M1, B_M2, ('acc', 'nyl'), ('piano', 'acc'), 108, 112)
    for k, ch in enumerate(B_CH):
        b = B + k
        bass8(b, ch, ('r-qor-qt', 'r-tqo-qr')[k % 2], 100)
        for pos, n, v in ((0, BOMBO, 104), (3, CONGA_S, 60), (6, CONGA_O, 88), (8, BOMBO, 84), (11, CONGA_S, 56),
                          (12, CONGA_S, 62), (14, CONGA_O, 90)):
            a.n('kit', b, pos, 0.9, n, v)
        for pos in E8:
            a.n('kit', b, pos, 0.5, SHAKER, 62 if pos % 4 == 2 else 44)
        if k >= 4:
            for pos in (6, 14):
                chord('pizz', b, ch, [(pos, 1.2)], 88, 57, (1, 2))
    fill(B + 7, 12)
    a.n('timp', B + 7, 14, 1, p('A2'), 104)

    # ---- C: geen leidende melodie: chromatische basriff, vast paukenfiguur, patronen die in elkaar grijpen ---------------
    for k, ch in enumerate(C_CH):
        b = C + k
        r = root(ch)
        riff = [(0, 0), (2, 0), (4, 6), (6, 5), (8, 3), (12, 1), (14, 3)] if k % 2 == 0 else \
            [(0, 0), (4, 0), (6, 3), (8, 5), (10, 6), (12, 7), (14, 10)]
        if k >= 6:                                            # Bb en A7: gewone akkoordtonen
            riff = [(0, 0), (2, 0), (4, 7), (6, 4), (8, 0), (10, 7), (12, 10), (14, 12)]
        for q, iv in riff:
            a.n('bass', b, q, 1.7, r + iv, 116 if q in (0, 8) else 104)
        timp(b, ch, ((0, 0, 116), (3, 0, 84), (6, 0, 100), (12, 0, 108)) if k % 2 == 0 else
             ((0, 0, 112), (6, 0, 96), (10, 0, 92), (12, 0, 100), (14, 0, 110)))
        drums(a, 'kit', b, [(0, 110), (8, 96)], KICK, ln=1)
        if k >= 4:
            drums(a, 'kit', b, [(4, 96), (12, 104)], SNARE)
            for pos in E8:
                a.n('hat', b, pos, 0.5, 88, 50)
        if k % 2 == 1:                                        # trombone: het intromotief als antwoord, elke tweede maat
            m = ((0, 1.2, 0), (2, 1.2, 0), (4, 2.4, 0)) if k == 1 else \
                ((0, 1.2, 0), (2, 1.2, 0), (4, 1.2, 0), (8, 1.4, 3), (10, .8, 2), (11, .8, 1), (12, 3, 0))
            for q, l, iv in m:
                a.n('trb', b, q, l, place(CH[ch][0], 50) + (iv if ch != 'A7' or iv != 3 else 4), 104)
        if k >= 2:                                            # xylofoon: drie noten tegen vier tellen
            t = tones(ch, 67)
            for j in range(8):
                a.n('xylo', b, j * 2, 1.4, t[((k - 2) * 8 + j) % 3], 92 if j % 3 == 0 else 74)
        if k >= 4:                                            # pizzicato: tegenpatroon op de tussengelegen 16en
            t = tones(ch, 55)
            for pos in (1, 3, 7, 9, 11, 15):
                a.n('pizz', b, pos, 0.9, t[pos % 3], 94)
        if k in (4, 6):                                       # hoorn: één signaal, geen melodie
            a.n('horn', b, 0, 14, tones(ch, 55)[2], 72 + k * 3)
    a.n('kit', C, 0, 2, CRASH, 88)
    for j in range(8):
        a.n('timp', C + 7, 8 + j, 0.9, p('A2'), 62 + j * 7)

    # ---- D: hoorn + strijkers bijna alleen (bas en pauken); dan gitaar + trompet met halve-tijd-drums -------------------
    duo(D, D_M1, D_M2, ('horn', 'str'), ('gtr', 'tpt'), (80, 96), 110)
    for k, ch in enumerate(D_CH):
        b = D + k
        if k < 4:
            bass8(b, ch, ('r--qo---', 'r--qt-q-')[k % 2], 96)
            timp(b, ch, ((0, 0, 100), (14, 0, 76)))
            fig('pizz', b, ch, [0, 2, 1, 2], 80, 62, step=2, ln=0.6)
        else:
            bass8(b, ch, ('rr-rqor-', 'rr-rtqon')[k % 2], 108)
            kit(b, [0, 3, 10], [8], [14], (2, 6, 10, 14), [(6, CONGA_O, 70), (12, CONGA_S, 60)])
    a.n('kit', D + 4, 0, 2, CRASH, 88)
    fill(D + 3, 12); fill(D + 7, 14, ((53, 100), (47, 108)))

    # ---- X: geen leidende melodie: pauken en bas, hoorn en piano gooien elkaar losse stoten toe, roffel naar E ------------
    for k, ch in enumerate(X_CH):
        b = X + k
        for q, iv in ((0, 0), (3, 0), (6, 12), (8, 0), (11, 0), (14, 7)):
            a.n('bass', b, q, 1.6, root(ch) + iv, 114)
        timp(b, ch, [(q, 0, v) for q, v in ((0, 118), (2, 84), (4, 92), (6, 112), (8, 88), (10, 96), (12, 114), (14, 90))])
        drums(a, 'kit', b, [0, 6, 12], KICK, 110, ln=1)
        chord('horn', b, ch, [(0, 1.2), (3, 2)], 96, 57, (1,))
        chord('trb', b, ch, [(0, 1.2), (3, 2)], 92, 50, (0,))
        chord('piano', b, ch, [(8, 1), (11, 1), (14, 1)], 108, 67, (1, 2))
    for j in range(8):
        a.n('kit', X + 3, 8 + j, 0.9, SNARE, 66 + j * 7)

    # ---- E: beide melodieën van A terug in een andere bezetting: trompet + piano; dan strijkers + hoorn; slotloop samen ---
    duo(E, E_M1, E_M2, ('tpt', 'piano'), ('str', 'horn'), 118, (80, 104))
    for k, ch in enumerate(E_CH[:7]):
        b = E + k
        bass8(b, ch, ('rrqrtrqs', 'rqorqrtn', 'rrqrtqrq', 'rqtrqrsn')[k % 4], 110)
        kit(b, [0, 3, 8, 10], [4, 12], [7, 15], E8, [(6, CONGA_O, 70), (14, CONGA_O, 70)])
        timp(b, ch, ((0, 0, 112), (6, 0, 96)) if k % 2 == 0 else ((0, 0, 108), (6, 7, 92), (14, 0, 100)))
        chord('trb', b, ch, [(0, 1.2), (6, 1.2), (12, 1.2)], 92, 50, (1,))
        if k < 4:
            chord('horn', b, ch, [(0, 1.2), (6, 1.2), (12, 1.2)], 84, 55, (0,))
        else:
            fig('sqA', b, ch, [0, 2, 1, 3, 2, 3, 1, 2], 70, 72)
        if k in (3, 6):
            fill(b, 14, ((53, 104), (47, 112)))
    b, ch = E + 7, 'A7'
    t = 'A5:2 A5:2 A5:2 r:2 Bb5:2 A5:1 G#5:1 G5:1 E5:1 C#5:2'
    for part, sh, v in (('tpt', 0, 108), ('str', 0, 100), ('horn', -12, 104)):
        mel(part, b, t, v, sh, 0.75)
    for q, l, iv in [(0, 1.5, 0), (2, 1.5, 0), (4, 1.5, 0), (8, 1.5, 1), (10, .8, 0), (12, .8, 7), (14, 1.5, 4)]:
        a.n('bass', b, q, l, root(ch) + iv, 116)
    kit(b, [0, 2, 4, 8], [10, 12, 13, 14, 15], (), ())
    timp(b, ch, ((0, 0, 116), (2, 0, 104), (4, 0, 114), (8, 0, 112)))
    a.n('kit', E, 0, 2, CRASH, 96); a.n('kit', E + 4, 0, 2, CRASH, 80)

    a.build(A, END, ORDER)
    print('  op %d bpm: intro 5,1 s, loop %.1f s; delen vanaf' % (loop_bpm, (END - A) * 240 / loop_bpm),
          ', '.join('%s %.0f s' % (n, 5.1 + (b - A) * 240 / loop_bpm) for n, b in zip('ABCDXE', (A, B, C, D, X, E))))
    print('  melodie per maat:', ' | '.join('+'.join(lead.get(b, ['-'])) for b in range(A, END)))
    for part in ('tpt', 'horn', 'str', 'piano', 'acc', 'xylo', 'gtr', 'trb', 'nyl'):
        bars = sum(any(b * BAR <= e[0] < (b + 1) * BAR for e in a.parts[part]) for b in range(A, END))
        led = sum(part in lead.get(b, []) for b in range(A, END))
        print('  %-6s klinkt in %2d van 44 maten, melodie in %2d' % (part, bars, led))


SONGS = {'a': 141, 'b': 160}

if __name__ == '__main__':
    for n in (sys.argv[1:] or SONGS):
        build(n, SONGS[n])
