#!/usr/bin/env python3
"""Proefintro's voor Battle! Trainer (26 dec, op verzoek van Jordi: "probeer te onderzoeken of het nog beter kan"). Het goedgekeurde
nummer (song 624) blijft ongewijzigd: maten die blijven worden noot voor noot uit zijn MIDI gehaald.
Uitgangspunt: wat Johto en FireRed (Jordi: "persoonlijk de lekkerste") delen: een vaste hoge noot, daaronder een zakkende lijn en
een tweede partij met een eigen lijn. De vaste noot staat hier op 3-3-2, net als de stoot 0-3-6 van ons eigen nummer.
Gebruik (hoofdmap): python3.11 tools/grounded/trainer_intro_proef.py [werkmap om op te nemen]"""
import os, re, subprocess, sys, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, 'tools/grounded')
import mido
from fu_themes import Arr, p, drums, BAR, S, KICK, SNARE, CRASH, MID
from fu_trainer_battle import TRACKS, ORDER, RUN
BRON = MID + 'mus_fu_vs_trainer_a.mid'


def lees():
    m = mido.MidiFile(BRON); f = BAR / (m.ticks_per_beat * 4); out = {}
    for t, (naam, *_) in zip(m.tracks[1:], TRACKS):
        k, aan, ev = 0, {}, []
        for x in t:
            k += x.time
            if x.type == 'note_on' and x.velocity:
                aan[x.note] = (k, x.velocity)
            elif x.type in ('note_on', 'note_off') and x.note in aan:
                s, v = aan.pop(x.note); ev.append([int(s * f), int(k * f), x.note, v])
        out[naam] = ev
    return out


OUD = lees()


def maat(a, doel, bron, zonder=()):
    """kopieert maat `bron` van het goedgekeurde nummer naar maat `doel`."""
    for part, ev in OUD.items():
        if part not in zonder:
            a.parts[part] += [[s + (doel - bron) * BAR, e + (doel - bron) * BAR, n, v] for s, e, n, v in ev if s // BAR == bron]


def val(a, maten):
    """vaste hoge C#6 op 3-3-2 met een chromatisch zakkende lijn ertussen (begint op C6)."""
    n = 84
    for b in range(maten):
        for q in range(16):
            if q in (0, 3, 6, 8, 11, 14):
                a.n('str', b, q, 0.9, p('C#6'), 116); a.n('sqA', b, q, 0.9, p('C#5'), 118)   # blokgolf kost geen stem
            else:
                a.n('str', b, q, 0.9, n, 106); a.n('sqA', b, q, 0.9, n - 12, 92); n -= 1


def zaag(a, van, tellen, vel=106):
    """lage partij: zaagtand in halve tonen vanaf D4 (trombone); de laatste tel klimt naar de D (A B C# Eb)."""
    for t in range(tellen):
        nn = [45, 47, 49, 51] if t == tellen - 1 else [62 - 2 * t - i for i in range(4)]
        if t == tellen - 1 and tellen <= 4:
            nn = [x + 12 for x in nn]
        for i, x in enumerate(nn):
            a.n('trb', van, t * 4 + i, 0.9, x, vel + (10 if i == 0 else 0) + t)
            a.n('sqB', van, t * 4 + i, 0.9, x, 116)


def pauk(a, maten):
    N = maten * 16 - 1
    for j in range(0, N, 2):                                  # achtsten: zestienden kosten te veel stemmen
        if j >= 16 and j - 16 not in (2, 4, 10):              # maat 2: de bas speelt de A al
            continue
        a.n('timp', 0, j, 0.9, p('A1'), 84 + j * 36 // N)
    a.parts['kit'] = [e for e in a.parts['kit'] if e[0] >= BAR or e[2] != CRASH]
    a.n('kit', 0, 0, 2, CRASH, 100)


def klim(a, b):
    """maat 2: hoorn klimt in achtsten tegen de val in, bas valt in, roffel."""
    for j in range(8):
        a.n('horn', b, j * 2, 1.6, 66 + j, 84 + 3 * j)
        a.n('bass', b, j * 2, 1.5, p('A1') if j < 7 else p('Eb2'), 96 + 2 * j)
    for q in (8, 10, 12, 13, 14, 15):
        a.n('kit', b, q, 0.75, SNARE, 56 + 4 * q - 24)


def motief2(a, b):
    """het motief, tweede keer: een terts hoger als antwoord."""
    for part, sh, v in (('tpt', 0, 114), ('horn', -12, 108), ('str', 12, 100)):
        a.line(part, b, 'F5:2 F5:2 F5:2 r:2 A5:2 G5:1 F#5:1 F5:4', vel=v, shift=sh, legato=0.7)
    for pos in (0, 2, 4, 12):
        a.n('timp', b, pos, 1, p('D2'), 112)
    drums(a, 'kit', b, [(0, 116), (2, 110), (4, 116), (12, 116)], KICK, ln=1)
    a.n('tom', b, 6, 0.9, 53, 104); a.n('tom', b, 7, 0.9, 50, 108)


def motief_op_groove(a, b):
    maat(a, b, 2, zonder=('tpt', 'horn', 'organ'))            # groove zonder de opmaat Bb-C: daar klinkt nu het motief
    maat(a, b, 1, zonder=('kit', 'timp', 'str'))


def bouw(naam, soort):
    a = Arr('motief_' + naam, 188, TRACKS); a.strict = True
    if soort == 'lijn':                                       # 6 maten, ons loopje + een tweede partij
        maat(a, 0, 0, zonder=('organ', 'timp')); pauk(a, 1); zaag(a, 0, 4); v = 1;   # trombone in plaats van orgel (stemmen)
        rest = [1, 2, 3, 4, 5]
    elif soort == 'val6':                                     # 6 maten: 2 val, motief over het begin van de groove
        val(a, 2); zaag(a, 0, 8); pauk(a, 2); klim(a, 1); motief_op_groove(a, 2); v = 3; rest = [3, 4, 5]
    elif soort == 'val8':                                     # 8 maten: 2 val, motief + antwoord, groove 4
        val(a, 2); zaag(a, 0, 8); pauk(a, 2); klim(a, 1); maat(a, 2, 1); motief2(a, 3); v = 4; rest = [2, 3, 4, 5]
    elif soort == 'mix8':                                     # 8 maten: 1 val + ons loopje, motief + antwoord, groove 4
        val(a, 1); zaag(a, 0, 8); pauk(a, 2)
        maat(a, 1, 0, zonder=('timp', 'kit', 'organ')); klim(a, 1); maat(a, 2, 1); motief2(a, 3); v = 4; rest = [2, 3, 4, 5]
    for i, b in enumerate(rest + list(range(6, 14))):
        maat(a, v + i, b)
    begin = v + len(rest)
    a.ccs['tpt'] += [(begin * BAR - 1, 7, 122)]
    a.build(begin, begin + 8, ORDER)


V = {'tr_lijn': 'lijn', 'tr_val6': 'val6', 'tr_val8': 'val8', 'tr_mix8': 'mix8'}
if __name__ == '__main__':
    B = ['include/constants/songs.h', 'sound/song_table.inc', MID + 'midi.cfg']
    oud = {f: open(f).read() for f in B}
    try:
        for n, s in V.items():
            bouw(n, s)
        if len(sys.argv) > 1:
            s = oud[B[0]]; m = re.search(r'#define MUS_FU_TITLE_CUMBIA.*\n', s)
            open(B[0], 'w').write(s[:m.end()] + ''.join('#define MUS_FU_MOTIEF_%s %d\n' % (n.upper(), 660 + i) for i, n in enumerate(V)) + s[m.end():])
            r = '\tsong mus_fu_title_cumbia, MUSIC_PLAYER_BGM, 0 @ 659\n'; assert r in oud[B[1]]
            open(B[1], 'w').write(oud[B[1]].replace(r, r + ''.join('\tsong mus_fu_motief_%s, MUSIC_PLAYER_BGM, 0\n' % n for n in V)))
            open(B[2], 'w').write(oud[B[2]].rstrip('\n') + '\n' + ''.join('mus_fu_motief_%s.mid: -E -R50 -G_fu -V076\n' % n for n in V))
            # eerst stilte: anders klinkt het menupiepje over de eerste noot
            br = open('tools/grounded/maptools/batchrec.py').read().replace("'playbgm %s, FALSE'", "'fadeoutbgm 0; delay 90; playbgm %s, FALSE'")
            br = re.sub(r'^HERE = .*$', 'HERE = %r' % os.path.abspath('tools/grounded/maptools'), br, flags=re.M)
            os.makedirs(sys.argv[1], exist_ok=True); q = os.path.join(sys.argv[1], 'batchrec_stil.py'); open(q, 'w').write(br)
            subprocess.run([sys.executable, q, sys.argv[1]] + ['MUS_FU_MOTIEF_%s:26' % n.upper() for n in V] + ['MUS_FU_VS_TRAINER_A:24'],
                           env=dict(os.environ, STEREO='1'), check=True)
    finally:
        for f in B:
            open(f, 'w').write(oud[f])
        if len(sys.argv) > 1:
            for f in glob.glob(MID + 'mus_fu_motief_*'):
                os.remove(f)
