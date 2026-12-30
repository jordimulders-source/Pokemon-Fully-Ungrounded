import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from PIL import Image
from raster import vakken
B='docs/concept/sprites/'
def cel(p,cs,oy,ox):
    a=np.asarray(Image.open(p).convert('RGB')).astype(int);g,(y0,y1)=vakken(a);V=[]
    for (x0,x1),o in zip(g,ox):
        b=a[y0:y1,x0:x1];bg=np.median(b[:12].reshape(-1,3),0);n=int(np.ceil((x1-x0-o)/cs))+1;m=int(np.ceil((y1-y0-oy)/cs))+1
        G=np.zeros((m,n,4),'uint8')
        for j in range(m):
            for i in range(n):
                ya,yb=oy+(j-1)*cs,oy+j*cs;xa,xb=o+(i-1)*cs,o+i*cs
                q=b[max(0,int(ya+cs*.25)):max(0,int(yb-cs*.2)),max(0,int(xa+cs*.25)):max(0,int(xb-cs*.2))].reshape(-1,3)
                if not len(q): continue
                c=np.median(q,0)
                if np.abs(c-bg).max()>14 or (c.max()-c.min()>14): G[j,i]=(*c.astype(int),255)
        I=Image.fromarray(G);V.append(I)
    return V
def kleuren(V,n):
    px=np.concatenate([np.asarray(v).reshape(-1,4) for v in V]);px=px[px[:,3]>0][:,:3]
    im=Image.fromarray(px[None].astype('uint8')).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=3);P=np.array(im.getpalette()[:n*3]).reshape(-1,3)
    R=[]
    for v in V:
        a=np.asarray(v).copy();d=((a[...,None,:3].astype(int)-P)**2).sum(-1).argmin(-1);a[...,:3]=P[d];a[a[...,3]==0]=0;i=Image.fromarray(a);R.append(i.crop(i.getbbox()))
    return R
SET={'mamallpa':(9.0,5.5,(3.5,7.5,4.5)),'picapau':(14.4,14.0,(14.0,9.0+0,3.5)),'scrapstack':(16.32,15.5,(15.5,16.0,15.5))}
def alles(): return {k:kleuren(cel(B+k+'/overworld/gemini_r2.png',c,oy,ox),15) for k,(c,oy,ox) in SET.items()}
if __name__=='__main__':
    D=alles();W=Image.new('RGB',(1700,1130),(152,208,128));y=10
    for k,V in D.items():
        x=10;print(k,[v.size for v in V],len({c for v in V for c in v.getdata() if c[3]}))
        for v in V: g=v.resize((v.width*8,v.height*8),0);W.paste(g,(x,y),g);x+=g.width+30
        y+=max(v.height for v in V)*8+20
    f=Image.open(B+'regicosmo/af/regicosmo.png').convert('RGBA');print(f.size);g=f.resize((f.width*5,f.height*5),0);W.paste(g,(1300,10),g);W.save('/tmp/r2all.png')
    print(sorted(((n,c) for n,c in f.getcolors(999)),reverse=True))
