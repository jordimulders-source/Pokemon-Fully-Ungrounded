#!/usr/bin/env python3
"""Neemt de motiefproefjes van motief_genres.py op uit de echte game (stereo) zonder ze in de repo aan de ROM toe te voegen:
songs.h, song_table.inc en midi.cfg worden tijdelijk aangevuld (nummers 661 en verder) en daarna precies teruggezet.
Gebruik (hoofdmap): python3.11 tools/grounded/motief_opnemen.py <werkmap> [naam ...]
Uitvoer: docs/concept/muziek/motief/<naam>.mp3. Daarna `make` voor een schone ROM."""
import glob, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
if os.environ.get('MOTIEF') == '2':                                  # ronde 2: motief_genres2.py -> motief/r2/
    import motief_genres2 as mg
    UIT = mg.MAP
elif os.environ.get('MOTIEF') == 'huacasa':                          # Battle! Huacasa: fu_huacasa.py -> muziek/huacasa/
    import fu_huacasa as mg
    UIT = mg.MAP
elif os.environ.get('MOTIEF') == 'disco':                            # Discogrot: fu_disco.py -> muziek/discogrot/
    import fu_disco as mg
    UIT = mg.MAP
elif os.environ.get('MOTIEF') == 'huacasa2':
    import fu_huacasa2 as mg
    UIT = mg.MAP
elif os.environ.get('MOTIEF') == 'kandidaten':                       # mogelijke nummers: fu_kandidaten.py -> muziek/kandidaten/
    import fu_kandidaten as mg
    UIT = mg.MAP
elif os.environ.get('MOTIEF') == 'wild':                             # Battle! Wild: fu_wild.py -> muziek/wild/
    import fu_wild as mg
    UIT = mg.MAP
else:
    import motief_genres as mg
    UIT = 'docs/concept/muziek/motief/'
MID = 'sound/songs/midi/'
VOL = json.load(open(UIT + 'volume.json')) if os.path.exists(UIT + 'volume.json') else {}
werk = os.path.abspath(sys.argv[1]); namen = sys.argv[2:] or list(mg.CLIPS)
os.makedirs(mg.UIT, exist_ok=True)
for n in namen:
    mg.CLIPS[n][0]()
if os.environ.get('MOTIEF') in ('disco', 'kandidaten'):              # draagt een partij alles, dan geen opname (Jordi, 27 dec)
    import solist_check
    assert all([solist_check.paden(getattr(mg, 'BPM', {}).get(n, 112), [mg.UIT + 'mus_fu_motief_%s.mid' % n]) for n in namen]), 'solist_check: eerst herschrijven'
B = ['include/constants/songs.h', 'sound/song_table.inc', MID + 'midi.cfg']
oud = {f: open(f).read() for f in B}
try:
    s = oud[B[0]]; anker = re.search(r'#define MUS_FU_VS_KLUNP.*\n', s)
    open(B[0], 'w').write(s[:anker.end()] + ''.join('#define MUS_MOTIEF_%s %d\n' % (n.upper(), 661 + i) for i, n in enumerate(namen)) + s[anker.end():])
    s = oud[B[1]]; r = '\tsong mus_fu_vs_klunp, MUSIC_PLAYER_BGM, 0 @ 660\n'; assert r in s
    open(B[1], 'w').write(s.replace(r, r + ''.join('\tsong mus_fu_motief_%s, MUSIC_PLAYER_BGM, 0\n' % n for n in namen)))
    open(B[2], 'w').write(oud[B[2]].rstrip('\n') + '\n' + ''.join('mus_fu_motief_%s.mid: -E -R50 -G_fu -V%03d\n' % (n, VOL.get(n, 100)) for n in namen))
    for n in namen:
        shutil.copy(mg.UIT + 'mus_fu_motief_%s.mid' % n, MID)
    subprocess.run([sys.executable, 'tools/grounded/maptools/batchrec.py', werk] + ['MUS_MOTIEF_%s:%d' % (n.upper(), mg.DUUR[n] + 4) for n in namen],
                   env=dict(os.environ, STEREO='1'), check=True)
finally:
    for f in B:
        open(f, 'w').write(oud[f])
    for f in glob.glob(MID + 'mus_fu_motief_*'):
        os.remove(f)
for n in namen:                                                     # stilte vooraf weg, einde uitfaden, alles even hard
    w, d = os.path.join(werk, 'mus_motief_%s.wav' % n), mg.DUUR[n]
    if os.environ.get('MOTIEF') in ('disco', 'kandidaten', 'wild'):  # een vaste versterking per clip, zodat de opbouw hoorbaar blijft
        t = subprocess.run(['ffmpeg', '-i', w, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        hard = 'volume=%.1fdB,alimiter=limit=0.75:level=false' % (-16 - float(re.findall(r'I:\s+(-[\d.]+) LUFS', t)[-1]))
    else:
        hard = 'loudnorm=I=-16:TP=-1.5:LRA=11'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,atrim=0:%g,'
                    'afade=t=out:st=%g:d=0.6,%s' % (d, d - .6, hard), '-ar', '44100', '-b:a', '128k', UIT + n + '.mp3'], check=True)
print('klaar:', len(namen))
