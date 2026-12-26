"""Speelt gym 7 (Het Dakraam) uit volgens het pad van de oplosser en test daarna de randgevallen; meldt elke afwijking.
python3.11 dakraamtest.py <map met test.gba en intro.bin> pad [uit.mp4]  |  extra
Debugscript 1 = warp MAP_SMELTKROES_GYM naar de mat; debugscript 2 = warp MAP_SMELTKROES vlak onder de gymdeur."""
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
        for x,y,m in Z['wissels'][str(z)]: b[y,x]=m[k][0]|m[k][1]<<10|3<<12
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
        if l.plek()[1]==b: return True
    return False
def trek(a,h,b,w):
    """vanaf cel a aan het touw h; speler hoort op b uit te komen met luiken w"""
    l.e.press(KANT[h[0]-a[0],h[1]-a[1]],hold=6,after=20); assert l.plek()[1]==a; l.e.press('A',after=8); stil=0; v=None
    for i in range(700):
        l.e.run(1); q=(l.plek()[1],l.mem().u8[LOCK]); stil=stil+1 if q==v and not q[1] else 0; v=q
        if stil>12: break
    op(b,f'touw {h} in {i} beeldjes'); klopt(w,'  kaart')
import subprocess; LOCK=int([q for q in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n') if q.endswith(' sLockFieldControls')][0].split()[0],16)      # 1 zolang een script loopt
def pad_lopen(P,HE,vanaf=0,tot=None,foto=False):
    global fout
    n=0
    for i,(s,t) in enumerate(list(zip(P,P[1:]))[vanaf:tot],vanaf):
        a,b=tuple(s[0]),tuple(t[0])
        if s[1]!=t[1]: n+=1; trek(a,tuple(HE[i]),b,t[1]); foto and l.e.shot(f'{A[1]}/touw{n:02d}.png'); 
        elif not stap(a,b): print('AFWIJKING',a,'->',b,l.plek()); l.e.shot(f'{A[1]}/fout.png'); fout+=1; return False
    return True
P,HE=Z['pad'],Z['hendel']
if A[2]=='pad':
    if len(A)>3:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=480:320:flags=neighbor','-pix_fmt','yuv420p','-crf','25','-preset','slow',A[3]],stdin=subprocess.PIPE); _r=l.e.run; tel=[0]
        l.stap('s1'); l.e.run(60)
        def run(n):
            for _ in range(n):
                _r(1); tel[0]+=1
                if tel[0]%2==0: ff.stdin.write(l.e.img.to_pil().convert('RGB').tobytes())
        l.e.run=run
    else: l.stap('s1'); l.e.run(60)
    klopt([0,0,0],'binnenkomst'); l.e.shot(f'{A[1]}/begin.png'); pad_lopen(P,HE,foto=True); l.e.run(60); op(Z['leader'],'podium'); l.e.shot(f'{A[1]}/eind.png')
    if len(A)>3: ff.stdin.close(); ff.wait()
    else:                                                         # holle wortel naar de ingang, naar buiten, weer naar binnen, wortel terug
        eind=P[-1][1]; (ix,iy),(ux,uy)=Z['wortels']; l.loop((ux,uy+1)); l.e.press('UP',hold=6,after=20); l.e.press('A',after=200); op((ix,iy+1),'wortel naar de ingang'); klopt(eind,'  kaart na warp')
        l.e.press('UP',hold=6,after=20); l.e.press('A',after=200); op((ux,uy+1),'wortel terug naar het podium'); l.e.press('UP',hold=6,after=20); l.e.press('A',after=200)
        l.loop(tuple(Z['mat'])); l.e.press('DOWN',hold=20,after=200); print(l.plek()); fout+=l.plek()[0]!='Smeltkroes'; l.e.shot(f'{A[1]}/buiten.png'); l.e.press('UP',hold=30,after=240); print(l.plek()); fout+=l.plek()[0]!='Smeltkroes_Gym'; klopt(eind,'terug via de stadsdeur'); l.e.shot(f'{A[1]}/terug.png')
else:
    l.stap('s2'); l.e.run(60); l.e.shot(f'{A[1]}/stad.png'); l.e.press('UP',hold=30,after=240); print('door de stadsdeur',l.plek()); fout+=l.plek()[0]!='Smeltkroes_Gym'; op(Z['mat'],'mat')
    # tot halverwege zaal 3 spelen (net na de eerste rit op een blad), dan resetten
    k=[i for i,(s,t) in enumerate(zip(P,P[1:])) if s[1]!=t[1] and s[0]!=t[0]]; print('ritten op een blad bij stap',k,[ (P[i][0],P[i+1][0]) for i in k]); pad_lopen(P,HE,0,k[0])
    # het liftblad laten groeien en krimpen terwijl je ernaast staat; daarna gewoon verder
    q0=P[k[0]][1]; (px_,py_),lt=P[k[0]][0],tuple(HE[k[0]]); s_=1 if lt[0]>px_ else -1; ond=(lt[0],lt[1]+1); ander=[t for t in Z['touwen'] if t['zaal']==1 and t['plek'][1]==lt[1] and t['luik']==q0[1]][0]['plek']; w1=P[k[0]+1][1]
    stap((px_,py_),(px_,py_+1)); stap((px_,py_+1),ond); trek(ond,lt,ond,w1); on2=(ander[0],ander[1]+1); stap(ond,on2); trek(on2,tuple(ander),on2,q0); stap(on2,ond); stap(ond,(px_,py_+1)); stap((px_,py_+1),(px_,py_)); print('blad groeit en krimpt naast de speler')
    pad_lopen(P,HE,k[0],k[1]+1); w=P[k[1]+1][1]; op(P[k[1]+1][0],'na het tweede blad')
    # gewoon touw: al open
    z=2; T=[t for t in Z['touwen'] if t['zaal']==2]; b=[tuple(q['plek']) for q in Z['bellen'] if q['zaal']==2]
    def bel(c,z,w):
        x,y=c; n=l.plek()[0]; f0=l.fout
        for d in ((x-1,y),(x+1,y),(x,y+1),(x,y-1)):
            if l.weg(d) is not None: break
        l.loop(d); l.e.press(KANT[x-d[0],y-d[1]],hold=6,after=20); p0=l.plek()
        for i in range(12):
            l.e.press('A',after=50); i==5 and l.e.shot(f'{A[1]}/bel.png')
            if l.plek()!=p0: break
        l.e.run(200); op(Z['start'][z],f'bel zaal {z+1}'); klopt(w,'  kaart')
    i=k[1]+1
    # verder lopen tot de bel bij het podium via de rest van de oplossing, zonder laatste stappen
    j=max(q for q,s in enumerate(P) if s[0][1]>=Z['zalen'][2]+3); pad_lopen(P,HE,i,j)
    # Loper.weg kijkt naar de kaart op schijf: gebruik de kaart in het geheugen
    info('Smeltkroes_Gym'); 
    def ververs(): SH['Smeltkroes_Gym']=(SH['Smeltkroes_Gym'][0],kaart().astype('<u2'))
    ververs(); bel([c for c in b if c[1]<Z['zalen'][2]+6][0],2,[P[j][1][0],P[j][1][1],0]); ververs()
    # terug naar zaal 2, bel bij het einde van zaal 2, dan zaal 1 en naar buiten
    b2=[tuple(q['plek']) for q in Z['bellen'] if q['zaal']==1 and q['plek'][1]<Z['zalen'][1]+6][0]; l.loop((Z['start'][2][0],Z['zalen'][1]+3)); bel(b2,1,[P[j][1][0],0,0]); ververs()
    b1=[tuple(q['plek']) for q in Z['bellen'] if q['zaal']==0 and q['plek'][1]<Z['zalen'][0]+6][0]; l.loop((Z['start'][1][0],Z['zalen'][0]+3)); bel(b1,0,[0,0,0]); ververs()
    # opnieuw vanaf het begin: alles hoort weer te werken (zaal 1 en 2)
    i0=next(i for i,s in enumerate(P) if tuple(s[0])==tuple(Z['start'][0])); m=max(i for i,s in enumerate(P) if s[0][1]>=Z['zalen'][1]+3); pad_lopen(P,HE,i0,m); print('zalen 1 en 2 opnieuw gehaald'); op(P[m][0],'einde zaal 2')
    # kaart verlaten en terugkomen: debugwarp naar de stad en weer naar binnen
    w=P[m][1]; l.e.run(120); l.stap('s2'); l.e.run(60); print(l.plek()); fout+=l.plek()[0]!='Smeltkroes'; l.e.press('UP',hold=30,after=240); klopt(w,'kaart verlaten en terug')
print('FOUTEN',fout+l.fout)
