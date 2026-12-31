#!/usr/bin/env python3
"""Cutscene nachtrit voor de ROM: zet de lagen van docs/concept/sprites/extra_sprites/nachtrit/nachtrit.py om naar tegels, kaarten, paletten en sprites.
Schrijft graphics/nachtrit/*.bin en src/data/fu_nachtrit.h; de code staat in src/fu_nachtrit.c. Gebruik: python3 tools/grounded/nachtrit.py"""
import os, sys, random
import numpy as np
from PIL import Image
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
sys.path.insert(0, REPO + '/docs/concept/sprites/extra_sprites/nachtrit'); sys.dont_write_bytecode = True
import nachtrit as F
UIT = REPO + '/graphics/nachtrit/'; os.makedirs(UIT, exist_ok=True); H_ = []
W, H = 240, 160
c15 = lambda c: int(c[0]) >> 3 | (int(c[1]) >> 3) << 5 | (int(c[2]) >> 3) << 10
def nummers(a):
    """RGBA -> kleurnummers van 15 bits, -1 = doorzichtig"""
    b = a.astype(int); q = (b[..., 0] >> 3) | (b[..., 1] >> 3) << 5 | (b[..., 2] >> 3) << 10; q[b[..., 3] == 0] = -1; return q
def pak(sets, start=(), maxn=15):
    """verdeelt kleurverzamelingen over zo weinig mogelijk paletten"""
    P = [set(s) for s in start]; keus = {}
    for s in sorted(set(map(frozenset, sets)), key=lambda s: (-len(s), sorted(s))):
        assert len(s) <= maxn, len(s); best = min((i for i in range(len(P)) if len(P[i] | s) <= maxn), key=lambda i: len(P[i] | s) - len(P[i]), default=None)
        if best is None: P.append(set()); best = len(P) - 1
        P[best] |= s; keus[s] = best
    return P, keus
def vier(t): t = t.reshape(-1); return (t[::2] | t[1::2] << 4).astype('uint8').tobytes()
class Tegels:
    def __init__(s): s.lijst = [bytes(32)]; s.wijs = {bytes(32): (0, 0)}
    def nr(s, t):
        k = vier(t)
        if k not in s.wijs:
            n = len(s.lijst); s.lijst.append(k)
            for f, q in ((3, t[::-1, ::-1]), (2, t[::-1]), (1, t[:, ::-1]), (0, t)): s.wijs[vier(q)] = (n, f)
        return s.wijs[k]
def blokken(q): h, w = q.shape; return [[q[y:y + 8, x:x + 8] for x in range(0, w, 8)] for y in range(0, h, 8)]
def bouw(lagen, tg, basis, eerste=0):
    """lagen: {naam: nummers van 512x256 of 256x256}; geeft kaarten (GBA-volgorde) en paletten"""
    S = [frozenset(np.unique(b).tolist()) - {-1} for q in lagen.values() for r in blokken(q) for b in r]; P, keus = pak([s for s in S if s])
    pal = [sorted(p) for p in P]; uit = {}
    for n, q in lagen.items():
        h, w = q.shape; m = np.zeros((h // 8, w // 8), 'uint16')
        for y, r in enumerate(blokken(q)):
            for x, b in enumerate(r):
                s = frozenset(np.unique(b).tolist()) - {-1}
                if not s: continue
                p = keus[s]; ix = {c: i + 1 for i, c in enumerate(pal[p])}; ix[-1] = 0
                k, f = tg.nr(np.vectorize(ix.get)(b).astype('uint8')); k -= basis[n]; assert 0 <= k < 1024, (n, k); m[y, x] = k | f << 10 | (p + eerste) << 12
        uit[n] = b''.join(m[:, x:x + 32].tobytes() for x in range(0, w // 8, 32))
    return uit, pal
def schrijf(n, b): b += bytes(-len(b) % 4); open(UIT + n + '.bin', 'wb').write(b); print(n, len(b))
def c_pal(n, P): H_.append(f'static const u16 {n}[][16] =\n{{\n' + ''.join('    {0, ' + ', '.join('0x%04X' % c for c in p) + '},\n' for p in P) + '};\n')
def leeg(w, h=256): return np.full((h, w), -1)
def zet(q, a, x=0, y=0, rij=None): n = nummers(a); m = n >= 0; q[y:y + a.shape[0], x:x + a.shape[1]][m] = n[m]
def samen(q, maxp):
    """voegt de tinten die het minst schelen samen tot alles in maxp paletten past"""
    d = lambda c: np.array([(c >> k & 31) for k in (0, 5, 10, 15, 20, 25)]); kl = sorted(set(np.unique(q).tolist()) - {-1}); van = {c: c for c in kl}; tel = {c: int((q == c).sum()) for c in kl}
    T = {frozenset(np.unique(b).tolist()) - {-1} for r in blokken(q) for b in r}; n = 0; paren = sorted((int(((d(a) - d(b)) ** 2).sum()), a, b) for i, a in enumerate(kl) for b in kl[i + 1:])
    wortel = lambda c: c if van[c] == c else wortel(van[c]); st = 0
    while True:
        S = {frozenset(wortel(c) for c in s) for s in T}
        if max(map(len, S)) <= 15 and len(pak([s for s in S if s])[0]) <= maxp: break
        k, a, b = paren[n]; n += 1; a, b = wortel(a), wortel(b)
        if a != b:
            if tel[a] < tel[b]: a, b = b, a
            van[b] = a; tel[a] += tel[b]; st = k
    print('samengevoegd tot verschil', st, len({wortel(c) for c in kl}), 'van', len(kl), 'tinten'); return np.vectorize(lambda c: -1 if c < 0 else wortel(c))(q)
# ================================================================ het perron
def perron():
    k = np.array(Image.open(REPO + '/docs/concept/kaarten/station/perron.png').convert('RGB').resize((600, 320), 0))[F.PY:F.PY + 168, F.PX:F.PX + 256].astype(float)
    sx, sy = 220 - F.PX, 175 - F.PY
    for y in range(sy + 28, sy + 33): b = 6 - abs(y - sy - 30) * 2; k[y, sx + 8 - b:sx + 8 + b] *= .62
    yy, xx = np.mgrid[:168, :256]; e = np.hypot(xx - (211 - F.PX), (yy - (218 - F.PY)) * 1.55); z = ((e < 78) * .34 + (e < 56) * .33 + (e < 34) * .33)[..., None]
    nacht, warm = np.array((.30, .27, .50)), np.array((1, .88, .66)); aan = k * (nacht * (1 - z) + warm * z); uit = k * nacht
    kop = (xx + F.PX >= 207) & (xx + F.PX <= 216) & (yy + F.PY >= 194) & (yy + F.PY <= 203) & (k[..., 0] > 220) & (k[..., 2] < 150); aan[kop] = k[kop]; uit[kop] = k[kop] * .35
    al = np.full((168, 256, 1), 255.); f = lambda q: nummers(np.concatenate([np.clip(q, 0, 255), al], 2)); q = leeg(256); q[:168] = f(aan) | f(uit) << 15
    gl = leeg(512); G = [(2, 6, 4), (4, 10, 6), (6, 14, 8), (10, 24, 14)]; G = [r | g << 5 | b << 10 for r, g, b in G]; yy, xx = np.mgrid[:168, :256]; d = np.abs(yy + F.PY - 163.); s = np.zeros((168, 256), int)
    for start, hoog in ((52, 42), (70, 29), (92, 17)): s += (d < hoog) & (xx > start + (1 - np.sqrt(np.clip(1 - (d / hoog) ** 2, 0, 1))) * 70)
    for i in (1, 2, 3): gl[:168, :256][s == i] = G[i - 1]
    for y in (155, 156, 170, 171): gl[y - F.PY, :256] = G[3] if y in (155, 170) else G[1]
    q = samen(q, 15); tg = Tegels(); m, P = bouw({'perron': q}, tg, {'perron': 0}); assert len(P) <= 15, len(P); m2, P2 = bouw({'gloed': gl}, tg, {'gloed': 0}, 15); assert len(P2) == 1
    print('perron', len(tg.lijst), 'tegels', len(P), 'paletten'); schrijf('perron_tegels', b''.join(tg.lijst)); schrijf('perron_kaart', m['perron'] + m2['gloed'])
    c_pal('sPerron_On', [[c & 32767 for c in p] for p in P]); c_pal('sPerron_Off', [[c >> 15 for c in p] for p in P]); c_pal('sPerron_Glow', P2)
    H_.append(f'#define PERRON_PALS {len(P)}\n#define PLAYER_X {sx}\n#define PLAYER_Y {sy}\n')
# ================================================================ het landschap
def landschap():
    b3 = leeg(512); l = F.lucht().copy(); l[42:50, :, :3] = l[43, 0, :3]
    for y in range(38, 90): l[y, :, :3][np.array([tuple(c) in ((150, 140, 190), (200, 196, 226), (108, 96, 150)) for c in l[y, :, :3]])] = l[y, 0, :3]     # geen sterren op de rijen die meeschuiven
    r = np.concatenate([l, l[:, :16]], 1); r[:, 240:] = r[:, 239:240]; zet(b3, r); zet(b3, r, 256); zet(b3, F.maan(), 160, 8); zet(b3, F.maan(), 416, 8)
    berg = F.bergen(512, 92, [(40, 56, 60), (130, 64, 50), (225, 50, 72), (330, 62, 54), (420, 54, 66), (490, 66, 40)], [F.rgb(116, 98, 146), F.rgb(94, 78, 126), F.rgb(78, 64, 110), F.rgb(66, 54, 98)], 2); assert not berg[:42, :, 3].any()
    zet(b3, berg); zet(b3, F.LAGEN['berg2']); v = F.veld(256); s0, s1 = F.LAGEN['spoor0'], F.LAGEN['spoor1']
    for x in (0, 256): zet(b3, v, x); zet(b3, s0, x); b3[164:200, x:x + 256] = nummers(s1[124:160])
    b2 = leeg(512); zet(b2, F.LAGEN['wolken']); zet(b2, F.sparren(512)); b1 = leeg(512); zet(b1, F.LAGEN['dichtbij'])
    g = F.voorgrond(512); b0 = leeg(512); zet(b0, g); ro = F.LAGEN['rots']; b0r = leeg(512); b0r[147:160] = nummers(g[147:160]); zet(b0r, ro[:, -272:])
    donker = nummers(ro[:1, :1])[0, 0]; b0r[:160, :100][b0r[:160, :100] < 0] = donker
    s = leeg(512); r = random.Random(77); D = [2 | 4 << 5 | 4 << 10, 3 | 6 << 5 | 6 << 10, 1 | 3 << 5 | 3 << 10]                                    # de tunnel: natte plekken op de wand en de rails
    for i in range(30):
        y = r.choice([r.randint(4, 34), r.randint(40, 120)]); a = r.randrange(512); s[y, (a + np.arange(r.randint(24, 70))) % 512] = r.choice(D)
    s[126] = 5 | 10 << 5 | 8 << 10; s[133] = 11 | 21 << 5 | 13 << 10; s[134] = 6 | 13 << 5 | 9 << 10
    tg = Tegels(); m, P = _land(tg, b3, b1, b2, b0, b0r)
    n = len(tg.lijst); print('land', n, 'tegels', len(P), 'paletten'); assert n <= 1536 and len(P) <= 15
    ms, Ps = _tunnel(s); schrijf('land_tegels', b''.join(tg.lijst)); schrijf('land_kaart', m['b0'] + m['b1'] + m['b2'] + m['b3']); schrijf('rots_kaart', m['b0r']); schrijf('tunnel_tegels', ms[0]); schrijf('tunnel_kaart', ms[1])
    c_pal('sLand_Pal', P); c_pal('sTunnel_Pal', Ps); H_.append(f'#define LAND_PALS {len(P)}\n#define ROCK_DARK 0x{int.from_bytes(m["b0r"][:2], "little"):04X}\n')
def _land(tg, b3, b1, b2, b0, b0r):
    """tegels 0-1023 voor BG3 en BG1; BG2 en BG0 wijzen vanaf tegel 512, met een eigen lege tegel"""
    lagen = {'b3': b3, 'b1': b1, 'b2': b2, 'b0': b0, 'b0r': b0r}; S = [frozenset(np.unique(b).tolist()) - {-1} for q in lagen.values() for r in blokken(q) for b in r]; P, keus = pak([s for s in S if s]); pal = [sorted(p) for p in P]; uit = {}
    for groep, basis in ((('b3', 'b1'), 0), (('b2', 'b0', 'b0r'), 512)):
        if basis:
            print('eerste helft', len(tg.lijst)); assert len(tg.lijst) <= 1024
            while len(tg.lijst) <= 512: tg.lijst.append(bytes(32))
            leeg_ = len(tg.lijst); tg.lijst.append(bytes(32)); tg.wijs = {k: v for k, v in tg.wijs.items() if v[0] >= 512}; tg.wijs[bytes(32)] = (leeg_, 0)
        for n in groep:
            q = lagen[n]; m = np.zeros((32, 64), 'uint16')
            for y, r in enumerate(blokken(q)):
                for x, b in enumerate(r):
                    s = frozenset(np.unique(b).tolist()) - {-1}
                    if not s: m[y, x] = tg.wijs[bytes(32)][0] - basis; continue
                    p = keus[s]; ix = {c: i + 1 for i, c in enumerate(pal[p])}; ix[-1] = 0; k, f = tg.nr(np.vectorize(ix.get)(b).astype('uint8')); m[y, x] = k - basis | f << 10 | p << 12; assert 0 <= k - basis < 1024
            uit[n] = m[:, :32].tobytes() + m[:, 32:].tobytes()
    return uit, pal
def _tunnel(s): tg = Tegels(); m, P = bouw({'s': s}, tg, {'s': 0}, 15); assert len(P) == 1; print('tunnel', len(tg.lijst)); return (b''.join(tg.lijst), m['s']), P
# ================================================================ de trein als sprites
VORM = {(8, 8): (0, 0), (2, 2): (0, 1), (4, 4): (0, 2), (1, 1): (0, 0), (8, 4): (1, 3), (4, 2): (1, 2), (4, 1): (1, 1), (2, 1): (1, 0), (4, 8): (2, 3), (2, 4): (2, 2), (1, 4): (2, 1), (1, 2): (2, 0)}; VORM[(8, 8)] = (0, 3)
def verdeel(u, x, y, w, h):
    """dekt de volle tegels met zo weinig mogelijk ruimte; een sprite extra kost evenveel als drie tegels"""
    if not u[y:y + h, x:x + w].any(): return 0, []
    beste = (w * h + 3, [(x, y, w, h)]) if (w, h) in VORM else (9999, [])
    for (a, b) in ((w // 2, h), (w, h // 2)):
        if a and b and (a, b) != (w, h):
            d = [verdeel(u, x, y, a, b), verdeel(u, x + w - a, y + h - b, a, b)]; k = d[0][0] + d[1][0]
            if k < beste[0]: beste = (k, d[0][1] + d[1][1])
    return beste
def sprites(naam, beelden, kop=None):
    """beelden: lijst (RGBA, masker groen). Elke kleur onthoudt of hij licht geeft en of hij bij oog en grijns hoort"""
    Q = []
    for a, g in beelden:
        q = nummers(a); q[(q >= 0) & g] |= 1 << 15
        if kop is not None: q[(q >= 0) & g & kop(a)] |= 1 << 16
        h, w = q.shape; r = np.full(((h + 63) // 64 * 64 + 64, (w + 63) // 64 * 64 + 64), -1); r[:h, :w] = q; Q.append(r)
    beste = None
    for oy in range(0, 8, 2):
        for ox in range(0, 8, 2):
            R = [np.roll(q, (oy, ox), (0, 1)) for q in Q]; u = np.zeros((R[0].shape[0] // 8, R[0].shape[1] // 8), bool)
            for r in R: u |= (r.reshape(u.shape[0], 8, u.shape[1], 8) >= 0).any((1, 3))
            k, L = 0, []
            for y in range(0, u.shape[0], 8):
                for x in range(0, u.shape[1], 8): a, b = verdeel(u, x, y, 8, 8); k += a; L += b
            if beste is None or k < beste[0]: beste = (k, L, R, ox, oy)
    k, L, R, ox, oy = beste; kl = [frozenset(np.unique(np.concatenate([r[y * 8:(y + h) * 8, x * 8:(x + w) * 8].ravel() for r in R])).tolist()) - {-1} for x, y, w, h in L]
    print(naam, len(L), 'sprites', max(map(len, kl)), 'kleuren'); return L, R, ox, oy, kl
def trein():
    yx = np.mgrid[:F.HX[0][0].shape[0], :F.HX[0][0].shape[1]]; kop = lambda a: (yx[1] < 47) & (yx[1] > 10) & (yx[0] > 57) & (yx[0] < 96) & (a[..., 1] > 200)
    D = {'Hex': sprites('Hex', F.HX, kop), 'Wag': sprites('Wag', F.WG)}; rgb = lambda c: np.array((c & 31, c >> 5 & 31, c >> 10 & 31))
    for n, (L, R, ox, oy, kl) in D.items():
        for i, (x, y, w, h) in enumerate(L):                                         # per stuk: wat boven de 15 tinten komt, gaat op in de tint die er het dichtst bij ligt
            V_ = [r[y * 8:(y + h) * 8, x * 8:(x + w) * 8] for r in R]
            while len(kl[i]) > 15:
                k = sorted(kl[i]); tel = {c: sum(int((v == c).sum()) for v in V_) for c in k}
                e, a, b = min((int(((rgb(p) - rgb(q)) ** 2).sum()), p, q) for j, p in enumerate(k) for q in k[j + 1:] if p >> 15 == q >> 15); a, b = (a, b) if tel[a] >= tel[b] else (b, a); print(n, i, 'verschil', e)
                for v in V_: v[v == b] = a
                kl[i] = kl[i] - {b}
    P, keus = pak([s for d in D.values() for s in d[4]]); pal = [sorted(p) for p in P]; print('trein', len(P), 'paletten')
    for n, (L, R, ox, oy, kl) in D.items():
        uit = b''; t = 0; delen = []
        for (x, y, w, h), s in zip(L, kl): v, m = VORM[(w, h)]; delen.append(f'    {{{x * 8 - ox}, {y * 8 - oy}, {t}, {keus[s]}, {v}, {m}}},\n'); t += w * h
        for r in R:
            for (x, y, w, h), s in zip(L, kl):
                ix = {c: i + 1 for i, c in enumerate(pal[keus[s]])}; ix[-1] = 0; q = np.vectorize(ix.get)(r[y * 8:(y + h) * 8, x * 8:(x + w) * 8]).astype('uint8'); uit += b''.join(vier(b) for rij in blokken(q) for b in rij)
        schrijf(n.lower(), uit); H_.append(f'#define {n.upper()}_TILES {t}\nstatic const struct NightPiece s{n}_Pieces[] =\n{{\n' + ''.join(delen) + '};\n')
    c_pal('sTrain_Pal', [[c & 32767 for c in p] for p in pal]); H_.append(f'#define TRAIN_PALS {len(P)}\n')
    for n, bit in (('sTrain_Glows', 15), ('sTrain_Face', 16)): H_.append(f'static const u16 {n}[] = {{' + ', '.join('0x%04X' % sum(1 << i + 1 for i, c in enumerate(p) if c >> bit & 1) for p in pal) + '};\n')
def licht():
    """gloed onder de trein (kap links, midden, kap rechts), licht dat over de rails vooruit loopt, vonken"""
    yy, xx = np.mgrid[:32, :64]; y = yy + 124; kr = np.round((np.maximum(0, y - 136) / 18.) ** 2 * 34 + np.maximum(0, 130 - y) * 2).astype(int); n = np.zeros((32, 64), int)
    for d in (0, 9, 20): n += (xx > kr + d) & (y < 154)
    kap = np.where(n > 0, n + (y >= 142) * 3, 0); mid = np.where(y < 154, 3 + (y >= 142) * 3, 0); G = [(0, 2, 1), (0, 3, 2), (1, 5, 3), (0, 1, 1), (0, 2, 1), (0, 3, 2)]
    rail = np.zeros((16, 32), int); rail[2] = 7; rail[9] = 8; rail[10] = 7; punt = rail.copy(); punt[2, :14] = 0; punt[10, :6] = 0
    v = np.zeros((8, 48), int)
    for i in range(3): v[3:5, i * 16 + 3:i * 16 + 5] = 9 + i; v[3, i * 16 + 11] = 9 + i
    uit = b''.join(vier(b.astype('uint8')) for q in (kap, mid, rail, punt, v) for r in blokken(q) for b in r); schrijf('licht', uit)
    K = [r | g << 5 | b << 10 for r, g, b in G] + [c15(c) for c in ((110, 200, 140), (178, 246, 190), (178, 246, 178), (114, 215, 121), (70, 126, 95))]; c_pal('sLight_Pal', [K])
    L = []
    for i in range(34):
        r = random.Random(i * 7 + 1); T = r.uniform(.5, 1.1) * 60; f0 = r.random(); loc = i < 22; x = (r.uniform(150, 225) if i % 3 else r.uniform(60, 90)) if loc else 216 + 116 * (i % 3) + r.uniform(40, 110); y = (r.uniform(58, 120) if i % 3 else 26) if loc else r.uniform(118, 130)
        L.append(f'    {{{int(x)}, {int(y)}, {int(f0 * 256)}, {int(256 * 16 / T)}, {int(r.uniform(70, 170))}, {int(r.uniform(4, 34))}}},\n')
    H_.append('static const struct NightSpark sSparks[] =\n{\n' + ''.join(L) + '};\n')
perron(); landschap(); trein(); licht()
open(REPO + '/src/data/fu_nachtrit.h', 'w').write('// Gemaakt door tools/grounded/nachtrit.py, niet met de hand wijzigen\n\n' + '\n'.join(H_)); print(sum(os.path.getsize(UIT + f) for f in os.listdir(UIT)), 'bytes')
