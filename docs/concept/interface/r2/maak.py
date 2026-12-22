"""Gevechtsinterface ronde 2: richting B (Jordi), typeweergave 1-3 en fonts 1-3."""
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../r1')
import maak as r
from maak import *
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));R=r.R;SD=(8,8,24)
def sym(t):
    i=Image.open(R+'/graphics/battle_interface/%s_indicator.png'%t.lower()).convert('RGB').crop((0,8,8,16))
    return [(x,y) for x in range(8) for y in range(8) if min(i.getpixel((x,y)))>225]
def plate(im,t,x,y):
    i=Image.open(R+'/graphics/types/%s.png'%t.lower()).convert('RGB');im.paste(i,(x,y))
def B(im,x,y,s,st='nu',f='narrow',fg=W,sh=SD,r_=False,dry=False):
    """tekst in stijl nu / vet / kapitaal; geeft de breedte"""
    if st=='kap':s=s.upper()
    ex=0 if st=='nu' else 1;g,w=F[f];tot=sum(w[code(c)]+ex for c in s)
    if dry:return tot
    if r_:x-=tot
    if st=='nu':T(im,x,y,s,fg,sh,f);return tot
    px=set();cx=x
    for c in s:
        k=code(c)
        for yy in range(16):
            for xx in range(w[k]):
                if g.getpixel((k%16*16+xx,k//16*16+yy))==1:px|={(cx+xx,y+yy),(cx+xx+1,y+yy)}
        cx+=w[k]+ex
    for a,b in px:
        for q in((1,0),(0,1),(1,1)):
            if (a+q[0],b+q[1]) not in px and a+q[0]<240 and b+q[1]<160:im.putpixel((a+q[0],b+q[1]),sh)
    for a,b in px:
        if a<240 and b<160:im.putpixel((a,b),fg)
    return tot
def knop(im,d,x,y,w,h,c,sel):
    box(d,x,y,x+w,y+h,c,dark(c,.5),2);d.line([x+2,y+1,x+w-2,y+1],fill=light(c,.4))
    d.rectangle([x+1,y+h*2//3,x+w-1,y+h-1],fill=dark(c,.86));d.line([x+2,y+h,x+w-2,y+h],fill=dark(c,.5))
    if sel:box(d,x-1,y-1,x+w+1,y+h+1,None,W,2)
def symbool(im,d,t,x,y):
    c=TY[t];box(d,x,y,x+11,y+11,dark(c,.5),c=2)
    for a,b in sym(t):im.putpixel((x+2+a,y+2+b),W)
def kaart(v,st='nu'):
    im=base();B_hp(im);d=B_base(im)
    for i,(n,t,pp,pw,_) in enumerate(MV):
        c=TY[t];sel=i==0
        if v==1:   # symbool op elke knop, PP erbij
            x=4+i%2*118;y=118+i//2*20;knop(im,d,x,y,114,17,c,sel);symbool(im,d,t,x+4,y+3)
            B(im,x+20,y+1,n,st,sh=dark(c,.45));T(im,x+110,y+2,'%d/%d'%(pp,pp),W,dark(c,.45),'small',True)
        if v==2:   # naamplaatje van de gekozen move rechts
            x=4+i%2*93;y=118+i//2*20;knop(im,d,x,y,89,17,c,sel);B(im,x+7,y+1,n,st,sh=dark(c,.45))
        if v==3:   # symbool op elke knop + inforegel
            x=4+i%2*118;y=127+i//2*17;knop(im,d,x,y,114,14,c,sel);symbool(im,d,t,x+4,y+2)
            B(im,x+20,y-1,n,st,sh=dark(c,.45))
    if v==2:
        plate(im,'Dark',197,118);T(im,192,137,'PP',(168,176,208),SD,'small');T(im,236,137,'20/20',W,SD,'small',True)
    if v==3:
        T(im,6,112,'Dark',light(TY['Dark'],.55),SD,'small');T(im,44,112,'Physical',(168,176,208),SD,'small')
        T(im,102,112,'Power',(168,176,208),SD,'small');T(im,152,112,'65',W,SD,'small',True)
        T(im,178,112,'PP',(168,176,208),SD,'small');T(im,234,112,'20/20',W,SD,'small',True)
    return im
def actie(st):
    im=base();B_hp(im);d=B_base(im);B(im,8,114,'What will Coathief do?',st,'normal');x=4
    for i,(n,c,w) in enumerate((('Battle',(208,64,64),66),('Pokémon',(64,152,88),64),('Bag',(216,144,48),46),('Run',(72,120,200),47))):
        knop(im,d,x,134,w,21,c,i==0);q=n.replace('é','e') if st=='kap' else n;f='narrow' if st=='kap' else 'normal'
        B(im,x+(w-B(im,0,0,q,st,f,dry=True))//2+1,137,q,st,f,sh=dark(c,.45));x+=w+3
    return im
def vel(rij,uit):
    o=Image.new('RGB',(24+488,8+len(rij)*168),(24,24,28));d=ImageDraw.Draw(o)
    for i,(n,a,b) in enumerate(rij):
        o.paste(a,(20,8+i*168));o.paste(b,(264,8+i*168));d.text((6,80+i*168),n,fill=W)
    o.resize((o.width*3,o.height*3),0).save(H+'/'+uit)
if __name__=='__main__':
    v=Image.new('RGB',(24+240,8+3*168),(24,24,28));d=ImageDraw.Draw(v)
    for i in(1,2,3):v.paste(kaart(i),(20,8+(i-1)*168));d.text((6,80+(i-1)*168),str(i),fill=W)
    v.resize((v.width*4,v.height*4),0).save(H+'/types.png')
    vel([('a',actie('nu'),kaart(3)),('b',actie('vet'),kaart(3,'vet')),('c',actie('kap'),kaart(3,'kap'))],'fonts.png')
    ns=set(re.findall(r'\.name = COMPOUND_STRING\("([^"]+)"\)',open(R+'/src/data/moves_info.h').read()));print(len(ns))
    for st in('nu','vet','kap'):
        l=[]
        for n in ns:
            try:l.append((B(None,0,0,n,st,dry=True),n))
            except KeyError:pass
        l.sort(reverse=True);print(st,len(l),l[:4],'>92:',sum(a>92 for a,_ in l),'>80:',sum(a>80 for a,_ in l),'>62:',sum(a>62 for a,_ in l))
