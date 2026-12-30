"""Gemini-model van een gymleader -> 48x32 (voor, achter, opzij), elke modelpixel een gamepixel, 15 kleuren.
Uit de map gymleaders: python3 ow/omzet_r1.py"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
A=sys.argv[1:]; sys.argv=['omzet','hiker']; H=os.getcwd(); R=os.path.abspath('../../../..'); os.chdir(R); sys.path.insert(0,R+'/docs/concept/sprites/trainers_sielo')
import omzet as O
os.chdir(H)
N=A or 'salvador nieves ignacio amara siouxsie joaninha ray cosmo'.split()   # losse namen: alleen die, zonder vel
def vakken(a):
    """binnenranden van de drie grijze vakken"""
    g=(abs(a-a.mean(2,keepdims=True)).max(2)<14)&(a.mean(2)>150)&(a.mean(2)<225)
    def lijnen(v,n):
        k=np.nonzero(v>n)[0]; uit=[]
        for q in k:
            if uit and q-uit[-1][1]<=2: uit[-1][1]=q
            else: uit.append([q,q])
        return uit
    X=lijnen(g.sum(0),a.shape[0]*.6); Y=lijnen(g.sum(1),a.shape[1]*.6); return X,Y
uit={}
for n in N:
    a=np.array(Image.open(f'ow/r1/{n}_gemini.png').convert('RGB')).astype(float); X,Y=vakken(a)
    if len(X)!=6 or len(Y)!=2: print(n,a.shape,'LIJNEN',X,Y); continue
    V=[];M=[];fout=0
    for k in range(3):
        x0,x1=X[2*k][1]+1,X[2*k+1][0]; y0,y1=Y[0][1]+1,Y[1][0]; cx,cy=(x1-x0)/16,(y1-y0)/32; o=np.zeros((32,16,3))
        for y in range(32):
            for x in range(16):
                b=a[int(y0+(y+.28)*cy):int(y0+(y+.72)*cy)+1,int(x0+(x+.28)*cx):int(x0+(x+.72)*cx)+1].reshape(-1,3); o[y,x]=np.median(b,0); fout+=b.std(0).max()>25
        V.append(o); M.append(O.figuur(o))
    P=O.palet(np.concatenate([v[m] for v,m in zip(V,M)])); print(n,'cel %.1fx%.1f'%(cx,cy),'cellen met halve pixels',fout,end=' '); G=np.hstack([O.index(v,m,P) for v,m in zip(V,M)])
    if G[31].any(): G=np.vstack([G[1:],G[:1]*0])   # voeten op rij 30, zoals alle Emerald-leaders
    print('  hoog',[int(np.ptp(np.nonzero(G[:,k*16:k*16+16].any(1))[0])+1) for k in range(3)],'onder',[int(np.nonzero(G[:,k*16:k*16+16].any(1))[0].max()) for k in range(3)])
    O.bewaar(G,P,f'ow/r1/{n}.png'); uit[n]=1
if A: sys.exit()
def rgb(i,bg):
    k=np.array(i); r=np.array(i.convert('RGB')); r[k==0]=bg; return Image.fromarray(r)
bg=(150,200,140); s=7; W=Image.new('RGB',(4*(48*s+30)+10,2*(26*s+36)+2*(26*5+22)+40),(235,240,232)); d=ImageDraw.Draw(W)
for i,n in enumerate(uit):
    x,y=i%4*(48*s+30)+15,i//4*(26*s+36)+28; W.paste(rgb(Image.open(f'ow/r1/{n}.png'),bg).crop((0,6,48,32)).resize((48*s,26*s),0),(x,y)); d.text((x,y-18),n.capitalize(),fill=(0,0,0))
P='../../../../graphics/object_events/pics/people/'; y=2*(26*s+36)+24
E=[Image.open(f'ow/r1/{n}.png').crop((0,6,16,32)) for n in uit]; Q=[Image.open(P+q+'.png').crop((0,6,16,32)) for q in 'gym_leaders/brawly gym_leaders/flannery gym_leaders/norman gym_leaders/winona gym_leaders/juan gym_leaders/wattson elite_four/glacia steven'.split()]
z=5
for r,(t,L) in enumerate((('Sielo',E),('Echte Emerald',Q))):
    d.text((15,y+r*(26*z+22)-14),t,fill=(0,0,0))
    for i,q in enumerate(L): W.paste(rgb(q,bg).resize((16*z,26*z),0),(15+i*(16*z+90),y+r*(26*z+22)))
W.save('ow/vel_r1.png')
