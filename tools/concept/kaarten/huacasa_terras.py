"""Huacasa overworld r7: naar Jordi's foto (terrassen in een bocht met gras, ruw stapelwerk, dakloze huisjes).
Kijker staat er recht voor en kijkt er van bovenaf op. Voorgebouw met gezicht = huacasa_bouw.py."""
import huacasa_bouw as B
from huacasa_bouw import *
A=B.A; BOCHT=9; GROEN=[2]                         # 0 = mos zoals op de gevechtssprite, 1 = iets meer, 2 = grasterrassen (r7)
S=[None]            # None = terrasbocht, getal = vaste verschuiving
def dy(x): return int(round(BOCHT*((x-75.5)/72)**2)) if S[0] is None else S[0]
def p(x,y,t):
    y-=dy(x)
    if 0<=x<W and 0<=y<HH: A[y,x]=O[max(0,min(7,t))]
def k(x,y,i):
    y-=dy(x)
    if 0<=x<W and 0<=y<HH: A[y,x]=i
B.p=p; B.k=k
def pirca(x0,x1,y0,y1,basis,seed,vorm=None,cw=8,ch=6,zij=6):
    """ruw stapelwerk: ongelijke stenen in losse lagen, licht linksboven, voeg rechtsonder"""
    r=random.Random(seed); P_=[]
    for j in range((y1-y0)//ch+3):
        x=x0-cw+r.randrange(cw)
        while x<x1+cw: P_.append((x,y0+(j-.5)*ch+r.choice((-1,0,0,1)),r.choice((0,0,0,1,1,-1)))); x+=r.randrange(cw-3,cw+4)
    P_=np.array(P_); C_={}
    def n(x,y):
        if (x,y) not in C_: C_[x,y]=int(((P_[:,0]-x)**2+((P_[:,1]-y)*1.55)**2).argmin())
        return C_[x,y]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if vorm and not vorm(x,y): continue
            q=n(x,y); t=basis+int(P_[q,2])
            if n(x+1,y)!=q or n(x,y+1)!=q: t=basis+3 if n(x,y+1)!=q else basis+2
            elif n(x-1,y)!=q or n(x,y-1)!=q: t-=1
            if zij: t+= -1 if x-x0<zij else 1 if x1-x<zij else 0
            p(x,y,t)
def rond(x,x0,x1,R=9):
    a=max(0,R-(x-x0),R-(x1-x)); return int(round(R-math.sqrt(max(0,R*R-a*a))))
def gras(x0,x1,y0,y1,seed,R=0):
    r=random.Random(seed)
    if GROEN[0]<2:                                                   # stenen terras, van bovenaf in het licht
        b=lambda x:y0+(rond(x,x0,x1,R) if R else 0)
        pirca(x0,x1,y0,y1,1,seed+90,lambda x,y:y>=b(x),14,7,0)
        for x in range(x0,x1+1): p(x,y1-1,3)
        for x in range(x0,x1+1):
            for i,t in enumerate((5,3,3,2)): p(x,b(x)+i,t)
        for _ in range((1,4)[GROEN[0]]):                             # plukken mos
            cx,cy,w=r.randrange(x0+4,x1-4),r.randrange(y0+5,y1+1),r.randrange(4,(6,10)[GROEN[0]])
            for y in range(cy-3,cy+3):
                for x in range(cx-w,cx+w+1):
                    d=((x-cx)/w)**2+((y-cy)/2.6)**2+r.random()*.35
                    if d<1 and x0<=x<=x1 and b(x)+3<y<=y1: k(x,y,8 if d<.6 else 9)
        return
    for x in range(x0,x1+1):
        b=y0+(rond(x,x0,x1,R) if R else 0)
        for y in range(b,y1+1): k(x,y,13 if y==b else 9 if y<b+3 else 8)
    for _ in range((x1-x0)*(y1-y0)//20):
        x,y=r.randrange(x0+1,x1-2),r.randrange(y0+3,y1); 
        if R and (rond(x,x0,x1,R)+y0+2>y or rond(x+2,x0,x1,R)+y0+2>y): continue
        k(x,y,9); k(x+1,y+1 if y<y1-1 else y,9); k(x+2,y,9)
def terras(x0,x1,yd,yw,yb,seed):
    """grasstrook van bovenaf, ongelijke stenen rand, ruwe muur die onderaan iets uitloopt"""
    lo=lambda y:(yb-y)//7; r=random.Random(seed)
    pirca(x0-2,x1+2,yw,yb,2,seed,lambda x,y:x0-2+lo(y)<=x<=x1+2-lo(y))
    for y in range(yw,yb+1): p(x0-3+lo(y),y,6); p(x1+3-lo(y),y,6)
    gras(x0,x1,yd,yw-3,seed,9)
    for y in range(yd+9,yw): p(x0-1,y,5); p(x1+1,y,5)
    x=x0
    while x<=x1:                                                     # randstenen, elk net anders
        w=min(r.randrange(4,8),x1-x+1); h=r.choice((0,0,1))
        for i in range(w):
            for j in range(-3-h,1): p(x+i,yw+j,3 if i==w-1 else 0 if j<-1 else 1)
            p(x+i,yw+1,5)
        x+=w
    for i in range((r.randrange(1,3),r.randrange(4,6),r.randrange(7,10))[GROEN[0]]):                               # gras dat over de rand hangt
        a=r.randrange(x0+2,x1-6)
        for i in range(r.randrange(3,6)+(4 if GROEN[0]<2 else 0)): 
            for j in range(-2,r.randrange(1,4)): k(a+i,yw+j,8 if j<0 else 9 if j<2 else 13)
def ruine(x0,x1,yt,yb,D=11,raam=True,seed=3):
    """dakloos huisje: je kijkt over de voorgevel heen naar binnen; geen daklijst"""
    S[0]=None; S[0]=dy((x0+x1)//2); r=random.Random(seed); c=(x0+x1)/2; hw=(x1-x0)/2; e=yb-int((yb-yt)*.4)
    J=[r.choice((0,0,1)) for _ in range(W)]
    top=lambda x:int(round(yt+max(0,abs(x-c)-1.5)*(e-yt)/(hw-1.5)))//2*2+J[x//3]
    for y in range(e-3,yb+1):                                        # slagschaduw op het gras
        for x in range(x1+1,x1+6):
            if y>e+(x-x1)*1.3 and 0<=y-S[0]<HH and x<W:
                v=A[y-S[0],x]
                if v in(8,9): k(x,y,9 if v==8 else 13)
                elif GROEN[0]<2 and v in O: p(x,y,O.index(v)+2)
    for y in range(e-D,yb): 
        for x in range(x0,x1+1): p(x,y,6)
    for y in range(e+3,yb):
        for x in range(x0+3,x1-2): k(x,y,13) if GROEN[0]==2 else p(x,y,5)
    pirca(x0,x1,yt-D,e+1,2,seed+50,lambda x,y:top(x)-D<=y<=top(x)-D+7,6,5,0)       # binnenkant achtergevel
    for x in range(x0,x1+1): p(x,top(x)-D,1); p(x,top(x)-D+1,2); p(x,top(x)-D-1,6)
    for a,t in ((x0,0),(x1-2,1)):                                    # bovenkant zijmuren
        for y in range(e-D+1,e+4):
            for i in range(3): p(a+i,y,t+(2 if (y+i//2)%4==0 else 0)+(i==2))
    pirca(x0,x1,yt,yb,1,seed,lambda x,y:y>=top(x),7,5,0)
    for x in range(x0,x1+1):
        q=top(x); p(x,q-1,6); p(x,q,0); p(x,q+1,0 if (x//4)%3 else 1); p(x,yb+1,5)
    for y in range(e-D,yb+1): p(x0-1,y,6); p(x1+1,y,6)
    for y in range(e,yb+1): p(x1,y,3); p(x0,y,0)
    if raam:
        m=int(c); yy=e-1
        for y in range(yy,yy+6):
            for x in range(m-1,m+3): p(x,y,7 if x>m-1 and y>yy else 6)
        for x in range(m-2,m+4): p(x,yy-1,0); p(x,yy+6,1)
    S[0]=None
def muurtje(x0,x1,y0,yb,seed):
    S[0]=None; S[0]=dy((x0+x1)//2); r=random.Random(seed); T_=[r.choice((0,1,3,4)) for _ in range(40)]
    pirca(x0,x1,y0,yb,1,seed,lambda x,y:y>=y0+T_[(x-x0)//4],7,5,0)
    for x in range(x0,x1+1):
        q=y0+T_[(x-x0)//4]; p(x,q-1,6); p(x,q,0); p(x,q+1,0); p(x,q+2,3); p(x,yb+1,5)
    for y in range(y0+T_[0],yb+1): p(x0-1,y,6)
    for y in range(y0+T_[(x1-x0)//4],yb+1): p(x1+1,y,6)
    S[0]=None
def bouw(wakker):
    global BOCHT
    A[:]=0; BOCHT=9
    terras(43,108,19,34,46,4); ruine(47,68,16,30,9,False,5); ruine(82,104,14,30,9,False,8)
    terras(28,123,45,61,75,9); ruine(35,56,40,57,11,True,6); muurtje(74,97,48,57,13); 
    terras(14,137,75,92,109,14); ruine(19,43,65,87,13,True,12); ruine(107,131,63,87,13,True,21)
    if GROEN[0]<2: mos(117,92,10,4); BOCHT=4                        # voorste rij rechter (Jordi)
    terras(3,148,109 if BOCHT==9 else 105,125,145,31)
    if GROEN[0]<2:                                                  # grote pluk rechts, kleine links, zoals de sprite
        for x,y,n,q in ((114,125,27,9),(9,125,10,3)): mos(x,y,n,q)
    S[0]=0; voorgebouw(wakker); S[0]=None
    al=A>0; q=np.pad(al,1); b=al&~(q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]); A[b]=1
    return A.copy()
# voorgebouw: zelfde code als r5/r6, zonder terrassen; muren in ruw stapelwerk
import inspect,textwrap
src=inspect.getsource(B.bouw); a=src.index("    # voorgebouw"); b=src.index("    # omtrek")
src="def voorgebouw(wakker):\n"+src[a:b]
src=src.replace("stenen(48,103,94,145,1,8,17);","pirca(48,103,94,145,1,17,None,10,8,5);").replace("stenen(44,107,88,93,1,6,23,None,4,12,17)","pirca(44,107,88,93,1,23,None,12,7,4)").replace("dek(45,106,75,86,40)","gras(45,106,75,85,40)").replace("mos(78,88,19,7); mos(46,88,7,4)","mos(80,88,15,7); mos(47,88,6,4)")
from huacasa_bouw import rh,schaduw,mos
exec(src)
if __name__=='__main__':
    P=pal(); U=D+'overworld/r9/'; H.UIT=U; T=[]
    for g,n in ((0,'A_mos_als_sprite'),(1,'B_iets_meer_mos')):
        GROEN[0]=g; u=[bouw(0),bouw(1)]; bewaar(u[0],P,n+'_slaapt'); bewaar(u[1],P,n+'_wakker'); print(n,len(np.unique(u[1]))-1,'kleuren')
        ims=[Image.fromarray(scene(z,P,deur=True).a).convert('RGB').resize((960,640),0) for z in u]; T.append(ims[1])
        fr=[ims[0]]; du=[1400]
        for i,d in ((1,120),(0,180),(1,90),(0,240)): fr.append(ims[i]); du.append(d)
        for i in range(8): fr.append(Image.fromarray(np.roll(np.array(ims[1]),[4,-4][i%2],1))); du.append(60)
        fr.append(ims[1]); du.append(1600); fr[0].save(U+n+'.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
    v=Image.new('RGB',(960*2+48+440,640+72),(32,30,48)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
    b=np.array(Image.open(D+'af/huacasa.png').convert('RGBA')); b[np.array(Image.open(D+'af/huacasa.png'))==0]=0; b=Image.fromarray(b).resize((384,384),0)
    v.paste(GRAS[1],(16,56,440,696)); v.paste(b,(36,184),b); d.text((16,12),'Gevechtssprite',font=f,fill=(248,240,216))
    for i,(im,t) in enumerate(zip(T,('A. Mos zoals op de sprite','B. Iets meer mos'))): v.paste(im,(456+i*976,56)); d.text((456+i*976,12),t,font=f,fill=(248,240,216))
    v.save(U+'huacasa_AB.png')
