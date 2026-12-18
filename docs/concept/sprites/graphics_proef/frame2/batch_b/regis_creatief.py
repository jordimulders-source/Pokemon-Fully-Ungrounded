# Jordi 18 dec: "Onze regis kan je misschien wel nog iets creatiever de armen bij Aqua en de planeten bij Cosmo laten bewegen".
# Regiaqua: drie frame 2-varianten voor de armen (alleen bestaande pixels draaien/verschuiven, f2b), frametabel 2x wisselen.
# Regicosmo: (A) frame 2 met de manen 30 graden verder, 2x wisselen; (B) echte doorlopende baan (eigen code: manen als losse sprites).
import sys, os, numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); os.chdir(HIER); sys.path.insert(0, HIER); sys.path.insert(0, '..')
from f2b import *
from f2lib import render_gif, save_anim_front, rgba, ANIMS
from PIL import Image
B = '../../../'
def groot_klein(a):
    cs = sorted(comps(a), key=lambda m: -m.sum()); return cs[0], cs[1:]
UIT = '../legendaries/'
TAB = [(0, 6), (1, 12), (0, 8), (1, 12), (0, 60)]           # 2x wisselen, zoals Regirock/Registeel
def aqua(spec):
    im = Image.open(B+'regiaqua/af/regiaqua.png'); a = np.array(im)[:64]; pal = im.getpalette()
    lijf, los = groot_klein(a); o = a.copy()
    for m in los: o[m] = 0
    for m in los:
        ys, xs = np.where(m); g, dy, dx = spec['L' if xs.mean() < 32 else 'R']
        r = np.roll(np.roll(rotsprite(a*m, m, g, xs.mean(), ys.mean()), dy, 0), dx, 1); o[r > 0] = r[r > 0]
    return a, o, pal
V = {'omhoog': {'L': (-25, -8, -1), 'R': (25, -8, 1)},      # beide armen hoog
     'wervel': {'L': (-30, -9, 1), 'R': (-30, 5, -1)},      # linker omhoog, rechter omlaag: draaien mee met de wervel
     'binnen': {'L': (35, -6, 4), 'R': (-35, -6, -4)}}      # armen zwaaien naar binnen-boven
for n, sp in V.items():
    a, o, pal = aqua(sp)
    save_anim_front(a, o, pal, f'{UIT}regiaqua_{n}_anim_front.png')
    render_gif(a, o, pal, 'ANIM_H_SLIDE', f'{UIT}regiaqua_{n}.gif', reeks=TAB, tot=100)
# Regicosmo
im = Image.open(B+'regicosmo/af/regicosmo.png'); a = np.array(im)[:64]; pal = im.getpalette()
lijf, los = groot_klein(a); ys, xs = np.where(lijf); cx, cy = xs.mean(), ys.mean()
o = baan(a, los, 30, cx, cy)
save_anim_front(a, o, pal, f'{UIT}regicosmo_30_anim_front.png')
render_gif(a, o, pal, 'ANIM_V_SLIDE', f'{UIT}regicosmo_30.gif', reeks=TAB, tot=100)
imgs = []
for t in range(0, 180, 2):                                  # B: doorlopende baan, 1 rondje in 3 s (60 fps)
    g = 360*t/180
    f = baan(a, los, g, cx, cy, knip=True) if g else a
    x2, y2, *_ = ANIMS['ANIM_V_SLIDE'](t)
    c = Image.new('RGBA', (128, 128), (255, 255, 255, 255)); c.alpha_composite(Image.fromarray(np.pad(rgba(f, pal), ((32, 32), (32, 32), (0, 0)))), (x2, y2))
    imgs.append(c.crop((16, 16, 112, 112)).convert('RGB').resize((480, 480), Image.NEAREST))
imgs[0].save(f'{UIT}regicosmo_baan.gif', save_all=True, append_images=imgs[1:], duration=[33]*(len(imgs)-1)+[1000], loop=0)
