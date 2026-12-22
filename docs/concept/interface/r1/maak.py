"""Ontwerpen gevechtsinterface ronde 1 (schets op 240x160, echte fonts, echt gevecht als ondergrond)."""
import re,os
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=os.path.normpath(H+'/../../../..')
src=open(R+'/src/fonts.c').read()
def font(f):
    w=re.search('gFont%sLatinGlyphWidths\\[\\] = \\{(.*?)\\}'%f.capitalize(),src,re.S).group(1)
    return Image.open(R+'/graphics/fonts/latin_%s.png'%f),[int(x) for x in re.findall(r'\d+',w)]
F={f:font(f) for f in('normal','narrow','small')}
def code(c):
    if c.isupper():return 0xBB+ord(c)-65
    if c.islower() and c!='é':return 0xD5+ord(c)-97
    if c.isdigit():return 0xA1+int(c)
    return {' ':0,'é':0x1B,'!':0xAB,'?':0xAC,'.':0xAD,'-':0xAE,'♂':0xB5,'♀':0xB6,'/':0xBA}[c]
def tw(s,f='normal'):return sum(F[f][1][code(c)] for c in s)
def T(im,x,y,s,fg,sh=None,f='normal',r=False):
    g,w=F[f]
    if r:x-=tw(s,f)
    for c in s:
        k=code(c)
        for yy in range(16):
            for xx in range(w[k]):
                v=g.getpixel((k%16*16+xx,k//16*16+yy))
                col={1:fg,2:sh}.get(v)
                if c in'♀♂' and v==1:col=(232,104,120) if c=='♀' else (104,180,248)
                if col and 0<=x+xx<240 and 0<=y+yy<160:im.putpixel((x+xx,y+yy),col)
        x+=w[k]
def box(d,x0,y0,x1,y1,fill,line=None,c=1):
    """rechthoek met c px afgeschuinde hoeken"""
    p=[(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
    d.polygon(p,fill=fill,outline=line or fill)
def dark(c,k=.7):return tuple(int(v*k) for v in c)
def light(c,k=.35):return tuple(int(v+(255-v)*k) for v in c)
TY={'Dark':(104,88,80),'Normal':(152,152,112),'Bug':(152,176,40),'Fairy':(224,136,168)}
MV=[('Knock Off','Dark',20,65,100),('Fake Out','Normal',10,40,100),('U-turn','Bug',20,70,100),('Play Rough','Fairy',10,90,90)]
W=(255,255,255)
def bar(d,x,y,w,frac,line,col,h=3,bg=(72,72,88)):
    d.rectangle([x-1,y-1,x+w,y+h],fill=line);d.rectangle([x,y,x+w-1,y+h-1],fill=bg)
    n=int(w*frac)
    if n>0:
        d.rectangle([x,y,x+n-1,y+h-1],fill=col);d.line([x,y,x+n-1,y],fill=light(col,.5))
GR=(88,208,128);GE=(248,200,56);BL=(72,152,232)
base=lambda:Image.open(H+'/ondergrond.png').convert('RGB').copy()
# ---------- A: weefsel ----------
WV=[(176,48,56),(232,152,48),(40,136,136),(112,48,104)]
def weave(im,y,x0=0,x1=240,h=5):
    for x in range(x0,x1):
        for j in range(h):
            k=abs((x%16)-8);m=abs(j-h//2)
            c=(56,24,48) if j in(0,h-1) else (WV[1] if k+m*2<4 else WV[2] if k+m*2<6 else WV[0])
            im.putpixel((x,y+j),c)
def A_hp(im):
    d=ImageDraw.Draw(im);ink=(72,40,56);sh=(216,192,160);cr=(252,244,220);ln=(88,32,56)
    for x,y,w,h,n,l,fr in((8,14,106,27,'Princadee♀','31',.62),(130,72,106,37,'Coathief♀','32',1)):
        box(d,x+2,y+2,x+w+2,y+h+2,(96,112,96),c=3);box(d,x,y,x+w,y+h,cr,ln,3)
        for j in range(h-5):  # weefrand aan de zijkant
            d.line([x+2,y+3+j,x+5,y+3+j],fill=WV[(j//3)%4])
        T(im,x+10,y+1,n,ink,sh,'small');T(im,x+w-5,y+1,'Lv'+l,ink,sh,'small',True)
        bar(d,x+11,y+17,w-18,fr,ln,GR if fr>.5 else GE,4)
        if h>30:
            T(im,x+w-5,y+20,'91/91',ink,sh,'small',True);bar(d,x+11,y+33,w-18,.4,ln,BL,1)
def A_base(im):
    d=ImageDraw.Draw(im);d.rectangle([0,112,239,159],fill=(120,40,64));weave(im,112);return d
def A1():
    im=base();A_hp(im);d=A_base(im);T(im,8,120,'What will',W,(72,16,40));T(im,8,137,'Coathief do?',W,(72,16,40))
    for i,(n,c) in enumerate((('Battle',WV[0]),('Bag',WV[1]),('Pokémon',WV[2]),('Run',WV[3]))):
        x=104+i%2*67;y=120+i//2*19;s=i==0
        box(d,x,y,x+64,y+16,(252,244,220) ,(56,24,48) if not s else (255,224,96),2)
        d.rectangle([x+2,y+2,x+5,y+14],fill=c)
        if s:box(d,x-1,y-1,x+65,y+17,None,(255,224,96),2)
        T(im,x+11,y+1,n,(72,40,56),(216,192,160))
    return im
def moves(im,d,cream,ink,sh,sel,filled,y0):
    for i,(n,t,pp,_,_) in enumerate(MV):
        x=4+i%2*118;y=y0+i//2*20;c=TY[t];s=i==0
        box(d,x,y,x+114,y+17,c if filled else cream,dark(c,.55),2)
        if filled:
            d.line([x+2,y+1,x+112,y+1],fill=light(c,.4));d.rectangle([x+1,y+11,x+113,y+16],fill=dark(c,.86));d.line([x+2,y+17,x+112,y+17],fill=dark(c,.55))
        else:d.rectangle([x+1,y+2,x+6,y+15],fill=c)
        if s:box(d,x-1,y-1,x+115,y+18,None,sel,2);box(d,x-2,y-2,x+116,y+19,None,sel,3)
        T(im,x+11,y+1,n,W if filled else ink,dark(c,.5) if filled else sh,'narrow')
        T(im,x+110,y+2,'%d/%d'%(pp,pp),W if filled else ink,dark(c,.5) if filled else sh,'small',True)
def A2():
    im=base();A_hp(im);d=A_base(im);moves(im,d,(252,244,220),(72,40,56),(216,192,160),(255,224,96),False,120);return im
# ---------- B: strak donker ----------
NV=(32,36,56);NL=(72,80,112)
def B_hp(im):
    d=ImageDraw.Draw(im)
    def par(x,y,w,h,flip):
        k=8;return [(x,y),(x+w,y),(x+w-k,y+h),(x,y+h)] if not flip else [(x+k,y),(x+w,y),(x+w,y+h),(x,y+h)]
    d.polygon(par(0,12,122,17,0),fill=NV);d.line([0,30,113,30],fill=(224,72,72));d.line([0,31,112,31],fill=(224,72,72))
    T(im,5,11,'Princadee♀',W,(8,8,24),'small');T(im,111,11,'Lv31',W,(8,8,24),'small',True);bar(d,5,25,102,.62,(8,8,24),GR,3)
    x,y=122,77;d.polygon(par(x,y,118,29,1),fill=NV);d.line([x,y+30,239,y+30],fill=BL);d.line([x,y+31,239,y+31],fill=BL)
    T(im,x+12,y-1,'Coathief♀',W,(8,8,24),'small');T(im,236,y-1,'Lv32',W,(8,8,24),'small',True)
    bar(d,x+12,y+13,102,1,(8,8,24),GR,3);T(im,236,y+15,'91/91',W,(8,8,24),'small',True)
    d.rectangle([x,y+30,x+118,y+31],fill=(16,20,40));d.rectangle([x,y+30,x+47,y+31],fill=BL)
def B_base(im):
    d=ImageDraw.Draw(im);d.rectangle([0,112,239,159],fill=NV);d.line([0,112,239,112],fill=(8,8,24));d.line([0,113,239,113],fill=NL);return d
def B1():
    im=base();B_hp(im);d=B_base(im);T(im,8,115,'What will Coathief do?',W,(8,8,24))
    x=4
    for i,(n,c,w) in enumerate((('Battle',(208,64,64),66),('Pokémon',(64,152,88),62),('Bag',(216,144,48),48),('Run',(72,120,200),47))):
        y=134;box(d,x,y,x+w,y+21,c,dark(c,.5),3);d.line([x+3,y+1,x+w-3,y+1],fill=light(c,.4));d.rectangle([x+1,y+14,x+w-1,y+18],fill=dark(c,.86));d.line([x+3,y+20,x+w-3,y+20],fill=dark(c,.7))
        if i==0:box(d,x-1,y-1,x+w+1,y+22,None,W,3);box(d,x-2,y-2,x+w+2,y+23,None,W,4)
        T(im,x+(w-tw(n))//2+1,y+3,n,W,dark(c,.5));x+=w+3
    return im
def B2():
    im=base();B_hp(im);d=B_base(im);moves(im,d,None,None,None,W,True,118);return im
# ---------- C: Emerald, opgefrist ----------
GN=(40,120,96);MI=(232,248,232);IK=(56,64,72);SH=(200,216,208)
def C_hp(im):
    d=ImageDraw.Draw(im)
    for x,y,w,h,n,l,fr in((8,13,108,25,'Princadee♀','31',.62),(126,72,108,36,'Coathief♀','32',1)):
        box(d,x+1,y+2,x+w+1,y+h+2,(104,136,112),c=5);box(d,x,y,x+w,y+h,W,(24,72,64),5)
        d.polygon([(x+5,y+1),(x+w-5,y+1),(x+w-1,y+5),(x+w-1,y+13),(x+1,y+13),(x+1,y+5)],fill=GN)
        T(im,x+7,y,n,W,(16,64,56),'small');T(im,x+w-6,y,'Lv'+l,W,(16,64,56),'small',True)
        bar(d,x+7,y+17,w-14,fr,(24,72,64),GR if fr>.5 else GE,4)
        if h>30:T(im,x+w-6,y+20,'91/91',IK,SH,'small',True);bar(d,x+7,y+28,56,.4,(24,72,64),BL,2)
def C_base(im):
    d=ImageDraw.Draw(im);d.rectangle([0,112,239,159],fill=GN);d.line([0,112,239,112],fill=(24,72,64));d.line([0,113,239,113],fill=light(GN,.4));return d
def C1():
    im=base();C_hp(im);d=C_base(im)
    box(d,3,117,99,156,(24,88,72),(24,72,64),4);T(im,10,120,'What will',W,(16,56,48));T(im,10,137,'Coathief do?',W,(16,56,48))
    r=(216,72,64);box(d,103,117,169,156,r,dark(r,.5),4);d.line([107,118,165,118],fill=light(r,.4));box(d,102,116,170,157,None,(255,232,120),4)
    T(im,136-tw('Battle')//2,129,'Battle',W,dark(r,.5))
    for i,n in enumerate(('Pokémon','Bag','Run')):
        y=117+i*14;box(d,174,y,236,y+11,MI,(24,72,64),2);T(im,205-tw(n,'small')//2,y-1,n,IK,SH,'small')
    return im
def C2():
    im=base();C_hp(im);d=C_base(im);box(d,3,116,139,158,MI,(24,72,64),3)
    for i,(n,t,pp,_,_) in enumerate(MV):
        y=117+i*10;c=TY[t]
        if i==0:d.rectangle([5,y+1,137,y+10],fill=(255,232,120))
        box(d,8,y+2,14,y+8,c,dark(c,.6),1);T(im,20,y-1,n,IK,SH if i else (224,192,72),'small');T(im,134,y-1,'%d/%d'%(pp,pp),IK,SH if i else (224,192,72),'small',True)
    box(d,143,116,236,158,MI,(24,72,64),3);c=TY['Dark'];box(d,147,119,189,130,c,dark(c,.6),2);T(im,168-tw('Dark','small')//2,118,'Dark',W,dark(c,.5),'small');T(im,232,118,'Physical',IK,SH,'small',True)
    T(im,148,131,'Power',IK,SH,'small');T(im,232,131,'65',IK,SH,'small',True);T(im,148,143,'Accuracy',IK,SH,'small');T(im,232,143,'100',IK,SH,'small',True)
    return im
if __name__=='__main__':
    nu=[Image.open(H+'/nu_%s.png'%k).convert('RGB') for k in('actie','moves')]
    rows=[('nu',nu),('A',[A1(),A2()]),('B',[B1(),B2()]),('C',[C1(),C2()])]
    for n,(a,b) in rows:
        v=Image.new('RGB',(488,160),(24,24,28));v.paste(a,(0,0));v.paste(b,(248,0));v=v.resize((1464,480),0)
        if n!='nu':v.save(H+'/%s.png'%n)
    o=Image.new('RGB',(24+488,8+4*168),(24,24,28))
    for i,(n,(a,b)) in enumerate(rows):
        y=8+i*168;o.paste(a,(20,y));o.paste(b,(20+244,y));T_=ImageDraw.Draw(o);T_.text((3,y+70),n,fill=(255,255,255))
    o.resize((1536,2040),0).save(H+'/overzicht.png')
