"""Zoekt pixels die bij de handen uit het silhouet steken (hoogstens een buur, rij 21-29, buitenste kolommen), per frame, en vergelijkt met Emerald/FRLG. Uit de repo-root."""
import numpy as np, glob, os
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; G='graphics/object_events/pics/people/'; BG=(136,192,112)
def steek(p):
    a=np.array(Image.open(p))[:,:144]; L=[]
    for f in range(9):
        x=np.pad(a[:,f*16:f*16+16]>0,1); n=x[:-2,1:-1].astype(int)+x[2:,1:-1]+x[1:-1,:-2]+x[1:-1,2:]
        for y in range(21,30):
            c=np.nonzero(x[y+1,1:-1])[0]
            if len(c):
                for q in {c[0],c[-1]}:
                    if n[y,q]<=1: L.append((f,y,int(q)))
    return L
if __name__=='__main__':
    E=[]
    for p in glob.glob(G+'*.png'):
        i=Image.open(p)
        if i.mode=='P' and i.size[1]==32 and i.size[0]>=144: E.append((os.path.basename(p),steek(p)))
    st=[sum(f<3 for f,_,_ in l) for _,l in E]; lo=[sum(2<f<7 for f,_,_ in l) for _,l in E]; zi=[sum(f>6 for f,_,_ in l) for _,l in E]
    print(len(E),'Emerald: stil/lopen voor+achter/lopen opzij mediaan',np.median(st),np.median(lo),np.median(zi),'p90',np.percentile(lo,90),'| lopen verdeling',np.bincount(lo))
    K=['m1','m2','m3','m4','v1','v2','v3','v4','alien']; s=11; W=Image.new('RGB',(6*17*s+90,12*(15*s+6)),BG); d=ImageDraw.Draw(W); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
    for j,(n,p) in enumerate([('Lass',G+'lass.png'),('School',G+'school_kid_m.png'),('Brendan',G+'brendan/walking.png')]+[(k,B+f'af/{k}_overworld.png') for k in K]):
        L=steek(p); print(n,L); x=Image.open(p); a=np.array(x); c=np.array(x.convert('RGB')); c[a==0]=BG; d.text((4,j*(15*s+6)+60),n,font=ft,fill=(0,0,0))
        for q,f in enumerate((0,3,4,1,5,6)):
            X0,Y0=90+q*17*s,j*(15*s+6); W.paste(Image.fromarray(c[17:32,f*16:f*16+16]).resize((16*s,15*s),0),(X0,Y0))
            for g,y,u in L:
                if g==f: d.rectangle((X0+u*s,Y0+(y-17)*s,X0+u*s+s-1,Y0+(y-17)*s+s-1),outline=(255,0,255),width=2)
    W.save('/tmp/claude-0/s/143908401924/scratchpad/h.png')
