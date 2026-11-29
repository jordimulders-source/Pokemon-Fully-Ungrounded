"""Route 2+ (test B, ROUTES_TESTEN.md): de front per onderdeel verkleinen. Niets tekenen: elke pixel komt uit de front.
 1. kleur: de hele front in één keer met kleur.py naar een icoonpalet (goedgekeurd 28 nov);
 2. onderdelen (polygonen in frontcoördinaten, eerste match wint, rest = lijf) met elk een eigen factor t.o.v. de
    algemene schaal S (meetstudie STUDIE_VERHOUDINGEN §3: kop ×1,25 (p25–p75 1,13–1,45), lijf ×1,0, staart/poten
    volgens de pixelregels); elk onderdeel schaalt rond zijn aanhechtpunt (anker), dat met de ouder meebeweegt:
    aanhechtingen blijven vast;
 3. reductie per onderdeel: elk icoonpixel = het blok frontpixels eronder (dekking >= `dekking`); donker (omlijning)
    wint bij >= `donker_deel` van het blok, anders de meest voorkomende lichte kleur; tekenvolgorde achter -> voor;
 4. S zo gekozen dat de figuurhoogte op het doel van de meetstudie komt (0,45 × front, tabel); rasterfase 0/⅓/⅔ per as:
    de minst hoekige wint (hoekig_meet.py);
 5. opschonen (los weg, buitenrand = omlijning 15 boven / 14 onder; gelogd), oog 1-op-1 uit de front (pupil en glans
    blijven), plaatsen, frame 2 (bovenkant 1 px omlaag, voeten blijven);
 6. schaduw met icoon_proefrit/schaduw.py (aandeel per trede uit de front, licht linksboven);
 7. pixelfixes alleen uit de config (`fix`, gelogd); icoon_check.py + hoekig_meet.py in het rapport.
Varianten: `varianten` = {"A": {"kop": 1.13}, ...}: per variant de factoren die afwijken (standaard kop p25/mediaan/p75).
python3 icoon_pijplijn/delen_naar_icoon.py <config.json>
config: {"front","uit","kleurcfg":{},"delen":[{"naam","poly":[[x,y],..],"ouder":"lijf","anker":[x,y],"factor":"kop"|getal,
         "dekking":0.5}], "volgorde":[namen achter->voor], "ogen":[[fy,fx,h,w]], "donker_deel":0.34,
         "schaduw":{"families":[...]} , "punt_kleur":[], "fix":{"A":[[x,y,idx,"reden"]]}}"""
import os, sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER); import kleur
R = os.path.abspath(HIER + '/../../../..') + '/'
import importlib.util as _iu
_sp = _iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = _iu.module_from_spec(_sp); _sp.loader.exec_module(hk)

cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
fr = Image.open(R + cfg['front']); A = np.array(fr)[:64]; FP = np.array(fr.getpalette()[:48]).reshape(16, 3)
rgba = np.zeros((64, 64, 4), np.uint8); rgba[..., :3] = FP[A]; rgba[..., 3] = (A > 0) * 255
# 1. kleur
IDX, PAL, KRAP = kleur.vertaal(rgba, cfg.get('kleurcfg', {})); IDX = IDX.astype(int); IP = kleur.lpal(PAL); LUM = IP.mean(1)
DONKER = {i for i in range(1, 16) if LUM[i] < 100}
# front-index -> icoonindex (voor schaduw.py en het rapport)
MAP = {k: int(np.bincount(IDX[A == k]).argmax()) for k in range(1, 16) if (A == k).any()}
# 2. onderdelen
DELEN = {d['naam']: d for d in cfg['delen']}
LAB = np.full((64, 64), '', object)
for d in cfg['delen']:            # eerste match wint
    m = Image.new('L', (64, 64), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in d['poly']], fill=1, outline=1)
    sel = (np.array(m) > 0) & (A > 0) & (LAB == '')
    if 'indexen' in d: sel &= np.isin(A, d['indexen'])     # alleen deze frontindexen (bv. snorharen)
    LAB[sel] = d['naam']
LAB[(A > 0) & (LAB == '')] = 'lijf'
DELEN.setdefault('lijf', {'naam': 'lijf', 'factor': 1.0})
fy, fx = np.nonzero(A); FH = fy.max() - fy.min() + 1
DOEL = float(np.interp(FH, [25, 35, 45, 54, 61, 64], [15, 18, 21, 22, 24, 25]))

def factoren(var):
    f = {}
    for n, d in DELEN.items():
        v = d.get('factor', 1.0)
        if isinstance(v, str): v = var.get(v, cfg.get('standaard', {}).get(v, 1.0))
        f[n] = float(var.get(n, v))
    return f

def transform(S, f, off):
    """per onderdeel (anker_doel, s): doel = anker_doel + (x - anker) * s; ouder bepaalt anker_doel."""
    T = {}
    def t(n):
        if n in T: return T[n]
        d = DELEN[n]; s = S * f[n]
        if n == 'lijf' or 'ouder' not in d: T[n] = (np.array([0.0, 0.0]), np.array(off) + 0.0, s); return T[n]
        a = np.array(d['anker'], float); pa, pd, ps = t(d['ouder'])
        T[n] = (a, pd + (a - pa) * ps, s); return T[n]
    for n in DELEN: t(n)
    return T

BRON = [None]
def render(S, f, off, LOG):
    T = transform(S, f, off); N = 56; c = np.zeros((N, N), np.uint8); bron = np.zeros((N, N), object)
    for n in cfg.get('volgorde', list(DELEN)):
        a, ad, s = T[n]; m = LAB == n; dk = DELEN[n].get('dekking', cfg.get('dekking', 0.5)); dd = DELEN[n].get('donker_deel', cfg.get('donker_deel', 0.5))
        if not m.any(): continue
        ys, xs = np.nonzero(m)
        X0, X1 = [int(np.floor(ad[0] + (v - a[0]) * s)) for v in (xs.min(), xs.max() + 1)]
        Y0, Y1 = [int(np.floor(ad[1] + (v - a[1]) * s)) for v in (ys.min(), ys.max() + 1)]
        for Y in range(max(0, Y0 - 1), min(N, Y1 + 2)):
            for X in range(max(0, X0 - 1), min(N, X1 + 2)):
                sx0 = a[0] + (X - ad[0]) / s; sx1 = a[0] + (X + 1 - ad[0]) / s
                sy0 = a[1] + (Y - ad[1]) / s; sy1 = a[1] + (Y + 1 - ad[1]) / s
                x0, x1 = int(round(sx0)), int(round(sx1)); y0, y1 = int(round(sy0)), int(round(sy1))
                x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(64, max(x1, x0 + 1)), min(64, max(y1, y0 + 1))
                if x0 >= 64 or y0 >= 64 or x1 <= 0 or y1 <= 0: continue
                blk = m[y0:y1, x0:x1]
                if blk.mean() < dk: continue
                v = IDX[y0:y1, x0:x1][blk]
                d_ = [u for u in v if u in DONKER]
                if len(d_) >= dd * blk.size: c[Y, X] = min(d_, key=lambda u: LUM[u])
                else:
                    l = [u for u in v if u not in DONKER] or list(v); u, k = np.unique(l, return_counts=True); c[Y, X] = u[k.argmax()]
                bron[Y, X] = n
    BRON[0] = bron
    # oog 1-op-1: het frontblok onveranderd op het afgebeelde midden (pupil en glans blijven, §0 nr. 6)
    for oy, ox, h, w in cfg.get('ogen', []):
        n = LAB[oy + h // 2, ox + w // 2] or 'lijf'; a, ad, s = T[n]
        cy, cx = ad[1] + (oy + h / 2 - a[1]) * s, ad[0] + (ox + w / 2 - a[0]) * s
        Y0, X0 = int(round(cy - h / 2)), int(round(cx - w / 2))
        for dy in range(h):
            for dx in range(w):
                if A[oy + dy, ox + dx]: c[Y0 + dy, X0 + dx] = IDX[oy + dy, ox + dx]; LOG.append((X0 + dx, Y0 + dy, 'oog 1-op-1'))
    return c

def opschonen(c, LOG):
    H, W = c.shape; c = c.copy()
    for _ in range(2):
        for j in range(H):
            for i in range(W):
                if c[j, i] and sum(1 for y, x in ((j-1, i), (j+1, i), (j, i-1), (j, i+1)) if 0 <= y < H and 0 <= x < W and c[y, x]) <= 1:
                    c[j, i] = 0; LOG.append((i, j, 'los weg'))
    from scipy import ndimage   # losse stukjes (<= 3 px, los van de figuur) weg
    lab, n = ndimage.label(c > 0, np.ones((3, 3)))
    if n > 1:
        gr = np.bincount(lab.ravel()); gr[0] = 0
        for k in range(1, n + 1):
            if gr[k] <= 3 and k != gr.argmax():
                for j, i in zip(*np.nonzero(lab == k)): c[j, i] = 0; LOG.append((i, j, 'los stukje weg'))
    m = c > 0; p = np.pad(m, 1); rand = m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    ys, _ = np.nonzero(m); mid = (ys.min() + ys.max()) / 2
    for j, i in zip(*np.nonzero(rand)):
        want = 15 if j < mid else 14
        if (LUM[c[j, i]] >= 100 and c[j, i] not in cfg.get('punt_kleur', [])) or (c[j, i] in (14, 15) and c[j, i] != want):
            c[j, i] = want; LOG.append((i, j, 'omlijning'))
    return c

def hoogte(c):
    ys, _ = np.nonzero(c); return ys.max() - ys.min() + 1 if len(ys) else 0

def bouw(var):
    f = factoren(var); best = None; VAR = []
    for S in np.arange(0.30, 0.60, 0.005):
        L = []; c = opschonen(render(S, f, (4, 4), L), L)
        if hoogte(c) >= round(DOEL): break
    for S2 in (S - 0.01, S - 0.005, S, S + 0.005, S + 0.01, S + 0.02):
        for ox in (4, 4.33, 4.67):
            for oy in (4, 4.33, 4.67):
                L = []; c = opschonen(render(S2, f, (ox, oy), L), L); h = hoogte(c)
                r_, t_ = hk.maat(c); sc = r_ - t_ / 200 + 0.5 * abs(h - round(DOEL))   # hoogte op het doel gaat voor
                VAR.append(f'S {S2:.3f} fase {ox-4},{oy-4}: h {h} recht {r_:.2f} trapjes {t_:.0f}')
                if best is None or sc < best[0]: best = (sc, c, L, S2, ox, oy)
    _, c, L, S2, ox, oy = best; render(S2, f, (ox, oy), []); L.append((0, 0, f'gekozen S {S2:.3f} fase {ox-4},{oy-4}; factoren {f}'))
    return c, L, VAR

def plaats(c):
    ys, xs = np.nonzero(c); b = BRON[0][ys.min():ys.max() + 1, xs.min():xs.max() + 1]; c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = c.shape
    f1 = np.zeros((32, 32), np.uint8); oy = max(0, 30 - h); ox = max(0, 16 - (w + 1) // 2); f1[oy:oy + h, ox:ox + w] = c[:32 - oy, :32 - ox]
    DEEL[0] = np.zeros((32, 32), object); DEEL[0][oy:oy + h, ox:ox + w] = b[:32 - oy, :32 - ox]
    top, bot = oy, oy + h - 1; f2 = np.zeros_like(f1); f2[top + 1:bot] = f1[top:bot - 1]; f2[bot] = f1[bot]
    return np.vstack([f1, f2])

DEEL = [None]
def hoofddeel(n):
    """schaduwgroep van een onderdeel: de voorouder direct onder het lijf (kop + oren + motief = kop)."""
    while DELEN[n].get('ouder', 'lijf') != 'lijf': n = DELEN[n]['ouder']
    return n
def schaduwcfg():
    """schaduw per onderdeel (EISEN §13: aandeel per trede uit de front, licht linksboven), per familie in `families`."""
    fam = kleur.FAM[PAL]; groepen = []
    for naam in cfg.get('schaduw', {}).get('families', []):
        L = sorted([t for t in fam[naam] if t not in (14, 15)], key=lambda t: -LUM[t])   # licht -> donker
        fr_ = [[k for k, v in MAP.items() if v == t] for t in L]
        if not (sum(map(len, fr_)) and len(L) >= 2): continue
        hd = {hoofddeel(n) for n in DELEN}
        for h_ in sorted(hd - set(cfg.get('schaduw', {}).get('zonder', []))):
            mk = [[int(y), int(x)] for y in range(32) for x in range(32) if DEEL[0][y, x] and hoofddeel(DEEL[0][y, x]) == h_]
            inh = np.isin(LAB, [n for n in DELEN if hoofddeel(n) == h_])
            aand = [int((inh & np.isin(A, x)).sum()) for x in fr_]
            if mk and sum(aand): groepen.append({'icoon': L, 'ladder': L, 'front': [x or [0] for x in fr_], 'masker': mk, 'aandeel': aand, 'deel': h_})
    return {'front': cfg['front'], 'groepen': groepen}

def opslaan(out, pad):
    im = Image.fromarray(out, 'P'); im.putpalette(IP.astype(int).flatten().tolist() + [0] * 720); im.save(pad, transparency=0)

rap = [f'front {cfg["front"]} hoogte {FH}, doel icoon {DOEL:.1f}', KRAP, 'front-index -> icoonindex: ' + str(MAP)]
VARS = cfg.get('varianten', {'A': {'kop': 1.13}, 'B': {'kop': 1.25}, 'C': {'kop': 1.40}})
for vn, var in VARS.items():
    LOG = []; c, LOG, VAR = bouw(var); out = plaats(c)
    for x, y, v, r in cfg.get('fix', {}).get(vn, []): out[y, x] = v; LOG.append((x, y, 'pixelfix: ' + r))
    opslaan(out, U + f'{vn}_kaal.png')
    sc = schaduwcfg(); json.dump(sc, open(U + 'schaduw.json', 'w'))
    if sc['groepen']:
        s = subprocess.run(['python3', R + 'docs/concept/sprites/icoon_proefrit/schaduw.py', U + 'schaduw.json', U + f'{vn}_kaal.png', U + f'icon_{vn}.png'], capture_output=True, text=True)
        if s.returncode: print(s.stderr); sys.exit(1)
    else: opslaan(out, U + f'icon_{vn}.png')
    # frame 2 opnieuw uit frame 1 (schaduw.py zet alleen de tint over)
    a = np.array(Image.open(U + f'icon_{vn}.png')); f1 = a[:32]; ys, _ = np.nonzero(f1); top, bot = ys.min(), ys.max()
    f2 = np.zeros_like(f1); f2[top + 1:bot] = f1[top:bot - 1]; f2[bot] = f1[bot]; a[32:] = f2; opslaan(a, U + f'icon_{vn}.png')
    fr_im = [Image.fromarray(x, 'P') for x in (f1, f2)]
    for x in fr_im: x.putpalette(IP.astype(int).flatten().tolist() + [0] * 720)
    fr_im[0].save(U + f'icon_{vn}_anim.gif', save_all=True, append_images=[fr_im[1]], duration=400, loop=0, transparency=0, disposal=2)
    chk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/icoon_check.py', U + f'icon_{vn}.png', R + cfg['front']], cwd=R, capture_output=True, text=True)
    hkk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py', U + f'icon_{vn}.png'], cwd=R, capture_output=True, text=True)
    rap += [f'\n== variant {vn} {var}', *VAR, chk.stdout + chk.stderr + hkk.stdout,
            'ingrepen: ' + '; '.join(f'{x},{y} {r}' for x, y, r in LOG)]
    rap.append('\n'.join('%2d ' % y + ''.join('.' if v == 0 else '%x' % v for v in a[y]) for y in range(32) if a[y].any()))
open(U + 'rapport.txt', 'w').write('\n'.join(rap) + '\n'); print('\n'.join(rap))
