# Vergelijkingsvel: model | natief 8x | sprite_r1 8x | Skinguin 8x | Dundragoon 8x
from PIL import Image, ImageDraw
def wit(p, crop=None):
    im = Image.open(p).convert('RGBA')
    if crop: im = im.crop(crop)
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return bg.convert('RGB')
S = 512
model = Image.open('../model/model.png').convert('RGB').resize((S, S), Image.LANCZOS)
nat = Image.open('natief.png').convert('RGB').crop((1, 0, 65, 64)).resize((S, S), Image.NEAREST)
spr = wit('sprite_r1.png').resize((S, S), Image.NEAREST)
sk = wit('../../../skinguin/af/skinguin.png').resize((S, S), Image.NEAREST)
dd = wit('../../../dundragoon/af/dundragoon.png').resize((S, S), Image.NEAREST)
ims = [('model', model), ('natief 8x', nat), ('sprite_r1 8x', spr), ('Skinguin', sk), ('Dundragoon', dd)]
v = Image.new('RGB', (S * len(ims) + 10 * (len(ims) - 1), S + 24), (255, 255, 255))
d = ImageDraw.Draw(v)
for i, (n, im) in enumerate(ims):
    v.paste(im, (i * (S + 10), 24)); d.text((i * (S + 10) + 4, 6), n, fill=(0, 0, 0))
v.save('vel.png')
