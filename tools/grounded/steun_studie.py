"""Gebruik: python3.11 tools/grounded/steun_studie.py <song> ... (vanuit de repo-map). Wat doen de anderen terwijl er een op de voorgrond staat? Per 2 maten, lead = sterkste niet-basspoor boven C4 (volume x velocity x aantal)."""
import sys;sys.path.insert(0,'tools/grounded')
import mido,collections
from melodie_check import vg_names
def ana(f):
    m=mido.MidiFile('sound/songs/midi/mus_%s.mid'%f);TB=m.ticks_per_beat;nm=vg_names(f);W=TB*8;S=TB/4
    win=collections.defaultdict(lambda:collections.defaultdict(list));names={}
    for i,t in enumerate(m.tracks):
        T=0;pr=0;vol=100;on={}
        for e in t:
            T+=e.time
            if e.type=='program_change':pr=e.program
            elif e.type=='control_change' and e.control==7:vol=e.value
            elif e.type=='note_on' and e.velocity:on[e.note]=(T,vol*e.velocity/127,pr)
            elif e.type in('note_on','note_off') and e.note in on:
                s,v,p=on.pop(e.note);n=nm(p)
                if 'drum' in n or 'noise' in n or p in(127,):continue
                win[s//W][(i,n)].append((s,T,e.note,v))
    r=[]
    for b,d in win.items():
        ld={k:sum(x[3]*min(x[1]-x[0],TB) for x in v) for k,v in d.items() if sum(x[2] for x in v)/len(v)>=62 and len(v)>=3}
        if not ld:continue
        L=max(ld,key=ld.get);lo={x[0] for x in d[L]};lk=sum(x[3] for x in d[L])/len(d[L])
        eig=0;mel=0;st=[]
        for k,v in d.items():
            if k==L or len(v)<3:continue
            o={x[0] for x in v};samen=len(o&lo)/max(len(o),1)
            tonen=len({x[2] for x in v})
            if samen<.7:eig+=1
            if tonen>=4 and samen<.7:mel+=1
            if sum(x[2] for x in v)/len(v)>=55:st.append(sum(x[3] for x in v)/len(v)/max(lk,1))
        allo=set().union(*[{x[0] for x in v} for k,v in d.items() if k!=L]) if len(d)>1 else set()
        gat=[x for x in range(b*W,(b+1)*W,int(TB/2)) if x not in lo]
        gv=sum(x in allo for x in gat)/max(len(gat),1)
        r.append((len(d),eig,mel,max(st or [0]),gv,L[1]))
    n=len(r);g=lambda k:sum(x[k] for x in r)/n
    c=collections.Counter(x[5] for x in r).most_common(1)[0]
    return '%-22s sporen %.1f | eigen ritme %.1f | eigen ritme+lijn %.1f | sterkste steun %3d%% | gaten gevuld %3d%% | vaakst voorop %d%% %s'%(f,g(0),g(1),g(2),100*g(3),100*g(4),100*c[1]/n,c[0])
for f in sys.argv[1:]:
    try:print(ana(f))
    except Exception as e:print(f,repr(e)[:80])
