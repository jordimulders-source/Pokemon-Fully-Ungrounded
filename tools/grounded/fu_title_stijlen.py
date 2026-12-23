#!/usr/bin/env python3
"""Titelthema in een andere stijl: huayno (657), samba (658), cumbia (659). Jordi, 23 dec: "Probeer 1, 2 en 4. 3 verschillende versies" en
"Let op toonhoogten en verander het nummer verder niet, op misschien het tempo na".
Dus: elke noot van mus_title blijft op dezelfde plek, even lang en even hoog; alleen de instrumenten, het (ongestemde) slagwerk en het tempo
wisselen. `controle()` vergelijkt dat noot voor noot. Het slagwerk ligt op het triolenraster van het thema zelf.
Gebruik: python3 tools/grounded/fu_title_stijlen.py"""
import os, sys
from collections import Counter
import mido
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_title
REPO, START, BAR, T = fu_title.REPO, 24, 96, 8

# klanken uit de gedeelde set (voicegroup fu), zelfde nummers als daar
CHAR, NYL, SOLO, MAR, VIB, ACC, BAS, KOOR, TBN, QUE, ZAM, KIT = 25, 24, 28, 12, 11, 21, 33, 52, 57, 74, 76, 40
TRP, HRN, STR = 56, 60, 48
BOM, RAND, SHK, CRASH = 65, 66, 50, 53
CAIXA, SUR_L, SUR_H, TAMB, AGO_H, AGO_L = 54, 57, 58, 59, 60, 61
GUI_L, GUI_S, CON_S, CON_O, TUM, BEL = 48, 49, 45, 46, 47, 52

# (spoor, oude klank) -> nieuwe klank, of [(eerste maat, laatste maat, klank), ...]; spoor 4 = hoofdmelodie, 2 = tweede stem, 6 = ostinato
STIJL = {
    'huayno': dict(tempo=.93, psg=.6, map={
        (1, 14): CHAR, (1, 1): CHAR, (1, 60): NYL, (2, 46): NYL, (2, 60): ZAM, (2, 56): QUE, (2, 73): QUE,
        (3, 58): BAS, (3, 48): BAS, (3, 56): BAS, (4, 60): ZAM, (4, 56): [(4, 15, ZAM), (26, 28, TRP), (41, 57, TRP)], (4, 48): QUE,
        (6, 48): [(0, 20, CHAR), (21, 28, STR), (29, 57, CHAR)], (6, 56): CHAR}),
    'samba': dict(tempo=1.12, psg=.5, map={
        (1, 14): VIB, (1, 1): NYL, (1, 60): TBN, (2, 46): NYL, (2, 60): TRP, (2, 56): TRP, (2, 73): QUE,
        (3, 58): BAS, (3, 48): BAS, (3, 56): BAS, (4, 60): TBN, (4, 56): TRP, (4, 48): KOOR, (6, 48): CHAR, (6, 56): CHAR}),
    'cumbia': dict(tempo=.76, psg=.5, map={
        (1, 14): MAR, (1, 1): ACC, (1, 60): NYL, (2, 46): MAR, (2, 60): ACC, (2, 56): TRP, (2, 73): QUE,
        (3, 58): BAS, (3, 48): BAS, (3, 56): BAS, (4, 60): ACC, (4, 56): [(4, 15, ACC), (26, 28, TRP), (41, 57, TRP)], (4, 48): SOLO,
        (6, 48): [(0, 20, NYL), (21, 24, MAR), (25, 57, NYL)], (6, 56): NYL}),
}
# cumbia met het originele orkest op de knallen (Jordi, 23 dec: "geen enkele van de stijlen [kan] de explosieve opening goed nadoen"):
# A = alleen de opening (maat 0-4, origineel tempo), B = ook waar die terugkomt (maat 25-28, met het cumbiaslagwerk eronder)
STIJL['cumbia_a'] = dict(STIJL['cumbia'], orkest=[(0, 4)])
STIJL['cumbia_b'] = dict(STIJL['cumbia'], orkest=[(0, 4), (25, 28)])
ORKEST = .75                                         # -V120 tegenover -V090: het orkest klinkt precies zo hard als in mus_title
# gemeten luidheid per klank (toontest in de emulator, 23 dec); zo klinkt elke partij even hard als in het origineel
RMS = {1: 2276, 14: 994, 46: 1063, 48: 2240, 56: 1198, 58: 2197, 60: 1500, 73: 2382,
       CHAR: 900, NYL: 1500, SOLO: 2690, MAR: 2700, VIB: 2370, ACC: 1590, BAS: 2530, KOOR: 2520, TBN: 2360, QUE: 2670, ZAM: 2530}
BASIS = .71                                          # -V127 tegenover -V090 van mus_title
MELODIE = 1.25                                       # spoor 4 (het thema) iets naar voren


def sterkte(spoor, oud, nieuw):
    return min(2.2, max(.55, RMS[oud] / RMS[nieuw])) * (MELODIE if spoor == 4 else 1)


def maat(tick):
    return (tick - START) // BAR + 1


def klank(m, spoor, prog, tick):
    w = m.get((spoor, prog))
    if isinstance(w, list):
        w = next((k for a, b, k in w if a <= maat(tick) <= b), None)
    return w


# slagwerk: per maat of twee maten, plek = triool-achtste (12 per maat)
def groove(stijl, bar):
    rust = 21 <= bar <= 24 or 29 <= bar <= 36        # de rustige delen van het thema
    kop = bar <= 4 or 25 <= bar <= 28 or bar in (46, 47)
    o = []
    if stijl == 'huayno':                            # bombo legüero / tinku: |B . r B . B|
        for h in (0, 6):
            o += [(h, BOM, 118), (h + 2, RAND, 80), (h + 5, BOM, 96)] if not rust else [(h, BOM, 96), (h + 3, RAND, 62)]
            if not rust and not kop:
                o += [(h + 3, BOM, 84), (h + 4, RAND, 60)]
            o += [(h + k, SHK, 74 if k == 3 else 54) for k in ((0, 2, 3, 5) if not kop else (3,))]
    elif stijl == 'samba':                           # geswingde samba: een sambamaat = een maat; 'zestienden' op 0 2 3 5 6 8 9 11
        o += [(0, SUR_H, 96), (6, SUR_L, 124)]
        if not rust:
            o += [(9, SUR_L, 88), (11, SUR_H, 92)] if bar % 2 == 0 else [(11, SUR_H, 88)]
            o += [(k, CAIXA, 104 if k in (0, 5, 9) else 62) for k in (0, 2, 3, 5, 6, 8, 9, 11)]
        if not kop:
            z = (0, 2, 3, 5, 6, 8, 9, 11)
            tele = (0, 2, 4, 5, 7) if bar % 2 else (1, 3, 4, 6)                     # teleco-teco over twee maten
            o += [(z[i], AGO_H if rust and i % 3 else AGO_L if rust else TAMB, 96 if not rust else 80) for i in tele]
        else:
            o += [(k, AGO_H if k in (0, 6) else AGO_L, 92) for k in (0, 3, 5, 6, 9)]
    else:                                            # cumbia met swing: guiro lang - kort kort, bel op de tel
        for h in (0, 6):
            o += [(h, GUI_L, 100), (h + 3, GUI_S, 92), (h + 5, GUI_S, 78)]
            if not rust:
                o += [(h, TUM, 104), (h + 3, CON_S, 92), (h + 5, CON_O, 108)]
            else:
                o += [(h + 5, CON_O, 84), (h + 3, CON_S, 66)]
            if not rust and not kop:
                o += [(h, BEL, 74), (h + 3, BEL, 62)]
    return o


PAUK = {'huayno': BOM, 'samba': SUR_H, 'cumbia': TUM}


def orkest(st, tick):
    return any(a <= maat(tick) <= b for a, b in st.get('orkest', ()))


def orkestspoor(t, st):
    """pauken/bekkens van het origineel, alleen waar het orkest speelt."""
    out, a, vorige, aan = mido.MidiTrack(), 0, 0, set()
    for x in t:
        a += x.time
        if x.type == 'note_on' and x.velocity:
            if not orkest(st, a):
                continue
            aan.add(x.note)
        elif x.type in ('note_on', 'note_off'):
            if x.note not in aan:
                continue
            aan.discard(x.note)
        if x.type == 'control_change' and x.control == 7:
            x = x.copy(value=round(x.value * ORKEST))
        out.append(x.copy(time=a - vorige)); vorige = a
    return out


def slagwerk(stijl, m):
    st, stijl = STIJL[stijl], stijl.split('_')[0]
    ev = {}
    for bar in range(5 if 'orkest' in st else 1, 57):
        for k, nt, v in groove(stijl, bar):
            ev[(START + (bar - 1) * BAR + k * T, nt)] = v
    # de paukenfiguren van het thema (fanfares) en zijn bekkens blijven op hun plek, op het slagwerk van de stijl
    a = 0
    for x in m.tracks[5]:
        a += x.time
        if x.type == 'note_on' and x.velocity and not orkest(st, a) and (maat(a) <= 4 or 25 <= maat(a) <= 28 or maat(a) >= 56):
            ev[(a, PAUK[stijl])] = min(127, x.velocity + 8)
    a = 0
    for x in m.tracks[9]:
        a += x.time
        if x.type == 'note_on' and x.velocity and not orkest(st, a) and x.note in (49, 57):
            ev[(a, CRASH)] = 84
    return [(t, t + (40 if n == CRASH else 14 if n in (BOM, SUR_L, SUR_H, GUI_L) else 6), n, v) for (t, n), v in sorted(ev.items())]


def noten(t):
    a, on, out = 0, {}, []
    for x in t:
        a += x.time
        if x.type == 'note_on' and x.velocity:
            on.setdefault(x.note, []).append(a)
        elif x.type in ('note_on', 'note_off') and on.get(x.note):
            out.append((on[x.note].pop(0), a, x.note))
    return Counter(out)


def bouw(stijl):
    src, m = mido.MidiFile(f'{REPO}/sound/songs/midi/mus_title.mid'), mido.MidiFile(f'{REPO}/sound/songs/midi/mus_title.mid')
    st = STIJL[stijl]
    for t in m.tracks:
        a = 0
        for k, x in enumerate(t):
            a += x.time
            if x.type == 'set_tempo':                # opening op het originele tempo; de vertraging die er al zit (maat 4) loopt door naar de cumbia
                f = st['tempo'] if 'orkest' not in st or maat(a) > 4 else {(4, 72): .9}.get((maat(a), (a - START) % BAR), 1)
                t[k] = x.copy(tempo=round(x.tempo / f))
    for i in range(1, 11):
        if i in (5, 9):
            continue
        t, ev, a, prog, cur, vol, gain = m.tracks[i], [], 0, None, None, 100, 1.0
        psg = i in (7, 8, 10)
        for x in t:
            a += x.time
            if x.type == 'program_change':
                prog = x.program
                if psg:
                    ev.append((a, x))
                continue
            if x.type == 'control_change' and x.control == 7:
                vol = x.value
                ev.append((a, x.copy(value=min(127, max(1, round(vol * (ORKEST if orkest(st, a) else st['psg'] if psg else gain * BASIS)))))))
                continue
            if x.type == 'control_change' and x.control == 1 and not psg and not orkest(st, a):
                x = x.copy(value=min(x.value, 2))    # diepe vibrato van het koper maakt fluiten vals
            if x.type == 'note_on' and x.velocity and not psg:
                new = prog if orkest(st, a) else klank(st['map'], i, prog, a)
                assert new is not None, (stijl, i, prog, maat(a))
                if (prog, new, orkest(st, a)) != cur:
                    cur, gain = (prog, new, orkest(st, a)), ORKEST / BASIS if orkest(st, a) else sterkte(i, prog, new)
                    ev += [(a, mido.Message('program_change', channel=x.channel, program=new)),
                           (a, mido.Message('control_change', channel=x.channel, control=7, value=min(127, max(1, round(vol * gain * BASIS)))))]
            if psg and x.type == 'note_on' and x.velocity and orkest(st, a) != bool(cur):
                cur = orkest(st, a)
                ev.append((a, mido.Message('control_change', channel=x.channel, control=7, value=max(1, round(vol * (ORKEST if cur else st['psg']))))))
            ev.append((a, x))
        nt, now = mido.MidiTrack(), 0
        for tick, x in ev:
            nt.append(x.copy(time=tick - now)); now = tick
        m.tracks[i] = nt
    for i in range(1, 11):                           # controle: elke noot zelfde plek, lengte en toonhoogte
        assert i in (5, 9) or noten(m.tracks[i]) == noten(src.tracks[i]), (stijl, i)
    ch5 = next(x.channel for x in src.tracks[5] if hasattr(x, 'channel'))
    slag = slagwerk(stijl, src)
    fu_title.VOL['slag'], fu_title.PAN['slag'] = 127 if stijl == 'huayno' else 120, 64
    if 'orkest' in st:
        vrij = min(set(range(16)) - {x.channel for t in src.tracks for x in t if hasattr(x, 'channel')})
        m.tracks[5], m.tracks[9] = orkestspoor(src.tracks[5], st), orkestspoor(src.tracks[9], st)
        m.tracks.append(fu_title.track('slag', slag, vrij, (KIT,)))
    else:
        m.tracks[5] = fu_title.track('slag', slag, ch5, (KIT,))
        del m.tracks[9]
    m.save(f'{REPO}/sound/songs/midi/mus_fu_title_{stijl}.mid')
    print(stijl, 'noten gelijk aan het origineel;', len(slag), 'slagen')


if __name__ == '__main__':
    for s in [x for x in sys.argv[1:]] or STIJL:
        bouw(s)
