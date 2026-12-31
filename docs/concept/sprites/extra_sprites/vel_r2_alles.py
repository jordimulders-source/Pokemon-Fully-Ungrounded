"""Vel: front | echte overworld | onze overworld, voor de zeven van ronde 2."""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../../..');B='docs/concept/sprites/'
def echt(n):
    p=f'graphics/pokemon/{n}/overworld';i=Image.open(p+'.png');h=i.height;i.putpalette([int(v) for r in open(p+'_normal.pal').read().split('\n')[3:19] for v in r.split()]);return [vrij(i.crop((f*h,0,f*h+h,h))) for f in(0,2,4)]
def vrij(c):
    r=c.convert('RGBA')
    if c.mode=='P': r.putalpha(Image.fromarray(((np.asarray(c)!=0)*255).astype('uint8')))
    return r.crop(r.getbbox())
def ons(p):
    i=Image.open(p);h=i.height;return [vrij(i.crop((k*h,0,k*h+h,h))) for k in range(3)]
R=[('Regicosmo A: Gemini ronde 3','regicosmo','regirock',B+'regicosmo/overworld/r3/overworld_gemini.png',34),('Regicosmo B: zelfde vorm, kleuren van de front','regicosmo','regice',B+'regicosmo/overworld/r2/overworld.png',34)]
R+=[(n.capitalize(),n,e,B+n+'/overworld/r2/overworld.png',h) for n,e,h in(('picapau','pikipek',34),('scrapstack','varoom',34),('pumakay','dialga',44),('kunturay','ho_oh',44),('yakuray','giratina',56))]
if __name__=='__main__':
    Z=5;L=70;M=140;N=180;W=Image.new('RGB',((L+M+N)*Z+40,sum(max(h,66)*Z+34 for *_,h in R)),'white');D=ImageDraw.Draw(W);F=ImageFont.load_default(22);y=4
    for t,n,e,p,h in R:
        h=66;x=10
        for w,s,V in((L,'Front',[vrij(Image.open(B+f'{n}/af/{n}.png').convert('RGBA'))]),(M,'Echt: '+e.replace('_','-').title(),echt(e)),(N,t,ons(p))):
            D.text((x,y),s,fill='black',font=F);g=Image.new('RGB',(w,h),(152,208,128));st=w//len(V)
            for k,v in enumerate(V): g.paste(v,(k*st+(st-v.width)//2,h-1-v.height),v)
            W.paste(g.resize((w*Z,h*Z),0),(x,y+28));x+=w*Z+10
        y+=h*Z+34
    W.save(B+'extra_sprites/vel_r2_alles.png')
