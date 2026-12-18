# Proef-animatie Hitmonchan (regional), Jordi 18 dec: "een soort van shoryuken animatie ..., dat die ook echt draait en hoger
# gaat (deels uit beeld) met sneeuwvlokken (indien dat kan)". Draaien = om de lengteas (x-schaal cos, spiegelt halverwege, zoals
# Figure8 met affine), omhoog tot deels uit beeld, vlokken los getekend (in de game: eigen sprites, eigen code).
import sys, math, numpy as np; sys.path.insert(0, '../..')
from f2lib import rgba
from PIL import Image
im = Image.open('hitmonchan_regional_anim_front.png'); a = np.array(im); pal = im.getpalette()
F = [rgba(a[:64], pal), rgba(a[64:], pal)]
VLOK = [(0,-1),(-1,0),(0,0),(1,0),(0,1)]
def maak(pad, vlokken, Z=4, H=150):
    rng = np.random.default_rng(3); vl = []
    imgs, dur = [], []
    for t in range(0, 96, 2):
        if t < 6: f, y, k = 0, 0, 1.0
        elif t < 42:                       # omhoog + 1 hele draai
            p = (t-6)/36; f = 1; y = -int(52*math.sin(p*math.pi/2)); k = math.cos(2*math.pi*p)
        elif t < 60:                       # terugvallen
            p = (t-42)/18; f = 1; y = -int(52*(1-p*p)); k = 1.0
        else: f, y, k = 0, 0, 1.0
        s = Image.fromarray(F[f])
        w = max(2, int(round(64*abs(k))))
        s = s.resize((w, 64), Image.NEAREST)
        if k < 0: s = s.transpose(Image.FLIP_LEFT_RIGHT)
        c = Image.new('RGBA', (96, H), (255, 255, 255, 255))
        oy = H-64-6
        c.alpha_composite(s, (48-w//2, oy+y))
        if vlokken:
            if 8 <= t < 50 and t % 4 == 0:
                for _ in range(2): vl.append([48+rng.integers(-28, 28), oy+y+rng.integers(10, 50), rng.choice([(230,248,255),(170,220,240)])])
            d = np.array(c)
            for v in vl:
                v[1] += 2
                for dx, dy in VLOK:
                    X, Y = v[0]+dx, v[1]+dy
                    if 0 <= X < 96 and 0 <= Y < H and (dx, dy) != (0, 0) or (dx, dy) == (0, 0) and 0 <= v[0] < 96 and 0 <= v[1] < H:
                        if 0 <= X < 96 and 0 <= Y < H: d[Y, X, :3] = v[2] if (dx, dy) != (0, 0) else (255, 255, 255)
            c = Image.fromarray(d)
        # bovenrand = rand van het scherm (vijandsprite staat bovenaan): wat erboven komt is uit beeld
        c = c.crop((0, 38, 96, H))
        imgs.append(c.convert('RGB').resize((96*Z, (H-38)*Z), Image.NEAREST)); dur.append(33)
    dur[-1] = 1000
    imgs[0].save(pad, save_all=True, append_images=imgs[1:], duration=dur, loop=0)
maak('hitmonchan_regional_shoryuken.gif', False)
maak('hitmonchan_regional_shoryuken_vlokken.gif', True)
