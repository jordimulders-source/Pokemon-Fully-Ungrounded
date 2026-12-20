import re,os,glob,numpy as np
from PIL import Image
def opp(p,front=False):
    im=Image.open(p)
    if front: im=im.crop((0,0,64,64))
    a=np.array(im); 
    if a.ndim==3: a=a[...,3] if a.shape[2]==4 else a.sum(2)
    return int((a>0).sum()), int((a>0).any(1).sum())
# referentie gen 1-3 (vanilla, map graphics/pokemon/<naam>/ met front.png of anim_front.png)
ref=[]
for d in sorted(glob.glob('graphics/pokemon/*/')):
    f=d+'anim_front.png'; b=d+'back.png'
    if os.path.exists(f) and os.path.exists(b):
        ref.append((d.split('/')[-2],opp(b)[0]/max(1,opp(f,True)[0])))
NAMEN=open('docs/concept/NAMEN.md').read()
rows=re.findall(r'^\| "?([^"|]+?)"? \| ([^|]+) \| ([^|]+) \| `([^`]+)` \|',NAMEN,re.M)
uit=[]
for naam,typ,wat,pad in rows:
    stam=os.path.basename(pad)[:-4]
    d=f'graphics/pokemon/{stam}/'
    if not os.path.exists(d+'back.png'): 
        # regional: graphics/pokemon/<basis>/hoenn? zoek
        c=glob.glob(f'graphics/pokemon/*/{stam}*') 
        uit.append((naam,wat,None,None,None)); continue
    fo,fh=opp(d+'anim_front.png',True); bo,bh=opp(d+'back.png')
    uit.append((naam,wat.strip(),bo/fo,fh,bh))
import json; json.dump({'ref':ref,'fu':uit},open('/tmp/claude-0/s/500676600466/scratchpad/rug/meet.json','w'))
r=sorted(x for _,x in ref); n=len(r)
print('ref n',n,'p10 %.2f p25 %.2f med %.2f'%(r[n//10],r[n//4],r[n//2]))
for u in sorted([u for u in uit if u[2] is not None],key=lambda u:u[2])[:25]: print('%-22s %.2f  fronthoogte %d rughoogte %d   %s'%(u[0],u[2],u[3],u[4],u[1]))
print('geen rug gevonden:',[u[0] for u in uit if u[2] is None])
