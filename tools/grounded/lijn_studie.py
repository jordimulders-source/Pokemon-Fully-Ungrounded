"""lijn_studie.py <midi...>: hoeveel aanslagen het hoge register per maat heeft, hoeveel maten bijna leeg zijn en hoe lang sporen doorspelen."""
import mido,sys,collections
# melodische bezetting: hoe lang loopt een lijn door zonder gat of lange noot; per spoor per maat het ritme
for f in sys.argv[1:]:
    m=mido.MidiFile(f);T=m.ticks_per_beat;tr=[]
    for t in m.tracks[1:]:
        k=pr=0;on={};ns=[];mrk=0
        for x in t:
            k+=x.time
            if x.type=='program_change':pr=x.program
            if x.type=='note_on' and x.velocity: on[x.note]=k
            elif x.type in('note_on','note_off') and x.note in on:
                a=on.pop(x.note); ns.append((a*4/T,k*4/T,x.note,pr))
        if ns: tr.append(ns)
    end=max(n[1] for t in tr for n in t); nb=int(end//16)
    mel=[t for t in tr if sum(n[2] for n in t)/len(t)>=59 and t[0][3]<118 and len({n[2] for n in t})>4]
    onset=[len({round(n[0]) for t in mel for n in t if b*16<=n[0]<b*16+16}) for b in range(nb)]
    act=[sum(any(b*16<=n[0]<b*16+16 for n in t) for t in tr) for b in range(nb)]
    # stilte in het hoge register
    gat=[]
    for b in range(nb):
        c=set()
        for t in mel:
            for n in t: c|=set(range(max(int(n[0]),b*16),min(int(n[1])+1,b*16+16)))
        gat.append(16-len(c))
    # hoeveel maten achter elkaar speelt een spoor
    runs=[]
    for t in tr:
        bs=[any(b*16<=n[0]<b*16+16 for n in t) for b in range(nb)]; r=0
        for x in bs+[False]:
            if x:r+=1
            elif r: runs.append(r);r=0
    runs.sort(); av=lambda l:sum(l)/len(l)
    print('%-28s maten %3d | aanslagen hoog/maat %.1f, maten met <=2: %d%% | sporen actief/maat %.1f | speelreeks mediaan %d maten, reeksen van 1-2 maten: %d%%'%(f.split('mus_')[-1][:28],nb,av(onset),100*sum(o<=2 for o in onset)/nb,av(act),runs[len(runs)//2],100*sum(r<=2 for r in runs)/len(runs)))
