"""Vel test B: per soort front 4x | varianten A B C 8x (| goedgekeurd icoon 8x), plus rij 1x op icoongroen.
python3 icoon_pijplijn/b_vel.py uit.png soort:front:map[:goedgekeurd] ..."""
import sys, numpy as np
from PIL import Image, ImageDraw
G = (98, 156, 131, 255); W8 = 256
def rgba(p, h):
    im = Image.open(p); a = np.array(im)
    if im.mode == 'P':
        P = np.array(im.getpalette()[:48]).reshape(16, 3); o = np.zeros(a.shape + (4,), np.uint8); o[..., :3] = P[a]; o[..., 3] = (a > 0) * 255
        return Image.fromarray(o[:h])
    return im.convert('RGBA').crop((0, 0, im.size[0], h))
rows = []
for arg in sys.argv[2:]:
    d = arg.split(':'); naam, front, m = d[0], d[1], d[2]; ok = d[3] if len(d) > 3 else None
    items = [('front', rgba(front, 64).resize((W8, W8), 0))] + [(v, rgba(f'{m}/icon_{v}.png', 32).resize((W8, W8), 0)) for v in 'ABC']
    if ok: items.append(('goedgekeurd', rgba(ok, 32).resize((W8, W8), 0)))
    small = [rgba(f'{m}/icon_{v}.png', 32) for v in 'ABC'] + ([rgba(ok, 32)] if ok else [])
    rows.append((naam, items, small))
Wt = max(len(r[1]) for r in rows) * (W8 + 12) + 12
im = Image.new('RGBA', (Wt, len(rows) * (W8 + 80) + 10), 'white'); d = ImageDraw.Draw(im)
for i, (naam, items, small) in enumerate(rows):
    y = 10 + i * (W8 + 80)
    for j, (t, it) in enumerate(items):
        x = 12 + j * (W8 + 12); bg = Image.new('RGBA', (W8, W8), G if t != 'front' else (255, 255, 255, 255)); bg.alpha_composite(it)
        im.paste(bg, (x, y + 16)); d.text((x, y), f'{naam} {t}' if j == 0 else t, fill=0)
    for j, s in enumerate(small):
        bg = Image.new('RGBA', (32, 32), G); bg.alpha_composite(s); im.paste(bg, (12 + j * 40, y + W8 + 24))
im.save(sys.argv[1])
