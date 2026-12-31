"""Speelt gym 6 (De Stoet) uit in de emulator volgens het pad van de zoeker en vergelijkt na elke stap de hele staart met de regels.
python3.11 zaaltest_stoet.py <map met test.gba en intro.bin> <deel ...> [film=uit.mp4]
Debugscripts van testrom.py maakt deze regel zelf: python3.11 zaaltest_stoet.py rom <map>  (1 = zaal 1 met alle vlaggen gewist, 2 = idem maar alle dansers al verslagen, 3 = zaal 2 met een Caterpie lv 2).
Delen: oplossing (alle drie de zalen tot het podium, in looppas, twaalf echte gevechten), klem (insluiten en loslaten), bord, menu, deur (stad in en uit), save, verlies (verliezen midden in zaal 2, opnieuw beginnen; in een eigen run, anders zit Mewtwo ook in het team)"""
import sys,json,random,os,subprocess
NAAM='JOAO BIA CAETANO IRACEMA ZECA LUANA OTAVIO DALVA TINO NINA RAFINHA CELIA'.split()
if sys.argv[1]=='rom':
    TV=lambda q,n=NAAM:''.join(f'{q}trainerflag TRAINER_SIELO_{t}; ' for t in n); WIS='clearflag FLAG_STOET_ZAAL1; clearflag FLAG_STOET_ZAAL2; clearflag FLAG_STOET_ZAAL3; setflag FLAG_SYS_B_DASH; setflag FLAG_SYS_POKEMON_GET; '; MT='givemon SPECIES_MEWTWO, 100, move1=MOVE_DARK_PULSE, move2=MOVE_PSYCHIC, move3=MOVE_THUNDERBOLT, move4=MOVE_ICE_BEAM; '
    sys.exit(subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/testrom.py',sys.argv[2],WIS+TV('clear')+MT+'warp MAP_STRANDSTAD_GYM, 7, 30; waitstate',WIS+TV('set')+MT+'warp MAP_STRANDSTAD_GYM, 7, 30; waitstate',
        WIS+TV('clear')+TV('set',['JOAO','BIA','ZECA'])+'setflag FLAG_STOET_ZAAL1; setrespawn HEAL_LOCATION_STRANDSTAD; givemon SPECIES_CATERPIE, 2; warp MAP_STRANDSTAD_GYM, 7, 11; waitstate','warp MAP_STRANDSTAD_GYM, 7, 11; waitstate']).returncode)
A=[a for a in sys.argv[1:] if not a.startswith('film=')]; FILM=[a[5:] for a in sys.argv if a.startswith('film=')]; sys.argv=[sys.argv[0]]
from looptest import *
KANT={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}; Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/stoet/data/zaal.json')); GYM_='Strandstad_Gym'; OBJ=sym('gObjectEvents'); DA=[tuple(d['plek']) for d in Z['dansers']]; BM,UITSLAG,CTRL=sym('gBattleMons'),sym('gBattleOutcome'),sym('gBattlerControllerFuncs')
KIES={int(l.split()[0],16)&~1 for l in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n') if l.split()[-1:] and l.split()[-1] in('HandleInputChooseAction','HandleInputChooseMove')}
class Test:
    def __init__(s,m):
        s.l=Loper(m,'stoet'); s.gevechten=0; s.snel=False; s.e=s.l.e; s.m=m; s.f=0; s.n=0; s.staart=[]; s.film()
    def film(s):
        if not FILM: return
        import subprocess; s.ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','24','-preset','slow',FILM[0]],stdin=subprocess.PIPE); r=s.e.run; t=[0]
        def run(n):
            for _ in range(n):
                r(1); t[0]+=1
                if t[0]%(16 if s.snel else 2)==0 and s.aan: s.ff.stdin.write(s.e.img.to_pil().convert('RGB').tobytes())
        s.aan=False; s.e.run=run
    def zeg(s,*a): print(*a,flush=True)
    def fout(s,*a): s.f+=1; s.zeg('FOUT',*a); s.e.shot(f'{s.m}/fout{s.f}.png')
    def shot(s,n): s.e.shot(f'{s.m}/s_{n}.png')
    def rij(s):
        """de echte stoet uit het geheugen: [(plek, wacht)] op volgorde"""
        m=s.l.mem(); u={}
        for i in range(16):
            o=OBJ+i*0x24
            if m.u8[o]&1 and not m.u8[o+2]&1 and m.u8[o+8]<=len(DA) and m.u8[o+0x1d]&7: b=m.u8[o+0x1d]; u[b&7]=((m.s16[o+0x10]-7,m.s16[o+0x12]-7),b>>7)
        return [u[k] for k in sorted(u)]
    def plek(s): return s.l.plek()[1]
    def klopt(s,wat):
        r=s.rij()
        if [(tuple(a),b) for a,b in s.staart]!=r: s.fout(wat,'staart',r,'verwacht',s.staart); s.staart=[list(q) for q in r]
    def stap(s,b,ren=False):
        a=s.plek(); r=KANT[b[0]-a[0],b[1]-a[1]]; s.e.core.set_keys(KEYS[r],*([KEYS['B']] if ren else []))
        for i in range(60):
            s.e.run(1)
            if s.l.plek()[1]!=a: break
        s.n+=1
        if s.l.plek()[1]!=b: s.e.core.set_keys(); s.e.run(20); s.fout('stap',a,'->',b,'is',s.l.plek()); return False
        o=a                                                   # zelfde regel als Stoet_SpelerBeweegt
        for q in s.staart:
            q[0],o=o,q[0]
            if q[1]: q[1]=0; break
        s.klopt(f'na stap naar {b}'); s.e.run(5 if ren else 13); return True
    def stil(s): s.e.core.set_keys(); s.e.run(24)
    def naar(s,c):
        a=s.plek(); s.stil(); s.e.press(KANT[c[0]-a[0],c[1]-a[1]],hold=3,after=22)
    def spreek(s,c):
        s.naar(c); s.e.press('A',after=50)
    def vecht(s,verlies=False):
        """een echt gevecht: steeds de eerste move die nog PP heeft, teksten weg met B; geeft de uitslag"""
        m=s.l.mem(); m.u8[UITSLAG]=0; n=0; s.gevechten+=1; s.snel=s.gevechten>1      # film: alleen het eerste gevecht op gewone snelheid, de rest 8x
        while not s.l.veld() and n<4000:
            n+=1; c=m.u32[CTRL]&~1
            if c in KIES:
                m.u8[BM+37]=15
                if not verlies: m.u16[BM+42]=m.u16[BM+46]          # twaalf gevechten zonder Pokémon Center
                s.e.press('A',hold=3,after=9)
            elif n>60: s.e.press('B',hold=3,after=9)
            else: s.e.run(12)
            s.uit=m.u8[UITSLAG] or getattr(s,'uit',0)
        if s.uit!=(2 if verlies else 1): s.fout('gevecht',s.gevechten,'uitslag',s.uit)
        u=s.uit; s.uit=0; s.snel=False; return u
    def tegels(s,wat):
        """elke trom: ingetrapt als er iemand op staat of zijn poort open is"""
        m=s.l.mem(); g=sym('gBackupMapLayout'); w=m.u32[g]; p=m.u32[g+8]; op={s.plek()}|{tuple(q[0]) for q in s.staart}; f=[]
        for i,q in enumerate(Z['trommels']):
            if q['groep'] in getattr(s,'gehad',set()): continue
            x,y=q['plek']; t=m.u16[p+2*((y+7)*w+x+7)]&0x3FF
            if t!=Z['wissels'][str(i)][0][2][(x,y) in op][0]: f.append((x,y))
        if f: s.fout(wat,'trommels kloppen niet',f)
    def door(s,n=8):
        """tekst wegdrukken tot de speler weer vrij is"""
        for _ in range(n): s.e.press('A',after=24)
    def danser(s,i):
        s.spreek(DA[i]); s.shot(f'praat{i+1}'); voor=[(tuple(a),b) for a,b in s.staart]; al=s.gevechten
        for _ in range(40):
            if len(s.rij())>len(s.staart): break
            if not s.l.veld():
                s.vecht(); s.e.run(30); r=s.rij()
                if len(r)==len(voor) and r!=voor: s.fout('staart na gevecht',r,voor)
                s.shot(f'na{i+1}')
                continue                                     # hij sluit zelf aan; nog een A zou de stoet aanspreken
            s.e.press('A',after=16)
        s.e.run(40); s.staart.insert(0,[DA[i],1]); s.klopt(f'danser {i+1} erbij'); s.tegels(f'danser {i+1}'); s.zeg('danser',i+1,NAAM[i],'gevecht' if s.gevechten>al else 'zonder gevecht','staart',len(s.staart))
    def begin(s,k):
        if FILM: s.aan=False
        s.l.stap(f's{k}'); s.e.run(100); s.staart=[]
        if FILM: s.aan=True
        if s.l.plek()!=(GYM_,(7,30)): s.fout('begin',s.l.plek())
    def zaal(s,z,ren):
        pad=[tuple(p) for p in Z['pad'][z]]; eerste=sum(1 for d in Z['dansers'] if d['zaal']<z)
        for i,(x,y,n) in enumerate(pad):
            if n>=0: s.danser(eerste+n); continue
            if (x,y)==s.plek(): continue
            wacht_=[q for q in Z['trommels']]
            if (x,y)==tuple(Z['deuren'][z]) and z<2:           # doorgang: warp naar de volgende mat
                s.stil(); s.shot(f'open{z+1}'); s.e.press('UP',hold=10,after=150); s.staart=[]
                if s.plek()!=tuple(Z['matten'][z+1]): s.fout('warp',s.l.plek())
                return
            if not s.stap((x,y),ren): return
            if any(q['groep'] not in s.gehad and all(tuple(t['plek']) in [s.plek()]+[tuple(k[0]) for k in s.staart] for t in Z['trommels'] if t['groep']==q['groep']) for q in Z['trommels'] if Z['poorten'][0] and next(p for p in Z['poorten'] if p['groep']==q['groep'])['zaal']==z):
                g=next(q['groep'] for q in Z['trommels'] if q['groep'] not in s.gehad and next(p for p in Z['poorten'] if p['groep']==q['groep'])['zaal']==z and all(tuple(t['plek']) in [s.plek()]+[tuple(k[0]) for k in s.staart] for t in Z['trommels'] if t['groep']==q['groep']))
                s.gehad.add(g); s.e.core.set_keys(); s.shot(f'vol{g}'); s.e.run(30); s.zeg('poort',g,'open bij stap',i,'staart',len(s.staart)); s.e.run(150)
                if g==3:
                    s.shot('liggen0'); s.e.press('A',after=60); s.e.press('A',after=60); s.shot('liggen1'); s.e.run(110); s.shot('vlinder1'); s.e.run(110); s.shot('vlinder2'); s.e.run(100); s.shot('vlinder3'); s.e.run(170); s.shot('vlinder4'); s.door(4); s.staart=[]; s.klopt('na de vlinders')
    def oplossing(s,ren=True):
        s.begin(1); s.gehad=set(); s.shot('begin')
        for z in range(3):
            s.zaal(z,ren if z else False); s.zeg('zaal',z+1,'klaar, op',s.l.plek(),'fouten',s.f)
        s.stil(); s.shot('deur3'); 
        if s.plek()[1]==Z['deuren'][2][1]+1: s.e.press('UP',hold=10,after=150)
        if s.plek()!=tuple(Z['matten'][3]): s.fout('leaderzaal',s.l.plek())
        s.loop(tuple(Z['leader'])); s.shot('podium'); s.spreek((Z['leader'][0],Z['leader'][1]-1)); s.shot('podiumtekst'); s.door(3)
        s.loop(tuple(Z['uitgang_voor'])); s.spreek(tuple(Z['uitgang'])); s.e.run(150)
        if s.plek()!=tuple(Z['ingang_voor']): s.fout('deur achterom',s.l.plek())
        s.shot('achterom'); s.spreek(tuple(Z['ingang'])); s.e.run(150)
        if s.plek()!=tuple(Z['uitgang_voor']): s.fout('deur achterom terug',s.l.plek())
        if FILM: s.aan=False
        # te voet terug door de gehaalde zalen
        for z in (3,2,1):
            s.loop(tuple(Z['matten'][z])); s.e.press('DOWN',hold=20,after=150); s.shot(f'terug{z}')
            d=Z['deuren'][z-1]
            if s.plek()!=(d[0],d[1]+1): s.fout('terug',z,s.l.plek()); return   # stapt zelf de deur uit
        s.loop(tuple(Z['matten'][0])); s.zeg('te voet terug bij de mat:',s.plek())
    def loop(s,z):
        """lopen zonder stoet, om de mensen heen die er nu staan"""
        import collections
        for _ in range(80):
            a=s.plek()
            if a==z: s.stil(); return
            m=s.l.mem(); mens={(m.s16[OBJ+i*36+0x10]-7,m.s16[OBJ+i*36+0x12]-7) for i in range(16) if m.u8[OBJ+i*36]&1 and not m.u8[OBJ+i*36+2]&1}; b=s.kaart(); van={a:None}; q=[a]
            for c in q:
                for d in KANT:
                    n=(c[0]+d[0],c[1]+d[1])
                    if n not in van and n not in mens and 0<=n[0]<Z['W'] and 0<=n[1]<Z['H'] and not b(*n) and (n==z or n not in map(tuple,Z['deuren']+Z['matten'])): van[n]=c; q.append(n)
            if z not in van: s.fout('geen weg',a,z); return
            c=z
            while van[c]!=a: c=van[c]
            s.e.core.set_keys(KEYS[KANT[c[0]-a[0],c[1]-a[1]]])
            for _ in range(40):
                s.e.run(1)
                if s.plek()!=a: break
            s.e.run(13); s.e.core.set_keys(); s.e.run(3)
    def kaart(s):
        m=s.l.mem(); g=sym('gBackupMapLayout'); w=m.u32[g]; p=m.u32[g+8]; return lambda x,y:m.u16[p+2*((y+7)*w+x+7)]>>10&3
    def klem(s):
        """loopt met de verkeerde volgorde zaal 2 in, tot niets meer kan; laat dan los"""
        s.begin(2); s.gehad=set(); s.zaal(0,False); r=random.Random(3)
        dicht=s.kaart(); weg=lambda c:[(c[0]+a,c[1]+b) for a,b in KANT if not dicht(c[0]+a,c[1]+b) and (c[0]+a,c[1]+b) not in [q[0] for q in s.staart]]
        bij=set(); 
        for n in range(400):
            c=s.plek(); d=[i for i in range(2,6) if i not in bij and abs(DA[i][0]-c[0])+abs(DA[i][1]-c[1])==1]
            if d: s.danser(d[0]); bij.add(d[0]); continue
            o=[q for q in weg(c) if q not in [DA[i] for i in range(2,6) if i not in bij] and q not in map(tuple,Z['matten'])]
            if not o: break
            if not s.stap(o[r.randrange(len(o))],r.random()<.6): break
        s.stil(); s.zeg('ingesloten na',n,'stappen op',s.plek(),'staart',len(s.staart)); s.shot('klem')
        for d,k in KANT.items():
            a=s.plek(); s.e.press(k,hold=14,after=20)
            if s.plek()!=a: s.fout('kon toch weg'); 
        s.klopt('na duwen'); s.spreek(s.staart[0][0]); s.shot('loslaten'); s.door(3); s.e.run(150); s.staart=[]; s.klopt('na loslaten'); s.shot('losgelaten')
        if s.plek()!=tuple(Z['start'][1]): s.fout('reset',s.l.plek())
        m=s.l.mem(); thuis={(m.s16[OBJ+i*36+0x10]-7,m.s16[OBJ+i*36+0x12]-7) for i in range(16) if m.u8[OBJ+i*36]&1}
        if not {d for d in DA[2:6] if abs(d[1]-s.plek()[1])<=6}<=thuis: s.fout('dansers niet thuis',thuis)
        s.zeg('losgelaten, terug op',s.plek())
    def bord(s):
        s.begin(2); s.loop((DA[0][0],DA[0][1]+1)); s.danser(0); 
        for c in ((2,29),(3,29),(4,29),(5,29),(6,29),(7,29)): 
            p=s.plek()
            while s.plek()!=c and s.f<5:
                a=s.plek(); n=(a[0]+(c[0]>a[0])-(c[0]<a[0]),a[1]) if a[0]!=c[0] else (a[0],a[1]+(c[1]>a[1])-(c[1]<a[1])); 
                if not s.stap(n): return
        s.stap((8,29)); s.stap((8,30)); s.spreek(tuple(Z['bellen'][0])); s.shot('bord'); s.door(4); s.e.run(150); s.staart=[]; s.klopt('na bord'); s.zeg('bord: terug op',s.plek()); s.plek()==tuple(Z['start'][0]) or s.fout('bord',s.plek())
    def menu(s):
        """startmenu, tas openen en sluiten, midden in een zaal met staart; daarna doorlopen"""
        s.begin(2); s.gehad=set(); pad=[tuple(p) for p in Z['pad'][0]]; h=len(pad)-7
        for i,(x,y,n) in enumerate(pad[:h]):
            if n>=0: s.danser(n)
            elif (x,y)!=s.plek(): s.stap((x,y),True)
        s.stil(); s.e.press('START',after=60); s.shot('menu'); s.klopt('in menu'); s.e.press('A',after=140); s.shot('menu_a'); s.e.press('B',after=140); s.e.press('B',after=80); s.shot('menu_terug'); s.klopt('na menu'); s.zeg('menu dicht, staart',s.rij())
        for x,y,n in pad[h:h+3]:
            if (x,y)!=s.plek(): s.stap((x,y),True)
        s.stil()
    def save(s):
        """opslaan midden in zaal 1 met twee man in de rij, reset, Continue: de stoet staat er nog en loopt verder"""
        p=s.m+'/save.sav'; open(p,'wb').write(b'\xff'*131072); s.l.e=s.e=Emu(s.m+'/test.gba',sav=p); load(s.e,s.m+'/intro.bin'); s.e.run(30)
        s.begin(2); s.gehad=set(); pad=[tuple(p) for p in Z['pad'][0]]; h=len(pad)-7
        for x,y,n in pad[:h]:
            if n>=0: s.danser(n)
            elif (x,y)!=s.plek(): s.stap((x,y),True)
        s.stil(); voor=s.rij(); w=s.plek(); s.e.press('START',after=60); [s.e.press('RIGHT',after=20) for _ in range(3)]; s.shot('save0'); s.e.press('A',after=90)
        for i in range(6): s.e.press('A',after=90)
        s.shot('save1'); s.e.press('B',after=60); s.e.core.reset(); s.e.run(400)
        for i in range(60):
            s.e.press('A' if i%3 else 'START',after=40)
            if s.l.veld() and s.l.plek()[0]==GYM_: break
        s.e.run(200); s.shot('save2'); s.zeg('na Continue op',s.l.plek(),'staart',s.rij())
        if s.plek()!=w or s.rij()!=voor: s.fout('save',w,voor); return
        for x,y,n in pad[h:h+3]:
            if (x,y)!=s.plek(): s.stap((x,y),True)
        s.stil()
    def verlies(s):
        """Caterpie lv 2: Zeca was al verslagen en sluit meteen aan; Luana wint. Daarna is de zaal weer nieuw en hoeft Zeca niet nog eens"""
        s.l.stap('s3'); s.e.run(100); s.staart=[]; s.gehad={0}
        if s.plek()!=(7,11): s.fout('begin',s.l.plek()); return
        def loop(i):
            x,y=DA[i]; b=s.kaart(); M=[(x+a,y+c) for a,c in KANT if not b(x+a,y+c) and (x+a,y+c) not in DA]; import collections
            a=s.plek(); van={a:None}; q=[a]; bez={tuple(k[0]) for k in s.staart}|set(DA)
            for c in q:
                for d in KANT:
                    n=(c[0]+d[0],c[1]+d[1])
                    if n not in van and n not in bez and not b(*n) and n not in map(tuple,Z['matten']): van[n]=c; q.append(n)
            z=next(c for c in q if c in M); w=[]
            while z!=a: w.append(z); z=van[z]
            [s.stap(c) for c in w[::-1]]; s.stil()
        n=s.gevechten; loop(4); s.danser(4); s.gevechten==n or s.fout('Zeca vocht nog eens')
        loop(5); s.spreek(DA[5]); 
        for _ in range(12):
            if not s.l.veld(): break
            s.e.press('A',after=16)
        s.vecht(True); 
        for _ in range(60):
            if s.l.veld() and s.l.plek()[0]!=GYM_: break
            s.e.press('A',after=30)
        s.door(14); s.e.run(200); s.shot('verloren'); s.zeg('na verlies op',s.l.plek())
        if s.l.plek()[0]==GYM_: s.fout('geen white-out')
        s.l.stap('s4'); s.e.run(100); s.staart=[]; s.gehad={0}; s.plek()==(7,11) or s.fout('niet terug in de zaal',s.l.plek()); s.klopt('zaal opnieuw'); s.tegels('zaal opnieuw'); s.shot('opnieuw'); n=s.gevechten; loop(4); s.danser(4); s.gevechten==n or s.fout('Zeca vocht nog eens'); s.zeg('opnieuw: staart',s.rij())
    def deur(s):
        s.begin(2); s.loop((DA[0][0],DA[0][1]+1)); s.danser(0); w=[(DA[0][0],29),(DA[0][0]+1,29)]+[(x,29) for x in range(DA[0][0]+2,8)]+[(7,30),(7,31)]
        for c in w: s.stap(c) if c!=s.plek() else None
        s.stil(); s.e.press('DOWN',hold=20,after=200); s.zeg('buiten:',s.l.plek()); s.shot('buiten')
        if s.l.plek()[0]!='Strandstad': s.fout('niet buiten')
        s.e.press('DOWN',hold=16,after=40); s.e.press('UP',hold=34,after=220); s.zeg('weer binnen:',s.l.plek()); s.shot('binnen'); s.staart=[]; s.klopt('weer binnen'); s.l.plek()==(GYM_,tuple(Z['matten'][0])) or s.fout('niet binnen')
if __name__=='__main__':
    t=Test(A[0])
    for d in A[1:]: t.zeg('==',d); getattr(t,d)()
    print('stappen',t.n,'gevechten',t.gevechten,'FOUTEN',t.f)
    if FILM: t.ff.stdin.close(); t.ff.wait()
