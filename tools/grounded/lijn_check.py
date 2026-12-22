"""Hoeveel van het nummer speelt een enkel instrument een doorlopende lijn (6+ noten, 3+ tonen per 2 maten)?
Gebruik: python3.11 tools/grounded/lijn_check.py fu_vs_gang_kreten [meer songs]"""
import sys
import mido
for f in sys.argv[1:]:
    m=mido.MidiFile('sound/songs/midi/mus_%s.mid'%f);W=m.ticks_per_beat*8;d={};end=0
    for i,t in enumerate(m.tracks):
        T=0;pr=None
        for e in t:
            T+=e.time
            if e.type=='program_change':pr=e.program
            if e.type=='note_on' and e.velocity and pr not in (38,39,121,127) and e.note>=55: d.setdefault((T//W),{}).setdefault((i,pr),[]).append(e.note)
            end=max(end,T)
    n=end//W;h=sum(any(len(v)>=6 and len(set(v))>=3 for v in d.get(b,{}).values()) for b in range(n))
    print('%-20s %d van %d blokken van 2 maten met een doorlopende lijn van een instrument (%d%%)'%(f,h,n,100*h/n))
