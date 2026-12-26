#!/usr/bin/env python3
"""Neemt versies van Battle! Bleb Florp op uit de echte game (stereo). De extra versies (alles behalve vs_bleb en vs_klunp) staan niet in de ROM:
songs.h, song_table.inc en midi.cfg worden tijdelijk aangevuld (661 en verder) en daarna precies teruggezet.
Gebruik (hoofdmap): python3.11 tools/grounded/bleb_opnemen.py <werkmap> naam:seconden[:V] ...   (V = -V in midi.cfg, standaard 120)
Uitvoer: <werkmap>/mus_fu_<naam>.wav. Daarna `make` voor een schone ROM."""
import os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
werk = os.path.abspath(sys.argv[1]); it = [(x.split(':') + ['120'])[:3] for x in sys.argv[2:]]
B = ['include/constants/songs.h', 'sound/song_table.inc', 'sound/songs/midi/midi.cfg']
oud = {f: open(f).read() for f in B}
extra = [(n, v) for n, _, v in it if n not in ('vs_bleb', 'vs_klunp')]
try:
    s = oud[B[0]]; m = re.search(r'#define MUS_FU_VS_KLUNP.*\n', s)
    open(B[0], 'w').write(s[:m.end()] + ''.join('#define MUS_FU_%s %d\n' % (n.upper(), 661 + i) for i, (n, _) in enumerate(extra)) + s[m.end():])
    r = '\tsong mus_fu_vs_klunp, MUSIC_PLAYER_BGM, 0 @ 660\n'; assert r in oud[B[1]]
    open(B[1], 'w').write(oud[B[1]].replace(r, r + ''.join('\tsong mus_fu_%s, MUSIC_PLAYER_BGM, 0\n' % n for n, _ in extra)))
    open(B[2], 'w').write(oud[B[2]].rstrip('\n') + '\n' + ''.join('mus_fu_%s.mid: -E -R50 -G_fu -V%03d\n' % (n, int(v)) for n, v in extra))
    subprocess.run([sys.executable, 'tools/grounded/maptools/batchrec.py', werk] + ['MUS_FU_%s:%s' % (n.upper(), d) for n, d, _ in it],
                   env=dict(os.environ, STEREO='1'), check=True)
finally:
    for f in B:
        open(f, 'w').write(oud[f])
