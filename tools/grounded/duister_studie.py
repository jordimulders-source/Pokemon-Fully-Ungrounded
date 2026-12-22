"""Hoe duister is een nummer? Gebruik (repo-map): python3.11 tools/grounded/duister_studie.py <song> ...
Per achtste telt wat er samen klinkt boven de bas: kleine/grote terts, tritonus, kleine secunde; plus gemiddelde hoogte en aandeel laag (< C4)."""
import sys;sys.path.insert(0,'tools/grounded')
import mido
from melodie_check import vg_names
for f in sys.argv[1:]:
    m=mido.MidiFile('sound/songs/midi/mus_%s.mid'%f);nm=vg_names(f);st=m.ticks_per_beat//2;R=[]
    for t in m.tracks:
        T=pr=0;on={}
        for e in t:
            T+=e.time
            if e.type=='program_change':pr=e.program
            elif e.type=='note_on' and e.velocity:on[e.note]=T
            elif e.type in('note_on','note_off') and e.note in on:
                s=on.pop(e.note);n=nm(pr)
                if 'drum' in n or 'noise' in n or pr==127:continue
                R.append((s,T,e.note))
    c=dict(k3=0,g3=0,tt=0,k2=0);n=0;grid={}
    for s,e,q in R:
        for x in range(s//st,max(s//st+1,-(-e//st))):grid.setdefault(x,set()).add(q)
    for x,v in grid.items():
        b=min(v)
        if b>=52 or len(v)<3:continue
        i={(q-b)%12 for q in v};n+=1
        c['k3']+=3 in i;c['g3']+=4 in i;c['tt']+=6 in i;c['k2']+=1 in i
    h=[q for _,_,q in R]
    print('%-22s kleine terts %2d%% grote %2d%% | tritonus %2d%% | kleine secunde %2d%% | hoogte %.0f, onder C4 %d%%'%(f,*(100*c[k]/max(n,1) for k in('k3','g3','tt','k2')),sum(h)/len(h),100*sum(q<60 for q in h)/len(h)))
