# Gemini frame 2 (64x64 natief, rooster64.py) -> frontpalet. Achtergrond = bijna-wit dat met de rand verbonden is.
# Elke andere pixel krijgt de dichtstbijzijnde frontkleur (geen nieuwe kleuren). Uit: <soort>_anim_front.png + gif.
import sys, os, numpy as np
from PIL import Image
import scipy.ndimage as nd
sys.path.insert(0, '../..'); from f2lib import save_anim_front, render_gif
S = '../../../../'
F = dict(palpaca='palpaca/af/palpaca.png', llamauler='llamauler_lijn/fase2/af/lama.png', cholucha='llamauler_lijn/fase3/af/lama3.png',
         bandolingo='bandolingo/af/olinguito.png', coathief='coathief/af/coathief.png', vigiloot='vigiloot/af/wasbeer.png',
         nocticue='nocticue/af/nachtaap.png', moonkey='moonkey/af/nachtaap_evo.png')
ANIM = 'ANIM_V_SLIDE'
for n, p in F.items():
    im = Image.open(S+p); a = np.array(im)[:64]; pal = im.getpalette()
    t = im.info.get('transparency', None)
    bgi = 0 if t is None else t
    used = [i for i in np.unique(a) if i != bgi]
    P = np.array(pal[:48]).reshape(16, 3)[used].astype(int)
    g = np.asarray(Image.open(f'nat_{n}.png').convert('RGB')).astype(int)
    wit = g.min(2) >= 225
    lab, _ = nd.label(wit); rand = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    bg = np.isin(lab, list(rand))
    d = ((g[:, :, None, :]-P[None, None])**2).sum(-1); f2 = np.array(used)[d.argmin(-1)].astype(np.uint8)
    f2[bg] = bgi
    # losse pixels zonder buren weg (jpeg-ruis aan de rand)
    m = f2 != bgi; buren = nd.convolve(m.astype(int), np.ones((3, 3)), mode='constant')-1
    f2[m & (buren == 0)] = bgi
    if bgi != 0:   # zelfde indexering als de front houden
        pass
    a1 = a.copy()
    save_anim_front(a1, f2, pal, f'{n}_anim_front.png') if bgi == 0 else Image.fromarray(np.vstack([a1, f2]), 'P').save(f'{n}_anim_front.png')
    if bgi != 0:
        o = Image.open(f'{n}_anim_front.png'); o.putpalette(pal); o.save(f'{n}_anim_front.png', transparency=bgi) if t is not None else o.save(f'{n}_anim_front.png')
    render_gif(a1, f2, pal, ANIM, f'{n}_anim.gif') if bgi == 0 else None
    print(n, 'bg-index', bgi, 'transparantie', t, 'kleuren', len(used), 'pixels anders', int((f2 != a1).sum()))
