"""Latina (v3_front_v4): kleurvarianten van broek en schoenen, zelfde pixels. python3 kleur_latina.py -> v3_kleur_<n>.png + vel_kleur_latina.png"""
import numpy as np, front as F
from PIL import Image,ImageDraw
im,_=F.zet('v3',4); a=np.array(im); P=np.array(im.getpalette()[:48]).reshape(16,3); o=F.cel('v3',4)
def na(c): return 1+int(((F.lab(P[1:].astype(float))-F.lab(np.array(c,float)))**2).sum(1).argmin())
# grijs/zwart (haar, bal) los van de broekkleuren houden
KO=na((47,47,48)); P[KO]=np.round(np.array((58,58,64))/255*31).astype(int)*255//31
gr=(a>0)&(o.max(2)<115)&(o.max(2)-o.min(2)<14); a[gr]=np.where(o.max(2)>40,KO,na((0,0,0)))[gr]
T=[na(c) for c in ((78,183,187),(60,138,150),(36,81,103))]
ys,xs=np.mgrid[:64,:64]
los=(ys<30)&np.isin(a,T); a[los]=na((228,206,182)) # schaduw van het witte topje
assert not (np.isin(a,T)&(ys<30)).any()
r=o[...,0]-(o[...,1]+o[...,2])/2
S=(ys>=54)&(a>0)&(r>75)&(o[...,1]<130)&(np.abs(o[...,1]-o[...,2])<45)&~((o[...,1]>90)&(o[...,2]<115))
RD=((230,45,58),(230,45,58),(100,52,52)); GO=((248,183,72),(203,152,45),(100,52,52)); ZW=((47,47,48),(47,47,48),(0,0,0)); CR=((252,238,216),(228,206,182),(160,116,100))
V=[('1 zoals nu',None,None),('2 donkere jeans, rood',((92,120,176),(62,84,136),(36,46,86)),RD),('3 wijnrood, goud',((176,52,80),(132,34,62),(80,20,44)),GO),('4 zwart, rood',((84,82,96),(56,54,68),(30,28,40)),RD),
('5 chocolade, goud',((146,92,62),(110,64,44),(66,36,30)),GO),('6 smaragd, goud',((50,158,110),(30,116,84),(18,68,58)),GO),('7 fuchsia, goud',((232,84,150),(186,50,116),(112,28,76)),GO),('8 lichte jeans, creme',((150,190,224),(108,148,192),(58,84,130)),CR)]
if __name__=='__main__':
    print('schoenpixels',S.sum())
    W=Image.new('RGB',(4*400,2*430),(200,216,200)); d=ImageDraw.Draw(W)
    for i,(naam,b,s) in enumerate(V):
        p=P.copy(); q=a.copy()
        if b:
            for t,c in zip(T,b): p[t]=np.round(np.array(c)/255*31).astype(int)*255//31
        if s:
            for y,x in zip(*np.where(S)): q[y,x]=na(s[0 if o[y,x,0]>228 else 1 if o[y,x,0]>170 else 2])
        u=Image.fromarray(q,'P'); u.putpalette(p.ravel().tolist()+[0]*720); u.save(F.D+f'v3_kleur_{i+1}.png',transparency=0,bits=4)
        g=u.convert('RGBA'); g.putalpha(Image.fromarray(((q>0)*255).astype(np.uint8))); g=g.resize((384,384),0)
        W.paste(g,(i%4*400+8,i//4*430+36),g); d.text((i%4*400+20,i//4*430+8),naam,fill=(0,0,0),font_size=22)
    W.save(F.D+'vel_kleur_latina.png')
