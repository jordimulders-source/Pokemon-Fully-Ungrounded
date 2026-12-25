"""Vel: zwart-wit naast Emerald-trainers op gelijke schaal, plus kleurproef (zelfde sprite, ander palet)."""
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/dada_team/'; T='graphics/trainers/front_pics/'; BG=(232,240,232); f=ImageFont.load_default(18)
def laad(p, kleur=None):
    i=Image.open(p); p=i.getpalette()
    if kleur:
        for k in range(1,16):
            v=p[3*k:3*k+3]
            if len(v)==3: p[3*k:3*k+3]=kleur(sum(v)/3)
    p[:3]=BG; i.putpalette(p); return i.convert('RGB').resize((256,256),0)
def verloop(*st):
    def k(v):
        for (a,ca),(b,cb) in zip(st,st[1:]):
            if a<=v<=b: t=(v-a)/(b-a); return [round(ca[i]+(cb[i]-ca[i])*t) for i in range(3)]
    return k
Z=D+'r1/zwartwit_64.png'
br=verloop((0,(16,16,48)),(52,(48,88,200)),(113,(152,88,152)),(193,(232,128,176)),(255,(255,192,216)))
rg=verloop((0,(56,8,8)),(52,(208,40,40)),(113,(184,112,24)),(193,(240,184,48)),(255,(255,240,112)))
r1=[('dada zwart-wit',laad(Z))]+[(n,laad(T+n+'.png')) for n in ('hiker','gaucho','fisherman')]
r2=[('zwart-wit',laad(Z)),('wit-zwart',laad(Z,lambda v:[round(248-v*.88)]*3)),('blauw-roze',laad(Z,br)),('rood-geel',laad(Z,rg))]
V=Image.new('RGB',(4*266,2*300),BG); d=ImageDraw.Draw(V)
for y,r in enumerate((r1,r2)):
    for x,(n,i) in enumerate(r): V.paste(i,(x*266+5,y*300+36)); d.text((x*266+10,y*300+8),n if y==0 else 'kleurproef '+n,font=f,fill=(0,0,0))
V.save(D+'r1/vel_r1.png')
