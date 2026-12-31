"""Ronde 6, groep 4: de rijdende spooktrein opnieuw getekend (spooktrein_2). Compositie, kleuren en beweging komen uit `spooktrein` (g3_plan.py); het tekenwerk is nieuw: alles staat op dezelfde
plek in de ruimte, maar elk vlak, elke naad en elke rand is een getrokken lijn, en de losse dingen (lantaarn, rongen, bomen, struiken) zijn pixel voor pixel getekend.
Gebruik: python3 g4_trein.py (bouwt en maakt vel_g4_trein.png: dag, avond, nacht, drie momenten, het gevechtsscherm, oud naast nieuw op 4x)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import L, W, H, xx, yy
from droog import boog, dx_, buis
from droom import ell
from g3_oud import start, Oog

Q = 1 / 12; OOG = Oog(176 * Q, -90., 400.); AS = np.array([np.cos(np.radians(25)), 0, np.sin(np.radians(25))]); A0 = np.array([54., 0, 400.])
BU = lambda m: (np.roll(m, 1, 1) | np.roll(m, -1, 1) | np.pad(m, ((1, 0), (0, 0)))[:H] | np.pad(m, ((0, 1), (0, 0)))[1:]) & ~m


def _teken(vorm, pts):
    """kolom 0 tot 247 is het beeld met een stuk rechts ervan, 248 tot 255 het stukje links van het beeld (voor het schudden)"""
    b = Image.new('1', (W, H)); d = ImageDraw.Draw(b); q = [(x + 8, y) for x, y in pts]; d.polygon(q, 1, 1) if vorm else d.line(q, 1); return np.roll(np.asarray(b), -8, 1)
def vlak(pts): return _teken(1, pts)
def lijn(pts): return _teken(0, pts)


def pt(u, z, y):
    """plek op het beeld: u = langs de trein (naar achteren), z = dwars (min = naar ons toe), y = hoogte boven de rails"""
    return OOG.scherm(*((A0 + AS * u + np.array([-AS[2], 0, AS[0]]) * z + (0, y, 0)) * Q))
def V(*p): return vlak([tuple(np.floor(np.array(pt(*q)) + .5)) for q in p])
def LN(*p): return lijn([tuple(np.floor(np.array(pt(*q)) + .5)) for q in p])
def schuif(m, dx, dy):
    m = np.roll(m, (dy, dx), (0, 1)); m[:max(dy, 0)] = False
    if dy < 0: m[dy:] = False
    return m


def stempel(b, x, y, rijen, kl, m=None):
    """zet een met letters getekend plaatje neer; x, y = linksboven; punt = doorzichtig"""
    for j, r in enumerate(rijen):
        for i, c in enumerate(r):
            if c != '.' and 0 <= y + j < H and (m is None or m[y + j, (x + i) % W]): b[y + j, (x + i) % W] = kl[c]


# ================================================================ met de hand getekend
DEN = {'g': ('....2....', '...123...', '..11233..', '...1233..', '.1112333.', '..112333.', '112223333'), 'm': ('...2...', '..123..', '.11233.', '..1233.', '.112333', '1122333'), 'k': ('..2..', '.123.', '11233', '.1233', '11233')}
BOOM = {'a': ('..2.......2..', '..22..3...2..', '3..2..3.22...', '.332.3322....', '...33122.....', '.....123.....', '.....123.....', '....11233....', '..1122.3333..'),
        'b': ('......2...2..', '.2....2..22..', '.22.2.2222...', '...222.2.....', '....1223.....', '....123......', '.....123.....', '....11233....', '..1122.3333..'),
        'c': ('..2....2.', '..22..22.', '2..2.22..', '.22223...', '...123...', '...123...', '..11233..')}
STRUIK = {'g': ('.....1111........', '...1111221.111...', '.1111122211112...', '11122221111222233', '12222222222222333', '.2222233322333333'),
          'k': ('...111.....', '.11112211..', '11122112233', '12222222333', '.2223333333')}
PAAL = ('....12....', '1111122222', '....12....', '.11112222.', '....12....', '....12....', '....12....', '....12....')
KAP = ('.....kkk.....', '....ksuvk....', '....kkkkk....', '...kstuvk....', '..ksstuuvk...', '.ksstttuuvvk.', 'ksstttttuuuvk', 'kkkkkkkkkkkkk')
VOET = ('.kkkkkkkkkkk.', '.kssttttuuvk.', '..kkkkkkkkk..')
GLAS = [('BBBBBBB', 'BBBABBC', 'BBAABBC', 'BBAAABC', 'BAAAABC', 'BAAAABC', 'BBAABBC'), ('BBBBBBB', 'BBBBBBC', 'BBBABBC', 'BBAAABC', 'BAAAABC', 'BAAAABC', 'BBAABBC'),
        ('BBBBBBB', 'BBBBABC', 'BBBAABC', 'BBAAABC', 'BBAAABC', 'BAAAABC', 'BBAABBC'), ('BBBBBBB', 'BBBBBBC', 'BBBBBBC', 'BBABBBC', 'BBAABBC', 'BAAAABC', 'BBAABBC')]
RONG = ('.kkkkk.', 'ksstuvk', 'ktttuvk', '.kkkkk.', '.kstuk.', '.kstuk.', '.kstuk.', '.kstuk.', '.kstuk.', '.kstuk.', 'ksstuvk', 'kkkkkkk')
WOLK = [('..111..', '1222221', '.33333.'), ('....111....', '..11222111.', '12222222221', '.333.33333.'),
        ('.....111.......', '...1122211.11..', '.11222222212211', '122222222222222', '.33222233222333', '...3333..3333..')]      # het ene wolkje voor de maan: klein, half en heel
DWAAL = [('...C......', '...CC.....', '..CBC.....', '..CBBC....', '.CBBBBC...', '.CBAABBC..', 'CBBAAABC..', 'CBAAAABC..', 'CBBAABBC..', '.CBBBBC...', '..CCCC....'),
         ('..........', '....C.....', '...CBC....', '..CBBC....', '.CBBBBC...', '.CBAABBC..', 'CBBAAABC..', 'CBAAAABC..', 'CBBAABBC..', '.CBBBBC...', '..CCCC....'),
         ('.....C....', '....CC....', '...CBC....', '..CBBBC...', '.CBBBBC...', '.CBAABBC..', 'CBBAAABC..', 'CBAAAABC..', 'CBBAABBC..', '.CBBBBC...', '..CCCC....')]


def bank(i, x, y, a, e, m, kl, helling=0., soort=0):
    """een lange bank wolk of mist met een paar grote koppen: een lichte bovenrand, een effen lijf en een donkere onderkant die golft. kl = (licht, lijf, donker)"""
    if a < 5: return
    e = max(e, 2.)
    koppen = ((0, .1, .98, .42),) + (((-.62, 0, .38, .55), (-.20, -.35, .34, .95), (.22, -.1, .34, .70), (.62, .1, .38, .42)), ((-.55, .1, .45, .45), (.08, -.25, .36, .90), (.44, 0, .34, .62), (.74, .15, .26, .32)))[soort]
    Y = yy - y - helling * dx_(x); q = np.zeros((H, W), bool)
    for u, v, w, h in koppen: q |= np.hypot((dx_(x) - u * a) / (w * a), (Y - v * e) / max(h * e, .45)) < 1
    q &= Y < e * (.46 - .42 * np.clip(np.abs(dx_(x)) / a, 0, 1) ** 3) + .55 * np.sin(dx_(x) * 9 / a * .7 + soort)
    k = q & np.roll(q, 1, 1) & np.roll(q, 2, 1) & np.roll(q, 3, 1); q = k | np.roll(k, -1, 1) | np.roll(k, -2, 1) | np.roll(k, -3, 1)      # geen losse puntjes: elk rijtje is minstens vier lang
    mid = np.abs(dx_(x)) < a * .72; dun = max(1, int(round(e * .42))); o = q & ~schuif(q, 0, -1) & schuif(q, 0, 1) & mid; lt = q & ~o & ~schuif(q, dun // 2, dun) & mid & schuif(q, 0, -1); i[q & m] = kl[1]; i[o & m] = kl[2]; i[lt & m] = kl[0]


# ================================================================ de trein
def _trein(f=0):
    """beeld met de wielen in stand f (0-3); geeft de scene en alles wat de films nodig hebben"""
    G = lambda y, c: (y, c, c, c); s = start('spooktrein_2', [G(0, (22, 18, 48)), G(12, (50, 38, 84)), G(15, (84, 76, 122)), G(19, (108, 122, 146)), G(25, (108, 142, 142)), G(35, (70, 100, 110)), G(56, (38, 44, 68)), G(111, (32, 32, 54))], [(20, 18, 40)] * 3)
    b = s.img; T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((18, 12, 32)); ro = T((226, 154, 108), (178, 104, 82), (130, 70, 72), (90, 48, 62)); st = T((160, 170, 188), (108, 116, 144), (72, 76, 108), (46, 46, 76))
    gr = T((236, 255, 226), (148, 248, 184), (64, 190, 146)); rg = T((194, 194, 130), (168, 130, 88)); bi = T((106, 92, 98), (76, 64, 82), *[(54, 54, 80)] * 2); gd = st + 3
    ma = T((240, 250, 224), (206, 228, 208), (150, 176, 176)); be = T((112, 110, 150), (82, 76, 124), (58, 50, 98)); wd = T((86, 122, 122), (56, 88, 100), (36, 58, 80), (24, 36, 60)); s.kring(bi, 4, 3)
    KS = dict(k=k_, s=st, t=st + 1, u=st + 2, v=st + 3, A=gr, B=gr + 1, C=gr + 2); KB = {'1': wd + 1, '2': wd + 2, '3': wd + 3}
    # --- het spoorbed: grind, bielzen die onder de trein door schieten (kleurkring), en een schouder van donker grind
    z = OOG.f * OOG.eh / (yy + .5 - OOG.yh); X, Z = (dx_(120) + .5) * z / OOG.f * 12, z * 12; ua = (X - A0[0]) * AS[0] + (Z - A0[2]) * AS[2]; va = (X - A0[0]) * AS[2] - (Z - A0[2]) * AS[0]
    bed = (yy > 46) & (np.abs(va) < 50); b[bed] = gd; ligt = bed & (np.abs(va) < 40); b[ligt] = (bi + (-np.floor(ua / 7)).astype(int) % 4)[ligt]
    # de schaduw van de trein op het bed: vaste donkere baan
    for u0, lh in ((0, 56), (-134, 56), (133, 60)): b[V((u0 - lh, 24, 0), (u0 + lh, 24, 0), (u0 + lh, -25, 0), (u0 - lh, -25, 0)) & bed] = gd
    for z_ in (30, -30): q = LN((-190, z_, 1), (200, z_, 1)); b[schuif(q, 0, 1)] = st + 2; b[q] = st

    def om(m, vul=None):
        if vul is not None: b[m] = vul
        b[BU(m)] = k_

    # --- een schijfwiel zoals onder een goederenwagon, gerekend op het staande vlak door de rail: velg met lichtkant, donkere ring, effen schijf met drie ronde gaten die meedraaien, naaf
    def wiel(u0, x, z_, r=7.6):
        D = OOG; dx, dy = (dx_(120) + .5) / D.f, -(yy + .5 - D.yh) / D.f; N = np.array([AS[2], 0, -AS[0]]); d = (N[0] * A0[0] + N[2] * A0[2] - z_) * Q / (dx * N[0] + N[2])
        u = ((dx * d / Q - A0[0]) * AS[0] + (d / Q - A0[2]) * AS[2]) - u0 - x; y = (D.eh + dy * d) / Q - r - 1; rr = np.hypot(u, y); m = rr < r; li = -u * .6 + y * .8
        om(m, st + 1); b[m & (li > .6)] = st; b[m & (rr < r - 1.5)] = st + 3; s_ = rr < r - 2.5; b[s_] = st + 1
        for i in range(3): h = 2 * np.pi * (i / 3 - f / 12) + .5; b[s_ & (np.hypot(u - 3.7 * np.cos(h), y - 3.7 * np.sin(h)) < 1.05)] = k_
        b[rr < 2.6] = st + 2; b[rr < 1.7] = st
    def draaistel(u0, x, z_):
        """twee wielen, elk los te zien, met de poot van het draaistel ertussen; de rail loopt voor de flenzen langs"""
        for d in (-9.8, 9.8): wiel(u0, x + d, z_)
        q = V((u0 + x - 1.6, z_ - 1, 12), (u0 + x + 1.6, z_ - 1, 12), (u0 + x + 1.6, z_ - 1, 4.5), (u0 + x - 1.6, z_ - 1, 4.5)); om(q, st + 2); b[q & ~schuif(q, 1, 0)] = st + 1
        q = LN((u0 + x - 20, z_, 1), (u0 + x + 20, z_, 1)); b[schuif(q, 0, 1)] = st + 2; b[q] = st

    def buffer(u0, z_):
        """buffer: een ronde kast op de stootbalk en een bolle schijf ervoor"""
        (x0, y0), (x1, y1) = pt(u0, z_, 16), pt(u0 - 9, z_, 16); d, u = buis([(x0, y0), (x1, y1)], 2.4); m = d < 1; om(m, st + 1); b[m & (u < -.25)] = st; b[m & (u > .45)] = st + 2
        x1, y1 = np.floor(x1) + .5, np.floor(y1) + .5; ac = ell(x1 + 1, y1, 2.6, 5.6) < 1; sc = ell(x1, y1, 2.6, 5.6) < 1; om(ac | sc, st + 3); b[sc] = st + 1; b[sc & ~schuif(sc, 1, 0)] = st; b[ell(x1, y1 - .5, 1.1, 2.6) < 1] = st

    # --- een platte wagon: onderstel, langsbalk met rongpotten, stootbalk met buffers, dek van rechte platen in een lijst
    LH, D_ = 58., 32.; NX = (-58, -35, -12, 12, 35, 58)
    def platte(u0, donker, luik, gloed=()):
        U = lambda x, z_, y: (u0 + x, z_, y); by, dy = 14, 20
        # onder de langsbalk is het donker; in het midden hangt een kist met een klep
        b[V(U(-55, -26, 14), U(55, -26, 14), U(55, -26, 7), U(-55, -26, 7))] = k_
        for x in (-31, 31): draaistel(u0, x, -30)
        q = V(U(-9, -28, 14), U(9, -28, 14), U(9, -28, 4.5), U(-9, -28, 4.5)); om(q, st + 2); b[q & ~schuif(q, 1, 0)] = st; b[q & ~schuif(q, 0, -1)] = st + 3; h = LN(U(-9, -28, 9), U(9, -28, 9)); b[h & q] = st + 1; b[schuif(h, 0, 1) & q] = st + 3
        zij = V(U(-LH, -D_, dy), U(LH, -D_, dy), U(LH, -D_, by), U(-LH, -D_, by)); kop = V(U(-LH, D_, dy), U(-LH, -D_, dy), U(-LH, -D_, by), U(-LH, D_, by)); dek = V(U(-LH, D_, dy), U(LH, D_, dy), U(LH, -D_, dy), U(-LH, -D_, dy))
        alles = zij | kop | dek; om(alles)
        b[kop] = ro + 1; b[zij] = ro + 2; b[dek] = ro + 1
        # langsbalk: donkere onderflens, en rongpotten met een lichte linkerkant
        o = LN(U(-LH, -D_, by), U(LH, -D_, by)); b[(o | schuif(o, 0, -1)) & alles] = ro + 3; o = LN(U(-LH, D_, by), U(-LH, -D_, by)); b[(o | schuif(o, 0, -1)) & alles] = ro + 2
        for x in (-46, -23.5, 0, 23.5, 46):
            p = V(U(x - 2.6, -D_ - .5, 18.4), U(x + 2.6, -D_ - .5, 18.4), U(x + 2.6, -D_ - .5, 13.4), U(x - 2.6, -D_ - .5, 13.4)); b[p] = ro + 1; b[p & ~schuif(p, 1, 0)] = ro; b[p & ~schuif(p, -1, 0)] = ro + 3; b[schuif(p, 1, 0) & ~p & zij] = ro + 3; b[p & ~schuif(p, 0, -1)] = ro + 3
        # dek: platen met een lichte rand links en boven en een naad ertussen
        LI = 7; vak = V(U(-LH + LI, D_ - LI, dy), U(LH - LI, D_ - LI, dy), U(LH - LI, -D_ + LI, dy), U(-LH + LI, -D_ + LI, dy)) & dek
        for i, (x0, x1) in enumerate(zip(NX, NX[1:])):
            x0, x1 = max(x0, -LH + LI), min(x1, LH - LI)
            for j, (z0, z1) in enumerate(((D_ - LI, 0), (0, -D_ + LI))):
                if (i, j) == donker: b[V(U(x0, z0, dy), U(x1, z0, dy), U(x1, z1, dy), U(x0, z1, dy)) & vak] = ro + 2
        for x, z_, w in gloed:                                                                   # schijnsel van een lantaarn: twee gladde kringen op het dek
            cx, cy = pt(u0 + x, z_, dy)
            for g_, c in ((1., rg + 1), (.74, rg)): b[(np.hypot(dx_(cx) / w, (yy - cy) / (w * .46)) < g_) & dek] = c
        for x in NX[1:-1]: q = LN(U(x, D_ - LI, dy), U(x, -D_ + LI, dy)) & vak; b[schuif(q, 1, 0) & vak] = ro; b[q] = ro + 3
        q = LN(U(-LH + LI, 0, dy), U(LH - LI, 0, dy)) & vak; b[schuif(q, 0, 1) & vak & (b != ro + 3)] = ro; b[q] = ro + 3
        # de lijst om het dek: licht aan onze kant, een donkere binnenlijn, bouten op gelijke afstand
        q = (LN(U(-LH + LI, D_ - LI, dy), U(LH - LI, D_ - LI, dy)) | LN(U(LH - LI, D_ - LI, dy), U(LH - LI, -D_ + LI, dy)) | LN(U(LH - LI, -D_ + LI, dy), U(-LH + LI, -D_ + LI, dy)) | LN(U(-LH + LI, -D_ + LI, dy), U(-LH + LI, D_ - LI, dy))) & dek; b[q] = ro + 3
        rl = (LN(U(-LH, -D_, dy), U(LH, -D_, dy)) | LN(U(-LH, D_, dy), U(-LH, -D_, dy))) & alles; b[rl] = ro
        # klinknagels op gelijke afstand in de lijst, zoals op de treeplank van de locomotief van de schroothoop
        for lijn_, dy_ in ((LN(U(-LH, -D_, dy), U(LH, -D_, dy)), 2), (LN(U(-LH + LI, D_ - LI, dy), U(LH - LI, D_ - LI, dy)), 2)):
            for x in range(4 + int(u0) % 5, 244, 7):
                y = np.nonzero(lijn_[:, x])[0]
                if len(y) and all(b[y[0] - dy_ + e, x] == ro + 1 for e in (-1, 0, 1) if y[0] < H - 1): b[y[0] - dy_, x] = ro + 3
        # een luik met een ring
        if luik:
            i, j = luik; x0, x1 = NX[i] + 5.5, NX[i + 1] - 4.5; z0, z1 = ((D_ - LI - 6, 6), (-6, -D_ + LI + 6))[j]; P4 = [U(x0, z0, dy), U(x1, z0, dy), U(x1, z1, dy), U(x0, z1, dy)]; b[V(*P4)] = ro + 1; b[LN(P4[0], P4[1]) | LN(P4[0], P4[3])] = ro + 3; b[LN(P4[1], P4[2]) | LN(P4[2], P4[3])] = ro
            cx, cy = [int(round(v)) for v in pt(u0 + x1 - 5, (z0 + z1) / 2, dy)]; stempel(b, cx - 2, cy - 1, ('.kkk.', 'k...k', '.sss.'), KS)
        return dek

    # --- het rijtuig achteraan: kopse kant met deur en ramen onder een bol dak
    def rijtuig(u0=69.):
        D = 22.; boog_ = lambda z_, u=u0, h=37.4, w=D + 2.6: (u, z_, h - 6.6 * (z_ / w) ** 2); zs = np.linspace(D, -D, 15)
        for x in (12, 30): wiel(u0, x, -30)
        b[V((u0, -26, 12), (u0 + 90, -26, 12), (u0 + 90, -26, 8), (u0, -26, 8))] = k_
        F = lambda z0, z1, y0, y1: V((u0, z0, y0), (u0, z1, y0), (u0, z1, y1), (u0, z0, y1))
        zijk = V((u0, -D, 11), (u0 + 100, -D, 11), (u0 + 100, -D, 32), (u0, -D, 32)); om(zijk, st + 2)
        kop = V((u0, D, 10), *[boog_(z_, h=36) for z_ in zs], (u0, -D, 10)); om(kop, st + 1)
        b[F(D, D - 3, 10, 40) & kop] = st; b[F(-D + 3, -D, 10, 40) & kop] = st; b[F(D, -D, 10, 14.5) & kop] = ro + 2; b[LN((u0, D, 14.8), (u0, -D, 14.8)) & kop] = st + 3
        for z0, z1, y0, y1, deur in ((18, 10.5, 20, 30, 0), (-10.5, -18, 20, 30, 0), (6.6, -6.6, 10.6, 33, 1)):
            q = F(z0, z1, y0, y1) & kop; q |= schuif(q, 1, 0) & kop; b[(BU(q) | q) & kop] = ro + 3; b[q] = ro + 1 if deur else gr + 1
            if deur: g_ = F(3.6, -3.6, 21, 30) & q; b[q & ~schuif(q, 1, 0)] = ro; b[BU(g_) & q] = ro + 3; b[g_] = gr + 1; b[g_ & ~schuif(g_, 0, 1)] = gr + 2; g2 = F(3.4, -3.4, 12, 18) & q; b[BU(g2) & q] = ro + 2
            else: b[q & ~schuif(q, 0, 1)] = gr + 2; b[q & ~schuif(q, 1, 0)] = gr + 2
        # dak: banen in de lengte die de ronding volgen, dwarsnaden, en een dikke voorrand
        A = lambda z0, z1, u=u0 - 4, u2=u0 + 140: V(*[boog_(v, u) for v in np.linspace(z0, z1, 7)], *[boog_(v, u2) for v in np.linspace(z1, z0, 7)]); R = D + 2.6; alles = A(R, -R); om(alles, ro + 1)
        for z0, z1, c in ((R, 13, ro + 1), (13, 1, ro), (1, -12, ro + 1), (-12, -R, ro + 2)): b[A(z0, z1)] = c
        for u in (30, 58, 86, 114): q = lijn([tuple(np.floor(np.array(pt(*boog_(v, u0 + u)))) + .5) for v in np.linspace(R, -R, 12)]) & alles; b[q] = ro + 3
        bv = [boog_(v, u0 - 4) for v in np.linspace(R, -R, 15)]; rnd = V(*bv, *[(u, z_, y - 3.0) for u, z_, y in bv[::-1]]); om(rnd, ro); o = rnd & ~schuif(rnd, 0, -1); b[o] = ro + 2

    rijtuig()
    platte(0, (1, 0), (1, 1), ((-49, 24, 15), (50, 23, 12)))
    # tussen de wagons: twee buffers en een koppelstang met een dikke moer
    for z_ in (16, -16): buffer(-58, z_)
    (x0, y0), (x1, y1) = pt(-56, 0, 15.5), pt(-80, 0, 15.5); d, u = buis([(x0, y0), (x1, y1)], 1.7); m = d < 1; om(m, st + 1); b[m & (u < 0)] = st
    (x0, y0), (x1, y1) = pt(-60.5, 0, 15.5), pt(-69, 0, 15.5); d, u = buis([(x0, y0), (x1, y1)], 2.9); m = (d < 1) & (xx + .5 > x1) & (xx - .5 < x0); om(m, st + 1); b[m & (u < -.2)] = st; b[m & (u > .5)] = st + 2
    platte(-134, (4, 0), (2, 0))

    # --- wat er op de wagon staat, van achter naar voren
    def schaduw(m):
        q = m & np.isin(b, (ro, ro + 1)); b[q] = ro + 2
    voet = lambda x, z_: [int(np.floor(v + .5)) for v in pt(x, z_, 20)]
    (xl, yl), (x2, y2) = voet(-50, 25), voet(51, 26)
    P = [voet(x, 30) for x in (-28, -7, 14)]
    for x, y in P: schaduw(vlak([(x - 1, y + 1), (x + 3, y + 1), (x + 12, y + 7), (x + 8, y + 7)]))
    # kettingen: schakels om en om, doorhangend, met een contour
    def ketting(xa, ya, xb, yb, zak):
        q = boog([(xa, ya), (xa * .7 + xb * .3, ya * .7 + yb * .3 + zak * .85), (xa * .3 + xb * .7, ya * .3 + yb * .7 + zak * .85), (xb, yb)]); m = lijn(q); m |= schuif(m, 0, 1); om(m, st); b[m & ((xx - int(xa)) % 4 > 1)] = st + 2
    for (xa, ya), (xb, yb) in zip(P, P[1:]): ketting(xa + 2, ya - 9, xb - 2, yb - 9, 4)
    ketting(xl + 5, yl - 9, P[0][0] - 2, P[0][1] - 9, 3)
    for x, y in P: stempel(b, x - 3, y - 11, RONG, KS)
    # tandwiel, schuin tegen de achterrand
    cx, cy = P[2][0] + 13.5, 43.5; schaduw(vlak([(cx - 7, 53), (cx + 8, 51), (cx + 17, 56), (cx + 3, 58)])); n = 8
    def tand(ox, oy, g=0.):
        pn = []
        for i in range(n):
            a = i * 2 * np.pi / n + .2
            for da, r in ((-.24, 6.6), (-.17, 9.2), (.17, 9.2), (.24, 6.6)): pn.append((cx + ox + np.cos(a + da) * (r - g) * .92, cy + oy + np.sin(a + da) * (r - g)))
        return vlak(pn)
    v, a = tand(0, 0), tand(1, 0) | tand(2, 0) | tand(3, 0); om(v | a, st + 2); b[a & ~v & (yy > cy)] = st + 3; b[v] = st + 1; b[v & ~schuif(v, 1, 1)] = st; c = lambda r: np.hypot(dx_(cx) / .92, yy - cy) < r
    b[v & c(5.4) & ~c(4.3)] = st + 3; b[c(3.6)] = st + 1; b[c(3.6) & (dx_(cx) * .6 + (yy - cy) * .8 < 0)] = st; b[c(1.9)] = k_
    # lantaarn achteraan
    def lantaarn(x, y, stand):
        stempel(b, x - 6, y - 17, KAP, KS); stempel(b, x - 6, y - 9, ['..k' + r + 'k..' for r in GLAS[stand]], KS); stempel(b, x - 6, y - 2, VOET, KS)
    schaduw(vlak([(x2 - 4, y2), (x2 + 5, y2), (x2 + 9, y2 + 3), (x2, y2 + 3)])); lantaarn(x2, y2, 0)
    lantaarn(xl, yl, 0)

    # --- lucht en landschap
    lucht = (b == L) & (yy < 15); d = ell(122.5, 7, 7.0, 7.0); b[lucht & (np.hypot(dx_(122.5), yy - 7) < 10)] = be + 1; b[lucht & (d < 1)] = ma; b[lucht & (d < 1) & (ell(120.6, 5.2, 7.7, 7.7) >= 1)] = ma + 1
    for x, y, p in ((118, 7, ('.CC.', 'CBBB', '.BB.')), (122, 3, ('.CC.', 'CCBB', 'CBBB', '.BB.'))): stempel(b, x, y, p, dict(B=ma + 1, C=ma + 2), lucht)
    lv = lucht.copy(); wk = (be, be + 1, be + 2)
    for x, y, a, e, so in ((26, 4, 30, 4.0, 0), (67, 7.4, 13, 2.4, 1), (176, 4, 30, 4.2, 1), (250, 2.6, 17, 3.0, 0)): bank(b, x, y, a, e, lv, wk, soort=so)
    # bergen: elke top met een lichte linkerflank, een donkere rechterflank en een geknikte graat; de voet lost op in de nevel
    berg = np.zeros((H, W), bool)
    def top_(x, y, l_, r, k, voet=15.4):
        m = vlak([(x + 1, y), (x, y), (x - l_ * .38, y + (voet - y) * .46), (x - l_ * .55, y + (voet - y) * .52), (x - l_, voet), (x + r, voet), (x + r * .62, y + (voet - y) * .56), (x + r * .40, y + (voet - y) * .46)]) & (yy < 15)
        nonlocal berg; berg |= m; h = (yy - y); graat = x + k * np.where(h < 3, h * .3, np.where(h < 5, .9 + (h - 3) * 1.2, 3.3 - (h - 5) * .5)); b[m] = be; b[m & (dx_(x) >= graat - x)] = be + 1
        sp = m & (np.abs(dx_(x + r * .5) + (yy - voet + 2) * -.8) < .6) & (yy > y + (voet - y) * .55); b[sp] = be + 2
    for q in ((8, 7.6, 17, 14, 1), (50, 9.4, 15, 13, 1), (84, 9.6, 14, 14, -1), (148, 11, 12, 12, 1), (106, 11.6, 11, 12, 1), (204, 5.0, 24, 18, 1), (232, 8.2, 14, 15, -1), (172, 10, 13, 12, 1)): top_(*q)
    # verre heuvelrug met groepjes dennen (schuift langzaam)
    vrij = (b == L); k = np.arange(W) * 2 * np.pi / W; kam = 18.4 + .7 * np.sin(k * 3 + 1) + .3 * np.sin(k * 7); on = 21 + .5 * np.sin(k * 5) + .4 * np.sin(k * 8 + 2)
    band = (yy >= 15) & (yy < 22) & vrij; q = band & (yy >= kam[None]) & (yy < on[None]); b[q] = wd + 1; b[q & ~schuif(q, 0, 1)] = wd
    for x, sr in ((3, 'g'), (12, 'm'), (38, 'k'), (45, 'g'), (55, 'm'), (74, 'm'), (81, 'k'), (105, 'k'), (112, 'g'), (121, 'k'), (147, 'm'), (154, 'g'), (164, 'k'), (186, 'g'), (195, 'm'), (214, 'k'), (221, 'm'), (228, 'g'), (247, 'm')):
        p = DEN[sr]; stempel(b, x, 21 - len(p), p, KB, band)
    # dichterbij: een grasrug met kale bomen, struiken en twee telegraafpalen (schuift sneller)
    nb = (yy >= 22) & (yy < 32) & vrij; rug = 28.7 + .6 * np.sin(k * 2 + 1) + .12 * np.sin(k * 5); ond = rug + 1.8 + .4 * np.sin(k * 6); q = nb & (yy >= rug[None]) & (yy < ond[None]); b[q] = wd + 2; b[q & ~schuif(q, 0, 1)] = wd + 1
    for x, w in ((14, 'g'), (88, 'g'), (146, 'k'), (203, 'k'), (236, 'g')): p = STRUIK[w]; stempel(b, x, int(rug[x + 6]) + 3 - len(p), p, KB, nb)
    for x, w in ((48, 'a'), (72, 'c'), (124, 'b'), (164, 'a'), (217, 'b')): p = BOOM[w]; stempel(b, x, int(rug[x + 6]) + 3 - len(p), p, KB, nb)
    for x in (107, 189): stempel(b, x, int(rug[x + 5]) + 2 - len(PAAL), PAAL, KB, nb)
    s.banden = [(0, 0, 0), (15, -5, 0), (22, -16, 0), (32, 0, 0)]; s.kl = dict(st=st, gr=gr, ma=ma, wk=wk, lv=lucht & ~berg, KS=KS, xl=xl, yl=yl, veld=(yy >= 33), d=d); return s


def spooktrein_2():
    s = _trein(); K = s.kl; st, ma, KS = K['st'], K['ma'], K['KS']; mi = (ma + 2, st + 1, st + 2); D = [s.img.copy()] + [_trein(f).img for f in (1, 2, 3)]; leeg = D[0]; vr = leeg == L
    def mist(vak, rij):                                                                          # mistbanken boven het veld, die met het landschap naar achteren trekken; aan de randen van het vak zijn ze weg
        X, Y, B_, HH = vak; o = []; m = (xx >= X + 1) & (xx < X + B_ - 1) & (yy > Y) & (yy < Y + HH - 1) & vr
        for f in range(8):
            i = leeg.copy()
            for y, ps, a, e, so in rij: t = (f / 8 + ps) % 1; g = np.sin(np.pi * t) ** .6; bank(i, X + a * .6 + t * (B_ - a * 1.2), y, a * g, e * g, m, mi, 0., so)
            o.append(i)
        return o
    V1, V2, V3, V8 = (136, 88, 48, 24), (200, 72, 40, 24), (0, 32, 80, 16), (72, 96, 48, 16)
    F3 = mist(V3, ((41, .25, 17, 4.2, 0), (44, .75, 13, 3.2, 1)))
    basis = leeg.copy()
    def leg(vak, F): X, Y, B_, HH = vak; basis[Y:Y + HH, X:X + B_] = F[0][Y:Y + HH, X:X + B_]
    leg(V3, F3)
    # dwaallichten: een zweeft boven het veld, een draalt bij de koppeling
    def dwaal(x, y, ax, ay):
        o = []
        for f in range(8): i = basis.copy(); w = 2 * np.pi * f / 8; stempel(i, int(round(x + ax * np.sin(w))) - 4, int(round(y + ay * np.sin(2 * w + .6))) - 6, DWAAL[(0, 1, 2, 1)[f % 4]], KS, vr); o.append(i)
        return o
    L1, L2, VL, VM = (0, 48, 24, 24), (88, 40, 24, 24), (112, 48, 16, 24), (104, 0, 40, 16); G1, G2 = dwaal(11, 60, 5, 3), dwaal(99, 52, 5, 3)
    vl = []
    for g in GLAS: i = basis.copy(); stempel(i, K['xl'] - 3, K['yl'] - 9, g, KS); vl.append(i)
    M = []
    for f, (g, x) in enumerate(((0, 105), (1, 106), (2, 107), (2, 111), (2, 115), (2, 119), (1, 125), (0, 131))): i = basis.copy(); p = WOLK[g]; stempel(i, x, 11 - len(p), p, {'1': ma + 2, '2': K['wk'][0], '3': K['wk'][1]}, K['lv']); M.append(i)
    for v, F in ((L1, G1), (L2, G2), (VM, M)): leg(v, F)
    s.img[:] = basis
    s.film(V1, D, 4); s.film(V2, D, 4); s.film(V3, F3, 9); s.film(L1, G1, 11); s.film(L2, G2, 13, fase=30); s.film(VL, vl, 11, (0, 1, 2, 1, 0, 3, 2, 1)); s.film(VM, M, 28); s.film(V8, D, 4)
    return s


SCENES = [spooktrein_2]


def vel():
    from PIL import ImageFont
    from g3_plan import moment
    from finale_poison import gevecht
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); n = 'spooktrein_2'; open_ = lambda n, t: Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB'); b = [open_(n, t) for t in ('dag', 'avond', 'nacht')]
    v = Image.new('RGB', (3 * 728 + 8, 30 + 3 * 342 + 30 + 456), (24, 24, 32)); d = ImageDraw.Draw(v); d.text((8, 5), 'De rijdende spooktrein (spooktrein_2): dag, avond, nacht; drie momenten van de beweging; het gevechtsscherm', (240, 240, 240), ft)
    for k, im in enumerate(b + [moment(n, F) for F in (20, 45, 110)] + [gevecht(b[0], 'gyarados', 'snorlax'), gevecht(b[0], 'togepi', 'umbreon'), gevecht(b[2], 'gyarados', 'umbreon')]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, 30 + k // 3 * 342))
    y = 30 + 3 * 342; d.text((8, y + 4), 'Links oud (spooktrein), rechts nieuw (spooktrein_2), 4x', (240, 240, 240), ft)
    for k, im in enumerate((open_('spooktrein', 'dag'), b[0])): v.paste(im.resize((960, 448), 0), (8 + k * 968, y + 30))
    v.save(f'{HIER}/vel_g4_trein.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g4_trein', *sys.argv[1:]]; bouw.main(); vel()
