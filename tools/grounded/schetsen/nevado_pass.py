"""Schets Nevado Pass, clip 92: vertrek, sneeuw, motief. Voorganger: clips 90 en 91, zie git (Jordi, 24 dec: "het werkt allebei als basis vind ik"). Alleen fluidsynth, nog geen GBA-versie. Uitvoer in de map uit SCHETS_UIT."""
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
def maat(t,c,i,deel):
    k=[p(x) for x in AK[c].split()];r=p(WT[c]);r+=12 if r<28 else 0
    for b in range(4):
        q=t+4*b
        bas.append((q,2.3,r if b!=3 else r+7,104 if b%2==0 else 90));bas.append((q+2*D3,1.1,r,84))
        for x,l,v in ((0,2.3,84 if b%2==0 else 72),(2*D3,1.1,62)):
            for j,n in enumerate(k): gt.append((q+x+j*.09,l,n+12,v))
        for x,v in ((0,74),(D3,44),(2*D3,60)): dr.append((q+x,1,42,v))
        for j in range(3): ha.append((q+j*D3,1.2,k[j]+12,50))
    for x in (0,8,8+2*D3): dr.append((t+x,1,36,106))
    for x in (4,12): dr.append((t+x,1,38,94))
    tb.append((t,3,r if r>=36 else r+12,98));tb.append((t+2*D3,1.2,r if r>=36 else r+12,72))
    for n in k: st.append((t,15.7,n+12,54 if deel==0 else 64))
    if i in (3,7):
        for j in range(6): dr.append((t+8+j*D3,1,(47,47,45,45,43,43)[j],82+j*4))
for i in range(8):
    t=16*(i+1);maat(t,CA[i],i,0);lz(ho,t,WIJD[i],98,.96,-12);lz(fl,t,WIJD[i],84,.96)
CS=['G','D','Bb','F','G','D','Em','A']
SNEEUW=['B5:8 D6:8','A5:12 F#5:4','A#5:8 D6:8','C6:12 A5:4','B5:8 G5:4 B5:4','A5:16','G5:8 B5:8','A5:8 C#6:8']
gl=s.spoor('mel4',9,82,72);ko=s.spoor('koor',52,62,52)
def sneeuwmaat(t,c,i):
    k=[p(x) for x in AK[c].split()];r=p(WT[c]);r+=12 if r<28 else 0;up=[k[0]+12,k[1]+12,k[2]+12,k[0]+24,k[2]+12,k[1]+12]
    bas.append((t,7.6,r,88));bas.append((t+8,7.4,r,78))
    for h in (0,8):
        for j in range(6): ha.append((t+h+j*D3,2.4,up[j],78 if j==0 else 62))
    for n in k: ko.append((t,15.8,n+12,70)); st.append((t,15.7,n+12,46))
    for b in range(4):
        for x,v in ((0,54),(2*D3,40)): dr.append((t+4*b+x,1,42,v+(i//4)*8))
    if i>=4:
        for x in (0,8): dr.append((t+x,1,36,72+4*i))
    if i>=6:
        for b in range(4): tb.append((t+4*b,3,r+12 if r<36 else r,60+8*(i-6)+5*b))
    if i==7:
        for j in range(6): dr.append((t+8+j*D3,1,(47,47,45,45,43,43)[j],76+j*5))
for i in range(8):
    t=16*(i+9);sneeuwmaat(t,CS[i],i);lz(gl,t,SNEEUW[i],100,.98);lz(fl,t,SNEEUW[i],70,.96,-12)
for i in range(8):
    t=16*(i+17);maat(t,CB[i],i,1);lz(tr,t,A[i],100,.9);lz(ho,t,A[i],90,.9,-12);lz(fl,t,A[i],84,.9)
for t in (16,272): dr.append((t,5,49,100))
e=16*25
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
    print(nr,'sneeuw',round(sec(144),1),'motief',round(sec(272),1),'haar noten',round(sec(368),1),'slot',round(sec(e),1),'lengte',round(n/R,1))
maakt(92,'motief_na_de_sneeuw',[(0,138),(136,135),(140,130),(144,126)])
