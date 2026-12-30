"""Speelt gym 8 (De Planeten) uit in de emulator en vergelijkt elke tik met de berekende stand (klok, planeet, plek).
python3.11 planetentest.py <map met test.gba en intro.bin> oplossing|rand|stad|mis|verlies [uit.mp4]
Debugscripts in de test-ROM (testrom.py), T = de testmon Mewtwo lv 100 (docs/lessen/TESTEN.md): 1 = T en warp naar de mat, 2 = T en voor de deur in de stad, 3 = T en zaal 3 met zaal 1 en 2 gehaald,
4 = `givemon SPECIES_MAGIKARP, 5` en zaal 2 met zaal 1 gehaald en `settrainerflag TRAINER_SIELO_NOVA` (voor 'verlies').
De weg zoekt hij zelf op de echte cellen: lopen op het plateau, op de plaats lopen (planeet of voorrand) en springen. Gevechten (trainers op het plateau en bewoners van planeten) speelt hij echt uit."""
import sys,json,subprocess
from collections import deque
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
N='Diepejungle_Gym'; Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/planeten/data/zaal.json')); W,H,KL=Z['W'],Z['H'],Z['klok']; CX=W//2; PL=Z['plateau']; l=Loper(A[1],'planeten')
if A[2]=='rand': SAV=A[1]+'/save.sav'; open(SAV,'wb').write(b'\xff'*131072); l.e=Emu(A[1]+'/test.gba',sav=SAV); load(l.e,A[1]+'/intro.bin'); l.e.run(30)      # om te kunnen opslaan
e=l.e; fout=0
KANT={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}; TEGEN=dict(UP='DOWN',DOWN='UP',LEFT='RIGHT',RIGHT='LEFT')
stat=lambda n:int([q for q in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n') if q.endswith(' '+n)][0].split()[0],16); LOCK,SP=stat('sLockFieldControls'),stat('sP'); _r=e.run
KAART=np.fromfile(R+'data/layouts/'+N+'/map.bin','<u2').reshape(H,W); THUIS={0:False,1:True,2:True}; TR={'x':lambda b:'x' in b}; vrij=lambda x,y:0<=x<W and 0<=y<H and not KAART[y,x]>>10&3 and (x,y) not in NPC
if len(A)>3:                                                   # opname: elk tweede beeldje naar ffmpeg
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','27','-preset','slow',A[3]],stdin=subprocess.PIPE); tel=[0]
    def run(n):
        for _ in range(n):
            _r(1); tel[0]+=1
            if tel[0]%2==0: ff.stdin.write(e.img.to_pil().convert('RGB').tobytes())
OE=stat('gObjectEvents')
def mensen():
    """waar iedereen nu echt staat: een trainer die naar je toe liep blijft daar staan"""
    m=l.mem(); u=set()
    for i in range(16):
        a=OE+i*36
        if m.u8[a]&1 and m.u8[a+8]<0xF0: u.add((m.s16[a+16]-7,m.s16[a+18]-7))
    return u
_loop=l.loop
def loop(z):
    if l.plek()[0]==N: info(N)[0]['object_events']=[dict(x=x,y=y) for x,y in mensen()]      # trainers staan niet meer waar ze begonnen
    return _loop(z)
l.loop=loop
NPC=set(); shot=lambda n:e.shot(f'{A[1]}/pl_{n}.png'); stand=lambda:l.mem().u8[SP]; vast=lambda:l.mem().u8[LOCK]; waar=lambda:l.plek()[1]
def ok(t,c):
    global fout; fout+=not c; print('ok   ' if c else 'FOUT ',t,l.plek()[1],flush=True); c or shot('fout%d'%fout); return c
# ---- dezelfde regels als in de game
def cel(z,i,t): q=Z['zalen'][z]; b,f=q['p'][i][:2]; n=len(Z['banen'][b]); k=(f+q['dir'][b]*t)%n; x,y=Z['banen'][b][k]; return (CX+x,q['y']+y),[b,k] in q['puin']
def tik(z,s):
    t,p,c=s; t=(t+1)%KL
    if p is None: return t,p,c
    c,puin=cel(z,p,t); y=Z['zalen'][z]['py']+1; return (t,None,next((x,y) for x in (CX,CX+1,CX+2) if (x,y) not in NPC)) if puin else (t,p,c)
def zetten(z,s):
    """[(actie, richting, nieuwe stand)]"""
    t,p,c=s; q=Z['zalen'][z]; u=[]; rand=lambda x,y:y==q['py'] and abs(x-CX)<=PL
    if p is None:
        for r,(i,j) in KANT.items():
            n=(c[0]+i,c[1]+j)
            if vrij(*n) and q['py']<=n[1]<=q['py']+4: u.append(('stap',r,((t+1)%KL,None,n)))
        if rand(*c): u.append(('wacht','UP',tik(z,s)))
    else: u.append(('rol',None,tik(z,s)))
    for r,(i,j) in KANT.items():
        if p is None and (r!='UP' or not rand(*c)): continue
        d=(c[0]+2*i,c[1]+2*j)
        for k,m in enumerate(q['p']):
            a,puin=cel(z,k,t)
            if k!=p and a==d and not puin: u.append(('vecht',r,(t,p,c)) if len(m)>3 and THUIS[z] else ('spring',r,(t,k,d))); break
        else:
            if p is None: continue
            if r=='DOWN' and rand(*d): u.append(('spring',r,(t,None,d)))
            if q['p'][p][0]==0 and (c[0]+3*i,c[1]+3*j)==(CX,q['y']): u.append(('gat',r,(t,'GAT',(CX,q['y']))))
    return u
def zoek(z,s,klaar):
    van={}; qu=deque([(s,None)])                                  # springen kost geen tik en gaat dus voor
    while qu:
        c,v=qu.popleft()
        if c in van: continue
        van[c]=v
        if klaar(c): break
        if c[1]=='GAT': continue
        for a,r,n in zetten(z,c):
            if a=='vecht': continue
            (qu.appendleft if a in('spring','gat') else qu.append)((n,(c,a,r)))
    else: return None
    u=[]
    while van[c]: q=van[c]; u.append((q[1],q[2],c)); c=q[0]
    return u[::-1]
# ---- besturen
def rust(lim=400):
    for i in range(lim):
        if stand()==0: return i
        e.run(1)
    return lim
def kijk(r):
    if kijk.nu!=r: e.press(r,hold=3,after=12); kijk.nu=r
kijk.nu='UP'
def kijkt():
    m=l.mem(); a=next(OE+i*36 for i in range(16) if m.u8[OE+i*36]&1 and m.u8[OE+i*36+8]==0xFF); return ('DOWN','DOWN','UP','LEFT','RIGHT')[m.u8[a+24]&15]
def tikken(r,ren=True):
    """een tik: ingedrukt houden tot de klok loopt"""
    p=waar()
    for i in range(40):
        e.core.set_keys(KEYS[r],*([KEYS['B']] if ren else [])); e.run(1)
        if stand()==1 or waar()!=p: break
    e.core.set_keys(); rust(); e.run(10 if ren else 2); kijk.nu=r
NM=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n'); KEUZE={n:{int(q.split()[0],16)&~1 for q in NM if q.endswith(' '+n)} for n in ('HandleInputChooseAction','HandleInputChooseMove')}; CTRL,UITK=stat('gBattlerControllerFuncs'),stat('gBattleOutcome')
def gevecht(wat,film=False):
    """wacht op het gevecht, wint (of verliest) het echt en klikt de tekst erna weg"""
    m=l.mem(); m.u8[UITK]=0; f=e.run; beurt=0; P=stat('gPlayerParty') if any(q.endswith(' gPlayerParty') for q in NM) else stat('gParties'); m.u16[P+86]=m.u16[P+88]      # tussen twee gevechten op volle HP
    for _ in range(60):
        if not l.veld(): break
        e.press('A',hold=2,after=30)
    if l.veld(): return ok(wat+': gevecht begint',False)
    e.run(240); e.run=_r if len(A)>3 else f                      # in de film alleen het begin van elk gevecht
    for _ in range(3000):
        if l.veld(): break
        c=m.u32[CTRL]&~1
        if c in KEUZE['HandleInputChooseAction'] and A[2]!='verlies': q=stat('gBattleMons'); m.u16[q+42]=m.u16[q+46]      # we testen de gym, niet de balans: elke beurt volle HP
        if c in KEUZE['HandleInputChooseMove']: beurt+=1; e.press(('LEFT','DOWN','RIGHT','UP')[beurt%4],hold=2,after=6)      # elke beurt een andere move, dan raken de PP niet op
        e.press('A' if c in KEUZE['HandleInputChooseAction'] or c in KEUZE['HandleInputChooseMove'] else 'B',hold=2,after=10)
    e.run=f; u=m.u8[UITK]; ok(f'{wat}: gevecht klaar, uitslag {u}',l.veld())
    if u!=1: return u
    for _ in range(300):
        e.run(1)
        if stand()==0: break
    e.run(60); shot('na_'+wat); return u
def bewoner(z,s,r):
    """naast de bewoner: aanspreken, vechten, en dan moet alles nog precies zo staan"""
    b=next(b for b in Z['trainers'] if b['zaal']==z and 'x' not in b)['naam']; kijk(r); v=bollen_data(z,s); u=(l.mem().u16[SP_KLOK()],l.mem().u16[SP_KLOK()+2]); e.press('A',hold=2,after=30); ok(b+' praat',bool(vast())); shot(b)
    if gevecht(b)!=1: return False
    ok(b+': klok en planeet gelijk na het gevecht',u==(l.mem().u16[SP_KLOK()],l.mem().u16[SP_KLOK()+2])); ok(b+': speler op zijn plek',waar()==s[2]); bollen('na het gevecht met '+b,z,s); dicht(); e.run(80); ok(b+' is weg, besturing terug',not vast()); kijk.nu=kijkt(); shot('weg_'+b); THUIS[z]=False
    return True
def speel(z,s,klaar=None,wat='',ren=True):
    """hele zaal, met gevechten: de weg zoals hij is zonder bewoner; staat hij er nog, dan eerst vechten op het moment dat je zou springen"""
    klaar=klaar or GAT
    for _ in range(8):
        NPC.clear(); NPC.update(mensen()); t=THUIS[z]; THUIS[z]=t and klaar is not GAT; p=zoek(z,s,klaar); THUIS[z]=t; assert p,'geen weg'; i=next((i for i,(a,r,n) in enumerate(p) if t and klaar is GAT and a=='spring' and n[1] is not None and len(Z['zalen'][z]['p'][n[1]])>3),len(p))
        q=doe(z,p[:i],ren,wat)
        if isinstance(q,tuple): s=q; continue                      # onderweg aangesproken door een trainer
        if not q: return None
        s=p[i-1][2] if i else s
        if i==len(p): return s
        if not bewoner(z,s,p[i][1]): return None
    return None
def doe(z,pad,ren=True,wat=''):
    """voert zetten uit en controleert na elke zet de plek"""
    rr='UP'
    for n,(a,r,s) in enumerate(pad):
        if a=='rol':
            v=next((q[1] for q in pad[n:] if q[0]!='rol'),kijk.nu); kijk(v); tikken(v,ren)
        elif a in('stap','wacht'): kijk(r); tikken(r,ren)
        else:
            kijk(r); e.press('A',hold=2,after=4)
            if a=='gat':
                for _ in range(300):
                    e.run(1)
                    if stand()==6: break
                return ok(f'{wat}het gat in',stand()==6)
            rust(); e.run(4)
        if a=='stap' and vast():                                   # een trainer heeft je gezien
            tr=next(b for b in Z['trainers'] if b['zaal']==z and 'x' in b); u=gevecht(tr['naam'])
            if u!=1: return False
            dicht(); NPC.clear(); NPC.update(mensen()); kijk.nu=kijkt(); ok(f"{tr['naam']}: speler op zijn plek",waar()==s[2]); bollen('na het gevecht met '+tr['naam'],z,s); shot('vrij_'+tr['naam']); return s
        if waar()!=s[2]: return ok(f'{wat}zet {n} {a} {r}: verwacht {s[2]}',False)
    return ok(f'{wat}{len(pad)} zetten, elke plek klopt',True)
def hal(doel,ren=True): l.loop(doel); e.run(12)
def dicht():
    for _ in range(14):
        if not vast(): return
        e.press('A',after=40)
def offset(veld):
    """plek in SaveBlock1, uitgerekend door de compiler"""
    i=subprocess.run(['arm-none-eabi-cpp','-iquote','include','-Wno-trigraphs','-DMODERN=1','-DTESTING=0','-DEMERALD','-std=gnu17','-'],input=f'#include "global.h"\nu32 xx=offsetof(struct SaveBlock1,{veld});\n',capture_output=True,text=True,cwd=R).stdout; cc=subprocess.run(['arm-none-eabi-gcc','--print-prog-name=cc1'],capture_output=True,text=True).stdout.strip()
    return int(re.search(r'xx:\n\s*\.word\s+(\d+)',subprocess.run([cc,'-quiet','-mthumb','-mabi=apcs-gnu','-std=gnu17','-','-o','-'],input=i,capture_output=True,text=True).stdout).group(1))
VARS=offset('vars')
SP_KLOK=lambda:l.mem().u32[stat('gSaveBlock1Ptr')]+VARS
bollen_data=lambda z,s:None
def bollen(t,z,s):
    """staan de bollen op hun berekende plek op het scherm, en staat de speler op de zijne?"""
    m=l.mem(); g=stat('gSprites'); X,Y=waar(); ox,oy=m.s16[stat('gSpriteCoordOffsetX')],m.s16[stat('gSpriteCoordOffsetY')]; q=Z['zalen'][z]; goed=True
    S={(m.s16[g+i*68+32]+ox,m.s16[g+i*68+34]+oy) for i in range(64) if m.u8[g+i*68+62]&1}
    for i in range(len(q['p'])): c,_=cel(z,i,s[0]); w=(112+(c[0]-X)*16+8,72+(c[1]-Y)*16+12); goed&=w in S
    return ok('bollen op hun plek: '+t,goed)
def deur(z):
    """na een warp: wachten tot de speler mag lopen"""
    for _ in range(400):
        e.run(1)
        if not vast() and l.veld() and stand()==0: break
    e.run(30); kijk.nu='UP'
start=lambda z:(0,None,tuple(Z['aankomst'][z]))
GAT=lambda s:s[1]=='GAT'
if A[2]=='oplossing':
    l.stap('s1'); e.run(100)
    if len(A)>3: e.run=run; e.run(40)
    shot('hal'); q=Z['zalen'][0]; x,y=waar()                       # de hal door; de klok van zaal 1 loopt daar al mee, dus tellen
    t=0
    for r in ['UP']*(y-(q['py']+4)): kijk(r); tikken(r); t+=1
    NPC.update(mensen())
    s=(t%KL,None,waar()); ok('op plateau 1',waar()[1]==q['py']+4); bollen('zaal 1',0,s)
    for z in range(3):
        if z: s=start(z); ok(f'plateau {z+1}',waar()==s[2]); shot(f'zaal{z+1}'); bollen(f'zaal {z+1}',z,s)
        if not speel(z,s,wat=f'zaal {z+1}: '): break
        deur(z+1); shot(f'na{z+1}')
    ok('leaderzaal',waar()==tuple(Z['aankomst'][3])); lx,ly=Z['leader']; l.loop((lx,ly)); e.run(20); ok('bij het podium',waar()==(lx,ly)); shot('eind'); e.run(60)
    if len(A)>3: ff.stdin.close(); ff.wait(); e.run=_r
    px,py=Z['poort'][-1]; l.loop((px,py+1)); e.press('UP',hold=8,after=14); e.press('A',after=40); dicht(); deur(0); hx,hy=Z['poort_hal']; ok('ring naar de hal',waar()==(hx,hy+1)); shot('terug')
    e.press('UP',hold=8,after=14); e.press('A',after=40); dicht(); deur(3); ok('ring naar de leaderzaal',waar()==tuple(Z['aankomst'][3]))
if A[2]=='rand':
    # zaal 1: daar ligt geen puin op de binnenste baan, dus daar kun je eindeloos doorlopen
    l.stap('s1'); e.run(100); z=0; q=Z['zalen'][0]; t=0
    while waar()[1]>q['py']+2: kijk('UP'); tikken('UP'); t+=1
    s=(t,None,waar()); shot('r0')
    # eerste planeet op, dan alles uitproberen
    s=speel(z,s,lambda c:c[1]==0); bollen('op een planeet',z,s); shot('op')
    e.press('START',after=60); shot('menu'); e.press('B',after=60); ok('startmenu open en dicht',waar()==s[2] and not vast()); bollen('na het menu',z,s)
    e.press('START',after=60); e.press('DOWN',after=20); e.press('A',after=200); ok('volledig scherm open',not l.veld()); shot('scherm')
    for _ in range(5):
        if l.veld() and not vast(): break
        e.press('B',after=90)
    e.run(60); ok('terug van een volledig scherm',waar()==s[2] and not vast()); bollen('na een volledig scherm',z,s); shot('scherm_na')
    # mis springen: een kant waar niets ligt
    mis=next(r for r in KANT if r not in {q[1] for q in zetten(z,s) if q[0]!='rol'} and all(cel(z,i,s[0])[0]!=(s[2][0]+2*KANT[r][0],s[2][1]+2*KANT[r][1]) for i in range(len(Z['zalen'][z]['p'])))); kijk(mis); e.press('A',hold=2,after=30); shot('mis'); ok('zweeft',stand()==3); rust(); e.run(4); ok('mis: weer op dezelfde planeet',waar()==s[2]); bollen('na missen',z,s)
    # lopend en rennend
    for ren in (False,True):
        for r in KANT: s=tik(z,s) if s[1] is not None else s; kijk(r); tikken(r,ren); ok(f'tik {r} {"rennend" if ren else "lopend"}',waar()==s[2])
    bollen('na acht tikken',z,s); shot('gerold')
    # doorlopen zonder loslaten: 6 tikken aan een stuk
    e.core.set_keys(KEYS[kijk.nu]); n0=0; oud=waar()
    for _ in range(16*6+3): e.run(1)
    e.core.set_keys(); rust(); e.run(12)
    for k in range(1,9):
        s=tik(z,s)
        if waar()==s[2]: break
    ok(f'doorlopen: {k} tikken',waar()==s[2] and 6<=k<=7); bollen('na doorlopen',z,s)
    # rennen kost acht beeldjes per tik: tel hoeveel tikken er in 160 beeldjes gaan, ook met alle bollen in beeld
    for ren,n,duur in ((True,160,8),(False,160,16)):
        nm=stat('sP')+4; e.core.set_keys(KEYS[kijk.nu],*([KEYS['B']] if ren else [])); e.run(4); tel_=0; v=l.mem().u8[nm]
        for _ in range(n):
            e.run(1); w=l.mem().u8[nm]; tel_+=w<v; v=w
        e.core.set_keys(); rust(); e.run(12); ok(f'tempo {"rennend" if ren else "lopend"}: {tel_} tikken in {n} beeldjes',abs(tel_-n//duur)<=1)
        for k in range(1,40):
            s=tik(z,s)
            if waar()==s[2] and k>=tel_: break
        ok('plek klopt na doorlopen',waar()==s[2]); s[1] is None and ok('nog op een planeet',True)
    if s[1] is None: s=speel(z,s,lambda c:c[1]==0)
    # opslaan op een planeet en Continue
    if s[1] is None: ok('nog op een planeet',False)
    e.press('START',after=60); [e.press(k,after=15) for k in ('UP','RIGHT','RIGHT','RIGHT')]; shot('opslaan'); e.press('A',after=90)      # Save staat vierde
    for _ in range(12):
        if not vast(): break
        e.press('A',after=90)
    e.run(200); shot('opgeslagen'); ok('opgeslagen',open(SAV,'rb').read()!=b'\xff'*131072); e.press('B',after=60); e.core.reset(); e.run(400)
    for i in range(60):
        if l.veld() and l.plek()[0]==N and not vast(): break
        e.press('A' if i%2 else 'START',after=60)
    e.run(100); ok('Continue: weer op dezelfde planeet',l.plek()[0]==N and waar()==s[2]); bollen('na Continue',z,s); shot('continue')
    s=tik(z,s); kijk.nu=None; kijk('LEFT'); tikken('LEFT'); ok('klok loopt na Continue door',waar()==s[2]); bollen('na Continue en een tik',z,s)
    # zaal uitspelen vanaf hier
    speel(z,s,wat='verder na Continue: '); deur(1); ok('plateau 2',waar()==tuple(Z['aankomst'][1]))
if A[2]=='mis':
    l.stap('s3'); e.run(100); deur(2); z=2; s=start(z); q=Z['zalen'][z]
    # het puin in varen
    s=speel(z,s,lambda c:c[1] is not None and tik(z,c)[1] is None,wat='tot vlak voor het puin: '); bollen('voor het puin',z,s); shot('puin0'); s=tik(z,s); kijk.nu=kijk.nu
    r=kijk.nu
    for i in range(40):
        e.core.set_keys(KEYS[r]); e.run(1)
        if stand()==1: break
    e.core.set_keys(); e.run(40); shot('puin1'); ok('zweeft terug',stand()==4); rust(); e.run(10); kijk.nu='UP'; ok('puin: terug op het plateau',waar()==s[2]); bollen('na het puin',z,s); shot('puin2')
    tikken('UP',False); s=((s[0]+1)%KL,None,(s[2][0],q['py'])); ok('gewoon lopen na het puin',waar()==s[2]); tikken('UP'); s=tik(z,s); ok('op de plaats lopen aan de rand',waar()==s[2]); bollen('na lopen aan de rand',z,s)
    # bewoner
    naast=lambda c:next((r for a,r,_ in zetten(z,c) if a=='vecht'),None); s=speel(z,s,naast,wat='naast de bewoner: '); r=naast(s); ok('gevecht midden in de puzzel, op een planeet',s[1] is not None); bewoner(z,s,r); s2=next(n for a,q_,n in zetten(z,s) if a=='spring' and q_==r); kijk(r); e.press('A',hold=2,after=4); rust(); e.run(4); s=s2; ok('op de planeet van de bewoner',waar()==s[2]); bollen('op zijn planeet',z,s)
    # terug naar het plateau, dan het model: alles op nul
    s=speel(z,s,lambda c:c[1] is None,wat='terug naar het plateau: '); NPC.clear(); NPC.update(mensen()); mx,my=Z['model'][z]; doel=next(c for c in ((mx,my+1),(mx+1,my+1),(mx-1,my),(mx+2,my)) if vrij(*c)); l.loop(doel); r='UP'; e.press(r,hold=8,after=14); e.press('A',after=40); ok('model vraagt',bool(vast())); shot('model'); dicht(); deur(z); s=start(z); ok('model: zaal op nul',waar()==s[2]); bollen('na het model',z,s)
    kx,ky=Z['kijker'][z]; doel=next(c for c in ((kx,ky+1),(kx+1,ky+1),(kx-1,ky),(kx+2,ky)) if vrij(*c)); l.loop(doel); r='UP'; e.press(r,hold=8,after=14); [e.press('A',after=60) for _ in range(3)]; e.press('A',after=110); shot('kijker')
    for _ in range(400):
        if not vast(): break
        e.run(1)
    ok('kijker klaar',not vast() and waar()==doel); shot('kijker_na')
if A[2]=='stad':
    l.stap('s2'); e.run(120); print(l.plek()); e.press('UP',hold=16,after=240); ok('deur in',l.plek()[0]==N); shot('binnen'); q=Z['zalen'][0]; kijk.nu='UP'; t=0
    while waar()[1]>q['py']+2: tikken('UP'); t+=1
    s=(t,None,waar()); bollen('na de deur',0,s); s=speel(0,s,lambda c:isinstance(c[1],int)); shot('planeet1'); s=speel(0,s,lambda c:c[1] is None,wat='weer terug: ')
    l.loop((CX,Z['mat'][1]-1)); e.press('DOWN',hold=30,after=240)
    if l.plek()[0]==N: e.press('DOWN',hold=30,after=240)
    ok('naar buiten',l.plek()[0]=='Diepejungle'); shot('buiten'); e.press('UP',hold=24,after=240); ok('weer naar binnen',l.plek()[0]==N); q=waar(); hx,hy=Z['poort_hal']; l.loop((hx,hy+1)); e.press('UP',hold=8,after=14); e.press('A',after=40); shot('ringdicht'); dicht(); ok('ring in de hal nog dicht',waar()==(hx,hy+1))
if A[2]=='verlies':
    # Magikarp verliest van Cosimo, midden in de puzzel: je wordt wakker in het Pokémon Center; terug in de gym begint de zaal opnieuw en staat hij er nog
    naast=lambda c:next((r for a,r,_ in zetten(1,c) if a=='vecht'),None)
    for keer in (0,1):
        l.stap('s4'); e.run(100); deur(1); z=1; s=start(z); ok('zaal op nul',waar()==s[2]); bollen('zaal 2',z,s); s=speel(z,s,naast,wat='naast de bewoner: '); r=naast(s)
        if keer: kijk(r); e.press('A',hold=2,after=50); ok('na het verlies staat hij er nog',bool(vast())); shot('nogsteeds'); break
        ok('verloren op een planeet',bewoner(z,s,r) is False and l.mem().u8[UITK]==2)
        for _ in range(60):
            if l.veld() and not vast() and l.plek()[0]!=N: break
            e.press('A',after=60)
        ok('wakker buiten de gym: '+l.plek()[0],l.plek()[0]!=N); shot('wakker')
print('fouten',fout)
