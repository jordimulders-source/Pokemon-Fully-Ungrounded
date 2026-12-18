# Hulpje: front op 8x met raster en coördinaten (elke 4 px een lijn, elke 8 een getal)
import sys, numpy as np
from PIL import Image, ImageDraw
def raster(pad, uit, Z=10, f=None):
    im = Image.open(pad).convert('RGBA') if f is None else f
    im = im.crop((0, 0, 64, 64))
    bg = Image.new('RGBA', (64, 64), (255, 255, 255, 255)); bg.alpha_composite(im)
    big = bg.convert('RGB').resize((64*Z, 64*Z), Image.NEAREST)
    c = Image.new('RGB', (64*Z+30, 64*Z+30), 'white'); c.paste(big, (30, 30)); d = ImageDraw.Draw(c)
    for i in range(0, 65, 4):
        col = (255, 0, 0) if i % 8 == 0 else (190, 190, 255)
        d.line([(30+i*Z, 30), (30+i*Z, 30+64*Z)], fill=col); d.line([(30, 30+i*Z), (30+64*Z, 30+i*Z)], fill=col)
        if i % 8 == 0 and i < 64:
            d.text((30+i*Z+2, 10), str(i), fill=(0, 0, 0)); d.text((4, 30+i*Z+2), str(i), fill=(0, 0, 0))
    c.save(uit)
if __name__ == '__main__':
    raster(sys.argv[1], sys.argv[2])
