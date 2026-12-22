"""Maakt alle graphics van de gevechtsinterface (richting B, donker): tekstvak, healthboxes, balken,
vette knopfonts, typesymbolen en typekleuren. Draaien vanuit de repo: python3.11 tools/grounded/gevechtsinterface.py"""
import re,struct,os
from PIL import Image,ImageDraw
G='graphics/battle_interface/';FO='graphics/fonts/'
W=(255,255,255);NV=(32,36,56);NL=(72,80,112);SD=(8,8,24);RD=(224,72,72);BL=(72,152,232);GR=(88,208,128)
def bew(im,naam,pal):
    p=[c for k in(pal+[(0,0,0)]*16)[:16] for c in k];im.putpalette(p);im.save(naam)
def light(c,k):return tuple(int(v+(255-v)*k) for v in c)
def dark(c,k):return tuple(int(v*k) for v in c)
def jasc(naam,pal):open(naam,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in pal))
# ---------- tekstvak: vlakke strook, cursor 1/2; pal 0 = pal 1 ----------
TB=[(0,0,0),W,(255,0,0),NL,(106,139,189),W,SD,(213,205,213),(65,74,123),(74,65,82),(131,139,139),(106,65,90),(172,106,98),(213,74,57),(156,74,98),NV]
t=Image.new('P',(128,128),0);d=ImageDraw.Draw(t)
def tegel(k,rijen):
    for y in range(8):
        for x in range(8):t.putpixel((k%16*8+x,k//16*8+y),rijen[y][x] if isinstance(rijen[y],(list,tuple)) else rijen[y])
PIJL=['........','........','........','........','.##.....','.###....','.####...','.#####..','.#####o.','.####oo.','.###oo..','.##oo...','.ooo....','........','........','........']
for k in(0,1):tegel(1+k,[[{'.':15,'#':1,'o':6}[c] for c in r] for r in PIJL[k*8:k*8+8]])
for k in range(3,8):tegel(k,[6,3]+[15]*6)
for k in range(8,0x21):tegel(k,[15]*8)
bew(t,G+'textbox.png',TB);jasc(G+'textbox_0.pal',TB);jasc(G+'textbox_1.pal',TB)
m=list(struct.unpack('<2048H',open(G+'textbox_map.bin','rb').read()))
for p in(14,34,54):
    for r in range(p,p+6):
        for c in range(32):m[r*32+c]=4 if r==p else 10
open(G+'textbox_map.bin','wb').write(struct.pack('<2048H',*m))
# vensterrand (ja/nee, level-up): 3x3 tegels
f=Image.new('P',(24,24),0);d=ImageDraw.Draw(f)
d.rectangle([2,1,21,22],fill=6);d.rectangle([1,2,22,21],fill=6);d.rectangle([3,2,20,21],fill=3);d.rectangle([2,3,21,20],fill=3);d.rectangle([4,3,19,20],fill=15);d.rectangle([3,4,20,19],fill=15)
bew(f,G+'fu_frame.png',TB)
# vensterteksten: 5 lijn 6 label 7 type 8 goed 9 slecht 10 donker 11/12 PP 13-15 tekst/vlak/schaduw
tx=[(0,0,0),(255,0,0),(131,0,0),(255,164,98),(131,82,49),NL,(168,176,208),W,(120,232,144),(248,136,112),SD,SD,W,W,NV,SD]
jasc(G+'text.pal',tx)
# ---------- healthboxes (pal = ball_status_bar.png) ----------
HB=[(0,0,0),W,NV,SD,NL,(16,20,40),(82,106,98),RD,(57,82,65),(255,230,0),(255,156,148),(104,180,248),(0,0,255),(0,255,0),(255,0,0),(106,148,255)]
T=6
def doos(vijand,h,lijn,hoogte):
    b=Image.new('P',(128,h),0)
    for y in range(T,T+hoogte):
        k=(y-T)*8//hoogte
        r=range(0,122-k) if vijand else range(18-k,128)
        for x in r:b.putpixel((x,y),lijn if y>=T+hoogte-2 else 2)
    return b
def opslaan(im,n):bew(im,G+n+'.png',HB)
opslaan(doos(1,32,7,20),'healthbox_singles_opponent');opslaan(doos(1,32,7,20),'healthbox_doubles_opponent')
opslaan(doos(0,32,11,22),'healthbox_doubles_player');opslaan(doos(0,64,5,32),'healthbox_singles_player');opslaan(doos(0,64,11,32),'healthbox_safari')
def balk(vul):
    i=Image.new('P',(72,8),0)
    for n in range(9):
        for y in range(8):
            for x in range(8):i.putpixel((n*8+x,y),vul(x<n,y))
    return i
opslaan(balk(lambda a,y:2 if y<4 else 0 if y>5 else 11 if a else 5),'expbar')
b=Image.open(G+'ball_status_bar.png');b=b.point([{5:4,6:4,7:2,8:2}.get(k,k) for k in range(256)]) if 7 in set(b.getdata()) else b
opslaan(b,'ball_status_bar')
BD=[(0,0,0),SD,W,(213,205,189),(131,131,139),(74,65,90),(82,106,90),(72,72,88),(246,148,115),(222,106,90),light(GR,.5),GR,(252,232,160),(248,200,56),(252,168,148),(232,72,64)]
def hp(l,c):return balk(lambda a,y:0 if y in(0,1,7) else 1 if y in(2,6) else 7 if not a else l if y==3 else c)
h=Image.new('P',(96,8),0);h.paste(hp(10,11),(24,0));bew(h,G+'hpbar.png',BD)
h=Image.new('P',(144,8),0);h.paste(hp(12,13),(0,0));h.paste(hp(14,15),(72,0));bew(h,G+'hpbar_anim.png',BD)
for n in('ball_display','ball_caught_indicator'):i=Image.open(G+n+'.png');bew(i,G+n+'.png',BD)
for n in('status','status2','status3','status4'):   # letters wit, randen in de kleur van het vak
    i=Image.open(G+n+'.png')
    for y in range(i.height):
        for x in range(24):
            v=i.getpixel((x,y));yy=y%8
            if v in(2,3):i.putpixel((x,y),1 if 1<x<18 and 0<yy<7 and v==2 else 2)
    i.save(G+n+'.png')
# ---------- vette fonts ----------
src=open('src/fonts.c').read()
def br(f):return [int(x) for x in re.findall(r'\d+',re.search('gFont%sLatinGlyphWidths\\[\\] = \\{(.*?)\\}'%f,src,re.S).group(1))]
HAND={'m':('######.','##.#.##','##.#.##','##.#.##','##.#.##','##.#.##'),
 'w':('##.#.##','##.#.##','##.#.##','##.#.##','#######','.##.##.'),
 'M':('##...##','###.###','#######','##.#.##','##.#.##','##...##','##...##','##...##','##...##'),
 'N':('##...##','###..##','###..##','####.##','##.#.##','##.####','##..###','##..###','##...##'),
 'G':('.####.','##..##','##....','##....','##.###','##..##','##..##','##..##','.####.'),
 'X':('##..##','##..##','.####.','.####.','..##..','.####.','.####.','##..##','##..##'),
 'Y':('##..##','##..##','##..##','.####.','.####.','..##..','..##..','..##..','..##..'),
 'K':('##..##','##..##','##.##.','####..','###...','####..','##.##.','##..##','##..##'),
 'W':('##...##','##...##','##...##','##...##','##.#.##','##.#.##','#######','###.###','##...##')}
codes={}
for ch in HAND:codes[(0xBB+ord(ch)-65) if ch.isupper() else 0xD5+ord(ch)-97]=ch
uit='// Gemaakt door tools/grounded/gevechtsinterface.py\n'
for f,n in(('Normal','fu_bold'),('Narrow','fu_bold_narrow')):
    g=Image.open(FO+'latin_%s.png'%f.lower());w=br(f);o=Image.new('P',g.size,3);nw=list(w)
    aantal=g.width//16*(g.height//16)
    for k in range(min(aantal,len(w))):
        X,Y=k%16*16,k//16*16;px={(x,y) for x in range(min(w[k],15)) for y in range(16) if g.getpixel((X+x,Y+y))==1}
        if k in codes:
            r=HAND[codes[k]];y0=min(y for _,y in px);y1=max(y for _,y in px);r=list(r)
            assert y1-y0+1==len(r),(codes[k],f,y0,y1)
            px={(x,y0+y) for y,l in enumerate(r) for x,c in enumerate(l) if c=='#'};nw[k]=len(r[0])+1
        else:px|={(x+1,y) for x,y in px};nw[k]=min(16,w[k]+1)
        for y in range(16):
            for x in range(nw[k]):
                v=1 if (x,y) in px else 2 if {(x-1,y),(x,y-1),(x-1,y-1)}&px else 0
                o.putpixel((X+x,Y+y),v)
    pal=g.getpalette();o.putpalette(pal);o.save(FO+'latin_%s.png'%n,bits=8 if g.info.get('bits')==8 else 2)
    c='FuBold' if f=='Normal' else 'FuBoldNarrow'
    uit+='ALIGNED(4) const u16 gFont%sLatinGlyphs[] = INCGFX_U16("graphics/fonts/latin_%s.png", ".latfont");\nALIGNED(4) const u8 gFont%sLatinGlyphWidths[] = {\n'%(c,n,c)
    uit+=''.join('    '+', '.join('%2d'%v for v in nw[i:i+16])+',\n' for i in range(0,len(nw),16))+'};\n'
open('src/data/fu_fonts.h','w').write(uit)
# ---------- typesymbolen en -kleuren ----------
COS=['......#.','..###..#','.#####.#','.####.#.','####.##.','.#.###..','#.###...','.#......'] # ringplaneet
c=Image.open(G+'normal_indicator.png').convert('RGB');n=c.copy()
for y in range(16):
    for x in range(8):n.putpixel((x,y),(255,0,255) if y<8 else W if COS[y-8][x]=='#' else (24,34,82))
n.convert('P',palette=Image.Palette.ADAPTIVE,colors=16).save(G+'cosmic_indicator.png')
KL=dict(normal=(152,152,112),fighting=(192,56,48),flying=(136,120,208),poison=(152,64,152),ground=(184,144,80),rock=(152,128,56),
 bug=(144,168,40),ghost=(104,80,144),steel=(128,136,168),fire=(232,104,40),water=(72,120,216),grass=(80,160,64),electric=(208,160,24),
 psychic=(232,72,120),ice=(80,160,176),dragon=(96,56,216),dark=(104,88,80),fairy=(224,128,168),stellar=(72,144,152),cosmic=(56,64,144))
types='normal fighting flying poison ground rock bug ghost steel fire water grass electric psychic ice dragon dark fairy stellar cosmic'.split()
s='// Gemaakt door tools/grounded/gevechtsinterface.py\nstatic const u8 sTypeSymbols[NUMBER_OF_MON_TYPES][8] =\n{\n';k='static const u8 sTypeColors[NUMBER_OF_MON_TYPES][3] =\n{\n'
for ty in types:
    i=Image.open(G+ty+'_indicator.png').convert('RGB');r=[]
    for y in range(8):r.append(sum(1<<x for x in range(8) if min(i.getpixel((x,8+y)))>225))
    s+='    [TYPE_%s] = {%s},\n'%(ty.upper(),', '.join('0x%02X'%v for v in r))
    q=KL[ty]
    k+='    [TYPE_%s] = {%d, %d, %d},\n'%((ty.upper(),)+q)
open('src/data/fu_battle_ui_types.h','w').write(s+'};\n\n'+k+'};\n')
