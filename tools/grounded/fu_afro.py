#!/usr/bin/env python3
"""Afrobeat battle theme van Jordi (31 dec): zet de goedgekeurde proefclip om naar de GBA (mus_fu_afro, voicegroup fu_afro).
Noten komen rechtstreeks uit fu_afrobeat_proef.py; er wordt niets herschreven. Elke stoot van de blazersgroep is een klank (alle spelers, begrenzer en
ruimte erin gebakken), net als de twee gitaarakkoorden. Stemverdeler: hooguit 10 klanken tegelijk; nooit een noot weg, alleen uitklinkende staarten korter.
Klanken: alleen CC0-opnames (docs/concept/muziek/afrobeat/README.md), bewerkt; de drums, conga's, losse gitaar en bas zaten al in de ROM.
Gebruik (hoofdmap): STOTEN=<map> python3.11 tools/grounded/fu_afro.py <map afrobeat_battle_theme> [werkmap]
  leest <werkmap>/heel.pkl als dat er is, anders maakt hij het. Schrijft samples, voicegroup, MIDI en <werkmap>/verwacht.pkl (voor fu_afro_check.py)."""
import os,sys,pickle,subprocess,collections,math,glob
import numpy as np
HIER=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HIER);os.chdir(os.path.join(HIER,'..','..'))
BRON=os.path.abspath(sys.argv[1]);WERK=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else '/tmp');PKL=WERK+'/heel.pkl'
if not os.path.exists(PKL):
    subprocess.run([sys.executable,HIER+'/fu_afrobeat_proef.py',BRON],cwd=WERK,env=dict(os.environ,RONDE='zaag2bandopbouwheel',DUMP=PKL),check=True,stdout=subprocess.DEVNULL)
from scipy.signal import fftconvolve,resample_poly
from sample_utils import write_wav
from musiclib import Song
sys.argv=['x',BRON]
import importlib.util as iu
sp=iu.spec_from_file_location('proef',HIER+'/fu_afrobeat_proef.py');m=iu.module_from_spec(sp);sp.loader.exec_module(m)
P,CC,LANG=pickle.load(open(PKL,'rb'))
m.C.update(CC);SR,Z=m.SR,m.Z
TK=6;L0,L1=28,988                              # herhaling: alles vanaf de rustige percussie, 60 maten later precies hetzelfde
MAX=10;FRAME=1/59.7275/Z                       # een frame in zestienden
NIEUW={}                                       # naam: (golf op 21024 Hz, rate)
def klaar(naam,y,rate,staart=.02,stil=.012):
    """Naar de eindsnelheid, op volle sterkte; geeft terug hoeveel harder de sample is gezet."""
    e=np.sqrt(np.convolve(y*y,np.ones(210)/210,'same'));n=min(len(y),int(np.where(e>e.max()*stil)[0][-1])+200);y=y[:n]
    f=np.fft.rfft(y);h=np.fft.rfftfreq(len(y),1/SR);y=np.fft.irfft(f*10**(2/20*np.clip(np.log2(np.maximum(h,1)/2200),0,1)),len(y))   # de GBA speelt het hoog doffer af (gemeten in de mixbuffer: 1,5 tot 2 dB boven 2,5 kHz): vooraf goedmaken
    if rate!=SR:
        f=np.fft.rfft(y);h=np.fft.rfftfreq(len(y),1/SR);f*=np.clip((rate*.5-h)/(rate*.04),0,1);y=np.fft.irfft(f,len(y));y=np.interp(np.arange(int(len(y)*rate/SR))*SR/rate,np.arange(len(y)),y)
    k=int(staart*rate);y[-k:]*=np.linspace(1,0,k);pk=abs(y).max();y=y*.97/pk
    NIEUW[naam]=(y,rate);return pk/.97,len(y)/rate/Z     # lengte in zestienden
kit=[];kitnr={}                                # toetsen: (sample, toets, pan, release)
def toets(*x):
    if x not in kitnr:kitnr[x]=len(kit);kit.append(x)
    return kitnr[x]
E_=[]                                          # gebeurtenissen: dict(a, spoor, toets, sterkte, theta, gate, rel, min)
def ev(a,spoor,smp,toon,amp,th,gate,rel,mini,**k):E_.append(dict(a=a,spoor=spoor,smp=smp,toon=toon,amp=amp,th=th,gate=gate,rel=rel,mini=mini,**k))
hoek=lambda pan:(pan+1)*math.pi/4
kr=lambda v:(v/115)**1.3
# ---- blazers: alle spelers op een plek samen -------------------------------------------------------------------------------------------------
rg=np.random.default_rng(3);L_=int(.45*SR);t=np.arange(L_)/SR;ir=rg.normal(size=(L_,2))*np.exp(-t/.09)[:,None]*(t>.012)[:,None]
ir=np.apply_along_axis(lambda x:np.convolve(x,np.ones(3)/3,'same'),0,ir);ir/=np.sqrt((ir**2).sum(0));IR=ir[:,0]
GRENS=.46                                      # de begrenzer van de goedgekeurde clip
def groep(st,tijd,dt=0):
    """Speelt een stoot zoals de clip: spelers, kleur en sterkte van dat moment, begrenzer, ruimte."""
    n=int((max(q[2] for q in st)*Z+.55)*SR);y=np.zeros(n)
    for s,p,l,v,g in st:
        x=m.noot(s,p+dt,l*Z,False)*g*kr(v);y[:len(x)]+=x[:n]
    f=np.fft.rfft(y);h=np.fft.rfftfreq(n,1/SR);T_=np.arange(n)/SR/Z+tijd+8
    y=(y+np.fft.irfft(f*np.clip(np.log2(np.maximum(h,1)/900),0,1),n)*np.interp(T_,(23.5,24,32,40,42),(0,.15,.4,.4,.15)))*np.interp(T_,(23.5,24,28,31,32,40,42),(.92,1,1,1.1,1.1,1.1,1))
    w=.72;y=GRENS*np.tanh(y*w/GRENS)/w         # per kant hoort de begrenzer ongeveer 0,72 van de som
    return y+.42*fftconvolve(y,IR)[:n]
S_=collections.defaultdict(list)
for s,nt,g,pan,dr in P:
    if s[:3] in('st_','ho_'):
        for a,l,p,v,*r in nt:S_[a].append((s,p,l,v,g,pan))
soort=collections.defaultdict(list)
for a,E in sorted(S_.items()):
    ref=max(e[4]*kr(e[3]) for e in E);top=max(e[1] for e in E);ctx='i' if a<=24 or 976<=a<=984 else 'n';ln=max(e[2] for e in E)
    vorm=tuple(sorted((e[0],round(e[1]-top,1),round(e[4]*kr(e[3])/ref,1)) for e in E))
    L=math.hypot(*[e[4]*math.cos(hoek(e[5])) for e in E]);R=math.hypot(*[e[4]*math.sin(hoek(e[5])) for e in E])
    soort[(vorm,ctx if ctx=='n' else 'i0' if a<16 else 'i%d'%(a if a<=24 else a-960),'kort' if ln<=2 else 'lang',(.9 if ln<1.1 else 1.6) if ln<=2 else 0)].append((a,top,ln,ref,math.atan2(R,L),[(e[0],e[1],e[2],e[3],e[4]) for e in E]))
nr=0
for (vorm,ctx,kl,_),x in soort.items():
    tops=sorted({round(q[1]) for q in x})
    while tops:                                # een opname dient hooguit een halve toon hoger en lager
        doel=tops[0]+1 if tops[0]+1<=tops[-1] else tops[0];deel=[q for q in x if tops[0]<=round(q[1])<=doel+1];tops=[t for t in tops if t>doel+1]
        q0=max(deel,key=lambda q:q[2]);naam='fu_afro_bl%02d'%nr;nr+=1
        sterkte,ln=klaar(naam,groep(q0[5],q0[0],doel-round(q0[1])),16000 if kl=='kort' else 13379,.05,.022)
        if os.environ.get('LIJST'):print(naam,kl,ctx,'toon',doel,'lang',round(q0[2],1),'sample %.1f'%ln,'KB %.1f'%(len(NIEUW[naam][0])/1024),'x',len(deel),[len(vorm),vorm[0][0]])
        for a,top,l,ref,th,E in deel:
            gate=ln/2**((round(top)-doel)/12) if l>=q0[2]-.11 else l+.3
            ev(a,'blazers',naam,60+round(top)-doel,sterkte*ref/q0[3],th,gate,0 if l>=q0[2]-.11 else 170,l)
# ---- gitaar: losse noten uit de ROM, de twee akkoorden als een klank ---------------------------------------------------------------------------
akk=collections.defaultdict(list)
for s,nt,g,pan,dr in P:
    if s!='gitaar':continue
    for a,l,p,v,*r in nt:
        if g>.2:
            z=min((59,61,64),key=lambda q:abs(q-p));x=m.C['gitaar'][(59,61,64).index(z)]
            ev(a,'gitaar1','=fu_dada_fender_%d_h0'%z,60+int(p-z),g*kr(v),hoek(pan),l+.05,80,l*.8)
        else:akk[(a,pan,g)].append((p,l,v))
AK={}
for (a,pan,g),x in sorted(akk.items()):
    k=tuple(sorted(q[0] for q in x));v0=x[0][2];l=x[0][1]
    if k not in AK:AK[k]=('fu_afro_git%d'%len(AK),)+klaar('fu_afro_git%d'%len(AK),sum(m.noot('gitaar',p,l*Z,False) for p in k),16000)
    ev(a,'gitaar2',AK[k][0],60,g*kr(sum(q[2] for q in x)/len(x))*AK[k][1],hoek(pan),AK[k][2],0,l)
# ---- piano en solotrompet ----------------------------------------------------------------------------------------------------------------------
def zones(spoor,middens,rate,rel,pk=1):
    nt=[(a,l,round(p),v,r,g,pan) for s,n_,g,pan,dr in P if s==spoor for a,l,p,v,*r in n_];uit={}
    for a,l,p,v,r,g,pan in nt:
        z=min(middens,key=lambda q:(abs(q-p),q));uit.setdefault(z,[]).append((a,l,p,v,r,g,pan))
    for z,x in sorted(uit.items()):
        mx=max(q[1]*2**((q[2]-z)/12) for q in x);naam='fu_afro_%s%d'%(spoor[:2],z);y=m.noot(spoor,z,mx*Z+.05)
        if spoor=='solokracht':y=1.08*(y+.42*fftconvolve(y,IR)[:len(y)])       # dezelfde ruimte als in de clip
        st,ln=klaar(naam,y,rate,.05)
        for a,l,p,v,r,g,pan in x:ev(a,spoor,naam,60+p-z,g*kr(v)*st,hoek(pan),l,rel,min(l*.85,1.2) if spoor=='piano' else l*.9,glij=r[0] if r else 0)
zones('piano',(50,53,57,61,65,69,73,77,81,85,88),16000,100)
zones('solokracht',(69,73,76,79,83,86),16000,90)
# ---- bas en slagwerk ---------------------------------------------------------------------------------------------------------------------------
for s,nt,g,pan,dr in P:
    if s=='vinger':
        for a,l,p,v,*r in nt:ev(a,'bas',None,int(p),g*kr(v),hoek(pan),l,50,l*.85)
    if dr:
        if s=='shekere' and 'fu_afro_shekere' not in NIEUW:
            sh=klaar('fu_afro_shekere',np.asarray((m.C[s][0] if isinstance(m.C[s],list) else m.C[s])[0]),16000)
        x,sr,_,_=m.C[s] if not isinstance(m.C[s],list) else m.C[s][0];x=np.asarray(x);e=np.sqrt(np.convolve(x*x,np.ones(200)/200,'same'));ln=np.where(e>e.max()*.03)[0][-1]/sr/Z
        for a,l,p,v,*r in nt:
            ev(a,'slagwerk','fu_afro_shekere' if s=='shekere' else '='+s,int(p),g*kr(v)*(sh[0] if s=='shekere' else 1),hoek(pan),ln*2**((60-p)/12),0,.8)
# ---- stemverdeler ------------------------------------------------------------------------------------------------------------------------------
HARDER=float(os.environ.get('HARDER','1.6'))     # het hele nummer zoveel harder dan een enkel kanaal toelaat; de hardste stoten van de blazers spelen dan op twee kanalen tegelijk (zelfde klank, samen de juiste sterkte)
som=lambda e:e['amp']*(math.cos(e['th'])+math.sin(e['th']));GR=max(som(e) for e in E_)/HARDER
for e in [e for e in E_ if som(e)>GR*1.02]:
    assert e['spoor']=='blazers',(e['spoor'],e['a'],som(e)/GR);e['amp']/=2;E_.append(dict(e,spoor='blazers2'))
print('stoten op twee kanalen',sum(e['spoor']=='blazers2' for e in E_))
eerst={};uit=[]                                 # twee keer dezelfde slag op dezelfde plek = een slag met de som van de sterkte
for e in E_:
    k=(e['a'],e['smp'],e['toon'])
    if e['spoor']=='slagwerk' and k in eerst:eerst[k]['amp']+=e['amp'];continue
    eerst[k]=e;uit.append(e)
print('dubbele slagen samengevoegd',len(E_)-len(uit));E_=uit
E_=[e for e in E_ if e['a']<L1];TOT=(L1)*TK;START=L0*TK
for e in E_:
    e['s']=int(e['a']*TK);e['e']=e['s']+max(2,int(round(e['gate']*TK)));r=e['rel'];e['na']=1 if r==0 else math.ceil(math.log(1/255)/math.log(r/256)*FRAME*TK)
    e['m']=e['s']+max(2,int(math.ceil(min(e['mini'],e['gate'])*TK)))
orig={id(e):e['e'] for e in E_};order={'slagwerk':0,'gitaar2':1,'gitaar1':2,'piano':3,'bas':4,'blazers':5,'blazers2':-1,'solokracht':6}
E_.sort(key=lambda e:(e['s'],e['spoor']));punten=sorted({e['s'] for e in E_});krap=0;top=0;KORTER=[];SNEL=[]
def eind(e):return e['e']+e['na']
def snoei(actief,s):
    """Te vol op plek s? Dan eindigt een uitklinkende staart eerder, zodat het kanaal op s ook echt vrij is (loslaten kost zelf ook tijd)."""
    global krap,top
    while len(actief)>MAX:
        kan=[e for e in actief if e['s']<s and s-e['na']>=e['m']]
        if not kan:                            # sneller loslaten (nog steeds ±30 ms uitklinken)
            kan=[e for e in actief if e['s']<s and e['rel']>40 and e['spoor']!='bas' and s-3>=e['m']-1]
            for e in kan[:]:
                if e is not min(kan,key=lambda q:q['s']):kan.remove(e)
            for e in kan:e['rel']=40;e['na']=3;SNEL.append(s/TK)
        if not kan:                            # alleen als het echt niet anders kan: de noot zelf iets korter (nooit minder dan de helft)
            for e in actief:
                if e['spoor'] in('piano','gitaar1','solokracht') and e['s']<s and e['rel']>40:e['rel']=40;e['na']=3
            kan=[e for e in actief if e['s']<s and s-e['na']>=e['s']+max(2,(e['m']-e['s'])/2)];KORTER.append(s/TK)
        assert kan,('past niet',s/TK,[(e['spoor'],e['a'],e['m']-s) for e in actief])
        blaas=sorted((e for e in kan if e['spoor']=='blazers'),key=lambda e:e['s'])      # galm van een stoot onder een nieuwe stoot hoor je niet
        jonger=blaas and any(x['spoor']=='blazers' and x['s']>blaas[0]['s'] for x in actief)
        e=blaas[0] if jonger else min(kan,key=lambda e:(order[e['spoor']]>4,-(s-e['s'])/max(1,eind(e)-e['s'])))
        e['e']=min(e['e'],s-e['na']);actief.remove(e);krap+=1
    top=max(top,len(actief));return actief
actief=[]
for s in punten:actief=snoei([e for e in actief if eind(e)>s]+[e for e in E_ if e['s']==s],s)
over=[e for e in E_ if eind(e)>TOT]            # wat over de herhaling heen klinkt, samen met het begin van de herhaling
for s in[p for p in punten if START<=p<START+60]:
    n=len([e for e in over if eind(e)-TOT+START>s]+[e for e in E_ if e['s']<=s<eind(e) and e['s']>=START]);top=max(top,n);assert n<=MAX,('herhaling',s,n)
print('noten',len(E_),'| hoogste aantal tegelijk',top,'| noten weg 0 | staarten korter',krap,'| sneller los',len(SNEL),'| noot zelf korter',KORTER,collections.Counter(e['spoor'] for e in E_ if e['e']<orig[id(e)]))
# ---- schrijven ---------------------------------------------------------------------------------------------------------------------------------
OUT='sound/direct_sound_samples/fu/';inc=open('sound/direct_sound_data.inc').read()
for f in glob.glob(OUT+'fu_afro_*'):os.remove(f)
i=inc.find('\n\tsample_sectie DirectSoundWaveData_fu_afro_');inc=inc[:i] if i>0 else inc.rstrip('\n')+'\n'
kb=0
for n,(y,rate) in NIEUW.items():
    write_wav(OUT+n+'.wav',y,rate,60,None);kb+=len(y)/1024;lb='DirectSoundWaveData_'+n;inc+='\n\tsample_sectie %s\n\t.align 2\n%s::\n\t.incbin "sound/direct_sound_samples/fu/%s.bin"\n'%(lb,lb,n)
open('sound/direct_sound_data.inc','w').write(inc)
SP=['blazers','blazers2','solokracht','piano','bas','gitaar1','gitaar2','slagwerk'];KITS={};U=0
for e in E_:
    L,R=e['amp']*math.cos(e['th']),e['amp']*math.sin(e['th']);e['u']=(L+R)/2;e['p']=int(round(64+64*(R-L)/(R+L)))
U=GR/2
umax={s:max(e['u'] for e in E_ if e['spoor']==s) for s in SP};vol={s:127 if 'blazers' in s else max(1,min(127,math.ceil(127*umax[s]/U))) for s in SP}
for s in SP:
    if s=='bas':continue
    k=KITS.setdefault('slag' if s=='slagwerk' else s[:2] if 'gitaar' not in s else 'git',[])
    for e in E_:
        if e['spoor']==s:
            q=(e['smp'],e['toon'],0 if e['p']==64 else e['p'],e['rel'])
            if q not in k:k.append(q)
            e['key']=k.index(q)
vg='@ Afrobeat battle theme (gemaakt door tools/grounded/fu_afro.py; niet met de hand wijzigen). Elke toets is een eigen klank met vaste toonhoogte.\n'
for k,x in KITS.items():
    assert len(x)<128,k
    vg+='voice_group fu_afro_%s\n'%k+''.join('\tvoice_directsound %d, %d, DirectSoundWaveData_%s, 255, 0, 255, %d\n'%(t,p,(n[1:] if n[0]=='=' else n),r) for n,t,p,r in x)+'\n'
PR={'blazers':0,'blazers2':0,'solokracht':1,'piano':2,'bas':3,'gitaar1':4,'gitaar2':4,'slagwerk':5};KN={0:'bl',1:'so',2:'pi',4:'git',5:'slag'}
vg+='voice_group fu_afro\n'+''.join('\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 0, 255, 50\n' if i==3 else '\tvoice_keysplit_all voicegroup_fu_afro_%s\n'%KN[i] for i in range(6))
open('sound/voicegroups/fu_afro.inc','w').write(vg)
g=open('sound/voice_groups.inc').read()
if 'fu_afro.inc' not in g:open('sound/voice_groups.inc','w').write(g.rstrip('\n')+'\n.include "sound/voicegroups/fu_afro.inc"\n')
import mido
song=Song(24,500000);song.tempo(0,122/120);song.loop=(START,TOT)
for ch,s in enumerate(SP):
    n=[]
    for e in E_:
        if e['spoor']!=s:continue
        e['vel']=max(1,min(127,int(round(127*e['u']/U*127/vol[s]))));n.append([e['s'],min(e['e'],TOT),e['key'] if s!='bas' else e['toon'],e['vel']])
    x=[]
    if s=='solokracht':
        x=[(0,mido.Message('control_change',control=20,value=2)),(0,mido.Message('pitchwheel',pitch=0))]
        for e in E_:
            if e.get('glij') and e['spoor']==s:x+=[(e['s']+i,mido.Message('pitchwheel',pitch=int(8191*e['glij']*f/2))) for i,f in((0,1),(1,.65),(2,.3),(3,0))]
    seen=set();assert not[1 for q in n if (q[0],q[2]) in seen or seen.add((q[0],q[2]))],'dubbel '+s
    n.sort()                                   # dezelfde toets nog aan: eerst loslaten
    laatst={}
    for q in n:
        if q[2] in laatst and laatst[q[2]][1]>q[0]:laatst[q[2]][1]=q[0]
        laatst[q[2]]=q
    song.add(n,PR[s],vol[s],ch,64,extra=x)
song.save('sound/songs/midi/mus_fu_afro.mid',TOT)
pickle.dump([(e['s'],min(e['e'],TOT),SP.index(e['spoor']),e.get('key',e['toon']),e['spoor']) for e in E_],open(WERK+'/verwacht.pkl','wb'))
print('nieuwe samples',len(NIEUW),'KB %.0f'%kb,'waarvan blazers %.0f piano %.0f solo %.0f'%tuple(sum(len(y) for n,(y,_) in NIEUW.items() if n.startswith('fu_afro_'+q))/1024 for q in('bl','pi','so')),'| volumes',vol,'| kits',{k:len(v) for k,v in KITS.items()})
