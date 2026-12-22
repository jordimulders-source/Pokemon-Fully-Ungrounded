#!/usr/bin/env python3
"""Wie draagt het nummer? Gebruik: python3.11 tools/grounded/drager_studie.py <midi-bestanden> [+ <tweede groep> ...]
Per 2 maten de sterkste melodische stem boven C4 (velocity x volume, dus zonder verschil in samplesterkte).
Kolommen: programma dat het vaakst draagt, aandeel, langste reeks, aantal dragers, deel zonder drager, deel van de tijd dat
de drager klinkt, aanslagen per maat, andere lijnen met een eigen ritme. Uitkomst 22 dec: docs/concept/muziek/LAGEN_STUDIE.md."""
import mido,sys,collections,os
def meet(f):
    m=mido.MidiFile(f); ns=[]
    for i,t in enumerate(m.tracks):
        k=pr=0;vol=100;on={}
        for x in t:
            k+=x.time
            if x.type=='program_change': pr=x.program
            elif x.type=='control_change' and x.control==7: vol=x.value
            elif x.type=='note_on' and x.velocity: on[x.note]=(k,x.velocity*vol/127,pr)
            elif x.type in('note_on','note_off') and x.note in on:
                s,w,p=on.pop(x.note); q=4/m.ticks_per_beat; ns.append((s*q,k*q,x.note,w,p,i))
    W=collections.defaultdict(lambda:collections.defaultdict(list))
    for n in ns: W[int(n[0]//32)][n[5]].append(n)
    ids=[];cov=[];oth=[];on2=[];dl=[]
    for k in range(int(max(W))+1):
        st=[]; alle=[]
        for i,xs in W[k].items():
            pit=len({x[2] for x in xs}); o={round(x[0]) for x in xs}
            alle.append((o,pit,i))
            if len(xs)>=3 and pit>=3 and sum(x[2] for x in xs)/len(xs)>=60 and max(x[4] for x in xs)<120: st.append((sum(x[3] for x in xs)/len(xs),i,xs,o))
        if not st: ids.append('-'); continue
        w,i,xs,o=max(st,key=lambda x:x[0]); ids.append((i,xs[0][4])); dl.append(len(o)/2)
        c=set()
        for x in xs: c|=set(range(round(x[0]),max(round(x[0])+1,round(x[1]))))
        cov.append(len(c)/32)
        v=[o]
        for q,pit,j in alle:
            if j!=i and pit>=3 and len(q)>=3 and all(len(q&z)/len(q|z)<.6 for z in v): v.append(q)
        oth.append(len(v)-1); on2.append(len(set().union(*[q for q,_,j in alle if j!=i] or [set()]))/2)
    c=collections.Counter(p[1] for p in ids if p!='-'); top,n=c.most_common(1)[0]
    r=b=0
    for x in ids: r=r+1 if x!='-' and x[1]==top else 0; b=max(b,r)
    av=lambda l:sum(l)/len(l)
    return (os.path.basename(f)[:-4].replace('mus_',''),top,100*n/len(ids),b*2,len(c),100*ids.count('-')/len(ids),100*av(cov),av(dl),av(oth))
print('%-24s %4s %6s %5s %5s %7s %7s %6s %7s'%('','prog','aandeel','reeks','drgrs','geenlead','leadklinkt','aansl','anderelijnen'))
for g in ' '.join(sys.argv[1:]).split('+'):
    R=[meet(f) for f in g.split()]
    for r in R: print('%-24s %4d %6d%% %4dm %5d %7d%% %8d%% %6.1f %7.1f'%r)
    import statistics as st
    print('   mediaan               '+' '.join('%.1f'%st.median(x[k] for x in R) for k in range(2,9)));print()
