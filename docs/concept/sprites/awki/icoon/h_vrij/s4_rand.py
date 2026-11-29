# Stap 4: het model heeft rondom een zwarte omlijning; na verkleinen gaat die op de rand verloren.
# Herstel: elke dekkende pixel die aan transparant grenst (4-buren) wordt 15, behalve paars (punt van de kuif, in het model deels zonder lijn).
import numpy as np, sys
from PIL import Image
from s3_reductie import reduce, save
def rand(o):
  o=o.copy(); H,W=o.shape; p=np.pad(o,1)
  for y in range(H):
    for x in range(W):
      if o[y,x] and o[y,x] not in (11,12) and min(p[y,x+1],p[y+2,x+1],p[y+1,x],p[y+1,x+2])==0: o[y,x]=15
  return o
if __name__=='__main__':
  S=sys.argv[1]; res=[]
  for s in (0.6,0.65,0.7):
    for ox,oy in ((0,0),(0.5,0),(0,0.5),(0.5,0.5)):
      res.append(rand(reduce(s,ox,oy)))
  W=Image.new('RGB',(4*36*6,3*36*6),(98,156,131))
  for i,o in enumerate(res):
    im=save(o,S+'/t.png').convert('RGB').resize((o.shape[1]*6,o.shape[0]*6),0)
    W.paste(im,((i%4)*216+4,(i//4)*216+4))
  W.save(S+'/var2.png')
