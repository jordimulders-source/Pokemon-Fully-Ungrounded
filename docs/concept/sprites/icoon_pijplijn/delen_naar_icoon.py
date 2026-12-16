"""Route 2++ (test 2++, ROUTES_TESTEN.md): de front per onderdeel verkleinen, met de drie punten waarop test B faalde
als vaste regels voor alle soorten (ICOON_WERKWIJZE §1, C1/C4/C6). Niets tekenen: elke pixel komt uit de front.
 1. kleur: de hele front in één keer met kleur.py (palet per soort met de hand op de hoofdkleur, `pal` + `pal_reden`,
    donker_marge 90);
 2. onderdelen (polygonen in frontcoördinaten, eerste match wint, rest = lijf); elk onderdeel heeft een TYPE, de factor
    komt uit één vaste set per bouw (BOUW hieronder, uit rug_icoon_studie/per_bouw/REGELS_PER_BOUW.md); geen factoren per
    onderdeel in de config (C6). Elk onderdeel schaalt rond zijn aanhechtpunt (anker), dat met de ouder meebeweegt;
 3. C1 dikker maken in de front, vóór het verkleinen: per onderdeel (behalve type `draad`) wordt alles wat smaller is
    dan MIN_DIK icoonpixels (= MIN_DIK / (S x factor) frontpixels) laag voor laag 1 px verbreed, alleen in lege ruimte;
    de nieuwe pixels en de oude buitenomlijning die binnen komt te liggen krijgen de lichte kleur van de dichtstbijzijnde
    lichte pixel van dat onderdeel, de nieuwe buitenrand wordt omlijning. Zo blijft er lijn – kleur – lijn over;
 4. reductie met overbemonstering (4x4 punten per icoonpixel, per punt het voorste onderdeel): figuur als >= DEKKING
    van de punten raak is (de omtrek volgt de front), donker wint bij >= DONKER_DEEL van de raakpunten, anders de meest
    voorkomende lichte kleur; `draad` (snorharen) staat bij >= DRAAD_DEKKING en is altijd donker;
 5. C4 omtrek glad, gelogd: 1-px uitsteeksels (<= 1 buur) weg, 1-px inkepingen (>= 3 buren) dicht, en lege pixels
    met 2 buren in een L en dekking >= TRAP_DEKKING dicht (een trapje dat de front volgt in plaats van een rechte hoek);
    losse stukjes weg;
 6. hele buitenrand index 15 (C2, §0 nr. 21); oog 1-op-1 uit de front (pupil en glans blijven, §0 nr. 6);
 7. S zo dat de figuurhoogte op het doel komt (tabel); rasterfase 0/¼/½/¾ per as: de minst hoekige wint;
 8. plaatsen, frame 2 (bovenkant 1 px omlaag, voeten blijven), schaduw per onderdeel (icoon_proefrit/schaduw.py);
 9. rapport: icoon_check.py, hoekig_meet.py en C1 (dunne delen = aandeel figuur in een strook <= 2 px, norm <= 0,05).
Eén icoon per soort (geen varianten: de factoren liggen vast per bouw).
python3 icoon_pijplijn/delen_naar_icoon.py <config.json>
config: {"front","uit","bouw","kleurcfg":{"pal":2,...},"pal_reden":"...","delen":[{"naam","type","poly":[[x,y],..],
         "ouder":"lijf","anker":[x,y],"indexen":[..]}], "volgorde":[namen achter->voor], "ogen":[[fy,fx,h,w]],
         "schaduw":{"families":[...],"zonder":[...]}, "fix":[[x,y,idx,"reden"]]}"""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os, sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER); import kleur
R = os.path.abspath(HIER + '/../../../..') + '/'
import importlib.util as _iu
_sp = _iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = _iu.module_from_spec(_sp); _sp.loader.exec_module(hk)

# Eén vaste set factoren per bouw (t.o.v. S), uit REGELS_PER_BOUW.md; één factor per onderdeel, horizontaal = verticaal
# (§0 nr. 5), dus waar de meting b/h apart geeft het meetkundig gemiddelde. `draad` = snorharen/draden (niet verdikt).
BOUW = {
    'viervoeter': {'kop': 1.25, 'oor': 1.25, 'lijf': 0.95, 'staart': 1.05, 'voorpoot': 1.0, 'achterpoot': 0.8, 'draad': 1.0},
    'vogel':      {'kop': 1.30, 'oor': 1.30, 'lijf': 1.0, 'vleugel': 0.95, 'staart': 0.6, 'kuif': 0.6, 'poot': 0.8, 'draad': 1.0},
    'tweevoeter': {'kop': 1.35, 'oor': 1.35, 'lijf': 0.95, 'arm': 0.9, 'been': 0.7, 'staart': 0.9, 'draad': 1.0},
    'vis':        {'kop': 1.4, 'oor': 1.4, 'lijf': 1.15, 'vin': 1.0, 'staart': 1.0, 'draad': 0.4},
    'bol':        {'kop': 1.1, 'oor': 1.1, 'lijf': 1.1, 'los': 0.65, 'draad': 0.4},
    'object':     {'kop': 1.35, 'oor': 1.35, 'lijf': 1.2, 'uitsteeksel': 1.0, 'draad': 0.4},
    'plant':      {'kop': 1.17, 'oor': 1.17, 'lijf': 0.8, 'blad': 0.9, 'draad': 0.4},
}
MIN_DIK = 3          # C1: geen deel dunner dan 3 icoonpixels (lijn – kleur – lijn)
DIK_MARGE = 1.15     # front iets breder dan precies 3 icoonpixels, zodat de afronding er geen 2 van maakt
K = 4                # overbemonstering per as
DEKKING, DONKER_DEEL, DRAAD_DEKKING, TRAP_DEKKING, HOEK_DEKKING = 0.5, 0.5, 0.2, 0.3, 0.8
if os.environ.get("ICOON_SWEEP"): TRAP_DEKKING, HOEK_DEKKING, DIK_MARGE = map(float, os.environ["ICOON_SWEEP"].split(","))
P = 16               # rand om de front (verdikken mag buiten 64x64 komen)

cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
FAC = BOUW[cfg['bouw']]
fr = Image.open(R + cfg['front']); A0 = np.array(fr)[:64]; FP = np.array(fr.getpalette()[:48]).reshape(16, 3)
rgba = np.zeros((64, 64, 4), np.uint8); rgba[..., :3] = FP[A0]; rgba[..., 3] = (A0 > 0) * 255
# 1. kleur
IDX0, PAL, KRAP = kleur.vertaal(rgba, cfg.get('kleurcfg', {})); IDX0 = IDX0.astype(int); IP = kleur.lpal(PAL); LUM = IP.mean(1)
DONKER = {i for i in range(1, 16) if LUM[i] < 100}
MAP = {k: int(np.bincount(IDX0[A0 == k]).argmax()) for k in range(1, 16) if (A0 == k).any()}
F = 64 + 2 * P
A = np.zeros((F, F), int); A[P:P + 64, P:P + 64] = A0
IDX = np.zeros((F, F), int); IDX[P:P + 64, P:P + 64] = IDX0
# 2. onderdelen
DELEN = {d['naam']: d for d in cfg['delen']}
for d in cfg['delen']:
    assert 'factor' not in d, f"{d['naam']}: geen factor per onderdeel (C6); gebruik een type uit BOUW['{cfg['bouw']}']"
    assert d['type'] in FAC, f"{d['naam']}: type {d['type']} niet in BOUW['{cfg['bouw']}']"
LAB = np.full((F, F), '', object)
for d in cfg['delen']:            # eerste match wint
    m = Image.new('L', (F, F), 0); ImageDraw.Draw(m).polygon([(x + P, y + P) for x, y in d['poly']], fill=1, outline=1)
    sel = (np.array(m) > 0) & (A > 0) & (LAB == '')
    if 'indexen' in d: sel &= np.isin(A, d['indexen'])
    LAB[sel] = d['naam']
LAB[(A > 0) & (LAB == '')] = 'lijf'
DELEN.setdefault('lijf', {'naam': 'lijf', 'type': 'lijf'})
f = {n: FAC[d['type']] for n, d in DELEN.items()}
fy, fx = np.nonzero(A0); FH = fy.max() - fy.min() + 1
DOEL = float(np.interp(FH, [25, 35, 45, 54, 61, 64], [15, 18, 21, 22, 24, 25]))
VOLG = cfg.get('volgorde', list(DELEN))

# 3. C1: dikker maken in de front (vóór het verkleinen), alleen dunne aanhangsels (DUN: staart, poten, oren, ...):
#    langs de middellijn (skelet) van het onderdeel komt waar het smaller is dan w een schijf van w breed; alleen in lege
#    ruimte en niet tegen een ander onderdeel aan (tussenruimtes tussen poten/oren blijven open)
from skimage.morphology import skeletonize
DUN = {'staart', 'voorpoot', 'achterpoot', 'poot', 'arm', 'been', 'oor', 'kuif', 'vin', 'los', 'uitsteeksel', 'blad'}
S0 = DOEL / FH / 1.05; DIKLOG = []
for n in VOLG:
    if DELEN[n]['type'] not in DUN: continue
    w = MIN_DIK / (S0 * f[n]) * DIK_MARGE
    M0 = LAB == n
    if not M0.any(): continue
    dt = ndimage.distance_transform_edt(np.pad(M0, 1))[1:-1, 1:-1]; sk = skeletonize(M0)
    ander = ndimage.binary_dilation((A > 0) & ~M0, np.ones((3, 3)))
    yy, xx = np.mgrid[0:F, 0:F]; add = np.zeros_like(M0)
    for y, x in zip(*np.nonzero(sk & (2 * dt < w))):
        add |= (yy - y) ** 2 + (xx - x) ** 2 <= (w / 2) ** 2
    add &= (A == 0) & ~ander
    if not add.any(): continue
    M = M0 | add; nieuw = add
    lich = M0 & ~np.isin(IDX, list(DONKER))
    if not lich.any(): continue
    _, (iy, ix) = ndimage.distance_transform_edt(~lich, return_indices=True)
    vol = (A > 0) | nieuw
    rand_oud = M0 & np.isin(IDX, list(DONKER)) & ndimage.binary_dilation(A == 0, np.ones((3, 3)))
    rand_nieuw = M & ndimage.binary_dilation(~vol, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
    binnen = (nieuw | rand_oud) & ~rand_nieuw
    IDX[binnen] = IDX[iy[binnen], ix[binnen]]
    IDX[nieuw & rand_nieuw] = 15
    A[nieuw] = 1; LAB[nieuw] = n
    DIKLOG.append(f'{n}: +{int(add.sum())} frontpx (min {w:.1f} px breed), {int(binnen.sum())} px kleur van binnen')

def transform(S, off):
    T = {}
    def t(n):
        if n in T: return T[n]
        d = DELEN[n]; s = S * f[n]
        if n == 'lijf' or 'ouder' not in d: T[n] = (np.array([P, P], float), np.array(off, float), s); return T[n]
        a = np.array(d['anker'], float) + P; pa, pd, ps = t(d['ouder'])
        T[n] = (a, pd + (a - pa) * ps, s); return T[n]
    for n in DELEN: t(n)
    return T

N = 56
SUB = (np.arange(K) + .5) / K
def render(S, off):
    T = transform(S, off)
    Y, X, sy, sx = np.meshgrid(np.arange(N), np.arange(N), SUB, SUB, indexing='ij')
    py, px = (Y + sy).reshape(N, N, K * K), (X + sx).reshape(N, N, K * K)
    top = np.zeros((N, N, K * K), int); deel = np.full((N, N, K * K), '', object)
    draad = np.zeros((N, N, K * K), int)
    for n in VOLG:
        a, ad, s = T[n]
        qx = np.floor(a[0] + (px - ad[0]) / s).astype(int); qy = np.floor(a[1] + (py - ad[1]) / s).astype(int)
        ok = (qx >= 0) & (qy >= 0) & (qx < F) & (qy < F)
        qx, qy = np.clip(qx, 0, F - 1), np.clip(qy, 0, F - 1)
        hit = ok & (LAB[qy, qx] == n)
        if DELEN[n]['type'] == 'draad': draad[hit] = IDX[qy, qx][hit]; continue
        top[hit] = IDX[qy, qx][hit]; deel[hit] = n
    c = np.zeros((N, N), int); bron = np.full((N, N), '', object); cov = (top > 0).mean(2)
    for j in range(N):
        for i in range(N):
            v = top[j, i][top[j, i] > 0]
            if len(v) < DEKKING * K * K: continue
            dk = [u for u in v if u in DONKER]
            if len(dk) >= DONKER_DEEL * len(v): c[j, i] = min(dk, key=lambda u: LUM[u])
            else:
                u, k = np.unique([u for u in v if u not in DONKER], return_counts=True); c[j, i] = u[k.argmax()]
            dd = deel[j, i][top[j, i] > 0]; u, k = np.unique(dd, return_counts=True); bron[j, i] = u[k.argmax()]
    for j in range(N):        # draad (snorharen) bovenop, altijd donker
        for i in range(N):
            v = draad[j, i][draad[j, i] > 0]
            if len(v) >= DRAAD_DEKKING * K * K and not c[j, i]:
                c[j, i] = min(v, key=lambda u: LUM[u]); bron[j, i] = 'draad'
    return c, bron, cov, T

V4 = ((-1, 0), (1, 0), (0, -1), (0, 1))
def buren(c, j, i): return [(j + dy, i + dx) for dy, dx in V4 if 0 <= j + dy < c.shape[0] and 0 <= i + dx < c.shape[1] and c[j + dy, i + dx]]
def lichte_buurkleur(c, j, i):
    v = [c[y, x] for y, x in buren(c, j, i) if c[y, x] not in DONKER] or [c[y, x] for y, x in buren(c, j, i)]
    u, k = np.unique(v, return_counts=True); return u[k.argmax()]
def glad(c, bron, cov, LOG):
    """C4: hapers en inkepingen van 1 px; trapjes volgens de dekking van de front (gelogde pixelfixes)."""
    c = c.copy(); H, W = c.shape; gedaan = set()     # elke pixel hooguit één keer (geen heen-en-weer)
    for _ in range(4):
        veranderd = False
        for j in range(H):
            for i in range(W):
                if (j, i) in gedaan: continue
                b = buren(c, j, i); voor = c[j, i]
                if c[j, i] and len(b) <= 1:
                    c[j, i] = 0; LOG.append((i, j, 'haper weg')); veranderd = True
                elif not c[j, i] and len(b) >= 3:
                    c[j, i] = lichte_buurkleur(c, j, i); bron[j, i] = bron[b[0]]; LOG.append((i, j, 'inkeping dicht')); veranderd = True
                elif not c[j, i] and len(b) == 2 and b[0][0] != b[1][0] and b[0][1] != b[1][1] and cov[j, i] >= TRAP_DEKKING:
                    c[j, i] = lichte_buurkleur(c, j, i); bron[j, i] = bron[b[0]]; LOG.append((i, j, 'trapje (front)')); veranderd = True
                elif c[j, i] and len(b) == 2 and b[0][0] != b[1][0] and b[0][1] != b[1][1] and cov[j, i] < HOEK_DEKKING \
                        and not c[b[0][0] + b[1][0] - j, b[0][1] + b[1][1] - i] == 0 and all(len(buren(c, *q)) >= 3 for q in b):
                    c[j, i] = 0; LOG.append((i, j, 'hoek -> trapje (front)')); veranderd = True
                if c[j, i] != voor: gedaan.add((j, i))
        if not veranderd: break
    lab, n = ndimage.label(c > 0, np.ones((3, 3)))
    if n > 1:
        gr = np.bincount(lab.ravel()); gr[0] = 0
        for k in range(1, n + 1):
            if gr[k] <= 3 and k != gr.argmax():
                for j, i in zip(*np.nonzero(lab == k)): c[j, i] = 0; LOG.append((i, j, 'los stukje weg'))
    return c

def omlijn(c, bron, LOG):
    """C2: hele buitenrand index 15. Binnenlijn: waar een onderdeel over een onderdeel ligt dat erachter staat (volgorde),
    krijgt de rand van het voorste onderdeel 15, zoals elk onderdeel in de front zijn eigen omlijning heeft; niet binnen
    de kopgroep (oren, motieven) en niet bij draad."""
    m = c > 0; p = np.pad(m, 1); rand = m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    for j, i in zip(*np.nonzero(rand)):
        if c[j, i] != 15: c[j, i] = 15; LOG.append((i, j, 'omlijning 15'))
    rang = {n: k for k, n in enumerate(VOLG)}; H, W = c.shape; c0 = c.copy()
    for j in range(H):
        for i in range(W):
            n = bron[j, i]
            if not c0[j, i] or n not in rang or DELEN[n]['type'] == 'draad' or c0[j, i] == 15: continue
            for y, x in buren(c0, j, i):
                o = bron[y, x]
                if o in rang and rang[o] < rang[n] and hoofddeel(o) != hoofddeel(n) and DELEN[o]['type'] != 'draad':
                    c[j, i] = 15; LOG.append((i, j, f'binnenlijn {n}/{o}')); break
    return c

def ogen(c, T, LOG):
    for oy, ox, h, w in cfg.get('ogen', []):
        n = LAB[oy + P + h // 2, ox + P + w // 2] or 'lijf'; a, ad, s = T[n]
        cy, cx = ad[1] + (oy + P + h / 2 - a[1]) * s, ad[0] + (ox + P + w / 2 - a[0]) * s
        Y0, X0 = int(round(cy - h / 2)), int(round(cx - w / 2))
        for dy in range(h):
            for dx in range(w):
                if A0[oy + dy, ox + dx] and c[Y0 + dy, X0 + dx]: c[Y0 + dy, X0 + dx] = IDX0[oy + dy, ox + dx]; LOG.append((X0 + dx, Y0 + dy, 'oog 1-op-1'))
    return c

def hoogte(c):
    ys, _ = np.nonzero(c); return ys.max() - ys.min() + 1 if len(ys) else 0

def maak(S, off):
    L = []; c, bron, cov, T = render(S, off); c = glad(c, bron, cov, L); c = omlijn(c, bron, L); c = ogen(c, T, L)
    bron[c == 0] = ''; return c, bron, L

def smal(c):
    m = c > 0
    def run(a):
        o = np.zeros_like(a, int)
        for i, row in enumerate(a):
            j = 0
            while j < len(row):
                if row[j]:
                    k = j
                    while k < len(row) and row[k]: k += 1
                    o[i, j:k] = k - j; j = k
                else: j += 1
        return o
    return (m & ((run(m) <= 2) | (run(m.T).T <= 2))).sum() / m.sum()

def bouw():
    VAR = []; best = None
    for S in np.arange(0.28, 0.60, 0.005):
        if hoogte(maak(S, (4, 4))[0]) >= round(DOEL): break
    for S2 in (S - 0.01, S - 0.005, S, S + 0.005, S + 0.01):
        for ox in (4, 4.25, 4.5, 4.75):
            for oy in (4, 4.25, 4.5, 4.75):
                c, bron, L = maak(S2, (ox, oy)); h = hoogte(c); r_, t_ = hk.maat(c); d_ = smal(c)
                sc = r_ - t_ / 200 + 0.5 * abs(h - round(DOEL)) + 2 * max(0, d_ - 0.05)
                VAR.append(f'S {S2:.3f} fase {ox-4},{oy-4}: h {h} recht {r_:.2f} trapjes {t_:.0f} dun {d_:.2f}')
                if best is None or sc < best[0]: best = (sc, c, bron, L, S2, ox, oy)
    _, c, bron, L, S2, ox, oy = best; L.append((0, 0, f'gekozen S {S2:.3f} fase {ox-4},{oy-4}'))
    return c, bron, L, VAR

DEEL = [None]
def plaats(c, bron):
    ys, xs = np.nonzero(c); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    c, b = c[y0:y1, x0:x1], bron[y0:y1, x0:x1]; h, w = c.shape
    f1 = np.zeros((32, 32), np.uint8); oy = max(0, 29 - h); ox = max(0, 16 - (w + 1) // 2); f1[oy:oy + h, ox:ox + w] = c[:32 - oy, :32 - ox]
    DEEL[0] = np.full((32, 32), '', object); DEEL[0][oy:oy + h, ox:ox + w] = b[:32 - oy, :32 - ox]
    return f1

def hoofddeel(n):
    while n in DELEN and DELEN[n].get('ouder', 'lijf') != 'lijf': n = DELEN[n]['ouder']
    return n
def schaduwcfg():
    fam = kleur.FAM[PAL]; groepen = []
    for naam in cfg.get('schaduw', {}).get('families', []):
        L = sorted([t for t in fam[naam] if t not in (14, 15)], key=lambda t: -LUM[t])
        fr_ = [[k for k, v in MAP.items() if v == t] for t in L]
        if not (sum(map(len, fr_)) and len(L) >= 2): continue
        for h_ in sorted({hoofddeel(n) for n in DELEN} - set(cfg.get('schaduw', {}).get('zonder', []))):
            mk = [[int(y), int(x)] for y in range(32) for x in range(32) if DEEL[0][y, x] and hoofddeel(DEEL[0][y, x]) == h_]
            inh = np.isin(LAB[P:P + 64, P:P + 64], [n for n in DELEN if hoofddeel(n) == h_])
            aand = [int((inh & np.isin(A0, x)).sum()) for x in fr_]
            if mk and sum(aand): groepen.append({'icoon': L, 'ladder': L, 'front': [x or [0] for x in fr_], 'masker': mk, 'aandeel': aand, 'deel': h_})
    return {'front': cfg['front'], 'groepen': groepen}

def opslaan(out, pad):
    im = Image.fromarray(out.astype(np.uint8), 'P'); im.putpalette(IP.astype(int).flatten().tolist() + [0] * 720); im.save(pad, transparency=0)

def frame2(f1):
    ys, _ = np.nonzero(f1); top, bot = ys.min(), ys.max()
    f2 = np.zeros_like(f1); f2[top + 1:bot] = f1[top:bot - 1]; f2[bot] = f1[bot]; return f2

rap = [f'front {cfg["front"]} hoogte {FH}, doel icoon {DOEL:.1f}; bouw {cfg["bouw"]}: {FAC}',
       f'palet pal{PAL}: {cfg.get("pal_reden", "(geen reden opgegeven)")}', KRAP, 'front-index -> icoonindex: ' + str(MAP),
       'C1 dikker maken (front): ' + ('; '.join(DIKLOG) or 'niets nodig')]
c, bron, LOG, VAR = bouw(); f1 = plaats(c, bron)
for x, y, v, r in cfg.get('fix', []): f1[y, x] = v; LOG.append((x, y, 'pixelfix: ' + r))
out = np.vstack([f1, frame2(f1)]); opslaan(out, U + 'kaal.png')
sc = schaduwcfg(); json.dump(sc, open(U + 'schaduw.json', 'w'))
if sc['groepen']:
    s = subprocess.run(['python3', R + 'docs/concept/sprites/icoon_proefrit/schaduw.py', U + 'schaduw.json', U + 'kaal.png', U + 'icon.png'], capture_output=True, text=True)
    if s.returncode: print(s.stderr); sys.exit(1)
else: opslaan(out, U + 'icon.png')
a = np.array(Image.open(U + 'icon.png')); a[32:] = frame2(a[:32]); opslaan(a, U + 'icon.png')
fr_im = [Image.fromarray(x, 'P') for x in (a[:32], a[32:])]
for x in fr_im: x.putpalette(IP.astype(int).flatten().tolist() + [0] * 720)
fr_im[0].save(U + 'icon_anim.gif', save_all=True, append_images=[fr_im[1]], duration=400, loop=0, transparency=0, disposal=2)
chk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/icoon_check.py', U + 'icon.png', R + cfg['front']], cwd=R, capture_output=True, text=True)
hkk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py', U + 'icon.png'], cwd=R, capture_output=True, text=True)
tel = {}
for _, _, r in LOG: k = r.split(':')[0] if r.startswith('pixelfix') else r; tel[k] = tel.get(k, 0) + 1
rap += [*VAR, chk.stdout + chk.stderr + hkk.stdout, f'C1 dunne delen (strook <= 2 px): {smal(a[:32]):.2f} (norm <= 0,05)',
        'ingrepen (aantal): ' + str(tel), 'ingrepen: ' + '; '.join(f'{x},{y} {r}' for x, y, r in LOG)]
rap.append('\n'.join('%2d ' % y + ''.join('.' if v == 0 else '%x' % v for v in a[y]) for y in range(32) if a[y].any()))
open(U + 'rapport.txt', 'w').write('\n'.join(rap) + '\n'); print('\n'.join(rap[:5])); print('\n'.join(rap[-5 - 32:-3]).split('ingrepen: ')[0][-1500:])
