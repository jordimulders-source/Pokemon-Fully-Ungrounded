"""Speelt De Zandloper uit in de emulator, met gevechten, en meldt elke afwijking. Eerst de test-ROM: python3.11 zaaltest.py rom <uitmap>
python3.11 zaaltest.py <uitmap> oplossing [uit.mp4]   het pad van de oplosser (zaal.json -> pad); na elke stop en elk gevecht: ligt al het zand goed, staat elke trainer nog op zijn plek
python3.11 zaaltest.py <uitmap> verlies                verliezen midden in zaal 3, terug naar binnen, met de lift bij de ingang naar zaal 3, daar de zandlift, en dan nog eens tegen dezelfde trainer
python3.11 zaaltest.py <uitmap> ladders <uit.png>      beelden bij elke ladder: eronder, erop stappen, na de warp, eraf"""
import sys,os,json,subprocess
A=sys.argv; sys.argv=A[:1]; HIER=os.path.dirname(os.path.abspath(__file__)); R0=os.path.normpath(HIER+'/../../..')+'/'
Z=json.load(open(R0+'docs/concept/kaarten/gyms/zalen/zandloper/data/zaal.json')); G_='MAP_ZOUTVLAKTE_GYM'; mx,my=Z['mat']; T=Z['trainers']; NR={i:s['n'] for i,s in enumerate(Z['stoppen'])}
MEW='setflag FLAG_SYS_POKEMON_GET; givemon SPECIES_MEWTWO, 100, move1=MOVE_DARK_PULSE, move2=MOVE_PSYCHIC, move3=MOVE_THUNDERBOLT, move4=MOVE_ICE_BEAM; '
if A[1]=='rom':
    los=lambda z:''.join(f'setflag FLAG_ZANDLOPER_STOP{i+1}; ' for i,s in enumerate(Z['stoppen']) if s['zaal']<z and s['n'] in {n for a,m in Z['pad'][-1:] for n in range(32) if m>>n&1}); w=lambda x,y:f'warp {G_}, {x}, {y}; waitstate'; lad=Z['ladders']
    zwak='setflag FLAG_SYS_POKEMON_GET; givemon SPECIES_MAGIKARP, 2; '+los(2)+''.join(f'settrainerflag TRAINER_SIELO_{t["naam"].upper()}; ' for t in T[:2])
    sys.exit(subprocess.run([sys.executable,HIER+'/testrom.py',A[2],MEW+w(mx,my),zwak+w(*Z['start'][2]),w(mx,my)]+[w(lad[i][0][0],lad[i][0][1]+1) for i in range(len(lad))]).returncode)
from looptest import *
KANT={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}; KIJK={v:k for k,v in KANT.items()}; M,WAT=A[1:3]; l=Loper(M,'zandloper'); e=l.e; f=0; k=0; H={tuple(s['hendel']):s['n'] for s in Z['stoppen']}
nm={q.split()[2]:int(q.split()[0],16) for q in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines() if len(q.split())==3}
def fout(*t): global f; f+=1; print('FOUT',*t,flush=True); e.shot(f'{M}/fout{f}.png')
def shot(n): e.shot(f'{M}/zandloper_{n}.png')
def film(uit):
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=720:480:flags=neighbor','-pix_fmt','yuv420p','-crf','20',uit],stdin=subprocess.PIPE); _r=e.run; tel=[0]
    def run(n):
        for _ in range(n):
            _r(1); tel[0]+=1
            if tel[0]%2==0: ff.stdin.write(e.img.to_pil().convert('RGB').tobytes())
    e.run=run; return ff
def zand(m,wanneer):
    """vergelijkt elke wisselende cel in het geheugen van de game met de stand die hoort bij stoppen m (tegel én dicht/open)"""
    q=l.mem(); b=nm['gBackupMapLayout']; w,p=q.s32[b],q.u32[b+8]; mis=[]
    for n,cs in Z['wissels'].items():
        for x,y,st in cs:
            v=q.u16[p+2*((y+7)*w+x+7)]; t,d=st[2 if m>>int(n)&1 else 0]
            if v&0x3FF!=t or bool(v>>10&3)!=bool(d): mis.append((x,y,v&0x3FF,t))
    vl=[bool(flag(f'FLAG_ZANDLOPER_STOP{i+1}'))==bool(m>>NR[i]&1) for i in NR]; print(f'  zand {wanneer}: {len(mis)} cellen fout van {sum(map(len,Z["wissels"].values()))}, vlaggen {"goed" if all(vl) else "FOUT"}',flush=True)
    if mis or not all(vl): fout('zand',wanneer,mis[:4],vl)
FL={r.split()[1]:r.split()[2:] for r in open(R+'include/constants/flags.h') if r.startswith('#define FLAG_ZANDLOPER')}
def flag(n):                                                   # zoals GetFlagPointer in src/event_data.c
    if n not in WAARDE: raise KeyError(n)
    a=WAARDE[n]; return l.mem().u8[l.mem().u32[SB]+VLAGPLEK[0]+(a-VLAGPLEK[1])//8]>>(a%8)&1
def reken():
    src='#include "global.h"\n#include "constants/flags.h"\n'+''.join(f'int w_{n} = {n};\n' for n in FL)+'int plek = offsetof(struct SaveBlock1, groundedFlags);\nint begin = GROUNDED_FLAGS_START;\n'
    o=subprocess.run('arm-none-eabi-gcc -x c -S -o - -iquote include -iquote build/assets -DMODERN=1 -DTESTING=0 -DBATTLE_SIM=0 -DLOOP_ROM=0 -DEMERALD -mthumb -mcpu=arm7tdmi -mabi=apcs-gnu -std=gnu17 -O0 -w -',shell=True,cwd=R,input=src,capture_output=True,text=True)
    v=dict(re.findall(r'^(\w+):\s*\n\s*\.(?:word|space)\s+(\d+)',o.stdout,re.M)); assert 'plek' in v,o.stderr[-800:]; return (int(v['plek']),int(v['begin'])),{n:int(v['w_'+n]) for n in FL}
VLAGPLEK,WAARDE=reken()
def slot(): return l.mem().u8[nm['sLockFieldControls']]
def gevecht(naam):
    """wacht tot het gevecht er is, vecht met de eerste move en drukt de rest weg; geeft de uitslag (1 gewonnen, 2 verloren)"""
    q=l.mem(); q.u8[nm['gBattleOutcome']]=0; n=0
    for _ in range(80):
        if not l.veld(): break
        e.press('A',after=25)
    else: return None
    kies={v&~1 for v in [int(r.split()[0],16) for r in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines() if r.endswith(' HandleInputChooseAction')]}; eerst=1
    for _ in range(900):
        if l.veld() and not slot(): break
        if not l.veld() and q.u32[nm['gBattlerControllerFuncs']]&~1 in kies:
            if eerst: shot('gevecht_'+naam); eerst=0
            n+=1; e.press('A',after=25); e.press('A',after=40)
        else: e.press('B',after=20)
    e.run(60); return q.u8[nm['gBattleOutcome']],n
def trainers(wanneer):
    q=l.mem(); g=nm['gObjectEvents']; ob=[(q.s16[g+36*i+16]-7,q.s16[g+36*i+18]-7) for i in range(16) if q.u8[g+36*i]&1]; p=l.plek()[1]
    for t in T:
        if abs(t['x']-p[0])<=7 and abs(t['y']-p[1])<=5 and (t['x'],t['y']) not in ob: fout('trainer niet op zijn plek',t['naam'],wanneer,ob)
geweest=set(); GEZIEN={(t['x']+KIJK[t['kijk']][0],t['y']+KIJK[t['kijk']][1]):t['naam'] for t in T}
def wacht(t,lim):
    for i in range(lim):
        if l.plek()[1]==t: return True
        e.run(1)
    return False
def stap(a,b):
    ver=abs(a[0]-b[0])+abs(a[1]-b[1])!=1; r=KANT[b[0]-a[0],b[1]-a[1]] if not ver else [KANT[c[0]-a[0],c[1]-a[1]] for p in Z['ladders'] for c in p if [tuple(c),b] in [[tuple(p[0]),tuple(p[1])],[tuple(p[1]),tuple(p[0])]]][0]
    for _ in range(3):
        e.core.set_keys(KEYS[r]); wacht(b,200 if ver else 40); e.core.set_keys(); e.run(60 if ver else 12)
        if l.plek()[1]==b: return True
    fout('loopt niet',a,'->',b,'maar op',l.plek()); return False
def trek(a,m,q):
    global k
    h=[c for c,n in H.items() if (m^q)>>n&1][0]; e.press(KANT[h[0]-a[0],h[1]-a[1]],hold=10,after=20); k+=1; e.press('A',after=40); shot(f'{k:02d}a'); zien=0
    for i in range(600):
        e.run(1); x=l.plek()[1][0]
        if abs(x-a[0])>=12 and not zien: zien=1; e.run(45); shot(f'{k:02d}b')
        if zien and l.plek()[1]==a and not slot(): break
    e.run(20); shot(f'{k:02d}c'); print('stop',(m^q).bit_length()-1,'camera gezien',bool(zien),'beeldjes',i); zien or fout('camera'); zand(q,f'na stop {(m^q).bit_length()-1}')
def speel(pad):
    for (a,m),(b,q) in zip(pad,pad[1:]):
        if m!=q: trek(a,m,q); continue
        if not stap(a,b): return False
        if b in GEZIEN and b not in geweest:
            geweest.add(b); u=gevecht(GEZIEN[b]); print('gevecht',GEZIEN[b],'uitslag',u,'plek',l.plek()[1],flush=True); (u and u[0]==1 and l.plek()[1]==b) or fout('gevecht',GEZIEN[b],u,l.plek()); zand(q,'na het gevecht'); trainers('na het gevecht'); shot('na_'+GEZIEN[b])
    return True
pad=[(tuple(a),m) for a,m in Z['pad']]
if WAT=='oplossing':
    ff=None; l.stap('s1'); e.run(120)
    if len(A)>3: ff=film(A[3])
    print('begin',l.plek(),'pad',len(pad)); zand(0,'bij binnenkomst'); speel(pad); shot('eind')
    if ff: del e.run; ff.stdin.close(); ff.wait()
    l.plek()[1]==tuple(Z['leader']) or fout('niet op het podium',l.plek())
    # de lift omlaag, en bij de ingang meteen weer omhoog
    ux,uy=Z['lift_uit']; l.loop((ux-1,uy)); e.press('RIGHT',hold=6,after=20); e.press('A',after=300); ix,iy=Z['lift_in']; print('lift omlaag',l.plek()); l.plek()[1]==(ix+1,iy) or fout('lift omlaag')
    e.press('LEFT',hold=6,after=20); e.press('A',after=300); print('lift omhoog',l.plek()); l.plek()[1]==(ux-1,uy+1) or fout('lift omhoog')
elif WAT=='verlies':
    l.stap('s2'); e.run(120); m0=pad[-1][1]&sum(1<<s['n'] for s in Z['stoppen'] if s['zaal']<2); i0=[i for i,(a,m) in enumerate(pad) if a==tuple(Z['start'][2])][0]; print('begin',l.plek()); zand(m0,'bij binnenkomst'); c=[c for c,n in GEZIEN.items() if n==T[2]['naam']][0]; i1=[i for i,(a,m) in enumerate(pad) if a==c][0]; geweest|=set(GEZIEN)
    speel(pad[i0:i1+1]); m1=pad[i1][1]; u=gevecht(T[2]['naam']); print('gevecht verloren',u,l.plek()); (u and u[0]==2 and l.plek()[0]!='Zoutvlakte_Gym') or fout('niet verloren',u)
    for _ in range(12): e.press('B',after=30)
    shot('na_verlies'); l.stap('s3'); e.run(120); print('weer binnen',l.plek()); zand(m1,'na verlies, bij binnenkomst'); ix,iy=Z['lift_in']; l.loop((ix+1,iy)); e.press('LEFT',hold=6,after=20); e.press('A',after=300); print('lift bij de ingang',l.plek()); l.plek()[1]==tuple(Z['start'][2]) or fout('lift naar zaal 3'); shot('lift_zaal3')
    # met de zandlift alles in zaal 3 terug
    zl=[tuple(q['plek']) for q in Z['liften'] if q['zaal']==2][0]; lad=[p for p in Z['ladders'] if p[1][1]==Z['start'][2][1]-2][0]; a=l.plek()[1]; b=(lad[1][0],lad[1][1]+1); l.loop(b); stap(b,tuple(lad[0])); l.loop((zl[0]+1,zl[1])); e.press('LEFT',hold=6,after=20); e.press('A',after=60)
    for _ in range(6): e.press('A',after=60)
    e.run(200); print('zandlift',l.plek()); l.plek()[1]==tuple(Z['start'][2]) or fout('zandlift'); zand(m0,'na de zandlift'); shot('na_zandlift')
    speel(pad[i0:i1+1]); u=gevecht(T[2]['naam']); print('zelfde trainer nog eens',u); u or fout('trainer vecht niet meer')
elif WAT=='ladders':
    from PIL import Image,ImageDraw
    rij=[]; knip=lambda:e.img.to_pil().convert('RGB').crop((72,32,168,128))
    for i,(a,b) in enumerate(Z['ladders']):
        l.stap(f's{4+i}'); e.run(100); a,b=tuple(a),tuple(b)
        for nm_,(p,q) in (('boven',(a,b)),('beneden',(b,a))):
            bs=[('eronder',knip())]; v=(p[0],p[1]+1); l.plek()[1]==v or fout('ladder',i,l.plek())
            e.press('UP',hold=6,after=20); bs.append(('kijkt omhoog',knip())); e.core.set_keys(KEYS['UP']); e.run(10); bs.append(('stap erop',knip())); 
            for _ in range(200):
                e.run(1)
                if l.plek()[1]==q: break
            else: fout('ladder',i,nm_)
            e.core.set_keys(); e.run(80); bs.append(('na de warp',knip())); e.core.set_keys(KEYS['DOWN']); e.run(12); bs.append(('stap eraf',knip())); e.core.set_keys(); e.run(30); 
            for _ in range(3):
                if l.plek()[1]!=(q[0],q[1]+1): e.press('DOWN',hold=12,after=30)
            bs.append(('eraf',knip())); rij.append((f'ladder {i+1}, {nm_}',bs))
    im=Image.new('RGB',(6*200,len(rij)*212),(20,20,20)); d=ImageDraw.Draw(im)
    for r,(n,bs) in enumerate(rij):
        for c,(t,b) in enumerate(bs): im.paste(b.resize((192,192),0),(c*200+4,r*212+16)); d.text((c*200+6,r*212+2),(n+': ' if c==0 else '')+t,fill=(255,255,255))
    im.save(A[3])
print('eind',l.plek(),'fouten',f); sys.exit(f>0)
