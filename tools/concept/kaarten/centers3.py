"""Paalwoning ronde 3: van bovenaf gezien (Jordi: "te frontaal"). Diepe vloer rondom de hut, achterkant van het dak zichtbaar, lagere muur, treden met bovenvlak."""
from centers2 import *
def paal():
    W=120;H=136;c=C(W,H); X0,X1=5,114
    for x in (9,31,82,104):                                   # palen
        c.r(x-1,104,x+7,132,HOUT[4]); c.r(x,104,x+6,131,HOUT[2]); c.r(x,104,x+1,131,HOUT[0]); c.r(x+2,104,x+3,131,HOUT[1])
        c.r(x-1,119,x+7,121,RIET[2]); c.r(x-1,119,x+7,119,RIET[0]); c.r(x-1,122,x+7,122,HOUT[4])
    for x in range(X0+4,X1-3):
        for y in range(104,113):
            if not c.a[y,x,3]: c.p(x,y,HOUT[4])
    slag(c,X0,107,X1,113)
    c.r(X0-1,61,X1+1,108,HOUT[4])                             # vloer van boven
    for y in range(62,103):                                   # planken liggen dwars: leest als vloer
        b,q=(y-62)//5,(y-62)%5
        for x in range(X0,X1+1): c.p(x,y,PLANK[2] if q==4 or (x+b*17)%31==0 else PLANK[1] if b%3==1 else PLANK[0])
    c.r(X0,103,X1,103,PLANK[0])
    for x in range(X0,X1+1): c.r(x,104,x,107,PLANK[3] if (x-X0)%14==13 else PLANK[2])
    # hut: lage muur met schuine zijden
    x0,w=20,80; y0,h=62,30; ch=6
    for i in range(w):
        l=max(0,ch-i); r=max(0,i-(w-1-ch)); e=max(l,r); b=y0+h-1-e
        for y in range(y0,b+1):
            t=0 if l else 2 if r else 1
            if (y-y0+e)%6==5: t+=1
            if y<y0+4: t+=1
            c.p(x0+i,y,PLANK[min(3,t)])
        c.p(x0+i,b+1,HOUT[4])
        for d in range(2,5):
            if b+d<103: slag(c,x0+i+d,b+d,x0+i+d,b+d)
    for x in (x0+ch,x0+w-1-ch): c.r(x,y0,x,y0+h-2,HOUT[3])
    c.r(x0-1,y0,x0-1,y0+h-ch,HOUT[4]); c.r(x0+w,y0,x0+w,y0+h-ch,HOUT[4]); slag(c,x0+w+1,64,x0+w+6,88)
    venster(c,30,72,10,10,TURK); venster(c,80,72,10,10,TURK)
    # dak
    B0=hx('e8ffa0','c8f078','80d058','48a050','183c40'); g=C(W,H)
    riet(g,11,9,98,20,B0,3,8,2); riet(g,10,29,100,35,BLAD,1,8,3); g.outline(BLAD[4]); c.at(g,0,0)
    for i in range(12,108):
        d=int(3*((i-60)/48)**2); c.r(i,26+d,i,32+d,HOUT[4]); c.r(i,27+d,i,28+d,HOUT[0] if i%10 else HOUT[2]); c.r(i,29+d,i,31+d,HOUT[1] if i%10 else HOUT[3]); slag(c,i,33+d,i,34+d)
    # ingang: uitstekende puntgevel waarvan het dak naar achteren loopt
    gevel(c,60,[3,5,7,9,11,13,15,17,19,20,20,18],45,94,20,PLANK,BLAD,HOUT)
    bol(c,60,60,7); scherm(c,46,74,71,4,3); ingang(c,60,95,10,17)
    # trap: brede treden met bovenvlak
    for q in range(4):
        y=103+q*7; a,b=45-q,75+q; c.r(a-1,y-1,b+1,y+7,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+3,b,y+3,PLANK[1]); c.r(a,y+4,b,y+6,PLANK[3]); c.r(a,y+4,b,y+4,PLANK[2])
    # leuningen: zijkanten lopen de diepte in, voorkant staat op de vloerrand
    for x in (X0-1,X1-2): c.r(x-1,66,x+3,101,HOUT[4]); c.r(x,67,x+1,100,PLANK[0]); c.r(x+2,67,x+2,100,PLANK[2]); slag(c,x+4,70,x+6,101) if x<60 else None
    for a,b in ((X0-1,39),(81,X1+1)):
        c.r(a-1,94,b+1,98,HOUT[4]); c.r(a,95,b,96,PLANK[0]); c.r(a,97,b,97,PLANK[2])
        for x in list(range(a,b-3,8))+[b-2]: c.r(x-1,94,x+3,106,HOUT[4]); c.r(x,93,x+2,105,PLANK[0]); c.r(x+2,95,x+2,105,PLANK[2]); c.r(x-1,92,x+3,92,HOUT[4])
    for x,n in ((13,14),(20,8),(105,15),(98,8)):
        for j in range(n): c.p(x+(j//4)%2,65+j,BLAD[2]); (j%4==1) and (c.p(x+1,65+j,BLAD[1]),c.p(x-1,65+j,BLAD[3]))
        c.r(x,65+n,x+1,66+n,MAG)
    return c
if __name__=='__main__':
    U=REPO+'docs/concept/kaarten/proto2/'; v=Image.new('RGB',(176*4*2+48,184*4+60),(32,30,48)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    for i,(n,o) in enumerate((('Paalwoning r2',jungle()),('Paalwoning r3',paal()))):
        o=afwerk(o); c=plaat(o,'gras','jungle'); v.paste(Image.fromarray(c.a).convert('RGB').resize((704,736),0),(16+i*720,46)); d.text((16+i*720,8),n,font=f,fill=(248,240,216)); print(n,o.w,len({tuple(q) for q in o.a[o.a[...,3]>0][:,:3].tolist()}),'kleuren')
    v.save(U+'paalwoning_r3.png')
