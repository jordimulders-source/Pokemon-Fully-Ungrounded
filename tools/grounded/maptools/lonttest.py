"""Speelt De Lont (gym 3) uit in de emulator volgens de oplosser en test de randgevallen.
python3.11 lonttest.py <map met test.gba en intro.bin> oplossing|rand|stad|uitleg|verlies [uit.mp4]
Debugscripts in de test-ROM (testrom.py): 1 = warp naar de mat, 2 = voor de deur in de stad, 3 = zaal 3 met zaal 1 en 2 gehaald."""
import sys,json,subprocess
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
KANT={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}; Z=json.load(open(R+'docs/concept/kaarten/gyms/zalen/lont/data/zaal.json')); l=Loper(A[1],'lont'); e=l.e; fout=0; NM=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout; stat=lambda n:int(re.search(r'(\w+) \w '+n+r'\n',NM).group(1),16); LOCK=stat('sLockFieldControls'); L_=stat('sLont'); beeld=0
if len(A)>3:                                                   # opname: elk tweede beeldje naar ffmpeg
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','27','-preset','slow',A[3]],stdin=subprocess.PIPE); _r=e.run; tel=[0]
    def run(n):
        for _ in range(n):
            _r(1); tel[0]+=1
            if tel[0]%2==0: ff.stdin.write(e.img.to_pil().convert('RGB').tobytes())
def shot(n): e.shot(f'{A[1]}/lont_{n}.png')
def vast(): return l.mem().u8[LOCK]
def draagt(): return l.mem().u8[L_]
def lengte(): return l.mem().u8[L_+3]
def ok(t,c):
    global fout; fout+=not c; print(('ok   ' if c else 'FOUT '),t,l.plek()[1],flush=True)
    if not c: shot('fout%d'%fout)
def wacht(lim=3000):
    for i in range(lim):
        if not vast(): return i
        e.run(1)
    return lim
won=0
def vecht(uit=False):
    """er staat een trainer in de weg: tekst weg, echt vechten (Mewtwo, eerste move) en terug op de kaart. uit = verliezen verwacht"""
    global won; n0=l.plek(); sp=[lengte(),draagt()]
    for i in range(400):
        a_(1,30)
        if not l.veld(): break
    else: return ok('gevecht begint',False)
    if len(A)<=3: e.run(300); shot(f'gevecht{won+1}')
    for i in range(500):
        a_(1,24)
        if l.veld() and not vast(): e.run(30)
        if l.veld() and not vast(): break
    won+=1; e.run(20)
    if not uit: ok(f'gevecht {won} klaar, zelfde plek, spoor {sp} -> {[lengte(),draagt()]}',l.plek()==n0 and lengte()-sp[0] in (0,1) and sp[1]==draagt())      # de cel waar je staat telt pas mee als het script klaar is; shot(f'na_gevecht{won}')
def ga(pad,ren=True):
    """tegel voor tegel, met B ingedrukt"""
    for a,b in zip(pad,pad[1:]):
        a,b=tuple(a),tuple(b); r=KANT[b[0]-a[0],b[1]-a[1]]
        for i in range(60):
            e.core.set_keys(KEYS[r],*([KEYS['B']] if ren else [])); e.run(1)
            if l.plek()[1]==b: break
        if l.plek()[1]!=b: e.core.set_keys(); ok(f'stap {a}->{b}',False); return False
        e.run(6 if ren else 12)
        if vast() and any((m[1]+(m[0]=='expert_f'),m[2]+(m[0]!='expert_f'))==b for m in Z['mensen'][1:]): e.core.set_keys(); vecht()
    e.core.set_keys(); e.run(12); return True
def naar(b):
    """kortste weg over de kaart zoals hij nu in het geheugen staat"""
    van={l.plek()[1]:None}; q=list(van); W=Z['W']
    G_=l.mem(); base=G_.u32[sym('gBackupMapLayout')+8]; ww=G_.u32[sym('gBackupMapLayout')]; vrij=lambda x,y:not G_.u16[base+2*((y+7)*ww+x+7)]>>10&3 and (x,y) not in {(m[1],m[2]) for m in Z['mensen']}
    for c in q:
        if c==b: break
        for dx,dy in KANT:
            n=(c[0]+dx,c[1]+dy)
            if n not in van and 0<=n[0]<W and 0<=n[1]<Z['H'] and vrij(*n): van[n]=c; q.append(n)
    if b not in van: return False
    u=[]
    while b: u.append(b); b=van[b]
    return ga(u[::-1])
def a_(n=1,na=24):
    for _ in range(n): e.press('A',after=na)
def omhoog(): e.press('UP',hold=8,after=14)
def dicht():
    """tekst wegdrukken tot de speler weer kan lopen"""
    for _ in range(12):
        if not vast(): return
        a_(1,40)
def vat(): omhoog(); a_(1,30); dicht()
def lontpad(w): vat(); r=draagt() and ga(w); return r
def vlammen(t):
    """staan de vlammen van de drie ovens op hun plek ten opzichte van de speler?"""
    m=l.mem(); cb=stat('SpriteCB_Vlam'); g=sym('gSprites'); X,Y=l.plek()[1]; ox,oy=m.s16[sym('gSpriteCoordOffsetX')],m.s16[sym('gSpriteCoordOffsetY')]; S={(m.s16[g+i*68+32]+ox,m.s16[g+i*68+34]+oy) for i in range(64) if m.u32[g+i*68+28]&~1==cb&~1 and m.u8[g+i*68+62]&1}
    ok('vlammen op hun plek: '+t,all((112+(z['mond'][0]-X)*16+8,72+(z['mond'][1]-Y)*16-1) in S for z in Z['zalen']))
if A[2]=='oplossing':
    l.stap('s1'); e.run(120)
    if len(A)>3: e.run=run; e.run(30)
    k=0
    for soort,p in Z['pad']:
        if soort=='loop':
            if not ga(p): break
        else:
            r=lontpad(p); k+=1; ok(f'lont {k} gelegd, lengte {lengte()} van {len(p)}',r and lengte()==len(p)); shot(f'{k:02d}a')
            if not r: break
            omhoog(); a_(1,10); e.run(80); shot(f'{k:02d}b'); n=wacht(); e.run(20); shot(f'{k:02d}c'); print('     vlam klaar na',n+90,'beeldjes')
    ok('drie gevechten gehad',won==3); ok('bij het podium',l.plek()[1]==(Z['leader'][0],Z['leader'][1]+1)); shot('eind'); e.run(60)
    if len(A)>3: ff.stdin.close(); ff.wait(); e.run=_r
    ux,uy=Z['lift_uit']; naar((ux,uy+1)); omhoog(); a_(1,200); ok('lift naar de ingang',l.plek()[1]==(Z['lift_in'][0],Z['lift_in'][1]+1)); shot('lift'); vlammen('na de lift')
    omhoog(); a_(1,200); ok('lift weer omhoog',l.plek()[1]==(ux,uy+1))
if A[2]=='verlies':                                             # script 5: zwakke Pokémon; na verlies is de zaal vers, na winst blijft de trainer verslagen
    l.stap('s5'); e.run(120); z=Z['zalen'][0]; S=tuple(z['S']); naar(S); vat(); x,y=Z['mensen'][1][1],Z['mensen'][1][2]+1; van=(S[0]+1,S[1]); rij=[S]
    while rij[-1]!=(x-1,y): p=rij[-1]; rij.append((p[0]+1,p[1]))
    ga(rij); e.core.set_keys(KEYS['RIGHT']); e.run(20); e.core.set_keys(); e.run(30); ok('trainer ziet je midden in het spoor',vast()); vecht(True); ok('verloren: kaart uit of zaal vers',not draagt() or l.plek()[0]!='Woestijndorp_Gym'); print('na verlies op',l.plek()); shot('verlies')
if A[2]=='uitleg':                                              # A op touw, korf en brug (zaal 1), hek (zaal 3): komt er tekst en kun je daarna weer lopen?
    def lees(n,plek,r):
        ok(n+': plek bereikt',naar(plek)); e.press(r,hold=6,after=16); a_(1,150); ok(n+': tekst',vast()); shot(n+'1'); a_(1,150); shot(n+'2'); dicht(); ok(n+': weer vrij',not vast())
    l.stap('s1'); e.run(120); lees('touw',(7,40),'LEFT'); lees('korf',(4,42),'UP'); lees('brug',(16,42),'UP'); l.stap('s3'); e.run(120); lees('hek',(7,20),'LEFT')
if A[2]=='rand':
    z=Z['zalen'][2]; S,E_=tuple(z['S']),tuple(z['E']); P_=[p for t,p in Z['pad'] if t=='kruit']; deur=tuple(z['deur'])
    l.stap('s3'); e.run(120); shot('r0'); ok('drie zalen: start bij oven 3',l.plek()[1]==(9,22)); omhoog(); a_(1,40); ok('vuurmond geeft tekst',bool(vast())); shot('mond'); dicht(); ok('vuurmond zonder kruit: alleen tekst',not vast())
    naar(S); vat(); ok('kruit gepakt',draagt()); omhoog(); a_(1,30); ok('kruit teruggezet',not draagt() and not vast()); vat(); ok('tweede keer pakken zonder tekst',draagt())
    x,y=S; heen=[S,(x-1,y),(x-1,y-1)]; ga(heen); ok('drie tegels',lengte()==3); ga(heen[::-1]); ok('teruglopen veegt op',lengte()==1)
    # lus: linkerblok van zaal 3 kan niet (hek/brug), dus rond het bovenste middenblok
    r=lambda *c:[(z and (c_[0]+2,c_[1]+z['o'])) for c_ in c]
    def lijn(*hk):
        u=[hk[0]]
        for a,b in zip(hk,hk[1:]):
            while u[-1]!=b: p=u[-1]; u.append((p[0]+(b[0]>p[0])-(b[0]<p[0]),p[1]+(b[1]>p[1])-(b[1]<p[1])))
        return u
    q=lijn(*r((6,8),(5,8),(5,4),(5,0),(9,0),(9,4),(5,4),(5,3))); ga(q); ok(f'kruising: lus vervallen, lengte {lengte()}',lengte()==7); shot('kruis')
    e.press('START',after=60); shot('menu'); e.press('B',after=60); ok('menu open en dicht: spoor ligt er nog',lengte()==7); shot('kruis2')
    e.press('START',after=60); e.press('DOWN',after=20); e.press('A',after=200); shot('scherm'); 
    for _ in range(4): e.press('B',after=80)
    wacht(200); shot('kruis3'); vlammen('na een heel scherm'); ok('heel scherm open en terug: spoor ligt er nog',lengte()==7 and draagt())
    ga(lijn(*r((5,3),(5,8),(6,8),(7,8)))); omhoog(); a_(1,10); n=wacht(); ok(f'kort spoor aangestoken ({n})',not draagt())
    # fout spoor: hetzelfde rondje als de eerste winst, maar met het verkeerde touw erbij; de emmer zet het terug
    f=lijn(*r((6,8),(5,8),(5,0),(9,0),(9,4),(9,8),(7,8))); naar(S); lontpad(f); shot('half'); omhoog(); a_(1,10); n=wacht(); e.run(20); shot('half2'); ok('rondje zonder alle korven: deur blijft dicht',not naar((deur[0],deur[1]-1)))
    # verkeerd touw: rond de rechterkant langs het paarse en groene touw; daarna is hek 3 dicht en kan de ronde niet meer
    f=lijn(*r((6,8),(5,8),(5,0),(14,0),(14,8),(7,8))); naar(S); r_=lontpad(f); omhoog(); a_(1,10); n=wacht(); e.run(20); shot('fout_spoor'); ok('fout spoor gelegd en verbrand',r_); links=(7,20); ok('hek is dicht: linkergang afgesloten',not naar(links))
    naar((z['emmer'][0],z['y1'])); omhoog(); a_(1,80); shot('emmer')
    for _ in range(6):
        if not vast(): break
        a_(1,60)
    wacht(300); e.run(30); shot('terug'); ok('na de emmer: gang weer open',naar(links)); naar(S); ok('zelfde rondje kan weer',lontpad(f)); omhoog(); a_(1,10); wacht()
    naar((z['emmer'][0],z['y1'])); omhoog(); a_(1,80)
    for _ in range(6):
        if not vast(): break
        a_(1,60)
    naar(S); vat(); ga([S,(9,22),(9,23)]); e.run(30); ok('zaal uit met kruit: tekst',bool(vast())); shot('kwijt'); dicht(); ok('zak kwijt',not draagt() and not vast())
    ok('terug naar zaal 2 en verder naar beneden',naar((9,26)) and naar((9,34))); shot('zaal2')
if A[2]=='stad':
    l.stap('s2'); e.run(120); p=l.plek(); print(p); e.press('UP',hold=16,after=240); ok('deur in',l.plek()[0]=='Woestijndorp_Gym'); shot('binnen'); vlammen('na de deur'); vat_=tuple(Z['zalen'][0]['S']); naar(vat_); vat(); ok('kruit',draagt()); ga([vat_,(vat_[0]+1,vat_[1]),(vat_[0]+1,vat_[1]+1)]); e.run(20); dicht(); ok('zak kwijt in de gang',not draagt()); naar(tuple(Z['mat'])); e.press('DOWN',hold=16,after=240); ok('deur uit',l.plek()==p); shot('buiten')
print('fouten',fout)
