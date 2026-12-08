# Lijst van rechte stukken >= 4 px in de buitenomtrek (verticaal: randpixels met leeg links of rechts in dezelfde kolom;
# horizontaal: randpixels met leeg boven of onder in dezelfde rij).
import numpy as np, os, sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I=np.load(os.path.join(D,sys.argv[1] if len(sys.argv)>1 else 'sprite_idx.npy')); F=I>0
def leeg(y,x): return not(0<=y<64 and 0<=x<64) or not F[y,x]
uit=[]
for kant,(dy,dx) in (('links',(0,-1)),('rechts',(0,1))):
    for x in range(64):
        y=0
        while y<64:
            if F[y,x] and leeg(y+dy,x+dx):
                s=y
                while y+1<64 and F[y+1,x] and leeg(y+1+dy,x+dx): y+=1
                if y-s+1>=4: uit.append((y-s+1,'verticaal %s x%d rij %d-%d'%(kant,x,s,y)))
            y+=1
for kant,(dy,dx) in (('boven',(-1,0)),('onder',(1,0))):
    for y in range(64):
        x=0
        while x<64:
            if F[y,x] and leeg(y+dy,x+dx):
                s=x
                while x+1<64 and F[y,x+1] and leeg(y+dy,x+1+dx): x+=1
                if x-s+1>=4: uit.append((x-s+1,'horizontaal %s rij %d x %d-%d'%(kant,y,s,x)))
            x+=1
for n,t in sorted(uit,reverse=True): print('%2d px  %s'%(n,t))
