"""Speelt De Ontdooiers (gym 2) uit in de emulator en test de randgevallen.
python3.11 ontdooierstest.py <map met test.gba en intro.bin> oplossing|fout|rand|verlies|save|loting|stad [uit.mp4]
Debugscripts in de test-ROM (testrom.py): 1 = voor de mat (Mewtwo), 2 = voor de deur in de stad, 3 = zaal 2 met zaal 1 gehaald, 4 = zaal 3 met zaal 1 en 2 gehaald, 5 = zaal 1 met een zwakke Pokémon, 6 = als 3 maar zwak."""
import sys,json,subprocess
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
sys.path.insert(0,R+'tools/concept/kaarten')
D={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}; KANT={v:k for k,v in D.items()}; TEGEN=dict(UP='DOWN',DOWN='UP',LEFT='RIGHT',RIGHT='LEFT')
Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/ontdooiers/data/zaal.json')); QZ=Z['zalen']; l=Loper(A[1],'ontdooiers')
if A[2]=='save': SAV=A[1]+'/ont.sav'; open(SAV,'wb').write(b'\xff'*131072); l.e=Emu(A[1]+'/test.gba',sav=SAV); load(l.e,A[1]+'/intro.bin'); l.e.run(30)      # om te kunnen opslaan
e=l.e; fout=0
NM=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout; stat=lambda n:int(re.search(r'(\w+) \w '+n+r'\n',NM).group(1),16); LOCK=stat('sLockFieldControls'); OBJ=sym('gObjectEvents'); film=len(A)>3; OS,OX_=0x24,0x10
def offset(veld):
    """plek in SaveBlock1, uitgerekend door de compiler"""
    i=subprocess.run(['arm-none-eabi-cpp','-iquote','include','-Wno-trigraphs','-DMODERN=1','-DTESTING=0','-DEMERALD','-std=gnu17','-'],input=f'#include "global.h"\nu32 xx=offsetof(struct SaveBlock1,{veld});\n',capture_output=True,text=True,cwd=R).stdout; cc=subprocess.run(['arm-none-eabi-gcc','--print-prog-name=cc1'],capture_output=True,text=True).stdout.strip()
    return int(re.search(r'xx:\n\s*\.word\s+(\d+)',subprocess.run([cc,'-quiet','-mthumb','-mabi=apcs-gnu','-std=gnu17','-','-o','-'],input=i,capture_output=True,text=True).stdout).group(1))
VARS=offset('vars')
if film:                                                       # opname: elk tweede beeldje naar ffmpeg; `knip` slaat stukken over (het midden van gevechten)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','27','-preset','slow',A[3]],stdin=subprocess.PIPE); _r=e.run; tel=[0]; knip=[False]
    def run(n):
        for _ in range(n):
            _r(1); tel[0]+=1
            if tel[0]%2==0 and not knip[0]: ff.stdin.write(e.img.to_pil().convert('RGB').tobytes())
def shot(n): e.img.to_pil().convert('RGB').resize((480,320),0).save(f'{A[1]}/ont_{n}.png')
def vast(): return l.mem().u8[LOCK]
def var(z): m=l.mem(); return m.u16[m.u32[SB]+VARS+2*z]
def ok(t,c):
    global fout; fout+=not c; print(('ok   ' if c else 'FOUT '),t,l.plek(),flush=True)
    if not c: shot('fout%d'%fout)
    return c
def a_(n=1,na=24):
    for _ in range(n): e.press('A',after=na)
def dicht(n=60,na=30):
    """teksten wegdrukken tot de speler weer kan lopen; een gevecht onderweg wordt uitgevochten"""
    global won
    for _ in range(n):
        if not vast() and l.veld():
            e.run(4)
            if not vast() and l.veld(): return True
        if not l.veld():
            e.run(200)                                          # de overgang voorbij, anders telt één gevecht dubbel
            if film: knip[0]=True
            for k in range(600):
                e.press('B' if k%3==2 or k%30>25 else 'A',after=24)      # B, en af en toe een paar achter elkaar: niet blijven hangen in "wil je wisselen?"
                if l.veld():
                    e.run(40)                               # het scherm wisselt nog even heen en weer na een gevecht
                    if l.veld(): break
            if film: knip[0]=False
            won+=1; e.run(30)
        a_(1,na)
    return False
won=0
import importlib; O=importlib.import_module('ontdooiers')
def objecten(): m=l.mem(); return {(m.s16[OBJ+i*OS+OX_]-7,m.s16[OBJ+i*OS+OX_+2]-7) for i in range(1,16) if m.u8[OBJ+i*OS]&1}
def naar(b):
    """objecten verderop verschijnen pas als je dichtbij komt: loop je vast, dan opnieuw zoeken"""
    for _ in range(6):
        r=_naar(b)
        if r is not None: return r
    return False
def _naar(b):
    """kortste weg over de kaart zoals hij nu in het geheugen staat, om alle objecten heen"""
    m=l.mem(); g=sym('gBackupMapLayout'); base,ww=m.u32[g+8],m.u32[g]; ob=objecten(); vrij=lambda x,y:not m.u16[base+2*((y+7)*ww+x+7)]>>10&3 and (x,y) not in ob
    van={l.plek()[1]:None}; q=list(van)
    for c in q:
        if c==b: break
        for dx,dy in KANT:
            n=(c[0]+dx,c[1]+dy)
            if n not in van and 0<=n[0]<Z['W'] and 0<=n[1]<Z['H'] and vrij(*n): van[n]=c; q.append(n)
    if b not in van: return False
    u=[]
    while b: u.append(b); b=van[b]
    u=u[::-1]
    for a,b in zip(u,u[1:]):
        for i in range(40):
            e.core.set_keys(KEYS[KANT[b[0]-a[0],b[1]-a[1]]]); e.run(1)
            if l.plek()[1]==b: break
        if l.plek()[1]!=b: e.core.set_keys(); e.run(10); return None
        e.run(8)
    e.core.set_keys(); e.run(10); return True
def kijk(r):
    if l.mem().u8[OBJ+0x18]&15!=dict(DOWN=1,UP=2,LEFT=3,RIGHT=4)[r]: e.press(r,hold=3,after=12)      # kijkt hij al zo, dan zou hij de schots op lopen
def kachel(z): ok_=naar((7,QZ[z]['y0']+7)); kijk('UP'); a_(1,30); return ok_
def stand(z,rij):
    s=O.Stand(z)
    for i in rij: s.ontdooi(i)
    return s
def dichtbij(p,o): x,y=l.plek()[1]; return abs(p[0]+1-x)<8 and abs(p[1]+o-y)<7      # verder weg bestaan objecten niet
def klopt(z,rij):
    """staan alle objecten, tegels en de variabele zoals de regels zeggen?"""
    s=stand(z,rij); o=QZ[z]['y0']; ob=objecten(); m=l.mem(); g=sym('gBackupMapLayout'); base,ww=m.u32[g+8],m.u32[g]; f=[]
    for i,p in enumerate(s.p):
        if s.wie[i][0]!='Z' and (p[0]+1,p[1]+o) not in ob and dichtbij(p,o): f.append(('figuur',i,p))
    for p,b in zip(s.slee,s.brug):
        if b is None and (p[0]+1,p[1]+o) not in ob and dichtbij(p,o): f.append(('slee',p))
    for y in range(9):
        for x in range(13):
            c=s.g[y][x]; echt=m.u16[base+2*((y+o+7)*ww+x+8)]>>10&3; los=c in '.abcS' and (x,y) or None; vrij=c in '.abcS' or any(b==(x,y) for b in s.brug) or any(s.wie[i][0]=='Z' and s.vast[i] and s.p[i]==(x,y) for i in range(len(s.p)))
            if bool(echt)==bool(vrij): f.append(('tegel',x,y,c,echt))
    v=len(rij)<<12|sum(i<<3*k for k,i in enumerate(rij))
    if var(z)&0x7FFF!=v: f.append(('var',hex(var(z)),hex(v)))
    return f
SB2=sym('gSaveBlock2Ptr'); gehad=set(); from gymzaal_ontdooiers import GEVECHTEN
def vechters(z,tid=None):
    """zelfde loting als Ontdooi_Vecht in src/gym_ontdooiers.c"""
    m=l.mem(); a=m.u32[SB2]+10 if tid is None else 0; t=sum(m.u8[a+k]<<8*k for k in range(4)) if tid is None else tid
    w=[i for i,q in enumerate(O.ZALEN[z]['wie']) if q[0] in 'PT']; r=(((t^((z+1)*0x9E3779B9&0xFFFFFFFF))*0x41C64E6D+0x6073)&0xFFFFFFFF)>>12; n=len(w); nog=GEVECHTEN[z]; uit=[]
    for i in w: v=r%n<nog; r//=n; n-=1; nog-=v; uit+=[i]*v
    return uit
def loot(z,wie):
    """zet een trainernummer waarbij precies deze figuren vechten"""
    t=next(t for t in range(1,99999) if vechters(z,t*7919)==sorted(wie))*7919; m=l.mem(); a=m.u32[SB2]+10
    for k in range(4): m.u8[a+k]=t>>8*k&255
def ontdooi(z,i,rij,naam=''):
    """ketel halen, naar een vrije kant van het blok, schenken, alles laten gebeuren en de uitkomst nakijken"""
    s=stand(z,rij); so,x,y,k,_=s.wie[i]; o=QZ[z]['y0']
    if not kachel(z) or not var(z)&0x8000: return ok(f'zaal {z+1}: ketel gepakt voor {i}',False)
    b=s.bereik(); kan=[(r,(x+dx,y+dy)) for r,(dx,dy) in D.items() if r!=k and (x+dx,y+dy) in b]
    for r,c in kan:
        if naar((c[0]+1,c[1]+o)): break
    else: return ok(f'zaal {z+1}: bij blok {i} te komen',False)
    kijk(TEGEN[r]); a_(1,40); w0=won; naam and shot(naam+'_a')
    for _ in range(8):                                          # tekst, dan ja
        if e_vraag(): break
        a_(1,30)
    a_(1,10); e.run(20); naam and shot(naam+'_b'); e.run(28); naam and shot(naam+'_c'); klaar=dicht(80); e.run(10); naam and shot(naam+'_d'); f=klopt(z,rij+[i]); g_=int(i in vechters(z) and (z,i) not in gehad); g_ and gehad.add((z,i)); ok(f'zaal {z+1}: {rij} + {i} ({so}) gevechten {won-w0} (hoort {g_}) {f or ""}',klaar and not f and won-w0==g_); return not f
TK=sym('gTasks')
def e_vraag(): m=l.mem(); f=stat('Task_HandleYesNoInput')&~1; return any(m.u8[TK+i*40+4] and m.u32[TK+i*40]&~1==f for i in range(16))
def zaal(z,rij):
    for k,i in enumerate(rij):
        if not ontdooi(z,i,list(rij[:k]),f'z{z+1}_{"".join(map(str,rij[:k+1]))}'): return False
    return True
def terug(z):
    kachel(z)
    for _ in range(20):
        if e_vraag(): break
        a_(1,30)
    a_(1,10); r=dicht(20); e.run(20); ok(f'zaal {z+1}: iedereen weer bevroren {klopt(z,[]) or ""}',r and not klopt(z,[]))
def pak(v=5): 
    for _ in range(v): e.press('B',after=40)
if A[2]=='oplossing':
    l.stap('s1'); e.run(120); G0=l.plek()[0]
    if film: e.run=run; e.run(40)
    for z,q in enumerate(QZ):
        if not zaal(z,q['oplossing']): break
        ok(f'zaal {z+1}: door de deur',naar((7,q['y0']-2))); shot(f'deur{z+1}')
    ok('bij het podium',naar((7,Z['leader'][1]+1))); shot('podium'); e.run(60); print('gevechten',won)
    if film: ff.stdin.close(); ff.wait(); e.run=_r
    ux,uy=Z['lift_uit']; ix,iy=Z['lift_in']; naar((ux,uy+1)); kijk('UP'); a_(1,200); ok('lift naar beneden',l.plek()[1]==(ix,iy+1)); shot('lift'); kijk('UP'); a_(1,200); ok('lift naar boven',l.plek()[1]==(ux,uy+1))
    for z in (2,1,0): q=QZ[z]; ok(f'te voet terug door zaal {z+1}',naar((7,q['y0']+7))); ok(f'zaal {z+1} staat opgelost {klopt(z,q["oplossing"]) or ""}',not klopt(z,q['oplossing'])); shot(f'later{z+1}')
    ok('tot aan de uitgang',naar((7,52))); kachel(0); a_(1,60); ok('kachel van een gehaalde zaal: alleen tekst',vast() and not e_vraag()); dicht(); ok('geen ketel',not var(0)&0x8000)
if A[2]=='fout':                                                # iedereen minstens een keer te vroeg ontdooid, steeds gevolgd door terugzetten
    l.stap('s1'); e.run(120); print('begin',klopt(0,[]))
    for z in range(3):
        mis=[r for r,(s_,b_) in O.AL[z].items() if len(r)==QZ[z]['K'] and (6,0) not in b_]; rijen=[]; over=set(sum(mis,()))                                      # wie alleen op de goede weg te bereiken is, telt niet mee
        while over: r=max(mis,key=lambda r:(len(set(r)&over),r)); assert set(r)&over; rijen.append(list(r)); over-=set(r)
        if z: l.stap(f's{z+2}'); e.run(120); won=0; gehad.clear()
        for r in rijen:
            zaal(z,r); shot(f'fout_{z+1}_{"".join(map(str,r))}'); q=QZ[z]; ok(f'zaal {z+1} {r}: uitgang dicht',not naar((7,q['y0']))); terug(z)
        print('gevechten',won)
if A[2]=='rand':
    l.stap('s1'); e.run(120); ok('lift zonder gehaalde zaal',naar((9,50))); kijk('UP'); a_(1,60); ok('alleen tekst',vast() and l.plek()[1]==(9,50)); shot('lift0'); dicht()
    ok('gids',naar((9,52))); kijk('UP'); a_(1,60); shot('gids'); dicht()
    naar((11,45)); 
    for r,c,n in (('RIGHT',(12,45),'hendel'),('LEFT',(11,45),'blok')): naar(c); kijk(r); a_(1,90); shot(n); ok(n+': tekst',vast()); dicht(); ok(n+': vrij',not vast())
    naar((4,42)); kijk('DOWN'); a_(1,90); shot('slee'); ok('slee: tekst',vast()); dicht()
    kachel(0); shot('ketel'); ok('ketel in de hand',var(0)==0x8000); kijk('UP'); a_(1,60); ok('tweede ketel mag niet',vast()); dicht(); ok('nog steeds een ketel',var(0)==0x8000)
    naar((2,42)); kijk('LEFT'); a_(1,60); shot('indeweg'); ok('in de weg: tekst zonder vraag',not e_vraag()); dicht(); ok('ketel nog vol',var(0)==0x8000)
    naar((1,43)); kijk('UP'); a_(1,60)
    for _ in range(6):
        if e_vraag(): break
        a_(1,40)
    shot('vraag'); e.press('B',after=30); dicht(); ok('nee: niets gebeurd',var(0)==0x8000)
    e.press('START',after=60); shot('menu'); e.press('B',after=60); ok('menu: blokken en ketel er nog',not klopt(0,[]) and var(0)==0x8000); e.press('START',after=60); e.press('DOWN',after=20); e.press('A',after=200); [e.press('B',after=80) for _ in range(4)]; shot('na_scherm'); ok('na een heel scherm',not vast() and var(0)==0x8000)
    naar((7,49)); e.run(10); ok('zaal uit: ketel terug op de kachel',var(0)==0); shot('uit')
    naar((7,46)); zaal(0,[2]); naar((7,51)); e.run(30); ok('weglopen en terug: zaal zoals je hem achterliet',naar((7,45)) and not klopt(0,[2])); shot('terug'); terug(0)
    zaal(0,[2,0]); terug(0); ok('verslagen trainer vecht niet nog eens',won==1)
if A[2]=='verlies':
    l.stap('s5'); e.run(120); loot(0,[2]); zaal(0,[0]); kachel(0); naar((1,43)); kijk('UP'); a_(1,40)
    for _ in range(8):
        if e_vraag(): break
        a_(1,30)
    a_(1,60); dicht(120); e.run(200); dicht(40); print(l.plek()); ok('verloren: kaart uit',l.plek()[0]!='Sneeuwbergen_Gym'); shot('verloren')
    l.stap('s1'); e.run(150); loot(0,[2]); naar((7,45)); ok(f'terug: zaal 1 weer bevroren {klopt(0,[]) or ""}',not klopt(0,[])); shot('na_verlies'); kachel(0); naar((1,43)); kijk('UP'); a_(1,40)
    for _ in range(8):
        if e_vraag(): break
        a_(1,30)
    a_(1,60)
    for _ in range(20):
        if not l.veld(): break
        a_(1,30)
    ok('trainer 1 vecht opnieuw (hij had gewonnen)',not l.veld()); shot('opnieuw')
if A[2]=='save':
    l.stap('s4'); e.run(120); zaal(2,[1,5]); kachel(2); ok('ketel in de hand',var(2)&0x8000); v=var(2); p=l.plek(); shot('voor_save'); e.press('START',after=60); [e.press(k,after=15) for k in ('UP','RIGHT','RIGHT','RIGHT')]; shot('save1'); e.press('A',after=90)      # Save staat vierde
    for _ in range(12):
        if not vast(): break
        e.press('A',after=90)
    e.run(200); shot('save2'); ok('opgeslagen',open(SAV,'rb').read()!=b'\xff'*131072); e.press('B',after=60); e.core.reset(); e.run(400)
    for i in range(60):
        if l.veld() and l.plek()==p and not vast(): break
        e.press('A' if i%2 else 'START',after=60)
    e.run(120); shot('na_continue'); ok(f'Continue: zelfde plek en stand {hex(v)} {hex(var(2))}',l.plek()==p and var(2)==v)
    s_=[q for q in klopt(2,[1,5]) if q[0]!='var']; ok(f'Continue: figuren en tegels {s_ or ""}',not s_)
    zaal_=[1,5,2]; s=stand(2,[1,5]); a=naar((8+1-1,QZ[2]['y0']+8)); kijk('RIGHT'); a_(1,40)
    for _ in range(8):
        if e_vraag(): break
        a_(1,30)
    a_(1,60); dicht(); ok(f'na Continue verder: {klopt(2,zaal_) or ""}',not klopt(2,zaal_)); ontdooi(2,6,zaal_,'na'); ok('zaal 3 uit',naar((7,12)))
if A[2]=='loting':                                              # alle uitkomsten komen even vaak voor, en het spel loot hetzelfde als vechters()
    from collections import Counter
    import random; r_=random.Random(5)
    for z in range(3): c=Counter(tuple(vechters(z,r_.getrandbits(32))) for _ in range(12000)); print(z+1,dict(c)); ok(f'zaal {z+1}: elke loting ongeveer even vaak',len(c)==(2,2,6)[z] and max(c.values())<1.15*min(c.values()))
    l.stap('s1'); e.run(120); loot(0,[0]); zaal(0,[0,2]); ok('de hiker vocht',won==1); terug(0)
    l.stap('s4'); e.run(120); loot(2,[3,4]); q=QZ[2]['oplossing']; zaal(2,q); print('gevechten',won)
if A[2]=='stad':
    l.stap('s2'); e.run(120); p=l.plek(); shot('stad'); print(p); e.press('UP',hold=16,after=240); ok('deur in',l.plek()[0]=='Sneeuwbergen_Gym'); naar((7,45)); zaal(0,[0]); naar(tuple(Z['mat'])); e.press('DOWN',hold=16,after=240); ok('deur uit',l.plek()==p); shot('buiten'); e.press('UP',hold=16,after=240); naar((7,46)); ok(f'opnieuw naar binnen: zaal 1 weer bevroren {klopt(0,[]) or ""}',not klopt(0,[]))
print('fouten',fout)
