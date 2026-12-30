"""Ronde 6, keuzeronde voor de zaal van Amara (Dragon, Las Ruincas, De Standbeelden): drie verschillende zalen, stilstaand.
dragon_a = de tempelhal: reuzenbeelden langs beide kanten, lava en water als kanalen de diepte in, een schacht licht op Hydreigon
dragon_b = de ruine in de wolken: Hydreigon hangt in een gebroken boog, lava en water storten van de terrassen de diepte in
dragon_c = de gong: links een wand van lava, rechts een wand van water, in het midden Hydreigon voor een reusachtige gong; de vloer is een spiegel
Het beeld van Hydreigon is van Jordi (bron/hydreigon_beeld_*.png). De beelden langs de kant zijn onze eigen sprites, omgezet naar steen.
Gebruik: python3 dragon_keuze.py = vel_dragon_keuze.png (plus een proef of het in vier paletten past)"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from droom import pluis                                                           # de wolken van Cloud Concourse
from gevechtsachtergronden import Scene, W, H, L, FOE, ME, xx, yy, schijf
GP = os.path.join(HIER, '../../../../graphics/pokemon/')
def trap(v, *gr): return np.searchsorted(np.array(gr), v)
def op(m, dx, dy):
    q = np.roll(np.roll(m, dx, 1), dy, 0); q[:max(dy, 0)] = m[:1]; q[H + min(dy, 0):] = m[-1:]; q[:, :max(dx, 0)] = m[:, :1]; q[:, W + min(dx, 0):] = m[:, -1:]; return q
def om(m): return (op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m


def sprite(naam, frame=0):
    a = np.array(Image.open(GP + naam + '/anim_front.png'))[frame * 64:frame * 64 + 64, :64]; P = np.array([[int(q) for q in l.split()] for l in open(GP + naam + '/normal.pal').read().split('\n')[3:19]], float); return a, P[a]


def steen(naam, schaal=1., spiegel=False, frame=0):
    """onze sprite als gehouwen steen: alle kleuren worden een materiaal, alleen licht en donker en de lijnen blijven. 0 licht .. 3 schaduw, 4 lijn, -1 leeg"""
    a, c = sprite(naam, frame); m = a > 0; l = c @ np.array([.30, .59, .11]); l = np.where(m, l, 0); hoog = l.copy()
    for dx in range(-3, 4):
        for dy in range(-3, 4): hoog = np.maximum(hoog, np.roll(l, (dy, dx), (0, 1)))
    v = np.where(l < 42, 0., .25 + .75 * np.clip((l / np.maximum(hoog, 1) - .42) / .58, 0, 1)); v = np.where(m, v, np.nan); ys, xs = np.nonzero(m); v = v[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    if spiegel: v = v[:, ::-1]
    h, b = v.shape; h2, b2 = max(1, round(h * schaal)), max(1, round(b * schaal))
    if schaal == 1: u = v
    else:                                                        # verkleinen op oppervlak; lijnen tellen zwaarder zodat de vorm leesbaar blijft
        g = 8; G = np.repeat(np.repeat(v, g, 0), g, 1); Y = (np.arange(h2 * 4) + .5) / (h2 * 4) * h * g; X = (np.arange(b2 * 4) + .5) / (b2 * 4) * b * g; q = G[Y.astype(int)][:, X.astype(int)].reshape(h2, 4, b2, 4).transpose(0, 2, 1, 3).reshape(h2, b2, 16)
        vol = (~np.isnan(q)).mean(-1); q0 = np.where(np.isnan(q), 0, q); gem = q0.sum(-1) / np.maximum((~np.isnan(q)).sum(-1), 1); u = np.where(vol > .45, gem, np.nan)
    t = np.where(np.isnan(u), -1, np.where(u < (.12 if schaal == 1 else .30), 4, np.where(u < .48, 3, np.where(u < .70, 2, np.where(u < .90, 1, 0))))); return t


class Doek:
    """tekenvel met genummerde kleuren, zodat het later in de paletten gepast kan worden. Kleur 0 is het verloop per beeldlijn"""
    def __init__(d, helling): d.img = np.zeros((H, W), int); d.kl = [(0, 0, 0)]; d.helling = helling
    def k(d, *kl): i = len(d.kl); d.kl += [tuple(int(v) for v in c) for c in kl]; return i
    def lucht(d): y = np.arange(H); q = np.stack([np.interp(y, [a for a, _ in d.helling], [c[i] for _, c in d.helling]) for i in range(3)], -1); return np.clip(np.round(q / 8) * 8, 0, 248).astype(np.uint8)
    def rgb(d): P = np.array(d.kl, np.uint8)[d.img]; m = d.img == 0; P[m] = d.lucht()[np.nonzero(m)[0]]; return P


def meng(a, b, f): return tuple(int(round(u * (1 - f) + v * f)) for u, v in zip(a, b))


# ---------------------------------------------------------------- het beeld van Jordi
BT = [(232, 224, 202), (204, 193, 169), (178, 166, 144), (162, 150, 126), (116, 104, 86), (61, 51, 37), (228, 106, 248), (190, 51, 223)]      # zes steentinten en twee paars
VOOR = (176, 67, 57, 12)                                                         # platform van de tegenstander: iets smaller dan gewoon
HART, TOP = 130, 8                                                               # hart van de middelste kop en bovenkant van het slapende beeld


def beeld(stand):
    a = np.array(Image.open(f'{HIER}/bron/hydreigon_beeld_{stand}.png').convert('RGBA')).astype(int); m = a[..., 3] > 0; t = np.where(m, ((a[..., None, :3] - np.array(BT)) ** 2).sum(-1).argmin(-1), -1); h, b = t.shape
    wit = np.pad(t == 0, 2); leeg = np.pad(t < 0, 2, constant_values=True); blok = np.zeros_like(wit)      # losse witte pixels aan de rand: wit dat nergens twee bij twee is, vlak bij de buitenkant
    for dy in (0, -1):
        for dx in (0, -1): q = np.roll(wit, (dy, dx), (0, 1)); blok |= q & np.roll(q, 1, 0) & np.roll(q, 1, 1) & np.roll(q, (1, 1), (0, 1))
    blok |= wit & (np.roll(blok, 1, 0) | np.roll(blok, -1, 0) | np.roll(blok, 1, 1) | np.roll(blok, -1, 1))      # hoornpunten horen bij het beeld
    bij = np.any([np.roll(leeg, (dy, dx), (0, 1)) for dy in (-1, 0, 1) for dx in (-1, 0, 1)], 0); los = (wit & ~blok & bij)[2:-2, 2:-2]
    for y, x in zip(*np.nonzero(los)):
        om_ = [t[c, e] if 0 <= c < h and 0 <= e < b else -1 for c in range(y - 1, y + 2) for e in range(x - 1, x + 2) if (c, e) != (y, x)]; vol = [c for c in om_ if c > 0]; t[y, x] = max(sorted(set(vol)), key=vol.count) if len(vol) >= 4 else -1
    return t


def uitlijnen():
    """verschuiving van het wakkere beeld waarbij romp en staart samenvallen met het slapende"""
    a, b = beeld('slaapt'), beeld('wakker'); beste = None
    for dy in range(0, 20):
        for dx in range(0, 20):
            u, v = a[46:74, 33:66], b[46 + dy:74 + dy, 33 + dx:66 + dx]
            if u.shape == v.shape:
                f = (u != v).mean()
                if beste is None or f < beste[0]: beste = (f, dx, dy)
    return beste


def zet_beeld(d, stand, st):
    """plakt het beeld op zijn vaste plek; geeft het masker"""
    t = beeld(stand); f, dx, dy = uitlijnen(); x0, y0 = HART - 49, TOP
    if stand == 'wakker': x0, y0 = x0 - dx, y0 - dy
    vol = np.full((H + 128, W + 256), -1); vol[64 + y0:64 + y0 + t.shape[0], 128 + x0:128 + x0 + t.shape[1]] = t; T = vol[64:64 + H, 128:128 + W]; m = T >= 0; d.img[m] = (st + T)[m]; return m


# ---------------------------------------------------------------- bouwdelen
def zet_steen(d, t, x, voet, r, licht=None, laag=None, onder=.35):
    """steenbeeld t (zie steen) met het midden op x en de voet op beeldlijn voet. r = eerste van vijf tinten. licht = (kant, kleur): lichtrand aan die kant; laag = kleur van de gloed die van onderen komt"""
    h, b = t.shape; y0, x0 = int(voet) - h, int(x) - b // 2; vol = np.full((H + 128, W + 256), -1); vol[y0 + 64:y0 + 64 + h, x0 + 128:x0 + 128 + b] = t; T = vol[64:64 + H, 128:128 + W]; m = T >= 0; d.img[om(m)] = r + 4; d.img[m] = (r + T)[m]
    if licht is not None:
        k = licht                                                # gloed van onderen: per beeldlijn de buitenste twee pixels aan de kant van het kanaal
        for y in range(max(0, int(voet - h * onder)), min(H, int(voet))):
            xs = np.nonzero(m[y])[0]
            if len(xs): e = xs.max() if k > 0 else xs.min(); d.img[y, e] = laag; d.img[y, np.clip(e - k, 0, W - 1)] = laag + 1
    return m


def podium(d, p, dik, r, lijn, seed=1, zon=0., gleuf=None):
    """rond podium uit een stuk steen: gehakte rand, een ring van schubben, een zijkant met een band. r = eerste van vijf tinten, licht eerst; gleuf = kleur die in de band gloeit"""
    cx, cy, a, b = p; f = schijf(p); u = (xx - cx) / a; v = (yy - cy) / b; zij = np.zeros((H, W), bool); sch = zij.copy()
    for k in range(1, dik + 1): zij |= schijf((cx, cy + k, a, b)) < 1
    for k in range(1, dik + 4): sch |= schijf((cx + 3, cy + k, a + 1, b)) < 1
    zij &= f >= 1; d.img[sch & ~zij & (f >= 1)] = lijn; zk = cy + b * np.sqrt(np.clip(1 - u * u, 0, 1)); w = yy - zk; t = 2 + trap(np.abs(u - zon * .6), .62, 1.15); d.img[zij] = (r + t)[zij]
    ho = np.arcsin(np.clip(u, -1, 1)); g = np.cumsum(np.random.default_rng(seed).uniform(.7, 1.5, 13)); g = g / g[-1] * np.pi - np.pi / 2; i = np.searchsorted(g, ho); d.img[zij & (i != np.roll(i, 1, 1)) & (np.abs(u) < .96)] = lijn
    band = zij & (w > dik * .42) & (w < dik * .42 + 2); d.img[band] = lijn if gleuf is None else gleuf + 1
    if gleuf is not None: d.img[zij & (w >= dik * .42 + 2) & (w < dik * .42 + 3)] = gleuf + 2
    d.img[zij & (w > dik - 1.2)] = lijn; top = f < 1; d.img[top] = r + 1; ring = top & (f > .84); an = np.arctan2(v, u) / (2 * np.pi) * 22; vak = np.floor(an + .3).astype(int); d.img[ring & (u * np.sign(zon) + .5 * v > -.15)] = r + 0
    d.img[ring & (vak != np.roll(vak, 1, 1)) & (np.abs(u) > .12)] = r + 2; d.img[ring & (vak != np.roll(vak, 1, 0)) & (np.abs(u) > .5)] = r + 2; bi = f < .84; d.img[bi & om(~bi)] = r + 2; bi = f < .50; d.img[bi & om(~bi)] = r + 2
    # getrapte ruit, het Andesmotief van haar harnas
    t = np.floor(np.abs(u) * 15) + np.floor(np.abs(v) * 6 + .5) * 2.4; d.img[top & (t < 5) & (f < .5)] = r + 2; d.img[top & (t < 2.4)] = r + 1
    d.img[top & (f > .96) & (v > .1)] = r + 0; return f


def straal(d, m, x0, x1, y0, c, seed, dun=1.):
    """vallende lava of water in masker m: lange banen van ongelijke breedte die naar beneden uitlopen in tongen"""
    r = np.random.default_rng(seed); d.img[m] = c + 1; x = x0 - 1.
    while x < x1:
        b = r.uniform(3.4, 6.) * dun; ph = r.uniform(0, 40); le = r.uniform(30, 46); mid = x + b / 2 + .7 * np.sin(yy * .11 + ph); u = (xx + .5 - mid) / (b / 2); f = ((yy + ph + 5 * u * u) % le) / le
        d.img[m & (u > .60) & (u < 1.05) & (f > .25)] = c + 2; d.img[m & (np.abs(u + .1) < .55) & (f < .55)] = c + 0; x += b


# ================================================================ A. de tempelhal
def dragon_a(stand='slaapt'):
    d = Doek([(0, (24, 20, 64)), (56, (56, 44, 112)), (111, (32, 24, 72))]); CX, HY, F, E = 130, 36., 170., 6.; st = d.k(*BT)
    basis = [(190, 182, 226), (142, 128, 190), (102, 88, 154), (68, 54, 116), (28, 18, 60)]; waas = (112, 104, 178); RA = [d.k(*[meng(c, waas, f) for c in basis]) for f in (0., .34, .60)]
    la = d.k((255, 236, 140), (252, 152, 56), (212, 72, 48), (122, 32, 66)); wt = d.k((206, 246, 252), (88, 190, 230), (44, 118, 196), (32, 62, 142)); li = d.k((132, 120, 204), (96, 84, 168)); r0 = RA[0]
    z = np.where(yy + .5 > HY + 1, F * E / np.maximum(yy + .5 - HY, .5), 1e9); X = (xx + .5 - CX) * z / F; eind = 100.
    # zijwanden: reusachtige pijlers met donkere nissen ertussen, naar achteren lichter
    zw = 31 * F / np.maximum(np.abs(xx + .5 - CX), .5); Y = E - (yy + .5 - HY) * zw / F; wand = zw < eind; q = (zw - 6) % 18; R4 = np.array(RA)[trap(zw, 52, 76)]
    pijler = q < 7.; t = np.where(pijler, np.where(q < 1.3, 2, 3), 4); t = np.where((Y > 19) & (Y < 21), 2, np.where((Y > 18.2) & (Y <= 19), 4, np.where(Y >= 21, 3, t))); d.img[wand] = (R4 + t)[wand]
    # achterwand: een diepe donkere apsis; van boven valt een schacht licht
    ach = ~wand; Ya = E - (yy + .5 - HY) * eind / F; Xa = (xx + .5 - CX) * eind / F; boog = np.where(Ya > 12, np.hypot(Xa, (Ya - 12) * .9), np.abs(Xa)); d.img[ach] = RA[2] + 3
    d.img[ach & (boog < 23.5)] = RA[2] + 2; d.img[ach & (boog < 22.4)] = RA[2] + 4; d.img[ach & (boog < 20.4)] = L
    k = ach & (boog < 20.4); br = 15 + (yy + 10) * .34; ex = np.abs(xx + .5 - CX - 4); d.img[k & (ex < br)] = li + 1; d.img[k & (ex < br * .62)] = li + 0
    # vloer: middenpad met glans van de lichtschacht, aan weerszijden een kanaal, daarachter de rand waar de beelden op staan
    v = (yy > HY + 9) & (z < eind); aX = np.abs(X); Rv = np.array(RA)[trap(z, 32, 56)]; d.img[v] = (Rv + 3)[v]; pad = v & (aX < 9); d.img[pad] = (Rv + 2)[pad]; i = np.floor(np.log(z) * 5.).astype(int); voeg = pad & (i != np.roll(i, 1, 0)); lg = pad & (np.floor((X + 100 + 2.2 * (i % 2)) / 4.4) != np.floor((np.roll(X, 1, 1) + 100 + 2.2 * (i % 2)) / 4.4)); voeg |= lg; d.img[voeg] = (Rv + 3)[voeg]
    gl = pad & ~voeg & (np.hypot(X / 9.5, (z - 52) / 22) < 1); d.img[gl] = (Rv + 1)[gl]; gl &= np.hypot(X / 6.5, (z - 54) / 15) < 1; d.img[gl] = (Rv + 0)[gl]; k = pad & (aX > 8.); d.img[k] = (Rv + 1)[k]
    for kant, c in ((-1, la), (1, wt)):
        k = v & (X * kant >= 9) & (X * kant < 19.); gf = np.sin(z * .36 + 1.9 * np.sin(aX * .8 + z * .09)) + .5 * np.sin(z * .17 + aX * .7); d.img[k] = c + 2; d.img[k & (gf > .15)] = c + 1; d.img[k & (gf > 1.05)] = c + 0; d.img[k & (gf < -1.05)] = c + 3; d.img[k & (z > 60)] = c + 1; d.img[k & (z > 60) & (np.abs(aX - 14) < 2)] = c + 0; d.img[k & (aX < 9.8)] = c + 3
        k = v & (X * kant >= 19) & (X * kant < 20); d.img[k] = (Rv + 0)[k]
    # beelden op sokkels, van achter naar voren
    for x0, x1, c, sd in ((70, 82, la, 2), (178, 190, wt, 5)): m = (xx >= x0) & (xx < x1) & (yy < 48); straal(d, m, x0, x1, 0, c, sd); d.img[(yy < 48) & ((xx == x0 - 1) | (xx == x1))] = RA[2] + 4; m = (np.hypot((xx - (x0 + x1) / 2) / 10, (yy - 48) / 2.4) < 1); d.img[m] = c + 0
    for j, (zz, sc, l_, r_) in enumerate(((54., .74, 'tyranitar', 'goodra'), (36.5, 1., 'dragonite', 'salamence'))):
        Rj = RA[1 - j]
        for kant, nm in ((-1, l_), (1, r_)):
            c = la if kant < 0 else wt; sh = F / zz; px = CX + kant * 26.6 * sh; vy = HY + E * sh; bw, hh = 6.4 * sh, 1.7 * sh; s_ = (xx + .5 - px) * -kant; m = (np.abs(s_) < bw) & (yy >= vy - hh) & (yy < vy); d.img[m] = Rj + 2; d.img[m & (s_ > bw * .5)] = Rj + 1; d.img[m & (s_ < -bw * .4)] = Rj + 3
            d.img[m & (yy < vy - hh + max(1, .4 * sh))] = Rj + 0; d.img[m & (yy >= vy - max(1, .55 * sh)) & (s_ > -bw * .4)] = c + 2; d.img[om(m)] = Rj + 4; zet_steen(d, steen(nm, sc, spiegel=kant < 0), px, vy - hh + 1, Rj, *((-kant, c + 1) if j else ()))
    for x in (-15, 15): k = (np.abs(xx - HART - x) < 1.1) & (yy < 40); d.img[k & (yy % 5 < 4)] = r0 + 3; d.img[k & (yy % 5 < 3) & (xx == HART + x)] = r0 + 1                     # kettingen
    zet_beeld(d, stand, st); podium(d, VOOR, 8, r0, r0 + 4, 3, -.5, wt); podium(d, ME, 9, r0, r0 + 4, 5, .5, la); return d


# ================================================================ B. de ruine in de wolken
def wolk(d, koppen, c, plat, seed=1):
    """wolkenbank van stapelkoppen (x, y, breedte, hoogte) in de stijl van Cloud Concourse; onder de koppen loopt de bank vol door tot plat"""
    g = np.random.default_rng(seed); oud = d.img.copy()
    for x, y, b, h in koppen:
        d.img[(np.abs(xx - x) < b * .98) & (yy >= y)] = c + 2; bol = []
        for u, k, f in ((-.62, .34, .50), (.60, .36, .44), (0., .46, .92), (-.80, .28, .16), (.82, .30, .12), (-.30, .38, .40), (.34, .40, .34)): a = b * k * g.uniform(.92, 1.1); bol.append((x + u * b * .9 + g.uniform(-1, 1), y - h * f + a * .55, a, a * .74))
        pluis(d.img, bol, [c, c + 1, c + 2, c + 3], (.66, .26, -.16), 2)
    d.img[yy >= plat] = oud[yy >= plat]


def rots(d, m, top, r, seed, breed=9.):
    """steile rotswand in masker m onder de lijn top: grote schuine platen, licht van links, met enkele richels. r = eerste van vijf tinten"""
    g = np.random.default_rng(seed); x = np.cumsum(g.uniform(.5, 1.5, 60)) * breed - 20; hel = g.uniform(-.22, .22, 61); kant = g.integers(0, 3, 61); dy = yy - top; sx = xx + dy * .10 + 1.6 * np.sin(dy * .22 + seed); i = np.searchsorted(x, sx); u = sx - np.where(i > 0, x[np.clip(i - 1, 0, 59)], -20)
    rl = g.uniform(8, 26, 61)[i]; laag = (dy > rl + 2 * np.sin(xx * .3)); t = 1 + kant[i] + laag * (kant[i] == 0); t = np.where(u < 1, np.minimum(t, 1), t); t = np.where(np.abs(dy - rl - 2 * np.sin(xx * .3)) < .7, np.maximum(t - 1, 0), t); d.img[m] = (r + np.minimum(t, 3))[m]; naad = m & (i != np.roll(i, 1, 1)) & (g.random(61)[i] < .7); d.img[naad] = r + 4


def dragon_b(stand='slaapt'):
    d = Doek([(0, (34, 38, 104)), (22, (70, 58, 138)), (42, (146, 84, 150)), (56, (226, 126, 138)), (66, (252, 182, 142)), (111, (180, 110, 160))]); st = d.k(*BT)
    ro = d.k((226, 168, 160), (160, 108, 146), (112, 76, 128), (76, 52, 104), (36, 24, 66)); wo = d.k((255, 236, 206), (252, 194, 172), (214, 142, 172), (150, 104, 168)); ve = d.k((150, 92, 158), (116, 74, 146)); la = d.k((255, 240, 150), (255, 164, 62), (222, 80, 50), (122, 34, 66)); wt = d.k((226, 250, 255), (120, 202, 238), (64, 132, 206), (44, 76, 156)); zo = d.k((255, 250, 216), (255, 216, 150))
    # zon en verre bergen met terrassen
    q = np.hypot(xx - 43, yy - 48); d.img[q < 14.5] = zo + 1; d.img[q < 11.5] = zo + 0
    x = np.arange(W); berg = 58 - 17 * np.exp(-((x - 58) / 17.) ** 2) - 12 * np.exp(-((x - 92) / 20.) ** 2) - 20 * np.exp(-((x - 212) / 22.) ** 2) - 9 * np.exp(-((x - 176) / 18.) ** 2) - 6 * np.exp(-((x - 246) / 14.) ** 2) + 1.2 * np.sin(x * .5) + .8 * np.sin(x * 1.13); m = yy > berg[None]; d.img[m] = ve + 0; d.img[m & (np.roll(berg, -5)[None] + (yy - berg[None]) * .25 > berg[None] + 1.2)] = ve + 1
    wolk(d, [(6, 72, 22, 14), (76, 74, 24, 13), (42, 78, 22, 17), (222, 70, 26, 13), (250, 74, 20, 12)], wo, 90, 3)
    # de gebroken ring waar het beeld in hangt
    X, Y = xx + .5 - HART, yy + .5 - 42; R, A = np.hypot(X, Y), np.degrees(np.arctan2(-Y, X)); bin_ = 56 + .5 * np.sin(A * .12); buit = 72 + .7 * np.sin(A * .09)
    ring = (R > bin_) & (R < buit) & (yy < 62) & ~((X > 0) & (yy + (X - 60) * .6 + 1.6 * np.sin(X * .45) < 19)); i = np.floor((A + 360) / 13.5).astype(int); t = np.where(X < 0, 2, 1); t = np.where(R > buit - 4, np.where(X < 0, 0, 3), t); t = np.where(R < bin_ + 4.5, np.where(X < 0, 3, 0), t); d.img[ring] = (ro + t)[ring]; d.img[ring & (i != np.roll(i, 1, 0))] = ro + 4; k = ring & (np.abs(R - 63) < 1.); d.img[k] = ro + 3; d.img[om(ring)] = ro + 4; d.img[ring & op(~ring, 0, 1)] = ro + 0
    # plateau onder de ring en de beide terrassen
    top = 59 + 1.2 * np.sin(x * .16) + .8 * np.sin(x * .41); m = (yy >= top[None]) & (xx > 50 + (yy - 58) * .55 + 2 * np.sin(yy * .5)) & (xx < 214 - (yy - 58) * .5); rots(d, m, top[None], ro, 4); d.img[m & (yy < top[None] + 4)] = ro + 1; d.img[m & (yy < top[None] + 1)] = ro + 0; d.img[om(m)] = ro + 4
    for x0, x1, c, sd in ((88, 101, la, 3), (107, 118, wt, 8)):
        k = (xx >= x0 + 1.2 * np.sin(yy * .2)) & (xx < x1 + 1.4 * np.sin(yy * .17 + 1)) & (yy >= top[None] - 0) ; straal(d, k, x0 - 2, x1 + 2, 59, c, sd); d.img[k & (yy < top[None] + 2)] = c + 0; d.img[(op(k, 1, 0) | op(k, -1, 0)) & ~k & m] = ro + 4
    wolk(d, [(64, 108, 24, 14), (150, 108, 28, 15), (206, 108, 26, 17), (108, 112, 30, 18), (236, 112, 22, 12)], wo, 118, 6)
    for kant, xr, yt, c, sd in ((-1, 38, 58, la, 5), (1, 218, 40, wt, 7)):         # terrassen vooraan: drie treden, uit de bovenste goot valt de stroom
        for j in range(3):
            ty = yt + j * (11 if kant < 0 else 12); rr = xr + (j * 7 - 8) * -kant; m = ((xx < rr + 1.2 * np.sin(yy * .6)) if kant < 0 else (xx > rr + 1.2 * np.sin(yy * .6))) & (yy >= ty); rots(d, m, ty, ro, sd + j, 8.); d.img[m & (yy < ty + 3)] = ro + 1; d.img[m & (yy < ty + 1)] = ro + 0; d.img[om(m)] = ro + 4
        x0, x1 = (5, 18) if kant < 0 else (229, 241); k = (xx >= x0 + np.sin(yy * .2)) & (xx < x1 + np.sin(yy * .16 + 1)) & (yy >= yt); d.img[(op(k, 1, 0) | op(k, -1, 0)) & ~k] = ro + 4; straal(d, k, x0 - 2, x1 + 2, yt, c, sd + 9); d.img[k & (yy < yt + 2)] = c + 0
    wolk(d, [(6, 116, 20, 15), (142, 118, 24, 13), (246, 118, 26, 15)], wo, 126, 8)
    for dx in (-15, 15): k = (np.abs(xx - HART - dx) < 1.1) & (yy < 40); d.img[k & (yy % 5 < 4)] = ro + 4; d.img[k & (yy % 5 < 3) & (xx == HART + dx)] = ro + 1
    zet_beeld(d, stand, st); podium(d, VOOR, 8, ro, ro + 4, 3, -.5); podium(d, ME, 9, ro, ro + 4, 5, -.5); return d


# ================================================================ C. de gong tussen vuur en water
def dragon_c(stand='slaapt'):
    d = Doek([(0, (16, 12, 44)), (56, (40, 26, 74)), (111, (14, 10, 40))]); st = d.k(*BT); HZ = 57; r_ = d.k((150, 130, 178), (104, 86, 140), (72, 56, 108), (46, 34, 78), (18, 12, 42)); la = d.k((255, 240, 150), (255, 150, 56), (206, 62, 50), (124, 30, 62)); wt = d.k((222, 250, 255), (96, 196, 236), (44, 114, 196), (32, 58, 138)); go = d.k((255, 226, 138), (214, 146, 70), (150, 86, 62), (98, 52, 62), (62, 32, 58))
    X, Y = xx + .5 - HART, yy + .5 - 31
    # de twee wanden: een donker gordijn met heldere banen, over uitstekende richels
    for kant, c, sd in ((-1, la, 4), (1, wt, 9)):
        rnd = 61 + 3 * np.sin(yy * .17 + sd) + 1.5 * np.sin(yy * .43); m = (X * kant > rnd) & (yy < HZ); d.img[m] = c + 3; g = np.random.default_rng(sd); x = 60.
        while x < 142:                                           # brede zachte banen, met daarin een paar heldere kernen
            b = g.uniform(11., 17.); ph = g.uniform(0, 6); u = (X * kant - x - b / 2 - 1.1 * np.sin(yy * .09 + ph)) / (b / 2); k = m & (np.abs(u) < .86); d.img[k] = c + 2; f = ((yy + ph * 9 + 5 * u * u) % 46) / 46
            for o, w_ in ((-.22, .34), (.52, .12)): k2 = k & (np.abs(u - o) < w_ + .06 * np.sin(yy * .3 + ph)) & ((f + o) % 1 < .72); d.img[k2] = c + 1; d.img[k2 & (w_ > .2) & (np.abs(u - o) < w_ * .42) & ((f + o) % 1 < .40)] = c + 0
            x += b
        for y0, a, b in ((22, 62, 84), (38, 90, 118), (12, 112, 140)):
            w_ = (X * kant - (a + b) / 2) / ((b - a) / 2); rl = m & (np.abs(w_) < 1) & (yy >= y0 + .6 * np.sin(xx * .3)) & (yy < y0 + 2 + 6 * (1 - w_ * w_) + np.sin(xx * .8)); d.img[rl] = r_ + 3; d.img[rl & (yy < y0 + 3)] = r_ + 2; d.img[rl & ~op(rl, 0, 1)] = c + 0; d.img[rl & ~op(rl, 0, -1)] = r_ + 4
        e = m & (X * kant < rnd + 2); d.img[e] = c + 2
        for b0, w_, sd2 in ((58, 7, 1),): k = (X * kant > np.minimum(b0 + 1.5 * np.sin(yy * .3 + sd), rnd - 1)) & (X * kant < np.maximum(b0 + w_ + 2 * np.sin(yy * .21), rnd + 3)) & (yy < HZ); d.img[k] = r_ + 3; d.img[k & ~op(k, -kant, 0)] = c + 2; d.img[k & ~op(k, kant, 0)] = r_ + 4
    # de gong
    R = np.hypot(X, Y); A = np.arctan2(Y, X); m = R < 54; d.img[m] = go + 3; li = -X * .6 - Y * .8
    d.img[m & (R > 49)] = go + 1; d.img[m & (R > 49) & (li > 18)] = go + 0; d.img[m & (R > 49) & (li < -18)] = go + 2; d.img[m & (np.abs(R - 49) < .7)] = go + 4; d.img[om(m)] = r_ + 4
    q = (A / (2 * np.pi) * 26) % 1 - .5; bg = 41 + 5.5 * np.sqrt(np.clip(1 - (q * 2) ** 2, 0, 1)); d.img[m & (R < bg) & (R > 33)] = go + 2; d.img[m & (np.abs(R - bg) < .75) & (R > 33)] = go + 4; k = R < 33; d.img[k] = go + 4; d.img[om(k)] = go + 2
    for dx in (-15, 15): k = (np.abs(X - dx) < 1.1) & (yy < 34); d.img[k & (yy % 5 < 4)] = r_ + 4; d.img[k & (yy % 5 < 3) & (np.abs(X - dx) < .6)] = go + 1
    # spiegelvloer: alles erboven op zijn kop, donkerder en met rimpels
    zet_beeld(d, stand, st); bron_ = d.img.copy(); don = {st + k: r_ + (2 if k < 4 else 3) for k in range(8)}      # het beeld spiegelt als rustig silhouet
    for k in range(4): don[la + k] = la + min(k + 1, 3); don[wt + k] = wt + min(k + 1, 3)
    for k in range(5): don[r_ + k] = r_ + min(k + 1, 4); don[go + k] = go + min(k + 1, 4)
    don[la] = la + 2; don[wt] = wt + 2; don[la + 1] = la + 2; don[wt + 1] = wt + 2; don[la + 2] = la + 3; don[wt + 2] = wt + 3; lut = np.arange(len(d.kl)); 
    for a, b in don.items(): lut[a] = b
    for y in range(HZ, H):
        n = y - HZ; sy = int(HZ - 2 - n * 1.02); golf = int(round((.8 + n * .025) * np.sin(n * .30 + 1.2 * np.sin(n * .11)))); d.img[y] = lut[bron_[max(sy, 0)][np.clip(np.arange(W) + golf, 0, W - 1)]]
    d.img[HZ] = r_ + 2; d.img[HZ + 1] = r_ + 4; g = np.random.default_rng(3)
    for y in (62, 66, 71, 77, 84, 92, 101):                      # glans in groepjes: rimpels die naar voren breder worden
        for x in g.uniform(0, 256, 3):
            for q in range(2): l_ = g.uniform(5, 11) * (y / 78); k = (yy == y + 2 * q) & (np.abs(xx - x - 5 * q) < l_); d.img[k] = np.where(xx < HART - 66, la + 2, np.where(xx > HART + 66, wt + 2, r_ + 2))[k]
    zet_beeld(d, stand, st)
    podium(d, VOOR, 8, r_, r_ + 4, 3, -.5, wt); podium(d, ME, 9, r_, r_ + 4, 5, .5, la); return d


ZALEN = dict(a=dragon_a, b=dragon_b, c=dragon_c)


# ================================================================ vel en proeven
TEKST, KNOP = (0, 15, 116, 36), (128, 77, 239, 102)


def mon(naam, kant):
    a = np.array(Image.open(f'{GP}{naam}/{kant}.png'))[:64, :64]; P = np.array([[int(q) for q in l.split()] for l in open(f'{GP}{naam}/normal.pal').read().split('\n')[3:19]], np.uint8); o = np.zeros((64, 64, 4), np.uint8); o[..., :3] = P[a % 16]; o[..., 3] = (a % 16 > 0) * 255; return Image.fromarray(o)


def gevecht(a, foe='dragonite', ik='blastoise', kaders=True):
    im = Image.fromarray(a[:, :240]).convert('RGBA'); f = mon(foe, 'anim_front'); im.paste(f, (144, 5), f); r = mon(ik, 'back'); im.paste(r, (32, 50), r); q = ImageDraw.Draw(im)
    for k in (TEKST, KNOP): q.rectangle(k, fill=(40, 44, 56), outline=(230, 230, 230))
    return im.convert('RGB')


def zichtbaar(stand, foe):
    """welk deel van het beeld vrij blijft in het gevechtsscherm: heel, middelste kop, linker armkop"""
    d = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); st = d.k(*BT); m = zet_beeld(d, stand, st) & (xx < 240); dek = schijf(VOOR) < 1
    for k in (TEKST, KNOP): dek |= (xx >= k[0]) & (xx <= k[2]) & (yy >= k[1]) & (yy <= k[3])
    for naam, kant, x0, y0 in ((foe, 'anim_front', 144, 5), ('blastoise', 'back', 32, 50)): a = np.array(mon(naam, kant))[..., 3] > 0; v = np.zeros((H + 64, W + 64), bool); v[y0:y0 + 64, x0:x0 + 64] = a; dek |= v[:H, :W]
    kop = (HART - 14, HART + 13, 8, 42) if stand == 'slaapt' else (HART - 14, HART + 13, 0, 32); arm = (92, 112, 34, 60); out = []
    for z in (m, m & (xx >= kop[0]) & (xx < kop[1]) & (yy >= kop[2]) & (yy < kop[3]), m & (xx >= arm[0]) & (xx < arm[1]) & (yy >= arm[2]) & (yy < arm[3])): out.append(round(100 * (z & ~dek).sum() / z.sum()))
    return out


def vel(uit):
    from PIL import ImageFont
    B, R = 240, 112; s2 = 3; w = B * s2; v = Image.new('RGB', (w * 2 + 60, (R * s2 * 2 + 90) * 3 + 60), (24, 24, 32)); q = ImageDraw.Draw(v); f = ImageFont.load_default(26); y = 20
    for z, naam in (('a', 'A. De tempelhal'), ('b', 'B. De ruine boven de wolken'), ('c', 'C. De gong tussen vuur en water')):
        a, w_ = ZALEN[z]('slaapt').rgb(), ZALEN[z]('wakker').rgb(); q.text((20, y), naam, fill=(255, 255, 255), font=f); y += 40
        for i, im in enumerate((Image.fromarray(a[:, :240]), Image.fromarray(w_[:, :240]), gevecht(a), gevecht(w_, 'butterfree'))): v.paste(im.resize((w, R * s2), 0), (20 + (i % 2) * (w + 20), y + (i // 2) * (R * s2 + 10)))
        y += R * s2 * 2 + 50
    v.crop((0, 0, v.width, y)).save(uit)


if __name__ == '__main__' and len(sys.argv) == 1:
    vel(HIER + '/vel_dragon_keuze.png'); import gevechtsachtergronden as G, tempfile; G.OUT = tempfile.mkdtemp()
    for z_, st_ in ((z_, st_) for z_ in 'abc' for st_ in ('slaapt', 'wakker')):                      # past het in vier paletten?
        d = ZALEN[z_](st_); s = Scene('dragon_' + z_); s.kleur = [((255, 0, 255),) * 3] + [(c,) * 3 for c in d.kl[1:]]; s.helling = [(y, c, c, c) for y, c in d.helling]; s.img = d.img.copy(); s.schaduw = [(40, 30, 60)] * 3; G.inpakken(s)
        print('zaal', z_, st_, 'kleuren', len(np.unique(d.img)), 'meeste kleuren in een tegel', max(len(np.unique(d.img[y:y + 8, x:x + 8])) for y in range(0, H, 8) for x in range(0, W, 8)))
    for st_ in ('slaapt', 'wakker'):
        for foe in ('dragonite', 'butterfree', 'steelix', 'pikachu'): print(st_, foe, 'zichtbaar % (beeld, middelste kop, linker armkop):', zichtbaar(st_, foe))
if __name__ == '__main__' and len(sys.argv) > 2:                                  # kijkhulp: python3 dragon_keuze.py a uit.png [wakker]
    print(uitlijnen()); Image.fromarray(ZALEN[sys.argv[1]](*sys.argv[3:]).rgb()[:, :240]).resize((1920, 896), 0).save(sys.argv[2])
