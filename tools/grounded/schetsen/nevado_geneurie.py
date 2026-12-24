"""Schets Nevado Pass, clip 103: de tweede geneurie van Jordi (24 dec) met bas, percussie en koper in zin 4, 7 en 8, daarna het motief van Mamallpa. Uitvoer in SCHETS_UIT."""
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

AK['A']='E3 A3 C#4';WT['A']='A1';AK['F#m']='F#3 A3 C#4';WT['F#m']='F#1'
Z=['A3:.5 A3:.5 D4:1 F#4:1 D4:1 E4:2 C#4:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 G4:1 E4:2 D4:1.4 r:.6','A3:.5 B3:.5 D4:.5 B3:.5 F#4:1 A4:1 A4:2 F#4:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 E5:1 E5:2 D5:1.4 r:.6',
   'C#4:.5 C#4:.5 E4:1 G4:1 E4:1 D4:2 A3:1.4 r:.6','E4:.5 E4:.5 G4:1 B4:1 G4:1 E4:2 D4:1.4 r:.6','A3:.5 C#4:.5 E4:1 A4:1 C#5:1 C#5:2 A4:1.4 r:.6','E4:1 G4:1 B4:1 E5:1 E5:2 D5:2']
CH='D A Em G D Bm Em C A D Em G A F#m Em C'.split();KOPER={3:0,6:4,7:8}   # zin met trompet: extra kracht
s=T(127)
ho=s.spoor('mel',60,112,72);fl=s.spoor('mel2',73,84,58);tr=s.spoor('mel3',56,112,60);br=s.spoor('mel4',61,84,76)
gt=s.spoor('gt',25,82,40);bas=s.spoor('bas',33,110);st=s.spoor('str',48,66);tb=s.spoor('pauk',47,98);dr=s.spoor('drum',0,96,drum=True)
def zin(ev,t,z,v,sh=0,leg=.94):
    for y in z.split():
        a,l=y.split(':');l=float(l)*4
        if a!='r': ev.append((t,l*leg,p(a)+sh,v))
        t+=l
    return t
for i,a in enumerate('A3 B3 C#4 D4 E4 F#4 G4 A4 B4 C#5 D5 E5'.split()):
    for ev,sh in ((ho,0),(fl,12),(st,0)): ev.append((8+i*2/3,.62,p(a)+sh,80+i*2))
for i in range(8): dr.append((8+i,1,(43,43,45,45,47,47,38,38)[i],74+i*5))
tb+=[(8,2.4,p('A2'),88),(12,2.4,p('A2'),102)]
for i,z in enumerate(Z):
    t=16+32*i;kop=i in KOPER
    assert zin([],0,z,1)==32,(i,zin([],0,z,1))
    zin(ho,t,z,100 if not kop else 92);zin(fl,t,z,88,12)
    if kop: zin(tr,t,z,104+KOPER[i]);zin(br,t,z,92+KOPER[i])
# na de acht zinnen: het motief van Mamallpa, het motiefstuk van clip 90 (8 maten), nu recht
A=['B4:4 D5:2 E5:2 F#5:6 E5:2','D5:2 E5:2 D5:2 B4:2 A4:8','B4:4 D5:2 E5:2 F#5:6 A5:2','B5:2 A5:2 B5:2 C#6:2 A5:8','D6:4 B5:2 A5:2 B5:6 A5:2','F#5:2 A5:2 F#5:2 E5:2 D5:8','E5:4 G5:2 A5:2 B5:6 A5:2','G5:2 A5:2 B5:2 C#6:2 A5:8']
CH+='Bm D Bm A G D Em A'.split();M0=16+32*8
for i,m in enumerate(A):
    t=M0+16*i;v=108 if i<6 else 114
    lijn(tr,t,m,v,.92);lijn(br,t,m,96,.92,-12);lijn(ho,t,m,92,.92,-12);lijn(fl,t,m,82,.92)
for i,c in enumerate(CH):
    t=16+16*i;k=[p(x) for x in AK[c].split()];r=p(WT[c]);r+=12 if r<28 else 0;f=i//4;kop=i//2 in KOPER or i>=16
    for x,l in ((0,3),(3,3),(6,2),(8,3),(11,3),(14,2)):
        for j,n in enumerate(k): gt.append((t+x+j*.1,l*.9,n+12,84 if x in(0,8) else 70))
        bas.append((t+x,l*.85,r+7 if x==6 else r,102 if x in(0,8) else 88))
    for n in k: st.append((t,15.6,n+12 if not kop else n+12,50 if not kop else 66))
    for x in range(0,16,2): dr.append((t+x,1,42,72 if x%4==0 else 54))
    for x in (0,6,8,11): dr.append((t+x,1,36,104 if x in(0,8) else 88))
    for x in (4,12): dr.append((t+x,1,38,92))
    if kop: tb+=[(t,3,r+12 if r<36 else r,92),(t+8,3,r+12 if r<36 else r,80)]
    if i in(5,7,11,15,19,23):
        for x,n in ((12,47),(13,47),(14,45),(15,43)): dr.append((t+x,1,n,90))
for t in (16,16+32*3,16+32*4,16+32*6,16+32*7,M0,M0+64): dr.append((t,5,49,96))
E0=M0+128;dr+=[(E0,5,49,100),(E0,1,36,110)]
for ev,n,v in ((tr,'D5',104),(br,'A4',96),(ho,'F#4',94),(fl,'D5',84),(bas,'D2',106),(st,'A4',70),(tb,'D3',100)): ev.append((E0,7,p(n),v))
schuur(s,'103')
a=s.geluid();n=int(((E0+7)*15/s.b+1)*R);a=np.vstack([a,np.zeros((n,2))])[:n].copy();a[-R:]*=np.linspace(1,0,R)[:,None];a=a/abs(a).max()*.88
w=wave.open(D+'103_met_motief_erachter.wav','wb');w.setparams((2,2,R,0,'NONE',''));w.writeframes((a*32767).astype('<i2').tobytes());w.close()
M=('mel','mel2','mel3','mel4');db=lambda q:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1);u=15/s.b
print('motief',round(M0*u,1),'haar noten',round((M0+96)*u,1),'slot',round(E0*u,1),[round((16+32*i)*u,1) for i in range(8)],'lengte',round(n/R,1),'melodie',db(s.geluid(alleen=M)),'rest',db(s.geluid(zonder=M)));[os.remove(D+x) for x in('x.mid','x.wav')]
