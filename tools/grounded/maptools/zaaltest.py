"""Speelt een gymzaal uit in de emulator, precies volgens het pad van de oplosser (zaal.json -> pad), en meldt elke afwijking.
python3.11 zaaltest.py <map met test.gba en intro.bin> <zaal> <debugscript> [uit.mp4]   (met mp4: neemt alles op; debugscript = warp naar de mat van de gym)"""
import sys,json
sys.argv,A=[sys.argv[0]],sys.argv
from looptest import *
KANT={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}
Z=json.load(open(R+f'docs/concept/kaarten/gyms/zalen/{A[2]}/data/zaal.json')); l=Loper(A[1],A[2]); l.stap('s'+A[3]); l.e.run(120); pad=[(tuple(a),m) for a,m in Z['pad']]; n0=l.plek()[0]; lad={tuple(a) for p in Z['ladders'] for a in p}; f=0; k=0; frames=0
print('begin',l.plek(),'pad',len(pad)); H={tuple(s['hendel']):s['n'] for s in Z['stoppen']}
if len(A)>4:                                                   # opname: elk tweede beeldje naar ffmpeg
    import subprocess; ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','30','-i','-','-vf','scale=720:480:flags=neighbor','-pix_fmt','yuv420p','-crf','20',A[4]],stdin=subprocess.PIPE); _r=l.e.run; tel=[0]
    def run(n):
        for _ in range(n):
            _r(1); tel[0]+=1
            if tel[0]%2==0: ff.stdin.write(l.e.img.to_pil().convert('RGB').tobytes())
    l.e.run=run
def shot(n): l.e.shot(f'{A[1]}/{A[2]}_{n}.png')
shot('00')
def wacht(t,lim):
    global frames
    for i in range(lim):
        if l.plek()[1]==t: return True
        l.e.run(1); frames+=1
    return False
for (a,m),(b,q) in zip(pad,pad[1:]):
    if m!=q:                                                    # hendel
        h=[c for c,n in H.items() if (m^q)>>n&1][0]; r=KANT[h[0]-a[0],h[1]-a[1]]; l.e.press(r,hold=10,after=20); k+=1; l.e.press('A',after=40); shot(f'{k:02d}a'); 
        zien=0
        for i in range(600):
            l.e.run(1); x=l.plek()[1][0]
            if abs(x-a[0])>=12 and not zien: zien=1; l.e.run(45); shot(f'{k:02d}b')
            if zien and l.plek()[1]==a: break
        print('stop',(m^q).bit_length()-1,'camera gezien',bool(zien),'frames',i); l.e.run(40); shot(f'{k:02d}c'); f+=not zien; continue
    if abs(a[0]-b[0])+abs(a[1]-b[1])!=1:                        # ladder: b is het andere eind
        g=[c for p in Z['ladders'] for c in p if [tuple(c),b] in [[tuple(p[0]),tuple(p[1])],[tuple(p[1]),tuple(p[0])]]][0]; r=KANT[g[0]-a[0],g[1]-a[1]]
    else: r=KANT[b[0]-a[0],b[1]-a[1]]
    for _ in range(3):
        l.e.core.set_keys(KEYS[r]); ok=wacht(b,40 if abs(a[0]-b[0])<2 else 200); l.e.core.set_keys(); l.e.run(12 if abs(a[0]-b[0])<2 else 60)
        if l.plek()[1]==b: break
    if l.plek()[1]!=b: print('AFWIJKING',a,'->',b,'maar op',l.plek()); shot('fout'); f+=1; break
shot('eind'); print('eind',l.plek(),'fouten',f)
if len(A)>4: ff.stdin.close(); ff.wait()
