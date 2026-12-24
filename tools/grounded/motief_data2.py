"""data.json voor de luisterpagina van ronde 2: noten per proefje; 1 = thema, 2 = galop (gemerkt bij het schrijven).
Gebruik (hoofdmap): python3.11 tools/grounded/motief_data2.py"""
import contextlib, io, json, subprocess, sys
import mido
sys.path.insert(0, 'tools/grounded')
import motief_genres2 as g
M, uit = g.MAP, []
for n, (f, titel, groep, uitleg) in g.CLIPS.items():
    with contextlib.redirect_stdout(io.StringIO()): f()
    m = mido.MidiFile(g.UIT + 'mus_fu_motief_%s.mid' % n); T = next(x.tempo for t in m.tracks for x in t if x.type == 'set_tempo')
    sec = lambda k: round(k * T / 1e6 / m.ticks_per_beat, 2)
    N, tg = [], g.TAGS[n]
    for t in m.tracks:
        k = pr = 0; on = {}
        for x in t:
            k += x.time
            if x.type == 'program_change': pr = x.program
            elif x.type == 'note_on' and x.velocity: on[x.note] = k
            elif x.type in ('note_on', 'note_off') and x.note in on:
                s = on.pop(x.note)
                if pr not in (127, 122, 46, 47): N.append([sec(s), sec(k), x.note, tg.get((s, x.note), 0)])
    duur = float(subprocess.check_output(['ffprobe', '-v', '0', '-show_entries', 'format=duration', '-of', 'csv=p=0', M + n + '.mp3']))
    uit.append(dict(id=n, titel=titel, groep=groep, uitleg=uitleg, bpm=round(60e6 / T), noten=sorted(N), duur=round(duur, 2)))
open(M + 'data.json', 'w').write('[\n' + ',\n'.join(json.dumps(c, ensure_ascii=False, separators=(',', ':')) for c in uit) + '\n]\n')
print(len(uit), 'proefjes')
