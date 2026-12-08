# Vel: model | r4 8x | r5 8x
from PIL import Image, ImageDraw
def wit(p):
    im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return bg.convert('RGB')
S = 512
ims = [('model', Image.open('../model/model.png').convert('RGB').resize((S, S), Image.LANCZOS)),
       ('r4 8x', wit('../sprite_r4/sprite_r4.png').resize((S, S), Image.NEAREST)),
       ('r5 8x', wit('sprite_r5.png').resize((S, S), Image.NEAREST))]
v = Image.new('RGB', (S * 3 + 20, S + 24), 'white'); d = ImageDraw.Draw(v)
for i, (n, im) in enumerate(ims):
    v.paste(im, (i * (S + 10), 24)); d.text((i * (S + 10) + 4, 6), n, fill=(0, 0, 0))
v.save('vel_r5.png')
