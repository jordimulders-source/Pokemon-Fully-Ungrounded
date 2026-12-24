"""data.json voor de luisterpagina: noten per proefje, met het motief gemarkeerd. Gebruik (hoofdmap): python3.11 tools/grounded/motief_data.py"""
import sys, json, mido, os
sys.path.insert(0,'tools/grounded')
import motief_genres as mg
VORM={(5,3,4):1,(5,4,3):1,(5,3,3):1}
out=[]
for n,(f,titel,groep,uitleg) in mg.CLIPS.items():
    m=mido.MidiFile(mg.UIT+'mus_fu_motief_%s.mid'%n); T=next(x.tempo for t in m.tracks for x in t if x.type=='set_tempo')
    sec=lambda k:k*T/1e6/m.ticks_per_beat
    N=[];cnt=0
    for t in m.tracks:
        k=0;pr=0;on={};P=[]
        for x in t:
            k+=x.time
            if x.type=='program_change' :pr=x.program
            elif x.type=='note_on' and x.velocity:on[x.note]=k
            elif x.type in('note_on','note_off') and x.note in on:P.append([on.pop(x.note),k,x.note])
        if pr in(127,122,46,47,117,23):continue
        P.sort(); best={}                                  # bovenste noot per aanzet
        for q in P: best[q[0]]=max(best.get(q[0],q),q,key=lambda z:z[2])
        L=[best[k] for k in sorted(best)]; hit=set()
        for i in range(len(L)-3):
            iv=tuple(L[i+j+1][2]-L[i+j][2] for j in range(3))
            if iv in VORM and L[i+3][0]-L[i][0]<=48*25: hit|={id(L[i+j]) for j in range(4)}; cnt+=1
        for q in P: N.append([round(sec(q[0]),2),round(sec(q[1]),2),q[2],1 if id(q) in hit else 0])
    tempo=round(60e6/T)
    out.append(dict(id=n,titel=titel,groep=groep,uitleg=uitleg,bpm=tempo,noten=sorted(N)))
    print(n,cnt,len(N),tempo)
import subprocess
M='docs/concept/muziek/motief/'
for c in out: c['duur']=round(float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',M+c['id']+'.mp3'])),2)
open(M+'data.json','w').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in out)+'\n]\n')
