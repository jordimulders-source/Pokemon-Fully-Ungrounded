"""Vellen van ronde 2: ronde 1 naast ronde 2, en de drie gebouwen op de gymplekken in de stad (naast de gym van Heracross als maatstaf).
python3 tools/concept/kaarten/pokegebouwen_r2vel.py docs/concept/kaarten/pokegebouwen"""
import sys,numpy as np
from PIL import Image,ImageDraw
D=sys.argv[1]; P=Image.open('graphics/object_events/pics/people/brendan/walking.png').convert('RGBA').crop((0,0,16,32)); a=np.array(P); a[(a==a[0,0]).all(-1)]=0; P=Image.fromarray(a)
def vel(rijen,uit,w,h,z,koppen=('ronde 1','ronde 2')):
    V=Image.new('RGB',(len(rijen[0])*(w+6)+6,len(rijen)*(h+6)+6),(72,72,84))
    for j,rij in enumerate(rijen):
        for i,n in enumerate(rij):
            o=Image.open(f'{D}/{n}.png'); v=Image.new('RGB',(w,h),(144,200,112)); x=(w-20-o.width)//2; v.paste(o,(x,h-o.height-6),o); v.paste(P,(w-20,h-38),P); V.paste(v,(6+i*(w+6),6+j*(h+6)))
    V=V.resize((V.width*z,V.height*z),0); d=ImageDraw.Draw(V)
    for j in range(len(rijen)): d.text((22,16+j*(h+6)*z),koppen[j] if len(rijen)==2 else ('ronde 1','ronde 2','ronde 2, oud')[j],fill=(24,40,24),font_size=11*z)
    V.save(uit)
G=('sipmate','ludicolo','glyptitan'); B=('baltoy','claydol','baltoy_groot')
vel([['af_r1/'+n for n in G],['af/'+n for n in G]],f'{D}/gebouwen_r2.png',250,218,3); vel([['af_r1/'+n for n in B]+['af/claydol_kolos'],['af/'+n for n in B]+['af/claydol_kolos'],['af/'+n+'_oud' for n in B]+['af/claydol_kolos_oud']],f'{D}/standbeelden_r2.png',250,184,2)
s=Image.open('docs/concept/kaarten/gyms/gyms_in_de_stad.png').convert('RGB')
def leeg(q,x0,y0,x1,y1,bx,by):
    """oude gym weg: grond van een leeg stuk ernaast"""
    t=q[by:by+32,bx:bx+32].copy()
    for y in range(y0,y1):
        for x in range(x0,x1): q[y,x]=t[(y-by)%32,(x-bx)%32]
q=np.array(s)
def zoek(x0,y0,x1,y1):
    """leeg stuk grond van 16x16 in dit gebied, met de minste kleuren maar wel met textuur"""
    b=None
    for y in range(y0,y1-31,4):
        for x in range(x0,x1-31,4):
            c=q[y:y+32,x:x+32].reshape(-1,3); n=len(np.unique(c,axis=0)); k=(c.std() if n>1 else 99,)
            if b is None or k<b[0]: b=(k,x,y)
    return b[1:]
for n,cx,yb,g,z in (('ludicolo',1212,366,(1120,186,1302,369),(1020,60,1120,110)),('sipmate',1213,822,(1124,600,1310,822),(1210,560,1300,600)),('glyptitan',1702,776,(1590,552,1800,758),(1500,545,1600,640))):
    bx,by=zoek(*z); leeg(q,*g,bx,by)
    if n=='glyptitan': leeg(q,1662,740,1775,777,bx,by)
    o=Image.open(f'{D}/af/{n}.png'); x,y=cx-o.width//2,yb-o.height; m=np.array(o)[...,3]>0; k=np.zeros(q.shape[:2],bool)
    for i in range(1,8): k[y:y+o.height,x+i:x+i+o.width]|=m
    b=np.zeros_like(k); b[yb-50:yb]=1; k&=b; q[k]=(q[k]*.76).astype(np.uint8); w=Image.fromarray(q); w.paste(o,(x,y),o); q=np.array(w)
w=Image.fromarray(q); V=Image.new('RGB',(2*406,2*446),(0,0,0))
for i,(x,y) in enumerate(((486,456),(972,0),(972,456),(1458,456))): V.paste(w.crop((x+40,y,x+440,y+440)),(i%2*406,i//2*446))
V.resize((V.width*2,V.height*2),0).save(f'{D}/in_de_stad_r2.png')
