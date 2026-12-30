# r8 = r7 + (1) voeten als gespreide voetjes met twee teentjes die schuin naar buiten wijzen en een ingekeepte onderkant
# (vorm uit het model: wortelvoet met inkeping in het midden; geen plat stuk > 3 px), overgang rood -> aarde als
# trapje (rafelig) i.p.v. rechte rand; (2) achterste linkerpoot L3 schuiner (Jordi: helling ±-0,15 tot -0,2; gekozen -0,16 zodat de voet vrij blijft van L2 px/rij, knie op zijn plek).
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R7=np.load(os.path.join(D,'r7_idx.npy')); I=R7.copy()
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
PAT={'D':{3:[11,12,14],4:[11,11,12,14]},'K':{3:[13,13,14],4:[13,13,13,14]}}
# ---- 2 L3: knie blijft (rij 34-36), onderpoot rij 37-54 opnieuw
I[37:58,20:30]=0
L3=[]
for y in range(37,54):      # verre voet 1 rij hoger dan de voorpoten (perspectief, en vrij van L2)
    c=24.9-0.16*(y-37); w=3 if y<50 else 4
    r=int(np.floor(c+1+0.5)); l=r-w+1; g='D' if y<45 else 'K'   # rechterrand volgt de helling, verbreding naar buiten (links)
    I[y,l:l+w]=PAT[g][w]; L3.append((y,l,w))
# ---- 1a overgang rood -> aarde rafelig: in de eerste aarderij blijft links de rode selout (3); in de laatste rode rij
#      wordt de pixel voor de zwarte rand aarde (9) met donkerbruine rand (10): schuine grens zoals de vlekken in het model
for x0,x1 in ((3,14),(12,21),(38,46),(52,62)):
    for y in range(37,60):
        r=[x for x in range(x0,x1) if I[y,x]]; rn=[x for x in range(x0,x1) if I[y+1,x]]
        if not r or not rn: continue
        rood=any(I[y,x] in (1,2,3) for x in r); aarde=all(I[y+1,x] in (8,9,10) for x in rn)
        if rood and aarde:
            I[y+1,rn[0]]=3                      # rood loopt links 1 rij verder door
            I[y,r[-2]]=9; I[y,r[-1]]=10          # rechts begint de aarde 1 rij eerder
            break
# ---- 1b voeten
def voet(yb,l,w,sL,sR,donker,wis,xmin=0):
    xa,xb,ya,yb2=wis
    for y in range(ya,yb2+1):
        for x in range(xa,xb+1):
            if y>yb: I[y,x]=0
    m=l+(w-1)//2                                  # inkeping onder het midden van de poot
    rij={yb+1:[(l-1,l+w)],
         yb+2:[(l-1-(sL+1)//2,l+w+(sR+1)//2)],
         yb+3:[(l-sL,m-1),(m+2,l+w-1+sR)],
         yb+4:[(l-sL-1,l-sL),(l+w+sR-2,l+w+sR)]}
    M=np.zeros((64,64),bool)
    for y,segs in rij.items():
        if y>63: continue
        for a,b in segs: M[y,max(a,0):min(b,63)+1]=True
    M[:,:xmin]=False      # verre voet niet tegen de voorpoot aan (1 px lucht)
    lijn,sel,vul,glans=(14,13,13,13) if donker else (10,9,9,8)
    for y in range(yb+1,64):
        for x in range(64):
            if not M[y,x]: continue
            onder=y==63 or not M[y+1,x]; rechts=x==63 or not M[y,x+1]; links=x==0 or not M[y,x-1]
            if onder or rechts: I[y,x]=lijn
            elif links: I[y,x]=sel
            else: I[y,x]=glans if (x>0 and M[y,x-1] and (x<2 or not M[y,x-2])) else vul
    return M
V={}
V['L1']=voet(56,4,4,3,2,False,(0,11,57,61))
V['L2']=voet(55,14,4,2,2,False,(10,20,56,59))
y,l,w=L3[-1]; V["L3"]=voet(y,l,w,1,1,True,(19,29,54,58),xmin=20)
V['L4']=voet(59,42,4,3,3,False,(37,49,60,63))
V['L5']=voet(55,48,4,1,3,True,(46,55,56,58),xmin=47)
V['L6']=voet(56,57,3,2,4,False,(53,63,57,61))
np.save(os.path.join(D,'sprite_idx.npy'),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p_ in PAL for v in p_]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite.png'),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_8x.png'))
d=I!=R7; print('t.o.v. r7: rij<=33 %d (moet 0), poten %d, kleuren %d'%(d[:34].sum(),d[34:].sum(),len(set(I[I>0].ravel()))))
for y in range(34,64): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(64)))
