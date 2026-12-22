#!/usr/bin/env python3
"""Hoeveel energie heeft een nummer? Tempo, noten per seconde, inzetmomenten per seconde (zonder drums) en nootlengte. Gen 3-gevechten: ±7 inzetmomenten/s,
mediaan 0,15 s (Jordi over Battle! Gang dembow v1, 2,5/s en 0,25 s: "melancholisch traag"). Gebruik: python3.11 tools/grounded/energie_studie.py <song zonder mus_> ..."""
import mido,sys
for f in sys.argv[1:]:
    m=mido.MidiFile('sound/songs/midi/mus_%s.mid'%f);T=m.ticks_per_beat
    bpm=[60e6/e.tempo for t in m.tracks for e in t if e.type=='set_tempo'][0]
    ons=[];dur=[];end=0;per=[]
    for t in m.tracks:
        now=0;on={};n=0;dr=False
        for e in t:
            now+=e.time
            if e.type=='program_change' and e.program==127 or getattr(e,'channel',0)==9: dr=True
            if e.type=='note_on' and e.velocity: on[e.note]=now;n+=1;ons.append((now,dr))
            elif e.type in('note_off','note_on') and e.note in on: 
                if not dr: dur.append((now-on.pop(e.note))/T*60/bpm)
                else: on.pop(e.note)
        end=max(end,now)
    sec=end/T*60/bpm
    slots=len({(o//(T//4)) for o,d in ons if not d})
    dur.sort()
    print('%-22s %4.0f bpm | toonnoten/s %4.1f | verschillende inzetmomenten/s %3.1f | nootlengte mediaan %.2fs, 90%% %.2fs'%(f,bpm,sum(not d for o,d in ons)/sec,slots/sec,dur[len(dur)//2],dur[len(dur)*9//10]))
