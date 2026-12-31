"""Ronde 6, groep finale_poison: de zaal van Siouxsie (Poison) wordt bij haar laatste Pokemon een goth concert (docs/concept/GYM_FINALES.md).
Vormen, licht en kleuren komen uit gym_poison.concert (ronde 3, akkoord van Jordi). Nieuw: de Pokemon zijn te lezen ("al twijfel ik een klein beetje over de zichtbaarheid"),
het gordijn gaat open, en mist, vonken en neon bewegen.
Opbouw: ruimte() = de doorgerekende zaal, vast() = alles wat stilstaat, levend() = vonken, platforms en mist op beeld f.
Gebruik: python3 bouw.py finale_poison [scene]     daarna python3 finale_poison.py [gif] = vel_finale_poison.png (en de gif); python3 finale_poison.py zicht = vel_poison_zicht.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
import gym as G
import gym_poison as P
from gym import Scene, W, H, L, FOE, ME, xx, yy, schijf, dx_, podium3, schoon, afstand
from gym_poison import spits, raam, vlok, bundel, sliert, roze, riser, roos, bel, kleuren, zaal, BX, RY, BELLEN

NF = 6                                                                              # beelden per rondje van mist en vonken


def ramp(s):
    """de kleuren van ronde 3, plus n = vier koele misttinten"""
    q = P.ramp(s); K = lambda *r: s.k(list(r), list(r), list(r)); q['n'] = K((66, 32, 110), (92, 52, 150), (122, 78, 186), (166, 120, 224)); return q


def ruimte(open_, _c={}):
    """de zaal met het gordijn zo ver open, een keer doorgerekend"""
    if open_ in _c: return _c[open_]
    h_ = Scene('hulp'); q0 = kleuren(h_); D = zaal(q0, open_); lum = np.array([np.dot(c[0], (.3, .5, .2)) / 255 for c in h_.kleur]); lum[0] = .52
    idn, p, n, t = G.reken(D, kaal=True); naam_ = np.array([d.naam for d in D] + ['niets'])[idn]; alb = np.full((H, W), .5); naad = np.zeros((H, W), bool)
    for i, d in enumerate(D):                                                      # eigen helderheid van het materiaal, zonder schaduw
        m = idn == i
        if not m.any(): continue
        li = np.full(m.sum(), .62); k = np.full(m.sum(), -1)
        if d.mat.tex: r_ = d.mat.tex(p[:, m], n[:, m], li.copy()); li, k = r_ if isinstance(r_, tuple) else (r_, k)
        if d.naam == 'vloer': naad[m] = k == q0['vl'] + 2
        alb[m] = np.where(k >= 0, lum[np.maximum(k, 0)], lum[d.mat.k + (1 if d.mat.n > 1 else 0)] * (1 + 1.5 * (li - .62)))
    ao = np.ones((H, W)); A = p.reshape(3, -1); N = n.reshape(3, -1)
    for a, w in ((.25, .34), (.7, .30), (1.6, .22)): ao -= (w * np.clip(1 - afstand(D, A + N * a) / a, 0, 1)).reshape(H, W)
    _c[open_] = dict(D=D, idn=idn, p=p, n=n, t=t, naam=naam_, alb=alb, ao=ao, naad=naad); return _c[open_]


def vast(s, q, open_=1., podiumlicht=1., neon_m=2, neon_g=2, rook=(1, 1, 1, 1), lampen_=(2, 6, 0), roos_=True, kier=False):
    """alles wat stilstaat; met de gewone waarden pixel voor pixel ronde 3. neon 0 uit, 1 zwak, 2 aan; rook = de vier bundels achter het drumstel; lampen_ = welke lampen branden"""
    R = ruimte(open_); D, idn, p, n, t, naam_, alb, ao = (R[a] for a in ('D', 'idn', 'p', 'n', 't', 'naam', 'alb', 'ao')); v, mz, g = q['v'], q['m'], q['g']; is_ = lambda *a: np.isin(naam_, a)
    def lamp(c, sterk, ver, wrap=.12): u = np.array(c, float)[:, None, None] - p; d = np.sqrt((u ** 2).sum(0)); return sterk * np.clip(((n * u).sum(0) / np.maximum(d, .01) + wrap) / (1 + wrap), 0, 1) / (1 + (d / ver) ** 2)
    vi = (lamp((BX, 2.2, 49.), podiumlicht, 4.2) + .07) * (.4 + .9 * alb) * np.clip(ao, .25, 1)
    im = v + (vi > .13) + (vi > .34) + (vi > .62); donker_ = is_('muur', 'plint', 'vloer', 'ruit', 'lijst', 'nis', 'kast', 'lamp', 'brug'); im[donker_] = np.minimum(im, v + 1)[donker_]; im = schoon(im, np.ones((H, W), bool), 6, 3)
    im[(alb < .40) & is_('muur') & (im > v)] = v; im[is_('brug')] = v + 1
    X, Y = p[0] - BX, p[1]; gl = is_('glas'); bron = np.hypot((xx - 130) / 1.15, yy - 36) / max(podiumlicht, .1); im[gl] = (v + (bron < 26) + (bron < 20) + (bron < 16) + (bron < 12) + (bron < 8))[gl]; im[gl & (np.abs(np.abs(X) - 1.30) < .07)] = v + 1; im[is_('spijl')] = np.where(bron < 17, v + 1, v)[is_('spijl')]
    im[is_('doek')] = np.minimum(im, v + 2)[is_('doek')]
    if open_ < .9:                                                                  # doek nog (half) dicht: plooien in twee tinten, een warme kier waar het licht doorheen komt
        dk = is_('doek'); im[dk] = np.where(n[0] * np.sign(130.5 - xx) > .45, v + 2, np.where(np.abs(n[0]) > .72, v, v + 1))[dk]; im = schoon(im, dk, 8, 3)
    if kier:                                                                        # half open gordijn: helder tegenlicht in de opening, plooien met een lichte rand langs de opening
        dk = is_('doek'); op_n = gl | is_('spijl'); im[op_n] = np.where(bron < 15, v + 5, v + 4)[op_n]; im[is_('spijl')] = v + 2
        buur = np.zeros((H, W), bool)
        for e in (-1, 1, -2, 2): buur |= np.roll(op_n, e, 1)
        im[dk & buur] = v + 3
    fb = spits(X, Y) - .36; wand = is_('muur', 'lijst', 'doek', 'spijl', 'plint') | (is_('kast') & (n[2] < -.6)); gb = np.exp(-np.abs(fb) / .62) * (Y > .8); m = wand & (yy > 5)
    if neon_m: im[m & (gb > (.20 if neon_m > 1 else .46))] = mz; im[m & (gb > (.46 if neon_m > 1 else .9))] = mz + 1
    for x_, b, v_, tt in ((-9.6, 2.0, 2.3, 5.15), (12.35, 1.9, 2.4, 5.2)):
        f = spits(p[0] - x_, Y, b, v_, tt, 1.5) - .16; gn = np.exp(-np.abs(f) / .75); m = is_('muur', 'nis', 'plint') & (np.abs(p[0] - x_) < 5) & (yy > 5); z = is_('nis') & (yy > 5); ru = is_('ruit') & (np.abs(p[0] - x_) < 4)
        if neon_g > 1: im[m & (gn > .22)] = g; im[m & (gn > .55)] = g + 1; im[z & (np.abs(f) < .20)] = g + 2; im[z & (np.abs(f) < .085)] = g + 3; im[ru] = np.where(gn > .42, g + 1, g)[ru]; im[ru & (alb < .3)] = v
        elif neon_g: im[m & (gn > .55)] = g; im[z & (np.abs(f) < .20)] = g + 1; im[z & (np.abs(f) < .085)] = g + 2; im[ru] = g; im[ru & (alb < .3)] = v
        else: im[z & (np.abs(f) < .20)] = v + 1; im[ru] = v; im[ru & (alb < .3)] = q['k_']
    m = is_('lijst') & (Y > .9) & (yy > 5); a, b = {0: (v + 1, v + 2), 1: (mz + 1, mz + 2), 2: (mz + 2, mz + 3)}[neon_m]; im[m & (np.abs(fb) < .24)] = a; im[m & (np.abs(fb) < .085)] = b
    gp = np.array([d.groep if d.groep is not None else i for i, d in enumerate(D)] + [-1])[idn]; dingen = ('kast', 'drum', 'bekken', 'statief', 'ketel', 'hals', 'vat', 'slijm', 'lamp', 'podiumrand')
    for i, d in enumerate(D):                                                      # ronde dingen: het licht loopt met de ronding mee en blijft smal
        if d.naam not in ('vat', 'slijm', 'ketel', 'hals', 'drum', 'kast'): continue
        m = idn == i; rechts = G.naarscherm(*d.c)[0] > 130; e = -1. if G.naarscherm(*d.c)[0] >= 130 else 1.; tg_ = np.clip(n[0] * e, 0, 1)
        if d.naam == 'kast': im[m] = np.where(n[0] * e > .5, v + 2, v)[m]; continue
        lv = (tg_ > .34).astype(int) + (tg_ > .74) + (tg_ > .91)
        if d.naam == 'vat': lv += (alb > .55) & (tg_ > .34); lv = np.minimum(lv, 3)
        if d.naam == 'slijm': lv = np.where(n[1] > .6, 3 + ((p[0] - d.c[0]) * e > .4), np.minimum(lv + 1, 4))
        if d.naam == 'drum': lv = lv * 0
        if d.naam in ('vat', 'slijm') and rechts: lv = np.where((d.naam == 'slijm') & (n[1] > .6), 2, 0)         # rechts: rustig silhouet achter de fontein
        if podiumlicht < .8: lv = np.maximum(lv - 1, 0)
        im[m] = (v + lv)[m]
    im = schoon(im, is_('vat', 'slijm', 'ketel', 'hals'), 9, 3); z_ = int(podiumlicht < .8)
    for x, y, a in BELLEN[:2]: bel(im, x, y, a, v + 2 - z_, v + 3 - z_, v + 4 - z_, v + 5 - z_)
    for d in D:                                                                     # de conussen vangen een sikkel licht
        if d.naam != 'kast': continue
        c = d.c; m = (idn == D.index(d)) & (n[2] < -.6); d_ = np.hypot(p[0] - c[0], Y - c[1]); rr = .82 if c[1] < 2.5 else .63; e = (BX - c[0]) / abs(BX - c[0]); zij = (p[0] - c[0]) * e + (Y - c[1]) * .4; ri = m & (np.abs(d_ - rr) < .09)
        im[ri] = np.where(zij > .1, v + 3, v + 1)[ri]; im[m & (d_ < rr * .72) & (zij < -rr * .15)] = v + 1; im[m & (d_ < rr * .30)] = v + 1
    la = [d for d in D if d.naam == 'lamp']; mond = [tuple(G.naarscherm(*d.mond[0])) for d in la]; achter = ~is_('drum', 'bekken', 'statief', 'ketel', 'hals', 'vat', 'slijm', 'lamp', 'podiumrand'); val = achter & ~is_('brug')
    def schijn(b, c, m):                                                            # licht erbij: het donker wordt lichter, maar wat eronder zit blijft leesbaar
        bas = np.where(im == q['k_'], -1, np.where(im < v + 6, im - v, np.where(im < mz + 4, im - mz + 1, im - g + 1))); nw = np.clip(np.minimum(bas, 3) + b - (1 if c != v else 0), 0, {v: 4, mz: 2, g: 2}[c]); neon = (im == mz + 2) | (im == mz + 3) | (im == g + 2) | (im == g + 3); m = m & (b > 0) & ~neon; im[m] = (c + nw)[m]
    for st, (c, x0, y0, x1, y1, b0, b1, sd, u) in zip(rook, [(v, 128, 38, -14, -8, 2, 17, 5, .30), (v, 132, 38, 262, -10, 2, 17, 6, .30), (mz, 129, 37, 70, -20, 1.5, 9, 7, .25), (mz, 131, 37, 192, -20, 1.5, 9, 8, .25)]):
        if st: b = bundel(x0, y0, x1, y1, b0, b1, sd, u); schijn({1: b, 2: np.minimum(b, 1), 3: np.minimum(b + (b > 0), 3)}[st], c, achter)
    for i, c, x1, y1, b0, b1, sd in [(2, g, 112, 72, 2.5, 13, 21), (6, v, 200, 74, 2.5, 13, 22), (0, v, 46, 78, 2.5, 13, 23), (1, v, 26, 74, 2.5, 13, 24)]:
        if i in lampen_: schijn(bundel(mond[i][0], mond[i][1], x1, y1, b0, b1, sd, .16), c, val & (yy > mond[i][1]))
    hard = (im == mz + 2) | (im == mz + 3) | (im == g + 2) | (im == g + 3) | is_('ruit', 'glas', 'spijl', 'brug'); im = schoon(im, achter & ~hard, 7, 3)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        g2, d2 = np.roll(gp, (dy, dx), (0, 1)), np.roll(t, (dy, dx), (0, 1)); los = np.isin(np.roll(naam_, (dy, dx), (0, 1)), dingen); e = (g2 != gp) & (d2 < t - .05) & los; e[0 if dy == 1 else -1] &= dy == 0; im[e] = q['k_']
    for dx, dy in ((1, 0), (-1, 0), (0, 1)):
        g2, d2 = np.roll(gp, (dy, dx), (0, 1)), np.roll(t, (dy, dx), (0, 1)); e = (g2 != gp) & (d2 > t + .25) & is_(*dingen) & ~is_('podiumrand'); e[0] = False; naar = (np.sign(130 - xx) * -dx > 0) & (np.abs(xx - 130) > 3) | (dy == 1); e &= ~(is_('vat', 'slijm') & (xx > 130) & (yy > 27)); im[e & naar] = v + (4 if dy == 0 else 3) - z_
    pr = is_('podiumrand'); im[pr] = np.where(np.abs(xx - 130) < 26, mz + 1 if podiumlicht > .8 else v + 2, v + 2)[pr]
    if roos_ and (open_ > .9 or kier): roos(im, q, 130, int(round(G.naarscherm(BX, RY, 56.2)[1])))
    for i, (x, y) in enumerate(mond):
        x, y = int(round(x)), int(round(y)); aan = i in lampen_ or podiumlicht > .8; c = v + 2 if not aan else {2: g + 3}.get(i, v + 5); im[y - 1:y + 1, [(x + e) % W for e in range(-2, 3)]] = c
        if aan: im[y, [(x + e) % W for e in range(-1, 2)]] = q['w']
    licht = np.clip(1.0 - np.hypot((xx - 130) / 95, (yy - 46) / 44), 0, 1) ** .9 * .95 * podiumlicht; vl = is_('vloer'); gl_ = licht + .16 * (vlok(xx / 19., yy / 3.5, 12) - .5); im[vl] = np.where(gl_ > .30, v + 1, v)[vl]; im[vl & R['naad']] = np.where(gl_ > .30, v, q['k_'])[vl & R['naad']]
    R['achtr'] = vl & ~is_('ketel', 'hals') & ~(is_('vat', 'slijm') & (xx < 60)); R['vl'] = vl; R['ketel'] = is_('ketel', 'hals'); R['voor'] = is_('vat', 'slijm', 'ketel', 'hals'); return im, R


# ---------------------------------------------------------------- wat beweegt
def fontein(im, q, x, y, h, seed, f=0, n=11, breed=.86, vak=(0, 0, 240, 112)):
    """vonkenfontein zoals in ronde 3, maar de vonken lopen langs hun baan: lang en geel bij de bron, kort en rood aan het eind"""
    r = np.random.default_rng(seed); g, o, d, w = q['f'], q['f'] + 1, q['f'] + 2, q['w']; vrij = np.ones((H, W), bool)
    def lijn(vx, vy, t0, t1, c, dicht):
        pts = []
        for t in np.linspace(t0, t1, 60):
            px, py = int(round(x + vx * t)), int(round(y - vy * t + h * 2.6 * t * t))
            if 0 <= py < H and (not pts or (py, px) != pts[-1]): pts.append((py, px))
        if any(not (vak[0] <= b < vak[0] + vak[2] and vak[1] <= a < vak[1] + vak[3]) for a, b in pts): return
        k = 1
        while k < len(pts) - 1:                                                     # geen haakjes: schuine streepjes
            if abs(pts[k - 1][0] - pts[k + 1][0]) == 1 and abs(pts[k - 1][1] - pts[k + 1][1]) == 1: pts.pop(k)
            else: k += 1
        if not dicht and any(not vrij[max(a - 1, 0):a + 2, [(b + e) % W for e in (-1, 0, 1)]].all() for a, b in pts): return
        for a, b in pts: im[a, b % W] = c; vrij[a, b % W] = False
    ban = [(i + .5) / n * 2 - 1 + r.uniform(-.04, .04) for i in range(n)]; ban = [(a * h * breed, h * 3.1 * (1 - .30 * abs(a)) * r.uniform(.88, 1.04)) for a in ban if abs(a) > .16]
    for deel in (0, 1):                                                            # eerst de verse gele strepen, dan de koelere
        for i, (vx, vy) in enumerate(ban):
            for k in range(2):
                u = (k / 2 + i * .37 + f / NF) % 1
                if (u < .42) != (deel == 0): continue
                t0 = .12 + .92 * u; lijn(vx, vy, t0, t0 + (.40 - .20 * u / .42 if u < .42 else .11 - .04 * (u - .42) if u < .74 else .012), g if u < .42 else o if u < .74 else d, u < .16)
    ho = h * (.40 + .05 * np.sin(4 * np.pi * f / NF))
    for k in range(int(ho)):                                                        # de straal zelf: smal, onderin het heetst
        px, py = int(x), int(y) - k; im[py, px] = w if k < h * .30 else g
        if k < h * (.20 + .04 * ((f % 3 + k) % 2)): im[py, [px - 1, px + 1]] = g
        if k < h * .08: im[py, [px - 1, px + 1]] = w; im[py, [px - 2, px + 2]] = o
    im[int(y) + 1:int(y) + 3, int(x) - 2:int(x) + 3] = q['k_']; im[int(y) + 1, int(x) - 1:int(x) + 2] = q['v'] + 3


def slier(im, basis, pts, c, seed, m, krul=(), rand=1.6, f=0, golf=1.1, ls=.45):
    """gym_poison.sliert in een willekeurige kleurreeks (basis = eerste nummer), die op beeld f langzaam golft en heen en weer drijft"""
    fa = 2 * np.pi * f / NF; A = np.array(pts, float); xs = xx[0].astype(float); zx = xs + 2.6 * np.sin(fa + seed); t = np.clip((np.searchsorted(A[:, 0], xs, 'right') - 1), 0, len(A) - 2); u = np.clip((xs - A[t, 0]) / (A[t + 1, 0] - A[t, 0]), 0, 1); u = u * u * (3 - 2 * u)
    top = A[t, 1] * (1 - u) + A[t + 1, 1] * u + 3.4 * (vlok(zx / 21., xs * 0 + 2, seed) - .5) + 1.0 * (vlok(zx / 7., xs * 0 + 6, seed + 9) - .5) + golf * np.sin(2 * np.pi * xs / 46. - fa + seed); dik = A[t, 2] * (1 - u) + A[t + 1, 2] * u; dik *= .72 + .75 * vlok(zx / 15., xs * 0 + 8, seed + 5); dik[(xs < A[0, 0]) | (xs > A[-1, 0])] = 0
    X = zx[None].repeat(H, 0); w = (yy + .5 - top) / np.maximum(dik, .1); n = vlok(X / 17. + 3, yy / 1.5 + 5, seed + 1); g_ = vlok(X / 26., yy * 0 + 4, seed + 2) - .5; binnen = (w >= 0) & (w < 1) & (dik > .8) & m
    kern = binnen & (w < .52 + .22 * g_); onder_ = binnen & ~kern & (n > .12 + (w - .50) / .62); ra = binnen & (yy + .5 - top < rand) & (dik > 2.5) & (vlok(X / 13., yy * 0 + 7, seed + 3) > .26); im[onder_] = basis + c - 1; im[kern] = basis + c; im[ra] = basis + c + 1
    for x, y, r_, k in krul:
        r_ = r_ * (1 + .07 * np.sin(fa)); y = y + .7 * np.cos(fa); X, Y = dx_(x) * k, yy - y; d = np.hypot(X, Y); gat = np.hypot(X + r_ * .30, Y - r_ * .12) < r_ * .52; open_ = (X < -r_ * .05) & (Y > -r_ * .25) & (Y < r_ * .62)
        s_ = (d < r_) & ~gat & ~open_ & m; im[s_] = basis + c; im[s_ & (d > r_ - 1.4) & (Y < r_ * .2)] = basis + c + 1
        voet = (np.abs(X - r_ * .1) < r_ * (1.15 + .9 * np.clip(Y / r_, 0, 1))) & (X > -r_ * (.2 + .7 * np.clip(Y / r_ - .55, 0, 1))) & (Y > r_ * .55) & (Y < r_ * 1.25) & m & (im < basis + c); im[voet] = basis + c


def nevel(im, q, veld, m, kleur):
    """nevel als luchtperspectief: wat erachter zit wordt lichter en vlakker maar blijft net te zien. veld = 0-1 met drie trappen"""
    v, n, mz, g = q['v'], q['n'], q['m'], q['g']; rang = np.where(im == q['k_'], 0, np.where(im < v + 6, im - v + 1, np.where(im >= n, im - n + 2, -1))); rang = np.where((im >= mz) & (im < mz + 2), 2, rang); rang = np.where((im >= g) & (im < g + 2), 2, rang)
    tr = np.array(kleur); laag = (veld > .25).astype(int) + (veld > .50) + (veld > .85)                                         # tr[laag - 1][rang] = nieuw nummer
    for i in (1, 2, 3): k = m & (laag == i) & (rang >= 0); im[k] = tr[i - 1][np.minimum(rang, 6)][k]
    k = m & (laag >= 2); im[k & (im == g + 3)] = g + 2; im[k & (im == mz + 3)] = mz + 2


def bank(im, r4, pts, seed, m, f=0, golf=1.25, rand=1.7):
    """mistbank als massa: r4 = tinten (dun, schaduw, lijf, licht); pts = (x, kruin, dikte). Golvende kruin met een lichte rand waar het podiumlicht erop valt, een egaal lijf,
    en een onderkant die via de schaduwtint in lange tongen oplost. De kruin rolt langzaam van links naar rechts door; het lijf eronder ligt stil"""
    A = np.array(pts, float); xs = xx[0].astype(float); t = np.clip(np.searchsorted(A[:, 0], xs, 'right') - 1, 0, len(A) - 2); u = np.clip((xs - A[t, 0]) / (A[t + 1, 0] - A[t, 0]), 0, 1); u = u * u * (3 - 2 * u); r = lambda b, c, s_: vlok(xs / b, xs * 0 + c, s_) - .5
    dik = (A[t, 2] * (1 - u) + A[t + 1, 2] * u) * (1 + .5 * r(19., 8, seed + 2)); dik[(xs < A[0, 0]) | (xs > A[-1, 0])] = 0; rust = A[t, 1] * (1 - u) + A[t + 1, 1] * u - 5.2 * np.abs(r(17., 3, seed) * 2) ** 1.3 + 1.6 * r(8., 6, seed + 1)
    top = rust + golf * np.clip(dik / 8., 0, 1) * (np.sin(2 * np.pi * (xs / 43. - f / NF) + seed) + .22 * np.sin(2 * np.pi * (xs / 21. - f / NF) + 2 * seed))
    d = yy + .5 - top; d0 = yy + .5 - rust; n = vlok(xx / 21., yy / 2.2 + 5, seed + 3) - .5; w = d0 / np.maximum(dik, .1) + .30 * n; b = (d >= 0) & (dik > .8) & m; w = np.where(d0 < 3.5, np.minimum(w, .5), w)
    zoom = (d0 < 0) & (d0 > -np.clip(dik * .42, 0, 7) * (.75 + 1.1 * vlok(xx / 12., yy * 0 + 4, seed + 6))) & m & (im == r4[2]); im[zoom] = r4[1]                          # de nevel vlak achter de kruin is een tint donkerder: zo ligt de bank ervoor
    im[b & (w < 1.25)] = r4[0]; im[b & (w < 1.)] = r4[1]; im[b & (w < .62)] = r4[2]
    g_ = vlok(xx / 15., yy * 0 + 7, seed + 4); im[b & (d < rand * np.clip(g_ * 3 - .35, 0, 1.25)) & (dik > 4)] = r4[3]


def bollen_(items, seed, f=0, rek=5.):
    """zacht veld uit ronde ballen nevel: 1 in de kern, 0 buiten; de rand bolt in grote golven, niet in hoekjes"""
    fa = 2 * np.pi * f / NF; X = xx + 5. * (vlok(xx / 19. + 5, yy / 12. + 3, seed) - .5) + 1.5 * np.sin(fa); Y = yy + 4. * (vlok(xx / 14. + 2, yy / 11. + 9, seed + 1) - .5); v_ = np.zeros((H, W))
    for x, y, a, b in items: v_ += np.exp(-rek / 2 * np.clip(((X - x) / a) ** 2 + ((Y - y) / b) ** 2 - .35, 0, 9))
    return np.clip(v_, 0, 1.2)


def rook(im, r4, wolk, m, f=0, groei=1.):
    """drijvende rook als een doorlopende massa, naar de wolken van wolken_2 (droom.py): bolle koppen alleen langs de bovenrand, een lichte bovenkant die in liggende lagen naar donker gaat,
    en een onderkant die in lange dunne slierten uitwaaiert. Binnenin geen bollen, alleen een paar korte krullende boogjes.
    wolk: koppen = (x, y, halve breedte, halve hoogte) langs de kruin; onder = (midden x, halve breedte, y waar de massa ophoudt, y waar de laatste sliert ophoudt); boog = (x, y, straal, richting);
    vak = het filmvak waarbinnen de kruin beweegt; r4 = tinten (dun, schaduw, lijf, licht)"""
    cx, br, ya, yb = wolk['onder']; sd = wolk['seed']; x0, y0, b_, h_ = wolk['vak']; xs = xx[0].astype(float); fa = 2 * np.pi * f / NF; rek = groei ** .4
    win = np.clip(np.minimum(xs - x0 - 1, x0 + b_ - 2 - xs) / 7., 0, 1); winy = win * np.clip((y0 + h_ - 3 - yy) / 6., 0, 1)
    def kruin(fa, aan):
        t_ = np.full(xs.shape, 999.)
        for i, (x, y, a, b) in enumerate(wolk['koppen']):                            # elke kop drijft een beetje opzij en puilt om de beurt uit
            u = (xs - cx - (x - cx) * rek - aan * 1.5 * np.sin(fa + i * 1.1)) / (a * rek); y_, b2 = ya - (ya - y) * groei, (b + aan * .9 * np.sin(fa + i * 2.1)) * groei ** .6
            t_ = np.minimum(t_, np.where(np.abs(u) < 1, y_ - b2 * np.sqrt(np.clip(1 - u * u, 0, 1)), 999.))
        return t_
    rust, nu = kruin(0., 0), kruin(fa, 1); top = np.where((rust < 900) & (nu < 900), rust + win * (nu - rust), np.where(win > .5, nu, rust)); vol = top < 900
    g = np.where(vol, top, ya); p_ = np.pad(g, 9, 'edge'); glad = np.convolve(p_, np.hanning(19) / np.hanning(19).sum(), 'valid')
    golf = winy * np.sin(fa + xx / 9.); laag = lambda k, b, h: vlok(xx / b + 3, yy / h + golf * .12 + k, sd + k) - .5; lijn = .45 * g + .55 * glad
    w = (yy + .5 - lijn) / np.maximum(ya - lijn, 7) + .34 * laag(1, 17., 3.2) + .10 * laag(2, 6., 2.2)
    uit_ = np.clip((yy - ya + 7. * laag(3, 26., 9.)) / float(yb - ya), 0, 1) + np.clip((np.abs(xs - cx) / (br * rek) - .52) / .48, 0, 1) * np.clip((yy - ya + 9) / 8., 0, 1) * 1.15; sl = vlok(xx / 24., yy / 1.9 + 7, sd + 5)
    massa = (yy + .5 >= top) & (yy < yb) & m & ((uit_ <= 0) | (sl > .16 + .66 * uit_)); im[massa] = r4[2]
    im[massa & (w < .21)] = r4[3]; im[massa & (w > .72)] = r4[1]; im[massa & (uit_ > .04)] = r4[1]; im[massa & (uit_ > .42 + .5 * laag(4, 20., 1.9))] = r4[0]
    im[:] = schoon(im, massa, 9, 2)                                                 # geen losse spikkels in de lagen
    if groei > .9:
        for x, y, a, k_ in wolk['boog']:                                            # kort krullend boogje: loopt van links onder over de kop naar binnen
            U, V = (xx - x) * k_, yy - y; d = np.hypot(U, V * 1.15); h = np.degrees(np.arctan2(-V, U)); str_ = a - .9 * np.clip((60 - h) / 60., 0, 2); bo = (np.abs(d - str_) < .62) & (h > -50) & (h < 165) & massa
            for i in (2, 1, 0): im[bo & (im == r4[i])] = r4[i + 1]


FOEWOLK = dict(seed=43, vak=(128, 8, 72, 48), onder=(180, 74, 47, 62), boog=[(161, 36, 5, 1), (186, 32, 6, -1)],
               koppen=[(175, 26, 13, 11), (159, 31, 12, 10), (193, 28, 13, 11), (145, 40, 11, 9), (208, 37, 12, 9), (134, 46, 13, 6), (178, 50, 62, 5)])
MIJWOLK = dict(seed=54, vak=(16, 48, 104, 48), onder=(66, 66, 95, 109), boog=[(47, 73, 5, 1), (76, 69, 6, -1)],
               koppen=[(60, 62, 14, 11), (78, 63, 13, 9), (43, 68, 13, 11), (95, 72, 12, 9), (30, 77, 13, 8), (108, 80, 13, 6), (17, 87, 13, 4), (66, 92, 66, 7)])


def levend(im0, s, q, R, zicht='', f=0, bronnen=((101, 42, 30, 3), (159, 42, 30, 4), (222, 52, 28, 8)), mist=1., warm=True, licht=1):
    """vonken, platforms en mist op beeld f. zicht: '' = ronde 3, 'A' of 'B' = de proeven voor de leesbaarheid"""
    v, mz, n_ = q['v'], q['m'], q['n']; im = im0.copy(); vl = R['vl']; vv = [v + i for i in range(6)]; nn = [n_ + i for i in range(4)]; plat = schijf(FOE)
    A_ = [[vv[0], vv[1], vv[2], vv[2], vv[3], vv[4], vv[4]], [vv[1], vv[2], vv[3], vv[3], vv[3], vv[4], vv[4]], [vv[2], vv[3], vv[3], vv[3], vv[4], vv[4], vv[4]]]
    if zicht == 'A':                                                               # brede zachte bundel van boven op de tegenstander, met een heldere kern
        nevel(im, q, bundel(182, -22, 175, 74, 20, 46, 61, .05) / 3., ~R['voor'] & (yy > 7) & (yy < 56), A_)
    op_ = lambda pts, zak: [(x, y + (1 - mist) * zak, d * mist) for x, y, d in pts]; rk = nn
    slier(im, v, [(x, y, d * min(1, mist + .2)) for x, y, d in [(76, 56, 0), (88, 53.5, 5), (118, 52.5, 8), (150, 52, 6), (190, 52, 5), (222, 54, 6), (255, 53, 7)]], 3, 31, R['achtr'], golf=0)
    if warm: roze(im, q, 131, 53, 25, 7, vl)
    def vonk_(achter):
        for x, y, h, sd, *vak in bronnen:
            if (zicht == 'B' and x == 159) == achter: fontein(im, q, x, y, h, sd, f, vak=vak[0] if vak else (0, 0, 240, 112))
    vonk_(True)                                                                     # de fontein die achter de wolk staat: alleen de pluim komt erboven uit
    if zicht == 'B' and mist > .05: rook(im, rk, FOEWOLK, ~R['voor'] & ~np.isin(R['naam'], ('lamp', 'brug')) & (yy > 6), f, mist)        # wolk van de rookmachine om de tegenstander heen: voor het neon langs, uitlopend over de podiumrand
    vonk_(False)
    s.img = im
    def top_(s, f_, X, Y):
        l_ = [v + 1, v + 2, v] if not zicht or not licht else [v + 2, v + 3, v + 1]
        riser(s, f_, X, Y, (l_[0], l_[0], l_[2])); m = (f_ < .88) & (s.img == l_[0]); s.img[m & (bundel(122, 34, 196, 76, 10, 20, 31, .1) > 1)] = l_[1]; rg = (f_ >= .88) & (f_ < .97); l3 = (5, 4, 2) if licht else (3, 2, 1); s.img[rg] = np.where(Y < -.45, v + l3[0], np.where(Y < .2, v + l3[1], v + l3[2]))[rg]
    for pt in (FOE, ME): podium3(s, pt, top_, [v + 3, v + 2, v + 1, v, v] if licht else [v + 2, v + 1, v + 1, v, v], v, 4)
    vrij = (schijf(ME) > 1.0) & (plat >= 1.0); im = s.img
    if zicht == 'A':                                                               # mistbank achter de eigen Pokemon, voor vat en ketel langs
        T_, r4 = A_, (vv[1], vv[2], vv[3], vv[4])
        nevel(im, q, mist * bollen_([(64, 70, 50, 24), (26, 74, 34, 16), (100, 72, 26, 14)], 47), vrij & (yy > 40) & (xx < 140), T_)
        bank(im, r4, op_([(-9, 80, 10), (20, 74, 14), (54, 65, 18), (84, 66, 17), (110, 74, 8), (124, 80, 0)], 12), 52, vrij, f)
        bank(im, r4, op_([(-9, 95, 14), (24, 90, 16), (66, 85, 18), (98, 91, 9), (124, 97, 0)], 12), 53, vrij, f)
    if zicht != 'A':
        slier(im, v, [(60, 72.5, 0), (70, 69.5, 6), (80, 67.5, 9), (100, 66, 9), (116, 67, 6), (124, 72, 0)], 2, 33, vrij & ~R['ketel'], [(109, 62.5, 6.2, 1)], golf=0)
        slier(im, v, [(-9, 84, 6), (16, 81.5, 10), (40, 82, 10), (60, 86, 6), (78, 91, 0)], 2, 35, vrij, [(51, 78, 5.6, -1)] if not zicht else (), golf=0)
    if zicht == 'B' and mist > .05:
        rook(im, rk, MIJWOLK, vrij, f, mist)
    slier(im, v, op_([(78, 91, 0), (100, 86, 7), (126, 79.5, 11), (165, 81.5, 11), (205, 80, 10), (236, 78, 9), (265, 80, 8)], 5), 2, 37, vrij, (), golf=0)
    slier(im, v, op_([(112, 108, 0), (138, 102, 7), (172, 99.5, 11), (210, 101, 11), (262, 98, 12)], 5), 1, 39, vrij, (), 1.9, golf=0)
    if zicht: im[:, 240:248] = im[:, 232:240][:, ::-1]; im[:, 248:] = im[:, :8][:, ::-1]         # buiten beeld: gespiegelde rand, kost geen tegels en geeft geen naad bij schudden
    return im


# ---------------------------------------------------------------- de stand en het moment zelf
def adem(s, q, im, R):
    """het neon ademt langzaam: groen en roze om en om, 2,7 seconde per rondje, hooguit een kwart donkerder"""
    g, mz = q['g'], q['m']; is_ = lambda *a: np.isin(R['naam'], a); lamp_ = is_('nis', 'muur', 'ruit') & ((xx < 84) | (xx > 196)); boog = is_('lijst'); uit = []; G_, R_ = ((24, 110, 70), (0, 1, 2, 1)), ((190, 30, 120), (2, 1, 0, 1))
    for nr, waar, (naar, trap), k_ in ((g + 3, is_('nis'), G_, .42), (g + 2, is_('nis'), G_, .55), (g + 1, lamp_, ((16, 60, 62), G_[1]), .5), (mz + 3, boog, R_, .45), (mz + 2, boog, R_, .45)):
        c = s.kleur[nr][0]; r = [tuple(int(a + (b - a) * k_ * i / 2) for a, b in zip(c, naar)) for i in trap]; k = s.k(r, r, r); s.kring(k, 4, 40); uit.append(k)
        if nr == mz + 2: waar = waar | (yy > 48)                                    # de roze gloed op de mist hoort bij het neon en ademt mee
        for i in im: i[(i == nr) & waar & (yy > 5)] = k
    return uit


def scene(naam): s = Scene(naam); s.zacht = True; q = ramp(s); d3 = lambda c: (c,) * 3; s.schaduw = [(30, 20, 56)] * 3; s.helling = [(0,) + d3((20, 10, 36)), (111,) + d3((26, 13, 46))]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.banden = [(0, 0, 0)]; return s, q


VAKKEN = [((80, 8, 48, 40), 7, 3), ((208, 24, 32, 40), 7, 3), (MIJWOLK['vak'], 20, NF), (FOEWOLK['vak'], 20, NF)]     # (vak, tempo, beelden): twee fonteinen, de rook achter de eigen Pokemon en die achter de tegenstander
RUST = ((101, 42, 29, 3, VAKKEN[0][0]), (222, 52, 27, 8, VAKKEN[1][0]))


def finale_poison_1():
    s, q = scene('finale_poison_1'); im0, R = vast(s, q); uit = [levend(im0, s, q, R, 'B', f, RUST) for f in range(NF)]; G3, G2, G1, R3, R2 = adem(s, q, uit, R)
    for i in uit: i[i == q['g'] + 3] = q['w']                                       # mond van de groene lamp
    for i in uit:                                                                   # tegel waar groene bundel en roze gloed samenkomen: groen blijft, anders wordt de bundel daar recht afgesneden
        c = i[48:56, 104:112]
        for oud, nw in ((q['m'], 1), (q['m'] + 1, 2), (q['m'] + 2, 3), (R2, 3)): c[c == oud] = q['v'] + nw
    for i in uit:                                                                   # waar rook en neon een tegel delen krijgt de rook zijn eigen tinten en wijkt het licht erachter
        for y in range(8, 56, 8):
            for x in range(128, 216, 8):
                c = i[y:y + 8, x:x + 8]
                if not np.isin(c, [q['n'] + j for j in range(4)]).any(): continue
                if np.isin(c, [G1, G2, G3, q['g'], q['g'] + 1, q['g'] + 2]).any(): c[c == q['n'] + 3] = q['n'] + 2
                else:
                    for oud, nw in ((q['m'], q['v'] + 1), (q['m'] + 2, q['m'] + 1), (q['m'] + 3, R3)): c[c == oud] = nw
    s.img = uit[0].copy()
    buiten = np.ones((H, W), bool)
    for (x, y, b, h), _, _ in VAKKEN: buiten[y:y + h, x:x + b] = False
    buiten[:, 240:] = False
    for i in uit: i[:, 240:] = uit[0][:, 240:]
    los = np.array([(i != uit[0]) & buiten for i in uit]).any(0); assert not los.any(), ('beweging buiten een vak', np.argwhere(los)[:9].tolist())
    A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; v5 = A('v', 0, 1, 2, 3, 4)
    s.paletten = [k + v5 + A('v', 5) + A('n', 0, 1, 2, 3) + A('m', 1) + [R3, R2], k + v5 + A('v', 5) + A('m', 0, 1, 2) + [R3, R2] + A('f', 0) + A('w', 0), k + v5 + A('g', 0, 1, 2) + A('f', 0, 1, 2) + A('w', 0) + [G1], k + v5 + A('g', 0) + [G3, G2, G1] + A('n', 0, 1, 2) + A('w', 0)]
    for vak, tempo, n in VAKKEN: s.film(vak, uit[:n], tempo)
    return s


def finale_poison_b1():
    """het daglicht zakt weg: dezelfde zaal in schemerkleuren"""
    s = P.gym_poison(); s.naam = 'finale_poison_b1'; f = lambda c: tuple(int(v) for v in np.array(c) * (.50, .40, .62) + (4, 0, 22)); s.kleur = [s.kleur[0]] + [tuple(f(c) for c in r) for r in s.kleur[1:]]; s.helling = [(h[0],) + tuple(f(c) for c in h[1:]) for h in s.helling]; s.schaduw = [f((82, 62, 92))] * 3; return s


def moment(i, mist, bronnen, f, warm=True, licht=1, **a):
    s, q = scene('finale_poison_b%d' % i); im0, R = vast(s, q, **a); s.img = levend(im0, s, q, R, 'B', f, bronnen, mist, warm, licht); A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; v5 = A('v', 0, 1, 2, 3, 4)
    if i >= 5:                                                                      # waar rook, neon en vonken een tegel delen krijgt de rook zijn eigen tinten
        for y in range(8, 56, 8):
            for x in range(128, 216, 8):
                c = s.img[y:y + 8, x:x + 8]; heeft = lambda *n: np.isin(c, n).any()
                if not heeft(*A('n', 0, 1, 2, 3)): continue
                if heeft(*A('f', 0, 1, 2)) and np.isin(c, A('n', 0, 1, 2, 3)).sum() < 26:            # maar een randje rook: dat krijgt de paarse tinten van de zaal
                    for j in range(4): c[c == q['n'] + j] = q['v'] + 1 + j
                elif heeft(*A('f', 0, 1, 2)):
                    for j in range(4): c[c == q['m'] + j] = q['v'] + 2 + j
                    c[c == q['f'] + 2] = q['f'] + 1; c[c == q['v'] + 1] = q['v'] + 2; c[c == q['v']] = q['k_']
                else: c[c == q['m'] + 3] = q['m'] + 2
    if i >= 5: s.paletten = [k + v5 + A('v', 5) + A('n', 0, 1, 2, 3) + A('m', 0, 1, 2), k + v5 + A('v', 5) + A('m', 0, 1, 2, 3) + A('f', 0, 1) + A('w', 0), k + v5 + A('g', 0, 1, 2, 3) + A('f', 0, 1, 2) + A('w', 0), k + A('v', 2, 3, 4, 5) + A('n', 0, 1, 2, 3) + A('g', 2, 3) + A('f', 0, 1) + A('w', 0)]
    return s


def finale_poison_b2(): return moment(2, .0, (), 0, False, 0, open_=0., podiumlicht=.45, neon_m=0, neon_g=0, rook=(0, 0, 0, 0), lampen_=())
def finale_poison_b3(): return moment(3, .0, (), 1, False, 0, open_=.45, podiumlicht=.70, kier=True, neon_m=0, neon_g=1, rook=(0, 0, 0, 0), lampen_=())
def finale_poison_b4(): return moment(4, .55, (), 2, False, open_=.80, podiumlicht=.9, neon_m=1, neon_g=2, rook=(0, 0, 0, 0), lampen_=(0,))
def finale_poison_b5(): return moment(5, .80, ((101, 42, 12, 3), (159, 42, 12, 4), (222, 52, 11, 8)), 3, neon_m=1, rook=(2, 2, 0, 0), lampen_=(0, 6))
def finale_poison_b6(): return moment(6, 1., ((101, 42, 42, 3), (159, 42, 42, 4), (222, 52, 40, 8)), 4, licht=2, rook=(3, 3, 3, 3), lampen_=(0, 1, 2, 6))
def finale_poison_b7(): return moment(7, 1., ((101, 42, 36, 3), (159, 42, 30, 4), (222, 52, 34, 8)), 5, licht=2)
def finale_poison_b8(): return moment(8, 1., ((101, 42, 31, 3), (159, 42, 14, 4), (222, 52, 29, 8)), 0)


SCENES = [finale_poison_1, finale_poison_b1, finale_poison_b2, finale_poison_b3, finale_poison_b4, finale_poison_b5, finale_poison_b6, finale_poison_b7, finale_poison_b8]
# (beeld, beeldjes, schudden, flits): voorstel voor FINALES in tools/grounded/gevechtsachtergronden.py; b6 = de laatste Pokemon verschijnt (beeldje 43)
TEMPO = [('b1', 9, 0, 0), ('b2', 9, 0, 0), ('b3', 8, 0, 0), ('b4', 8, 1, 0), ('b5', 9, 1, 0), ('b6', 14, 3, 5), ('b7', 12, 1, 0), ('b8', 12, 0, 0)]


# ---------------------------------------------------------------- vellen, meting en gif
def spr(p):
    from PIL import Image
    i = Image.open(f'{HIER}/../../../../graphics/pokemon/{p}.png'); a = np.asarray(i)[:64, :64]; pal = np.array(i.getpalette()[:48]).reshape(-1, 3); return np.dstack([pal[a % 16], np.where(a % 16, 255, 0)]).astype(np.uint8)


def gevecht(im, foe=None, ik='umbreon', groei=1., vakken=True):
    """het nagebootste gevechtsscherm: tegenstander op x 144-208, eigen Pokemon op x 32-96, twee tekstvakken"""
    from PIL import Image, ImageDraw
    c = im.copy(); d = ImageDraw.Draw(c)
    if foe: w = max(2, int(64 * groei)); f = Image.fromarray(spr(foe + '/anim_front')).resize((w, w), 0); c.paste(f, (176 - w // 2, 70 - w), f)
    k = Image.fromarray(spr(ik + '/back')); c.paste(k, (32, 50), k)
    for r in ((0, 15, 116, 36), (128, 77, 240, 102)) if vakken else (): d.rectangle(r, (40, 42, 56), (222, 226, 232))
    return c


def meet(im, p, x0, y0):
    """helderheid (0-255) langs de omtrek. Geeft drie getallen: gemiddeld verschil tussen de rand van de sprite en de achtergrond ernaast (2 pixels aan elke kant);
    hetzelfde met de best afstekende randpixel (de zwarte lijn of het vlak erachter, dat is wat het oog volgt); en welk deel van de omtrek ook dan wegvalt (minder dan 45)"""
    a = np.asarray(im).astype(float) @ (.299, .587, .114); sp = spr(p); M = np.zeros((176, 368), bool); Q = np.zeros((176, 368)); sn = np.s_[y0:y0 + 64, x0 + 64:x0 + 128]; M[sn] = sp[..., 3] > 0; Q[sn] = sp[..., :3] @ (.299, .587, .114); M, Q = M[:112, 64:304], Q[:112, 64:304]; g_, b_ = [], []
    for y, x in zip(*np.nonzero(M)):
        if M[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2].all(): continue
        s = np.s_[max(y - 2, 0):y + 3, max(x - 2, 0):x + 3]; m = M[s]; bg = a[s][~m].mean(); g_.append(abs(Q[s][m].mean() - bg)); b_.append(np.abs(Q[s][m] - bg).max())
    return np.mean(g_), np.mean(b_), np.mean(np.array(b_) < 45) * 100


def zicht():
    """vel_poison_zicht.png: ronde 3, de vorige B en de nieuwe stand, met vier tegenstanders en vier eigen Pokemon, en de meting eronder"""
    from PIL import Image, ImageDraw, ImageFont
    drie = [('Ronde 3 (ongewijzigd)', Image.open(HIER + '/beeld/finale_poison_dag.png').convert('RGB')), ('Vorige B', Image.open(HIER + '/ronde1_finale_poison/finale_poison_1_dag.png').convert('RGB')), ('Nieuw: drijvende rook', Image.open(HIER + '/beeld/finale_poison_1_dag.png').convert('RGB'))]
    paar = [('buzzquito', 'umbreon'), ('hoatoxin', 'dewgong'), ('zekrom', 'hoatoxin'), ('togekiss', 'blastoise')]; ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 19)
    v = Image.new('RGB', (3 * 736 + 8, 5 * 372 + 330), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, (naam, im) in enumerate(drie):
        x = 8 + i * 736; d.text((x, 6), naam, (240, 240, 240), ft); v.paste(im.resize((720, 336), 0), (x, 32))
        for j, (a, b) in enumerate(paar): y = 372 * (j + 1); d.text((x, y + 6), f'{a.capitalize()} tegen {b.capitalize()}', (240, 240, 240), ft); v.paste(gevecht(im, a, b).resize((720, 336), 0), (x, y + 32))
        y = 372 * 5 + 8; d.text((x, y), 'Omtrek, helderheidsverschil: gemiddeld / beste randpixel / deel dat wegvalt', (190, 196, 210), ft.font_variant(size=17))
        rij = [(f'{a.capitalize()} (tegenstander)', a + '/anim_front', 144, 6) for a, _ in paar] + [(f'{b.capitalize()} (eigen)', b + '/back', 32, 50) for _, b in paar]
        for j, (t, p, x0, y0) in enumerate(rij): m = meet(im, p, x0, y0); print(naam[:8], t, '%.0f %.0f %.0f%%' % m); d.text((x, y + 32 + j * 32), t, (240, 240, 240), ft); d.text((x + 380, y + 32 + j * 32), '%.0f  /  %.0f  /  %.0f%%' % m, (255, 170, 120) if m[2] >= 10 else (170, 235, 170), ft)
    v.save(HIER + '/vel_poison_zicht.png')


def main():
    """vel_finale_poison.png, en met een pad erachter ook de gif op echt tempo in het nagebootste gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    import json, base64
    if sys.argv[1:] == ['zicht']: return zicht()
    lees = lambda n: Image.open(f'{HIER}/beeld/{n}_dag.png').convert('RGB'); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); A, B = 'finale_poison_b', 'finale_poison_1'; t0 = np.cumsum([0] + [b[1] for b in TEMPO])
    nm = [('gym_poison', 'de rustige zaal')] + [(A + str(i + 1), f'{TEMPO[i][0]}: beeldje {t0[i]}-{t0[i + 1]}' + ('  = het moment, hier verschijnt de laatste Pokemon' if i == 5 else '')) for i in range(8)] + [(B, 'de stand die blijft (beweegt)')]
    v = Image.new('RGB', (4 * 728 + 8, 3 * 368), (24, 24, 32)); d = ImageDraw.Draw(v)
    def zet_(k, t, im): x, y = 8 + k % 4 * 728, k // 4 * 368; d.text((x, y + 4), t, (240, 240, 240), ft); v.paste(im.resize((720, 336), 0), (x, y + 28))
    for k, (n, t) in enumerate(nm): zet_(k, t, lees(n))
    zet_(10, 'de stand met Buzzquito', gevecht(lees(B), 'buzzquito', 'umbreon')); zet_(11, 'de stand met Hoatoxin', gevecht(lees(B), 'hoatoxin', 'dewgong')); v.save(HIER + '/vel_finale_poison.png')
    if len(sys.argv) < 2: return
    data = json.load(open(f'{HIER}/data/{B}.json')); lijst = lambda b, w: np.frombuffer(base64.b64decode(b), np.uint8).reshape(-1, w); basis = lijst(data['img'], 256)[:112]; fl = [dict(f, b=[lijst(b, f['vak'][2]) for b in f['beelden']['0']]) for f in data['films']]
    def stand(t):
        """de stand op beeldje t: films en ademend neon, zoals src/fu_battle_bg.c het doet"""
        im = basis.copy(); kl = np.array(data['kleur'][0], float)
        for f in fl: x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][f['volgorde'][t // f['tempo'] % len(f['volgorde'])]]
        for r, te in data['kring']: k0 = kl[r].copy(); s_, m = t // te, t % te * 16 // te / 16; kl[r] = [k0[(i + s_) % len(r)] * (1 - m) + k0[(i + s_ + 1) % len(r)] * m for i in range(len(r))]
        return Image.fromarray(kl.astype(np.uint8)[im][:, :240])
    uit, duur = [], []
    def zet(im, foe, n, schud=0, licht=0., groei=1.):
        a = np.roll(np.asarray(im).astype(float), schud, 1); a = a + (255 - a) * licht; uit.append(gevecht(Image.fromarray(a.astype(np.uint8)), foe, 'umbreon', groei).resize((720, 336), 0)); duur.append(n)
    zet(lees('gym_poison'), None, 60); t = 0
    for n, bd, sc, f_ in TEMPO:
        im = lees('finale_poison_' + n)
        for i in range(0, bd, 3): zet(im, 'buzzquito' if n in ('b6', 'b7', 'b8') else None, min(3, bd - i), sc * (1 if i // 3 % 2 else -1), f_ / 16 * max(0, 1 - i / 12), min(1, .3 + i / 13) if n == 'b6' else 1)
    for t in range(0, 480, 5): zet(stand(t), 'buzzquito', 5)
    # beeldjes van 1/60 s naar honderdsten, zonder dat de afronding oploopt
    som = np.round(np.cumsum([0] + duur) * 100 / 60).astype(int); ms = [int(b - a) * 10 for a, b in zip(som, som[1:])]; uit[0].save(sys.argv[1], save_all=True, append_images=uit[1:], duration=ms, loop=0); print('gif', sum(ms), 'ms')


if __name__ == '__main__': main()
