"""Route F (front + afwerking) als algemeen gereedschap (ICOON_WERKWIJZE §2, route F; §0 nr. 38).
Precies de stappen van het goedgekeurde Cryomet-voorbeeld `ijskomeet/icoon/um2/afwerk.py` (Jordi 9 dec: "Ja prima zo"),
maar alles wat soortspecifiek is komt uit de config. Niets getekend (§0 nr. 1): elke wijziging is gemeten tegen de
front of een gelogde pixelfix uit fixes.json.
 1. basis = onderzoek_um1.py met de config (front, kop-lens, ogen, kleurcfg) -> <uit>/basis/;
 2. per icoonpixel de 6x6 frontmonsters van de gekozen variant terughalen (zelfde k, fase, lens);
 3. ruis: een donker pixel binnen een kleurzone blijft alleen als donker in zijn frontmonsters overheerst
    (>= ruis_drempel); anders de lichte meerderheidskleur. Zones: `ruis_zones` (lijsten paletindexen);
    standaard elke niet-donkere kleurfamilie van het gekozen palet (kleur.FAM);
 3b. losse donkere stip in een zone (geen donkere 8-buur) weg; `stip_vreemd`: indexen (Cryomet: grijs 1) die in een
    zone de zonekleur krijgen als de zone in de frontmonsters minstens even vaak voorkomt;
 4. omtrek: twijfelpixels (dekking front tussen `omtrek_dekking`) aan/uit als het silhouet ronder wordt (hoekig_meet),
    zonder losse uitsteeksels en zonder oogpixels; hele rand 15;
 5. pixelfixes uit fixes.json ([x, y, index, reden]; met een vijfde veld "na" pas na stap 6), gelogd;
 6. binnenomlijning (optioneel, `binnen`): per deel (cirkel in frontcoördinaten of een set frontkleuren) worden de
    pixels buiten het deel die er met een 4-buur tegenaan liggen 15 (de lijn volgt de ronde omtrek van het deel uit de
    front; geen klont tegen de buitenrand); ogen alleen een ooglid erboven (`ooglid`), nooit een ring (§0 nr. 37);
 7. frame 2 met frame2.py; 8. icoon_check.py.

python3 docs/concept/sprites/icoon_pijplijn/route_f.py <config.json>     (paden in de config t.o.v. de repo-root)
config = de onderzoek_um1-config {"soort", "front", "uit", "kop": [cx,cy,r], "m", "R_x", "ogen": [[y,x,h,w]],
  "dekking", "donker_deel", "kleurcfg": {"pal", "pal_reden", "donker_marge", "vast", ...}} plus
  "afwerk": {"ruis_drempel": 0.5, "ruis_zones": null, "stip_vreemd": [], "omtrek_dekking": [0.2, 0.6],
             "omtrek_rondes": 4, "oog_index": null (standaard: pixels die in het oogvak van de config vallen),
             "fixes": "fixes.json" (t.o.v. de configmap), "gif_ms": 250,
             "binnen": null | {"delen": [{"cirkel": [cx, cy, r]} | {"kleuren": ["r,g,b", ...]}, "reden": "..."],
                               "ooglid": null | {"kleur": 14}}}
Uitvoer in <uit>: icon.png (32x64, 2 frames, modus P), icon_anim.gif, rapport.txt (elke wijziging gelogd)."""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os, sys, json, runpy, io, contextlib, subprocess, numpy as np, importlib.util as iu
from PIL import Image
from scipy import ndimage
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import frame2, kleur
R = os.path.abspath(H_ + '/../../../..') + '/'
sp = iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = iu.module_from_spec(sp); sp.loader.exec_module(hk)


def draai(cfg_pad):
    cfg_pad = os.path.abspath(cfg_pad); CD = os.path.dirname(cfg_pad)
    cfg = json.load(open(cfg_pad)); A = cfg.get('afwerk', {})
    kc = cfg.get('kleurcfg', {})
    if not isinstance(kc.get('pal'), int) or not 0 <= kc['pal'] <= 5 or not str(kc.get('pal_reden', '')).strip():
        sys.exit('STOP: zet in kleurcfg "pal" (0-5, met de hand gekozen op de hoofdkleur) en "pal_reden" (één regel waarom). '
                 'Automatische paletkeuze koos bij test A en gesprek 1 het verkeerde palet (ICOON_WERKWIJZE §2).')
    kc.setdefault('donker_marge', 90)
    U = R + cfg['uit'].rstrip('/') + '/'; os.makedirs(U + 'basis', exist_ok=True)
    DREMPEL = A.get('ruis_drempel', 0.5); LOG = []

    # 1. basis
    bc = dict(cfg); bc.pop('afwerk', None); bc['uit'] = cfg['uit'].rstrip('/') + '/basis'
    json.dump(bc, open(U + 'basis/config.json', 'w'), indent=1, ensure_ascii=False)
    argv0 = sys.argv; sys.argv = ['onderzoek_um1.py', U + 'basis/config.json']
    with contextlib.redirect_stdout(io.StringIO()):
        g = runpy.run_path(H_ + '/onderzoek_um1.py', run_name='um1')
    sys.argv = argv0
    f1 = g['f1'].astype(int).copy(); IP = g['IP']; DONKER = g['DONKER']; idx = g['idx']; PAL = g['PAL']

    # 2. frontmonsters per icoonpixel
    Hh, fase, k = g['Hh'], g['fase'], g['k']; y0, x0, x1 = g['y0'], g['x0'], g['x1']; S = 6
    Ww = int(np.ceil((x1 - x0) / k))
    gy = y0 + (np.arange(Hh * S) + 0.5) / S * k - fase[0] * k; gx = x0 + (np.arange(Ww * S) + 0.5) / S * k - fase[1] * k
    GY, GX = np.meshgrid(gy, gx, indexing='ij'); BY, BX = g['bronpunt'](GY, GX)
    iy = np.clip(np.floor(BY).astype(int), 0, idx.shape[0] - 1); ix = np.clip(np.floor(BX).astype(int), 0, idx.shape[1] - 1)
    ok = (BY >= 0) & (BY < idx.shape[0]) & (BX >= 0) & (BX < idx.shape[1])
    blok = lambda a: a.reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S)
    smp = blok(np.where(ok, idx[iy, ix], 0))
    dy = 2 - g['ys'].min() + g['oy']; dx = 2 - g['xs'].min() + g['ox']
    def plaats(a, fill=0):
        out = np.full((32, 32) + a.shape[2:], fill, a.dtype)
        for j in range(Hh):
            for i in range(Ww):
                if 0 <= j + dy < 32 and 0 <= i + dx < 32: out[j + dy, i + dx] = a[j, i]
        return out
    SM = plaats(smp)
    dek = (SM > 0).mean(2)
    # pixels die onderzoek_um1 bij C1 (dunne delen 1 px dikker) buiten het raster toevoegde, hebben geen eigen
    # frontmonsters: ze krijgen die van het dichtstbijzijnde pixel met monsters (gelogd); bij Cryomet zijn het er 0
    zonder = (dek == 0) & (f1 > 0)
    if zonder.any():
        _, (ny, nx) = ndimage.distance_transform_edt(dek == 0, return_indices=True)
        SM[zonder] = SM[ny[zonder], nx[zonder]]
        LOG.append(f'C1-pixels zonder eigen frontmonsters: {int(zonder.sum())} (monsters van de dichtstbijzijnde buur)')
    dek = (SM > 0).mean(2) * ~zonder   # dekking blijft 0 voor C1-pixels: geen twijfelpixel voor de omtrekstap
    assert ((SM > 0).any(2) | (f1 == 0)).all(), 'uitlijning frontmonsters klopt niet'
    # oogvak (frontcoördinaten uit de config) per icoonpixel
    oogm = np.zeros(BY.shape, bool)
    for (a0, b0, h, w) in cfg.get('ogen', []): oogm |= (BY >= a0) & (BY < a0 + h) & (BX >= b0) & (BX < b0 + w)
    OOGVAK = plaats(blok(oogm).any(2), False)

    def licht_meerderheid(y, x):
        s = SM[y, x]; l = [v for v in s if v > 0 and v not in DONKER]
        if not l: return None
        v, n = np.unique(l, return_counts=True); return int(v[n.argmax()])
    def donker_deel(y, x):
        s = SM[y, x]; nz = s[s > 0]; return np.isin(nz, list(DONKER)).mean() if len(nz) else 0
    def rand(mm):
        p = np.pad(mm, 1); return mm & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])

    # 3. ruis per zone
    ZONES = A.get('ruis_zones')
    if ZONES is None:
        ZONES = [[i for i in f if i not in DONKER] for f in kleur.FAM[PAL].values()]
        ZONES = [z for z in ZONES if z]
    ZONES = [set(z) for z in ZONES]
    binnen = (f1 > 0) & ~rand(f1 > 0)
    for y, x in zip(*np.nonzero(binnen)):
        v = f1[y, x]
        if v not in DONKER or OOGVAK[y, x]: continue
        lm = licht_meerderheid(y, x)
        if not any(lm in z for z in ZONES): continue
        d = donker_deel(y, x)
        if d < DREMPEL:
            f1[y, x] = lm; LOG.append(f'ruis ({x},{y}): {v} -> {lm} (donker in front {d:.2f} < {DREMPEL})')

    # 3b. losse stippen in een zone
    binnen = (f1 > 0) & ~rand(f1 > 0)
    def zone_van(y, x):
        s = SM[y, x]; nz = (s > 0).sum(); best = None
        for z in ZONES:
            n = np.isin(s, list(z)).sum()
            if n >= 0.25 * nz and (best is None or n > best[0]): best = (n, z)
        return best[1] if best else None
    VREEMD = set(A.get('stip_vreemd', []))
    for y, x in zip(*np.nonzero(binnen)):
        v = f1[y, x]
        if OOGVAK[y, x]: continue
        z = zone_van(y, x)
        if z is None: continue
        if v in DONKER:
            bu = [f1[y + a, x + b] for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and binnen[y + a, x + b]]
            if not any(u in DONKER for u in bu):
                s_ = [u for u in SM[y, x] if u in z]; w, n = np.unique(s_, return_counts=True); f1[y, x] = int(w[n.argmax()])
                LOG.append(f'losse stip ({x},{y}): {v} -> {f1[y, x]} (donker in front {donker_deel(y, x):.2f}, geen donkere buur)')
        elif v in VREEMD and v not in z:
            s_ = SM[y, x]; n1 = (s_ == v).sum(); w, n = np.unique([u for u in s_ if u in z], return_counts=True)
            if len(n) and n.max() >= n1:
                f1[y, x] = int(w[n.argmax()]); LOG.append(f'vreemde stip ({x},{y}): {v} -> {f1[y, x]} (front: {n.max()} zone tegen {n1})')

    OI = A.get('oog_index')
    OOG = np.isin(f1, OI) if OI is not None else (OOGVAK & (f1 > 0))
    # 4. omtrek
    def herlijn(c):
        c = c.copy(); mm = c > 0; e = rand(mm)
        for y, x in zip(*np.nonzero(mm & ~e & (c == 15))):
            lm = licht_meerderheid(y, x)
            if lm is not None and donker_deel(y, x) < DREMPEL: c[y, x] = lm
        c[e] = 15; return c
    def score(c):
        r, t = hk.maat(c); return r - t / 200
    lo, hi = A.get('omtrek_dekking', [0.2, 0.6])
    best = f1.copy(); s0 = score(best); start = hk.maat(best)
    for ronde in range(A.get('omtrek_rondes', 4)):
        verbeterd = False; mm = best > 0
        kand = [(y, x) for y in range(32) for x in range(32) if lo <= dek[y, x] <= hi and
                (rand(mm)[y, x] or (not mm[y, x] and ndimage.binary_dilation(mm)[y, x]))]
        for y, x in kand:
            c = best.copy()
            c[y, x] = 0 if c[y, x] else 15
            lab, n = ndimage.label(c > 0)
            if n != 1: continue
            m2 = c > 0; nb = ndimage.convolve(m2.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode='constant')
            if (m2 & (nb <= 1)).any(): continue
            if (OOG & rand(m2)).any(): continue
            c = herlijn(c); s = score(c)
            if s < s0 - 1e-9:
                LOG.append(f'omtrek ({x},{y}): {"weg" if best[y, x] else "erbij"} (dekking front {dek[y, x]:.2f}); recht/trapjes {hk.maat(best)[0]:.2f}/{hk.maat(best)[1]:.0f} -> {hk.maat(c)[0]:.2f}/{hk.maat(c)[1]:.0f}')
                best, s0, verbeterd = c, s, True
        if not verbeterd: break
    f1 = best

    # 5. pixelfixes
    fp = A.get('fixes', 'fixes.json'); fp = fp if os.path.isabs(fp) else (CD + '/' + fp if os.path.exists(CD + '/' + fp) else R + fp)
    FIXES = json.load(open(fp)) if os.path.exists(fp) else []
    for x, y, v, reden in [f[:4] for f in FIXES if len(f) == 4]:
        LOG.append(f'pixelfix ({x},{y}): {f1[y, x]} -> {v}: {reden}'); f1[y, x] = v
    f1 = herlijn(f1).astype(np.uint8)

    # 6. binnenomlijning
    B = A.get('binnen')
    if B:
        BYi, BXi = blok(BY), blok(BX); nieuw = []
        rgb = np.array(Image.open(R + cfg['front']).convert('RGBA'))[:64]
        for deel in B.get('delen', []):
            if 'cirkel' in deel:
                CX, CY, CR = deel['cirkel']; inc = (np.hypot(BYi - CY, BXi - CX) <= CR + 0.5).mean(2)
            else:
                kl = np.zeros(rgb.shape[:2], bool)
                for s_ in deel['kleuren']: kl |= (rgb[..., :3] == [int(v) for v in s_.split(',')]).all(2) & (rgb[..., 3] > 0)
                yy_ = np.clip(np.floor(BYi).astype(int), 0, 63); xx_ = np.clip(np.floor(BXi).astype(int), 0, rgb.shape[1] - 1)
                inc = kl[yy_, xx_].mean(2)
            DEEL = plaats(inc, 0.0); dl = (DEEL >= 0.5) & (f1 > 0)
            rand_ = rand(f1 > 0)
            for y, x in zip(*np.nonzero((f1 > 0) & ~dl & ~rand_ & (f1 != 15))):
                if not any(dl[y + a, x + b] for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))): continue
                if sum(f1[y + a, x + b] == 15 and rand_[y + a, x + b] for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))) >= 2: continue
                if OOG[y, x]: continue
                nieuw.append((x, y, 15, deel.get('reden', 'binnenomlijning langs het deel (front)')))
        OL = B.get('ooglid')
        if OL:
            oog = np.isin(f1, OI) if OI is not None else (OOGVAK & np.isin(f1, list(DONKER)))
            for y, x in zip(*np.nonzero(oog)):
                if f1[y - 1, x] != 0 and f1[y - 1, x] != 15 and not oog[y - 1, x]: nieuw.append((x, y - 1, OL.get('kleur', 14), 'ooglid boven het oog'))
        for x, y, v, w in dict(((x, y), (x, y, v, w)) for x, y, v, w in nieuw).values():
            LOG.append(f'binnenomlijning ({x},{y}): {f1[y, x]} -> {v} ({w})'); f1[y, x] = v
    for x, y, v, reden, _ in [f for f in FIXES if len(f) == 5]:
        LOG.append(f'pixelfix ({x},{y}): {f1[y, x]} -> {v}: {reden}'); f1[y, x] = v

    # 7. frame 2 + opslaan
    f2 = frame2.maak(f1)
    im = Image.fromarray(np.vstack([f1, f2]), 'P'); im.putpalette(IP.astype(int).flatten().tolist() + [0] * 720); im.save(U + 'icon.png', transparency=0)
    fr = [im.crop((0, 0, 32, 32)).convert('RGBA'), im.crop((0, 32, 32, 64)).convert('RGBA')]
    fr = [f.resize((128, 128), Image.NEAREST) for f in fr]
    fr[0].save(U + 'icon_anim.gif', save_all=True, append_images=[fr[1]], duration=A.get('gif_ms', 250), loop=0, disposal=2)
    # 8. icoon_check
    # icoon_check.py leest de front als indexbeeld; een RGBA-front gaat er als masker in (alleen hoogte/pose)
    fm = np.array(Image.open(R + cfg['front']).convert('RGBA'))[..., 3] > 0
    Image.fromarray(fm.astype(np.uint8), 'P').save(U + 'basis/front_masker.png')
    chk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/icoon_check.py', U + 'icon.png', U + 'basis/front_masker.png'], cwd=R, capture_output=True, text=True).stdout
    basisrap = open(U + 'basis/rapport.txt').read().split('\n\nicoon_check.py')[0]
    rap = (f"{cfg.get('soort', '?')}: route F (route_f.py, recept Cryomet um2). Niets getekend, geen Gemini.\n"
           f"Config: {os.path.relpath(cfg_pad, R)}\nPalet pal{PAL}: {kc['pal_reden']}\n"
           f"Start recht/trapjes {start[0]:.2f}/{start[1]:.0f}, eind {hk.maat(f1)[0]:.2f}/{hk.maat(f1)[1]:.0f}\n\n"
           '--- basis (onderzoek_um1.py) ---\n' + basisrap +
           '\n\n--- afwerking (gemeten tegen de front of gelogde pixelfix) ---\n  ' + '\n  '.join(LOG) +
           f'\n\nTotaal: {len(LOG)} pixels gewijzigd t.o.v. de basis\n\nicoon_check.py:\n' + chk)
    open(U + 'rapport.txt', 'w').write(rap)
    return U, rap, f1


if __name__ == '__main__':
    U, rap, f1 = draai(sys.argv[1]); print(rap)
    for y in range(32):
        r = ''.join('.' if f1[y, x] == 0 else format(f1[y, x], 'x') for x in range(32))
        if r.strip('.'): print(f'{y:2d} {r}')
