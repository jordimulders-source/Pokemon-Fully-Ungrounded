"""Ronde 6, groep finale_dragon: de zaal van Amara (Dragon, Las Ruincas) en wat er gebeurt bij haar laatste Pokemon (docs/concept/GYM_FINALES.md).
gym_dragon = de rustige zaal uit dragon_c2.py (bit voor bit dat beeld), lava en water stromen.  b1-b8 = het beeld van Hydreigon barst open, slaat de vleugels uit en schiet uit drie bekken Dragon Pulse; links spat lava op, rechts water.
finale_dragon_1 = de stand: Dragon Pulse in stoten (eerst de twee armkoppen, dan de middelste kop), daarna een pauze waarin lava en water opspatten.
Zaal en beeld komen ongewijzigd uit dragon_c2.py en bron/; dit bestand voegt alleen licht, puls en vloeistof toe, in de kleuren die er al zijn.
Gebruik: python3 bouw.py finale_dragon     daarna python3 finale_dragon.py [uit.gif] = vel_finale_dragon.png en de film op echt tempo"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
import dragon_c2 as C
from dragon_c2 import W, H, L, ME, VOOR, HART, HZ, X_, xx, yy, om, op, trap, schijf, pluis, RICHELS, STROMEN, Doek, Scene

ST, R, LA, WT, GO = 1, 9, 14, 18, 22                                              # eerste nummer van steen (6 + 2 paars), rots (5), lava (4), water (4), goud (5)
P1, P2, KERN = 7, 8, WT                                                           # lichtblauw, indigo, witte kern van de puls
PULS = (96, 96, 240), (64, 64, 192)                                               # het blauw van de move zelf (graphics/battle_anims/sprites/dragon_pulse.png); Jordi, 31 dec: "Dragon Pulse is een andere kleur toch?"
BEK = {'links': (99, 50), 'midden': (130, 26), 'rechts': (162, 39)}               # de drie bekken van het wakkere beeld


def zaal(stand, _c={}):
    """de zaal van dragon_c2, plus maskers: het beeld en wat er voor staat (podia)"""
    if stand not in _c:
        d = C.dragon_c2(stand); e = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); b = C.zet_beeld(e, stand, e.k(*C.BT)); pod = np.zeros((H, W), bool)
        for p, dik in ((VOOR, 8), (ME, 9)):
            for k in range(dik + 1): pod |= schijf((p[0], p[1] + k, p[2], p[3])) < 1
            pod |= (om(schijf(p) < 1)) & (yy <= p[1])
        im = d.img.copy(); im[:, 240:] = im[:, 239:223:-1]                             # buiten beeld: gespiegeld, dat kost geen tegels en geeft bij schudden geen naad
        _c[stand] = dict(d=d, img=im, beeld=b & ~pod, pod=pod)
    return _c[stand]


def nieuw(naam, stand='wakker'):
    z = zaal(stand); s = Scene(naam); s.kleur = [((255, 0, 255),) * 3] + [(c,) * 3 for c in z['d'].kl[1:]]; s.kleur[P1], s.kleur[P2] = (PULS[0],) * 3, (PULS[1],) * 3; s.helling = [(y, c, c, c) for y, c in z['d'].helling]; s.schaduw = [(40, 30, 60)] * 3; s.zacht = False
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.img = z['img'].copy(); return s


# ---------------------------------------------------------------- lava en water die stromen
GOLF = {-1: (.13, .105), 1: (.18, .15)}                                             # rimpels per lijn van de bewegende glans


def tinten(kant, f, n, welke=None):
    """de tinten van de wand zoals wand() ze rekent, met de lichte kernen f/n van een golf verder naar beneden; f = 0 geeft precies het gewone beeld"""
    U = X_ * kant; s = U.copy(); open_ = np.zeros((H, W), bool); taai = kant < 0
    for cx, y0, b, dik, diep in RICHELS[kant]:
        dy = yy - y0; o = np.where(dy < -4, 0., np.where(dy < 0, b * np.sqrt(np.clip(1 - (dy / 5.) ** 2, 0, 1)), b * np.clip(1 - np.clip((dy - dik * .3) / diep, 0, 1) ** 1.7, 0, 1) ** .85)); R_ = b + 15.; u = s - cx; a = np.abs(u); s = np.where(a < R_, cx + np.sign(u) * np.clip(a - o, 0, None) * R_ / np.maximum(R_ - o, 1), s); open_ |= (a < o) & (dy >= 4)
    hoog = np.full((H, W), -9.); nr = np.zeros((H, W), int); mid = np.zeros((H, W))
    for i, (cx, b, _) in enumerate(STROMEN[kant]):
        ph = i * 2.4 + kant; q = 1.0 * np.sin(yy * .075 + ph) + .5 * np.sin(yy * .17 + ph * 2) if taai else .5 * np.sin(yy * .06 + ph); w = b * (1 + (.16 if taai else .10) * np.sin(yy * .11 + ph * 1.7)); u = (s - cx - q) / w; h = 1 - u * u; k = h > hoog; hoog = np.where(k, h, hoog); nr = np.where(k, i, nr); mid = np.where(k, u, mid)
    hl = np.array([q[2] for q in STROMEN[kant]])[nr]; ph = nr * 1.9 + kant; h2 = 1 - (mid + .16) ** 2 * 1.15; f0 = .13 if taai else .09; f1 = .105 if taai else .075; stap = 2 * np.pi * f / n; k0, k1 = GOLF[kant]
    # alleen de lichte kern beweegt; boven de richels (waar de stroom breekt) het meest
    duw = ((.40 if taai else .46) * (np.sin(yy * k1 + ph * 1.3 - stap) - np.sin(yy * k1 + ph * 1.3))) if f % n else 0.
    g1 = .86 - .40 * hl + .16 * np.sin(yy * f0 + ph); g0 = 1.27 - .42 * hl + .24 * np.sin(yy * f1 + ph * 1.3) + duw * (hl > (.7 if taai else .85)) * (1 if welke is None else np.isin(nr, welke)); return np.where(open_ | (hoog < .14), 3, np.where(h2 < g1, 2, np.where(h2 < g0, 1, 0)))


def oever(f, n, kant):
    """de voorste lavabulten zwellen om de beurt, het schuim kolkt; f = 0 is het gewone beeld"""
    d = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); d.img[:] = -1; x = xx + .5; w = 2 * np.pi * f / n
    if kant < 0:
        m = (X_ < -62) & (yy >= 55 + 1.6 * np.sin(x * .19)) & (yy < 60 + 1.5 * np.sin(x * .23 + 1)); d.img[m] = LA + 2
        for i, (bx, by, a, e) in enumerate(((60, 58.6, 8, 4.2), (24, 58, 12, 5.4), (43, 60.4, 13, 6.4), (6, 61, 14, 7.))):
            z = .17 * (np.sin(w + i * 1.7) - np.sin(i * 1.7)); g = 1.1 * (np.sin(w + i * 1.7) - np.sin(i * 1.7)); u, v = (x - bx) / a, (yy + .5 - by) / e; q = u * u + v * v + .09 * np.sin(np.arctan2(v, u) * 3 + bx); l_ = -.45 * u - .80 * v + .35 * np.sqrt(np.clip(1 - q, 0, 1)); k = q < 1; d.img[k] = (LA + trap(-l_, -.78 + z, -.20 + z * .8, .50))[k]; d.img[(q >= 1) & (q < 1.22) & (v > .15) & (x < 68)] = LA + 3
    else:
        t = np.zeros((H, W), int); B = [(196, 57.6, 8, 4.6), (210, 56.6, 9, 5.6), (224, 57.4, 9, 5.), (238, 56.4, 9, 5.8), (252, 57.4, 9, 5.), (203, 60, 8, 3.4), (217, 60.4, 9, 3.6), (231, 60.2, 9, 3.6), (246, 60.4, 9, 3.6), (190, 60.2, 6, 2.6)]
        B = [(a + 1.6 * (np.sin(w + i * 2.1) - np.sin(i * 2.1)), b + .9 * (np.cos(w + i * 2.1) - np.cos(i * 2.1)), c, e) for i, (a, b, c, e) in enumerate(B)]; pluis(t, B, [WT, WT + 1, WT + 2, WT + 3], (.62, .20, -.35), 1); t[:, :170] = 0; d.img[t > 0] = t[t > 0]
    return d.img


def stroom(im, kant, f, n, welke=None, plas=True, _c={}):
    """zet de stroom een stap verder, alleen op plekken waar in het gewone beeld de kale wand of de kale oever te zien is. welke = alleen deze stromen (nummers in STROMEN); plas = ook de bulten en het schuim aan de voet"""
    if f % n == 0: return im
    sl = (kant, f % n, n, welke, plas)
    if sl not in _c:
        c = LA if kant < 0 else WT; basis = zaal('slaapt')['img']; a, b = c + tinten(kant, 0, n), c + tinten(kant, f, n, welke); vlak = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); C.wand(vlak, kant, c, R); q = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); q.img[:] = -1
        rots = vlak.img != a; m = (yy < HZ + 3) & (X_ * kant > 66) & ~rots & (basis == a) & (a != b); o0, o1 = oever(0, n, kant), oever(f, n, kant); m &= (o0 < 0) & (o1 < 0)
        k = (basis == o0) & (o0 >= 0) & (o1 >= 0) & (o1 != o0) & ~zaal('slaapt')['pod'] & plas; uit = np.full((H, W), -1); uit[m] = b[m]; uit[k] = o1[k]
        uit[:, 240:] = uit[:, 239:223:-1]; _c[sl] = uit
    u = _c[sl]; im = im.copy(); im[u >= 0] = u[u >= 0]; return im


# ---------------------------------------------------------------- hulpjes voor vormen
def kromme(p, n=14):
    """vloeiende lijn door de punten"""
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); uit = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = q[i - 1:i + 3]; uit.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(uit + [p[-1:]])


def langs(P):
    """per beeldpunt: afstand langs de lijn, dwarsafstand met teken, en de afstand zelf"""
    r = np.gradient(P, axis=0); r /= np.maximum(np.hypot(*r.T), 1e-6)[:, None]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; dx, dy = xx[..., None] + .5 - P[:, 0], yy[..., None] + .5 - P[:, 1]; d = np.hypot(dx, dy); i = d.argmin(-1); g = np.take_along_axis
    ax, ay = g(dx, i[..., None], -1)[..., 0], g(dy, i[..., None], -1)[..., 0]; return s[i] + np.clip(ax * r[i, 0] + ay * r[i, 1], -3, 3) * ((i == 0) | (i == len(P) - 1)), ax * -r[i, 1] + ay * r[i, 0], d.min(-1), s[-1]


def opruimen(t, m, n=2, eis=0):
    """losse beeldpunten binnen een vorm gaan op in hun buren"""
    for _ in range(n):
        b = np.stack([op(t, *v) for v in ((1, 0), (-1, 0), (0, 1), (0, -1))]); mb = np.stack([op(m, *v) for v in ((1, 0), (-1, 0), (0, 1), (0, -1))]); eigen = ((b == t) & mb).sum(0); w = m & (eigen <= eis) & (mb.sum(0) > 1); k = np.where(mb, b, -9)
        for y, x in zip(*np.nonzero(w)): v = [q for q in k[:, y, x] if q >= 0]; t[y, x] = max(set(v), key=v.count)
    return t


# ---------------------------------------------------------------- Dragon Pulse
BAAN = {'links': [(99, 50), (91, 47.5), (76, 44.5), (54, 43), (30, 43), (8, 41), (-14, 38)],                      # onder het tekstvak door, vlak boven de eigen Pokemon
        'midden': [(129, 26), (121, 25.5), (114.5, 20), (108, 11), (96, 6.5), (76, 5.5), (50, 7), (24, 6), (-12, 4)],   # langs de hoorn omhoog en boven het tekstvak langs
        'rechts': [(162, 39), (171, 36), (184, 28), (200, 20), (218, 14.5), (236, 11), (254, 9)]}
BREED = {'links': 6.4, 'midden': 7.2, 'rechts': 7.4}


def puls(im, kop, van, tot, fase, maat=1., waar=None):
    """een stoot Dragon Pulse uit een bek: een dikke stroom die in golven naar buiten rolt, met een witte kern, een ronde kop en vegen die van elke golf naar achteren afslaan. van/tot = welk deel van de baan (0-1) er al weg of al is; fase = hoe ver de golven zijn (1 = een hele golf)"""
    P = kromme(BAAN[kop]); s, u, d, lang = langs(P); a, b = van * lang, tot * lang; w = BREED[kop] * maat; sl = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; r_ = np.gradient(P, axis=0); r_ /= np.hypot(*r_.T)[:, None]
    gr = lambda s: np.clip((s + 5) / 34., .30, 1) ** .7 * (np.clip((s - a) / (w * 5), 0, 1) ** .8 if van > 0 else 1.) * np.sqrt(1 - (1 - np.clip((b - s) / (w * 1.4), 0, 1)) ** 2)
    q = (s + .04 * u * u) / GOLF_P - fase; rol = .5 + .5 * np.sin(2 * np.pi * q + .7 * np.sin(2 * np.pi * q)); br = w * gr(s) * (.74 + .30 * rol); wob = 1.1 * np.sin(2 * np.pi * (s / GOLF_P / 1.5 - fase * .67) + 1) * gr(s)
    v = np.abs(u - wob) / np.maximum(br, .01); warm = np.where((v < 1) & (s > -2.5) & (s < b) & (d < w * 1.6) & (br > .8), 1 - v, -9.)
    for j in range(-1, int(lang / GOLF_P) + 3):                                      # vegen: van de top van een golf naar buiten en naar achteren, spits uitlopend
        for zij in (-1, 1):
            s0 = (j + fase % 1 + (.25 if zij > 0 else .72)) * GOLF_P; g = float(gr(np.array(s0)))
            if not (max(a, 0) + 13 < s0 < min(b - 5, lang)): continue
            f = np.linspace(0, 1, 16); sq = s0 - f * 17 * maat; o = zij * w * g * (.66 + .74 * f ** 1.3 + .10 * np.sin(f * 5)); X, Y = np.interp(sq, sl, P[:, 0]) - np.interp(sq, sl, r_[:, 1]) * o, np.interp(sq, sl, P[:, 1]) + np.interp(sq, sl, r_[:, 0]) * o; r = 3.3 * maat * g * (1 - f) ** .75 + .35
            k = (np.hypot(xx[..., None] + .5 - X, yy[..., None] + .5 - Y) / r).min(-1); warm = np.maximum(warm, np.where(k < 1, (1 - k) * .50 - .02, -9.))
    kp = min(b, lang); kx, ky = np.interp(kp - w, sl, P[:, 0]), np.interp(kp - w, sl, P[:, 1]); kd = np.hypot(xx + .5 - kx, yy + .5 - ky) / (w * 1.18); warm = np.where((kd < 1) & (b <= lang), np.maximum(warm, (1 - kd) * 1.25), warm); m = warm > -1; buur = lambda q: sum(op(q, *v).astype(int) for v in ((1, 0), (-1, 0), (0, 1), (0, -1))); m = m & (buur(m) > 1); m |= buur(m) > 2; warm = np.where(m, np.maximum(warm, 0), warm)
    if waar is not None: m &= waar
    t = opruimen(opruimen(np.where(warm > .56, 0, np.where(warm > .27, 1, 2)), m, 1, 1), m, 3); rand = om(m) & (True if waar is None else waar); im[rand] = R + 4; im[m] = np.array([KERN, P1, P2])[t[m]]; return m
GOLF_P = 30.


def bol(im, x, y, r, draai=0., waar=None, vast=True):
    """samengebalde puls: witte kern, lichte schil en twee gebogen slierten die eromheen draaien"""
    dx, dy = xx + .5 - x, yy + .5 - y; d = np.hypot(dx, dy); h = np.arctan2(dy, dx); arm = ((h - draai + d * .16) / np.pi) % 1; e = r * (1 + .30 * np.where(arm < .62, (arm / .62) ** 2, ((1 - arm) / .38)) * (r > 4)); m = d < e
    if waar is not None: m &= waar
    t = opruimen(np.where(np.hypot(dx + r * .1, dy + r * .1) < r * .50, 0, np.where(d < r * .80, 1, 2)), m); ra = om(m) & (True if waar is None else waar) & ~(vast & np.isin(im, (P1, P2, KERN))); im[ra] = R + 4; im[m] = np.array([KERN, P1, P2])[t[m]]; return m


def ogen(im, fel=1):
    """de ogen van het wakkere beeld (de twee lichtkleuren) gaan van gloeien naar branden"""
    if fel > 1:
        z = zaal('wakker'); k = z['beeld'] & (z['img'] == P1) & (yy < 20); im[k] = KERN; k = z['beeld'] & (z['img'] == P2) & (yy < 20); im[k] = P1


# ---------------------------------------------------------------- vloeistof
def streng(im, P, r, c, waar, glans=True, schaduw=True):
    """een dikke straal vloeistof langs lijn P met straal r per punt: rond belicht, met een donkere rand en een glanslijn die met de stroom meeloopt"""
    if len(P) < 2: return np.zeros((H, W), bool)
    dx, dy = xx[..., None] + .5 - P[:, 0], yy[..., None] + .5 - P[:, 1]; d = np.hypot(dx, dy); u = d / r; i = u.argmin(-1); g = lambda a: np.take_along_axis(a, i[..., None], -1)[..., 0]; u = g(u); m = (u < 1) & waar; nx, ny = g(dx) / r[i], g(dy) / r[i]; h = np.sqrt(np.clip(1 - u * u, 0, 1)); l_ = -.50 * nx - .62 * ny + .60 * h
    if not m.any(): return m
    t = np.where(l_ > (.80 if glans else 9), 0, np.where(l_ > .12, 1, 2)); t = opruimen(t, m); rand = om(m) & waar
    if schaduw: k = (op(m, 2, 2) | op(m, 1, 2)) & ~m & waar & (im >= c) & (im < c + 3); im[k] = np.minimum(im[k] + 2, c + 3)
    im[rand] = c + 3; im[m] = c + t[m]; return m


def golf(im, t, golven, c, waar, y0, maat=1.):
    """golven die opspatten (t 0-1): elke golf komt breed uit de plas omhoog, loopt uit in een dunne kam die omslaat, met vingers en druppels eronder, en zakt dan terug. De stroomstrepen lopen met de bocht mee.
    golven, van achter naar voren: (x van de voet, kant waarheen hij omslaat, lengte, dikte van de voet, begin)"""
    al = np.zeros((H, W), bool); druppels = []; voetlijn = y0 + 1.6 * np.sin(xx * .21 + 1) + 1.1 * np.sin(xx * .47); n = 72; f = np.linspace(0, 1, n)
    for x, kant, len_, dik, t0 in golven:
        p = np.clip((t - t0) / (1 - t0), 0, 1)
        if p <= .02 or p >= .99: continue
        L_ = len_ * maat * np.interp(p, [0, .12, .30, .50, 1], [.20, .52, .90, 1.04, 1.04]); kr = np.interp(p, [0, .12, .30, .50, .75, 1], [62, 92, 134, 172, 188, 188]); zak = np.interp(p, [0, .48, .75, 1], [0, 0, .52, 1.]); hs = 1 - .50 * zak; diep = zak * dik * 1.0
        ang = (np.radians(-20 + (kr + 20) * np.clip((f - .18) / .82, 0, 1) ** 1.25) + .07 * np.sin(f * 7 + x)) * kant; X, Y = x + np.r_[0, np.cumsum(np.sin(ang[1:]))] * L_ / n, y0 + diep - np.r_[0, np.cumsum(np.cos(ang[1:]))] * L_ / n * hs
        rf = lambda f: dik * (.17 + .83 * (1 - f) ** 1.15 + .20 * np.exp(-(f / .10) ** 2)) * np.interp(p, [0, .3, .6, 1], [.85, 1., .95, .8]); r = rf(f)
        dx, dy = xx[..., None] + .5 - X, yy[..., None] + .5 - Y; q = np.hypot(dx, dy) / r; i = q.argmin(-1); g = lambda a: np.take_along_axis(a, i[..., None], -1)[..., 0]; ff = f[i]; zij = kant * (g(dx) * np.cos(ang[i]) + g(dy) * np.sin(ang[i])) / r[i]; rug = 1 + .10 * np.sin(ff * L_ * .42 + x) * np.clip((ff - .25) / .3, 0, 1); m = q.min(-1) < np.where(zij < 0, rug, 1)
        # -1 = rug van de golf (licht, schuim), 1 = de holle binnenkant (schaduw)
        st_ = zij * (2.2 + dik * .12) + .5 * np.sin(ff * 5 - p * 6 + x); sg = np.sin(st_ * 2.1 + x) ; tt = np.where(zij < -.62, 0, np.where((sg > .55 - .25 * (ff < .5)) & (zij < .45), 0, np.where((sg < -.55) | (zij > .42), 2, 1))); tt = np.where((zij > .74) & (ff > .12), 3, tt); tt = np.where((zij > -.62) & (zij < -.38) & (tt == 0), 1, tt); tt = np.where((ff > .80) & (tt > 1), 1, tt)
        # vingers onder de kam
        gro = np.interp(p, [.18, .42, .62, .82], [0, 1, 1, 0])
        if gro > .1 and dik > 12:
            for fk, l_ in ((.66, .9), (.82, 1.2), (.97, .9)):
                j = int(fk * (n - 1)); fl = np.linspace(0, 1, 14); lv = dik * .62 * l_ * gro; hk = ang[j] + kant * (.55 - .5 * fl * 0); rich = np.pi * kant * .93; h2 = hk + (rich - hk) * np.clip(fl * 1.6, 0, 1); X2, Y2 = X[j] + np.r_[0, np.cumsum(np.sin(h2[1:]))] * lv / 14, Y[j] - np.r_[0, np.cumsum(np.cos(h2[1:]))] * lv / 14; r2 = np.maximum(r[j] * .80 * (1 - fl) ** .6, .5) + .45 * np.exp(-((fl - .82) / .14) ** 2)
                d2 = np.hypot(xx[..., None] + .5 - X2, yy[..., None] + .5 - Y2) / r2; k = (d2.min(-1) < 1) & ~m; k2 = xx + .5 - X2[d2.argmin(-1)] < 0; tt = np.where(k, np.where(k2, 0, 1), tt); m = m | k
        m &= waar & (yy < voetlijn)
        if not m.any(): continue
        tt = opruimen(tt, m); sch = (op(m, 2, 2) | op(m, 2, 1) | op(m, -1, 2) | op(m, 1, 0)) & ~m & waar & ~al & (im >= c) & (im < c + 3); im[sch] = np.minimum(im[sch] + 1, c + 3); rand = om(m) & waar & (~al | (yy < y0 - 7)) & (yy < voetlijn - 1.5); im[rand] = c + 3; im[m] = c + tt[m]; al |= m
        j = n - 1; sn = len_ * maat * .60
        for voor, zv, hv, rr, fk in ((.0, .55, .15, .21, .97), (.06, .15, .05, .18, .80), (.02, 1.3, .75, .19, .55)):            # druppels: van de vingers naar beneden en van de kam naar voren
            q = p - .34 - voor
            if 0 < q < .50: k0 = .52; druppels.append((x + kant * sn * (.30 + .75 * fk) + kant * sn * zv * q * 1.3, y0 - sn * (1.25 - .75 * max(fk - .55, 0)) - sn * hv * q * 1.6 + sn * 4.6 * q * q, kant * sn * zv * 1.3, -sn * hv * 1.6 + sn * 9.2 * q, dik * rr))
    for x, y, vx, vy, r in druppels:                                                  # rond van voren, een kort spits staartje naar achteren
        if y > y0: continue
        l_ = max(np.hypot(vx, vy), .1); q = np.linspace(0, 1, 9); streng(im, np.c_[x - vx / l_ * r * 2.2 * q, y - vy / l_ * r * 2.2 * q], np.maximum(r * (1 - q * .9), .3), c, waar, r > 1.5, False)


# x van de voet, kant, lengte, dikte van de voet, begin; de grote golf achter, een kleinere ervoor
LAVA = [(17, 1, 96, 17, .0), (44, 1, 46, 11, .13)]
WATER = [(236, -1, 94, 16, .0), (212, -1, 42, 9, .13)]


def spatten(im, t, maat=1., stand='wakker', tw=None):
    z = zaal(stand); vrij = ~z['pod'] & ~z['beeld']; links, rechts = vrij & (xx < 86), vrij & (xx > 180) & (xx < 240)
    golf(im, t, LAVA, LA, links, 62, maat); golf(im, t if tw is None else tw, WATER, WT, rechts, 61, maat)


# ---------------------------------------------------------------- barstende steen
# barsten in het slapende beeld, elk vanaf de borst naar buiten: punten, en het beeld waarin ze verschijnen
BARST = [([(131, 48), (127, 44), (132, 40), (127, 35), (130, 31), (127, 27), (131, 22), (128, 14)], 1), ([(131, 48), (137, 43), (138, 38), (146, 36), (149, 30), (158, 31), (165, 24)], 1), ([(127, 44), (120, 46), (117, 40), (110, 41), (107, 35), (99, 36), (93, 30)], 1),
         ([(149, 30), (152, 24), (150, 20)], 2), ([(146, 36), (151, 41), (160, 41), (164, 47), (172, 45)], 2), ([(107, 35), (109, 28), (104, 24)], 2), ([(99, 36), (95, 42), (87, 43)], 2), ([(131, 48), (134, 53), (129, 57), (133, 61)], 2), ([(120, 46), (121, 53), (117, 57)], 2),
         ([(151, 41), (153, 48), (158, 53)], 2), ([(110, 41), (106, 47), (99, 48), (96, 55)], 2), ([(127, 27), (121, 25), (116, 17)], 2), ([(131, 22), (138, 20)], 2)]


def barsten(im, stap, dy=0):
    """blauw licht in de steen: een dunne kier wordt een brede, felle breuk. stap 1-4"""
    z = zaal('slaapt'); b = op(z['beeld'], 0, dy) if dy else z['beeld']; dik = np.zeros((H, W)); lang = np.zeros((H, W)) + 9
    for pts, van in BARST:
        n = stap - van
        if n < 0: continue
        q = np.array(pts, float); q[:, 1] += dy; g = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; eind = g[-1] * min(1, .55 + .45 * n); a = np.arange(0, eind, .35); X, Y = np.interp(a, g, q[:, 0]), np.interp(a, g, q[:, 1]); w = (.62, .95, 1.5, 2.3)[min(n, 3)] * np.clip((eind - a) / 14 + .45, 0, 1)
        d = np.hypot(xx[..., None] + .5 - X, yy[..., None] + .5 - Y) / w; i = d.min(-1); lang = np.minimum(lang, i); dik = np.maximum(dik, np.where(i < 1.7, w[d.argmin(-1)], 0))
    m = (lang < 1) & b; ra = om(m) & b; im[ra & ((im < ST + 5) | (stap < 3))] = ST + 5 if stap < 3 else P2; im[m] = P2 if stap < 2 else P1; im[m & (lang < .62) & (dik > (.9 if stap > 1 else 9))] = P1 if stap < 3 else KERN; return m


def brok(im, x, y, r, z, waar=None):
    """een afgebroken stuk steen: hoekige klomp met een lichte bovenkant, een zijkant en een donkere onderkant"""
    g = np.random.default_rng(z); n = 7; h = np.sort((np.arange(n) + g.uniform(-.28, .28, n)) / n * 2 * np.pi); e = r * g.uniform(.78, 1.12, n); dx, dy = xx + .5 - x, yy + .5 - y; H_ = np.arctan2(dy, dx) % (2 * np.pi); X, Y = np.r_[np.cos(h) * e, 0], np.r_[np.sin(h) * e * .86, 0]; m = np.ones((H, W), bool)
    for i in range(n): j = (i + 1) % n; m &= (X[j] - X[i]) * (dy - Y[i]) - (Y[j] - Y[i]) * (dx - X[i]) > 0
    if waar is not None: m &= waar
    kn = g.uniform(-.15, .15) * r; t = np.where(dy < -r * .12 + dx * .25 + kn, 1, np.where(dx * .8 + dy * .5 < r * .30, 3, 4)); t = np.where((t == 1) & (dy + dx * .3 < -r * .50), 0, t); ra = om(m) if waar is None else om(m) & waar; im[ra] = ST + 5; im[m] = (ST + opruimen(t, m))[m]


def gloed(im, stand, breed=3.2, dy=0):
    """blauw licht dat achter het beeld vandaan komt: een schil om de omtrek, op de gong en de wand"""
    z = zaal(stand); b = z['beeld']; af = np.full((H, W), 99.)
    for a in range(-5, 6):
        for c in range(-5, 6): af = np.where(op(b, a, c), np.minimum(af, np.hypot(a, c)), af)
    golfje = breed * (1 + .28 * np.sin(np.arctan2(yy - 34, X_) * 9)); v = ~b & ~z['pod'] & (yy < 57); im[v & (af < golfje)] = P2; im[v & (af < golfje * .45)] = P1


# ---------------------------------------------------------------- kleuren over vier paletten verdelen
def verdeel(s, beelden, begin=None, _c={}):
    """zoekt vier paletten van hoogstens 14 kleuren (plus het verloop) waarbij zo min mogelijk beeldpunten een buurkleur krijgen; begint bij een verdeling per materiaal"""
    B = np.concatenate([b.reshape(14, 8, 32, 8).transpose(0, 2, 1, 3).reshape(-1, 64) for b in beelden]); B = np.unique(B, axis=0); n = len(s.kleur); C_ = np.stack([(B == k).sum(1) for k in range(n)], 1).astype(float); C_ = np.unique(C_, axis=0); K_ = np.array([c[0] for c in s.kleur], float); D = ((K_[:, None] - K_[None]) ** 2).sum(-1); D[:, 0] = 9e5; D[0, :] = 9e5; D[0, 0] = 0
    st, r, la, wt, go = (list(range(a, b)) for a, b in ((ST, ST + 6), (R, R + 5), (LA, LA + 4), (WT, WT + 4), (GO, GO + 5)))
    pal = begin or [st + [P1, P2, KERN] + go, st[1:] + r[1:] + go, r + la + [P1, P2, KERN, GO, GO + 1], r + wt + [P1, P2] + go[:3]]; pal = [set(p) for p in pal]; kost = lambda p: C_ @ D[:, sorted(p) + [0]].min(1)
    beste = None
    for ronde in range(4):                                                            # vier keer zoeken, de beste blijft
        g = np.random.default_rng(3 + ronde); q = [set(p) for p in pal]; K = np.stack([kost(p) for p in q]); tot = K.min(0).sum()
        for _ in range(6000):
            if tot == 0: break
            i = int(g.integers(4)); p = set(q[i]); vrij = [k for k in range(1, n) if k not in p]
            if len(p) >= 14: p.remove(sorted(p)[int(g.integers(len(p)))])
            p.add(vrij[int(g.integers(len(vrij)))]); k = kost(p); nw = np.minimum(np.delete(K, i, 0).min(0), k).sum()
            if nw <= tot * (1 + .02 * (_ < 3000)): tot = nw; q[i] = p; K[i] = k
            if beste is None or tot < beste[0]: beste = (tot, [set(p) for p in q])
        if beste and beste[0] == 0: break
    s.paletten = [sorted(p) for p in (beste[1] if beste else pal)]; return beste


def spiegelrand(im): im[:, 240:] = im[:, 239:223:-1]; return im


# ---------------------------------------------------------------- de zaal vooraf
def gym_dragon():
    s = nieuw('gym_dragon', 'slaapt'); b = s.img; la = [stroom(b, -1, f, 6) for f in range(6)]; wa = [stroom(b, 1, f, 4) for f in range(4)]
    s.film((0, 0, 72, 72), la, 13); s.film((184, 0, 56, 72), wa, 8); verdeel(s, la + wa); return s


# ---------------------------------------------------------------- de barst: beeld, beeldjes, schudden, flits (voorstel voor FINALES)
TEMPO = [('finale_dragon_b1', 9, 1, 0), ('finale_dragon_b2', 9, 1, 0), ('finale_dragon_b3', 9, 2, 0), ('finale_dragon_b4', 8, 3, 0), ('finale_dragon_b5', 8, 3, 0), ('finale_dragon_b6', 7, 4, 6), ('finale_dragon_b7', 8, 4, 0), ('finale_dragon_b8', 9, 3, 0), ('finale_dragon_b9', 9, 2, 0), ('finale_dragon_b10', 9, 0, 0)]
GRUIS = {1: [(113, 50, 1.9), (148, 47, 1.7)], 2: [(112, 58, 2.6), (149, 53, 2.4), (121, 9, 2.2), (103, 46, 2.)], 3: [(108, 52, 4.4), (151, 49, 4.0), (116, 12, 3.4), (145, 9, 3.2), (92, 22, 3.6), (169, 20, 3.4)], 4: [(103, 56, 4.6), (111, 8, 4.2), (150, 5, 4.0), (84, 18, 4.6), (177, 15, 4.4), (80, 46, 3.6), (181, 44, 3.4)],
         5: [(76, 12, 5.4), (104, 30, 3.6), (113, 9, 4.2), (148, 8, 4.6), (184, 12, 5.), (72, 44, 5.), (187, 47, 4.4), (112, 57, 5.), (149, 52, 4.4), (92, 57, 3.4), (156, 22, 3.4)], 6: [(66, 30, 4.4), (190, 34, 4.), (113, 52, 4.2), (150, 55, 3.4), (150, 10, 3.6)]}


def barstbeeld(i):
    """beeld i van de barst (1-10); vanaf 5 is het beeld wakker"""
    st = 'slaapt' if i < 5 else 'wakker'; s = nieuw('finale_dragon_b%d' % i, st); im = s.img; z = zaal(st)
    im = stroom(stroom(im, -1, i % 6, 6), 1, i % 4, 4); vrij = ~z['pod'] & (yy < 62)
    if i == 4: gloed(im, st, 2.6)
    if i == 5: gloed(im, st, 4.6)
    if i < 5:
        barsten(im, i)
        if i > 1:                                                                   # ogen: twee spleten gaan open
            for x in (125, 135): k = (np.abs(xx + .5 - x) < (1.6, 2.3, 2.6)[i - 2]) & (np.abs(yy + .5 - 27.6 - .35 * np.abs(xx + .5 - 130)  + 1.6) < (.6, 1.1, 1.6)[i - 2]); im[om(k)] = ST + 5; im[k] = P1 if i < 4 else KERN
    if i > 2: im = golven_barst(im, i)
    if i >= 5:
        van, tot, fase = {5: (0, 0, 0), 6: (0, .58, .1), 7: (0, 1.2, .45), 8: (0, 1.2, .85), 9: (.34, 1.2, 1.2), 10: (.74, 1.2, 1.5)}[i]; g = {5: 0, 6: 1.12, 7: 1.22, 8: 1.15, 9: 1., 10: .85}[i]; ogen(im, 2 if i < 9 else 1); fr = ~z['pod']
        for kop in ('rechts', 'links', 'midden'):
            if tot: puls(im, kop, van, tot, fase, g, fr)
            r = {5: 5.4, 6: 7.6, 7: 7.0, 8: 6.2, 9: 4.2, 10: 0}[i]
            if r: bol(im, *BEK[kop], r + (kop == 'midden') * .8, i * 1.1, fr, tot > 0)
    for k, (x, y, r) in enumerate(GRUIS.get(i, [])): brok(im, x, y, r, i * 20 + k, vrij)
    s.img = spiegelrand(im); verdeel(s, [s.img]); return s


def golven_barst(im, i):
    t = {3: .06, 4: .10, 5: .17, 6: .32, 7: .46, 8: .58, 9: .74, 10: .92}[i]; spatten(im, t, 1.06, 'slaapt' if i < 5 else 'wakker'); return im


def finale_dragon_b1(): return barstbeeld(1)
def finale_dragon_b2(): return barstbeeld(2)
def finale_dragon_b3(): return barstbeeld(3)
def finale_dragon_b4(): return barstbeeld(4)
def finale_dragon_b5(): return barstbeeld(5)
def finale_dragon_b6(): return barstbeeld(6)
def finale_dragon_b7(): return barstbeeld(7)
def finale_dragon_b8(): return barstbeeld(8)
def finale_dragon_b9(): return barstbeeld(9)
def finale_dragon_b10(): return barstbeeld(10)


# ---------------------------------------------------------------- de stand
MAAT = 9
# per stap: (armkoppen: van, tot, fase | None), (middelste kop: idem), laadbol armen, laadbol midden, lavagolf, watergolf
RITME = [(None, None, 0, 0, None, None), (None, None, 4.4, 0, None, None), ((0, .50, .0), None, 5.6, 0, None, None), ((0, 1.2, .36), None, 5.2, 0, None, None), ((0, 1.2, .72), None, 5.2, 0, None, None), ((.34, 1.2, 1.08), None, 3.4, 4.6, None, None),
         ((.74, 1.2, 1.4), (0, .44, .0), 0, 6.2, None, None), (None, (0, 1.2, .36), 0, 5.8, None, .16), (None, (0, 1.2, .72), 0, 5.8, None, .32), (None, (.30, 1.2, 1.08), 0, 3.6, None, .48), (None, (.72, 1.2, 1.4), 0, 0, .14, .64),
         (None, None, 0, 0, .30, .80), (None, None, 0, 0, .45, .93), (None, None, 0, 0, .60, None), (None, None, 0, 0, .76, None), (None, None, 0, 0, .90, None)]


def standbeelden():
    """de zestien beelden van de stand; lava en water stromen door, waar geen golf of puls loopt. Om binnen de tegels te blijven stromen er minder banen dan in gym_dragon, en staat de lava achter het tekstvak stil"""
    z = zaal('wakker'); fr = ~z['pod']; uit = []; achter = (yy > 15) & (yy < 32) & (xx < 112) | (xx > 183) & (xx < 208)
    for i, (arm, mid, ra, rm, gl, gw) in enumerate(RITME):
        im = z['img'].copy(); im = stroom(im, -1, i % 8, 8, STAND_LAVA, True); im = stroom(im, 1, i % 4, 4, STAND_WATER, False); im = np.where(achter, z['img'], im); vrij = fr & ~z['beeld']
        if gl is not None: golf(im, gl, LAVA, LA, vrij & (xx < 80), 62, 1.04)
        if gw is not None: golf(im, gw, WATER, WT, vrij & (xx > 192) & (xx < 240), 61, .92)
        if rm > 4: ogen(im, 2)
        for kop, w, r in (('rechts', arm, ra), ('links', arm, ra), ('midden', mid, rm)):
            if w: puls(im, kop, *w, .94 if kop == 'midden' else .86, fr)
            if r: bol(im, *BEK[kop], r, i * 1.1, fr)
        uit.append(spiegelrand(im))
    return uit


VAKKEN = ((0, 0, 240, 72),)                                                        # een vak: de puls en de golven wisselen elkaar af, zo delen ze dezelfde tegelplekken
STAND_LAVA, STAND_WATER = (1, 4), (2, 4)


def finale_dragon_1():
    s = nieuw('finale_dragon_1'); b = standbeelden(); s.img = b[0].copy()
    for v in VAKKEN: s.film(v, b, MAAT)
    verdeel(s, b); return s


SCENES = [gym_dragon] + [globals()['finale_dragon_b%d' % i] for i in range(1, 11)] + [finale_dragon_1]


def spelen(s):
    """het verpakte beeld van een scene plus een functie die de film op beeldje t laat zien, zoals de game"""
    import gevechtsachtergronden as g, tempfile, io, contextlib
    uit, tekst = g.OUT, io.StringIO(); g.OUT = tempfile.mkdtemp()
    with contextlib.redirect_stdout(tekst): im = np.asarray(g.inpakken(s)[0])
    g.OUT = uit; kl = np.array(s.kleur)[:, 0].astype(np.uint8); v = s.verloop(0).astype(np.uint8)
    def op_(t):
        a = im.copy()
        for f in s.films: x, y, b, h = f['vak']; a[y:y + h, x:x + b] = f['uit'][0][f['volgorde'][t // f['tempo'] % len(f['volgorde'])]]
        c = kl[a]; m = a == 0; c[m] = v[np.nonzero(m)[0]]; return c
    kaart = sum(len(f['volgorde']) * f['vak'][2] * f['vak'][3] // 64 * 2 for f in s.films); return op_, tekst.getvalue().strip(), im, len(s.voorraad), kaart


def main():
    """vel_finale_dragon.png en, met een pad erachter, de film in het gevechtsscherm op echt tempo"""
    from PIL import ImageFont
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17); S = {}
    for f in SCENES: s = f(); S[s.naam] = spelen(s); print(S[s.naam][1], '| voorraad %.1f KB, filmkaart %.1f KB' % (S[s.naam][3] / 32, S[s.naam][4] / 1024))
    B, R_ = 480, 224; v = Image.new('RGB', (4 * (B + 8) + 8, 5200), (24, 22, 32)); q = ImageDraw.Draw(v); y = 6; geel = (255, 226, 150)
    def rij(vakken, y, hoog=112, kol=4):
        for i, (naam, a) in enumerate(vakken): x, y1 = 8 + i % kol * (B + 8), y + i // kol * (hoog * 2 + 28); q.text((x, y1 + 2), naam, geel, ft); v.paste(Image.fromarray(a[:hoog, :240]).resize((B, hoog * 2), 0), (x, y1 + 24))
        return y + -(-len(vakken) // kol) * (hoog * 2 + 28) + 6
    t0 = np.cumsum([0] + [b[1] for b in TEMPO]); rol = ['eerste barsten', 'barsten tot in de vleugels, gruis', 'ogen gaan aan', 'licht breekt erdoor', 'vleugels open, bekken laden', 'HET MOMENT: Dragon Pulse', 'volle stoot', 'golven slaan om', 'puls laat los', 'golven zakken terug']
    y = rij([('gym_dragon (de zaal vooraf)', S['gym_dragon'][0](0))] + [('b%d, beeldje %d: %s' % (i + 1, t0[i], rol[i]), S[b[0]][0](0)) for i, b in enumerate(TEMPO)] + [('finale_dragon_1, beeldje %d: de stand' % t0[-1], S['finale_dragon_1'][0](0))], y)
    q.text((8, y), 'In het gevechtsscherm', (255, 255, 255), ft); y += 26; g = lambda a, wie: np.array(C.gevecht(a, wie))
    st = S['finale_dragon_1'][0]; y = rij([('gym_dragon', g(S['gym_dragon'][0](30), 'dragonite')), ('b4', g(S['finale_dragon_b4'][0](0), 'dragonite')), ('b6', g(S['finale_dragon_b6'][0](0), 'dragonite')), ('b7', g(S['finale_dragon_b7'][0](0), 'dragonite')), ('stand: armkoppen schieten', g(st(3 * MAAT), 'dragonite')), ('stand: middelste kop schiet', g(st(8 * MAAT), 'dragonite')), ('stand: pauze, lava spat op', g(st(12 * MAAT), 'pikachu')), ('stand: middelste kop, kleine Pokemon', g(st(9 * MAAT), 'pikachu'))], y)
    q.text((8, y), 'Film van de stand: 16 stappen van %d beeldjes (armkoppen, middelste kop, dan pauze)' % MAAT, (255, 255, 255), ft); y += 26; y = rij([('stap %d' % i, st(i * MAAT)) for i in range(16)], y, 72)
    q.text((8, y), 'Film van gym_dragon: lava 6 beelden van 13 beeldjes, water 4 beelden van 8', (255, 255, 255), ft); y += 26; gy = S['gym_dragon'][0]; y = rij([('beeldje %d' % t, gy(t)) for t in (0, 13, 26, 39, 52, 65, 78, 91)], y, 72)
    v.crop((0, 0, v.width, y)).save(HIER + '/vel_finale_dragon.png')
    if len(sys.argv) < 2: return
    # de film: 60 beeldjes per seconde; alleen het landschap schudt en licht op
    foe, ik = C.K.mon('dragonite', 'anim_front'), C.K.mon('blastoise', 'back'); reeks = []; vooraf = 144; eind = vooraf + int(t0[-1]); totaal = eind + 2 * 16 * MAAT
    for t in range(0, totaal, 1):
        if t < vooraf: a, sch, li, w = S['gym_dragon'][0](t), 0, 0, 0
        elif t < eind: u = t - vooraf; i = int(np.searchsorted(t0, u, 'right')) - 1; b = TEMPO[i]; a = S[b[0]][0](0); z = u - t0[i]; sch = b[2] * (1 if z // 2 % 2 else -1); li = b[3] / 16 * max(0, 1 - z / 7); w = min(1, max(0, (u - 41) / 9))
        else: a, sch, li, w = st(t - eind), 0, 0, 1
        a = a[:, (np.arange(240) - sch) % 256].astype(float); a = Image.fromarray((a + (255 - a) * li).astype(np.uint8)).convert('RGBA')
        if w > 0: n = max(2, int(64 * w)); k = foe.resize((n, n), 0); a.paste(k, (176 - n // 2, 69 - n), k)
        a.paste(ik, (32, 50), ik); d = ImageDraw.Draw(a)
        for k in (C.K.TEKST, C.K.KNOP): d.rectangle(k, fill=(40, 44, 56), outline=(230, 230, 230))
        a = a.convert('RGB'); by = a.tobytes()
        if reeks and (reeks[-1][1] == by or (t - reeks[-1][2] < 2)): continue
        reeks.append((a, by, t))
    ms = [round(r[2] * 100 / 60) * 10 for r in reeks] + [round(totaal * 100 / 60) * 10]; b = [r[0].resize((720, 336), 0).quantize(96, dither=0) for r in reeks]; b[0].save(sys.argv[1], save_all=True, append_images=b[1:], duration=[y - x for x, y in zip(ms, ms[1:])], loop=0, disposal=1)


if __name__ == '__main__': main()
