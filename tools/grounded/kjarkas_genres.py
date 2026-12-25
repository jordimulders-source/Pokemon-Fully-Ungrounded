"""Korte genrestukjes (Los Kjarkas), direct uit de fu-samples gemixt, zonder ROM. Draai vanuit de repo; uitvoer in genres/. Nodig: numpy, ffmpeg."""
import struct,numpy as np,subprocess
R='sound/direct_sound_samples/fu/fu_';SR=32000
def load(n):
    b=open(R+n+'.wav','rb').read();i=12;key=60;lp=None
    while i<len(b)-8:
        k,l=b[i:i+4],struct.unpack('<I',b[i+4:i+8])[0]
        if k==b'fmt ':sr=struct.unpack('<I',b[i+12:i+16])[0]
        if k==b'data':d=(np.frombuffer(b[i+8:i+8+l],np.uint8).astype(float)-128)/128
        if k==b'smpl':
            v=struct.unpack('<9I',b[i+8:i+44]);key=v[3]
            if v[7]:lp=struct.unpack('<6I',b[i+44:i+68])[2:4]
        i+=8+l+l%2
    return d,sr,key,lp
C={}
def g(n):
    if n not in C:C[n]=load(n)
    return C[n]
INS=dict(charango=(['charango_64','charango_76'],70,.12),strum=(['charango_strum']*2,0,.10),nylon=(['nylon_52','nylon_64'],58,.2),solo=(['nylonsolo']*2,0,.25),
 quena=(['schoon_quena_69','schoon_quena_81'],75,.12),zamp=(['schoon_zampona_67','schoon_zampona_79'],73,.10),tromb=(['trombone_55','trombone_67'],61,.08))
N=dict(zip('C D E F G A B'.split(),(0,2,4,5,7,9,11)))
def p(s):
    a=1 if '#' in s else -1 if 'b' in s else 0
    return 12*(int(s[-1])+1)+N[s[0]]+a
def note(ins,m,sec,vol):
    if ins in INS:
        ns,sp,rel=INS[ins];d,sr,key,lp=g(ns[0] if m<sp else ns[1]);r=2**((m-key)/12)*sr/SR
    else:d,sr,key,lp=g(ins);r=sr/SR;rel=.05;sec=len(d)/sr
    n=int((sec+rel)*SR);x=np.arange(n)*r
    if lp:
        a,b=lp;x=np.where(x>b,a+(x-a)%(b-a),x)
    y=np.interp(x,np.arange(len(d)),d,right=0);e=np.ones(n);k=int(sec*SR);e[k:]=np.exp(-np.arange(n-k)/(rel*SR/4));e[:64]*=np.linspace(0,1,64)
    if ins=='quena' and sec>.5:e*=1+.06*np.sin(2*np.pi*5.2*np.arange(n)/SR)*np.clip(np.arange(n)/SR-.3,0,.3)/.3
    return y*e*vol
def render(ev,bpm,end,out):
    q=60/bpm;L=np.zeros((2,int((end*q+1.6)*SR)))
    for t,d,ins,m,v,pan in ev:
        y=note(ins,m,d*q,v);i=int(t*q*SR);y=y[:L.shape[1]-i];L[0,i:i+len(y)]+=y*(1-pan)**.5;L[1,i:i+len(y)]+=y*(1+pan)**.5
    W=L.copy()
    for dl,gn in ((.031,.16),(.053,.12),(.087,.09),(.131,.06)):
        k=int(dl*SR);W[0,k:]+=L[1,:-k]*gn;W[1,k:]+=L[0,:-k]*gn
    f=int(1.2*SR);W[:,-f:]*=np.linspace(1,0,f)
    W*=.89/abs(W).max();W+=0
    s=(W.T*32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',out],input=s,check=True)
    return W.shape[1]/SR
import os,sys
KIES=sys.argv[1:]          # bv. 'chicha' of '1_huayno'; leeg = alles
os.makedirs("genres",exist_ok=True)
MIN=lambda r:[r,r+3,r+7];MAJ=lambda r:[r,r+4,r+7]
def chord(c):
    m=c.endswith('m');r=p((c[:-1] if m else c)+'2');return r,(MIN if m else MAJ)(r)
def mel(s):   # 'B4:.3 D5:.4 r:1'
    o=[];t=0
    for w in s.split():
        n,d=w.split(':');d=float(d);
        if n!='r':o.append((t,d,p(n)))
        t+=d
    return o,t
def tweede(notes,chords,bl):   # stem eronder: dichtstbijzijnde akkoordtoon 3-5 halve tonen lager
    o=[]
    for t,d,m in notes:
        r,ch=chord(chords[int(t//bl)%len(chords)]);pc={x%12 for x in ch};k=next((i for i in (3,4,5,6,7,8,9) if (m-i)%12 in pc),None);o.append((t,d,m-k))
    return o
G={}
G['1_huayno']=dict(bpm=100,bl=2,ch='Em Em G G C G D Em'.split(),mel='''B4:.3 D5:.4 B4:.3 A4:.7 B4:.3 G4:.7 E4:.3 G4:1 D5:.3 E5:.4 D5:.3 B4:.7 D5:.3 B4:.7 A4:.3 B4:1
 E5:.3 G5:.4 E5:.3 D5:.7 E5:.3 D5:.7 B4:.3 D5:1 A4:.3 B4:.4 A4:.3 F#4:.7 A4:.3 G4:.7 F#4:.3 E4:1''',a='charango',b='nylon',antw={3:'D5:.3 G5:.7',7:'E5:.3 G5:.3 B5:.4'},
 strum=[(0,1,.3),(1,.55,.3),(.0,0,0)],per=1,st=[(0,1),(.3,.55),(.7,.8)],dr=[(0,'bombo',1),(.3,'aro',.5),(.7,'aro',.8)],bas=[(0,0,.7),(1,7,.7)])
G['2_caporal']=dict(bpm=94,bl=2,ch='Am Dm G C F Dm E Am'.split(),mel='''E4:.67 A4:.33 C5:.67 B4:.33 A4:.67 F4:.33 D4:1 D4:.67 G4:.33 B4:.67 A4:.33 G4:.67 E4:.33 C4:1
 A4:.67 C5:.33 A4:.67 G4:.33 F4:.67 A4:.33 D4:1 E4:.67 G#4:.33 B4:.67 G#4:.33 A4:2''',a='tromb',b='tromb',antw={3:'E5:.33 G5:.34 C6:.33',7:'C5:.33 E5:.34 A5:.33'},
 per=2,st=[(0,1),(.67,.7),(1,.8),(1.33,.5),(1.67,.8)],dr=[(0,'bombo',1),(.67,'bombo',.6),(1,'bombo',.9),(1.33,'aro',.6),(1.67,'aro',.7),(0,'bel',1),(1,'bel',.8),(1.67,'bel',.5)],bas=[(0,0,.6),(.67,0,.3),(1,7,.9)])
G['3_chuntunqui']=dict(bpm=72,bl=2,ch='Dm Bb C F Gm Dm A Dm'.split(),mel='''A4:1.25 G4:.25 F4:.5 G4:.5 F4:1 D4:.5 E4:1.25 F4:.25 G4:.5 A4:2
 Bb4:1.25 A4:.25 G4:.5 A4:1 F4:1 E4:.75 F4:.25 E4:.5 C#4:.5 D4:2''',a='solo',b='solo',antw={3:'C5:.5 F5:.5',7:'F5:.5 A5:.5'},
 per=2,st=[(.75,.35),(1.5,.45)],arp=1,dr=[(0,'bombo',.7),(.75,'aro',.35),(1.5,'bombo',.4)],bas=[(0,0,1),(1,7,.9)])
G['4_tinku']=dict(bpm=126,bl=4,ch='Am C G Am'.split(),mel='''E5:1 D5:.5 C5:.5 D5:1 E5:1 G5:1 E5:.5 D5:.5 C5:2 B4:1 D5:.5 B4:.5 G4:1 B4:1 C5:.5 B4:.5 G4:1 A4:2''',a='zamp',b='zamp',antw={},rep=3,
 per=1,st=[(0,1),(.5,.55),(.75,.75)],dr=[(0,'bombo',1),(.5,'aro',.45),(.75,'aro',.6)],bas=[(0,0,.45),(1,0,.45),(2,0,.45),(3,7,.45)])
G['5_taquirari']=dict(bpm=104,bl=2,ch='D D A A A A D D'.split(),mel='''F#4:.5 A4:.75 D5:.75 C#5:.5 B4:.75 A4:.75 G4:.5 B4:.75 A4:.75 C#5:2 E5:.5 C#5:.75 A4:.75 B4:.5 A4:.75 G4:.75 F#4:.5 E4:.75 F#4:.75 D4:2''',a='nylon',b='charango',antw={3:'E5:.5 A5:.5',7:'F#5:.5 A5:.5'},
 per=2,st=[(0,.6),(.5,1),(.75,.5),(1,.6),(1.5,1),(1.75,.5)],dr=[(0,'bombo',.9),(.75,'aro',.5),(1,'bombo',.5),(1.5,'aro',.7),(.5,'shk',.5),(1.75,'shk',.5)],bas=[(0,0,.7),(.75,4,.2),(1,7,.8)])
G['6_cueca']=dict(bpm=200,bl=3,ch='G G D D D D G G'.split(),mel='''D5:.5 B4:.5 G4:1 B4:1 D5:1 C5:.5 B4:.5 A4:1 F#4:1 A4:1 C5:1 A4:2 A4:.5 B4:.5 C5:1 E5:1 D5:1 C5:.5 A4:.5 F#4:1 A4:1 B4:1 A4:1 F#4:1 G4:3''',a='charango',b='charango',antw={3:'D5:.5 F#5:.5 A5:1',7:'G5:.5 B5:.5 D6:1'},
 per=3,st=[(0,.6),(.5,.4),(1,.9),(1.5,.4),(2,.9),(2.5,.4)],dr=[(0,'aro',.5),(1,'bombo',.9),(2,'bombo',.8),(1.5,'aro',.5)],bas=[(0,0,.9),(1.5,7,.9)])
DR=dict(bombo=('schoon_bombo',.55),aro=('schoon_bombo_aro',.45),bel=('shaker',.45),shk=('shaker',.35))
for name,x in G.items():
    if KIES and name not in KIES:continue
    bl=x['bl'];n=len(x['ch']);T=bl*n;m,tt=mel(x['mel']);assert abs(tt-T)<1e-6,(name,tt,T)
    off=[(nm,x['ch'][int(t//bl)]) for t,d,k in m for nm in [k] if d>=1 and k%12 not in {c%12 for c in chord(x['ch'][int(t//bl)])[1]}]
    ev=[];rep=x.get('rep',2);lead=T/n*(2 if bl<4 else 1)
    V=dict(charango=1.3,nylon=1.1,solo=.7,tromb=.42,zamp=.42)
    def back(t0,t1,cf,drums=True):
        t=t0
        while t<t1-1e-6:
            r,ch=chord(cf(t))
            for o,v in x['st']:
                if (t+o)<t1:ev.append((t+o,.35,'strum',r+24 if r+24<=66 else r+12,.30*v,.35))
            for o,dn,v in x['dr'] if drums else []:
                s,k=DR[dn];ev.append((t+o,.1,s,60,k*v,-.15))
            if x.get('arp'):
                for i,k in enumerate((0,1,2,1,0,2,1,2)):ev.append((t+i*.25,.6,'nylon',ch[k]+24,.28,-.3))
            t+=x['per']
        t=t0
        while t<t1-1e-6:
            r,ch=chord(cf(t))
            for o,i,d in x['bas']:
                if t+o<t1:ev.append((t+o,d,'nylon',(r+(i if i!=4 else 4)) if r>=40 else r+12+(i if i<7 else -5),.5,.01))
            t+=max(1,bl)
    back(0,lead,lambda t:x['ch'][-1] if name!='1_huayno' else x['ch'][-1])
    end=lead+rep*T;back(lead,end,lambda t:x['ch'][int((t-lead)//bl)%n])
    for k in range(rep):
        t0=lead+k*T
        for t,d,q in m:
            if x['a']=='zamp':
                ev.append((t0+t,d*.85,'zamp',q,.5,-.3 if int(t*2)%2 else .3))
            else:ev.append((t0+t,d*.95,x['a'] if k==0 else x['a'],q,V[x['a']],-.1))
        if k>=1 or x['a']=='tromb':
            for t,d,q in tweede(m,x['ch'],bl):ev.append((t0+t,d*.95,x['b'],q,V[x['b']]*.65,.25))
        if k>=1:
            for b,s in x['antw'].items():
                a,l=mel(s)
                for t,d,q in a:ev.append((t0+(b+1)*bl-l+t,d*.9,'quena',q,.28,.3))
    r,ch=chord(x['ch'][-1]);ev.append((end,2,'strum',r+24 if r+24<=66 else r+12,.35,.3));ev.append((end,2,'nylon',r if r>=40 else r+12,.8,0));ev.append((end,.1,'schoon_bombo',60,.7,0))
    def rms(E):
        q=60/x['bpm'];L=np.zeros(int((end*q+5)*SR))
        for t,d,i,m_,v,pa in E:
            y=note(i,m_,d*q,v);k=int(t*q*SR);L[k:k+len(y)]+=y
        return 20*np.log10(L[int(lead*q*SR):].std())
    LD=[e for e in ev if e[2]==x['a'] and e[4]>=V[x['a']]*.6 and e[5] in (-.1,.25,-.3,.3)]
    print('  melodie t.o.v. rest dB',round(rms(LD)-rms([e for e in ev if e not in LD]),1))
    s=render(ev,x['bpm'],end+1,f'genres/{name}.mp3');print(name,round(s,1),'s; lange tonen buiten akkoord:',[k for k in off])


def surf(m,sec):
    """Surfgitaar: gestemde snaar (Karplus-Strong), helder, met tremolo. Nog geen GBA-sample."""
    f=440*2**((m-69)/12);per=SR/f;n=int((sec+.25)*SR);P=int(per);fr=per-.5-P
    if fr<0:P-=1;fr+=1
    rng=np.random.default_rng(m);b=rng.uniform(-1,1,P+2);b=b-np.roll(b,P//5);y=np.zeros(n+P+2);y[:P+2]=b
    for i in range(P+2,n+P+2):
        a_=(1-fr)*y[i-P]+fr*y[i-P-1];c_=(1-fr)*y[i-P-1]+fr*y[i-P-2] if i>P+2 else a_
        y[i]=.9965*(.5*a_+.5*c_)
    y=y[P+2:][:n];t=np.arange(n)/SR;e=np.ones(n);k=int(sec*SR);e[k:]=np.exp(-np.arange(n-k)/(.05*SR))
    return y*e*(1-.35*(.5+.5*np.sin(2*np.pi*7*t)))*.16/max(y[:SR//4].std(),1e-6)


def chicha():
    INS['surf']=None;INS['orgel']=(['orgel']*2,0,.05)
    global R
    oud=R;R='sound/direct_sound_samples/sc88pro_';d,sr,_,lp=load('organ2');C['orgel']=(d,sr,48,lp);R=oud    # sample klinkt een octaaf lager dan zijn sleutel
    basis=note
    def nt(ins,m,sec,vol):
        return surf(m,sec)*vol if ins=='surf' else basis(ins,m,sec,vol)
    globals()['note']=nt
    ch='Dm Dm C C Bb C Dm Dm'.split()
    m,tt=mel('''A4:.5 D5:.5 C5:.5 D5:.5 F5:.75 D5:.25 r:1 C5:.5 E5:.5 D5:.5 C5:.5 G4:1 r:1
 D5:.5 F5:.5 D5:.5 Bb4:.5 C5:.75 A4:.25 G4:1 A4:.5 F4:.5 G4:.5 E4:.5 D4:1 r:1''');assert tt==16,tt
    ant={3:'A5:.25 G5:.25 F5:.25 D5:.25',7:'G5:.25 E5:.25 D5:.25 C5:.25',15:'D5:.25 F5:.25 A5:.5'}
    ev=[];end=4+3*16
    for b in range(0,end,2):
        c=ch[((b-4)//2)%8] if b>=4 else 'Dm';r,t3=chord(c);lo=r if r>=40 else r+12
        for q in (0,1):
            ev+=[(b+q,.1,'guiro_long',60,.30,.35),(b+q+.5,.1,'guiro_short',60,.26,.35),(b+q+.75,.1,'guiro_short',60,.20,.35),(b+q,.1,'cowbell',60,.10,-.4)]
            for k in t3:ev.append((b+q+.5,.22,'orgel',k+24 if k+24<=74 else k+12,.10,-.3))
        ev+=[(b,.1,'tumba',60,.45,-.1),(b+.5,.1,'conga_slap',60,.3,-.2),(b+1.5,.1,'conga_open',60,.35,-.2),(b+1.75,.1,'conga_open',60,.28,-.2)]
        ev+=[(b,.8,'nylon',lo,.75,0),(b+1,.4,'nylon',lo+7 if lo+7<52 else lo-5,.65,0),(b+1.5,.4,'nylon',lo,.65,0)]
    for k,(lead,v,re_,rv) in enumerate((('orgel',.34,'surf',.75),('surf',1.0,'orgel',.26),('orgel',.34,'surf',.75))):
        t0=4+16*k
        for t,d,q in m:ev.append((t0+t,d*.9,lead,q,v,-.1))
        if k==2:
            for t,d,q in tweede(m,ch,2):ev.append((t0+t,d*.9,'surf',q,.6,.25))
        for b,s_ in ant.items():
            for t,d,q in mel(s_)[0]:ev.append((t0+b+t,d*.9,re_,q,rv,.25))
    for i,q in enumerate(('D4','F4','A4','C5','D5','C5','A4','F4')):ev.append((2+i*.25,.22,'surf',p(q),.5,.2))
    r,t3=chord('Dm');ev+=[(end,1.5,'orgel',k+24,.16,-.2) for k in t3]+[(end,1.5,'surf',p('D5'),.5,.2),(end,1.5,'nylon',50,.8,0),(end,.1,'tumba',60,.5,0)]
    print('7_chicha',round(render(ev,98,end+1,'genres/7_chicha.mp3'),1),'s')


if not KIES or 'chicha' in KIES:chicha()
