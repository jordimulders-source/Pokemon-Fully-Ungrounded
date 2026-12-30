"""Speelt gym 7 (Het Dakraam) uit volgens de oplosser, met de gevechten, en test de randgevallen; meldt elke afwijking.
python3.11 dakraamtest.py <map met test.gba en intro.bin> pad [uit.mp4]  |  dwaal [seed]  |  grepen  |  extra  |  verlies
pad = hele oplossing; dwaal = willekeurig touwen trekken in elke zaal, na elke trek de hele kaart nagelopen; extra = bellen, wortel, stad in en uit; verlies = gevecht verliezen midden in de puzzel.
Debugscripts: 1 = givemon Mewtwo lv 100 + warp MAP_SMELTKROES_GYM naar de mat; 2 = warp MAP_SMELTKROES vlak onder de gymdeur; 3 = givemon zwakke Pokémon + warp naar de mat."""
import sys,json
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
KANT={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/dakraam/data/zaal.json')); l=Loper(A[1],'dakraam'); fout=0
MAPB=json.load(open(R+'data/layouts/layouts.json'))['layouts']; W,H=Z['W'],Z['H']; BASIS=np.fromfile(R+'data/layouts/Smeltkroes_Gym/map.bin','<u2').reshape(H,W); VM=sym('gBackupMapLayout')
def kaart():
    """de kaart zoals hij nu in het geheugen staat"""
    m=l.mem(); w=m.u32[VM]; p=m.u32[VM+8]; return np.array([[m.u16[p+2*((y+7)*w+x+7)] for x in range(W)] for y in range(H)])
def verwacht(w):
    b=BASIS.copy()
    for z,k in enumerate(w):
        for x,y,m in Z['wissels'].get(str(z),()): b[y,x]=m[k][0]|m[k][1]<<10|3<<12
    return b
def klopt(w,wat):
    global fout
    k,v=kaart(),verwacht(w); n_=lambda a:(a&1023)|((a>>10&3)>0)<<10; d=np.argwhere(n_(k)!=n_(v)); ok=not len(d); fout+=not ok; print(('ok   ' if ok else 'FOUT ')+wat,'luiken',w,l.plek(),'' if ok else [(int(x),int(y),hex(k[y,x]),hex(v[y,x])) for y,x in d[:4]],flush=True)
def op(p,wat):
    global fout
    ok=l.plek()[1]==tuple(p); fout+=not ok; print(('ok   ' if ok else 'FOUT ')+wat,l.plek(),'verwacht',tuple(p),flush=True)
def wacht(t,lim):
    for _ in range(lim):
        if l.plek()[1]==t: return True
        l.e.run(1)
    return False
def stap(a,b):
    r=KANT[b[0]-a[0],b[1]-a[1]]
    for _ in range(3):
        l.e.core.set_keys(KEYS[r]); wacht(b,40); l.e.core.set_keys(); l.e.run(12)
        if l.plek()[1]==b: gevecht(); return True
    return False
def trek(a,h,b,w):
    """vanaf cel a aan het touw h; speler hoort op b uit te komen met luiken w"""
    l.e.press(KANT[h[0]-a[0],h[1]-a[1]],hold=6,after=20); assert l.plek()[1]==a; l.e.press('A',after=8); stil=0; v=None
    for i in range(700):
        l.e.run(1); q=(l.plek()[1],l.mem().u8[LOCK]); stil=stil+1 if q==v and not q[1] else 0; v=q
        if stil>12: break
    op(b,f'touw {h} in {i} beeldjes'); klopt(w,'  kaart')
import subprocess; LOCK=int([q for q in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n') if q.endswith(' sLockFieldControls')][0].split()[0],16)      # 1 zolang een script loopt
KD={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}; w_nu=[0]*len(Z['groepen']); ZIET={(x+KD[t['kijkt']][0],y+KD[t['kijkt']][1]):t['naam'] for t in Z['trainers'] for x,y in [t['plek']]}; gehad=set(); wint=True
NM=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout; KIES={int(q.split()[0],16) for q in NM.split('\n') if q.endswith(' HandleInputChooseAction')}; BC,GBO=sym('gBattlerControllerFuncs'),sym('gBattleOutcome')
def gevecht():
    """als er een trainer op deze cel kijkt: hij hoort te beginnen, wij vechten het echt uit en daarna moet de kaart nog precies kloppen"""
    global fout
    c=l.plek()[1]; nm=ZIET.get(c)
    if not nm or nm in gehad: return
    l.e.run(20); l.e.shot(f'{A[1]}/voor_{nm}.png'); m=l.mem; t=0; m().u8[GBO]=0; q=sym('gParties'); m().u16[q+86]=m().u16[q+88]                # geneest zoals een speler dat tussen twee gevechten doet
    while l.veld() and t<60: l.e.press('A',after=20); t+=1
    if l.veld(): print('FOUT  geen gevecht met',nm); fout+=1; return
    for i in range(900):
        if l.veld(): break
        if m().u32[BC]&~1 in KIES: 
            if i%7==3: l.e.shot(f'{A[1]}/gevecht_{nm}.png')
            b_=sym('gBattleMons'); v_=next((i for i in range(4) if m().u8[b_+37+i]),0)           # eerste move met PP
            for k_ in ('UP','LEFT','A','UP','LEFT')+('RIGHT',)*(v_&1)+('DOWN',)*(v_>>1)+('A',): l.e.press(k_,after=10)      # cursor kan op Run staan
        else: l.e.press('B',after=10)
    l.e.run(150); u=m().u8[GBO]&127; gehad.add(nm) if u==1 else 0; ok=u==(1 if wint else 2); fout+=not ok; print(('ok   ' if ok else 'FOUT ')+f'gevecht {nm}: uitslag {u}',flush=True)
    if not wint: return
    for _ in range(6):                                            # eventuele tekst na het gevecht
        if not m().u8[LOCK]: break
        l.e.press('B',after=20)
    op(c,'  plek na gevecht'); klopt(w_nu,'  kaart na gevecht'); l.e.shot(f'{A[1]}/na_{nm}.png')
# eigen kijk op de puzzel, uit de gegevens die ook in de ROM staan
DI={}
for g,L in Z['wissels'].items():
    for x,y,m_ in L: DI[x,y]=(int(g),m_)
STIL={(o['x'],o['y']) for o in info('Smeltkroes_Gym')[0]['object_events']}
def dicht(c,w):
    x,y=c
    if not(0<=x<W and 0<=y<H) or c in STIL: return True
    if c in DI: g,m_=DI[c]; return bool(m_[w[g]][1])
    return bool(BASIS[y,x]>>10&3)
TR={}
for q in Z['touwen']:
    (g,i),(x,y),s_=q['groep'],q['plek'],q['kant']; TR.setdefault((x,y+1),[]).append((g,i,(x,y)))
    if s_: TR.setdefault((x-s_,y),[]).append((g,i,(x,y))); TR.setdefault((x-s_,y-2),[]).append((g,i,(x,y-2)))
def na(c,w,g,i):
    q=c
    for f in Z['liften']:
        if f['groep']==[g,w[g]] and q==tuple(f['hoog']): return tuple(f['laag'])
        if f['groep']==[g,i] and q==tuple(f['laag']): return tuple(f['hoog'])
    return q
def veld_(c,w):
    """alle cellen die je zonder touw haalt, met de weg erheen"""
    v={c:None}; q=[c]
    for a in q:
        for dx,dy in KANT: 
            b=(a[0]+dx,a[1]+dy)
            if b not in v and not dicht(b,w): v[b]=a; q.append(b)
    return v
def loop_naar(z):
    global fout
    v=veld_(l.plek()[1],w_nu)
    if z not in v: print('FOUT  geen weg naar',z,w_nu); fout+=1; return False
    p=[z]
    while v[p[-1]]: p.append(v[p[-1]])
    p=p[::-1]
    for a,b in zip(p,p[1:]):
        if not stap(a,b): print('FOUT  vast',a,b,l.plek(),w_nu); fout+=1; l.e.shot(f'{A[1]}/fout.png'); return False
    return True
def trek_(c,g,i,h):
    q=na(c,w_nu,g,i); w_nu[g]=i; trek(c,h,q,w_nu)
def bel(z,cel):
    """loop naast de bel, luid hem, en kijk of alleen deze zaal terug naar af is"""
    x,y=cel; v=veld_(l.plek()[1],w_nu); d=next(c for c in ((x,y+1),(x-1,y),(x+1,y)) if c in v); loop_naar(d); l.e.press(KANT[x-d[0],y-d[1]],hold=6,after=20); p0=l.plek()
    for i in range(14):
        l.e.press('A',after=50); i==3 and l.e.shot(f'{A[1]}/bel{z}.png')
        if l.plek()!=p0: break
    l.e.run(200)
    for g,(zz,_) in enumerate(Z['groepen']):
        if zz==z: w_nu[g]=0
    op(Z['start'][z],f'bel zaal {z+1}'); klopt(w_nu,'  kaart')
def naar_podium(doel,greep=None):
    """kortste weg vanaf hier, over touwen heen, tot doel(cel) waar is; speelt hem ook"""
    s0=(l.plek()[1],tuple(w_nu)); vor={s0:None}; q=[s0]; e=None
    for c,w in q:
        if doel(c) and (greep is None or w[greep[0]]!=greep[1]): e=(c,w); break
        for dx,dy in KANT:
            b=((c[0]+dx,c[1]+dy),w)
            if b not in vor and not dicht(b[0],w): vor[b]=((c,w),None); q.append(b)
        for g,i,h in TR.get(c,()):
            if w[g]!=i:
                n=(na(c,w,g,i),tuple(i if k==g else t for k,t in enumerate(w)))
                if n not in vor: vor[n]=((c,w),(g,i,h)); q.append(n)
    if e is None and greep: return None
    assert e,'geen oplossing vanaf hier'; p=[]
    while vor[e]: p.append((vor[e][0][0],e[0],vor[e][1])); e=vor[e][0]
    for a,b,t in p[::-1]:
        if t: trek_(a,*t)
        elif not stap(a,b): print('FOUT  vast',a,b,l.plek()); l.e.shot(f'{A[1]}/fout.png'); return False
    return True
def praat(nm):
    """verslagen trainer aanspreken: tekst na het gevecht, geen nieuw gevecht"""
    global fout
    t=next(t for t in Z['trainers'] if t['naam']==nm); x,y=t['plek']; c=l.plek()[1]; l.e.press(KANT[x-c[0],y-c[1]],hold=6,after=20); l.e.press('A',after=60); l.e.shot(f'{A[1]}/praat_{nm}.png')
    for _ in range(12): l.e.press('B',after=20)
    ok=l.veld() and not l.mem().u8[LOCK]; fout+=not ok; print(('ok   ' if ok else 'FOUT ')+'verslagen',nm,'vecht niet opnieuw')
zaal_van=lambda y:next(z for z in (0,1,2) if y>=Z['zalen'][z])
if A[2]=='pad':
    if len(A)>3:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','27','-preset','slow',A[3]],stdin=subprocess.PIPE); _r=l.e.run; tel=[0]
        l.stap('s1'); l.e.run(60)
        def run(n):
            for _ in range(n):
                _r(1); tel[0]+=1
                if tel[0]%2==0: ff.stdin.write(l.e.img.to_pil().convert('RGB').tobytes())
        l.e.run=run
    else: l.stap('s1'); l.e.run(60)
    klopt(w_nu,'binnenkomst'); l.e.shot(f'{A[1]}/begin.png'); P,HE=Z['pad'],Z['hendel']; n=0
    for (s_,t),h in zip(zip(P,P[1:]),HE):
        a,b=tuple(s_[0]),tuple(t[0])
        if s_[1]!=t[1]: n+=1; w_nu[:]=t[1]; trek(a,tuple(h),b,t[1]); l.e.shot(f'{A[1]}/touw{n:02d}.png')
        elif not stap(a,b): print('FOUT  AFWIJKING',a,'->',b,l.plek()); l.e.shot(f'{A[1]}/fout.png'); fout+=1; break
    l.e.run(60); op(Z['leader'],'podium'); l.e.shot(f'{A[1]}/eind.png'); fout+=len(gehad)!=5; print('touwen',n,'gevechten',sorted(gehad))
    if len(A)>3: ff.stdin.close(); ff.wait()
    else:                                                         # holle wortel naar de ingang, naar buiten, weer naar binnen, wortel terug
        (ix,iy),(ux,uy)=Z['wortels']; loop_naar((ux,uy+1)); l.e.press('UP',hold=6,after=20); l.e.press('A',after=200); op((ix,iy+1),'wortel naar de ingang'); klopt(w_nu,'  kaart na warp')
        l.e.press('UP',hold=6,after=20); l.e.press('A',after=200); op((ux,uy+1),'wortel terug naar het podium'); l.e.press('UP',hold=6,after=20); l.e.press('A',after=200)
        loop_naar(tuple(Z['mat'])); l.e.press('DOWN',hold=20,after=200); print(l.plek()); fout+=l.plek()[0]!='Smeltkroes'; l.e.shot(f'{A[1]}/buiten.png'); l.e.press('UP',hold=30,after=240); fout+=l.plek()[0]!='Smeltkroes_Gym'; klopt(w_nu,'terug via de stadsdeur')
elif A[2]=='dwaal':
    import random; r=random.Random(int(A[3]) if len(A)>3 else 1); l.stap('s1'); l.e.run(60); tel={}
    for z in range(3):
        for k in range((8,18,26)[z]):
            v=veld_(l.plek()[1],w_nu); K_=[(c,*t) for c in v for t in TR.get(c,()) if w_nu[t[0]]!=t[1] and zaal_van(c[1])==z]
            if not K_: bel(z,min((tuple(b['plek']) for b in Z['bellen'] if b['zaal']==z),key=lambda c:c[1])); continue      # einde van de zaal bereikt: opnieuw beginnen
            vers=[q for q in K_ if q not in tel]; q=r.choice(vers or K_); tel[q]=1
            if not loop_naar(q[0]): break
            trek_(*q)
        print(f'zaal {z+1}:',sum(zaal_van(q[0][1])==z for q in tel),'verschillende grepen van',sum(zaal_van(c[1])==z for c in TR for _ in TR[c]),flush=True)
        naar_podium(lambda c:c[1]<Z['zalen'][z])
    naar_podium(lambda c:c==tuple(Z['leader'])); op(Z['leader'],'podium na dwalen'); print('gevechten',sorted(gehad))
elif A[2]=='grepen':                                              # elke plek waar je aan een touw kunt trekken één keer, van beneden naar boven
    l.stap('s1'); l.e.run(60); K_=sorted(((c,*t) for c in TR for t in TR[c]),key=lambda q:-q[0][1]); n=0
    for q in K_:
        if naar_podium(lambda c:c==q[0],q[1:3]) is None:          # van hieruit niet: de bel aan het eind van deze zaal luiden en opnieuw
            z=zaal_van(q[0][1]); b=min((tuple(b['plek']) for b in Z['bellen'] if b['zaal']==z),key=lambda c:c[1]); naar_podium(lambda c:c[1]==b[1] and abs(c[0]-b[0])==1); bel(z,b)
            if naar_podium(lambda c:c==q[0],q[1:3]) is None: print('onbereikbaar',q); continue
        trek_(*q); n+=1
    print('grepen getest',n,'van',len(K_),'gevechten',sorted(gehad))
elif A[2]=='extra':
    l.stap('s1'); l.e.run(60); l.stap('s2'); l.e.run(60); l.e.shot(f'{A[1]}/stad.png'); l.e.press('UP',hold=30,after=240); print('door de stadsdeur',l.plek()); fout+=l.plek()[0]!='Smeltkroes_Gym'; op(Z['mat'],'mat')
    B={z:sorted((tuple(b['plek']) for b in Z['bellen'] if b['zaal']==z),key=lambda c:-c[1]) for z in range(3)}
    for z in range(3):                                            # beide bellen van elke zaal: de onderste halverwege de puzzel, de bovenste aan het eind
        ty=Z['zalen'][z]; t=next((t for t in Z['trainers'] if zaal_van(t['plek'][1])==z)); y=t['plek'][1]+1; naar_podium(lambda c:c==(t['plek'][0],y)); praat(t['naam'])
        naar_podium(lambda c:any(abs(c[0]-B[z][0][0])+abs(c[1]-B[z][0][1])==1 and c[1]>=B[z][0][1] for _ in (0,))); bel(z,B[z][0])
        naar_podium(lambda c:c[1]==ty+3 and any(abs(c[0]-B[z][1][0])==1 for _ in (0,))); bel(z,B[z][1]); naar_podium(lambda c:c[1]<ty); print('zaal',z+1,'opnieuw gehaald')
    l.e.run(120); l.stap('s2'); l.e.run(60); print('in de stad',l.plek()); fout+=l.plek()[0]!='Smeltkroes'; l.e.press('UP',hold=30,after=240); klopt(w_nu,'kaart verlaten en terug'); n0=len(gehad); print('trainers verslagen',n0)
else:                                                             # winnen van de eerste trainer, verliezen van de tweede (midden in zaal 2, luik open), terugkomen en alsnog winnen
    l.stap('s1'); l.e.run(60); q=sym('gParties'); aan=lambda i:naar_podium(lambda c:c==(Z['trainers'][i]['plek'][0],Z['trainers'][i]['plek'][1]+1)); aan(0); wint=False
    naar_podium(lambda c:c[1]==Z['trainers'][1]['plek'][1]+2); mt=[l.mem().u8[q+i] for i in range(100)]; l.stap('s3'); l.e.run(60); zw=[l.mem().u8[q+100+i] for i in range(100)]
    def team(b): [l.mem().u8.__setitem__(q+i,v) for i,v in enumerate(b+[0]*500)]; l.mem().u8[sym('gPartiesCount')]=1
    klopt(w_nu,'terug bij de mat, luiken zoals ze stonden'); team(mt); wint=True; naar_podium(lambda c:c[1]==Z['trainers'][1]['plek'][1]+2); team(zw); wint=False; print('nu met een zwakke Pokémon',w_nu)
    vast_=(Z['trainers'][1]['plek'][0],Z['trainers'][1]['plek'][1]+1); stap(l.plek()[1],vast_)
    for _ in range(60):
        l.e.press('B',after=30)
        if l.veld() and l.plek()[0]!='Smeltkroes_Gym' and not l.mem().u8[LOCK]: break
    print('na verlies:',l.plek(),'luiken',w_nu); fout+=l.plek()[0]=='Smeltkroes_Gym'; l.e.shot(f'{A[1]}/verlies.png'); l.e.run(100); team(mt)
    l.stap('s2'); l.e.run(60); l.e.press('UP',hold=30,after=240); op(Z['mat'],'weer binnen'); klopt(w_nu,'terug in de gym, luiken zoals ze stonden'); wint=True; l.e.shot(f'{A[1]}/terug.png')
    n0=set(gehad); aan(0); print('eerste trainer vecht niet opnieuw'); praat(Z['trainers'][0]['naam']); aan(1); fout+=len(gehad)!=2; print('gevechten',sorted(gehad))
print('FOUTEN',fout+l.fout)
