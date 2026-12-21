"""Botframes voor Bone Crusher uit de bestaande bone.png: heel, gebarsten, twee helften; plus splinters 8x8."""
from PIL import Image
S = 'graphics/battle_anims/sprites/'
b = Image.open(S + 'bone.png'); px = b.load()
nieuw = lambda w, h: (lambda i: (i.putpalette(b.getpalette()), i)[1])(Image.new('P', (w, h), 0))
KNIK = {-3: 1, -2: 0, -1: -1, 0: 1, 1: 2, 2: 0, 3: -1}  # gekarteld breukvlak dwars op het bot
zijde = lambda x, y: (x - y) - 1 - KNIK.get(max(-3, min(3, (x + y - 31) // 2)), 0)
out = nieuw(32, 128)
for y in range(32):
    for x in range(32):
        v = px[x, y]
        if not v: continue
        d = zijde(x, y)
        out.putpixel((x, y), v)
        out.putpixel((x, y + 32), 2 if d == 0 else (3 if d == 1 else v))
        if d > 1: out.putpixel((x, y + 64), v)
        if d < 0: out.putpixel((x, y + 96), v)
out.save(S + 'fu_bone_crusher.png', bits=4)
sh = nieuw(8, 16)
for f, rij in enumerate((('..bb....', '.b44b...', 'b444a2..', '.ba4a2..', '..2a2...', '...2....'), ('.bb.....', 'b4a2....', '.2a2....', '..2.....'))):
    for y, r in enumerate(rij):
        for x, c in enumerate(r):
            if c != '.': sh.putpixel((x, y + 1 + 8 * f), int(c, 16))
sh.save(S + 'fu_bone_shard.png', bits=4)
