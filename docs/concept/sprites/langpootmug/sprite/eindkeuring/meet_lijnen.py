# Meet de buitenlijn in echte Gen 3-sprites (gba) en de maatstaf-sprites: per randpixel (grenst 4-buur aan transparant)
# de helderheid; 'zwart' = lum < 45. Gesplitst naar lichtkant (transparant boven/links) en schaduwkant (onder/rechts).
# Ook: aandeel randpixels dat licht is (lum > 150 = lichte tint op de buitenrand).
import sys, numpy as np; from PIL import Image
R='/home/user/Pokemon-Fully-Ungrounded/'
def laad(png,pal=None):
    im=Image.open(png); a=np.array(im)
    if pal:
        L=open(pal).read().split('\n')[3:19]; p=np.array([[int(v) for v in l.split()] for l in L])
    else: p=np.array(im.getpalette()[:48]).reshape(-1,3)
    a=a[:64,:64]; rgb=p[a]; return a,rgb
def meet(a,rgb):
    lum=rgb@[.299,.587,.114]; f=a>0; H,W=a.shape; res={'licht':[0,0,0],'schaduw':[0,0,0]}
    for y in range(1,H-1):
        for x in range(1,W-1):
            if not f[y,x]: continue
            lk=(not f[y-1,x]) or (not f[y,x-1]); sk=(not f[y+1,x]) or (not f[y,x+1])
            if not(lk or sk): continue
            k='schaduw' if sk and not lk else 'licht' if lk and not sk else None
            if k is None: continue
            res[k][0]+=1; res[k][1]+=lum[y,x]<45; res[k][2]+=lum[y,x]>150
    return {k:'%3d px: zwart %2d%%, licht>150 %2d%%'%(v[0],100*v[1]/max(1,v[0]),100*v[2]/max(1,v[0])) for k,v in res.items()}
lijst=[(n,R+f'graphics/pokemon/{n}/anim_front_gba.png',R+f'graphics/pokemon/{n}/normal_gba.pal') for n in ('masquerain','dustox','ninjask','beautifly','taillow')]
lijst+=[(n,R+f'docs/concept/sprites/{n}/af/{f}',None) for n,f in (('skinguin','skinguin.png'),('dundragoon','dundragoon.png'),('viscacha','viscacha.png'),('awki','awki.png'))]
lijst+=[(n,R+'docs/concept/sprites/langpootmug/sprite/'+p,None) for n,p in (('r5','r5/langpootmug.png'),)]+[(a,b,None) for a,b in zip(sys.argv[1::2],sys.argv[2::2])]
for n,p,pal in lijst:
    a,rgb=laad(p,pal); r=meet(a,rgb); print('%-11s licht: %s | schaduw: %s'%(n,r['licht'],r['schaduw']))
