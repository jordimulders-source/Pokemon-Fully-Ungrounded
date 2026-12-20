# Vel voor Jordi: per soort front | rug nu | rug kleiner (1,85) | rug kleiner (1,35); bovenaan gen 3-voorbeelden.
import os, re, numpy as np
from PIL import Image, ImageDraw, ImageFont
from bouw import NAMEN, SP
R = SP + '../../../'
S = 3; C = 64 * S; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
def plaatje(pad, top=0, pal=None):
    im = Image.open(pad)
    if pal: im.putpalette(pal)
    a = np.array(im)[top:top + 64]
    rgb = np.array(im.convert('RGB'))[top:top + 64]
    if im.mode == 'P': m = a != 0
    else: m = np.array(im.convert('RGBA'))[top:top + 64, :, 3] > 0
    o = np.zeros((64, 64, 4), 'uint8'); o[..., :3] = rgb; o[..., 3] = m * 255
    return Image.fromarray(o).resize((C, C), Image.NEAREST), m.sum()
def front(s): return SP + re.findall(r'`([^`]+af/' + s + r'\.png)`', NAMEN)[0]
L = [l.split('_')[0] if False else l for l in sorted({f[:-9] for f in os.listdir('klein') if f.endswith('.png')}, key=lambda s: -0)]
order = "cuyby baltoy_regional oddish_regional hummlet swablu_regional glyptot stellet pitaling stinkling silicobra_regional pupoodle sputnot kiskiddo guaraneye lotad_gaucho gnomini gloom_regional rufflet_regional impyre poliwag_regional sloshie chiselcub globsnail".split()
rijen = [('Gen 3: ' + v.capitalize(), R + 'graphics/pokemon/%s/anim_front.png' % v, [('rug', R + 'graphics/pokemon/%s/back.png' % v, Image.open(R + 'graphics/pokemon/%s/anim_front.png' % v).getpalette())]) for v in ('togepi', 'rattata', 'skitty')]
for s in order:
    vs = [('rug nu', s + '.png', None)] + [('kleiner %s' % d.replace('.', ','), 'klein/%s_%s.png' % (s, d), None) for d in ('1.85', '1.35') if os.path.exists('klein/%s_%s.png' % (s, d))]
    rijen.append((s, front(s), vs))
W = 4 * (C + 12) + 12; Hr = C + 30
img = Image.new('RGB', (W * 2, ((len(rijen) + 1) // 2) * Hr + 40), (206, 226, 206)); d = ImageDraw.Draw(img)
d.text((12, 10), 'Ruggen kleiner uit hetzelfde Gemini-beeld (3x). Getal = oppervlak rug / oppervlak front; gen 1-3: mediaan 1,34, max 2,49 (Togepi)', font=F, fill=(20, 20, 20))
for k, (n, fp, vs) in enumerate(rijen):
    x0 = (k % 2) * W; y0 = 40 + (k // 2) * Hr
    fi, fa = plaatje(fp)
    cel = [('front', fi, None)] + [(lab, *plaatje(p, pal=pl)) for lab, p, pl in vs]
    for j, (lab, im, a) in enumerate(cel):
        x = x0 + 12 + j * (C + 12)
        d.rectangle((x, y0 + 20, x + C - 1, y0 + 20 + C - 1), fill=(226, 240, 226))
        img.paste(im, (x, y0 + 20), im)
        d.text((x, y0 + 2), (n + '  ' if j == 0 else '') + lab + ('' if a is None else ' %.2f' % (a / fa)), font=F, fill=(20, 20, 20))
img.save('klein/vel.png'); print(img.size)
