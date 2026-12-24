"""Schets Nevado Pass, clips 109/110 (105 met marstrommel): begin van clip 90 tot 0:14, dan de geneurie van Jordi, dan het motief. Voorgangers: clips 90-92, zie git (Jordi, 24 dec: "het werkt allebei als basis vind ik"). Alleen fluidsynth, nog geen GBA-versie. Uitvoer in de map uit SCHETS_UIT."""
import mido,subprocess,wave,re,numpy as np,os
D=os.environ.get('SCHETS_UIT','/tmp/schets').rstrip('/')+'/';os.makedirs(D,exist_ok=True);SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';R=44100
N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def p(s): return N[s[0]]+s.count('#')-s[1:].count('b')+12*(int(s[-1])+1)
class T:
    def __init__(s,bpm): s.b=bpm;s.t=[]
    def spoor(s,naam,prog,vol,pan=64,drum=False): s.t.append(dict(n=naam,p=prog,v=vol,pan=pan,d=drum,ev=[]));return s.t[-1]['ev']
    def midi(s,f,alleen=None,zonder=(),vols={}):
        m=mido.MidiFile(ticks_per_beat=480);k=mido.MidiTrack();m.tracks.append(k);k.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.b)))
        ch=0
        for t in s.t:
            c=9 if t['d'] else ch
            if not t['d']: ch+=2 if ch==8 else 1
            if (alleen and t['n'] not in alleen) or t['n'] in zonder: continue
            tr=mido.MidiTrack();m.tracks.append(tr)
            tr+= [mido.Message('program_change',channel=c,program=t['p']),mido.Message('control_change',channel=c,control=7,value=vols.get(t['n'],t['v'])),mido.Message('control_change',channel=c,control=10,value=t['pan'])]
            e=[]
            for a,l,n,v in t['ev']: e+=[(round(a*120),1,n,v),(round((a+l)*120),0,n,0)]
            q=0
            for a,o,n,v in sorted(e): tr.append(mido.Message('note_on' if o else 'note_off',channel=c,note=n,velocity=v,time=a-q));q=a
        m.save(D+f)
    def geluid(s,**k):
        s.midi('x.mid',**k);subprocess.run(['fluidsynth','-ni','-g','0.6','-r',str(R),'-F',D+'x.wav',SF,D+'x.mid'],check=True,capture_output=True)
        w=wave.open(D+'x.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768
def lijn(ev,t,tekst,v=90,leg=.95,sh=0):
    for y in tekst.split():
        a,l=y.split(':');l=float(l)
        if a!='r': ev.append((t,l*leg,p(a)+sh,v))
        t+=l
    return t
AK=dict(G='G3 B3 D4',D='F#3 A3 D4',Em='E3 G3 B3',C='E3 G3 C4',Am='E3 A3 C4',Bm='F#3 B3 D4',F='F3 A3 C4')
WT=dict(G='G2',D='D2',Em='E2',C='C2',Am='A1',Bm='B1',F='F2')
def schuur(s,naam):
    x=[(a,l,n,t['n']) for t in s.t if not t['d'] and t['n']!='uitleg' for a,l,n,v in t['ev']];z=set()
    for i,a in enumerate(x):
        for b in x[i+1:]:
            o=min(a[0]+a[1],b[0]+b[1])-max(a[0],b[0])
            if o>=2 and abs(a[2]-b[2])%12 in(1,11): z.add((a[3],b[3],round(max(a[0],b[0]),1),a[2],b[2]))
    print(naam,'schurend:',sorted(z,key=lambda q:q[2]))
def maak(s,nr,naam,motief,demp):
    schuur(s,naam)
    a=s.geluid(zonder=('uitleg',));zacht={t['n']:int(t['v']*.5) for t in s.t if t['n'] not in ('uitleg',motief)}
    b=s.geluid(vols=zacht);m=s.geluid(alleen=(motief,));rest=s.geluid(zonder=(motief,'uitleg'))
    db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9)
    e=max(x+l for t in s.t for x,l,n,v in t['ev'])*15/s.b
    kn=int((e+1.2)*R);uit=[]
    for q in (a,b):
        q=np.vstack([q,np.zeros((kn,2))])[:kn].copy();q[-R:]*=np.linspace(1,0,R)[:,None];uit+=[q/abs(q).max()*.85,np.zeros((int(.8*R),2))]
    y=np.vstack(uit);w=wave.open(f'{D}{nr}_{naam}.wav','wb');w.setparams((2,2,R,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    print(naam,'uitgelicht vanaf',round(e+2,1),'lengte',round(len(y)/R,1),'motief-dB',round(db(m),1),'rest',round(db(rest),1))
AK['A']='E3 A3 C#4';WT['A']='A1';AK['Bb']='F3 A#3 D4';WT['Bb']='A#1'
A=['B4:4 D5:2 E5:2 F#5:6 E5:2','D5:2 E5:2 D5:2 B4:2 A4:8','B4:4 D5:2 E5:2 F#5:6 A5:2','B5:2 A5:2 B5:2 C#6:2 A5:8','D6:4 B5:2 A5:2 B5:6 A5:2','F#5:2 A5:2 F#5:2 E5:2 D5:8','E5:4 G5:2 A5:2 B5:6 A5:2','G5:2 A5:2 B5:2 C#6:2 A5:8']
MAAT=24
def zw(x): b=int(x//4);r=x-4*b;return 4*b+r*4/3 if r<=2 else 4*b+8/3+(r-2)*2/3      # elke tel in drieen: de tweede helft valt op het derde deel
def lz(ev,t,tekst,v,leg=.94,sh=0):
    q=0
    for y in tekst.split():
        a,l=y.split(':');l=float(l);x0,x1=zw(q),zw(q+l)
        if a!='r': ev.append((t+x0,(x1-x0)*leg,p(a)+sh,v+(6 if q%4==0 else 0)))
        q+=l
    assert q==16,tekst
WIJD=['D5:8 F#5:4 D5:4','E5:12 C#5:4','F#5:8 A5:4 F#5:4','E5:16','D5:8 G5:4 B5:4','A5:12 F#5:4','F5:8 A#5:4 F5:4','G5:8 C6:8']
CA=['Bm','A','D','A','G','D','Bb','C'];CB=['Bm','D','Bm','A','G','D','Em','A']
s=T(138)
fl=s.spoor('mel',73,100);ho=s.spoor('mel2',60,108,76);tr=s.spoor('mel3',56,92,58);gt=s.spoor('gt',25,84,40);bas=s.spoor('bas',33,112);tb=s.spoor('pauk',47,100);st=s.spoor('str',48,74);ha=s.spoor('harp',46,66,88);dr=s.spoor('drum',0,98,drum=True)
D3=4/3
# aanloop: alles rent samen omhoog, twee tellen
loop='A4 B4 C#5 D5 E5 F#5 G5 A5 B5 C#6 D6 E6'.split()
for i,a in enumerate(loop):
    for ev,sh,v in ((fl,0,80),(ho,-12,80),(st,-12,84)): ev.append((8+i*2/3,.62,p(a)+sh,v+i*2))
for i in range(6): dr.append((8+i*D3,1,(43,43,45,45,47,38)[i],78+i*6))
tb.append((8,2.4,p('A2'),90));tb.append((12,2.4,p('A2'),104))
# marstrommel (route_studie.py: Hoenn-routes hebben 1-2,5 snareslagen per tel, 70% naast de tel; steden bijna geen). Eigen patroon.
# per slag: (tel, derde van de tel, kracht); accenten op tel 2 en 4, zachte slagen ertussen, om de maat een roffeltje
MARS=[[(0,0,84),(0,2,60),(1,0,112),(1,2,64),(2,0,80),(2,1,56),(2,2,64),(3,0,112),(3,2,70)],
      [(0,0,84),(0,2,60),(1,0,112),(1,1,54),(1,2,64),(2,0,86),(3,0,72),(3,.5,52),(3,1,58),(3,1.5,62),(3,2,72),(3,2.5,82)]]
def mars(t,i,deel):
    for b,d,v in MARS[i%2]: dr.append((t+4*b+d*D3,.6,38,min(120,v+4*deel)))
def maat(t,c,i,deel):
    k=[p(x) for x in AK[c].split()];r=p(WT[c]);r+=12 if r<28 else 0
    for b in range(4):
        q=t+4*b
        bas.append((q,2.3,r if b!=3 else r+7,104 if b%2==0 else 90));bas.append((q+2*D3,1.1,r,84))
        for x,l,v in ((0,2.3,84 if b%2==0 else 72),(2*D3,1.1,62)):
            for j,n in enumerate(k): gt.append((q+x+j*.09,l,n+12,v))
        for x,v in ((0,50),(2*D3,38)): dr.append((q+x,1,42,v))
        for j in range(3): ha.append((q+j*D3,1.2,k[j]+12,50))
    for x in (0,8): dr.append((t+x,1,36,100))
    mars(t,i,deel)
    tb.append((t,3,r if r>=36 else r+12,98));tb.append((t+2*D3,1.2,r if r>=36 else r+12,72))
    for n in k: st.append((t,15.7,n+12,54 if deel==0 else 64))
    if i in (3,7):
        for j in range(6): dr.append((t+8+j*D3,1,(47,47,45,45,43,43)[j],82+j*4))
for i in range(7):
    t=16*(i+1);maat(t,CA[i],i,0);lz(ho,t,WIJD[i],98,.96,-12);lz(fl,t,WIJD[i],84,.96)
# maat 8 (0:14) = de tweede aanloop: Jordi's tongroffel aan het begin van zijn eerste opname duurt precies een maat
t=128;maat(t,'A',7,0)
for i,a in enumerate('A3 B3 C#4 D4 E4 F#4 G4 A4 B4 C#5 D5 E5'.split()):
    for ev,sh in ((ho,0),(fl,12),(st,0)): ev.append((t+i*D3,1.25,p(a)+sh,78+i*3))
# de tweede geneurie van Jordi (24 dec), acht zinnen van twee maten, in de galop
AK['F#m']='F#3 A3 C#4';WT['F#m']='F#1'
Z=['A3:.5 A3:.5 D4:1 F#4:1 D4:1 E4:2 C#4:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 G4:1 E4:2 D4:1.4 r:.6','A3:.5 B3:.5 D4:.5 B3:.5 F#4:1 A4:1 A4:2 F#4:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 E5:1 E5:2 D5:1.4 r:.6',
   'C#4:.5 C#4:.5 E4:1 G4:1 E4:1 D4:2 A3:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 G4:1 E4:2 D4:1.4 r:.6','A3:.5 C#4:.5 E4:1 A4:1 C#5:1 C#5:2 A4:1.4 r:.6','E4:1 G4:1 B4:1 E5:1 E5:2 D5:2']
CJ='D A Em G D Bm Em C A D Em G A F#m Em C'.split();KOPER={3:0,6:4,7:8};br=s.spoor('mel4',61,84,76)
def maten(z):
    uit,q=[[],[]],0
    for y in z.replace('1.4 r:.6','1.5 r:.5').split():
        a,l=y.split(':');l=float(l)*4;uit[int(q//16)].append(f'{a}:{l:g}');q+=l
    return [' '.join(x) for x in uit]
for i,z in enumerate(Z):
    for j,m in enumerate(maten(z)):
        n=2*i+j;t=144+16*n;kop=i in KOPER;maat(t,CJ[n],3 if n in(7,15) else n%2,int(i>=4 or kop))
        lz(ho,t,m,92 if kop else 104,.94);lz(fl,t,m,84,.94,12)
        if kop: lz(tr,t,m,102+KOPER[i],.92);lz(br,t,m,90+KOPER[i],.92)
for i in range(8):
    t=400+16*i;maat(t,CB[i],i,1);lz(tr,t,A[i],104,.9);lz(br,t,A[i],92,.9,-12);lz(ho,t,A[i],90,.9,-12);lz(fl,t,A[i],84,.9)
for t in (16,144,240,272,336,368,400,464): dr.append((t,5,49,96))
e=528
for a in ('D5','A4'): st.append((e,7,p(a),80))
tr.append((e,7,p('D5'),96));ho.append((e,7,p('F#4'),92));fl.append((e,7,p('A5'),80));bas.append((e,7,p('D2'),104));tb.append((e,6,p('D2'),104));dr+=[(e,1,36,110),(e,6,49,100)]

def maakt(nr,naam,TP):
    def midi(f,**k):
        T.midi(s,f,**k);m=mido.MidiFile(D+f);k0=m.tracks[0];k0.clear();q=0
        for t,b in TP: k0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(b),time=t*120-q));q=t*120
        m.save(D+f)
    s.midi=midi
    def sec(t): return sum((min(t,c)-a)*15/b for (a,b),c in zip(TP,[x[0] for x in TP[1:]]+[1e9]) if t>a)
    schuur(s,naam);a=s.geluid();n=int((sec(e+7)+1)*R);a=np.vstack([a,np.zeros((n,2))])[:n].copy();a[-R:]*=np.linspace(1,0,R)[:,None];a=a/abs(a).max()*.88
    w=wave.open(f'{D}{nr}_{naam}.wav','wb');w.setparams((2,2,R,0,'NONE',''));w.writeframes((a*32767).astype('<i2').tobytes());w.close()
    print(nr,'aanloop 2',round(sec(128),1),'zinnen',[round(sec(144+32*i),1) for i in range(8)],'motief',round(sec(400),1),'haar noten',round(sec(496),1),'slot',round(sec(e),1),'lengte',round(n/R,1))
dv=next(q for q in s.t if q['n']=='drum');pv=next(q for q in s.t if q['n']=='pauk')
TP=[(0,138),(136,135),(140,130),(144,126)]
dv['v']=112;maakt(109,'marstrommel',TP)
dv['v']=127;pv['v']=112
for q in s.t:
    if q['n'] in ('gt','str','harp','bas'): q['v']=int(q['v']*.9)
maakt(110,'marstrommel_voorop',TP)
