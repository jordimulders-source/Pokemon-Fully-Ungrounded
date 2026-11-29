"""Kleurvertaling naar de 6 gedeelde icoonpaletten (ROUTES_TESTEN.md "Gedeeld knelpunt"; ICOON_WERKWIJZE §0 nr. 9, 17).

Waarom: per pixel de dichtstbijzijnde paletkleur maakt het grauw en verliest geel (route G, overworldproef o1).
Hoe (geen nieuwe pixels, alleen de index van bestaande pixels):
 1. omlijning -> 15: luminantie < `omlijn` - 20, of < `omlijn` met weinig chroma (< 20); donker gekleurd (een
    donkerbruin masker) blijft in zijn familie en wordt daar hooguit 14;
 2. brontinten die veel aan elkaar grenzen (een tintladder) worden één groep (`samen`, `ab_max`); elke groep gaat als
    geheel naar de dichtstbijzijnde kleurfamilie van het palet (a*b*-vlak van Lab, gewogen gemiddelde); bronkleuren
    met weinig chroma gaan naar grijs (wit/lichtgrijs/grijs/14), op absolute luminantie;
 3. palet kiezen op de hoofdkleur: fout = som(aantal pixels x afstand tot de familie), hoofdkleuren (`hoofd`) tellen
    x`hoofd_gewicht`; het palet met de kleinste fout wint (of `pal` vast);
 4. per familie de tinten op volgorde: score = |relatieve plek in de bronladder - relatieve plek in de paletladder|
    + |absolute luminantie-afstand|/100 (licht blijft licht, verzadigd blijft verzadigd, één hoofdtint wordt niet
    opgerekt); ligt de donkerste brontint ver onder de familie, dan komt 14 er als donkerste trede bij;
 4b. bijna-wit (chroma < 25) dat > `licht_marge` lichter is dan de lichtste familietint -> wit (3);
 5. `vast`: bronkleur (of bronindex) -> icoonindex (oog, pupil, glans); `familie`: bronkleur -> familienaam (override).

Gebruik als module:  idx, pal, rap = vertaal(rgba, cfg)       (rgba: HxWx4 uint8; idx: HxW uint8, 0 = transparant)
CLI:  python3 kleur.py in.png uit.png [--box x,y,w,h] [--cfg config.json] [--pal N]
      schrijft uit.png (modus P, icoonpalet) en drukt het rapport (palet, fout per palet, koppeling per bronkleur) af.
cfg: {"pal": null, "omlijn": 60, "hoofd": [[r,g,b],...], "hoofd_gewicht": 5, "vast": {"r,g,b": 9}, "familie": {"r,g,b": "geel"},
      "grijs_chroma": 12, "donker_marge": 50, "samen": 0.3, "ab_max": 20, "licht_marge": 25}
"""
import sys, json, argparse, numpy as np
from PIL import Image
ROOT = '/home/user/Pokemon-Fully-Ungrounded/'

def lpal(i):
    r = open(ROOT + f'graphics/pokemon/icon_palettes/pal{i}.pal').read().split('\n')[3:19]
    return np.array([[int(v) for v in l.split()[:3]] for l in r], float)

# Families per palet (index 0 = transparant, 14/15 = donker/omlijning; grijs = 1,2,3 = grijs, lichtgrijs, wit).
# Met de hand ingedeeld op tint (eenmalig; de paletten liggen vast, Jordi: "niet met de paletten klooien").
FAM = {
 0: {'grijs': [1, 2, 3], 'geel': [4, 5], 'oranje': [6, 7], 'violet': [9, 8], 'roze': [10, 11], 'lichtblauw': [12], 'teal': [13]},
 1: {'grijs': [1, 2, 3], 'groen': [4, 5, 6], 'roze': [7, 8], 'khaki': [9, 12, 11], 'geel': [10], 'rood': [13]},
 2: {'grijs': [1, 2, 3], 'blauw': [4, 5], 'bruin': [6, 7], 'geel': [8, 9], 'rood': [10], 'paars': [11, 12], 'magenta': [13]},
 3: {'grijs': [1, 2, 3], 'blauw': [4, 5, 6], 'roze': [7], 'rood': [8], 'khaki': [9, 12, 11], 'geel': [10], 'oranje': [13]},
 4: {'grijs': [1, 2, 3], 'groen': [4, 5], 'blauw': [6, 11, 10], 'roze': [7, 8], 'khaki': [9, 10], 'rood': [12]},
 5: {'grijs': [1, 2, 3], 'groen': [4, 5], 'bruin': [6, 7], 'geel': [8, 9], 'rood': [10], 'paars': [11, 12], 'oranje': [13]},
}

def lab(rgb):
    c = np.asarray(rgb, float) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    L = 116 * f[..., 1] - 16; a = 500 * (f[..., 0] - f[..., 1]); b = 200 * (f[..., 1] - f[..., 2])
    return np.stack([L, a, b], -1)

def lum(rgb):
    rgb = np.asarray(rgb, float); return rgb[..., 0] * .299 + rgb[..., 1] * .587 + rgb[..., 2] * .114

def key(c): return ','.join(str(int(v)) for v in c)

def clusters(bron, n, adj, cfg, kandidaat):
    """Brontinten die veel aan elkaar grenzen (een tintladder in de pixelart) vormen één groep. Samenvoegen zolang
    affiniteit = grens(u,v) / min(grens van u, grens van v met andere kandidaten) >= `samen` en a*b*-afstand < `ab_max`."""
    BL = lab(bron)[:, 1:]; th = cfg.get('samen', 0.3); abm = cfg.get("ab_max", 20)
    G = [[i] for i in kandidaat]
    def tot(g): return sum(adj[i, j] for i in g for j in kandidaat if j not in g)
    def cen(g): w = n[g]; return (BL[g] * w[:, None]).sum(0) / w.sum()
    while True:
        best = None
        for x in range(len(G)):
            for y in range(x + 1, len(G)):
                g = sum(adj[i, j] for i in G[x] for j in G[y])
                if not g: continue
                aff = g / max(1, min(tot(G[x]), tot(G[y])))
                if aff >= th and np.hypot(*(cen(G[x]) - cen(G[y]))) < abm and (best is None or aff > best[0]):
                    best = (aff, x, y)
        if not best: return G
        _, x, y = best; G[x] = G[x] + G[y]; del G[y]

def koppel(bron, n, adj, P, fam, cfg):
    """bron: Kx3 kleuren, n: aantallen, adj: KxK grenzen. Geeft (bronkleur->(familie, index), fout)."""
    om = cfg.get('omlijn', 60); gc = cfg.get('grijs_chroma', 12); vast = cfg.get('vast', {}); ovr = cfg.get('familie', {})
    hoofd = {key(c) for c in cfg.get('hoofd', [])}; hg = cfg.get('hoofd_gewicht', 5)
    PL = lab(P); BL = lab(bron)
    fcen = {f: PL[ix, 1:].mean(0) for f, ix in fam.items() if f != 'grijs'}
    toe = {}; fout = 0.0; leden = {}; kand = []
    for i, c in enumerate(bron):
        k = key(c)
        if k in vast: toe[k] = ('vast', int(vast[k]))
        elif lum(c) < om - 20 or (lum(c) < om and np.hypot(*BL[i, 1:]) < 20): toe[k] = ('omlijn', 15)
        elif k in ovr and ovr[k] in fam: leden.setdefault(ovr[k], []).append(i)   # familie die dit palet niet heeft: gewone route
        elif np.hypot(*BL[i, 1:]) < gc: leden.setdefault('grijs', []).append(i)
        else: kand.append(i)
    for g in clusters(bron, n, adj, cfg, kand):
        w = n[g] * np.array([hg if key(bron[i]) in hoofd else 1 for i in g])
        ab = (BL[g, 1:] * n[g][:, None]).sum(0) / n[g].sum()
        ds = {f: float(np.hypot(*(ab - cen))) for f, cen in fcen.items()}
        f = min(ds, key=ds.get); d = ds[f]
        if np.hypot(*ab) < d: f, d = 'grijs', float(np.hypot(*ab))
        fout += w.sum() * d
        leden.setdefault(f, []).extend(g)
    marge = cfg.get('donker_marge', 50)
    for f, ii in leden.items():
        if f == 'grijs':   # absolute luminantie op de grijsladder (+ 14)
            doel = [14] + fam['grijs']
            for i in ii:
                toe[key(bron[i])] = (f, min(doel, key=lambda t: abs(lum(P[t]) - lum(bron[i]))))
            continue
        doel = sorted(fam[f], key=lambda t: lum(P[t]))
        bl = np.array([lum(bron[i]) for i in ii])
        if bl.min() < lum(P[doel[0]]) - marge: doel = [14] + doel
        # bijna-wit dat duidelijk lichter is dan de familie (glans, witte buik/pootjes) -> wit (3), niet weggepoetst
        lm = cfg.get('licht_marge', 25)
        wit = [i for i in ii if lum(bron[i]) > lum(P[doel[-1]]) + lm and np.hypot(*BL[i, 1:]) < 25]
        for i in wit: toe[key(bron[i])] = (f, 3)
        ii = [i for i in ii if i not in wit]
        if not ii: continue
        bl = np.array([lum(bron[i]) for i in ii])
        tl = np.array([lum(P[t]) for t in doel])
        if len(ii) == 1 or len(doel) == 1:   # één brontint of één paletttint: absolute luminantie
            for i, v in zip(ii, bl): toe[key(bron[i])] = (f, doel[int(np.argmin(abs(tl - v)))])
            continue
        bn = (bl - bl.min()) / max(1e-6, bl.max() - bl.min()); tn = (tl - tl.min()) / (tl.max() - tl.min())
        # volgorde (relatief) + absolute helderheid samen: een ladder blijft een ladder, maar één hoofdtint met
        # alleen een donkere schaduw wordt niet naar de lichtste paletttint opgerekt
        for i, v, b in zip(ii, bn, bl):
            toe[key(bron[i])] = (f, doel[int(np.argmin(abs(tn - v) + abs(tl - b) / 100))])
    return toe, fout

def vertaal(rgba, cfg=None):
    cfg = cfg or {}
    rgba = np.asarray(rgba); m = rgba[..., 3] > 0
    px = rgba[m][:, :3]
    bron, n = np.unique(px, axis=0, return_counts=True)
    code = {key(c): i for i, c in enumerate(bron)}; H, W = m.shape
    ci = np.full(m.shape, -1); 
    for y, x in zip(*np.nonzero(m)): ci[y, x] = code[key(rgba[y, x, :3])]
    adj = np.zeros((len(bron), len(bron)), int)
    for p_, q_ in [(ci[:, :-1], ci[:, 1:]), (ci[:-1, :], ci[1:, :])]:
        for u, v in zip(p_.ravel(), q_.ravel()):
            if u >= 0 and v >= 0 and u != v: adj[u, v] += 1; adj[v, u] += 1
    fouten = []; best = None
    for p in range(6):
        P = lpal(p); toe, fout = koppel(bron, n, adj, P, FAM[p], cfg)
        fouten.append(fout / n.sum())
        if (cfg.get('pal') is None and (best is None or fout / n.sum() < best[2])) or cfg.get('pal') == p:
            best = (p, toe, fout / n.sum())
    p, toe, _ = best
    idx = np.zeros(m.shape, np.uint8)
    for y, x in zip(*np.nonzero(m)): idx[y, x] = toe[key(rgba[y, x, :3])][1]
    P = lpal(p)
    rap = [f"palet pal{p}; fout per palet: " + ' '.join(f'pal{i}={f:.1f}' for i, f in enumerate(fouten))]
    for c, k in sorted(zip(bron, n), key=lambda t: (toe[key(t[0])][0], -lum(t[0]))):
        f, t = toe[key(c)]
        rap.append(f"  {key(c):>13} ({k:3d} px) -> {f:<10} idx {t:2d} {key(P[t])}")
    return idx, p, '\n'.join(rap)

def bewaar(idx, p, pad):
    im = Image.fromarray(idx, 'P'); im.putpalette(lpal(p).astype(int).flatten().tolist() + [0] * 720)
    im.save(pad, transparency=0)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('uit')
    ap.add_argument('--box'); ap.add_argument('--cfg'); ap.add_argument('--pal', type=int)
    a = ap.parse_args()
    im = Image.open(a.inp)
    if a.box:
        x, y, w, h = map(int, a.box.split(',')); im = im.crop((x, y, x + w, y + h))
    if im.mode == 'P' and 'transparency' not in im.info: im.info['transparency'] = 0
    rgba = np.array(im.convert('RGBA'))
    cfg = json.load(open(a.cfg)) if a.cfg else {}
    if a.pal is not None: cfg['pal'] = a.pal
    idx, p, rap = vertaal(rgba, cfg); bewaar(idx, p, a.uit); print(rap)
