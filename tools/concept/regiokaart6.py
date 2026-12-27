"""Regiokaart v6 (voorstel Claude, 26 dec): v5 met een veel grotere jungle, minder woestijn en meer lussen.
Gebruikt het land en de tekenstijl van regiokaart5.py; alleen biomen, plaatsen, routes en legenda verschillen.
Regel van de Hoenn-kaart (Jordi, 27 dec: iconen "wat druk", gele vlakken "was op de Hoenn map niet toch?"): alleen steden en
dorpen een icoon, elke route een gewone doorlopende baan, jungle als vlekken in plaats van stippen. Met --plekken erbij: ook elke plek een icoon.
python3 tools/concept/regiokaart6.py [--plekken] -> docs/concept/regiokaart6_namen.png + telling van lussen en doodlopende plekken."""
import re
s = open('tools/concept/regiokaart5.py').read()
def ruil(a, b, n=1):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, n)
# ---- minder woestijn, en een jungle die je ziet
ruil("(cx > 11.5) & (cx < 28) & (cy < ridge - 0.9", "(cx > 11.5) & (cx < 28) & (cy < ridge - 1.6")
ruil("(cy < ridge + 2.4 + (pn - 0.5) * 5)", "(cy < ridge + 1.0 + (pn - 0.5) * 5)")
ruil("# ---------- plaatsen (vakco", """jx, jy = xs / 8, ys / 8
jr = (value_noise(501, 12) - .5) * 1.6 + (value_noise(502, 5) - .5) * .8
jungle = land & (biome == 0) & ~water_in & (((jx > 8.2) & (jy > 8.8 + jr) & (jy < 15)) | ((jx > 19) & (jy > 7.6 + jr))) & (dsea > 2) & ~((jx < 10.5) & (jy > 11.8)) & ~((jx > 24.8) & (jy < 9))
vlek = value_noise(511, 9) * .6 + value_noise(512, 4) * .4
img[jungle] = GREEN[0]
img[jungle & (vlek > .56)] = GREEN[1]
# ---------- plaatsen (vakco""")
# ---- plaatsen
ruil("    ('Cactuswoestijn', 7, 7, 'spot', 'R', ''),\n", "")
ruil("('Kloven', 7, 10, 'spot', 'B', '')", "('Groene kloof', 7, 10, 'spot', 'A', '')")
ruil("('Wolken*', 15, 10, 'spot', 'B', '')", "('Wolken*', 17, 8, 'spot', 'R', '')")
ruil("('Verdronken woud', 21, 10, 'spot', 'A', '')", "('Verdronken woud', 21, 10, 'spot', 'L', '')")
ruil("('Spooktrein*', 12, 11, 'spot', 'R', '')", "('Spooktrein*', 11, 11, 'spot', 'R', '')")
ruil("('Diepe jungle', 18, 11, 'town', 'R', '8'),", """('Diepe jungle', 18, 11, 'town', 'A', '8'),
    ('Kruinwoud', 23, 9, 'spot', 'R', ''), ('Lianenkloof', 9, 11, 'spot', 'A', ''), ('Nachtwoud', 13, 10, 'spot', 'A', ''),
    ('Oerwouddorp', 15, 10, 'town', 'A', ''), ('Mierenheuvels', 16, 11, 'spot', 'B', ''), ('Zwartwaterkreek', 20, 11, 'spot', 'R', ''),
    ('Overwoekerde stad', 22, 13, 'spot', 'B', ''), ('Reuzenwortels', 23, 12, 'spot', 'R', ''), ('Vlindervallei', 25, 10, 'spot', 'B', ''),""")
ruil("('Sneeuwbergen', 16, 8, 'town', 'R', '2')", "('Sneeuwbergen', 16, 8, 'town', 'L', '2')")
ruil("('Startstad', 13, 7, 'cityh', 'B', '')", "('Startstad', 13, 7, 'cityh', 'L', '')")
ruil("('Strandstad', 15, 12, 'cityv', 'R', '6')", "('Strandstad', 15, 12, 'cityv', 'L', '6')")
# ---- routes: hoofdroutes zoals v5, met een jungle ertussen
ruil("[(7, 5), (7, 6)], [(7, 8), (7, 9)],", "[(7, 5), (7, 9)],")
ruil("[(14, 8), (14, 9), (16, 9)], [(16, 10), (16, 11), (17, 11)],", "[(14, 8), (14, 10)],")
ruil("[(16, 9), (16, 9)], [(15, 9), (15, 9)],", "")
ruil("SEAROUTES = [", """OPTIES = [[(7, 11), (8, 11)], [(10, 11), (10, 11)], [(12, 10), (12, 10)], [(14, 10), (14, 10)], [(16, 10), (16, 10)], [(17, 11), (17, 11)], [(19, 11), (19, 11)],
          [(20, 12), (20, 13), (21, 13)], [(22, 12), (22, 12)], [(23, 13), (23, 13)], [(23, 10), (23, 11)], [(22, 10), (22, 10)], [(24, 8), (24, 9)], [(24, 12), (25, 12), (25, 11)], [(25, 9), (25, 9)],
          [(16, 12), (16, 12)], [(8, 4), (8, 6)], [(5, 10), (5, 11)], [(13, 5), (13, 6)], [(17, 7), (17, 7)], [(18, 7), (18, 7)]]
SEAROUTES = [""")
ruil("for r_ in ROUTES:\n    path(*r_)", "for r_ in ROUTES:\n    path(*r_)\nfor r_ in OPTIES:\n    path(*r_)")
import sys
if '--plekken' not in sys.argv:
    # geen icoon voor plekken: de route loopt er gewoon door, de naam staat klein in de versie met namen
    ruil("route = np.zeros((H, W), bool)", "VANZELF = 'Galápagos|Kruinwoud|Lianenkloof|Nachtwoud|Mierenheuvels|Zwartwaterkreek|Overwoekerde stad|Reuzenwortels|Vlindervallei|Wolken*|Fairy wereld*|Tafelberg|Kratervallei|Verdronken woud|Hoog meer|Glitch city*|Spooktrein*|Sneeuwtoppen'.split('|')\nPLEKKEN = [p for p in PLACES if p[3] == 'spot']\nroute = np.zeros((H, W), bool)")
    ruil("for r_ in ROUTES:", "for p in PLEKKEN:\n    if p[0] not in VANZELF: route[p[2], p[1]] = True\nfor r_ in ROUTES:")
    ruil("for r_ in OPTIES:\n    path(*r_)", "for r_ in [[(16, 10), (16, 11), (17, 11)], [(15, 5), (15, 5)], [(16, 5), (16, 5)]]:\n    path(*r_)")   # bos, grotten en optionele wegen blijven landschap
    ruil("ICONS[kind]):\n        for c, tile", "ICONS[kind] if kind != 'spot' else []):\n        for c, tile")
    ruil("dr.text((tx, ty), name, font=font, fill=(255, 255, 255)", "dr.text((tx, ty), name, font=font if kind != 'spot' else small, fill=(255, 255, 255) if kind != 'spot' else (214, 226, 240)")
ruil("regiokaart5.png'", "regiokaart6.png'"); s = s.replace("canvas.save('docs/concept/regiokaart5_namen.png')", "canvas.save('docs/concept/regiokaart6_namen.png')")
a = s.index("cols = [\n"); b = s.index("for ci, col in enumerate(cols):")
s = s[:a] + '''cols = [
    [('Regiokaart v6 – VOORSTEL Claude, 26 dec', head), ('v5 met grotere jungle, minder woestijn, meer lussen', small), ('', small),
     ('Oranje: doorgaande weg   Blauw: water/boot', small), ('Optionele wegen: niet getekend, zoals grotten in Hoenn', small),
     ('Icoon: stad of dorp   Alleen naam: plek zonder icoon', small), ('Donkergroen: jungle', small), ('* = plek nog onbepaald', small), ('', small),
     ('Alle nieuwe namen zijn werktitels.', small)],
    [('De jungle: vier ingangen', head), ('West: Groene kloof, Lianenkloof (na gym 4)', small), ('Noord: Jungle-afdaling vanaf Startstad', small),
     ('Zuid: Mierenheuvels vanaf Strandstad (gym 6)', small), ('Oost: Verdronken woud / Kruinwoud (gym 7)', small), ('', small),
     ('Van buiten naar binnen: het hart is gym 8', small), ('(Diepe jungle), je komt er steeds dichterbij.', small)],
    [('Nieuwe lussen buiten de jungle', head), ('Rode lagune – Kratervallei (stoomgrot)', small), ('Startstad – Hoog meer (onder de stad door)', small),
     ('Wijnvallei – Havenstad (rivier af)', small), ('Kleurenberg – Wolken – Ruïnestad', small), ('Lianenkloof – Spooktrein', small), ('', small),
     ('Weg of samengevoegd: Cactuswoestijn;', small), ('Kloven worden groen.', small)],
]
''' + s[b:]
exec(compile(s, 'regiokaart6', 'exec'))
# ---- telling: hoeveel lussen en doodlopende plekken (huidig = de gebouwde wereld, voorstel = met de nieuwe plekken)
import json, glob, collections
def wereld():
    M = {j['id']: j for j in (json.load(open(p)) for p in glob.glob('data/maps/*/map.json'))}; G = collections.defaultdict(set)
    for i, j in M.items():
        if j['map_type'] == 'MAP_TYPE_INDOOR': continue
        for d in [w['dest_map'] for w in j['warp_events'] or []] + [c['map'] for c in j['connections'] or []]:
            if d in M and M[d]['map_type'] != 'MAP_TYPE_INDOOR' and d != i: G[i[4:]].add(d[4:])
    z = ['START_TOWN']
    for a in z: z += [b for b in sorted(G[a]) if b not in z]
    return {tuple(sorted((a, b))) for a in z for b in G[a]}
def tel(n, E):
    V = collections.Counter(x for e in E for x in e); print(f'{n}: {len(V)} plekken, {len(E)} verbindingen, {len(E) - len(V) + 1} lussen, {sum(v == 1 for v in V.values())} doodlopend')
NIEUW = """KLOVEN-LIANENKLOOF LIANENKLOOF-SPOOKTUNNEL LIANENKLOOF-OERWOUDDORP SCHROOTHOOP-NACHTWOUD NACHTWOUD-OERWOUDDORP OERWOUDDORP-JUNGLEAFDALING3 OERWOUDDORP-MIERENHEUVELS
MIERENHEUVELS-STRANDSTAD MIERENHEUVELS-DIEPEJUNGLE DIEPEJUNGLE-ZWARTWATERKREEK ZWARTWATERKREEK-OVERWOEKERDE_STAD OVERWOEKERDE_STAD-REUZENWORTELS REUZENWORTELS-KRUINWOUD REUZENWORTELS-VLINDERVALLEI
VLINDERVALLEI-RIVIERROUTE ZWAMMENRIJK-ZWARTWATERKREEK KRUINEN-OERWOUDKRUINEN OERWOUDKRUINEN-OERWOUDDORP LAGUNEGROT-KRATERGROT START_TOWN-ONDERSTROOM ONDERSTROOM-HOOGMEER WIJNVALLEI-WIJNRIVIER WIJNRIVIER-HAVENSTAD2
KLEURENBERG-WOLKEN WOLKEN-RUINESTAD VERLATEN_RUINES-PSYCHICTEMPEL WOESTIJNDORP-KLOVEN""".split()
E = wereld(); tel('nu', E); tel('voorstel', {e for e in E if 'CACTUSWOESTIJN' not in e} | {tuple(sorted(e.split('-'))) for e in NIEUW} | {('KLOVEN', 'SNEEUWTOPPEN')})
