"""Overzichtsvel voor veel iconen: per soort front (2x) + icoon frame 1 (6x) + 1x; 3 kolommen.
python3 raster_vel.py <uit.png> <lijst.json: [[naam, front, icoonmap], ...]>"""
import sys, json
from PIL import Image, ImageDraw
L = json.load(open(sys.argv[2])); C = 3; cw, ch = 128 + 192 + 50, 210
W = Image.new('RGBA', (C * cw, ((len(L) + C - 1) // C) * ch), (200, 220, 200, 255)); d = ImageDraw.Draw(W)
for n, (naam, front, map_) in enumerate(L):
    x, y = (n % C) * cw, (n // C) * ch
    W.alpha_composite(Image.open(front).convert('RGBA').crop((0, 0, 64, 64)).resize((128, 128), 0), (x, y + 20))
    i = Image.open(map_ + '/icon.png').convert('RGBA').crop((0, 0, 32, 32))
    W.alpha_composite(i.resize((192, 192), 0), (x + 130, y + 14)); W.alpha_composite(i, (x + 130 + 196, y + 120))
    d.text((x + 4, y + 2), naam, fill=(0, 0, 0, 255))
W.save(sys.argv[1])
