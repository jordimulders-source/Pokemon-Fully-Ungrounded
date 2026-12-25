"""loopjes.py <map>: knipt de leidende melodie uit afgekeurde en goedgekeurde nummers, eerst kaal op een klank, dan het stukje uit de opname (25 dec).
Uitleg: docs/concept/muziek/loopjes/README.md. Oude MIDI's en opnames komen uit git."""
import sys,os,subprocess,collections,wave
import numpy as np
S=os.path.abspath(sys.argv[1]);SR=32000
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));P=R+'/docs/concept/muziek/previews/'
sys.path.insert(0,R+'/tools/grounded')
import zin_check as z
def leider(song,data,t0,M,boom=None):
    N,tb,a,b,sec,fu=z.lees(song,data,boom)
    t=min(range(0,b,tb*2),key=lambda t:abs(sec(t)-t0));W=4*tb*M
    d=collections.defaultdict(list)
    for x in N:
        if t<=x[0]<t+W:d[x[4]].append(x)
    sc={k:sum(x[3]*min(x[1]-x[0],tb) for x in v)*(.35 if fu and k[1] in z.TOKKEL else 1) for k,v in d.items() if len(v)>=3 and sum(x[2] for x in v)/len(v)>=60}
    k=max(sc,key=sc.get);l=z.lijn(d[k]);s0=sec(t);o=[]
    for i,x in enumerate(l):
        e=min(x[1],l[i+1][0] if i+1<len(l) else t+W);o.append((sec(x[0])-s0,sec(e)-s0,x[2]))
    return s0,sec(t+W)-s0,o,l[0][5]
def synth(o,dur,tr=0):
    y=np.zeros(int((dur+.6)*SR))
    for a,b,n in o:
        n=n+tr;d=max(b-a,.12)+.12;t=np.arange(int(d*SR))/SR;f=440*2**((n-69)/12)
        e=np.minimum(1,t/.008)*np.exp(-t*1.6)*np.clip((d-t)/.1,0,1)
        w=sum(g*np.sin(2*np.pi*f*h*t) for h,g in((1,1),(2,.45),(3,.22),(4,.1)))*e;i=int(a*SR);w=w[:len(y)-i];y[i:i+len(w)]+=w
    return y
def norm(y,r=.13):return np.clip(y*r/max(1e-6,np.sqrt(np.mean(y[np.abs(y)>.001]**2))),-.95,.95) if np.any(y) else y
def lees_audio(f):
    d=subprocess.run(['git','show','%s:docs/concept/muziek/previews/%s.mp3'%f],capture_output=True,check=True,cwd=R).stdout if isinstance(f,tuple) else open(f,'rb').read()
    r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=d,capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(float)
def score(au,o,s0,sh):
    """energie op de melodietoon (en octaaf) t.o.v. een halve toon ernaast, begin van elke noot"""
    g=[]
    for a,b,n in o:
        i=int((s0+a+sh+.02)*SR);w=au[max(0,i):i+int(.16*SR)]
        if len(w)<2000 or i<0:continue
        w=w*np.hanning(len(w));t=np.arange(len(w))/SR;q=lambda m:abs(np.sum(w*np.exp(-2j*np.pi*440*2**((m-69)/12)*t)))
        g.append(np.log((q(n)+q(n+12)+1e-6)/(.5*(q(n-1)+q(n+1)+q(n+11)+q(n+13))+1e-6)))
    return np.mean(g)
def schrijf(y,f):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','128k',f],stdin=subprocess.PIPE);p.communicate(y.astype(np.float32).tobytes());assert p.returncode==0
g=lambda c,f:subprocess.run(['git','show','%s:sound/songs/midi/mus_%s.mid'%(c,f)],capture_output=True,check=True,cwd=R).stdout
V=None
LIED=[12,V,12,14,15,V,12,V,10,V,12,10,7,V,V,V,9,V,9,10,12,V,9,V,10,10.5,11,11.5,12,V,V,V]
def bleb():
    e=60/160/2;o=[]
    for i,n in enumerate(LIED):
        if n is None:continue
        j=i+1
        while j<32 and LIED[j] is None:j+=1
        o.append((i*e,j*e,47+12+n))
    return 51.0,32*e,o,'gitaar'
# naam, bron, begin, maten, opname, grondtoon (midi pc)
W=[('01_KLACHT_bleb_florp_v6',None,51,4,P+'fu_vs_bleb_v4_6_vier_vormen.mp3',11),
('02_KLACHT_gang_v2',('c46366d56','fu_vs_gang_club'),9.2,4,P+'fu_vs_gang_club_v2.mp3',2),
('03_KLACHT_realm_trio_v2',('d5a247c76','fu_vs_trio'),12,4,P+'fu_vs_trio_v2.mp3',4),
('04_KLACHT_realm_trio_K',('9248a1bf5','fu_vs_trio_k'),12,4,P+'fu_vs_trio_nieuw_k.mp3',4),
('05_KLACHT_mamallpa_v3',('a706c415d','fu_vs_mamallpa_sikuri_b'),12,4,P+'fu_mamallpa_sikuri_b_v3.mp3',4),
('06_KLACHT_wild_gevecht',('0fe2617b0','fu_vs_wild'),3,4,P+'fu_vs_wild.mp3',4),
('07_KLACHT_samba',('0fe2617b0','fu_samba'),4,4,P+'fu_samba.mp3',7),
('08_KLACHT_ANDERS_trainer_r1',('099804bd8','fu_vs_trainer_a'),2.5,4,('099804bd8','fu_vs_trainer_a'),2),
('09_KLACHT_ANDERS_trainer_r4',('dcc693415','fu_vs_trainer_a'),5.1,4,('dcc693415','fu_vs_trainer_a'),2),
('10_KLACHT_ANDERS_reggaeton',('0fe2617b0','fu_bende'),5,4,P+'fu_bende.mp3',2),
('11_KLACHT_ANDERS_bossa_v1',('58c7593ed','fu_bossa_village'),36.4,4,P+'fu_bossa_village.mp3',2),
('12_GOED_tornadus','tornadus',5.5,4,None,4),('13_GOED_landorus','landorus',7.3,4,None,2),('14_GOED_zarude','zarude',14.3,4,None,2),('15_GOED_sickblik','sickblik',22.2,4,None,4)]
NN=z.NOOT
def doe(w):
    n,b,t0,M,opn,gt=w
    if b is None:r=bleb()
    elif isinstance(b,tuple):r=leider(b[1],g(*b),t0,M)
    else:
        r=leider('grounded_vs_'+b,g(z.UG,'grounded_vs_'+b),t0,M,z.UG)
    s0,dur,o,k=r;y=norm(synth(o,dur));m=''
    if opn:
        au=lees_audio(opn);sh=max(np.arange(-.6,.61,.03),key=lambda s:score(au,o,s0,s));m='verschuiving %+.2f s, score %.2f (toevalsniveau %.2f)'%(sh,score(au,o,s0,sh),score(au,[(a,e,x+6) for a,e,x in o],s0,sh))
        i=int(max(0,s0+sh)*SR);c=norm(au[i:i+int(dur*SR)].copy());f=int(.05*SR);c[:f]*=np.linspace(0,1,f);c[-6*f:]*=np.linspace(1,0,6*f)
        y=np.concatenate([y,np.zeros(int(.7*SR)),c])
    schrijf(y,S+'/%s.mp3'%n)
    print('%-32s %d:%04.1f %.1fs %-20s %s | %s'%(n,*divmod(s0,60),dur,k[:20],' '.join(NN[int(q)%12]+('+' if q%1 else '') for _,_,q in o),m))
    return n,dur,o,gt
A=[doe(w) for w in W]
Y=[]
for n,dur,o,gt in A:
    if 'ANDERS' in n:continue
    tr=(4-gt)%12;tr=tr-12 if tr>6 else tr
    med=np.median([q for *_,q in o])+tr;tr+=12*round((70-med)/12)
    e=min(dur,8);Y+=[norm(synth([q for q in o if q[0]<dur/2],dur/2,tr)),np.zeros(int(.5*SR))]
schrijf(np.concatenate(Y),S+'/00_alles_achter_elkaar_zelfde_toonsoort.mp3')
t=0
for i in range(0,len(Y),2):print('%.0f'%t,end=' ');t+=(len(Y[i])+len(Y[i+1]))/SR
print('tot %.0f'%t)
