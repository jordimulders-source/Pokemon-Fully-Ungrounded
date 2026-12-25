"""Gemini-hoofden (raster van 16) naar 64x64 met max. 15 kleuren + vel met de hoofden in het scherm. python3 omzet.py"""
import os, numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + '/'
AF = D + '../../../sprites/dada_team/af/'
FL = dict(slunk=('blauwroze', (64,112,184)), floyl=('witzwart', (240,240,240)), ooump=('roodgeel', (208,40,48)), klunp=('zwartwit', (32,32,32)))
def omzet(n):
    a = np.array(Image.open(D + f'r3/gemini_{n}.png').convert('RGB')).astype(int)
    c = np.array([[np.median(a[y*16+4:y*16+12, x*16+4:x*16+12].reshape(-1, 3), 0) for x in range(64)] for y in range(64)])
    rest = max(np.abs(a[y*16+3:y*16+13, x*16+3:x*16+13] - c[y, x]).mean() for y in range(64) for x in range(64))
    groen = (c[..., 1] > c[..., 0] + 25) & (c[..., 1] > c[..., 2] + 25)
    vul = np.zeros((64, 64), bool); st = [(0, 0)]
    while st:
        y, x = st.pop()
        if 0 <= y < 64 and 0 <= x < 64 and groen[y, x] and not vul[y, x]:
            vul[y, x] = 1; st += [(y+1, x), (y-1, x), (y, x+1), (y, x-1)]
    assert (groen == vul).all(), 'groen binnen het hoofd'
    # bijna gelijke kleuren samenvoegen (JPG-ruis van Gemini)
    p = c[~vul]; groep = []
    for v in p:
        for g in groep:
            if np.abs(np.median(g, 0) - v).max() < 14: g.append(v); break
        else: groep.append([v])
    kl = np.array([np.median(g, 0) for g in groep])
    uit = np.zeros((64, 64, 4), 'uint8')
    uit[~vul, :3] = kl[np.abs(p[:, None] - kl[None]).sum(-1).argmin(1)]; uit[~vul, 3] = 255
    im = Image.fromarray(uit); print(n, 'kleuren', len(kl), 'maat', im.getbbox(), 'grootste afwijking in een vakje', round(rest, 1))
    im.save(D + f'r3/{n}_64.png'); return im
if __name__ == '__main__':
    vel = Image.new('RGB', (4 * 490 + 10, 860), (70, 76, 84))
    for i, (n, (f, bg)) in enumerate(FL.items()):
        im = omzet(n); s = Image.open(AF + f'{f}_front.png').convert('RGBA'); x0, y0, x1, y1 = im.getbbox()
        k = Image.new('RGBA', (240, 160), (232, 240, 232, 255)); k.alpha_composite(s, (24, 60)); k.alpha_composite(im, (136, 60))
        vel.paste(k.convert('RGB').resize((480, 320), 0), (10 + i * 490, 10))
        for j, z in enumerate((2, 2.75)):
            t = im.crop((x0, y0, x1, y1)); t = t.resize((round(t.width * z), round(t.height * z)), 0)
            b = Image.new('RGBA', (240, 160), bg + (255,)); g = Image.new('RGBA', (240, 160)); g.paste(t, (120 - t.width // 2, 80 - t.height // 2)); b.alpha_composite(g)
            vel.paste(b.convert('RGB').resize((480 if j == 0 else 270, 320 if j == 0 else 180), 0), (10 + i * 490, 340 + j * 330))
    vel.save(D + 'r3/vel_in_het_scherm.png')
