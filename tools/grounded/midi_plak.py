"""midi_plak.py <uit.mid> <midi>@<van>-<tot> ...: plakt maten uit een of meer midi's achter elkaar (1 maat stilte ertussen, 172 bpm), om stukken of
lagen in een opname los te vergelijken. De midi's moeten dezelfde sporen hebben."""
import mido,sys
out=sys.argv[1]; segs=[(a.split('@')[0],*map(int,a.split('@')[1].split('-'))) for a in sys.argv[2:]]
ms=[mido.MidiFile(s[0]) for s in segs];B=ms[0].ticks_per_beat*4;o=mido.MidiFile(type=1,ticks_per_beat=B//4)
tot=0;L=[]
for _,a,b in segs: L.append(tot); print('start %.2f duur %.2f'%(tot*240/172,(b-a)*240/172)); tot+=b-a+1
for i in range(len(ms[0].tracks)):
    nw=[(0,0,mido.MetaMessage('set_tempo',tempo=int(60e6/172)))] if i==0 else []
    if i:
        for m,(_,a,b),st in zip(ms,segs,L):
            k=0;s={};on={};off=st*B
            for x in m.tracks[i]:
                k+=x.time
                if x.is_meta: continue
                if x.type in('note_on','note_off'):
                    if x.type=='note_on' and x.velocity:
                        if a*B<=k<b*B: on[x.note]=1;nw.append((off+k-a*B,3,x))
                    elif on.pop(x.note,0): nw.append((off+min(k,b*B)-a*B,2,x))
                elif k<=a*B: s[(x.type,getattr(x,'control',0))]=x
                elif k<b*B: nw.append((off+k-a*B,1,x))
            nw+=[(off,0,x) for x in s.values()]
    t=mido.MidiTrack();l=0
    for k,_,x in sorted(nw,key=lambda e:e[:2]): t.append(x.copy(time=k-l));l=k
    t.append(mido.MetaMessage('end_of_track',time=tot*B-l));o.tracks.append(t)
o.save(out);print('totaal',tot*240/172)
