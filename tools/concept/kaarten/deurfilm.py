"""Deuranimatie van La Caltura als gif, in het tempo van de game (deurstand = 4 tikken, stap = 16 tikken, 60 tikken per seconde).
python3 deurfilm.py <map met rand/midden/bodem.png van lacaltura.py> <uitmap>"""
import sys
import lacaltura as l, huizen as z, numpy as np
from PIL import Image,ImageDraw
P=16; U,UIT=sys.argv[1:3]; L,uit=l.plan()
q=Image.open(l.REPO+'graphics/object_events/pics/people/brendan/walking.png'); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3)
def pop(f): t=a[:32,f*16:f*16+16]; return Image.fromarray(np.dstack([pal[t],(t>0)*255]).astype('uint8'),'RGBA')
LOOP={1:(1,5,1,6),0:(0,3,0,4)}
W,H=144,128
def bouw(n,s):
    return {'b1':lambda:z.jaen(z.OKER,z.TURK,s,1),'b2':lambda:z.gestapeld(z.OKER,z.TURK,s),'pc_missie':lambda:z.center(s),'mart':lambda:z.mart(s),'kabel':lambda:l.station(z.ROOD,s),'j2':lambda:z.jaen(z.TURK,z.ROOD,s)}[n]()
DEEL=dict(zip(('rand','midden','bodem'),zip(l.S['deel'],l.S['breed'])))
def paneel(n,deel,k=0):
    x,y=[(x,y) for m,x,y in uit if m==n and DEEL[deel][0][0]<y<DEEL[deel][0][1]-2][k]; im=Image.open(f'{U}/kaal_{deel}.png').convert('RGB'); o=bouw(n,0); d=x+(o.w+15)//32
    ox,oy=(d-DEEL[deel][1][0])*P-(W-P)//2,(y-DEEL[deel][0][0]+3)*P-H; ox=max(0,min(im.width-W,ox)); oy=max(0,min(im.height-H,oy)); b=im.crop((ox,oy,ox+W,oy+H)); dx,dy=(d-DEEL[deel][1][0])*P-ox,(y-DEEL[deel][0][0])*P-oy; T=[]
    for s in range(4):
        o=l.gelijk(bouw(n,s)); c=o.w//2; t=o.a[o.h-38:o.h-5,c-8:c+8].astype('uint8').copy(); T.append(Image.fromarray(t,'RGBA'))
    return b,dx,dy,omzet(b,dx,dy,T,deel)
def omzet(b,dx,dy,T,deel):
    """de deurtegels gebruiken de paletten van de kaart zelf, net als in de game: per 8x8 tegel het best passende palet; wat gelijk blijft aan de dichte deur komt van de kaart"""
    PA=np.array([[list(map(int,c.split(','))) for c in r.split()] for r in open(f'{U}/{deel}_rom/paletten.pal')]).astype(int); m=np.array(b)[dy-22:dy+11,dx:dx+16].astype(int); T=[np.array(t).astype(int) for t in T]; uit=[]
    for t in T:
        r=t.copy(); g=(t==T[0]).all(2); r[...,:3]=np.where(g[...,None],m,t[...,:3])
        for y in range(-2,33,8):
            for x in (0,8):
                z=(slice(max(0,y),y+8),slice(x,x+8)); q=t[z][...,:3]; d=((q[...,None,None,:]-PA[None,None,:,1:])**2).sum(-1); i=d.min(3).sum((0,1)).argmin(); n=PA[i,1:][d[:,:,i].argmin(2)]; k=~g[z]; r[z][...,:3][k]=n[k]
        r[...,3]=255; uit.append(Image.fromarray(r.astype('uint8'),'RGBA'))
    return uit
def beeld(p,stand,sp):
    b,dx,dy,T=p; v=b.copy(); t=T[stand]; v.paste(t,(dx,dy+P-38),t)
    if sp: f,oy=sp; s=pop(f); v.paste(s,(dx,int(dy+oy)-P),s)
    return v
def tijdlijn():
    """per tik: (deurstand, (beeld van de speler, afstand onder de deur))"""
    t=[]; stap=lambda r,van,naar,st:[t.append((st,(LOOP[r][(i//8+van//16*2)%4],van+(naar-van)*i/16))) for i in range(16)]
    t+=[(0,(1,32))]*20; stap(1,32,16,0); t+=[(0,(1,16))]*4
    for s in (1,2,3): t+=[(s,(1,16))]*4
    t+=[(3,(1,16))]*2; stap(1,16,0,3); 
    for s in (3,2,1): t+=[(s,None)]*4
    t+=[(0,None)]*45
    for s in (1,2,3): t+=[(s,None)]*4
    stap(0,0,16,3)
    for s in (3,2,1): t+=[(s,(0,16))]*4
    stap(0,16,32,0); t+=[(0,(0,32))]*40; return t
if __name__=='__main__':
    ps=[paneel('b1','midden'),paneel('pc_missie','midden'),paneel('mart','midden'),paneel('b2','midden'),paneel('kabel','midden'),paneel('j2','rand')]; Z=2
    def vel(st,sp):
        v=Image.new('RGB',(3*W+8,2*H+4),(30,30,40))
        for i,p in enumerate(ps): v.paste(beeld(p,st,sp),((i%3)*(W+4),(i//3)*(H+4)))
        return v.resize((v.width*Z,v.height*Z),0)
    T=tijdlijn(); fr=[vel(*T[i]) for i in range(0,len(T),3)]
    kl=vel(2,(1,16)).quantize(255,dither=0); fr=[f.quantize(palette=kl,dither=0) for f in fr]
    fr[0].save(f'{UIT}/deuren.gif',save_all=True,append_images=fr[1:],duration=50,loop=0); fr[0].save(f'{UIT}/deuren_traag.gif',save_all=True,append_images=fr[1:],duration=200,loop=0)
    v=Image.new('RGB',(4*76+4,2*68),(30,30,40))
    for r,p in enumerate((ps[0],ps[1])):
        for s in range(4): b=beeld(p,s,None); v.paste(b.crop((p[1]-28,p[2]-44,p[1]+44,p[2]+20)),(4+s*76,2+r*66+r*2))
    v.resize((v.width*4,v.height*4),0).save(f'{UIT}/deurstanden.png'); print(len(fr),'beelden',len(T)/60,'s')
