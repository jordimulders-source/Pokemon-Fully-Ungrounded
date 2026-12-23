#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Mamallpa (schets v1, 18 dec), op de gedeelde instrumentenset (voicegroup `fu`).

Jordi (18 dec): "niet episch of super snel, maar meer gewoon bijzonder, je staat letterlijk met een almighty being als
het gaat om de aarde. Andes invloeden qua instrumentatie." Keuzes: gevoel plechtig/hymne + mysterieus/oud, "en later
in het nummer één beetje" warm/moederlijk; gemiddeld tempo met huayno-puls; hoofdrol zampoña's (sikuri); "Beetje zoals
de ho oh theme, die overduidelijk met Chinese fluiten begint. Alsof een soort andes blazer orkest het epische moment
bespeelt"; fluitintro eerst, dan pas bombo en puls. Bezetting: "probeer maar variaties"; warm deel: "test 1 en 2 beide".

Zes varianten (bezetting x plek van het warme deel), songs 617-622:
  sikuri  alleen zampoña's (ira/arca in hoquetus, toyo een octaaf lager, chuli een octaaf hoger)
  koper   zampoña's + trompet/trombone/tuba (Bolivaanse fanfare)
  quena   zampoña's + quena
  _b      warm deel = B-deel (8 maten, G-majeur) vóór de loop
  _eind   tutti-climax (A3), dan een korte warme overgang (4 maten) vlak voor de loop
Vorm: intro (4 maten fluiten alleen, 2 maten puls erbij) | A hymne (Em) | A2 voller | C mysterieus (E-frygisch,
halve puls) | B warm of A3 + warm | loop naar A.
Gebruik: python3 tools/grounded/mamallpa_theme.py"""
import os, sys, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, strum, CHORD, BOMBO, ARO, SHAKER

# A: hymne in E-mineur (16en)
M_A = ['E5:4 G5:2 A5:2 B5:6 A5:2', 'G5:2 A5:2 G5:2 E5:2 D5:8', 'E5:4 G5:2 A5:2 B5:4 D6:4', 'E6:8 D6:4 B5:4',
       'A5:4 B5:2 A5:2 G5:4 E5:4', 'D5:4 E5:2 G5:2 A5:8', 'B5:3 A5:1 G5:2 E5:2 F#5:4 D#5:2 F#5:2', 'E5:16']
M_A_CH = ['Em', 'D', ('Em', 'G'), 'C', 'Am', 'D', ('C', 'B7'), 'Em']
# v5 (23 dec): regel 3 en 4 geneuried door Jordi (twee opnames, ritme gelijk; `docs/concept/MUZIEK.md`), bas ongewijzigd
M_A5 = M_A[:4] + ['B5:4 D6:2 A5:2 G5:8', 'A5:2 F#5:2 A5:2 F#5:2 D5:8', 'B5:4 G5:2 E5:2 C5:4 E5:4', 'E5:6 D#5:2 E5:8']
M_A5_CH = M_A_CH[:6] + ['C', 'Em']                         # gitaar/fluiten/koor: B7 schuurde met C en E in zijn derde maat; bas houdt M_A_CH
# C: mysterieus, E-frygisch boven een E-drone
M_C = ['E5:6 F5:2 E5:8', 'D5:4 E5:4 F5:4 G5:4', 'A5:6 G5:2 F5:4 E5:4', 'E5:16',
       'B5:6 C6:2 B5:8', 'A5:4 B5:4 C6:4 D6:4', 'E6:6 D6:2 C6:4 B5:4', 'B5:12 r:4']
M_C_CH = ['Em', 'Dm', 'F', 'Em', 'Em', 'Am', 'C', 'B7']
# B: warm, moederlijk (G-majeur), terug naar Em via B7
M_W = ['D5:4 G5:4 B5:6 A5:2', 'G5:4 E5:4 D5:8', 'E5:4 G5:4 A5:4 B5:4', 'A5:12 r:4',
       'B5:4 D6:4 E6:6 D6:2', 'B5:4 A5:4 G5:8', 'A5:4 B5:2 A5:2 G5:4 F#5:4', 'G5:8 F#5:4 D#5:4']
M_W_CH = ['G', 'C', 'C', 'D', ('G', 'Em'), 'C', ('Am', 'D'), ('G', 'B7')]
W_SHORT = [0, 5, 6, 7]                                     # korte warme overgang: maat 1, 6, 7, 8 van B
# intro: de roep (fluiten alleen), dan de hoquetus-riff met puls
M_I = ['B4:2 E5:2 G5:2 B5:10', 'A5:2 G5:2 E5:2 D5:4 E5:6', 'B4:2 E5:2 G5:2 B5:6 D6:4', 'E6:12 r:4']
I_RIFF = ['E5 G5 A5 B5 A5 G5 E5 D5 E5 G5 A5 B5 D6 B5 A5 G5', 'E5 G5 A5 B5 D6 E6 D6 B5 A5 G5 E5 D5 B4 D5 F#5 D#5']
I_RIFF_CH = [('Em', 'D'), ('C', 'B7')]
FILL = 'E5 G5 A5 B5 D6 B5 A5 G5'                           # hoquetus-vulling in de laatste halve maat


# v6 (23 dec, proef): Jordi: "1 spannings/tempo opbouw en 1 vertraging waar de panfluit geisoleerd wordt"; "op de top van de andes".
# D: opbouw uit de roep: hoorn roept, fluiten antwoorden, een kwart hoger, dan steeds kortere stukjes (tempo 120 -> 148)
M_D = ['B4:2 E5:2 G5:2 B5:10', 'A5:2 G5:2 E5:2 D5:4 E5:6', 'E5:2 A5:2 C6:2 E6:10', 'D6:2 C6:2 A5:2 G5:4 A5:6',
       'C5:2 E5:2 G5:4 D5:2 F#5:2 A5:4', 'E5:2 G5:2 B5:4 A5:2 C6:2 E6:4',
       'B4:1 D#5:1 F#5:2 D#5:1 F#5:1 A5:2 F#5:1 A5:1 B5:2 A5:1 B5:1 D#6:2', 'B5:12 r:4']
M_D_CH = ['Em', 'Em', 'Am', 'Am', ('C', 'D'), ('Em', 'Am'), 'B7', 'B7']
# T: de top: panfluit alleen (begin = het warme deel dat Jordi goed vond), in maat 7 de roep, dan terug naar de hymne
M_T = ['D5:4 G5:4 B5:6 A5:2', 'G5:4 E5:4 D5:8', 'D5:4 G5:4 B5:4 D6:4', 'E6:12 D6:2 B5:2',
       'C6:4 B5:2 A5:2 G5:4 E5:4', 'G5:4 A5:10 r:2', 'B4:2 E5:2 G5:2 B5:10', 'A5:4 F#5:4 r:8']
M_T_CH = ['G', 'C', 'G', 'C', 'Am', 'D', 'Em', 'B7']
TEMPO6 = [(22, 120), (24, 124), (26, 130), (27, 136), (28, 142), (28.5, 148), (29, 132), (29.25, 116), (29.5, 100), (29.75, 88), (30, 82),
          (36, 88), (36.5, 94), (37, 102), (37.25, 108), (37.5, 114), (37.75, 120)]

# v7 (23 dec, proef): Jordi: "nog net een paar maten langer doorbouwt naar die climax": vier maten erbij, steeds kortere stukjes en dan stuwend op B7
M_DL = M_D[:6] + ['F#5:2 A5:2 D6:4 G5:2 B5:2 E6:4', 'A5:2 C6:2 E6:4 B5:2 D#6:2 F#6:4',
                  'F#5:2 B5:2 F#5:2 A5:2 F#5:2 B5:2 A5:2 D#6:2', 'F#5:2 A5:2 B5:2 F#5:2 A5:2 B5:2 D#6:2 F#6:2'] + M_D[6:]
M_DL_CH = M_D_CH[:6] + [('D', 'Em'), ('Am', 'B7'), 'B7', 'B7'] + M_D_CH[6:]
TEMPO7 = [(22, 120), (24, 122), (26, 126), (28, 131), (30, 137), (31, 142), (32, 146), (32.5, 148)] + [(b + 4, q) for b, q in TEMPO6 if b >= 29]
# v9 (23 dec, proef): Jordi: "of de toon progressie niet net teveel blijft hangen": het akkoord stond vier maten stil op B7;
# nu klimt de bas mee (C D Em B7), de hoogste toon blijft gelijk. En zijn panfluitzin loopt nu uit (8 maten in plaats van 6).
M_DL9 = M_DL[:8] + ['E5:2 G5:2 C6:2 G5:2 F#5:2 A5:2 D6:2 A5:2', 'G5:2 B5:2 E6:2 B5:2 A5:2 B5:2 D#6:2 F#6:2'] + M_DL[10:]
M_DL9_CH = M_DL_CH[:8] + [('C', 'D'), ('Em', 'B7')] + M_DL_CH[10:]
# v10: Jordi: "18 tm 23 sec vind ik nu nog net iets te dissonant": een akkoord per maat (C, Am) en B zonder septiem (geen A tegen D#)
M_DL10 = M_DL9[:8] + ['E5:2 G5:2 C6:2 G5:2 E5:2 G5:2 C6:2 E6:2', 'E5:2 A5:2 C6:2 A5:2 E5:2 A5:2 C6:2 E6:2',
                       'B4:1 D#5:1 F#5:2 D#5:1 F#5:1 B5:2 F#5:1 B5:1 D#6:2 B5:1 D#6:1 F#6:2', 'B5:12 r:4']
M_DL10_CH = M_DL9_CH[:8] + ['C', 'Am', 'B', 'B']
M_T9 = M_T[:6] + ['B5:6 A5:2 G5:4 D5:4', 'E5:14 r:2']
M_T9_CH = M_T_CH[:6] + ['G', 'C']
# top naar de opbouw van Jordi's voorbeeld (tempo blijft gelijk, rust door minder slagen, 2 maten per akkoord): zelfde melodie, twee keer zo breed
M_TL = ['D5:8 G5:7 A5:1 B5:12 A5:3 G5:1', 'G5:7 F#5:1 E5:8 D5:14 r:2', 'D5:8 G5:7 A5:1 B5:7 C6:1 D6:8', 'E6:24 D6:4 B5:4',
        'C6:8 B5:3 C6:1 A5:4 G5:8 E5:8', 'G5:8 A5:20 r:4', 'B4:4 E5:4 G5:4 B5:20', 'A5:8 F#5:8 r:16']


def chords_of(spec):
    return [(spec, 0, 16)] if isinstance(spec, str) else [(spec[0], 0, 8), (spec[1], 8, 8)]


def parse(text):
    pos, out = 0.0, []
    for tok in text.split():
        nm, d = tok.split(':') if ':' in tok else (tok, '1')
        d = float(d)
        if nm != 'r':
            out.append((pos, d, p(nm)))
        pos += d
    return out


def make(orch, form, v5=False, naam=None, v6=False, lang=False, breed=False, terug=False, v9=False, slot=2, v10=0):
    bpm = 120
    M_A = M_A5 if v5 else globals()['M_A']
    HARM = M_A5_CH if v5 else M_A_CH
    tr = [('ira', 75, 104, 40, 'ds'), ('arca', 75, 104, 88, 'ds'), ('toyo', 75, 88, 64, 'ds'),
          ('chuli', 75, 72, 72, 'ds')]
    if orch == 'koper':
        tr += [('tpt', 56, 92, 76, 'ds'), ('trb', 57, 96, 52, 'ds'), ('tuba', 58, 96, 64, 'ds')]
    if orch == 'quena':
        tr += [('quena', 73, 96, 70, 'ds')]
    V4 = orch == 'sikuri'                                    # v4: melodie wisselt van instrument (Gen 3-praktijk)
    if V4:
        tr += [('hoorn', 60, 96, 52, 'ds'), ('str', 48, 86, 78, 'ds')]
    if v10 >= 6:                                             # tweede spoor voor de ene panfluit: om en om, zodat elke noot zijn volle lengte klinkt
        tr += [('toyo2', 75, 88, 64, 'ds')]
    if breed:                                                # solo-panfluit met adem + zachte echo (de weidsheid van de top)
        tr += [('solo', 77, 104, 58, 'ds'), ('echo', 77, 104, 100, 'ds')]
    tr += [('koor', 52, 92, 64, 'ds'), ('strum', 26, 76, 84, 'ds'), ('pluck', 25, 72, 44, 'ds'), ('bass', 33, 100, 64, 'ds'),
           ('bombo', 127, 108, 64, 'drum'), ('chaj', 127, 84, 72, 'drum')]   # v2: geen PSG meer (Jordi: minder synths)
    a = Arr(naam or 'vs_mamallpa_%s_%s' % (orch, form), bpm, tr)
    has = {t[0] for t in tr}
    I, A1 = 0, 6
    A2, C = A1 + 8, A1 + 16
    wijd = v10 == 8                                          # panfluit op 120, twee keer zo breed uitgeschreven
    nD, nT = (12 if lang else 8), 22 if wijd else 10 if v10 == 9 else 16 if v10 in (12, 13) else 18 if v10 >= 10 else (16 if breed else (12 + slot + (2 if v10 and v10 < 6 else 0) if v9 else 12) if terug else 8)
    X = C + (nD if v6 else 8)                                                # na C: B (8) of A3 (8) + warm (4)
    END = X + (nT if v6 else 8) if form == 'b' else X + 12

    def hock(bar, text, vel=104, toyo=True, chuli=False, ln=None):
        """Sikuri: de melodie om en om over ira (links) en arca (rechts), toyo een octaaf lager, chuli hoger."""
        for k, (pos, d, n) in enumerate(parse(text)):
            l = ln if ln is not None else (d * 0.9 if d >= 2 else 0.85)
            v = vel + (8 if pos % 4 == 0 else 0)
            v += round(4 * math.sin(math.pi * ((bar % 2) * 16 + pos) / 32)) - 2      # v2: frase-boog over 2 maten
            a.n('ira' if k % 2 == 0 else 'arca', bar, pos, l, n, v)
            if toyo:
                a.n('toyo', bar, pos, l, n - 12, v - 12)
            if chuli:
                a.n('chuli', bar, pos, l, n + 12, v - 18)

    def run16(bar, notes, start=0, vel=100, toyo=False):
        hock(bar, ('r:%d ' % start if start else '') + ' '.join(n + ':1' for n in notes.split()), vel, toyo=toyo)

    huayno = [(q * 4 + o, l, v) for q in range(4) for o, l, v in ((0, 2, 106), (2, 1, 68), (3, 1, 84))]

    def groove(b, spec, mode='full', harm=None):
        """mode: full (huayno), light (warm), half (mysterieus: alleen bombo op 1 en 3, drone-bas)."""
        if mode != 'half':
            for ch, s0, ln in chords_of(harm or spec):
                strum(a, 'strum', b, ch, [(s0 + x, l, v - (18 if mode == 'light' else 0)) for x, l, v in huayno if x < ln])
        for ch, s0, ln in chords_of(spec):
            root = CHORD[ch][0]
            r, f = place(root, 33), place((root + 7) % 12, 33)
            if mode == 'half':
                continue
            for h in range(0, ln, 8):
                a.n('bass', b, s0 + h, 3, r, 108 if mode == 'full' else 96)
                a.n('bass', b, s0 + h + 4, 3, f if h == 0 else r + 12 if r + 12 <= 52 else r, 96)
            if mode == 'full' and 'arp' in has:
                tones = sorted(place(t, 72) for t in CHORD[ch][1][:3])
                tones += [tones[0] + 12]
                for k in range(ln):
                    a.n('arp', b, s0 + k, 0.6, tones[[0, 1, 2, 3, 2, 1][k % 6]], 60 if k % 4 == 0 else 44)
        if mode == 'half':
            a.n('bass', b, 0, 15.5, p('E2'), 92)
            drums(a, 'bombo', b, [(0, 116), (8, 96)], BOMBO, ln=3)
            drums(a, 'bombo', b, [(6, 48), (14, 52)], ARO)
            return
        for half in (0, 8):                                  # bombo: |X . a X|X . a a|
            for pos, nt, v in ((0, BOMBO, 118), (2, ARO, 64), (3, BOMBO, 86), (4, BOMBO, 106), (6, ARO, 68),
                               (7, ARO, 54)):
                if mode == 'light' and pos == 3:
                    continue
                a.n('bombo', b, half + pos, 2.5 if nt == BOMBO else 0.75, nt, v - (14 if mode == 'light' else 0))
        for k in range(8):                                   # chajchas
            a.n('chaj', b, k * 2, 0.5, SHAKER, (78 if k % 2 == 0 else 56) - (14 if mode == 'light' else 0))

    def tremolo(b, spec, lo=64, vel=86):
        for ch, s0, ln in chords_of(spec):
            arp = sorted(place(t, lo) for t in CHORD[ch][1][:3])
            arp += [arp[0] + 12]
            for k in range(ln):
                a.n('pluck', b, s0 + k, 0.8, arp[[0, 1, 2, 3, 2, 1, 2, 1][k % 8]], vel if k % 4 == 0 else vel - 20)

    def choir(b, spec, vel):
        """v3: koor (vanilla 'aah'), twee stemmen per akkoord: grondtoon en terts/kwint, rond G3-G4."""
        for ch, s0, ln in chords_of(spec):
            root, tones = CHORD[ch]
            for t in (root, tones[1]):
                a.n('koor', b, s0, ln - 0.3, place(t, 55), vel)

    def lead(part, bar, text, vel, shift=0):
        """v4: een melodie op een niet-fluit (hoorn, strijkers, koor): legato, accent op de tel."""
        for pos, d, n in parse(text):
            a.n(part, bar, pos, d * 0.95 if d >= 2 else 0.85, n + shift, vel + (6 if pos % 4 == 0 else 0))

    def ostinato(bar, spec, vel=78):
        """v4: zampoña-hoquetus als begeleiding (16en, ira/arca om en om) uit de akkoordtonen."""
        for ch, s0, ln in chords_of(spec):
            t = sorted(place(x, 57) for x in CHORD[ch][1][:3])     # onder de melodie (A3-A4)
            t += [t[0] + 12]
            for k in range(ln):
                n = t[[0, 2, 1, 2, 3, 2, 1, 2][k % 8]]
                a.n('ira' if k % 2 == 0 else 'arca', bar, s0 + k, 0.8, n, vel + (10 if k % 4 in (0, 3) else 0))

    def charango_melody(bar, text, vel=92):
        """v4: de charango speelt de melodie als tremolo (elke 16e opnieuw aangeslagen)."""
        for pos, d, n in parse(text):
            for k in range(int(d)):
                a.n('pluck', bar, pos + k, 0.8, n, vel if k == 0 else vel - 22 + (6 if k % 2 == 0 else 0))

    def brass_pad(b, spec, vel=84, top=False):
        """koper: lange akkoorden (trombone terts/kwint, tuba grondtoon), optioneel trompet bovenop."""
        for ch, s0, ln in chords_of(spec):
            root, tones = CHORD[ch]
            a.n('tuba', b, s0, ln - 0.5, place(root, 36), vel + 6)
            a.n('trb', b, s0, ln - 0.5, place(tones[1], 50), vel)
            if top:
                a.n('tpt', b, s0, ln - 0.5, place(tones[2], 62), vel - 10)

    # ---------------- intro: de roep, fluiten alleen (Ho-Oh-achtig: het moment zelf) ----------------
    for i in range(4):
        hock(I + i, M_I[i], vel=110, chuli=i >= 2)
        if orch == 'koper':
            brass_pad(I + i, ['Em', 'D', 'Em', 'C'][i], vel=80 + i * 6)
        if orch == 'quena' and i >= 2:
            for pos, d, n in parse(M_I[i]):
                if d >= 4:
                    a.n('quena', I + i, pos, d * 0.92, n + 12, 92)
    for k in range(8):                                       # bombo-roffel naar de puls
        a.n('bombo', I + 3, 8 + k, 1.5 if k < 7 else 3, BOMBO, 60 + k * 8)
    for i in range(2):                                       # puls erbij: hoquetus-riff
        run16(I + 4 + i, I_RIFF[i], vel=100, toyo=i == 1)
        groove(I + 4 + i, I_RIFF_CH[i])
        if orch == 'koper':
            brass_pad(I + 4 + i, I_RIFF_CH[i], vel=86)

    # ---------------- A: hymne; A2: voller (chuli + variant) ----------------
    def section_a(b0, full=False, koor=False):
        for i in range(8):
            hock(b0 + i, M_A[i] if i != 7 or full else 'E5:8', vel=106 if full else 102,
                 toyo=not (full and orch in ('koper', 'sikuri')) and not (koor and i >= 4),
                 chuli=full and i >= 4 and orch not in ('koper', 'sikuri'))   # v4 (sikuri): hoorn draagt het laag
            groove(b0 + i, M_A_CH[i])
            if orch == 'koper' and full:
                for pos, d, n in parse(M_A[i]):
                    a.n('tpt', b0 + i, pos, d * 0.85 if d >= 2 else 0.8, n - 12, 92)
                brass_pad(b0 + i, M_A_CH[i], vel=78)
            elif orch == 'koper':
                brass_pad(b0 + i, M_A_CH[i], vel=70)
            if orch == 'quena' and full:                     # quena: tegenstem boven, op de lange noten
                for pos, d, n in parse(M_A[i]):
                    if d >= 4:
                        a.n('quena', b0 + i, pos + 1, d * 0.85 - 1, n + 12, 90)
        if not full:
            run16(b0 + 7, FILL, start=8, vel=96)
    if V4:
        # A: melodie op hoorn, strijkers verdubbelen zacht; zampoña's als hoquetus-ostinato eronder
        for i in range(8):
            lead('hoorn', A1 + i, M_A[i] if i != 7 or v5 else 'E5:8', 100, -12)
            lead('str', A1 + i, M_A[i] if i != 7 or v5 else 'E5:8', 74)
            if i != 7:
                ostinato(A1 + i, HARM[i], 74)
            groove(A1 + i, M_A_CH[i], harm=HARM[i])
        run16(A1 + 7, FILL, start=8, vel=96)
        # A2: de zampoña's nemen de melodie over (sikuri), strijkers spelen een lange tegenstem eronder
        for i in range(8):
            hock(A2 + i, M_A[i], vel=106, toyo=i < 4 or v5)        # v5: lage fluit blijft onder het koor (Jordi, clip 54 nr. 1)
            groove(A2 + i, M_A_CH[i], harm=HARM[i])
            for ch, s0, ln in chords_of(M_A_CH[i]) if i < 4 else ():   # maat 5-8: het koor neemt het over
                a.n('str', A2 + i, s0, ln - 0.3, place(CHORD[ch][1][1], 60), 80)
    else:
        section_a(A1)
        section_a(A2, full=True, koor=True)              # v3: waar het koor zingt, valt de toyo weg (kanalen)
    for i, v in ((4, 58), (5, 66), (6, 76), (7, 86)):        # v3: opbouw vanaf ±36-40 s
        choir(A2 + i, HARM[i], v)
    for k in range(8):
        a.n('bombo', A2 + 7, 8 + k, 1.5, BOMBO, 64 + k * 7)

    # ---------------- C: mysterieus (E-frygisch, halve puls, toyo + chuli wijd, wind) ----------------
    # v3 (Jordi: "meer opbouwen naar een climax [...] met wat meer koren, wat epischer, dat stuk is iets te stil"):
    # koor door het hele deel, eerste helft halve puls met zware bombo, tweede helft volle huayno-puls als climax
    if not v6:
        for i in range(8):
            if V4:                                           # v4: koor + strijkers zingen de melodie, zampoña's als ostinato
                lead('koor', C + i, M_C[i], 96 + i * 3, -12)
                lead('str', C + i, M_C[i], 84 + i * 3)
                ostinato(C + i, M_C_CH[i], 80 if i < 4 else 92)
            else:
                hock(C + i, M_C[i], vel=104 if i < 4 else 114, toyo=False, chuli=orch != 'koper')
                choir(C + i, M_C_CH[i], 92 + i * 3)
            groove(C + i, M_C_CH[i], mode='half' if i < 4 else 'full')
            if i < 4:
                drums(a, 'bombo', C + i, [(4, 92), (12, 92)], BOMBO, ln=2.5)
                drums(a, 'bombo', C + i, [(2, 56), (10, 56)], ARO)
            if orch == 'koper':
                brass_pad(C + i, M_C_CH[i], vel=72)
            if orch == 'quena' and i in (3, 7):                  # quena als echo uit de verte
                a.n('quena', C + i, 4, 10, p('B5') if i == 3 else p('D#6'), 78)
        for k in range(8):
            a.n('bombo', C + 7, 8 + k, 1.5, BOMBO, 56 + k * 9)

    # ---------------- warm deel ----------------
    def warm(b0, bars):
        for j, i in enumerate(bars):
            b = b0 + j
            if orch == 'quena':                              # quena voorop, zampoña's een octaaf lager
                for pos, d, n in parse(M_W[i]):
                    a.n('quena', b, pos, d * 0.92 if d >= 2 else 0.8, n + 12, 96 + (6 if pos % 4 == 0 else 0))
                hock(b, M_W[i], vel=88, toyo=False)
            elif V4:                                     # v4: charango-tremolo draagt de melodie, zampoña's houden akkoorden
                charango_melody(b, M_W[i])
                for ch, s0, ln in chords_of(M_W_CH[i]):
                    a.n('ira', b, s0, ln - 0.5, place(CHORD[ch][0], 55), 70)
                    a.n('arca', b, s0, ln - 0.5, place(CHORD[ch][1][1], 59), 66)
                    a.n('str', b, s0, ln - 0.3, place(CHORD[ch][1][2], 64), 66)
            else:
                hock(b, M_W[i], vel=100, toyo=orch != 'koper')
            if orch == 'koper':
                brass_pad(b, M_W_CH[i], vel=66)
            groove(b, M_W_CH[i], mode='light')
            if not V4:
                tremolo(b, M_W_CH[i])

    def opbouw(b0):
        MD, CH_ = (M_DL10, M_DL10_CH) if v10 else (M_DL9, M_DL9_CH) if v9 else (M_DL, M_DL_CH) if lang else (M_D, M_D_CH)
        for j in range(nD):
            b, m = b0 + j, MD[j]
            i = j if j < 6 else max(5, j - nD + 8)           # fase: de extra maten horen bij fase 5
            up = round(j * 21 / 7) if not lang else round(j * 2.4)
            if i in (0, 2) or i >= 4:                        # hoorn + strijkers roepen
                lead('hoorn', b, m, 92 + up, -12)
                if i < 4 or i == 7:
                    lead('str', b, m, 72 + up)
            else:                                            # fluiten antwoorden
                hock(b, m, vel=98 + up, toyo=True)
            if i in (4, 5):
                ostinato(b, CH_[j], 80 + up)
            if i == 6:
                hock(b, m, vel=108, toyo=False)
            for ch, s0, ln in chords_of(CH_[j]):          # bas: achtsten die blijven liggen, de motor
                for k in range(0, ln if i < 7 else 2, 2):
                    a.n('bass', b, s0 + k, 1.6 if i < 7 else 11, place(CHORD[ch][0], 33), (106 if k % 4 == 0 else 84) + i)
                if 2 <= i < 7:
                    strum(a, 'strum', b, ch, [(s0 + x, l, v - 18 + up) for x, l, v in huayno if x < ln and (i < 4 or x % 8 == 0)])
            if i == 7:
                strum(a, 'strum', b, CH_[j], [(0, 11, 112)])
            if i >= 4:
                choir(b, CH_[j], 62 + (j - 4) * (5 if lang else 10))
            if i < 7:
                for half in (0, 8):                          # huayno-puls blijft, steeds voller
                    if i == 6 and half == 8:                 # daar neemt de roffel het over
                        continue
                    for pos, nt, v in ((0, BOMBO, 100), (2, ARO, 60), (3, BOMBO, 74), (4, BOMBO, 90), (6, ARO, 64), (7, ARO, 52)):
                        if i >= 2 or pos in (0, 4):
                            a.n('bombo', b, half + pos, 2.5 if nt == BOMBO else 0.75, nt, min(122, v + up))
                step = 2 if i < 4 else 1
                for k in range(0, 16, step):
                    a.n('chaj', b, k, 0.5, SHAKER, (66 if k % 4 == 0 else 48) + up)
            else:
                a.n('bombo', b, 0, 3, BOMBO, 124)
                if lang:                                     # grotere klap: panfluiten erbij in octaven
                    a.n('ira', b, 0, 11, p('B5'), 118)
                    a.n('toyo', b, 0, 11, p('F#5'), 110)
        for k in range(8):                                   # roffel naar de top
            a.n('bombo', b0 + nD - 2, 8 + k, 1.5, BOMBO, 70 + k * 7)

    def naar_begin(b0):
        """v8: de hele roep van het begin (4 maten), eerst nog de ene panfluit, dan de hele groep; daarna de 2 maten puls van 0:08."""
        for i in range(4):
            b, ch = b0 + i, ('Em', 'Em', 'Em', 'C')[i]
            if i < 2:
                for pos, d, n in parse(M_I[i]):
                    a.n('toyo', b, pos, d * 0.94, n, 118)
            else:
                hock(b, M_I[i], vel=(80 + (i - 2) * 6) if v9 else 96 + i * 4, chuli=i == 3 and not v9)   # v9: trapsgewijs, niet ineens
                choir(b, ch, 46 + (i - 2) * 12 if v9 else 58 + (i - 2) * 16)
            t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
            t += [t[0] + 12]
            for k in range(8 if i < 2 or not v9 else 0):     # v9: de slaggitaar neemt het over
                a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (64 if k % 4 == 0 else 50) + i * 7)
            a.n('bass', b, 0, 15, place(CHORD[ch][0], 33), 82 + i * 5)
            slag = (((0, BOMBO, 68), (8, ARO, 42)), ((0, BOMBO, 74), (3, BOMBO, 52), (8, BOMBO, 62)),
                    ((0, BOMBO, 84), (3, BOMBO, 62), (4, BOMBO, 72), (8, BOMBO, 80), (11, BOMBO, 60), (12, BOMBO, 70)),
                    ((0, BOMBO, 92), (3, BOMBO, 68), (4, BOMBO, 80)))[i]
            for pos, nt, v in slag:
                a.n('bombo', b, pos, 2.5 if nt == BOMBO else 0.75, nt, v)
            if v9 and i:                                     # begeleiding komt geleidelijk terug: slaggitaar van zacht naar vol
                strum(a, 'strum', b, ch, [(x, l, v - (0, 40, 36, 22)[i]) for x, l, v in huayno if i > 1 or x % 8 == 0])
            for k in range(0, 16, (8, 4, 2, 2)[i]):
                a.n('chaj', b, k + (4 if i == 0 else 0), 0.5, SHAKER, 44 + i * 6)
        for k in range(8):                                   # dezelfde roffel als in het begin
            a.n('bombo', b0 + 3, 8 + k, 1.5 if k < 7 else 3, BOMBO, 60 + k * 8)
        n = slot if v9 else 2
        for i in range(n):
            b = b0 + 4 + i
            if n == 4 and i == 3:                            # echte afsluiting: halve maat, dan alleen nog de trom naar de hymne
                run16(b, 'E5 G5 A5 B5 D6 E6 D6 B5', vel=106, toyo=True)
                for x in (0, 3, 6):
                    a.n('bass', b, x, 2, place(CHORD['C' if x < 6 else 'B7'][0], 33), 108)
                strum(a, 'strum', b, 'C', [(x, l, v) for x, l, v in huayno if x < 8])
                for k in range(8):
                    a.n('bombo', b, 8 + k, 1.5, BOMBO, 66 + k * 7)
                for k in range(0, 8, 2):
                    a.n('chaj', b, k, 0.5, SHAKER, 66)
                continue
            run16(b, I_RIFF[i % 2], vel=100 + (i > 1) * 6, toyo=i % 2 == 1)
            groove(b, I_RIFF_CH[i % 2])

    def naar_begin10(b0):
        """v10: twee maten panfluit alleen, dan speelt de groep de hele roep (4 maten in plaats van 2), daarna de 2 maten puls."""
        M = M_I[:2] + M_I
        CH = ['Em', 'Em', 'Em', 'C', ('Em', 'G'), 'C']
        if v10 == 3:                                         # geen herhaling: de groep gaat verder waar de fluit ophield en klimt
            M = M_I[:2] + ['B4:2 E5:2 G5:2 B5:6 D6:4', 'C6:2 B5:2 G5:2 A5:10', 'D5:2 G5:2 B5:2 D6:10', 'E6:12 r:4']
            CH = ['Em', 'Em', ('Em', 'G'), 'Am', 'G', 'C']
        if v10 == 5:                                         # Jordi: "de 4 maten zoals ze normaal achter elkaar klinken onderbroken": roep aan een stuk, daarna 2 maten spanning
            M = M_I[:3] + ['E6:15 r:1', 'E6:15 r:1', 'D#6:14 r:2']
            CH = ['Em', 'Em', ('Em', 'G'), 'C', 'Am', 'B']
        for i in range(6):
            b = b0 + i
            if i < 2 and v10 == 1:
                for pos, d, n in parse(M[i]):
                    a.n('toyo', b, pos, d * 0.94, n, 118)
            elif i < 2:                                      # om en om over twee sporen: dan klinken de korte noten uit (op een spoor kapt de naklank ze af)
                hock(b, M[i], vel=98, toyo=False)
            else:
                hock(b, M[i], vel=(74, 78, 82, 86)[i - 2] + (6 if v10 == 5 else 0), toyo=v10 == 1)
                if v10 > 1:                                  # onderstem: alleen de lange noten, een octaaf lager
                    for pos, d, n in parse(M[i]):
                        if d >= 4:
                            a.n('toyo', b, pos, d * 0.94, n - 12, 78)
            for ch, s0, ln in chords_of(CH[i]):
                t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                t += [t[0] + 12]
                if i < 4:                                    # losse gitaarnoten, daarna neemt de slaggitaar het over
                    for k in range(s0 // 2, (s0 + ln) // 2):
                        a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (64 if k % 4 == 0 else 50) + i * 4)
                if i:
                    strum(a, 'strum', b, ch, [(s0 + x, l, v - (0, 52, 44, 36, 30, 22)[i]) for x, l, v in huayno if x < ln and (i > 3 or x % 8 == 0)])
                a.n('bass', b, s0, ln - 1, place(CHORD[ch][0], 33), 82 + i * 3)
            if i >= 4 or (v10 == 5 and i == 3):
                choir(b, CH[i], 44 + max(0, i - 4) * 12 if v10 != 5 else 42 + (i - 3) * 13)
            slag = (((0, 68), (8, 0)), ((0, 72), (8, 56)), ((0, 74), (3, 50), (8, 62)), ((0, 78), (3, 54), (8, 68), (11, 50)),
                    ((0, 84), (3, 62), (4, 70), (8, 78), (11, 60), (12, 70)), ((0, 90), (3, 66), (4, 78)))[i]
            for pos, v in slag:
                a.n('bombo', b, pos, 2.5 if v else 0.75, BOMBO if v else ARO, v or 42)
            for k in range(0, 16, (8, 4, 4, 4, 2, 2)[i]):
                a.n('chaj', b, k + (4 if i == 0 else 0), 0.5, SHAKER, 44 + i * 4)
        for k in range(8):
            a.n('bombo', b0 + 5, 8 + k, 1.5 if k < 7 else 3, BOMBO, 60 + k * 8)
        for i in range(2):
            run16(b0 + 6 + i, I_RIFF[i], vel=100, toyo=i == 1)
            groove(b0 + 6 + i, I_RIFF_CH[i])

    def roep_bouwt(b0):
        """v11: Jordi: "in de laatste roep van 4 maten achter elkaar er gedurende deze 4 maten er naar het einde wordt gebouwd",
        "niet halverwege 1 en dan na 2 dat die stopt, of pas bij 3 of 4": dezelfde fluiten van maat 1 t/m 4, elke maat een stap voller."""
        CH = ['Em', 'Em', ('Em', 'G'), 'C']
        for i in range(4):
            b = b0 + i
            hock(b, M_I[i] if i < 3 else 'E6:16', vel=(80, 84, 86, 84)[i], toyo=False)   # laatste noot klinkt de hele vierde maat door
            if i:                                            # onderstem: de lange noten een octaaf lager
                for pos, d, n in parse(M_I[i] if i < 3 else 'E6:16'):
                    if d >= 4:
                        a.n('toyo', b, pos, d * 0.94, n - 12, 68 + i * 5)
            for ch, s0, ln in chords_of(CH[i]):
                if i < 2:
                    t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                    t += [t[0] + 12]
                    for k in range(8):
                        a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (62 if k % 4 == 0 else 48) + i * 8)
                strum(a, 'strum', b, ch, [(s0 + x, l, v - (56, 44, 30, 16)[i]) for x, l, v in huayno if x < ln and (i > 1 or x % (16 >> i) == 0)])
                for k in range(0, ln, (16, 8, 4, 4)[i]):     # bas: hele, halve, dan kwarten
                    a.n('bass', b, s0 + k, min(ln, (16, 8, 4, 4)[i]) - 0.6, place(CHORD[ch][0], 33), 80 + i * 8)
            if i:
                choir(b, CH[i], 32 + i * 11)
            slag = (((0, 68), (8, 50)), ((0, 76), (3, 52), (8, 66)), ((0, 88), (3, 64), (4, 74), (8, 84), (11, 64), (12, 76)), ((0, 98), (3, 74), (4, 86)))[i]
            for pos, v in slag:
                a.n('bombo', b, pos, 2.5, BOMBO, v)
            for k in range(0, 16, (8, 4, 2, 2)[i]):
                a.n('chaj', b, k + (4 if i == 0 else 0), 0.5, SHAKER, 42 + i * 7)
        for k in range(8):
            a.n('bombo', b0 + 3, 8 + k, 1.5 if k < 7 else 3, BOMBO, 64 + k * 8)
        for i in range(4 if v10 == 12 else 2):               # v15: maat 5 t/m 8 = het ritmestuk van het begin, tweede keer met koor
            run16(b0 + 4 + i, I_RIFF[i % 2], vel=122 if v10 != 12 else 112 + i * 4, toyo=True)
            groove(b0 + 4 + i, I_RIFF_CH[i % 2])
            if v10 == 12 and i >= 2:
                choir(b0 + 4 + i, I_RIFF_CH[i % 2], 50 + (i - 2) * 10)

    def roep_acht(b0):
        """v14: Jordi: "je kapt beide half te vroeg af": de roep duurt 8 maten op 120, en bouwt over alle 8 op.
        v10 == 10: de roep twee keer, de tweede keer voller; v10 == 11: na 4 maten klimt de melodie verder in plaats van opnieuw te beginnen."""
        M = M_I[:3] + ['E6:16'] + M_I[:3] + ['E6:16']
        CH = ['Em', 'Em', ('Em', 'G'), 'C'] * 2
        if v10 == 11:
            M[4:] = ['D6:2 B5:2 A5:2 G5:4 A5:6', 'B5:2 D6:2 E6:2 D6:6 B5:4', 'C6:4 B5:2 C6:2 E6:8', 'D#6:16']
            CH[4:] = ['G', ('G', 'Em'), 'Am', 'B']
        for i in range(8):
            b = b0 + i
            hock(b, M[i], vel=(78, 80, 82, 78, 88, 92, 96, 92)[i], toyo=False)
            if i >= 2:                                       # onderstem: de lange noten een octaaf lager
                for pos, d, n in parse(M[i]):
                    if d >= 4:
                        a.n('toyo', b, pos, d * 0.94, n - 12, 62 + i * 4)
            for ch, s0, ln in chords_of(CH[i]):
                if i < 4:
                    t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                    t += [t[0] + 12]
                    for k in range(s0 // 2, (s0 + ln) // 2):
                        a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (62 if k % 4 == 0 else 48) + i * 4)
                if i >= 2:
                    strum(a, 'strum', b, ch, [(s0 + x, l, v - (0, 0, 52, 46, 38, 32, 26, 18)[i]) for x, l, v in huayno if x < ln and (i > 3 or x % 8 == 0)])
                st = (16, 16, 8, 8, 8, 4, 4, 4)[i]
                for k in range(0, ln, st):
                    a.n('bass', b, s0 + k, min(ln, st) - 0.6, place(CHORD[ch][0], 33), 78 + i * 4)
            if i >= 4:
                choir(b, CH[i], 36 + (i - 4) * 9)
            slag = (((0, 64),), ((0, 66), (8, 48)), ((0, 70), (8, 56)), ((0, 72), (3, 50), (8, 60)), ((0, 78), (3, 56), (8, 68), (11, 52)),
                    ((0, 84), (3, 60), (8, 74), (11, 58)), ((0, 90), (3, 66), (4, 76), (8, 86), (11, 66), (12, 78)), ((0, 96), (3, 72), (4, 84)))[i]
            for pos, v in slag:
                a.n('bombo', b, pos, 2.5, BOMBO, v)
            for k in range(0, 16, (8, 8, 4, 4, 4, 2, 2, 2)[i]):
                a.n('chaj', b, k + (4 if i < 2 else 0), 0.5, SHAKER, 40 + i * 3)
        for k in range(8):
            a.n('bombo', b0 + 7, 8 + k, 1.5 if k < 7 else 3, BOMBO, 64 + k * 8)
        for i in range(2):
            run16(b0 + 8 + i, I_RIFF[i], vel=122, toyo=True)
            groove(b0 + 8 + i, I_RIFF_CH[i])

    def hymne_bouwt(b0):
        """v16: Jordi: "ik bedoel eigenlijk dat de hymne een hele loop is": alle 8 maten van de hymne op de panfluiten, van rustig naar vol.
        v17: "dan komt de percussie weer erin van de loop": tot en met maat 8 alleen een zachte trom; het huaynoritme valt pas met de loop in."""
        for i in range(8):
            b = b0 + i
            hock(b, M_A[i], vel=(74, 75, 76, 77, 78, 79, 81, 76)[i], toyo=False)
            if i >= 2:                                       # onderstem: lange noten een octaaf lager
                for pos, d, n in parse(M_A[i]):
                    if d >= 4:
                        a.n('toyo', b, pos, d * 0.94, n - 12, 50 + i * 3)
            for ch, s0, ln in chords_of(HARM[i]):
                if i < 4:
                    t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                    t += [t[0] + 12]
                    for k in range(s0 // 2, (s0 + ln) // 2):
                        a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (60 if k % 4 == 0 else 46) + i * 4)
                if i >= 2:
                    strum(a, 'strum', b, ch, [(s0 + x, l, v - (0, 0, 54, 50, 46, 42, 37, 32)[i]) for x, l, v in huayno if x < ln and x % (8 if i < 5 else 4) == 0])
                st = (16, 16, 16, 8, 8, 8, 8, 4)[i]
                for k in range(0, ln, st):
                    a.n('bass', b, s0 + k, min(ln, st) - 0.6, place(CHORD[ch][0], 33), 78 + i * 4)
            if i >= 4:
                choir(b, HARM[i], 30 + (i - 4) * 7)
            slag = ((0, 54 + i * 4),) + (((8, 38 + i * 4),) if 2 <= i < 7 else ())
            for pos, v in slag:
                a.n('bombo', b, pos, 2.5, BOMBO, v)
            for k in (4, 12):                                # dezelfde zachte tikken als onder de panfluit
                a.n('chaj', b, k, 0.5, SHAKER, 44)
        for k in range(8):
            a.n('bombo', b0 + 7, 8 + k, 1.5 if k < 7 else 3, BOMBO, 52 + k * 8)

    def hymne_climax(b0):
        """v18: Jordi: "tussen 25 en 46 moet die dus weer opbouwen en climaxen": de hele hymne, elke twee maten een laag erbij, zoals opbouw()."""
        for i in range(8):
            b, v = b0 + i, i * 5
            hock(b, M_A[i], vel=min(116, 78 + v), toyo=False, chuli=i >= 6)       # laag 4: de hoge fluitjes, een octaaf erboven
            if 2 <= i < 4:                                   # laag 2: lage panfluit
                for pos, d, n in parse(M_A[i]):
                    if d >= 4:
                        a.n('toyo', b, pos, d * 0.94, n - 12, 62 + v)
            if i >= 4:                                       # laag 3: hoorn neemt de lage stem over, koor eronder
                lead('hoorn', b, M_A[i], 72 + v, -12)
                choir(b, HARM[i], 40 + (i - 4) * 14)
            for ch, s0, ln in chords_of(HARM[i]):
                if i < 4:
                    t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                    t += [t[0] + 12]
                    for k in range(s0 // 2, (s0 + ln) // 2):
                        a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (60 if k % 4 == 0 else 46) + i * 6)
                if i >= 2:
                    strum(a, 'strum', b, ch, [(s0 + x, l, w - (0, 0, 50, 42, 32, 24, 14, 4)[i]) for x, l, w in huayno
                                              if x < ln and (x % 8 == 0 or (3 < i < 6 and x % 4 == 0))])
                st = (16, 16, 8, 4, 2, 2, 2, 2)[i]           # bas: van hele noten naar de doorlopende achtsten van de eerste opbouw
                for k in range(0, ln, st):
                    a.n('bass', b, s0 + k, min(ln, st) - 0.4, place(CHORD[ch][0], 33), (80 if k % 4 == 0 else 66) + v)
            slag = (((0, 62),), ((0, 66), (8, 50)), ((0, 72), (3, 50), (8, 62)), ((0, 78), (3, 56), (8, 70), (11, 54)),
                    ((0, 86), (3, 64), (4, 74), (8, 82), (11, 62), (12, 74)), ((0, 92), (3, 70), (4, 80), (8, 90), (11, 70), (12, 82)))
            if i < 6:
                for pos, w in slag[i]:
                    a.n('bombo', b, pos, 2.5, BOMBO, w)
            elif i == 6:
                for pos in range(0, 16, 2):
                    a.n('bombo', b, pos, 1.8, BOMBO, 78 + pos + (12 if pos % 8 == 0 else 0))
            else:                                            # roffel die doorloopt tot in het ritmestuk (Jordi: geen stilte)
                for pos in range(16):
                    a.n('bombo', b, pos, 0.9, BOMBO, 66 + pos * 4)
                for pos in (10, 12, 14):                     # gitaar slaat door tot de volgende maat
                    strum(a, 'strum', b, 'Em', [(pos, 1.8, 84 + pos)])
            for k in range(0, 16, (8, 8, 4, 4, 2, 2, 1, 1)[i]):
                a.n('chaj', b, k + (4 if i < 2 else 0), 0.5, SHAKER, 42 + i * 4)
        for i in range(2):                                   # Jordi: "dan komt het stuk wat vanaf 8 sec in de volledige versie speelt weer erin en loopt die"
            run16(b0 + 8 + i, I_RIFF[i], vel=112, toyo=True)
            groove(b0 + 8 + i, I_RIFF_CH[i])

    om = [0]

    def top(b0):
        if wijd:
            for i in range(16):
                b, ch = b0 + i, M_T9_CH[i // 2]
                if i % 2 == 0:
                    for pos, d, n in parse(M_T9[i // 2]):
                        d = 16 - pos if (i // 2, pos) in ((5, 4), (7, 0)) else d
                        om[0] ^= 1
                        a.n(('toyo', 'toyo2')[om[0]], b, pos * 2, d * 2 - 0.2, n, 118 + (4 if pos % 8 == 0 else 0))
                    a.n('bass', b, 0, 31, place(CHORD[ch][0], 33), 80)
                t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
                t += [t[0] + 12]
                for k in range(4):                           # een gitaarnoot per tel: de puls loopt door, de rust komt van de weinige slagen
                    a.n('pluck', b, k * 4, 3.8, t[(0, 1, 2, 3, 2, 1, 2, 1)[k + 4 * (i % 2)]], 62 if k % 2 == 0 else 50)
                a.n('bombo', b, 0, 3, BOMBO, 60 if i % 2 == 0 else 46)
                a.n('chaj', b, 8, 0.5, SHAKER, 44)
            roep_bouwt(b0 + 16)
            return
        for i in range(4 if v10 == 9 else (8 if v9 else 6) if terug else 8):
            b = b0 + i
            for pos, d, n in parse((M_T9 if v9 else M_T)[i]):                  # een panfluit, in het midden (spoor toyo), geen trilling
                if v10 >= 6:
                    if v10 == 9 and i == 3 and pos:          # v13: een zin van 4 maten, de hoge noot klinkt de hele vierde maat
                        continue
                    if (i, pos) in ((5, 4), (7, 0), ((3, 0) if v10 == 9 else None)):         # laatste noot van een halve/hele zin: door tot het eind van de maat
                        d = 16 - pos
                    om[0] ^= 1
                    a.n(('toyo', 'toyo2')[om[0]], b, pos, d * 0.97, n, 118 + (4 if pos % 8 == 0 else 0))
                    continue
                a.n('toyo', b, pos, d * 0.94 if d >= 2 else 0.85, n, 118 + (4 if pos % 8 == 0 else 0))
            ch = (M_T9_CH if v9 else M_T_CH)[i]
            t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
            t += [t[0] + 12]
            for k in range(8):                               # lichte gitaar: gebroken akkoord in achtsten
                a.n('pluck', b, k * 2, 1.9, t[[0, 1, 2, 3, 2, 1, 2, 1][k]], (62 if k % 4 == 0 else 48) + (0 if v9 else max(0, i - 5) * 10))
            a.n('bass', b, 0, 15, place(CHORD[ch][0], 33), 80)
            a.n('bombo', b, 0, 3, BOMBO, 66)
            a.n('bombo', b, 8, 0.75, ARO, 40)
            for k in (4, 12):
                a.n('chaj', b, k, 0.5, SHAKER, 44)
            if i >= 6 and not v9:                                       # aanloop naar de hymne
                choir(b, ch, 56 + (i - 6) * 20)
                strum(a, 'strum', b, ch, [(x, l, v - 40 + (i - 6) * 18) for x, l, v in huayno if i == 6 or x < 8])
        if v10 >= 6:
            (hymne_climax if v10 == 14 else hymne_bouwt if v10 == 13 else roep_acht if v10 in (10, 11) else roep_bouwt)(b0 + (4 if v10 == 9 else 8))
            return
        if v10:
            naar_begin10(b0 + 8)
            return
        if terug:
            naar_begin(b0 + (8 if v9 else 6))
            return
        run16(b0 + 7, FILL, start=8, vel=98)
        for k in range(16):
            a.n('bombo', b0 + 7, k, 1.2, BOMBO, 44 + k * 5)

    def top_breed(b0):
        for i in range(8):
            for pos, d, n in parse(M_TL[i]):
                a.n('solo', b0 + 2 * i, pos, d * 0.95 if d >= 3 else 0.9, n, 116 + (6 if d >= 7 else 0))
                if d >= 4:
                    a.n('echo', b0 + 2 * i, pos + 3, min(d, 8) * 0.8, n, 44)
        for i in range(16):
            b, ch = b0 + i, M_T_CH[i // 2]
            t = sorted(place(x, 55) for x in CHORD[ch][1][:3])
            t += [t[0] + 12]
            stap = 4 if i < 4 else 2                         # gitaar: eerst per tel, daarna achtsten
            for k in range(0, 16, stap):
                a.n('pluck', b, k, stap - 0.1, t[[0, 1, 2, 3, 2, 1, 2, 1][k // 2]], (64 if k % 8 == 0 else 50) + max(0, i - 8) * 3)
            if i % 2 == 0 or i >= 8:
                a.n('bass', b, 0, 30 if i < 8 else 15, place(CHORD[ch][0], 33), 76 + i * 2)
            if i < 4:                                        # percussie komt trapsgewijs terug
                slag, sh = (), (4, 12)
            elif i < 8:
                slag, sh = ((0, BOMBO, 60),), (4, 12)
            elif i < 12:
                slag, sh = ((0, BOMBO, 72), (3, BOMBO, 50), (8, BOMBO, 64)), range(0, 16, 4)
            else:
                slag, sh = ((0, BOMBO, 84), (2, ARO, 44), (3, BOMBO, 62), (8, BOMBO, 78), (10, ARO, 44), (11, BOMBO, 60)), range(0, 16, 2)
            if i < 15:
                for pos, nt, v in slag:
                    a.n('bombo', b, pos, 2.5 if nt == BOMBO else 0.75, nt, v + max(0, i - 12) * 8)
            for k in sh:
                a.n('chaj', b, k, 0.5, SHAKER, 42 + i * 2)
            if i >= 12:
                choir(b, ch, 48 + (i - 12) * 14)
            if i in (13, 14):
                strum(a, 'strum', b, ch, [(x, l, v - 40 + (i - 13) * 16) for x, l, v in huayno if x % 8 == 0])
        run16(b0 + 15, 'F#4 A4 B4 D#5 F#5 A5 B5 D#6', start=8, vel=98)   # niet de kop van de hymne: die moet vers binnenkomen
        for k in range(16):
            a.n('bombo', b0 + 15, k, 1.2, BOMBO, 44 + k * 5)

    if v6:
        opbouw(C)
        (top_breed if breed else top)(X)
        a.tempo_changes = [] if breed else list(TEMPO7 if lang else TEMPO6)
        if terug:                                            # het tempo klimt over de hele roep, op 120 zodra de puls begint
            a.tempo_changes = [t for t in a.tempo_changes if t[0] < X + (4 if v10 == 9 else 6)] + [(X + (4 if v10 == 9 else 8 if v9 else 6) + d, q) for d, q in
                               (((0, 82), (1, 87), (2, 93), (3, 100), (3.5, 106), (4, 116), (4.5, 120)) if v10 == 6 else ((0, 82), (1, 87), (2, 94), (3, 103), (3.5, 111), (4, 120)) if v10 == 12 else ((0, 82), (2, 87), (4, 95), (5, 101), (6, 108), (7, 115), (7.5, 120)) if v10 == 13 else ((0, 82), (1, 86), (2, 91), (3, 97), (4, 104), (5, 111), (6, 119), (7, 126), (8, 120)) if v10 == 14 else ((0, 120),) if v10 >= 7 else ((0, 84), (1, 86), (2, 90), (3, 94), (4, 99), (4.5, 103), (5, 108), (5.5, 114), (6, 120)) if v10 and v10 < 4 else ((0, 84), (1, 92), (1.5, 102), (2, 112), (4, 116), (6, 120)) if v10 else
                                ((0, 84), (1, 88), (2, 95), (2.5, 100), (3, 106), (3.5, 113), (4, 120)))]
            if wijd:                                         # na de climax meteen terug naar 120
                a.tempo_changes = [t for t in TEMPO7 if t[0] < X - 1] + [(X - 1, 136), (X - 0.5, 126), (X, 120)]
    elif form == 'b':
        warm(X, range(8))
    else:
        section_a(X, full=True)                              # A3: tutti
        if V4:                                           # v4: hoorn + strijkers mee met de zampoña's
            for i in range(8):
                lead('hoorn', X + i, M_A[i], 100, -12)
                lead('str', X + i, M_A[i], 80)
        warm(X + 8, W_SHORT)

    if not v5:                                               # v5: Jordi, "de fluit zonder trilling" klinkt beter
        a.vibrato('ira', depth=8, speed=40, min_len=6, delay=4)
        a.vibrato('arca', depth=8, speed=40, min_len=6, delay=4)
    if 'quena' in has:
        a.vibrato('quena', depth=12, speed=44, min_len=5, delay=3)
    if 'tpt' in has:
        a.vibrato('tpt', depth=8, speed=50, min_len=6, delay=3)
    # v2: natuurlijker: kleine verschillen in sterkte (alle melodische partijen) en in aanzet (arca/toyo/chuli
    # spelen 0-1 tick na ira, zoals een groep blazers); slagwerk blijft strak (Jordi: ritme uitstekend)
    rnd = random.Random(1)
    for part in ('ira', 'arca', 'toyo', 'toyo2', 'chuli', 'strum', 'pluck', 'quena', 'hoorn', 'str'):
        for ev in a.parts.get(part, []):
            ev[3] = max(1, min(127, ev[3] + rnd.randint(-5, 5)))
            if part in ('arca', 'toyo', 'chuli'):
                d = rnd.randint(0, 1)
                ev[0] += d
                ev[1] += d
    order = ['ira', 'arca', 'bass', 'bombo', 'chaj'] + (['hoorn', 'str', 'strum'] if V4 else []) + ['chuli', 'koor', 'toyo'] + (['quena'] if 'quena' in has else []) + \
        (['tpt', 'trb', 'tuba'] if 'tpt' in has else []) + ([] if V4 else ['strum']) + ['pluck']
    if v5:                                                   # bij het koor levert de gitaar in, niet de fluit of het koor
        order = [x for x in order if x not in ('toyo', 'koor')]
        order[order.index('chaj') + 1:order.index('chaj') + 1] = ['toyo', 'koor']
    if v10 >= 6:
        order.insert(order.index('toyo') + 1, 'toyo2')
        order.remove('hoorn')
        order.insert(order.index('toyo'), 'hoorn')           # de hoorn draagt de opbouw
    if breed:
        order = ['solo'] + order + ['echo']
    a.build(A1, END, order)


# v2 (18 dec): Jordi koos de sikuri-bezetting; koper en quena vervallen (v1-previews blijven in docs/concept/muziek)
SONGS = [('sikuri', 'b', dict(v5=True)),                   # 618: v5
         ('sikuri', 'b', dict(v5=True, v6=True, naam='vs_mamallpa_sikuri_eind'))]   # 619: v6 (proef A), was de afgevallen 'eind'
SONGS[2:] = [('sikuri', 'b', dict(v5=True, v6=True, lang=True, naam='vs_mamallpa_koper_b')),                      # 620: v7 proef B, langere opbouw
             ('sikuri', 'b', dict(v5=True, v6=True, lang=True, breed=True, naam='vs_mamallpa_koper_eind'))]     # 621: v7 proef C, ook de brede top
SONGS.append(('sikuri', 'b', dict(v5=True, v6=True, lang=True, terug=True, naam='vs_mamallpa_quena_b')))           # 622: v8, B + de hele roep terug
SONGS[3] = ('sikuri', 'b', dict(v5=True, v6=True, lang=True, terug=True, v9=True, v10=12, naam='vs_mamallpa_koper_eind'))    # 621: v15: 8 maten panfluit (82), roep van 4 maten die versnelt, 4 maten ritme
SONGS.append(('sikuri', 'b', dict(v5=True, v6=True, lang=True, terug=True, v9=True, v10=14, naam='vs_mamallpa_quena_eind')))       # 623: v18: 8 maten panfluit (82), de hele hymne als tweede climax, het ritmestuk van 0:08, loop

if __name__ == '__main__':
    for o, f, kw in SONGS:
        make(o, f, **kw)
