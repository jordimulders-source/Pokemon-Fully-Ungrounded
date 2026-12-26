"""Vel met alle gebouwen en beelden, plus schermen van 240x160 zoals de speler ze ziet (los beeld, nog geen kaart).
python3 tools/concept/kaarten/pokegebouwen_vel.py <map met af/>"""
import sys,numpy as np
from PIL import Image,ImageDraw
D=sys.argv[1]; T=lambda n:Image.open(f'{D}/af/{n}.png')
P=Image.open('graphics/object_events/pics/people/brendan/walking.png').convert('RGBA').crop((0,0,16,32)); a=np.array(P); a[(a==a[0,0]).all(-1)]=0; P=Image.fromarray(a)
P2=Image.open('graphics/object_events/pics/people/brendan/walking.png').convert('RGBA').crop((16,0,32,32)); a=np.array(P2); a[(a==a[0,0]).all(-1)]=0; P2=Image.fromarray(a)
def grond(w,h,K,seed=1):
    r=np.random.RandomState(seed); a=np.zeros((h,w,3),np.uint8); a[:]=K[0]; c=np.zeros((32,32),int)
    for x,y in r.randint(0,30,(16,2)): c[y,x]=1; c[(y+1)%32,(x+1)%32]=1; c[y,(x+2)%32]=1; c[(y+1)%32,x]=2
    c=np.tile(c,(h//32+1,w//32+1))[:h,:w]; a[c==1]=K[1]; a[c==2]=K[2]; return Image.fromarray(a)
GR=((144,200,112),(120,184,96),(168,216,128)); ZO=((240,240,240),(216,216,224),(248,248,248)); ZA=((232,208,152),(216,184,128),(240,224,176)); RO=((176,160,152),(152,136,136),(192,176,168)); SN=((224,232,240),(200,216,232),(240,248,248)); ST=((200,192,176),(176,168,152),(216,208,192))
def schaduw(v,o,x,y):
    m=np.array(o)[...,3]>0; h=6; a=np.array(v); k=np.zeros(a.shape[:2],bool)
    for i in range(1,h): X,Y=x+i,y; q=np.zeros_like(k); q[Y:Y+o.height,X:X+o.width]=m[:q.shape[0]-Y,:q.shape[1]-X]; k|=q
    b=np.zeros_like(k); b[y+o.height-46:y+o.height]=True; k&=b; a[k]=(a[k]*.74).astype(np.uint8); return Image.fromarray(a)
def tegel(n,K,w,h):
    v=grond(w,h,K); o=T(n); x,y=(w-o.width)//2,h-o.height-6; v=schaduw(v,o,x,y); v.paste(o,(x,y),o); v.paste(P,(min(x+o.width-6,w-20),h-38),P); return v
def vel(rijen,uit,w,h,z=2):
    g=8; W=max(len(r) for r in rijen)*(w+g)+g; V=Image.new('RGB',(W,len(rijen)*(h+g)+g),(72,72,84))
    for j,r in enumerate(rijen):
        for i,(n,K) in enumerate(r): V.paste(tegel(n,K,w,h),(g+i*(w+g),g+j*(h+g)))
    V.resize((V.width*z,V.height*z),0).save(uit)
vel([[('gengas',RO),('sipmate',GR),('salticonda',ZO),('djrotom',ST)],[('ludicolo',ZA),('blobble',SN),('starmie',GR),('glyptitan',ZA)]],f'{D}/gebouwen_vel.png',256,220)
vel([[('baltoy',GR),('claydol',GR),('baltoy_groot',GR),('claydol_kolos',GR)],[('baltoy_oud',GR),('claydol_oud',GR),('baltoy_groot_oud',GR),('claydol_kolos_oud',GR)]],f'{D}/standbeelden_vel.png',244,190)
# schermen: speler staat voor de deur, camera zoals in de game (speler op 7,5 van links; 5 cellen boven, 4 onder)
def scherm(n,K):
    v=grond(480,480,K); o=T(n); x,y=(480-o.width)//2,320-o.height; v=schaduw(v,o,x,y); v.paste(o,(x,y),o); px,py=232,304; v.paste(P2,(px,py),P2); return v.crop((px+8-120,py+24-88,px+8+120,py+24+72))
V=Image.new('RGB',(4*248+8,2*168+8),(24,24,32))
for i,(n,K) in enumerate((('gengas',RO),('sipmate',GR),('salticonda',ZO),('djrotom',ST),('ludicolo',ZA),('blobble',SN),('starmie',GR),('glyptitan',ZA))): V.paste(scherm(n,K),(8+i%4*248,8+i//4*168))
V.resize((V.width*2,V.height*2),0).save(f'{D}/schermen.png')
