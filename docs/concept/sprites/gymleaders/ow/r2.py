"""Ronde 2 (Jordi, 31 dec: "design is bij allemaal goed, dus het is puur kijken naar lengte, shading en kleurtinten en belijning").
Lengte: hele rijen eruit die bijna gelijk zijn aan hun buur, tot hooguit 21 (langste mens in Emerald). Tinten: alleen het palet. Uit de map gymleaders."""
import os, numpy as np
from PIL import Image, ImageDraw
RIJEN=dict(salvador=[(19,21,24,27),(19,21,24,26),(19,21,24,26)],nieves=[(8,12,15)]*3,joaninha=[(13,),(),()],cosmo=[(10,),(10,),()])
# palet: index -> nieuwe kleur; de lichtste en donkerste tinten naar het bereik van Emerald
TINT=dict(
 salvador={14:(52,53,66)},
 nieves={10:(58,88,140)},
 ignacio={9:(140,26,46),3:(255,222,90),2:(255,206,164),4:(230,156,122)},
 amara={14:(58,24,28),2:(255,242,168),4:(240,192,64),5:(216,136,98)},
 siouxsie={8:(76,78,100),4:(156,164,188),13:(34,36,50)},
 joaninha={2:(255,226,64),4:(200,120,82),14:(28,14,10),10:(100,48,26),1:(196,250,150)},
 ray={12:(88,88,104),1:(255,246,214),3:(236,168,126),13:(48,60,92)},
 cosmo={})
SAMEN=dict(siouxsie={9:8,10:8,11:8,12:8,14:13})   # tinten die op ware grootte niet te onderscheiden zijn (verschil van 1 tot 13)
def pixels(n,G):
    if n=='siouxsie':
        r=G[21,:16]; k=np.nonzero(r[5:11]==15)[0]+5; r[k]=7   # kinlijn donkere huid zoals bij alle anderen; zwart las als een open mond
    return G
def maak():
    os.makedirs('ow/r2',exist_ok=True)
    for n in 'salvador nieves ignacio amara siouxsie joaninha ray cosmo'.split():
        i=Image.open(f'ow/r1/{n}.png'); p=(i.getpalette()+[0]*48)[:48]; G=np.array(i).copy()
        for a,b in SAMEN.get(n,{}).items(): G[G==a]=b
        G=pixels(n,G); U=np.zeros_like(G)
        for k in range(3):
            weg=RIJEN.get(n,[()]*3)[k]; v=np.delete(G[:,k*16:k*16+16],weg,0); U[len(weg):,k*16:k*16+16]=v
        for a,c in TINT[n].items(): p[a*3:a*3+3]=c
        o=Image.fromarray(U,'P'); o.putpalette(p); o.save(f'ow/r2/{n}.png',bits=4)
def rgb(p,bg=(150,200,140)):
    i=Image.open(p).crop((0,6,48,32)); k=np.array(i); r=np.array(i.convert('RGB')); r[k==0]=bg; return Image.fromarray(r)
def vel():
    s=6; N='salvador nieves ignacio amara siouxsie joaninha ray cosmo'.split(); w,h=48*s,26*s; W=Image.new('RGB',(4*(w+20)+20,4*(h+8)+2*30+2*(26*5+24)+10),(235,240,232)); d=ImageDraw.Draw(W)
    for i,n in enumerate(N):
        x,y=i%4*(w+20)+20,i//4*(2*h+46)+24
        d.text((x,y-16),f'{n.capitalize()}: boven ronde 1, onder ronde 2',fill=(0,0,0)); W.paste(rgb(f'ow/r1/{n}.png').resize((w,h),0),(x,y)); W.paste(rgb(f'ow/r2/{n}.png').resize((w,h),0),(x,y+h+4))
    P='../../../../graphics/object_events/pics/people/'; y=2*(2*h+46)+20
    for r,(t,L) in enumerate((('Ronde 2',[f'ow/r2/{n}.png' for n in N]),('Echte Emerald',[P+q+'.png' for q in 'gym_leaders/brawly gym_leaders/flannery gym_leaders/norman gym_leaders/winona gym_leaders/juan hex_maniac elite_four/glacia elite_four/drake'.split()]))):
        d.text((20,y-14),t,fill=(0,0,0))
        for i,q in enumerate(L): W.paste(rgb(q).crop((0,0,16,26)).resize((80,130),0),(20+i*150,y))
        y+=154
    W.save('ow/vel_r2.png')
if __name__=='__main__': maak(); vel()
