"""Regiokaart v6 (voorstel Claude, 26 dec): v5 met een veel grotere jungle, minder woestijn en meer lussen.
Gebruikt het land en de tekenstijl van regiokaart5.py; alleen biomen, plaatsen, routes en legenda verschillen.
Regel van de Hoenn-kaart (Jordi, 27 dec: iconen "wat druk", gele vlakken "was op de Hoenn map niet toch?"): alleen steden en
dorpen een icoon, elke weg een gewone doorlopende baan met groen ertussen, jungle als vlekken.
python3 tools/concept/regiokaart6.py -> docs/concept/regiokaart/regiokaart6_namen.png + telling van lussen en doodlopende plekken."""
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
# ---- plaatsen (r3, 27 dec; Jordi: "elke weg moet getekend worden", "dorpjes en minder grote steden", "dan moeten er meer komen")
# cityh/cityv = stad, town = dorp of stadje, spot = plek zonder icoon (alleen een naam); alles op de weg
PLAATS = """
    ('Startstad', 13, 7, 'cityh', 'A', ''), ('Zoutvlakte', 9, 8, 'cityh', 'L', '1'), ('Sneeuwbergen', 16, 8, 'town', 'B', '2'), ('Woestijndorp', 6, 4, 'cityh', 'L', '3'),
    ('Ruïnestad', 18, 4, 'cityv', 'L', '4'), ('League', 20, 4, 'cityh', 'B', 'L'), ('Havenstad', 6, 12, 'cityh', 'B', '5'), ('Strandstad', 15, 12, 'cityv', 'L', '6'),
    ('Smeltkroes', 26, 6, 'cityh', 'A', '7'), ('Diepe jungle', 18, 11, 'town', 'A', '8'),
    ('Haven', 21, 2, 'town', 'A', ''), ('Galápagos', 20, 0, 'town', 'R', ''), ('Hoog meer', 15, 5, 'town', 'L', ''), ('Wijnvallei', 5, 9, 'town', 'A', ''), ('Meren', 3, 9, 'town', 'L', ''),
    ('Kloofdorp', 7, 9, 'town', 'R', ''), ('Waterval', 11, 12, 'town', 'B', ''), ('Oerwouddorp', 15, 10, 'town', 'A', ''), ('Koffiedorp', 23, 4, 'town', 'R', ''),
    ('Rivierdorp', 25, 10, 'town', 'R', ''), ('Vissersdorp', 25, 12, 'town', 'B', ''),
    ('Kratervallei', 7, 3, 'spot', 'A', ''), ('Stoomgrot', 8, 4, 'spot', 'R', ''), ('Rode lagune', 9, 6, 'spot', 'R', ''), ('Hoge pas', 11, 2, 'spot', 'A', ''), ('Onderstroom', 13, 4, 'spot', 'A', ''),
    ('Wolken*', 17, 6, 'spot', 'R', ''), ('Kleurenberg', 17, 7, 'spot', 'R', ''), ('Psychic tempel*', 19, 2, 'spot', 'A', ''), ('Verlaten ruïnes', 20, 3, 'spot', 'R', ''),
    ('Sneeuwtoppen', 4, 7, 'spot', 'A', ''), ('Gletsjer', 1, 10, 'spot', 'L', ''), ('Grotten', 4, 12, 'spot', 'B', ''), ('Wijnrivier', 5, 11, 'spot', 'R', ''),
    ('Schroothoop', 11, 10, 'spot', 'A', ''), ('Lianenkloof', 9, 11, 'spot', 'L', ''), ('Spooktrein*', 11, 11, 'spot', 'L', ''), ('Facility*', 8, 12, 'spot', 'B', ''), ('Krimpwereld*', 13, 13, 'spot', 'B', ''),
    ('Nachtwoud', 13, 10, 'spot', 'A', ''), ('Mierenheuvels', 15, 11, 'spot', 'L', ''), ('Glitch city*', 17, 13, 'spot', 'B', ''),
    ('Onweersmoeras', 25, 3, 'spot', 'A', ''), ('Fairy wereld*', 23, 6, 'spot', 'L', ''), ('Tafelberg', 24, 7, 'spot', 'B', ''), ('Kruinwoud', 23, 9, 'spot', 'R', ''),
    ('Verdronken woud', 20, 10, 'spot', 'A', ''), ('Zwartwaterkreek', 20, 12, 'spot', 'A', ''), ('Overwoekerde stad', 20, 13, 'spot', 'R', ''), ('Reuzenwortels', 22, 11, 'spot', 'R', ''), ('Vlindervallei', 25, 11, 'spot', 'R', ''),
"""
# namen: docs/concept/LOCATIENAMEN.md (hierboven staan de werktitels; wat nog geen naam heeft, houdt zijn werktitel)
import re
NAMEN = {w: n for n, w in re.findall(r'^\| \*\*(.+?)\*\*[^|]*\| ([^|(]+?) (?:\([^|]*)?\|', open('docs/concept/LOCATIENAMEN.md', encoding='utf-8').read(), re.M)}
NAMEN.update({'Waterval': NAMEN['Watervalstad'], 'Spooktrein': NAMEN['Spooktunnel'], 'Grotten': NAMEN['Gletsjergrot']})   # zo heten ze op deze kaart
PLAATS = re.sub(r"\('([^'*]+)(\*?)'", lambda m: f"('{NAMEN.get(m[1], m[1])}{m[2]}'", PLAATS)
WEG = """
    [(7, 3), (10, 3), (10, 2), (12, 2), (12, 7), (11, 7), (11, 8)], [(8, 4), (8, 5)], [(7, 5), (9, 5), (9, 7)], [(7, 5), (7, 10)],
    [(4, 7), (7, 7)], [(4, 7), (4, 9)], [(1, 9), (7, 9)], [(1, 9), (1, 11), (4, 11), (4, 12), (5, 12)], [(7, 10), (15, 10)], [(10, 9), (10, 9)], [(9, 10), (9, 12)], [(11, 10), (11, 13)],
    [(8, 12), (11, 12)], [(11, 13), (14, 13)], [(16, 13), (18, 13)], [(13, 8), (13, 10)], [(15, 10), (15, 11)], [(15, 11), (18, 11)], [(18, 11), (18, 13)],
    [(13, 4), (15, 4), (15, 6), (14, 6)], [(16, 5), (17, 5)], [(17, 5), (17, 8)], [(15, 7), (15, 8)],
    [(18, 3), (18, 2), (25, 2), (25, 3), (26, 3), (26, 5)], [(20, 3), (20, 3)], [(19, 5), (19, 5)], [(23, 2), (23, 9)], [(24, 7), (25, 7)], [(25, 6), (25, 9)], [(25, 11), (25, 12)],
    [(18, 12), (25, 12)], [(22, 11), (22, 11)], [(20, 12), (20, 13)],
"""
def blok(kop, eind, inhoud):
    global s
    a = s.index(kop); b = s.index(eind, a); s = s[:a] + kop + inhoud + s[b:]
blok("PLACES = [", "\n]\n", PLAATS.rstrip()); blok("ROUTES = [", "\n]\n", WEG.rstrip())
blok("SEALINES = [", "\nriver_route", "[(25, 10), (19, 10)], [(16, 14), (26, 14)], [(5, 10), (5, 11)], [(25, 13), (25, 13)]]")
ruil("river_route = np.zeros((H, W), bool)", "river_route = np.zeros((H, W), bool)\nriver_route[10, 19:25] = True; river_route[10:12, 5] = True   # bevaarbaar: verdronken woud en Wijnrivier")
ruil("ICONS[kind]):\n        for c, tile", "ICONS[kind] if kind != 'spot' else []):\n        for c, tile")
ruil("dr.text((tx, ty), name, font=font, fill=(255, 255, 255)", "dr.text((tx, ty), name, font=font if kind != 'spot' else small, fill=(255, 255, 255) if kind != 'spot' else (214, 226, 240)")
ruil("regiokaart5.png'", "regiokaart6.png'"); s = s.replace("canvas.save('docs/concept/regiokaart/regiokaart5_namen.png')", "canvas.save('docs/concept/regiokaart/regiokaart6_namen.png')")
a = s.index("cols = [\n"); b = s.index("for ci, col in enumerate(cols):")
s = s[:a] + '''cols = [
    [('Regiokaart v6 – VOORSTEL Claude, 27 dec (r3)', head), ('v5 met grotere jungle, minder woestijn, meer lussen', small), ('', small),
     ('Oranje: weg   Blauw: water/boot', small), ('Elke weg is getekend, ook de optionele', small),
     ('Rood: stad   Blauw: dorp   Alleen naam: plek', small), ('Donkergroen: jungle', small), ('* = plek nog onbepaald', small), ('', small),
     ('Nederlandse namen zijn nog werktitels.', small)],
    [('De jungle: vier ingangen', head), ('West: Groene kloof, Lianenkloof (na gym 4)', small), ('Noord: Liana Drop vanaf La Caltura', small),
     ('Zuid: Mierenheuvels vanaf Rio de Saudade (gym 6)', small), ('Oost: Igapó Forest / Canopia (gym 7)', small), ('', small),
     ('Van buiten naar binnen: het hart is gym 8', small), ('(Astrazonas), je komt er steeds dichterbij.', small)],
    [('Dorpen', head), ('Er al: Puerto Siesta', small), ('Heeft al huizen, wordt een dorp: Malbeca,', small), ('   Chocolago, Alto Bay, Islas Curiosas', small),
     ('Nieuw: Terrazul, Aguarriba, Copa Cabaña,', small), ('   Buenas Tazas, Mercanoa, Último Puerto', small), ('', small), ('21 steden en dorpen (Hoenn: 16)', small)],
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
NIEUW = """KLOVEN-LIANENKLOOF LIANENKLOOF-SPOOKTUNNEL LIANENKLOOF-KUSTPAD SCHROOTHOOP-NACHTWOUD NACHTWOUD-OERWOUDDORP OERWOUDDORP-JUNGLEAFDALING3 OERWOUDDORP-MIERENHEUVELS
MIERENHEUVELS-STRANDSTAD MIERENHEUVELS-DIEPEJUNGLE DIEPEJUNGLE-ZWARTWATERKREEK ZWARTWATERKREEK-OVERWOEKERDE_STAD OVERWOEKERDE_STAD-REUZENWORTELS REUZENWORTELS-VERDRONKENWOUD VISSERSDORP-REUZENWORTELS VISSERSDORP-VLINDERVALLEI DIEPEJUNGLE-STRANDROUTE
VLINDERVALLEI-RIVIERROUTE ZWAMMENRIJK-ZWARTWATERKREEK KRUINEN-OERWOUDKRUINEN OERWOUDKRUINEN-OERWOUDDORP LAGUNEGROT-KRATERGROT HOGEPAS-ONDERSTROOM ONDERSTROOM-HOOGMEER WIJNVALLEI-WIJNRIVIER WIJNRIVIER-HAVENSTAD2
KLEURENBERG-WOLKEN WOLKEN-RUINESTAD VERLATEN_RUINES-PSYCHICTEMPEL WOESTIJNDORP-KLOVEN""".split()
E = wereld(); tel('nu', E); tel('voorstel', {e for e in E if 'CACTUSWOESTIJN' not in e} | {tuple(sorted(e.split('-'))) for e in NIEUW} | {('KLOVEN', 'SNEEUWTOPPEN')})
