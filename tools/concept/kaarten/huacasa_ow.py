"""Huacasa overworld: het goedgekeurde model (huacasa/referenties/model.webp) zelf verkleind naar 160x160; niet hertekend."""
from centers2 import *
D=REPO+'docs/concept/sprites/huacasa/'; UIT=D+'overworld/r1/'
N=160
def pal():
    L=open(REPO+'graphics/pokemon/huacasa/normal.pal').read().split('\n')[3:19]; return [tuple(map(int,l.split())) for l in L]
def verklein():
    m=np.array(Image.open(D+'referenties/model.webp').convert('RGB')).astype(int); P=pal(); print(P)
    H_=m.shape[0]; wit=(m.min(2)>236); bg=np.zeros_like(wit); st=[(0,0)]
    im=Image.fromarray((~wit*255).astype(np.uint8)).copy(); ImageDraw.floodfill(im,(0,0),128); bg=np.array(im)==128
    s=H_/N; out=np.zeros((N,N),np.uint8); pp=np.array(P[1:]); lum=m.sum(2)/3
    # tinten van het model naar de tinten van de gevechtssprite, op volgorde van helderheid
    for y in range(N):
        for x in range(N):
            a,b,c,d=int(y*s),int((y+1)*s),int(x*s),int((x+1)*s); q=m[a:b,c:d].reshape(-1,3); g=bg[a:b,c:d].mean()
            if g>.5: continue
            L=q.mean(1); 
            if (L<58).mean()>.34 : k=q[L<58].mean(0)
            else: k=np.median(q[L>=58],0) if (L>=58).any() else q.mean(0)
            out[y,x]=1+int(((pp-k)**2*[2,4,3]).sum(1).argmin())
    return out,m,bg,s

def ogen(o,wakker,plek=((37,88),(58,91)),recht=False):
    o=o.copy()
    for (x0,y0) in plek:
        for y in range(y0,y0+14):
            for x in range(x0,x0+11):
                if y==y0+13 or x in(x0,x0+10) or o[y,x] in(1,2,12,13,14,15,7,6): o[y,x]=4 if (x+y)%7 else 5
        if recht:                                  # recht van voren: diepte alleen boven in de nis
            for k in range(12):
                y=y0+1+k; l,r=(2,8) if k<3 else (1,9)
                for x in range(l,r+1): o[y,x0+x]=7 if x in(l,r) or k==0 else 14 if k==1 else (12 if not wakker else 11 if x in(l+1,r-1) or k in(2,11) else 10)
            continue
        for k in range(12):                       # trapezium, naar boven smaller; dagkant links
            l,r=(2,8) if k<4 else (1,8) if k<8 else (1,9); y=y0+1+k
            for x in range(l,r+1):
                if k==0 or x==l: v=7
                elif x==l+1: v=14
                elif not wakker: v=12 if x<r else 2
                else: v=11 if k in(1,11) or x==l+2 else 10
                o[y,x0+x]=v
            o[y,x0+r+1]=5
    return o
def sprite():
    o,*_=verklein(); P=pal(); u=[]
    for w in (0,1):
        q=ogen(o,w); ys,xs=np.nonzero(q); q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]; u.append(q)
    return u,P
def rgba(q,P):
    a=np.zeros((*q.shape,4),np.uint8)
    for i in range(1,16): a[q==i]=(*P[i],255)
    return a
def bewaar(q,P,n):
    i=Image.fromarray(q.astype(np.uint8),'P'); z=[c for k in P for c in k]; i.putpalette(z+[0]*(768-len(z))); i.save(UIT+n+'.png',transparency=0)
def poppetje(naam,k):
    im=Image.open(REPO+'docs/concept/sprites/trainers_proef/r2/'+naam+'_overworld.png').convert('RGBA'); return np.array(im)[:,k*16:k*16+16]
def scene(q,P,tr=True,spk='brendan',deur=False):
    c=grond(240,160,GRAS,4); keien(c,*((96,140,143,159) if deur else (40,140,87,159))); 
    def plak(a,x,y):
        for yy,xx in np.argwhere(a[...,3]>0):
            if 0<=y+yy<c.h and 0<=x+xx<c.w: c.a[y+yy,x+xx]=a[yy,xx]
    t=[tree(1).a,tree(2,OKER[1]).a]
    for i,(x,y) in enumerate([(-10,-8),(18,-14),(-14,22),(204,-6),(222,24)]): plak(t[i%2],x,y)
    A=rgba(q,P); h,w=q.shape; X,Y=(120-w//2 if deur else 26),146-h
    m=q>0                                         # slagschaduw op de grond, rechts en onder
    for yy,xx in np.argwhere(m):
        for d in range(1,8):
            y,x=Y+yy+d//3,X+xx+d
            if yy>h*.6 and 0<=y<160 and x<240 and tuple(c.a[y,x][:3]) in (GRAS[0],GRAS[1],GRAS[2]): c.a[y,x][:3]=GRAS[3]
    plak(A,X,Y)
    for x,y in((206,138),(20,142)) if deur else ((186,132),(206,146),(8,120)): plak(bush(x,None).a,x,y)
    def man(a,x,y):
        for k in range(-6,6): c.a[min(159,y+29),x+8+k][:3]=GRAS[3] if y<120 else PAD[3]
        plak(a,x,y)
    im=Image.open(REPO+f'graphics/object_events/pics/people/{spk}/walking.png'); b=np.array(im.convert('RGBA')); b[np.array(im)==0]=0; man(b[:32,16:32],112 if deur else 57,127)   # van achteren
    if tr and not deur: man(poppetje('gids',0),190,96); man(poppetje('marktvrouw',2),212,98)
    return c
if __name__=='__main__':
    (sl,wa),P=sprite(); bewaar(sl,P,'huacasa_ow_slaapt'); bewaar(wa,P,'huacasa_ow_wakker'); print(sl.shape,len(np.unique(wa))-1,'kleuren')
    h,w=(-(-k//8) for k in sl.shape); print('tegels',sum(sl[y*8:y*8+8,x*8:x*8+8].any() for y in range(h) for x in range(w)))
    S=4; ims=[Image.fromarray(scene(q,P).a).convert('RGB').resize((960,640),0) for q in (sl,wa)]
    v=Image.new('RGB',(960*2+48,640+32),(32,30,48)); v.paste(ims[0],(16,16)); v.paste(ims[1],(992,16)); v.save(UIT+'huacasa_scene.png')
    # fake-out: stil, ogen flikkeren, beving
    fr=[ims[0]]; du=[1400]
    for k,d in ((1,120),(0,180),(1,90),(0,240)): fr.append(ims[k]); du.append(d)
    for k in range(8): fr.append(Image.fromarray(np.roll(np.array(ims[1]),[4,-4][k%2],1))); du.append(60)
    fr.append(ims[1]); du.append(1600)
    fr[0].save(UIT+'huacasa_wakker.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
