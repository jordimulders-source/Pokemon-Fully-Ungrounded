# vel: eind | r5 | model (8x, spritebox) | skinguin | dundragoon (8x); onder: 1x en 2x op licht en donker.
import numpy as np; from PIL import Image, ImageDraw
L=(240,240,236); D=(40,40,56); R='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/'
def rgba(path):
    im=Image.open(path); a=np.array(im)[:64,:64]; p=np.array(im.getpalette()[:768]).reshape(-1,3)
    out=np.zeros((64,64,4),'uint8'); out[...,:3]=p[a]; out[...,3]=np.where(a==0,0,255); return Image.fromarray(out)
def op(im,s,bg):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
crop=(4,4,60,58)
E=rgba('langpootmug.png'); R5=rgba('../r5/langpootmug.png')
m=np.asarray(Image.open('../../model/model.png').convert('RGB')); fg=np.abs(m.astype(int)-255).sum(2)>=30; ys,xs=np.where(fg)
mm=Image.fromarray(m).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)).resize((44*8,48*8),Image.LANCZOS)
M=Image.new('RGB',((crop[2]-crop[0])*8,(crop[3]-crop[1])*8),L); M.paste(mm,((10-crop[0])*8,(7-crop[1])*8))
panels=[(op(E.crop(crop),8,L),'eind (8x)'),(op(R5.crop(crop),8,L),'r5 (8x)'),(M,'model op de spritebox (8x)'),
        (op(rgba(R+'skinguin/af/skinguin.png'),6,L),'maatstaf skinguin (6x)'),(op(rgba(R+'dundragoon/af/dundragoon.png'),6,L),'maatstaf dundragoon (6x)')]
W=Image.new('RGB',(sum(p.width for p,_ in panels)+20*len(panels),max(p.height for p,_ in panels)+200),(255,255,255)); d=ImageDraw.Draw(W); x=0
for im,t in panels: W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=max(p.height for p,_ in panels)+40; x=0
for nm,sp in (('eind',E),('r5',R5)):
    d.text((x,y-14),nm+': 1x/2x licht, 1x/2x donker',fill=0)
    for bg in (L,D):
        for s in (1,2): W.paste(op(sp,s,bg),(x,y)); x+=64*s+10
    x+=40
W.save('vel.png'); print(W.size)
