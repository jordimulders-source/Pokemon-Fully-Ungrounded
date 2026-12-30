"""Bewegende keurvellen van de protagonisten, met de frames en de timing van de game (1 tik = 1/60 s).
Maakt beweging_lopen_rennen.gif (+ _traag) en beweging_acties.gif. Gebruik: python3 docs/concept/sprites/protagonist/beweging.py"""
import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'../../../../'); G=R+'graphics/protagonist/%s/%s.png'; B=R+'graphics/object_events/pics/people/brendan/%s.png'
N=[('brendan','Brendan'),('eduardo','Eduardo'),('selena','Selena'),('mads','Mads'),('juninho','Juninho'),('carlos','Carlos'),('kylie','Kylie'),('donna','Donna'),('ophelie','Ophélie'),('xzoyc','Xzoyc')]
F=lambda g:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',g)
GR=(118,196,160); WA=(72,160,208)
def los(p):
    i=Image.open(p); m=Image.new('L',i.size); m.putdata([255 if v else 0 for v in i.get_flattened_data()]); r=i.convert('RGBA'); r.putalpha(m); return r
def fr(im,k,b): return im.crop((k*b,0,k*b+b,32))
def op(t,reeks):
    t%=sum(d for _,d in reeks)
    for k,d in reeks:
        if t<d: return k
        t-=d
flip=lambda f:f.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
STAP={'voor':(3,0,4,0),'achter':(5,1,6,1),'links':(7,2,8,2)}
def bewaar(naam,beelden,tikken,factor=1):
    beelden=[b.quantize(200,dither=Image.Dither.NONE) for b in beelden]
    t=0; cs=[]
    for d in tikken: cs.append(round((t+d)*factor/60*100)-round(t*factor/60*100)); t+=d
    beelden[0].save(os.path.join(H,naam),save_all=True,append_images=beelden[1:],duration=[c*10 for c in cs],loop=0,disposal=1)
def vel(kolommen,kop,b,s,tekst,top=0):  # kolommen: (naam, tekenfunctie(persoon,t) -> RGBA b x 32, grond)
    X=118; W=X+len(kolommen)*(b*s+8)+16; hh=(32-top)*s+8; V=Image.new('RGB',(W,70+len(N)*hh),(28,34,52)); D=ImageDraw.Draw(V)
    for x,tk in kop: D.text((X+x*(b*s+8),8),tk,font=F(20),fill='white')
    for j,(nm,_,_) in enumerate(kolommen): D.text((X+j*(b*s+8)+b*s//2,54),nm,font=F(tekst),fill=(190,200,220),anchor='mm')
    for i,(_,naam) in enumerate(N): D.text((8,70+i*hh+(32-top)*s//2),naam,font=F(20),fill='white',anchor='lm')
    def beeld(t):
        v=V.copy()
        for i,(n,_) in enumerate(N):
            for j,(_,f,gr) in enumerate(kolommen):
                c=Image.new('RGB',(b,32),gr); q=f(n,t)
                if q: c.paste(q,(0,0),q)
                v.paste(c.crop((0,top,b,32)).resize((b*s,(32-top)*s),0),(X+j*(b*s+8),70+i*hh))
        return v
    return beeld
def pad(n,p): return los(B%{'walk':'walking','run':'running'}[p]) if n=='brendan' else los(G%(n,p))
A={(n,p):pad(n,p) for n,_ in N for p in('walk','run')}
def stap(p,ri,duur):
    d='links' if ri=='rechts' else ri
    def f(n,t):
        q=fr(A[n,p],op(t,list(zip(STAP[d],duur))),16); return flip(q) if ri=='rechts' else q
    return f
RI=('voor','achter','links','rechts')
k=[(r,stap('walk',r,(8,)*4),GR) for r in RI]+[(r,stap('run',r,(5,3,5,3)),GR) for r in RI]
b=vel(k,[(0,'Lopen'),(4,'Rennen')],16,4,15,9); T=[0,5,8,13,16,21,24,29]; d=[y-x for x,y in zip(T,T[1:]+[32])]; bb=[b(t) for t in T]
bewaar('beweging_lopen_rennen.gif',bb,d); bewaar('beweging_lopen_rennen_traag.gif',bb,d,3)
WI={n:None if n=='brendan' else los(G%(n,'wide')) for n,_ in N}; BR={p:los(B%p) for p in('surfing','fishing','field_move')}
blob=los(R+'graphics/field_effects/pics/surf_blob.png')
def surf(r):
    def f(n,t):
        y=(0,1,2,1)[t//12%4]; c=Image.new('RGBA',(32,32)); z={'voor':0,'achter':1,'links':2}[r]
        q=fr(BR['surfing'],z*2,32) if n=='brendan' else fr(WI[n],3+z,32); bl=fr(blob,z,32)
        c.alpha_composite(q,(0,y//2)); laag=Image.new('RGBA',(32,40)); laag.paste(bl,(0,8)); laag=laag.crop((0,0,32,32)); o=Image.new('RGBA',(32,32)); o.alpha_composite(laag,(0,y//2)); c=Image.alpha_composite(o,c) if r!='x' else c
        return c
    return f
def reeks(p,basis,rij):
    def f(n,t): 
        k=op(t,rij); return fr(BR[p],k,32) if n=='brendan' else fr(WI[n],basis+k,32)
    return f
def vis(a): return reeks('fishing',9,[(a,4),(a+1,4),(a+2,4),(a+3,36),(a+2,6),(a+3,6),(a+2,6),(a+3,12),(a+2,6),(a+1,6),(a,6)])
veld=reeks('field_move',21,[(0,4),(1,4),(2,4),(3,4),(4,40),(3,4),(2,4),(1,4),(0,28)])
k=[(r,surf(r),WA) for r in RI[:3]]+[('voor',vis(8),GR),('achter',vis(4),GR),('links',vis(0),GR),('voor',veld,GR)]
b=vel(k,[(0,'Surfen'),(3,'Vissen'),(6,'Poké Ball')],32,3,14); T=list(range(0,96,4)); bewaar('beweging_acties.gif',[b(t) for t in T],[4]*len(T))
