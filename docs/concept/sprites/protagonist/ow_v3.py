"""Overworld v3 (22 dec): vak 32x32, geen kolommen weg, alleen dubbele rijen weg; elk trapje van schouder/arm blijft."""
import numpy as np, sys
from PIL import Image, ImageDraw
sys.argv=['x']; sys.path.insert(0,'docs/concept/sprites/protagonist')
import ow_omzet as O
D=O.D; s=8
# lang = zo min mogelijk weg; kort = zo dicht mogelijk bij Emerald (20-21) zonder een trapje te raken
R={'v1':([2,4,14,22],[2,4,6,14,18,22]),'m2':([2,4,12,18,25],[2,3,4,12,18,22,24,25]),'m2b':([2,4,5,8,14,25],[2,3,4,5,8,14,22,24,26])}
W=Image.new('RGB',(4*62*s,3*33*s),'white')
def plak(a,x,y): W.paste(Image.fromarray(a.astype(np.uint8)).resize((a.shape[1]*s,a.shape[0]*s),0),(x*s,y*s))
for j,(n,rr) in enumerate(R.items()):
    b,_,C,P=O.K[n]; b=np.concatenate(b,1) if isinstance(b,list) else b
    if n=='m2b': P=O.K['m2b_huid'][3]; C=np.vstack([[255,255,255],P])
    y=j*33; g0=C[b]; plak(g0,0,y+max(0,31-len(b)))
    for v,rw in enumerate(rr):
        fs=[]
        for i in range(3):
            g=b[:,i*20:i*20+20]; w=np.where((g>0).any(0))[0].max()+1; q=np.delete(g[:,:w],rw,0); h=len(q)
            o=np.zeros((32,32),int); x=(32-w)//2; o[31-h:31,x:x+w]=q; fs.append(o)
        F=np.concatenate(fs,1); im=Image.fromarray(F.astype(np.uint8),'P'); im.putpalette(([255,0,255]+P.flatten().tolist()+[0]*768)[:768]); im.save(D+n+'_v3_'+('lang','kort')[v]+'.png',bits=4)
        print(n,('lang','kort')[v],'hoog',h,'breed',np.where((fs[0]>0).any(0))[0].size)
        for i in range(3): plak(C[fs[i]][:,6:26],62*(v+1)+i*19,y)
    e=O.em('flannery' if n=='v1' else 'norman')
    for i in range(3): plak(e[:,i*16:i*16+16],62*3+4+i*18,y)
W.save(D+'vel_v3.png')
