"""Speelt De Veelvraat (gym 5) uit in de emulator en vergelijkt na elke handeling de stand in de game met de regels van veelvraat_zoek.cpp.
python3.11 veelvraattest.py <map met test.gba en intro.bin> oplossing [film.mp4]|wild [zaal] [seed]|rand|verlies|save|stad
Debugscripts in de test-ROM (testrom.py): 1 = in de hal (Mewtwo), 2 = voor de deur in de stad, 3 = onder zaal 2 met zaal 1 gehaald, 4 = onder zaal 3 met zaal 1 en 2 gehaald, 5 = in de hal met een zwakke Pokémon.
wild = willekeurige handelingen, waar elke keer uit moet komen wat de regels zeggen (ook dat er niets gebeurt)."""
import sys,json,subprocess,random,tempfile
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/veelvraat/data/zaal.json')); QZ=Z['zalen']; B,HZ=13,9; l=Loper(A[1],'veelvraat'); KNOP=('UP','DOWN','LEFT','RIGHT'); VOLG,WACHT,VER,KLAAR=range(4)
if A[2]=='save': SAV=A[1]+'/veel.sav'; open(SAV,'wb').write(b'\xff'*131072); l.e=Emu(A[1]+'/test.gba',sav=SAV); load(l.e,A[1]+'/intro.bin'); l.e.run(30)
e=l.e; fout=0; won=0
NM=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout; stat=lambda n:int(re.search(r'(\w+) \w '+n+r'\n',NM).group(1),16); LOCK=stat('sLockFieldControls'); OBJ=sym('gObjectEvents'); OS=0
def offset(veld,st='SaveBlock1'):
    cc=subprocess.run(['arm-none-eabi-gcc','-print-prog-name=cc1'],capture_output=True,text=True).stdout.strip()
    i=subprocess.run(['arm-none-eabi-cpp','-iquote','include','-Wno-trigraphs','-DMODERN=1','-DTESTING=0','-DEMERALD','-std=gnu17','-'],input=f'#include "global.h"\nu32 xx={veld};\n',capture_output=True,text=True,cwd=R).stdout
    return int(re.search(r'xx:\n\s*\.word\s+(\d+)',subprocess.run([cc,'-quiet','-mthumb','-mabi=apcs-gnu','-std=gnu17','-','-o','-'],input=i,capture_output=True,text=True).stdout).group(1))
VARS=offset('offsetof(struct SaveBlock1,vars)'); OS=offset('sizeof(struct ObjectEvent)'); OX_=offset('offsetof(struct ObjectEvent,currentCoords)'); OID=offset('offsetof(struct ObjectEvent,localId)')
film=A[2]=='oplossing' and len(A)>3; knip=[False]; tel=[0]; _r=e.run
if film: ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','27','-preset','slow',A[3]],stdin=subprocess.PIPE)
def run(n):
    """opname: elk tweede beeldje naar ffmpeg; `knip` slaat het midden van gevechten over"""
    for _ in range(n):
        _r(1); tel[0]+=1
        if tel[0]%2==0 and not knip[0]: ff.stdin.write(e.img.to_pil().convert('RGB').tobytes())
def shot(n): e.img.to_pil().convert('RGB').resize((480,320),0).save(f'{A[1]}/veel_{n}.png')
vast=lambda:l.mem().u8[LOCK]
def var(i): m=l.mem(); return m.u16[m.u32[SB]+VARS+2*i]
def ok(t,c):
    global fout; fout+=not c; print(('ok   ' if c else 'FOUT '),t,l.plek(),flush=True)
    if not c: shot('fout%d'%fout)
    return c
def dicht(n=80,na=16):
    """teksten wegdrukken tot de speler weer kan lopen; een gevecht onderweg wordt uitgevochten"""
    global won
    for _ in range(n):
        if not vast() and l.veld():
            e.run(4)
            if not vast() and l.veld(): return True
        if not l.veld():
            e.run(200); knip[0]=True
            for k in range(600):
                e.press('B' if k%3==2 or k%30>25 else 'A',after=24)
                if l.veld():
                    e.run(40)
                    if l.veld(): break
            knip[0]=False; won+=1; e.run(30); continue
        e.press('A',after=na)
    return False
class Stand:
    """dezelfde regels als struct Spel in veelvraat_zoek.cpp"""
    def __init__(s,z): s.z=z; s.k=''.join('#' if c in '#D' else '.' if c in 'VT' else c for c in QZ[z]['g']); s.p=8*B+6; s.g=8*B+5; s.m=VOLG; s.maag=[]; s.it={i:y*B+x for i,(x,y,_) in enumerate(QZ[z]['dingen'])}; s.af=set()
    def buur(s,c,d): x,y=c%B+(0,0,-1,1)[d],c//B+(-1,1,0,0)[d]; return y*B+x if 0<=x<B and 0<=y<HZ else None
    def op(s,c): return next((i for i,q in s.it.items() if q==c),None)
    def open(s,c): q=s.k.find(s.k[c].lower()); return s.op(q) is not None or (s.g==q and bool(s.maag)) or c in (s.p,s.g) or s.op(c) is not None
    def vloer(s,c): t=s.k[c]; return t in '.ab' or t in 'AB' and s.open(c)
    def spuug(s,d):
        c=s.buur(s.g,d)
        if not s.maag or c is None or c==s.p or s.op(c) is not None or not s.vloer(c): return False
        s.it[s.maag.pop()]=c; return True
    def doe(s,a):
        """geeft False als er niets gebeurt"""
        d=a&3; c=s.buur(s.p,d)
        if c is None: return False
        if a<4:
            if c==s.g:
                if s.m!=VOLG: return False
                if s.k[c]=='G': s.p=c
                else: s.p,s.g=s.g,s.p
                return True
            if s.op(c) is not None or not s.vloer(c): return False
            o=s.p; s.p=c
            if s.m==VOLG: s.g=o
            return True
        if a>=8:
            if c!=s.g or s.k[c]=='G': return False
            s.m=WACHT if s.m==VOLG else VOLG; return True
        if c==s.g: return s.k[c]!='G' and s.spuug(d)
        i=s.op(c)
        if i is not None:
            if s.m!=VOLG or len(s.maag)>1: return False
            s.maag.append(i); del s.it[i]; return True
        if s.k[c]=='G':
            if s.m!=VOLG or len(s.maag)!=2: return False
            s.g=c; return True
        if s.k[c]=='K':
            if s.m==VOLG and not s.maag:
                q=c; r=s.buur(c,d)
                if r is None or s.op(r) is not None or not s.vloer(r): return False
                while r is not None and s.op(r) is None and s.vloer(r): q=r; r=s.buur(q,d)
                s.g=q; s.m=VER
                if r is not None and s.op(r) is not None: i=s.op(r); s.maag.append(i); del s.it[i]
                return True
            if s.m==VER:
                q=c
                while q is not None and q!=s.g: q=s.buur(q,d)
                if q is None: return False
                if not s.maag: s.g=s.p; s.m=VOLG; return True
                return s.spuug(d)
        return False
    def code(s): return s.g,s.m,len(s.maag),tuple(s.it.get(i,127) for i in range(3))
def lees(z): a,b,c=(var(3*z+i) for i in range(3)); return a&127,a>>7&3,a>>9&3,(b&127,b>>7&127,c&127)
def verschil(s):
    """klopt alles op de kaart met de regels: stand, speler, objecten en tegels?"""
    z=s.z; o=QZ[z]['y0']; f=[]; n,(px,py)=l.plek()
    if (px-1,py-o)!=(s.p%B,s.p//B): f.append(('speler',(px-1,py-o),(s.p%B,s.p//B)))
    if lees(z)!=s.code(): f.append(('stand',lees(z),s.code()))
    m=l.mem(); ob={m.u8[OBJ+i*OS+OID]:(m.s16[OBJ+i*OS+OX_]-8,m.s16[OBJ+i*OS+OX_+2]-7-o) for i in range(16) if m.u8[OBJ+i*OS]&1 and i}
    dichtbij=lambda c:abs(c%B-s.p%B)<8 and abs(c//B-s.p//B)<6; basis=sum(1+len(q['dingen']) for q in QZ[:z])
    for i,c in [(0,s.g)]+[(i+1,c) for i,c in s.it.items()]:
        w=ob.get(basis+1+i)
        if w!=(c%B,c//B) and (w or dichtbij(c)): f.append(('object',i,w,(c%B,c//B)))
    for i in s.maag:
        if basis+2+i in ob: f.append(('ingeslikt maar er nog',i))
    g=sym('gBackupMapLayout'); base,ww=m.u32[g+8],m.u32[g]
    for c,t in enumerate(s.k):
        echt=not m.u16[base+2*((c//B+o+7)*ww+c%B+8)]>>10&3; vrij=s.g==c if t=='G' else s.vloer(c)
        if echt!=vrij: f.append(('tegel',c%B,c//B,t,echt))
    return f
def stap(d):
    """een cel lopen; geeft terug of het gelukt is"""
    p=l.plek()[1]
    for i in range(24):
        e.core.set_keys(KEYS[KNOP[d]]); e.run(1)
        if l.plek()[1]!=p: break
    e.core.set_keys(); e.run(18); return l.plek()[1]!=p
def kijk(d):
    if l.mem().u8[OBJ+offKijk]&15!=(2,1,3,4)[d]: e.press(KNOP[d],hold=2,after=14)
offKijk=0x18
def handel(s,a):
    d=a&3
    if a<4: stap(d); return
    kijk(d); c=s.buur(s.p,d); gul=c==s.g and s.k[c]!='G'; tr=s.op(c)
    if tr is not None and QZ[s.z]['dingen'][tr][2]=='T' and tr not in s.af: e.press('A',after=30); dicht(); s.af.add(tr); kijk(d)
    e.press('A',after=30)
    if gul and s.maag:
        e.run(20)
        if a>=8: e.press('DOWN',after=12)
        e.press('A',after=20)
    dicht()
def rij(s,acties,elke=False,naam=''):
    for n,a in enumerate(acties):
        c=s.buur(s.p,a&3)
        if a>=8 and (c!=s.g or s.k[c]=='G') or a<8 and a>3 and c==s.g and not s.maag: continue      # praten met een lege Gulpin is wisselen, geen spugen
        handel(s,a); s.doe(a); f=verschil(s)
        if naam and a>3: shot(f'{naam}_{n}')
        if f: return ok(f'zaal {s.z+1} actie {n} {"udlrUDLRwxyz"[a]}: {f}',False)
    return True
def pad(z):
    d=tempfile.mkdtemp(); subprocess.run(['g++','-O2','-w','-o',d+'/z',R+'tools/concept/kaarten/veelvraat_zoek.cpp'],check=True); g=QZ[z]['g'].replace('D','#').replace('T','V')
    o=subprocess.run([d+'/z','pad'],input='\n'.join(g[i*B:i*B+B] for i in range(HZ)),capture_output=True,text=True).stdout; return ['udlrUDLRwxyz'.index(c) for c in o.split('pad ')[1].split()[0]]
def naar(b):
    """kortste weg over de kaart zoals hij nu in het geheugen staat, om alle mensen heen"""
    m=l.mem(); g=sym('gBackupMapLayout'); base,ww=m.u32[g+8],m.u32[g]; ob={(m.s16[OBJ+i*OS+OX_]-7,m.s16[OBJ+i*OS+OX_+2]-7) for i in range(16) if m.u8[OBJ+i*OS]&1 and i}; a=l.plek()[1]; van={a:None}; q=[a]
    for c in q:
        for d,(dx,dy) in enumerate(((0,-1),(0,1),(-1,0),(1,0))):
            n=(c[0]+dx,c[1]+dy)
            if n not in van and 0<=n[0]<Z['W'] and 0<=n[1]<Z['H'] and not m.u16[base+2*((n[1]+7)*ww+n[0]+7)]>>10&3 and n not in ob: van[n]=(c,d); q.append(n)
    if b not in van: return False
    u=[]
    while van[b]: b,d=van[b]; u.append('udlr'[d])
    return lopen(u[::-1])
def lopen(cellen):
    for d in cellen:
        if not stap('udlr'.index(d)): return False
    return True
if A[2]=='oplossing':
    l.stap('s1'); e.run(120); shot('hal')
    if film: e.run=run; e.run(40)
    lopen('u'*(l.plek()[1][1]-QZ[0]['y0']-8))
    for z in range(3):
        s=Stand(z); P=pad(z); ok(f'zaal {z+1}: begin {verschil(s) or ""}',not verschil(s)); shot(f'z{z+1}'); r=rij(s,P,naam=f'z{z+1}'); ok(f'zaal {z+1}: opgelost in {len(P)} acties',r)
        if not r: break
        ok(f'zaal {z+1}: door naar boven',lopen('u'*4)); dicht(); won>=0
    print('gevechten',won); lopen('uu'); e.run(60); shot('podium'); ok('alle vier de trainers',won==4)
    if film: ff.stdin.close(); ff.wait(); e.run=_r
    for z in (2,1,0): ok(f'zaal {z+1} is klaar {lees(z)}',lees(z)[1]==KLAAR or z==2)
if A[2]=='wild':
    z=int(A[3]); rn=random.Random(int(A[4])); l.stap(f's{(1,3,4)[z]}'); e.run(120); lopen('u'*(l.plek()[1][1]-QZ[z]['y0']-8)); s=Stand(z); n=0; T=int(A[5]) if len(A)>5 else 250; tel={}
    while n<T:
        a=rn.choice([0,1,2,3]*3+list(range(4,12))); c=s.buur(s.p,a&3)
        if a<4 and (c is None or c in (6,8*B+6)): continue                       # niet de zaal uit
        if a>3 and c is not None and (c==s.g or s.op(c) is not None or s.k[c] in 'KG') or a<4:
            k='udlrUDLRwxyz'[a]; tel[k]=tel.get(k,0)+1
            if not rij(s,[a]): break
            n+=1
    ok(f'zaal {z+1}: {n} willekeurige acties {tel}',n==T); print('gevechten',won)
G_='Havenstad_Gym'
def naar_zaal(z): lopen('u'*(l.plek()[1][1]-QZ[z]['y0']-8)); return Stand(z)
def spel(s,rijtje): return rij(s,['udlrUDLRwxyz'.index(c) for c in rijtje])
if A[2]=='rand':
    l.stap('s1'); e.run(120); s=naar_zaal(0); ok('Gulpin wacht',spel(s,'y')); kijk(2); e.press('A',after=40); shot('mee'); dicht(); s.doe(10); ok('en loopt weer mee',not verschil(s))
    e.press('START',after=60); e.press('B',after=60); ok(f'na het menu {verschil(s) or ""}',not verschil(s))
    lopen('dd'); ok('zaal uit: Gulpin blijft',lees(0)[0]==s.g); lopen('uu'); ok(f'zaal weer in {verschil(s) or ""}',not verschil(s))
    spel(s,'uu'); lopen('l'); s.doe(2); kijk(0); dicht(); ok('nog goed',not verschil(s)); ok('naar het gat',spel(s,'uu')); kijk(0); e.press('A',after=70); shot('gat_dun'); dicht()
    spel(s,'l'*5); kijk(0); s_=s.code(); print('kier',l.plek()); ok('leeg door de kier en terug',spel(s,'UU')); shot('kier')
    P=pad(0); l.stap('s1'); e.run(120); s=naar_zaal(0); rij(s,P[:-7]); print(s.code(),l.plek())
    l.stap('s3'); e.run(120); lopen('d'*1); ok(f'warp met zaal 1 gehaald: {lees(0)}',lees(0)[1]==KLAAR); ok('zaal 1 van boven naar beneden te lopen',naar((7,46))); shot('terug'); dicht()
    naar((9,50)); kijk(0); e.press('A',after=220); ok('lift naar zaal 2',l.plek()[1]==(7,34)); shot('lift'); s=Stand(1); ok(f'zaal 2 begin {verschil(s) or ""}',not verschil(s))
    l.stap('s1'); e.run(120); naar((9,52)); kijk(0); e.press('A',after=60); shot('gids'); dicht()
if A[2]=='save':
    l.stap('s4'); e.run(120); s=naar_zaal(2); P=pad(2); k=[i for i,a in enumerate(P) if a>3][5]+1; ok('halverwege zaal 3',rij(s,P[:k])); c=s.code(); shot('voor_save'); e.press('START',after=60); [e.press(q,after=15) for q in ('UP','RIGHT','RIGHT','RIGHT')]; shot('save1'); e.press('A',after=90)
    for _ in range(12):
        if not vast(): break
        e.press('A',after=90)
    e.run(200); shot('save2'); ok('opgeslagen',open(SAV,'rb').read()!=b'\xff'*131072); e.press('B',after=60); p=l.plek(); e.core.reset(); e.run(400)
    for i in range(60):
        if l.veld() and l.plek()==p and not vast(): break
        e.press('A' if i%2 else 'START',after=60)
    e.run(120); shot('na_continue'); ok(f'Continue: alles zoals het was {verschil(s) or ""}',not verschil(s)); ok('en verder tot het eind',rij(s,P[k:]))
if A[2]=='verlies':
    l.stap('s5'); e.run(120); s=naar_zaal(0); P=pad(0); k=[i for i,a in enumerate(P) if a>3][0]; rij(s,P[:k]); kijk(P[k]&3); e.press('A',after=60); dicht(200); e.run(200); dicht(40); ok(f'verloren: gym uit {l.plek()}',l.plek()[0]!=G_)
    l.stap('s1'); e.run(150); s=naar_zaal(0); ok(f'zaal 1 begint opnieuw {verschil(s) or ""}',not verschil(s)); rij(s,P[:k]); kijk(P[k]&3)
    for _ in range(12):
        if not l.veld(): break
        e.press('A',after=30)
    ok('de trainer die won, vecht opnieuw',not l.veld())
if A[2]=='stad':
    l.stap('s2'); e.run(120); p=l.plek(); shot('stad'); e.press('UP',hold=16,after=240); ok('deur in',l.plek()[0]==G_); shot('binnen'); e.press('DOWN',hold=16,after=240); ok(f'deur uit {p}',l.plek()==p)
print('fouten',fout)
