#!/usr/bin/env python3
"""Zet de regiokaart van Sielo (tools/concept/regiokaart5.py) in de game. Vanuit de repo-root: python3 tools/grounded/regiokaart_rom.py
Schrijft: graphics/pokenav/region_map/map.{png,pal,bin} (Town Map, Fly, PokéNav), graphics/pokedex/region_map.{png,pal,bin}
(gebied in de Pokédex), src/data/region_map/region_map_layout.h (welke plek hoort bij welk vak) en x/y/width/height in
region_map_sections.json. Een plek verplaatsen of toevoegen: PLEK hieronder (vakken van 8x8, x 0-27, y 0-14).
Grens van de GBA: 256 verschillende tegels zonder spiegelen; is het meer, dan voegt het script de minst zichtbare verschillen samen."""
import json, os, runpy, sys
import numpy as np
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
k5 = runpy.run_path('tools/concept/regiokaart5.py')
img, W, H = k5['img'], k5['W'], k5['H']
# Kleuren in de game (Jordi, 26 dec: "overbelicht", "dan kan de kaart toch ook donkerder"): elke kleur van v5 een tint donkerder;
# de iconen en de rails houden hun kleur. Routes hebben een eigen tabel, zodat ze afsteken tegen het zand.
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
TINT = {'9cd5ff': '84c6f7', 'a4b4ff': '8cadef', '4a9ce6': '398cd6', '2983e6': '2173ce', '007300': '006308', '39ac08': '319c08'
       , '62d500': '5ac608', 'acee31': '94de31', 'd5ff7b': 'c6ef6b', 'eee6ac': 'ded694', 'cdcd94': 'c6bd7b', 'f6eec5': 'e7dead'
       , 'ffffff': 'f7f7ff', 'cdcdcd': 'bdc6ce', 'fff6de': 'fff7d6'}
# Routes: fel oranjegeel zoals in Hoenn (Jordi over de bruine: "bijna poep achtig"), maar zonder de bleke tinten
ROUTE = {'e6a400': 'e69c00', 'eebd39': 'eea910', 'f6d552': 'f6b521', 'eee673': 'f6c639', 'eee6ac': 'ffd65a'}
oud, inroute = img.copy(), np.kron(k5['route'] | k5['sea_route'], np.ones((8, 8), bool))
icoon = np.zeros(img.shape[:2], bool)
for naam, x, y, soort, *_ in k5['PLACES']:
    b, h = (16 if soort == 'cityh' else 8), (16 if soort == 'cityv' else 8)
    icoon[y*8:y*8+h, x*8:x*8+b] = [[tuple(int(v) for v in p) in k5['ICONCOL'] for p in r] for r in img[y*8:y*8+h, x*8:x*8+b]]
for tabel, waar in ((TINT, ~icoon), (ROUTE, inroute & ~icoon)):
    for a, b in tabel.items(): img[(oud == hx(a)).all(2) & waar] = hx(b)
MAXT, EERSTE = 256, 113        # kleuren vanaf 113 (paletten 7-9; 112 blijft vrij)

def rij(x0, y0, x1, y1): return [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
# mapsec: (vakken waar de naam verschijnt, rechthoek x,y,b,h waarbinnen het spelericoon meeloopt)
PLEK = {
 'START_TOWN': (rij(13,7,14,7), (13,7,2,1)),
 'HOOGVLAKTE': (rij(11,7,12,7) + [(11,8)], (11,7,2,1)),
 'ZOUTVLAKTE': (rij(9,8,10,8), (9,8,2,1)),
 'SPOORROUTE': (rij(10,9,10,10), (10,9,1,2)),
 'SCHROOTHOOP': ([(11,10)], (11,10,1,1)),
 'SPOOKTUNNEL': (rij(11,11,12,11), (11,11,2,1)),
 'LAGUNEROUTE': ([(9,7)], (9,7,1,1)),
 'RODE_LAGUNE': ([(9,6)], (9,6,1,1)),
 'WOESTIJNROUTE': (rij(8,4,9,4) + [(9,5)], (8,4,2,1)),
 'WOESTIJNDORP': (rij(6,4,7,4), (6,4,2,1)),
 'KRATERVALLEI': ([(7,3)], (7,3,1,1)),
 'HOGE_PAS': (rij(8,3,10,3) + rij(10,2,12,2) + rij(12,3,12,6) + [(13,6)], (10,2,3,1)),
 'BERGROUTE': (rij(15,7,15,8), (15,7,1,2)),
 'SNEEUWBERGEN': ([(16,8)], (16,8,1,1)),
 'WOLKEN': ([(15,10)], (15,10,1,1)),
 'JUNGLE_AFDALING': ([(14,8)] + rij(14,9,16,9) + rij(16,10,16,11) + [(17,11)], (14,9,3,1)),
 'DIEPE_JUNGLE': ([(18,11)], (18,11,1,1)),
 'MEERROUTE': (rij(14,6,15,6), (14,6,2,1)),
 'HOOG_MEER': (rij(15,5,17,5), (15,5,3,1)),
 'RUINESTAD': (rij(18,4,18,5), (18,4,1,2)),
 'KLEURENBERG': (rij(17,6,17,7), (17,6,1,2)),
 'PSYCHIC_TEMPEL': ([(18,3)] + rij(18,2,20,2), (18,2,3,1)),
 'INKAPAD': ([(19,5)], (19,5,1,1)),
 'VERLATEN_RUINES': ([(20,3)], (20,3,1,1)),
 'LEAGUE': (rij(20,4,21,4), (20,4,2,1)),
 'CACTUSWOESTIJN': (rij(7,5,7,9), (7,5,1,5)),
 'SNEEUWTOPPEN': ([(4,7)], (4,7,1,1)),
 'KLOVEN': (rij(6,10,9,10), (6,10,4,1)),
 'KLOOFDORP': ([(6,9)], (6,9,1,1)),
 'WIJNVALLEI': ([(5,9)], (5,9,1,1)),
 'MEREN': (rij(3,10,4,10) + [(4,9)], (3,10,1,1)),
 'GLETSJER': (rij(1,10,2,10), (1,10,2,1)),
 'GLETSJERGROT': ([(4,12)], (4,12,1,1)),
 'KUSTPAD': (rij(1,11,4,11) + [(5,12)], (1,11,4,1)),
 'HAVENSTAD': (rij(6,12,7,12), (6,12,2,1)),
 'WATERVALROUTE': (rij(8,12,9,12), (8,12,2,1)),
 'WATERVALSTAD': ([(10,12)], (10,12,1,1)),
 'WATERVAL': ([(11,12)], (11,12,1,1)),
 'KRIMPWERELD': (rij(11,13,12,13), (11,13,2,1)),
 'STRANDROUTE': (rij(13,13,14,13), (13,13,2,1)),
 'STRANDSTAD': (rij(15,12,15,13), (15,12,1,2)),
 'ZEEROUTE': (rij(8,14,14,14), (8,14,7,1)),
 'GLITCH_CITY': (rij(16,13,18,13), (16,13,3,1)),
 'HAVEN': ([(21,2)], (21,2,1,1)),
 'GALAPAGOS': ([(20,0), (20,1), (21,1)], (20,0,1,1)),
 'NEVELWOUD': (rij(22,2,22,4) + [(23,4)], (22,4,2,1)),
 'FAIRY_WERELD': (rij(23,5,23,6), (23,5,1,2)),
 'ONWEERSMOERAS': ([(24,2)] + rij(24,3,25,3) + rij(26,3,26,5), (24,3,2,1)),
 'SMELTKROES': (rij(26,6,27,6), (26,6,2,1)),
 'TAFELBERG': ([(24,7)], (24,7,1,1)),
 'KRUINWOUD': ([(23,9)], (23,9,1,1)),                                 # voorstel, nog zonder icoon op de kaart
 'RIVIERROUTE': (rij(25,6,25,9) + rij(23,10,25,10), (23,10,3,1)),
 'RIVIERDORP': ([(22,10)], (22,10,1,1)),
 'VISSERSDORP': (rij(22,11,22,13), (22,13,1,1)),
 'KOFFIEDORP': ([(23,2)], (23,2,1,1)),
 'OERWOUDDORP': ([(15,11)], (15,11,1,1)),
 'VERDRONKEN_WOUD': (rij(19,10,21,10), (19,10,3,1)),
 # geen eigen vak: het spelericoon staat op de plek waar je naar binnen gaat (sRegionMap_SpecialPlaceLocations geeft de naam)
 'RUIMTE': ([], (15,10,1,1)),
 'ZWAMMENRIJK': ([], (15,9,1,1)),
}

# ---------- vakken ----------
vak = {}
for n, (cellen, (x, y, b, h)) in PLEK.items():
    for c in cellen:
        assert c not in vak, (c, n, vak.get(c))
        assert 0 <= c[0] < W and 0 <= c[1] < H, (n, c)
        vak[c] = n
    if cellen: assert set(rij(x, y, x + b - 1, y + h - 1)) <= set(cellen), ('rechthoek buiten de vakken', n)
getekend = {(x, y) for y in range(H) for x in range(W) if k5['route'][y, x] or k5['sea_route'][y, x]}
for naam, x, y, soort, *_ in k5['PLACES']:
    getekend |= {(x, y)} | ({(x + 1, y)} if soort == 'cityh' else set()) | ({(x, y + 1)} if soort == 'cityv' else set())
print('getekend zonder naam:', sorted(getekend - set(vak))); print('naam zonder tekening:', sorted((c, vak[c]) for c in set(vak) - getekend))
with open('src/data/region_map/region_map_layout.h', 'w') as f:
    f.write('// Gemaakt door tools/grounded/regiokaart_rom.py (tabel PLEK); niet met de hand wijzigen.\n'
            'static const mapsec_u8_t sRegionMap_MapSectionLayout[MAP_HEIGHT][MAP_WIDTH] = {\n')
    for y in range(H): f.write('    {' + ', '.join('MAPSEC_' + vak.get((x, y), 'NONE') for x in range(W)) + '},\n')
    f.write('};\n')
p = 'src/data/region_map/region_map_sections.json'
d = json.load(open(p)); ids = {s['id']: s for s in d['map_sections']}
for n, (_, r) in PLEK.items(): ids['MAPSEC_' + n].update(zip(('x', 'y', 'width', 'height'), r))
with open(p, 'w') as f: json.dump(d, f, indent=2, ensure_ascii=False); f.write('\n')

# ---------- tegels ----------
kl = sorted({tuple(int(v) for v in c) for c in img.reshape(-1, 3)}, key=sum); assert len(kl) <= 47
idx = {c: i + EERSTE for i, c in enumerate(kl)}
beeld = np.array([[idx[tuple(int(v) for v in c)] for c in r] for r in img], np.uint8)
RGB = np.zeros((256, 3)); RGB[EERSTE:EERSTE + len(kl)] = kl
zee = [idx[hx(TINT['%02x%02x%02x' % tuple(int(v) for v in c)])] for c in k5['SEA']]
zeet = np.array([[zee[y % 2]] * 8 for y in range(8)], np.uint8)
T = [zeet.tobytes()]; vast = {0}; kaart = np.zeros((H, W), int); lijst = {T[0]: 0}
for y in range(H):
    for x in range(W):
        t = beeld[y*8:y*8+8, x*8:x*8+8].tobytes()
        if t not in lijst: lijst[t] = len(T); T.append(t)
        kaart[y, x] = lijst[t]
voor = len(T)
for naam, x, y, soort, *_ in k5['PLACES']:                   # iconen nooit wijzigen
    vast |= {kaart[y, x]} | ({kaart[y, x + 1]} if soort == 'cityh' else set()) | ({kaart[y + 1, x]} if soort == 'cityv' else set())
rt = {kaart[y, x]: (bool(k5['route'][y, x]), bool(k5['sea_route'][y, x])) for y in range(H) for x in range(W)}
A = np.array([np.frombuffer(t, np.uint8) for t in T]); kleur = RGB[A]                      # n x 64 x 3
gew = np.array([(kaart == i).sum() for i in range(voor)], float)
kosten = np.stack([np.sqrt(((kleur - kleur[i]) ** 2).sum(2)).sum(1) for i in range(voor)])  # i vervangen door j
for i in range(voor):
    kosten[i, i] = np.inf
    if i in vast: kosten[i, :] = np.inf
    for j in range(voor):
        if rt.get(i) != rt.get(j, (False, False)) or j in vast and j: kosten[i, j] = np.inf    # routes blijven routes
        elif i not in vast: kosten[i, j] *= max(gew[i], 1)
naar = list(range(voor)); leeft = set(range(voor)); doel = set()
while len(leeft) > MAXT:
    i, j = np.unravel_index(np.argmin(kosten), kosten.shape); assert np.isfinite(kosten[i, j]), 'te veel tegels'
    naar[i] = j; leeft.discard(i); doel.add(j)
    kosten[i, :] = np.inf; kosten[:, i] = np.inf; kosten[j, :] = np.inf                   # j is een doel: blijft zoals hij is
over = sorted(leeft); nr = {t: n for n, t in enumerate(over)}
nieuw = np.array([[nr[naar[t]] for t in r] for r in kaart])
Z = A[over].reshape(-1, 8, 8)
na = np.block([[Z[nieuw[y, x]] for x in range(W)] for y in range(H)])
anders = na != beeld
print(f'tegels {voor} -> {len(over)}; {anders.sum()} van {anders.size} pixels anders ({anders.mean():.1%}) in {(kaart != np.array([[naar[t] for t in r] for r in kaart])).sum()} vakken; {len(kl)} kleuren')

vel = np.zeros((128, 128), np.uint8)
for n, t in enumerate(Z): vel[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8] = t
pal = [(0, 0, 0)] + kl + [(0, 0, 0)] * (47 - len(kl))
P = Image.fromarray(vel, 'P'); P.putpalette([v for c in [(0, 0, 0)] * 112 + pal + [(0, 0, 0)] * 96 for v in c])
groot = np.zeros((64, 64), np.uint8); groot[2:2 + H, 1:1 + W] = nieuw
klein = np.zeros((32, 32), '<u2'); klein[2:2 + H, 1:1 + W] = nieuw
for basis, tm in (('graphics/pokenav/region_map/map', groot), ('graphics/pokedex/region_map', klein)):
    P.save(basis + '.png', bits=8)
    open(basis + '.pal', 'w', newline='').write('JASC-PAL\r\n0100\r\n48\r\n' + ''.join('%d %d %d\r\n' % c for c in pal))
    open(basis + '.bin', 'wb').write(tm.tobytes())
if len(sys.argv) > 1:                                        # python3 ... <png>: boven v5, midden zoals in de game, onder de verschillen
    rgb = RGB[na].astype(np.uint8); v = np.where(anders[..., None], (255, 0, 255), rgb // 2 + 90).astype(np.uint8)
    q = np.concatenate([img, rgb, v], 0); Image.fromarray(q).resize((q.shape[1] * 4, q.shape[0] * 4), 0).save(sys.argv[1])
