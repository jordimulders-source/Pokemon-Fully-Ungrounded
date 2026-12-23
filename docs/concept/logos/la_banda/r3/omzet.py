"""Knipt de vier logo's uit gemini_r3.png en zet ze om naar 128/64/32/16 px, alleen zwart, wit, rood (+ doorzichtig)."""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); im=Image.open(H+'/gemini_r3.png').convert('RGB'); a=np.asarray(im).astype(int)
C=np.array([[214,217,224],[0,0,0],[255,255,255],[216,30,32]])
def om(i,n):
    x0,y0=(36,549-40)[i%2] if 0 else (76 if i%2==0 else 549),(82 if i<2 else 543)
    b=a[y0:y0+400,x0:x0+400]; idx=((b[:,:,None]-C)**2).sum(-1).argmin(-1)
    # licht buiten de kop = doorzichtig: alleen wit binnen de kop houden
    m=Image.fromarray(np.where((idx==1)|(idx==3),255,0).astype('uint8')); m=Image.frombytes('L',m.size,m.tobytes()); ImageDraw.floodfill(m,(0,0),128); buiten=np.asarray(m)==128
    idx[buiten]=0; idx[(~buiten)&(idx==0)]=2
    e=np.stack([np.asarray(Image.fromarray(((idx==k)*255).astype('uint8')).resize((n,n),Image.BOX)) for k in range(4)],-1).argmax(-1)
    o=np.zeros((n,n,4),'uint8'); o[...,:3]=C[e]; o[e>0,3]=255; o[e==1,:3]=(16,16,20); o[e==0]=0; return Image.fromarray(o)
if __name__=='__main__':
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',26); W=Image.new('RGB',(1300,1100),'#9aa0ac'); d=ImageDraw.Draw(W); L=['links boven','rechts boven','links onder','rechts onder']
    for i in range(4):
        x=20+i*320; d.text((x,12),L[i],'black',font=f); y=50
        for n,s in((128,2),(64,4),(32,8),(16,8)):
            k=om(i,n); k.save(f'{H}/{i+1}_{n}.png'); bg=Image.new('RGBA',(n,n),'#c8202a' if n==64 else '#eceae4'); 
            if n==64:
                p=k.load(); q=[(x_,y_) for x_ in range(n) for y_ in range(n) if p[x_,y_][:3]==(216,30,32) and p[x_,y_][3]]
            bg=Image.new('RGBA',(n,n),'#eceae4'); bg.alpha_composite(k); W.paste(bg.resize((n*s,n*s),0).convert('RGB'),(x,y)); d.text((x+262,y+2),str(n),'black',font=f); y+=n*s+10
    W.save(H+'/vel.png')
