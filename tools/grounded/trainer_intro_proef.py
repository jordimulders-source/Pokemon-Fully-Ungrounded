#!/usr/bin/env python3
"""Proefintro's voor Battle! Trainer (26 dec, op verzoek van Jordi: "probeer te onderzoeken of het nog beter kan"). Het goedgekeurde
nummer (song 624) blijft ongewijzigd: maten die blijven worden noot voor noot uit zijn MIDI gehaald.
Ronde 2: loopje + motief (maten 1-2) herhalen, letterlijk of met een ander toonpatroon (Jordi). Geen extra lagen: ronde 1
(extra lijnen, zaagtand) klonk "warrig omdat er opeens geluiden over elkaar heen gaan".
Gebruik (hoofdmap): python3.11 tools/grounded/trainer_intro_proef.py [werkmap om op te nemen]"""
import os, re, subprocess, sys, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, 'tools/grounded')
import mido
from fu_themes import Arr, p, BAR, S, MID
from fu_trainer_battle import TRACKS, ORDER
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


def maat(a, doel, bron, noten=None):
    """kopieert maat `bron` van het goedgekeurde nummer naar maat `doel`; noten = {positie in 16en: noot} op de hoogte van de
    strijkers (loopje) of de trompet (motief): alleen de toonhoogte verandert, elk instrument houdt zijn eigen octaaf."""
    ref = {(s % BAR) // S: n for s, e, n, v in OUD['str' if bron == 0 else 'tpt'] if s // BAR == bron}
    for part, ev in OUD.items():
        for s, e, n, v in ev:
            if s // BAR != bron:
                continue
            if noten and part in ('str', 'organ', 'tpt', 'horn'):
                q = (s % BAR) // S
                n += noten[q] - ref[q]
            a.parts[part].append([s + (doel - bron) * BAR, e + (doel - bron) * BAR, n, v])


def rij(tekst, plekken):
    return dict(zip(plekken, [p(x) for x in tekst.split()]))


Z, M = range(16), (0, 2, 4, 8, 10, 11, 12)                      # plekken van het loopje en van het motief
LOOP_TERTS = rij('F6 E6 D6 C#6 Bb5 A5 G5 F5 E5 F5 G5 A5 Bb5 C#6 D6 E6', Z)      # hetzelfde loopje een terts hoger
LOOP_OMHOOG = rij('Bb3 C#4 D4 E4 F4 G4 A4 Bb4 C#5 D5 E5 F5 G5 A5 Bb5 C#6', Z)   # een lange klim tot dezelfde C#
MOTIEF_TERTS = rij('F5 F5 F5 A5 G5 F#5 F5', M)
MOTIEF_VRAAG = rij('D5 D5 D5 F5 G5 G#5 A5', M)                  # staart gespiegeld: eindigt open op A
# ronde 2: maten 1-2 (loopje + motief) nog een keer; per versie (loopje 1, motief 1, loopje 2, motief 2), None = zoals het is
V = {'tr_zelfde': (None, None, None, None), 'tr_terts': (None, None, LOOP_TERTS, MOTIEF_TERTS),
     'tr_vraag': (None, MOTIEF_VRAAG, None, None), 'tr_omhoog': (None, None, LOOP_OMHOOG, None)}


def bouw(naam, noten):
    a = Arr('motief_' + naam, 188, TRACKS); a.strict = True
    for i, x in enumerate(noten):
        maat(a, i, i % 2, x)
    for b in range(2, 14):
        maat(a, b + 2, b)
    a.ccs['tpt'] += [(8 * BAR - 1, 7, 122)]
    a.build(8, 16, ORDER)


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
