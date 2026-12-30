# Stap 3: klassenkaart (64x64) verkleinen met oppervlakte-stemming.
# Regels: pixel is dekkend als >=50% van de voetafdruk dekkend is; kleur = gewogen meerderheid,
# met voorrang (gewicht x2) voor kleine kenmerken: wit (3), paars (11,12), oogzwart in het gezicht wordt niet bevoordeeld;
# op de silhouetrand wint de omlijning (15) als die >=25% van de voetafdruk is.
import numpy as np, sys
from PIL import Image
I=np.load('klassen.npy')
PAL=[tuple(map(int,l.split())) for l in open('../../../../../../graphics/pokemon/icon_palettes/pal5.pal').read().split('\n')[3:19]]
BOOST={3:2.0,11:2.0,12:2.0}
def reduce(s,ox=0.0,oy=0.0):
  ys,xs=np.where(I>0); x0,y0=xs.min()+ox,ys.min()+oy
  W=int(np.ceil((xs.max()+1-x0)*s)); H=int(np.ceil((ys.max()+1-y0)*s))
  out=np.zeros((H,W),int); f=1/s
  for ty in range(H):
    for tx in range(W):
      sx0,sx1=x0+tx*f,x0+(tx+1)*f; sy0,sy1=y0+ty*f,y0+(ty+1)*f
      w={}
      for y in range(int(np.floor(sy0)),int(np.ceil(sy1))):
        for x in range(int(np.floor(sx0)),int(np.ceil(sx1))):
          ov=(min(sx1,x+1)-max(sx0,x))*(min(sy1,y+1)-max(sy0,y))
          if ov<=0: continue
          c=I[y,x] if 0<=y<64 and 0<=x<64 else 0
          w[c]=w.get(c,0)+ov
      tot=sum(w.values()); tr=w.pop(0,0)
      if tr/tot>=0.5 or not w: continue
      if tr>0 and w.get(15,0)/tot>=0.25: out[ty,tx]=15; continue
      out[ty,tx]=max(w,key=lambda c:w[c]*BOOST.get(c,1))
  return out
def save(o,fn):
  im=Image.new('P',(o.shape[1],o.shape[0])); im.putpalette(sum(PAL,())); im.putdata(o.flatten().tolist()); im.save(fn); return im
if __name__=='__main__':
  tiles=[]
  for s in (0.5,0.55,0.6):
    for ox,oy in ((0,0),(0.5,0.5),(1,0),(0,1)):
      o=reduce(s,ox,oy); tiles.append(((s,ox,oy),o))
  W=Image.new('RGB',(4*36*6,3*36*6),(98,156,131))
  for i,(k,o) in enumerate(tiles):
    im=save(o,'/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/8ca737cc-3527-50b0-a6f0-c3dc64ffef6e/scratchpad/t.png').convert('RGBA'); im=Image.open('/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/8ca737cc-3527-50b0-a6f0-c3dc64ffef6e/scratchpad/t.png').convert('RGB').resize((o.shape[1]*6,o.shape[0]*6),0)
    W.paste(im,((i%4)*216+4,(i//4)*216+4))
  W.save(sys.argv[1]); np.save('varianten.npy',np.array([t[1] for t in tiles],dtype=object),allow_pickle=True)
  print([t[0] for t in tiles])
