"""Tegels, kaarten en kleuren van het pc-scherm (graphics/pokemon_storage/fu/) in de eigen stijl.
Draaien: python3 tools/grounded/pc_scherm.py   (daarna gewoon make)"""
import os,struct,sys
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../..')
sys.path.insert(0,R+'/docs/concept/interface/r1')
from PIL import Image,ImageDraw
import maak as r
r.code=lambda c,o=r.code:0xB4 if c=="'" else o(c)
G=R+'/graphics/pokemon_storage/fu/'
TEAL=(48,144,152);NAVY=(32,36,56);DARK=(8,8,24);CEL=(24,27,43);RAND=(72,80,112);WIT=(255,255,255);LABEL=(168,176,208)
light=lambda c,k:tuple(int(v+(255-v)*k) for v in c)
dark=lambda c,k:tuple(int(v*k) for v in c)
mix=lambda a,b,k:tuple(int(a[i]+(b[i]-a[i])*k) for i in range(3))
def jasc(n,p):
    p=(list(p)+[(0,0,0)]*16)[:16]
    open(G+n,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
class Set:
    """tegelset met ontdubbeling (ook gespiegeld); tegel 0 is leeg"""
    def __init__(s):s.t=[bytes(64)];s.ix={bytes(64):0}
    def kaart(s,im,pal):
        o=[]
        for y in range(0,im.height,8):
            for x in range(0,im.width,8):
                b=im.crop((x,y,x+8,y+8));gev=None
                for f in range(4):
                    c=b
                    if f&1:c=c.transpose(Image.FLIP_LEFT_RIGHT)
                    if f&2:c=c.transpose(Image.FLIP_TOP_BOTTOM)
                    if c.tobytes() in s.ix:gev=s.ix[c.tobytes()]|f<<10;break
                if gev is None:gev=len(s.t);s.t.append(b.tobytes());s.ix[b.tobytes()]=gev
                o.append(gev|pal<<12)
        return o
    def bewaar(s,n,pal,breed=16):
        h=-(-len(s.t)//breed);im=Image.new('P',(breed*8,h*8));im.putpalette([v for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c])
        for i,t in enumerate(s.t):im.paste(Image.frombytes('P',(8,8),t),(i%breed*8,i//breed*8))
        im.save(G+n,bits=4);return len(s.t)
# BG1 begint in het geheugen bij tegel 0x100
bg1=lambda l:[v+0x100 for v in l]
wb=lambda n,l:open(G+n,'wb').write(struct.pack('<%dH'%len(l),*l))
def nieuw(w,h,k=0):
    im=Image.new('P',(w,h),k);return im,ImageDraw.Draw(im)
def tekst(im,x,y,s,fg,sh,f='normal'):
    g,w=r.F[f]
    for c in s:
        k=r.code(c)
        for yy in range(16):
            for xx in range(w[k]):
                v={1:fg,2:sh}.get(g.getpixel((k%16*16+xx,k//16*16+yy)))
                if v and x+xx<im.width and y+yy<im.height:im.putpixel((x+xx,y+yy),v)
        x+=w[k]
def vak(d,x,y,w,h,vul,rand,c=2):
    x1,y1=x+w-1,y+h-1
    d.polygon([(x+c,y),(x1-c,y),(x1,y+c),(x1,y1-c),(x1-c,y1),(x+c,y1),(x,y1-c),(x,y+c)],fill=vul,outline=rand)
# ---- BG1: knoppen bovenin en de teamlade ----
# past naast het paneel (200 tegels) in 256 tegels
# 1 donker, 2 navy, 3 cel, 4 rand, 5 wit, 6 teal, 7 teal donker, 8 teal licht, 9 schaduw
P1=[(0,0,0),DARK,NAVY,CEL,RAND,WIT,TEAL,dark(TEAL,.85),light(TEAL,.4),dark(TEAL,.4)]
# knipperen / leeg vakje: dezelfde nummers, gedempt
P2=[(0,0,0),DARK,NAVY,mix(CEL,DARK,.5),mix(RAND,NAVY,.6),mix(WIT,TEAL,.55),mix(TEAL,DARK,.45),mix(TEAL,DARK,.5),mix(TEAL,DARK,.35),DARK]
S=Set()
def knop(b,t,x0=0,x1=None):
    im,d=nieuw(b,16,1);x1=x1 or b
    vak(d,x0+1,1,x1-x0-2,14,6,1);d.line([x0+3,2,x1-4,2],fill=8);d.rectangle([x0+2,10,x1-3,12],fill=7);d.line([x0+3,13,x1-4,13],fill=7)
    w=r.tw(t);tekst(im,x0+(x1-x0-w)//2,0,t,5,9);return im
party=knop(96,'Party',4,88);dicht=knop(72,'Close')
lade,d=nieuw(96,160,2)
d.line([0,0,0,159],fill=6);d.line([95,0,95,159],fill=6);d.line([1,0,1,159],fill=1);d.line([94,0,94,159],fill=1)
tekst(lade,8,2,'Party',5,1)
vak(d,8,48,32,32,3,6)
for i in range(5):vak(d,57,9+24*i,30,22,3,4)
b,_=nieuw(40,16,2);bd=ImageDraw.Draw(b);vak(bd,0,0,40,15,6,1);bd.line([2,1,37,1],fill=8);bd.rectangle([1,9,38,11],fill=7);bd.line([2,13,37,13],fill=7);tekst(b,(40-r.tw('Back'))//2,-1,'Back',5,9)
lade.paste(b,(52,137))
k=S.kaart(lade,1)
def stuk(k,b,x,y,w,h):return [k[(y+j)*b+x+i] for j in range(h) for i in range(w)]
vol=stuk(k,12,7,1,4,3);wb('slot_filled.bin',bg1(vol));wb('slot_empty.bin',bg1([(v&0xFFF)|2<<12 for v in vol]))
kp=S.kaart(party,1);wb('party_menu.bin',bg1(k+kp))
kd=S.kaart(dicht,1);wb('close.bin',bg1(kd+[(v&0xFFF)|2<<12 for v in kd]))
jasc('menu.pal',P1);jasc('menu_dim.pal',P2)
n=S.bewaar('menu.png',P1);assert n<=56,n;print('menutegels',n)
# ---- BG3: schuine banen ----
S=Set();im,_=nieuw(256,256,1)
for y in range(256):
    for x in range(256):
        if (x+y)%48>=24:im.putpixel((x,y),2)
wb('stripes.bin',S.kaart(im,3));P3=[NAVY,NAVY,(38,43,67)];print('banen',S.bewaar('stripes.png',P3))
# ---- BG2: de box; elke wallpaper is een kleur ----
KL=[('Forest',(56,144,88)),('City',(88,112,168)),('Desert',(208,152,72)),('Savanna',(152,152,48)),('Crag',(152,104,72)),('Volcano',(208,72,48)),
 ('Snow',(96,168,208)),('Cave',(112,88,144)),('Beach',(224,136,104)),('Seafloor',(48,80,176)),('River',(40,128,192)),('Sky',(112,136,216)),
 ('PolkaDot',(216,96,152)),('Pokecenter',(200,56,72)),('Machine',(112,120,136)),('Plain',(64,72,104))]
# 1 donker, 2 vlak, 3 baan, 4 cel, 5 celrand, 6 kleur, 7 kleur donker, 8 kleur licht
S=Set();im,d=nieuw(160,144,2)
for y in range(16,144):
    for x in range(160):
        if (x+y)%48<24:im.putpixel((x,y),3)
d.rectangle([0,0,159,15],fill=6);d.line([0,0,159,0],fill=8);d.rectangle([0,10,159,14],fill=7);d.line([0,15,159,15],fill=1)
for j in range(5):
    for i in range(6):vak(d,9+24*i,17+24*j,22,22,4,5)
wb('box.bin',S.kaart(im,1));print('boxtegels',S.bewaar('box.png',[(0,0,0),DARK,NAVY,(38,43,67),CEL,RAND,TEAL,dark(TEAL,.85),light(TEAL,.4)]))
g=lambda c:'RGB(%d, %d, %d)'%tuple(v>>3 for v in c)
o=['// Gemaakt door tools/grounded/pc_scherm.py: elke wallpaper is een kleur van dezelfde box','static const u16 sFuBoxPalettes[][2][16] =','{']
for n,c in KL:
    p=[(0,0,0),DARK,mix(NAVY,c,.16),mix(NAVY,c,.26),mix(CEL,c,.07),mix(RAND,c,.35),c,dark(c,.85),light(c,.4)]
    o.append('    [WALLPAPER_%s] = {{%s}},'%({'PolkaDot':'POLKADOT','Pokecenter':'POKECENTER'}.get(n,n.upper()),', '.join(g(x) for x in p)))
o+=['};','']
open(R+'/src/data/fu_box_palettes.h','w').write('\n'.join(o))
# ---- pijlen naast de boxnaam: 3 wit, 10 zwart ----
im,d=nieuw(8,32)
for q,rij in enumerate((range(0,6),range(5,-1,-1))):
    for a,x in enumerate(rij):
        d.line([x+1,q*16+8-a,x+1,q*16+7+a+1],fill=3)
im.putpalette([0,0,0]*3+[255,255,255]+[0,0,0]*12);im.save(G+'arrow.png',bits=4)
# ---- rand van de itemuitleg: de oude vorm in de kleuren van palet 15 (3 donker, 9 teal, 1 vlak) ----
im=Image.open(R+'/graphics/pokemon_storage/item_info_frame.png').copy()
im.putdata([{11:3,10:0,9:9,7:9}.get(v,1) for v in im.tobytes()]);im.save(G+'item_info_frame.png',bits=4)
