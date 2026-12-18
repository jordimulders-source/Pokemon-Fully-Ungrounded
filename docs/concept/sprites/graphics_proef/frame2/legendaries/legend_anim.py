# Proef-animaties legendaries (Jordi 18 dec). Gloed = GlowColor van de engine (sinus tot 12/16, 64 tikken per kleur).
# Pumakay: "een groene en daarna paarse gloed ... en wat rondvliegende blaadjes".
# Yakuray: "een blauwe gloed en daarna een grijze met een grijs mistig effect daarna".
# Effecten (blaadjes, mist) zijn in de game eigen sprites/BG-effect, eigen code.
import sys, os, math, numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); os.chdir(HIER); sys.path.insert(0, '..')
from f2lib import sinv, ANIMS
from PIL import Image
def laad(p):
    im = Image.open(p); return np.array(im), np.array(im.getpalette()[:48]).reshape(16, 3)
def kleur(a, pal, kl, c):
    p = pal+(np.array(kl)-pal)*c/16 if c else pal
    p = np.round(p/8)*8; d = np.zeros((64, 64, 4), np.uint8); d[..., :3] = np.clip(p[a], 0, 255); d[..., 3] = np.where(a > 0, 255, 0)
    return Image.fromarray(d)
GROEN, PAARS, BLAUW, GRIJS = (0, 255, 0), (198, 0, 198), (0, 0, 255), (132, 132, 132)
def gloed(t, k1, k2):
    if t < 64: return k1, max(sinv(t*2, 12), 0)
    if t < 128: return k2, max(sinv((t-64)*2, 12), 0)
    return k1, 0
BLAD = [((60, 150, 40), (0, 0)), ((60, 150, 40), (1, 0)), ((120, 200, 70), (0, -1)), ((30, 90, 30), (1, 1))]
def blaadjes(cv, t):
    if not 10 <= t < 140: return
    d = np.array(cv)
    for i in range(7):            # 7 blaadjes cirkelen om de poema, ellips, iets omlaag dwarrelend
        h = 2*math.pi*i/7 + (t-10)*0.06
        x = 64+int(40*math.cos(h)); y = 64+int(18*math.sin(h))+int(8*math.sin(t*0.1+i))
        voor = math.sin(h) > 0
        for kl, (dx, dy) in BLAD:
            X, Y = x+dx, y+dy
            if 0 <= X < 128 and 0 <= Y < 128 and (voor or d[Y, X, 3] < 255 or tuple(d[Y, X, :3]) == (255, 255, 255)):
                d[Y, X, :3] = kl; d[Y, X, 3] = 255
    cv.paste(Image.fromarray(d))
def mist(cv, t, a_spr):
    # Jordi 18 dec: "De mist bedekt heel het lichaam en dikker"
    if not 120 <= t < 200: return None
    p = (t-120)/80; a = math.sin(p*math.pi)        # komt op en trekt weg
    rng = np.random.default_rng(7)
    o = np.zeros((128, 128, 4), np.uint8); yy, xx = np.mgrid[0:128, 0:128]
    ys, xs = np.where(a_spr > 0); y0, y1, x0, x1 = ys.min()+32, ys.max()+32, xs.min()+32, xs.max()+32
    m = np.zeros((128, 128), bool)
    for i in range(22):           # wolken over het hele lijf, drijven zijwaarts
        cx = rng.integers(x0, x1+1)+int(8*p*(1 if i % 2 else -1)); cy = rng.integers(y0, y1+1); r = 10+rng.integers(0, 7)
        m |= (xx-cx)**2+((yy-cy)*1.3)**2 <= r*r
    o[m] = (176, 176, 184, 255)
    if a < 0.55: o[(yy+xx) % 2 == 1] = 0           # dik in het midden, geditherd bij opkomen/wegtrekken
    return Image.fromarray(o)
def maak(naam, k1, k2, effect, voor=None, Z=4, tot=210, beweging=None):
    a, pal = laad(f'../batch_e/{naam}_anim_front.png')
    imgs = []
    for t in range(0, tot, 2):
        kl, c = gloed(t, k1, k2); f = 1 if 6 <= t < 40 else 0
        cv = Image.new('RGBA', (128, 128), (255, 255, 255, 255))
        x2, y2 = (ANIMS[beweging](t)[:2] if beweging in ANIMS else (sinv((t*60) % 256, 3) if t < 128 else 0, 0) if beweging else (0, 0))
        cv.alpha_composite(kleur(a[64:] if f else a[:64], pal, kl, c), (32+x2, 32+y2))
        if effect == 'blad': blaadjes(cv, t)
        if effect == 'mist':
            m = mist(cv, t, a[:64])
            if m is not None: cv.alpha_composite(m)
        imgs.append(cv.crop((8, 8, 120, 120)).convert('RGB').resize((112*Z, 112*Z), Image.NEAREST))
    imgs[0].save(f'{naam}_legend.gif', save_all=True, append_images=imgs[1:], duration=[33]*(len(imgs)-1)+[1000], loop=0)
GOUD3, GROEN3, BLAUW3 = (255, 206, 33), (0, 255, 0), (0, 0, 255)
def bloemen(cv, t, a_spr, t0=128):
    # Mamallpa: bij de laatste gloed trilt de grond en schiet groen op rond de voeten
    if t < t0: return
    p = min(1, (t-t0)/30); d = np.array(cv)
    ys, xs = np.where(a_spr > 0); grond = ys.max()+32
    rng = np.random.default_rng(5)
    for i in range(11):
        x = int(xs.min()+32-6+i*(xs.max()-xs.min()+12)/10); h = int((5+rng.integers(0, 6))*p)
        for k in range(h):                                   # spriet
            Y = grond-k; X = x+(1 if k > 3 and i % 2 else 0)
            if 0 <= Y < 128 and 0 <= X < 128: d[Y, X] = (40, 140, 40, 255) if k % 2 else (80, 190, 60, 255)
        if i % 3 == 1 and p >= 1:                            # bloempje op de spriet
            Y = grond-h; kl = [(240, 120, 170), (250, 210, 60), (255, 255, 255)][i % 3 if i % 3 else 0]
            for dx, dy in [(0, -1), (-1, 0), (1, 0), (0, 1)]:
                if 0 <= Y+dy < 128: d[Y+dy, x+dx] = (*kl, 255)
            d[Y, x] = (250, 210, 60, 255)
    cv.paste(Image.fromarray(d))
def maak_mamallpa(Z=4):
    a, pal = laad('../batch_e/mamallpa_anim_front.png')
    imgs = []
    for t in range(0, 240, 2):
        k = [GOUD3, GROEN3, BLAUW3][min(t//64, 2)] if t < 192 else GOUD3
        c = max(sinv((t % 64)*2, 12), 0) if t < 192 else 0
        f = 1 if 6 <= t < 40 else 0
        y2 = sinv((t*40) % 256, 2) if 128 <= t < 176 else 0    # grond trilt (zoals ANIM_V_SHAKE)
        cv = Image.new('RGBA', (128, 128), (255, 255, 255, 255))
        cv.alpha_composite(kleur(a[64:] if f else a[:64], pal, k, c), (32, 32+y2))
        bloemen(cv, t, a[:64])
        imgs.append(cv.crop((8, 8, 120, 120)).convert('RGB').resize((112*Z, 112*Z), Image.NEAREST))
    imgs[0].save('mamallpa_legend.gif', save_all=True, append_images=imgs[1:], duration=[33]*(len(imgs)-1)+[1000], loop=0)
maak('pumakay', GROEN, PAARS, 'blad', tot=150)
maak('yakuray', BLAUW, GRIJS, 'mist', beweging='schud_lang')   # schudt zolang de gloed duurt (eigen code; ANIM_H_SHAKE stopt na ±38 tikken)   # Jordi: "Yakuray mag ook schudden"

# Jordi 18 dec: "1 en 2 samen voor Mamallpa" = gloed goud (Kunturay), groen (Pumakay), blauw (Yakuray); bij de laatste trilt de grond en schiet groen op
maak_mamallpa()
