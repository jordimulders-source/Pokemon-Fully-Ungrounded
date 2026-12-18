# Vergelijking (Jordi 18 dec: "Toon ook zo de gifs van alle regis naast elkaar, incl de onze"): engine-animatie + frametabel
# per regi zoals in species_info (niet-GBA sprites, zoals onze ROM ze gebruikt). Onze twee: frame 2 uit batch_b.
import sys, os, numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); os.chdir(HIER); sys.path.insert(0, '..')
from f2lib import ANIMS, affine, rgba
from PIL import Image, ImageDraw
G = '../../../../../../graphics/pokemon/'
def standaard(): return [(0, 6), (1, 34), (0, 100)]      # zoals render_gif (start 6, eind 40)
REGIS = [  # naam, bestand, anim, frametabel
    ('Regirock', G+'regirock/anim_front.png', 'ANIM_CIRCULAR_STRETCH_TWICE', [(0, 10), (1, 10), (0, 10), (1, 10), (0, 10)]),
    ('Regice', G+'regice/anim_front.png', 'ANIM_H_SLIDE_SLOW', [(0, 20), (1, 15), (0, 10), (1, 18), (0, 10)]),
    ('Registeel', G+'registeel/anim_front.png', 'ANIM_GROW_VIBRATE', [(0, 10), (1, 10), (0, 10), (1, 10), (0, 10)]),
    ('Regigigas*', G+'regigigas/anim_front.png', 'ANIM_V_SHAKE', [(1, 40), (0, 5)]),
    ('Regieleki*', G+'regieleki/front.png', 'ANIM_V_SQUISH_AND_BOUNCE', [(0, 1)]),
    ('Regidrago*', G+'regidrago/front.png', 'ANIM_V_SQUISH_AND_BOUNCE', [(0, 1)]),
    ('Regiaqua', '../batch_b/regiaqua_anim_front.png', 'ANIM_H_SLIDE', standaard()),
    ('Regicosmo', '../batch_b/regicosmo_anim_front.png', 'ANIM_V_SLIDE', standaard()),
]
Z = 3; tot = 100; W = 96
kaders = []
for naam, p, anim, tab in REGIS:
    im = Image.open(p); a = np.array(im); pal = im.getpalette()
    f = [a[:64], a[64:128] if a.shape[0] >= 128 else a[:64]]
    F = [rgba(x, pal) for x in f]
    for x in F: x[(np.array(f[0]) == 0) & False] = 0
    reeks = [fr for fr, n in tab for _ in range(n)]
    kaders.append((naam, anim, F, reeks))
imgs = []
for t in range(0, tot):
    vel = Image.new('RGB', (len(kaders)*W*Z, (W+14)*Z), 'white'); d = ImageDraw.Draw(vel)
    for i, (naam, anim, F, reeks) in enumerate(kaders):
        x2, y2, sx, sy, rot = ANIMS[anim](t)
        fr = reeks[t] if t < len(reeks) else reeks[-1]
        src = F[fr]
        s = Image.fromarray(affine(src, sx, sy, rot) if (sx, sy, rot) != (256, 256, 0) else np.pad(src, ((32, 32), (32, 32), (0, 0))))
        c = Image.new('RGBA', (128, 128), (255, 255, 255, 255)); c.alpha_composite(s, (x2, y2)); c = c.crop((16, 16, 112, 112))
        vel.paste(c.convert('RGB').resize((W*Z, W*Z), Image.NEAREST), (i*W*Z, 0))
        d.text((i*W*Z+8, W*Z+8), naam, fill=(0, 0, 0)); d.text((i*W*Z+8, W*Z+22), anim.replace('ANIM_', ''), fill=(90, 90, 90))
    imgs.append(vel)
imgs[0].save('regis_vergelijk.gif', save_all=True, append_images=imgs[1:], duration=[17]*(len(imgs)-1)+[1000], loop=0)
