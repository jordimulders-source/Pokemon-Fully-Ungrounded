# Rugsprites uit de werkbank (status af) -> 64x64 in het frontpalet, onderkant op y 63.
# python3 bouw.py (vanuit rug_af). Invoer: gemini/<stam>.png (Jordi's goedgekeurde Gemini-beeld),
# nat/<stam>.png (gereedschap/natief.py). Uit: <stam>.png (geindexeerd, kleur 0 transparant) + 8x/<stam>.png.
import re, numpy as np
from PIL import Image
from scipy import ndimage
SP='../../'
NAMEN=open('../../../NAMEN.md').read()
KNIP={'purrpillar':46}   # Jordi: "degene waar het meest is geknipt" -> bovenste 46 rijen
SOORTEN=sys_args=None
import sys
soorten=sys.argv[1:] or sorted(f[:-4] for f in __import__('os').listdir('nat'))
for s in soorten:
    f=re.findall(r'`([^`]+af/'+s+r'\.png)`',NAMEN)[0]
    fr=Image.open(SP+f)
    if fr.mode!='P': fr=fr.quantize(16)
    pal=fr.getpalette()[:48]; front=np.array(fr)
    used=sorted(set(np.unique(front))-{0})
    a=np.array(Image.open('nat/%s.png'%s).convert('RGB')).astype(int)
    wit=a.min(2)>225
    # achtergrond = wit dat de rand raakt + ingesloten witte gaten groter dan 8 px (tussen poten e.d.)
    lab,n=ndimage.label(wit); bg=np.zeros_like(wit)
    for k in range(1,n+1):
        m=lab==k; ys,xs=np.where(m)
        if ys.min()==0 or xs.min()==0 or ys.max()==a.shape[0]-1 or xs.max()==a.shape[1]-1 or m.sum()>8: bg|=m
    P=np.array(pal).reshape(-1,3)[used]
    idx=np.array(used)[((a[:,:,None,:]-P[None,None])**2).sum(3).argmin(2)]; idx[bg]=0
    # losse snippers (< 6 px) weg
    lab,n=ndimage.label(idx>0,structure=np.ones((3,3)))
    if n>1:
        sz=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
        for k in range(1,n+1):
            if sz[k-1]<6: idx[lab==k]=0
    ys,xs=np.where(idx>0)
    if s in KNIP: idx[ys.min()+KNIP[s]:]=0; ys,xs=np.where(idx>0)
    dy=63-ys.max(); dx=0
    if xs.min()<0 or xs.max()>63: dx=(64-(xs.max()-xs.min()+1))//2-xs.min()
    out=np.zeros((64,64),int)
    for y,x in zip(ys,xs):
        if 0<=y+dy<64 and 0<=x+dx<64: out[y+dy,x+dx]=idx[y,x]
    im=Image.fromarray(out.astype('uint8'),'P'); im.putpalette(pal+[0]*(768-len(pal))); im.save('%s.png'%s,transparency=0)
    p=list(pal); p[0:3]=[255,255,255]; v=Image.fromarray(out.astype('uint8'),'P'); v.putpalette(p+[0]*(768-len(p)))
    __import__('os').makedirs('8x',exist_ok=True); v.convert('RGB').resize((512,512),Image.NEAREST).save('8x/%s.png'%s)
    print(s,'kleuren',len(set(np.unique(out))-{0}),'bbox y',ys.min()+dy,'-',63,'x',xs.min()+dx,'-',xs.max()+dx)
