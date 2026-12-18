# Proef-animatie Kunturay, Jordi 18 dec: rood en daarna goud gloeien ("de kleuren goed") + "een soort gouden cirkel met rood
# erin vanuit het midden te laten vergroten als een soort van zonne flash". Cirkel achter of voor de vogel (twee versies).
# In de game: eigen sprite (affine geschaald) of BG-effect, eigen code.
import sys, math, numpy as np; sys.path.insert(0, '../..')
from f2lib import sinv, ANIMS, affine
from PIL import Image
im = Image.open('kunturay_anim_front.png'); A = np.array(im); pal = np.array(im.getpalette()[:48]).reshape(16, 3)
RED = np.array([255, 0, 0]); GOLD = np.array([255, 206, 33])
GOUD = (255, 206, 33); ROOD = (214, 40, 32); DGOUD = (189, 140, 16)
def kleur(a, kl, c):
    p = pal+(kl-pal)*c/16 if c else pal
    p = np.round(p/8)*8; d = np.zeros((64, 64, 4), np.uint8); d[..., :3] = np.clip(p[a], 0, 255); d[..., 3] = np.where(a > 0, 255, 0)
    return Image.fromarray(d)
def cirkel(r, H=128):
    yy, xx = np.mgrid[0:H, 0:H]; d = np.hypot(xx-H/2+0.5, yy-H/2+0.5)
    o = np.zeros((H, H, 4), np.uint8)
    o[d <= r] = (*ROOD, 255)
    o[(d <= r) & (d > r-3)] = (*GOUD, 255)
    o[(d <= r) & (d > r-1)] = (*DGOUD, 255)
    return Image.fromarray(o)
def maak(pad, voor, Z=4, waggel=None):
    imgs = []
    for t in range(0, 150, 2):
        if t < 64: kl, c = RED, sinv(t*2, 12)
        elif t < 128: kl, c = GOLD, sinv((t-64)*2, 12)
        else: kl, c = RED, 0
        f = 1 if 6 <= t < 40 else 0
        spr = kleur(A[64:] if f else A[:64], kl, max(c, 0))
        cv = Image.new('RGBA', (128, 128), (255, 255, 255, 255))
        cir = None
        if 70 <= t < 118:                     # zonneflits tijdens de gouden gloed: groeit vanuit het midden
            p = (t-70)/48; cir = cirkel(4+p*60)
            if p > 0.75:                      # vervaagt aan het eind
                a = np.array(cir); a[..., 3] = (a[..., 3]*(1-(p-0.75)/0.25)).astype(np.uint8); cir = Image.fromarray(a)
        if cir is not None and not voor: cv.alpha_composite(cir)
        if waggel:
            x2, y2, sx, sy, rot = ANIMS[waggel](t)
            s2 = np.array(spr); s2 = affine(s2, sx, sy, rot) if (sx, sy, rot) != (256, 256, 0) else np.pad(s2, ((32, 32), (32, 32), (0, 0)))
            cv.alpha_composite(Image.fromarray(s2), (x2, y2))
        else:
            cv.alpha_composite(spr, (32, 32))
        if cir is not None and voor: cv.alpha_composite(cir)
        imgs.append(cv.crop((16, 16, 112, 112)).convert('RGB').resize((96*Z, 96*Z), Image.NEAREST))
    imgs[0].save(pad, save_all=True, append_images=imgs[1:], duration=[33]*(len(imgs)-1)+[1000], loop=0)
maak('kunturay_zon_achter.gif', False)
maak('kunturay_zon_voor.gif', True)
# Jordi 18 dec: "Achter met waggel" = de keuze
maak('kunturay_zon_achter_waggel.gif', False, waggel='ANIM_H_SLIDE_WOBBLE')
