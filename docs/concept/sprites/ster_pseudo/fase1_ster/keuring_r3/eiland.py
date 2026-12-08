from PIL import Image
import numpy as np, sys
s=np.array(Image.open(sys.argv[1])); H,W=s.shape
seen=np.zeros_like(s,bool)
for y in range(H):
  for x in range(W):
    c=s[y,x]
    if c==0 or seen[y,x]: continue
    st=[(y,x)];seen[y,x]=1;comp=[]
    while st:
      a,b=st.pop();comp.append((b,a))
      for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
        u,v=a+dy,b+dx
        if 0<=u<H and 0<=v<W and not seen[u,v] and s[u,v]==c: seen[u,v]=1;st.append((u,v))
    if len(comp)<3: print('kleur',c,len(comp),comp)
