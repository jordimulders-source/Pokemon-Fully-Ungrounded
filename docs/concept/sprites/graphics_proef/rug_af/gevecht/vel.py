# Vel van gevechtsscreenshots (mGBA, testrom.py). python3 vel.py uit.png kolommen "titel" "label=pad" ... ("|" = nieuwe rij)
import sys
from PIL import Image, ImageDraw, ImageFont
uit, C, titel = sys.argv[1], int(sys.argv[2]), sys.argv[3]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
cel = []; rij = []
for a in sys.argv[4:]:
    if a == '|': cel.append(rij); rij = []; continue
    rij.append(a.split('=', 1))
if rij: cel.append(rij)
if C == 0: rijen = cel
else:
    flat = [c for r in cel for c in r]; rijen = [flat[i:i + C] for i in range(0, len(flat), C)]
S = 2; w, h = 240 * S, 160 * S; n = max(len(r) for r in rijen)
img = Image.new('RGB', (n * (w + 10) + 10, 40 + len(rijen) * (h + 30)), (230, 230, 230)); d = ImageDraw.Draw(img)
d.text((10, 10), titel, font=F, fill=(0, 0, 0))
for y, r in enumerate(rijen):
    for x, (lab, p) in enumerate(r):
        X = 10 + x * (w + 10); Y = 40 + y * (h + 30)
        d.text((X, Y + 4), lab, font=F, fill=(0, 0, 0)); img.paste(Image.open(p).convert('RGB').resize((w, h), 0), (X, Y + 26))
img.save(uit); print(img.size)
