#!/usr/bin/env python3
"""Hoe dominant klinkt een geluid echt? Speelt een nummer na zoals de GBA (echte samples, ADSR, volume; geen galm of bends), elke partij los (25 dec).
Partijen die hetzelfde ritme spelen tellen als een geluid; per 4 s: hoe hard is het sterkste t.o.v. alle andere melodische partijen.
"Dominant en druk" = minstens 3 dB harder dan de rest samen en minstens 2 noten per seconde. Uitslag: docs/concept/muziek/MELODIE_PATROON.md.
  python3.11 tools/grounded/dominant_check.py fu_vs_trio_p [...]     een of meer nummers (naam zonder mus_)
  python3.11 tools/grounded/dominant_check.py --toets                alle groepen uit het onderzoek (oude versies uit git, +-30 s)
  python3.11 tools/grounded/dominant_check.py --proef <map>          de blindtest: Zygarde en Realm Trio C met steeds een ding anders"""
import sys,os,re,struct,collections,functools,subprocess,io,json,random,tempfile
from multiprocessing import Pool
import numpy as np, mido
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.chdir(R);sys.path.insert(0,R+'/tools/grounded')
import zin_check as z
S=os.path.join(tempfile.gettempdir(),'dominant_check');SR=16000;UG=z.UG
mean=lambda v:float(np.mean(list(v)))
def haal(c):
    """geluidsbestanden van een oude commit uit git, een keer"""
    m=S+'/snd/'+c
    if not os.path.exists(m+'/klaar'):
        os.makedirs(m,exist_ok=True)
        t=subprocess.run(['git','archive',c,'sound/voicegroups','sound/keysplit_tables.inc','sound/direct_sound_data.inc','sound/programmable_wave_data.inc','sound/programmable_wave_samples','sound/songs/midi/midi.cfg','sound/direct_sound_samples',':!sound/direct_sound_samples/cries'],capture_output=True,check=True).stdout
        subprocess.run(['tar','x','-C',m],input=t,check=True);open(m+'/klaar','w').close()
    return m
class Bank:
    def __init__(s,c):
        s.r=haal(c) if c else R;s.vg={};s.g=lambda *a:os.path.join(s.r,'sound',*a)
        for d,_,fs in os.walk(s.g('voicegroups')):
            for f in fs:
                cur=None
                for l in open(os.path.join(d,f)):
                    l=l.split('@')[0].strip()
                    if l.startswith('voice_group'):
                        a=l.split(None,1)[1].split(',');cur=s.vg['voicegroup_'+a[0].strip()]=(int(a[1]) if len(a)>1 else 0,[])
                    elif l.startswith('voice_') and cur:cur[1].append((l.split()[0],[x.strip() for x in l.split(None,1)[1].split(',')]))
        s.ks={};cur=None
        for l in open(s.g('keysplit_tables.inc')):
            l=l.split('@')[0].strip()
            if l.startswith('keysplit '):a=l[9:].split(',');cur=s.ks['keysplit_'+a[0].strip()]=[]
            elif l.startswith('split '):a=l[6:].split(',');cur.append((int(a[0]),int(a[1])))
        s.lab={}
        for q in('direct_sound_data.inc','programmable_wave_data.inc'):
            cur=None
            for l in open(s.g(q)):
                m=re.match(r'(\w+)::',l);cur=m[1] if m else cur
                m=re.search(r'"(.+?)"',l)
                if m and cur:s.lab[cur]=m[1];
        s.w={};s.cfg=open(s.g('songs/midi/midi.cfg')).read()
    def wav(s,l):
        if l in s.w:return s.w[l]
        p=os.path.join(s.r,s.lab[l]);p=p[:-4]+'.wav' if p.endswith('.bin') else p;d=open(p,'rb').read();i=12;fr=None;loop=None;un=60;le=None
        while i<len(d)-8:
            k,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0];b=d[i+8:i+8+n]
            if k==b'fmt ':sr=struct.unpack('<I',b[4:8])[0];bits=struct.unpack('<H',b[14:16])[0]
            elif k==b'smpl':
                un=struct.unpack('<I',b[12:16])[0]
                if struct.unpack('<I',b[28:32])[0]:loop,le=struct.unpack('<II',b[44:52])
            elif k==b'agbp':fr=struct.unpack('<I',b[:4])[0]/1024
            elif k==b'agbl':le=struct.unpack('<I',b[:4])[0]-1
            elif k==b'data':x=(np.frombuffer(b,np.uint8).astype(float)-128)/128 if bits==8 else np.frombuffer(b[:n//2*2],np.int16)/32768
            i+=8+n+(n&1)
        s.w[l]=(x,fr or sr*2**((60-un)/12),loop,min((le or len(x)-1)+1,len(x)));return s.w[l]
    def voice(s,g,p,key):
        o,v=s.vg['voicegroup_'+g]
        if not 0<=p-o<len(v):return None
        t,a=v[p-o]
        if t=='voice_keysplit_all':
            r=s.voice(a[0][11:],key,key)
            if not r:return None
            return r[0],r[1],int(r[1][0]),1
        if t=='voice_keysplit':
            tb=s.ks[a[1]];i=next((i for i,m in tb if key<=m),tb[-1][0]);o2,v2=s.vg[a[0]];t,a=v2[i-o2 if i>=o2 else i];return t,a,key,0
        return t,a,key,0
def noot(B,v,dur,vc):
    """vc(t) = volume 0..1 per 1/60 s vanaf de aanslag"""
    t,a,key,_=v;ds=t.startswith('voice_directsound')
    if t.startswith('voice_noise'):A,D,Su,Re=map(int,a[-4:])
    else:A,D,Su,Re=map(int,a[-4:])
    env=[];e=0;n=max(1,round(dur*60));st=0
    if ds:
        for i in range(n):
            if st==0:e=min(255,e+A);st=e>=255
            elif e>Su:e=max(Su,e*D>>8)
            env.append(e/256)
        while e>1 and len(env)<n+180:e=e*Re>>8;env.append(e/256)
    else:
        A,D,Su,Re=A&7,D&7,Su&15,Re&7;lv=15.
        for i in range(n):
            T=i/60;at=A*15/64;x=min(1,T/at) if at else 1;dc=D/64
            if x>=1:lv=max(Su,15-(T-at)/dc) if dc else Su
            env.append((lv if x>=1 else 15*x)/15*.29)
        k=env[-1];rl=Re/64*15
        env+=[k*max(0,1-(i+1)/60/rl) for i in range(int(rl*60))] if rl else []
    env=np.array(env)*np.array([vc(i) for i in range(len(env))])
    N=int(len(env)*SR/60);tt=np.arange(N)/SR;E=np.interp(tt*60,np.arange(len(env)),env)
    if ds:
        x,f,lo,en=B.wav(a[2]);f=21024. if 'no_resample' in t else f*2**((key-60)/12);ph=tt*f
        if lo is not None and en>lo+1:ph=np.where(ph<en,ph,lo+(ph-lo)%(en-lo))
        i=ph.astype(int);ok=i<len(x)-1;i=np.minimum(i,len(x)-2);y=np.where(ok,x[i]+(x[i+1]-x[i])*(ph-i),0)*.5
        return y*E
    f=440*2**((key-69)/12)
    if t.startswith('voice_noise'):return np.random.default_rng(1).choice([-1.,1.],N)*E
    if t.startswith('voice_square'):
        duty=[.125,.25,.5,.75][int(a[3 if '1' in t.split('_')[2] else 2])&3];y=np.zeros(N)
        for h in range(1,int(min(24,7500//f))+1):y+=2*np.sin(np.pi*h*duty)*2/(np.pi*h)*np.cos(2*np.pi*h*f*tt)
        return y*E
    w=np.frombuffer(open(os.path.join(B.r,B.lab[a[2]]),'rb').read(),np.uint8);w=np.stack([w>>4,w&15],1).ravel()/7.5-1;w=w-w.mean()
    return w[((tt*f)%1*len(w)).astype(int)]*E
@functools.lru_cache(None)
def bank(c):return Bank(c)
def speel(song,data,c,ingreep=None,tot=None):
    """geeft {partij: geluid}, partijinfo, lengte (s), lusbegin (s)"""
    B=bank(c);f=song;m=re.search(r'^mus_%s\.mid:(.*)$'%re.escape(f),B.cfg,re.M);o=m[1] if m else '-G_fu -V100'
    g=re.search(r'-G_?(\S+)',o)[1];V=int((re.search(r'-V(\d+)',o) or [0,127])[1])/127
    mid=mido.MidiFile(file=io.BytesIO(data)) if data else mido.MidiFile(R+'/'+z.M%f);tb=mid.ticks_per_beat
    tmp=[];ls=0;le=None;tr=[]
    for i,t in enumerate(mid.tracks):
        T=0;p=0;vol=[(0,100)];on={};N=[]
        for e in t:
            T+=e.time;x=getattr(e,'text','') if e.is_meta else ''
            if x=='[':ls=T
            if x==']':le=T
            if e.type=='set_tempo':tmp.append((T,e.tempo))
            elif e.type=='program_change':p=e.program
            elif e.type=='control_change' and e.control==7:vol.append((T,e.value))
            elif e.type=='note_on' and e.velocity:on[e.note]=(T,e.velocity,p)
            elif e.type in('note_on','note_off') and e.note in on:s,v,q=on.pop(e.note);N.append((s,T,e.note,v,q))
        tr.append((vol,N))
    tmp.sort()
    def sec(T):
        s,a,q=0,0,500000
        for t,w in tmp:
            if t>=T:break
            s+=(t-a)*q/1e6/tb;a,q=t,w
        return s+(T-a)*q/1e6/tb
    le=le or max(x[1] for _,N in tr for x in N);D=sec(le);D=min(D,tot or 1e9);out={};inf=collections.defaultdict(list)
    for i,(vol,N) in enumerate(tr):
        vt=[(sec(t),v/127) for t,v in vol];tv=np.array([t for t,_ in vt]);vv=np.array([v for _,v in vt])
        for s,e,k,v,q in N:
            a=sec(s)
            if a>=D:continue
            vo=B.voice(g,q,k)
            if not vo:continue
            nm=(B.lab.get(vo[1][2],'psg') if vo[0].startswith(('voice_directsound','voice_prog')) else ('ruis' if 'noise' in vo[0] else 'blokgolf')).split('/')[-1].split('.')[0]
            top=B.vg['voicegroup_'+g][1][q][1][0] if B.vg['voicegroup_'+g][1][q][0].startswith('voice_keysplit') and not vo[3] else nm
            nm=re.sub('voicegroup_|_keysplit|sc88pro_|sd90_classical_','',top)
            drum=vo[3] or 'noise' in vo[0] or z.SLAG.search(nm);nm='gitaar' if nm.startswith(('fu_dada_fender','fu_dada_h','fu_dada_z')) else nm
            P=(i,'SLAGWERK' if drum else nm)
            gn=ingreep(P,a,k) if ingreep else 1
            if not gn:continue
            d=sec(e)-a;y=noot(B,vo,d,lambda j:vv[np.searchsorted(tv,a+j/60+1e-6)-1]*v/127*V*gn)
            if P not in out:out[P]=np.zeros(int((D+4)*SR))
            j=int(a*SR);y=y[:len(out[P])-j];out[P][j:j+len(y)]+=y;inf[P].append((a,sec(e),k,v))
    # zelfde klank op twee sporen die om de beurt spelen (hoquetus) = een partij, zoals in zin_check.py
    bz={p:{t for q in v for t in range(int(q[0]*50),max(int(q[0]*50)+1,int(q[1]*50)))} for p,v in inf.items()}
    for p in sorted(out,key=str):
        if p[1] in('SLAGWERK','gitaar') or p not in out:continue
        for q in sorted(out,key=str):
            if q in out and p in out and q!=p and q[1]==p[1] and str(q)>str(p) and len(bz[p]&bz[q])<.1*min(len(bz[p]),len(bz[q])):
                out[p]+=out.pop(q);inf[p]=sorted(inf[p]+inf.pop(q));bz[p]|=bz.pop(q)
    return out,inf,D,sec(ls)
def data(r):
    c,f=r[:2]
    if f.startswith('gen:'):
        _,s,v=f.split(':')
        with tempfile.TemporaryDirectory() as w:
            t=subprocess.run(['git','archive',c,'tools/grounded','sound/voicegroups','sound/songs/midi/midi.cfg','docs/concept/muziek/rondetafel'],capture_output=True,check=True).stdout
            subprocess.run(['tar','x','-C',w],input=t,check=True);subprocess.run([sys.executable,'tools/grounded/fu_bleb%s.py'%('_'+s if s else ''),v],cwd=w,check=True,capture_output=True)
            return open(w+'/'+z.M%('fu_bleb_'+v),'rb').read()
    return subprocess.run(['git','show','%s:%s'%(c,z.M%f)],capture_output=True,check=True).stdout if c else None
GROEP={'ug_stoort':'tornadus landorus zarude ho_oh genesect legendary'.split(),'ug_heeft_werkt':['mewtwo','jirachi'],'ug_beetje':['lugia'],'ug_niet':['sickblik'],'ug_ongenoemd':'thundurus shaymin magikarp ultra_beast zacian'.split()}
W=[(g,n,(UG,'grounded_vs_'+n)) for g,v in GROEP.items() for n in v]
ja=['bleb 6 0:51-1:15','gang v2','trio v2','trio K','mamallpa v3','wild gevecht','samba']
W+=[('fu_ja',n,z.KLACHT[n]) for n in ja]+[('fu_klacht_overig',n,r) for n,r in z.KLACHT.items() if n not in ja]+[('fu_goed',n,r) for n,r in z.GOED.items()]+[('emerald',n,(None,n)) for n in z.EMERALD]
def aw(f):
    f2=np.maximum(f,1)**2;return (12194**2*f2**2/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2)))**2*1.585
def frames(x,D,h=.5):
    n=int(SR*h);k=int(D/h);X=x[:k*n].reshape(k,n);F=np.abs(np.fft.rfft(X*np.hanning(n)))**2;return F@aw(np.fft.rfftfreq(n,1/SR))
def lijnen(w):
    """als dom, maar partijen die in een venster van 4 s hetzelfde ritme spelen (aanslagen >= 60% gelijk) tellen als een geluid"""
    g,n,r=w;f=r[1];stk=r[2] if len(r)>2 else None;c=r[0]
    o,inf,D,ls=speel('fu_bleb' if f.startswith('gen') else f,data(r),c);a0,b0=(0,D) if not stk else (stk[0],min(stk[1],D))
    P=[p for p in o if p[1]!='SLAGWERK'];E={p:frames(o[p],D) for p in P};H=4.
    sl=sum([frames(o[p],D) for p in o if p[1]=='SLAGWERK'],np.zeros(int(D*2)))
    rs=[];t=a0
    while t+H<=b0+.1:
        i,j=int(t*2),int((t+H)*2);G=[]
        for p in P:
            q=[x for x in inf[p] if t<=x[0]<t+H];e=E[p][i:j].sum()
            if e<=0:continue
            on={round(x[0]*12) for x in q};G.append([on,e,mean(x[2] for x in q) if q else 60,len(on),[x[2] for x in q],1])
        G.sort(key=lambda x:-x[1]);L=[]
        for x in G:
            for y in L:
                if x[0] and y[0] and len(x[0]&y[0])/len(x[0]|y[0])>=.6:y[1]+=x[1];y[5]+=1;break
            else:L.append(x)
        mel=[x for x in L if x[2]>=52] or L[:1]
        if mel:
            m=max(mel,key=lambda x:x[1]);T=sum(x[1] for x in L);TM=sum(x[1] for x in mel);iv=[q-p for p,q in zip(m[4],m[4][1:])]
            q=np.array([x[1] for x in L])/T
            rs.append((m[1]/TM,m[1]/(T+sl[i:j].sum()),m[3]/H,m[5],np.exp(-(q*np.log(q+1e-12)).sum()),mean([v!=0 for v in iv]) if iv else 0))
        t+=2
    A=np.array(rs);d=(A[:,0]>=.667)&(A[:,2]>=2);best=cur=0
    for x in d:cur=cur+1 if x else 0;best=max(best,cur)
    return g,n,dict(aandeel=100*A[:,0].mean(),van_alles=100*A[:,1].mean(),dom_druk=100*d.mean(),langst=best*2+2*(best>0),druk=A[:,2].mean(),in_blok=A[:,3].mean(),n_hoorbaar=A[:,4].mean(),beweegt=100*A[:,5].mean())
ZACHT={}                                                            # versterking waarbij het sterkste geluid onder de helft zakt
def meet(o,inf,t0,t1):
    P=[p for p in o if p[1]!='SLAGWERK'];E={p:frames(o[p],t1) for p in P};A=[]
    for t in np.arange(t0,t1-3.9,2):
        i,j=int(t*2),int((t+4)*2);L=[]
        for x in sorted(([{round(q[0]*12) for q in inf[p] if t<=q[0]<t+4},E[p][i:j].sum(),mean(q[2] for q in inf[p])] for p in P),key=lambda x:-x[1]):
            for y in L:
                if x[0] and y[0] and len(x[0]&y[0])/len(x[0]|y[0])>=.6:y[1]+=x[1];break
            else:L.append(x)
        m=[x for x in L if x[2]>=52];b=max(m,key=lambda x:x[1]);A.append((b[1]/sum(x[1] for x in m),len(b[0])/4))
    A=np.array(A);return 100*np.mean((A[:,0]>=.667)&(A[:,1]>=2)),100*A[:,0].mean(),A[:,1].mean()
def doe(w):
    nm,f,bpm,eind,c=w;d=data((c,f));o,inf,D,ls=speel(f,d,c,tot=eind);M=240/bpm;P=[p for p in o if p[1]!='SLAGWERK'];E={p:frames(o[p],D,.25) for p in P};blok={}
    for k in range(int((D-ls)/(2*M))+1):
        t=ls+2*M*k;q={p:{round(x[0]*12) for x in inf[p] if t-.02<=x[0]<t+2*M-.02} for p in P};i,j=int(t*4),int((t+2*M)*4)
        L=max((p for p in P if q[p] and mean(x[2] for x in inf[p])>=60 and len(q[p])>=3 and p[1]!='blokgolf'),key=lambda p:E[p][i:j].sum(),default=None)
        blok[k]=[p for p in P if L and q[p] and len(q[p]&q[L])/len(q[p]|q[L])>=.6 and mean(x[2] for x in inf[p])>=52]
        blok[k].sort(key=lambda p:-E[p][i:j].sum())
    kk=lambda a:(int((a-ls+.02)//(2*M)),((a-ls+.02)%(2*M))/M)
    inb=lambda p,a:a>=ls-.02 and p in blok.get(kk(a)[0],[])
    vast=[p for p in blok[0]]
    def wissel(p,a,k):
        if not inb(p,a):return 1
        b=[q for q in blok[kk(a)[0]] if q[1]!='blokgolf'];return 1.5 if b and p==b[kk(a)[0]%len(b)] else 0
    s=meet(o,inf,ls,eind)[1]/100;ZACHT[nm]=min(1,(.667/(s/(1-s)))**.5)
    V={'origineel':None,'zachter':lambda p,a,k:ZACHT[nm] if inb(p,a) else 1,'pauzes':lambda p,a,k:0 if inb(p,a) and kk(a)[1]>=1 else 1,'wissel':wissel}
    s0=max(0,ls-M);R_=[]
    for v,g in V.items():
        o2,i2,_,_=speel(f,d,c,g,tot=eind);y=sum(o2.values())[int(s0*SR):int(eind*SR)];y=y*.11/np.sqrt(np.mean(y**2));y=np.tanh(y*1.1)/1.1;n=int(.4*SR);y[-n:]*=np.linspace(1,0,n)
        R_.append((v,y,meet(o2,i2,ls,eind)))
    return nm,{k:[p[1] for p in b] for k,b in blok.items()},R_
def rijk(w):
    """per 4 s: aantal verschillende lijnen (zelfde ritme = een lijn; hoorbaar = binnen 12 dB van de sterkste), aantal verdubbelingen, bas eigen ritme"""
    g,n,r=w;f=r[1];stk=r[2] if len(r)>2 else None;c=r[0]
    o,inf,D,ls=speel('fu_bleb' if f.startswith('gen') else f,data(r),c);a,b=(0,D) if not stk else (stk[0],min(stk[1],D))
    P=[p for p in o if p[1]!='SLAGWERK'];E={p:frames(o[p],D) for p in P};A=[];t=a
    while t+4<=b+.1:
        i,j=int(t*2),int(t*2+8);X=[]
        for p in P:
            q=[x for x in inf[p] if t<=x[0]<t+4];e=E[p][i:j].sum()
            if q and e>0:X.append([{round(x[0]*12) for x in q},e,mean(x[2] for x in q),1,len({x[2]%12 for x in q})])
        X.sort(key=lambda x:-x[1]);L=[]
        if X:
            X=[x for x in X if x[1]>=X[0][1]/16]
            for x in X:
                for y in L:
                    if len(x[0]&y[0])/len(x[0]|y[0])>=.6:y[3]+=1;break
                else:L.append(x)
            m=max(L,key=lambda x:(x[2]>=52,x[1]));B=[x for x in X if x[2]<52]
            los=[x for x in L if x is not m and x[2]>=52 and x[4]>=3 and len(x[0])>=4]
            A.append((len(X),len(L),len(X)/len(L),len(los),(1-len(B[0][0]&m[0])/len(B[0][0])) if B else np.nan,bool(B) ))
        t+=2
    A=np.array(A,float);return g,n,dict(partijen=A[:,0].mean(),lijnen=A[:,1].mean(),per_lijn=A[:,2].mean(),tweede_melodie=100*np.mean(A[:,3]>=1),bas_eigen=100*np.nanmean(A[:,4]) if np.isfinite(A[:,4]).any() else 0,bas_hoorbaar=100*A[:,5].mean())
def toets():
    for c in sorted({r[0] for _,_,r in W if r[0]}):haal(c)                     # eerst alles ophalen, dan pas parallel
    with Pool(4) as p:Q=p.map(lijnen,W,chunksize=1)
    k=list(Q[0][2]);print('%-34s'%'',*('%10s'%x for x in k))
    for g,n,d in sorted(Q,key=lambda x:-x[2]['dom_druk']):
        if g!='emerald':print('%-16s %-17s'%(g[:16],n),*('%10.1f'%d[x] for x in k))
    for g in dict.fromkeys(x[0] for x in Q):v=[d for q,_,d in Q if q==g];print('GEM %-30s'%g,*('%10.1f'%mean(d[x] for d in v) for x in k),len(v))
    G=lambda *s:[d for g,_,d in Q if g in s];AA=G('ug_stoort','fu_ja','fu_klacht_overig');HH=G('ug_heeft_werkt','ug_beetje','ug_niet','fu_goed');EE=G('emerald')
    au=lambda X,Y,x:mean((p[x]>q[x])+.5*(p[x]==q[x]) for p in X for q in Y)
    for x in k:
        r=np.random.default_rng(1);al=[d[x] for d in AA+HH];na=len(AA);ob=abs(au(AA,HH,x)-.5);c=0
        for _ in range(1000):
            z2=r.permutation(al);c+=abs(np.mean((z2[:na,None]>z2[None,na:])+.5*(z2[:na,None]==z2[None,na:]))-.5)>=ob-1e-9
        print('AUC %-11s stoort-goed %.2f (p %.3f) | FU %.2f | UG %.2f | bevestigd(13)-goed %.2f | stoort-emerald %.2f'%(x,au(AA,HH,x),(c+1)/1001,au(G('fu_ja','fu_klacht_overig'),G('fu_goed'),x),au(G('ug_stoort'),G('ug_heeft_werkt','ug_beetje','ug_niet'),x),au(G('ug_stoort','fu_ja'),HH,x),au(AA,EE,x)))
def proef(uit):
    os.makedirs(uit,exist_ok=True)
    random.seed(20261225);sl=[]
    for nm,f,bpm,e,c in(('zygarde','grounded_vs_legendary',176,21.9,UG),('realmtrio_c','fu_vs_trio_c',168,24.28,'2964a9407')):
        n,b,r=doe((nm,f,bpm,e,c));print(nm,b);random.shuffle(r)
        for i,(v,y,m) in enumerate(r,1):
            fn='%s_%d.mp3'%(nm,i);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','32000','-b:a','128k',uit+'/'+fn],stdin=subprocess.PIPE);p.communicate(y.astype(np.float32).tobytes())
            print(fn,v,'%.1fs'%(len(y)/SR),'dominant en druk %.0f%%, aandeel %.0f%%, %.1f noten/s'%m,'piek %.2f'%abs(y).max());sl.append((fn,v,m))
    json.dump(sl,open(uit+'/sleutel.json','w'))

if __name__=='__main__':
    q=sys.argv[1:]
    if not q:sys.exit(__doc__)
    if q[0]=='--toets':toets()
    elif q[0]=='--proef':proef(os.path.abspath(q[1]))
    else:
        for f in q:
            d=lijnen(('',f,(None,f)))[2];print('%-26s dominant en druk %3.0f%% van de tijd | sterkste geluid %3.0f%% van de melodische kracht | %.1f noten/s'%(f,d['dom_druk'],d['aandeel'],d['druk']))
            q=rijk(('',f,(None,f)))[2];print('    rijkdom: %.1f hoorbare partijen in %.1f verschillende lijnen (Emerald 5,5 en 3,6) | bas %.0f%% eigen ritme, %.0f%% van de tijd hoorbaar'%(q['partijen'],q['lijnen'],q['bas_eigen'],q['bas_hoorbaar']))
