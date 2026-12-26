"""Gevechtsintro van BLEB FLORP: rekent de goedgekeurde schetsen (docs/concept/intros/bleb_florp/schets/schets.py) om naar tabellen
voor de GBA (src/data/bleb_intro.h). Per beeld: de stralen van de ringen, de stand, de draaiing en welke omtrek (bol, kubus, cilinder,
piramide of een tussenvorm). Verschuift de BLEH in de muziek: pas BLEH/SNARE/RIFF hieronder aan en draai dit opnieuw.
python3 tools/grounded/bleb_intro.py            maakt graphics/battle_transitions/bleb_*.bin en src/data/bleb_intro_tijden.h
python3 tools/grounded/bleb_intro.py --controle <map>   tekent beelden zoals de GBA dat doet, naast de schets"""
import sys, os, numpy as np
from PIL import Image
FPS = 59.7275
KICK = [i * 60 / 172 for i in range(8)]
ACC = [2.79, 3.31, 3.84, 4.36, 4.88, 5.41]
SLOT, STIL, BLEH, SNARE, RIFF = 5.58, 6.70, 7.08, [7.41, 7.50, 7.59], 7.67
WISSEL = [KICK[-1]] + ACC
CIL = 'cilinder'
VORM = [0, 4, CIL, 3, 0, 4, CIL, 3]
N, S = 15, 18.2
MAXR = 18
uit = lambda p: 1 - (1 - np.clip(p, 0, 1)) ** 3
glad = lambda p: (lambda q: q * q * (3 - 2 * q))(np.clip(p, 0, 1))

# ---- omtrekken: gauge(a) = d/r in de richting a (zie straal() in schets.py) ----
_a = np.linspace(0, np.pi / 2, 721); _k = np.linspace(.01, 2, 4000)
def _can(a, w=.68, h=.86, b=.24):
    x, y = _k * np.cos(a), _k * np.sin(a)
    return _k[(x <= w) & (y <= h + b * np.sqrt(np.clip(1 - (x / w) ** 2, 0, 1)))].max()
CAN = np.array([_can(a) for a in _a])
def gauge(a, vorm, mix):
    if vorm == CIL: return 1 - mix + mix / np.interp(np.arctan2(abs(np.sin(a)), abs(np.cos(a))), _a, CAN)
    if not vorm or mix <= 0: return np.ones_like(a)
    st = 2 * np.pi / vorm
    return 1 - mix + mix * np.cos((a % st) - st / 2) / np.cos(st / 2) * 1.25
HOEK = np.radians(np.arange(48) * 7.5)
_c = np.arctan2(.86, .68)                      # de hoek van de cilinder precies raken
for _h in (_c, np.pi - _c, np.pi + _c, 2 * np.pi - _c): HOEK[np.abs(HOEK - _h).argmin()] = _h
mixvan = lambda v: 1 if v == CIL else .8

krommen, sleutels = [], {}
def kromme(g):
    """index van de omtrek in de tabel; 0 = zuivere cirkel"""
    if np.allclose(g, 1): return 0
    p = np.round(np.stack([np.cos(HOEK), np.sin(HOEK)], 1) / g[:, None] * 1024).astype('<i2')
    if p.tobytes() not in sleutels: sleutels[p.tobytes()] = len(krommen) + 1; krommen.append(p)
    return sleutels[p.tobytes()]

def rij(kleuren, gaugef, hoek, twist, A, cy, venster, wissel=False):
    """kleuren: [(straal, kleur)] van binnen naar buiten + (None, kleur van de achtergrond); 1 = neuskleur, 0 = hoofdkleur"""
    ring = [(r, k) for r, k in kleuren[:-1] if r >= 1]
    achter = kleuren[-1][1]
    b = []                                     # grenzen waar de kleur wisselt
    for i, (r, k) in enumerate(ring):
        nxt = ring[i + 1][1] if i + 1 < len(ring) else achter
        if venster and i + 1 == len(ring): nxt = 1 - k      # daarbuiten staat de kaart
        if nxt != k: b.append(r)
    binnen = ring[0][1] if ring else achter
    hoekpt = np.array([(-120, -80), (120, -80), (120, 80), (-120, 80)], float)
    for j, r in enumerate(b):                  # alles buiten de eerste ring die het hele beeld vult, telt niet
        f = hoek + (j + 1) * twist
        q = hoekpt - (A * np.cos(f), A * np.sin(f) + cy)
        a = np.arctan2(q[:, 1], q[:, 0]) - f if A == 0 else np.zeros(4)
        if not venster and (np.hypot(*q.T) * gaugef(a) < r).all(): b = b[:j]; break
    assert len(b) <= MAXR, len(b)
    g = gaugef(HOEK)
    return dict(n=len(b), binnen=binnen, vlag=int(venster) | int(wissel) << 1, k=kromme(g), hoek=hoek, twist=twist, A=A, cy=cy, r=b, g=gaugef)

def schets1(t):
    q = S * (t / KICK[1] + 1); dij = .8 + .2 * min(t / KICK[-1], 1); front = q * dij
    p = np.clip((t - SLOT) / (STIL - SLOT), 0, 1); krimp = (1 - p) ** 1.3
    zwel = 1 + .16 * sum(np.exp(-(t - a) / .16) * (1 - np.exp(-(t - a) / .02)) for a in ACC + [SLOT] if t >= a)
    A = 15 * (1 - np.exp(-max(t - KICK[-1], 0) / .7)) * krimp
    kl = [(min(S * n * dij * zwel, front) * krimp, n % 2) for n in range(1, N + 1) if front >= S * dij * (n - 1)]
    return rij(kl + [(None, 0)], lambda a: np.ones_like(a), np.pi * t / (KICK[1] * 1.5), .55, A, 0, front <= 170)

def schets2(t):
    th = sum(np.pi * uit((t - a) / .5) for a in WISSEL)
    wissel = any(0 <= t - a < .034 for a in WISSEL)
    if t >= SLOT:                              # Klunps piramide draait rechtop en sluit zich tot de omtrek van zijn hoofd
        q = np.clip((t - SLOT) / .95, 0, 1); g = glad(q)
        front = 88 + 300 * (1 - g) ** 1.5
        def kleur(d):
            if d > front: return 1
            if d > front - 9: return 0
            return int(np.ceil(d / (S * (1 - .15 * g)) + 5 * max(t - SLOT, 0) * g)) % 2
        fijn = np.arange(.05, front + 1, .05); c = [kleur(d) for d in fijn]
        kl = [(fijn[i], c[i]) for i in range(len(c) - 1) if c[i] != c[i + 1]]
        i = len(kl) - 2                        # een streep dunner dan een pixel wordt een stippellijn: weglaten
        while i > 0:
            if kl[i][0] - kl[i - 1][0] < 3.4: del kl[i - 1:i + 1]; i -= 1
            i -= 1
        return rij(kl + [(None, 1)], lambda a: gauge(a, 3, .8 + .2 * g), th + 7 * np.pi / 6 * uit(q), .09 * (1 - glad((t - SLOT) / .25)), 0, 18 * g, False)
    kl = []
    for n in range(1, N + 1):
        if n <= 8:
            if t < KICK[n - 1]: continue
            R = S * (n - 1) + S * uit((t - KICK[n - 1] + .05) / .16)
        elif t < KICK[-1]: continue
        else: R = min(S * n, S * 7 + (t - KICK[-1]) / .12 * S * 8)
        if kl and R <= kl[-1][0]: continue
        kl.append((R, n % 2))
    k = sum(t >= a for a in WISSEL); ex = sum(uit((t - a) / .15) for a in WISSEL) / 7
    oud, nu = VORM[max(k - 1, 0)], VORM[k]
    m = uit((t - WISSEL[k - 1]) / .12) if k else 1
    gf = lambda a: gauge(a, oud, mixvan(oud)) * (1 - m) + gauge(a, nu, mixvan(nu)) * m
    return rij(kl + [(None, 0)], gf, th, .09 * ex, 0, 0, t < KICK[-1] + .12, wissel)

REC = np.dtype([('n', 'u1'), ('binnen', 'u1'), ('vlag', 'u1'), ('k', 'u1'), ('hoek', '<i2'), ('twist', '<i2'), ('A', '<i2'), ('cy', '<i2'), ('r', '<u2', (MAXR,))])
def pak(f):
    z = np.zeros((), REC); z['n'], z['binnen'], z['vlag'], z['k'] = f['n'], f['binnen'], f['vlag'], f['k']
    z['hoek'] = round(f['hoek'] / 2 / np.pi * 2048) % 2048; z['twist'] = round(f['twist'] / 2 / np.pi * 2048 * 16)
    z['A'], z['cy'] = round(f['A'] * 16), round(f['cy'] * 16); z['r'][:f['n']] = np.round(np.array(f['r']) * 16)
    return z
def tabel(fn, eind): return np.array([pak(fn(i / FPS)) for i in range(int(np.ceil(eind * FPS)) + 1)], REC)

FL = [('slunk', (248, 152, 176), (64, 112, 184)), ('floyl', (40, 40, 40), (240, 240, 240)),
      ('ooump', (248, 216, 80), (208, 40, 48)), ('klunp', (248, 248, 248), (24, 24, 24))]
rgb = lambda c: int(c[0]) >> 3 | (int(c[1]) >> 3) << 5 | (int(c[2]) >> 3) << 10
def dun_uit(p):
    """punten die (bij de grootste ring) minder dan een halve pixel uitmaken weglaten"""
    p = [tuple(map(int, q)) for q in p]
    def fout(a, m, c):
        a, m, c = map(np.array, (a, m, c)); v = c - a
        return abs(v[0] * (m - a)[1] - v[1] * (m - a)[0]) / max(np.hypot(*v), 1)
    weg = [[] for _ in p]                      # per punt: wat er tussen dit punt en het volgende is weggelaten
    while len(p) > 8:
        n = len(p); f = [max(fout(p[i - 1], q, p[(i + 1) % n]) for q in [p[i]] + weg[i - 1] + weg[i]) for i in range(n)]
        i = int(np.argmin(f))
        if f[i] > 1.4: break
        weg[i - 1] = weg[i - 1] + [p[i]] + weg[i]; del p[i], weg[i]
    return np.array(p, '<i2')
def genest(a):
    from bleb_intro_controle import teken
    z, kr = a
    return not z['vlag'] & 1 and (teken(z, kr) == teken(z, kr, True)).all()
if __name__ == '__main__':
    from multiprocessing import Pool
    t1, t2 = tabel(schets1, STIL), tabel(schets2, BLEH)
    krommen = [dun_uit(k) for k in krommen]; print('punten per kromme', min(map(len, krommen)), max(map(len, krommen)))
    with Pool(4) as pool:                      # vlag 4: de randen mogen los in de bits (scheelt de GBA een derde van het werk)
        for t in (t1, t2):
            g = np.array(pool.map(genest, [(z, krommen) for z in t], 16)); t['vlag'] |= (g * 4).astype('u1'); print('genest', g.sum(), 'van', len(g))
    if '--controle' in sys.argv:
        from bleb_intro_controle import controle
        controle(sys.argv[-1], t1, t2, krommen); sys.exit()
    D = 'graphics/battle_transitions/bleb_'
    t1.tofile(D + 'ringen.bin'); t2.tofile(D + 'vormen.bin'); np.array([len(k) for k in krommen], 'u1').tofile(D + 'punten.bin')
    np.array([np.pad(k, ((0, 48 - len(k)), (0, 0))) for k in krommen], '<i2').tofile(D + 'krommen.bin')
    np.round(np.sin(np.arange(2048 + 512) * np.pi / 1024) * 16384).astype('<i2').tofile(D + 'sinus.bin')
    np.array([0] + [65536 // d for d in range(1, 1024)], '<u4').tofile(D + 'deel.bin')
    tegels, pal, info = [], [], []
    for naam, hoofd, neus in FL:
        im = Image.open(f'docs/concept/intros/bleb_florp/hoofden/r3/{naam}_64.png'); a = np.array(im); x0, y0, x1, y1 = im.getbbox()
        kl = sorted({tuple(p[:3]) for p in a.reshape(-1, 4) if p[3]}); assert len(kl) <= 14
        ix = np.zeros((64, 64), 'u1')
        for i, c in enumerate(kl): ix[(a[..., :3] == c).all(-1) & (a[..., 3] > 0)] = i + 1
        tegels.append(ix.reshape(8, 8, 8, 8).transpose(0, 2, 1, 3).reshape(-1, 64))
        pal.append([rgb(neus)] + [rgb(c) for c in kl] + [0] * (15 - len(kl)))
        info.append((naam, rgb(hoofd), rgb(neus), x0 + x1, y0 + y1))
        np.concatenate([np.zeros((1, 64), 'u1'), tegels[-1]]).tofile(D + f'hoofd_{naam}.bin')
    np.array(pal, '<u2').tofile(D + 'hoofd_pal.bin')
    b = lambda s: int(np.ceil(s * FPS))
    with open('src/data/bleb_intro_tijden.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/bleb_intro.py, niet met de hand wijzigen. Tijden in beelden na het begin van de muziek.\n')
        f.write(f'#define BF_VOL1   {next(i for i in range(len(t1)) if not t1[i]["vlag"] & 1)}   // vanaf hier vullen de ringen het hele beeld\n#define BF_VOL2   {next(i for i in range(len(t2)) if not t2[i]["vlag"] & 1)}\n')
        f.write(f'#define BF_LEEG   {b(STIL)}   // de ringen zijn weg (niet bij Klunp)\n#define BF_BLEH   {b(BLEH)}\n#define BF_EIND   {b(RIFF)}\n')
        f.write('static const u16 sBleb_Snares[] = {%s};\n' % ', '.join(str(b(s)) for s in SNARE))
        f.write('static const struct BlebFlorp sBleb_Florps[] =\n{\n' + ''.join(f'    {{sBleb_Hoofd_{n.capitalize()}, 0x{h:04X}, 0x{k:04X}, {{{x}, {y}}}}},\n' for n, h, k, x, y in info) + '};\n')
    print('beelden', len(t1), len(t2), 'krommen', len(krommen), 'bytes', t1.nbytes + t2.nbytes + len(krommen) * 192, 'ringen max', t1['n'].max(), t2['n'].max())
