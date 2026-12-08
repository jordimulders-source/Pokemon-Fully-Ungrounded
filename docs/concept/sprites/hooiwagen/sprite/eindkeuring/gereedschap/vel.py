from PIL import Image, ImageDraw
R = '/home/user/Pokemon-Fully-Ungrounded/graphics/pokemon/'
def op(im, bg):
    W = Image.new('RGBA', im.size, bg); W.alpha_composite(im); return W
e = Image.open('../sprite.png').convert('RGBA')
r9 = Image.open('../../r9/sprite.png').convert('RGBA')
m = Image.open('../../../model/model.png').convert('RGBA').resize((512, 512), Image.LANCZOS)
refs = [Image.open(R + n + '/anim_front_gba.png').convert('RGBA').crop((0, 0, 64, 64)) for n in ('ariados', 'surskit', 'kingler', 'scizor', 'crawdaunt')]
V = Image.new('RGBA', (3*512 + 40, 512 + 30 + 2*(64*2+10) + 20), (70, 70, 70, 255))
d = ImageDraw.Draw(V)
for i, (im, t) in enumerate([(e, 'eindkeuring'), (r9, 'r9'), (None, 'model')]):
    x = i*(512+20)
    V.paste(op(im.resize((512, 512), Image.NEAREST), (255, 255, 255, 255)) if im else op(m, (255, 255, 255, 255)), (x, 22))
    d.text((x+4, 4), t, fill='white')
y = 512 + 40
for j, bg in enumerate([(248, 248, 248, 255), (40, 40, 48, 255)]):
    x = 0
    for im in [e, r9] + refs:
        V.paste(op(im, bg), (x, y)); x += 70
    x += 20
    for im in [e, r9] + refs:
        V.paste(op(im.resize((128, 128), Image.NEAREST), bg), (x, y)); x += 134
    y += 140
d.text((4, y), '1x en 2x: eindkeuring, r9, Ariados, Surskit, Kingler, Scizor, Crawdaunt (Gen 3 _gba) op licht en donker', fill='white')
V.save('../vel.png')
