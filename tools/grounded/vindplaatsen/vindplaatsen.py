#!/usr/bin/env python3
"""Verdeelt alle Pokémon over Sielo: soorten.txt (leefgebied, fase, kans) x plekken.txt (één regel per plek) -> wilde tabellen.

  python3 tools/grounded/vindplaatsen/vindplaatsen.py            # wild_encounters.json + docs/concept/VINDPLAATSEN.md
  python3 tools/grounded/vindplaatsen/vindplaatsen.py --proef    # alleen rekenen en melden, niets schrijven

Eén keer `make` moet gelukt zijn (types en evoluties komen uit src/pokemon.c, nooit uit dit bestand).
Eerst krijgt elke eerste fase een plek (zo vroeg en passend mogelijk), daarna worden de tabellen gevuld met wat er verder leeft.
Dezelfde invoer geeft altijd dezelfde uitkomst."""
import collections, glob, json, os, re, sys, zlib
HIER = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HIER, '..', '..', '..')
sys.path.insert(0, os.path.join(HIER, '..'))
import dex_check as dc
import trek

KANS = dict(g=0, o=1, z=2)
SLOTS = dict(l=12, s=5, v=8)
PROCENT = dict(l=[20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1], s=[60, 30, 5, 4, 1])
VIS = [0, 1, 2, 0, 3, 2, 4, 5, 6, 7]                       # welke soort in welk hengelslot: 2 old, 3 good, 5 super
HENGEL = [('Old Rod', [70, 30], 0), ('Good Rod', [60, 20, 20], 2), ('Super Rod', [40, 40, 15, 4, 1], 5)]
LAAT = 45                                                  # eindfases die pas vanaf dit level ontstaan komen niet in het wild voor
WAAR = dict(l='gras/grot', s='surfen', v='vissen')
VAST = [                                                   # (plek, waar, soort erin, kansklasse, soort eruit): ruil met de hand, de rest van Sielo blijft staan
    ('KUSTPAD', 'l', 'SWALOT', 0, 'SWELLOW'),              # Swalot bij Malos Aires
    ('SCHROOTHOOP', 'l', 'SCRAPSTACK', 1, 'GULPIN'),       # de Schroothoop is de plek van Scrapstack
    ('WATERVALROUTE', 'l', 'MUK_HOENN', 1, 'SWALOT')]
HAND = [                                                   # hele plek met de hand (volgorde = kans, zie PROCENT); de rest van Sielo blijft staan
    # Cloud Concourse, zone 2 en 3 (Jordi, 30 dec: "uiteindelijk donder wolken waar meer electric pokemon voor komen en de regionalm swablu")
    ('WOLKEN2', 'Wolken 2', 'lucht', 6, (45, 49), 8, 'SWABLU SWABLU_REGIONAL ALTARIA CASTFORM_NORMAL SKARMORY SPUTNOT EMOLGA ALTARIA_REGIONAL KILOWATTREL ORBIWATCH MINIOR_METEOR_RED DRAKLOAK'),
    ('WOLKEN3', 'Wolken 3 (donderwolken)', 'lucht', 6, (47, 50), 8, 'SWABLU_REGIONAL ALTARIA_REGIONAL EMOLGA KILOWATTREL MAGNETON CASTFORM_NORMAL PICAPAU SKARMORY ROTOM VIKAVOLT PYROWYRM DRAKLOAK')]
APART = collections.OrderedDict([                          # niet in het wild; plek is aan Jordi (verhaal, kaarten)
    ('Starters', 'PALPACA BANDOLINGO NOCTICUE'), ('Fossielen', 'PECKLITH GLYPTOT'), ('Static', 'HUACASA'),
    ('Legendaries', 'KUNTURAY PUMAKAY YAKURAY MAMALLPA REGIAQUA REGICOSMO MEW MEWTWO ZARUDE DEOXYS_NORMAL ARCEUS_NORMAL'),
    ('Evolutie op een plek, nog niet in de code', 'LANYMPH GNOMETROTTER_ROCK GNOMETROTTER_ICE GNOMETROTTER_GRASS')])


def regels(naam, n):
    for i, r in enumerate(open(os.path.join(HIER, naam), encoding='utf-8'), 1):
        if r.strip() and r[0] != '#':
            v = [x.strip() for x in r.rstrip('\n').split('|')]
            if len(v) != n:
                sys.exit(f'{naam}:{i}: {len(v)} velden in plaats van {n}')
            yield v


def soortdata():
    """soort -> dict(naam, types, evo=[(methode, waarde, doel, voorwaarden)]) uit de voorbewerkte C-code"""
    t = dc.preprocess(); t = t[t.index('const struct SpeciesInfo gSpeciesInfo[] ='):]
    uit = {}
    for m in re.finditer(r'^    \[SPECIES_(\w+)\] =(.*?)(?=^    \[SPECIES_|\Z)', t, re.S | re.M):
        b = m[2]; nm = re.search(r'\.speciesName = _\("(.*?)"\)', b); dex = re.search(r'\.natDexNum = NATIONAL_DEX_(\w+)', b)
        ty = re.search(r'\.types = \{([^}]*)\}', b); evo = []
        e = re.search(r'\.evolutions = \(const struct Evolution\[\]\) \{(.*?)\{ 0xFFFF \}', b, re.S)
        for x in re.finditer(r'\{\s*EVO_(\w+),\s*(\w+),\s*SPECIES_(\w+)(.*?)(?=\{\s*EVO_|\Z)', e[1] if e else '', re.S):
            evo.append((x[1], x[2], x[3], [[y.strip() for y in c.split(',')] for c in re.findall(r'\{\s*(IF_[^}]*)\}', x[4])]))
        if nm and m[1] not in ('NONE', 'EGG'):
            types = list(dict.fromkeys(z.title() for z in re.findall(r'TYPE_(\w+)', ty[1]))) if ty else []
            uit[m[1]] = dict(naam=nm[1], types=types, evo=evo, dex=dex[1] if dex else '')
    for k in ('MAGNEMITE', 'MAGNETON'):                    # typeregel met een macro; zelfde types als Magnezone
        if k in uit and not [z for z in uit[k]['types'] if z != 'None']:
            uit[k]['types'] = uit['MAGNEZONE']['types']
    return uit


def toon(k, D):
    n = D[k]['naam']; rest = k
    if n in ('Deerling', 'Sawsbuck'): return n             # vorm van het seizoen
    vorm = dict(ALOLA='Alola', GALAR='Galar', HOENN='Hoenn', REGIONAL='regional', GAUCHO='regional')
    d = re.sub(r'[^A-Z0-9]', '', n.upper().replace('É', 'E').replace('È', 'E')); s = k.split('_'); over = []
    for deel in s:
        if d.startswith(re.sub(r'[^A-Z0-9]', '', deel)) and not over: d = d[len(deel):]
        else: over.append(deel)
    o = '_'.join(over)
    stil = ('NORMAL', 'DISGUISED', 'ICE', 'ZERO', 'CHEST', 'COUNTERFEIT', 'UNREMARKABLE', 'ICY_SNOW')
    if not o or (o in stil and not k.startswith('GNOMETROTTER')): return n
    return f"{n} ({vorm.get(o, o.replace('_', ' ').title())})"


def verdeel(D, nieuw_evo):
    S = collections.OrderedDict(); P = []
    for k, geb, fase, kans, hoe, reden in regels('soorten.txt', 6):
        if k not in D: sys.exit(f'soorten.txt: {k} bestaat niet of staat uit')
        if k in S: sys.exit(f'soorten.txt: {k} staat er twee keer in')
        S[k] = dict(geb=[g.strip() for g in geb.split(',')], fase=int(fase), kans=KANS[kans], hoe=hoe, reden=reden)
    for k, naam, geb, fase, lv, *aan in regels('plekken.txt', 8):
        a, b = map(int, lv.split('-'))
        P.append(dict(k=k, naam=naam, geb=[g.strip() for g in geb.split(',')], fase=int(fase), lv=(a, b),
                      aan={m: int(x) for m, x in zip('lsv', aan) if x != '-'}))
    bekend = {g.strip('~') for p in P for g in p['geb']}
    for k, s in S.items():
        for g in s['geb']:
            if g not in bekend: print(f'LET OP: leefgebied "{g}" van {k} heeft geen enkele plek')
    tab = {(i, m): [] for i, p in enumerate(P) for m in p['aan']}       # [(soort, kansklasse)]
    fam = {}

    def past(s, p, m):
        """hoe slecht een plek past (0 = precies goed, None = leeft er niet)"""
        r = [(s['geb'].index(g.strip('~')), j) for j, g in enumerate(p['geb']) if g.strip('~') in s['geb'] and (m != 'l' or g[0] != '~')]
        return min(min(i, 3) * 1.2 + j * 1.5 for i, j in r) if r else None

    # ---- stadia die gewoon op level ontstaan mogen later zelf in het wild voorkomen
    stad = []
    for k, s in S.items():
        rij = [(k, 0, 0)]; gezien = {k}
        while rij:
            x, minlv, diep = rij.pop(0); fam[x] = k
            volgend = [(z, int(w)) for me, w, z, c in D[x]['evo'] if me == 'LEVEL' and w.isdigit() and int(w) > 0 and z in D
                       and z not in nieuw_evo and int(w) < LAAT and not any(q[0] in ('IF_SPECIES_IN_PARTY', 'IF_KNOWS_MOVE_TYPE', 'IF_WEATHER', 'IF_TYPE_IN_PARTY') for q in c)]
            stad.append((x, k, minlv, diep, min([w for _, w in volgend], default=999)))
            for z, w in volgend:
                if z not in gezien: gezien.add(z); rij.append((z, w, diep + 1))

    # ---- 1: elke eerste fase één plek (toewijzing met verschuiven, goedkoopste keuze eerst)
    keus = {}
    for k, s in S.items():
        evo1 = min([e for x, r, _, d, e in stad if x == k]); o = []
        for (i, m), _ in tab.items():
            p = P[i]; h = past(s, p, m)
            if m in s['hoe'] and h is not None and p['fase'] >= s['fase']:
                o.append((h + 3 * (p['fase'] - s['fase']) + (1.5 if p['lv'][0] > evo1 + 8 else 0) + .7 * s['hoe'].index(m) + zlib.crc32(f"{k}{p['k']}".encode()) % 100 / 400, i, m))
        keus[k] = sorted(o)
    bezet = collections.defaultdict(list)

    def zet(k, gehad):
        for _, i, m in keus[k]:
            if (i, m) in gehad: continue
            gehad.add((i, m))
            if len(bezet[i, m]) < SLOTS[m]: bezet[i, m].append(k); return True
        gehad2 = set(gehad)
        for _, i, m in keus[k]:
            for z in list(bezet[i, m]):
                if (z, i, m) in gehad2: continue
                gehad2.add((z, i, m))
                for _, i2, m2 in keus[z]:
                    if len(bezet[i2, m2]) < SLOTS[m2]:
                        bezet[i, m].remove(z); bezet[i2, m2].append(z); bezet[i, m].append(k); return True
        return False
    kwijt = [k for k in sorted(S, key=lambda k: (len(keus[k]), S[k]['fase'], k)) if not zet(k, set())]
    # ruilen zolang de som lager wordt: eerst vroeg en passend, dan pas toeval
    prijs = {k: {(i, m): c for c, i, m in o} for k, o in keus.items()}; beter = True
    while beter:
        beter = False
        for a in list(bezet):
            for k in list(bezet[a]):
                for c, i, m in keus[k]:
                    b = (i, m)
                    if c >= prijs[k][a] - 1e-9: break
                    if len(bezet[b]) < SLOTS[m]: bezet[a].remove(k); bezet[b].append(k); beter = True; break
                    r = [(c + prijs[z][a] - prijs[k][a] - prijs[z][b], z) for z in bezet[b] if a in prijs[z]]
                    if r and min(r)[0] < -1e-9:
                        z = min(r)[1]; bezet[a].remove(k); bezet[b].remove(z); bezet[a].append(z); bezet[b].append(k); beter = True; break
    teller = collections.Counter(); famteller = collections.Counter()
    for a, l in bezet.items():
        for k in l: tab[a].append((k, S[k]['kans'])); teller[k] += 1; famteller[k] += 1

    # ---- 2: de rest vullen
    for ronde in range(12):
        for (i, m), t in tab.items():
            if len(t) >= SLOTS[m]: continue
            p = P[i]; best = None; heeft = {x for x, _ in t}; fams = collections.Counter(fam[x] for x in heeft)
            g = sum(1 for _, q in t if q == 0); z = sum(1 for _, q in t if q == 2)
            for x, r, minlv, diep, volgend in stad:
                s = S[r]; h = past(s, p, m)
                if x in heeft or h is None or m not in s['hoe'] or p['fase'] < s['fase'] or minlv > p['lv'][0] or fams[r] > 1: continue
                q = min(2, s['kans'] + (1 if diep >= 2 else 0))
                w = 6 - h - 1.3 * teller[x] - .5 * famteller[r] - 3.5 * fams[r] - (2.2 if p['lv'][0] > volgend + 6 else 0) - .15 * (p['fase'] - s['fase'])
                w += (1.2 if q == 0 and g < SLOTS[m] // 3 else 0) - (3 if q == 2 and z >= SLOTS[m] // 4 else 0)
                w += zlib.crc32(f"{x}{p['k']}{m}".encode()) % 100 / 200
                if best is None or w > best[0]: best = (w, x, r, q)
            if best: t.append((best[1], best[3])); teller[best[1]] += 1; famteller[best[2]] += 1
    # ---- 3: ruilen met de hand
    for plek, m, erin, q, eruit in VAST:
        i = next(j for j, p in enumerate(P) if p['k'] == plek); t = tab[i, m]; nu = [x for x, _ in t]
        if erin in nu or eruit not in nu or eruit in bezet[i, m]: print(f'LET OP: ruil {erin}/{eruit} op {plek} past niet meer'); continue
        t[nu.index(eruit)] = (erin, q); teller[eruit] -= 1; teller[erin] += 1
    diepte = {x: d for x, _, _, d, _ in stad}
    for a in tab:
        tab[a] = [x for x, q in sorted(tab[a], key=lambda e: (e[1], diepte[e[0]] if e[1] else 0, zlib.crc32((e[0] + P[a[0]]['k']).encode())))]
        if a[1] == 'v' and 'MAGIKARP' in tab[a]: tab[a].remove('MAGIKARP'); tab[a].insert(0, 'MAGIKARP')
    return S, P, tab, kwijt, fam


def json_uit(P, tab):
    pad = os.path.join(REPO, 'src/data/wild_encounters.json'); j = json.load(open(pad, encoding='utf-8'))
    E = j['wild_encounter_groups'][0]['encounters']; E[:] = [e for e in E if not e['base_label'].startswith('gSielo')]
    kaarten = {json.load(open(f, encoding='utf-8'))['id']: os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(REPO, 'data/maps/*/map.json'))}
    for i, p in enumerate(P):
        if 'MAP_' + p['k'] not in kaarten:
            print(f"LET OP: kaart MAP_{p['k']} bestaat niet (meer); overgeslagen"); continue
        lo, hi = p['lv']; mid = (lo + hi + 1) // 2; e = dict(map='MAP_' + p['k'], base_label='gSielo' + kaarten['MAP_' + p['k']])
        for m, veld in (('l', 'land_mons'), ('s', 'water_mons'), ('v', 'fishing_mons')):
            t = tab.get((i, m))
            if not t: continue
            rij = [VIS[n] % len(t) if VIS[n] >= len(t) else VIS[n] for n in range(10)] if m == 'v' else [n % len(t) for n in range(SLOTS[m])]
            half = dict(l=4, s=2, v=5)[m]
            e[veld] = dict(encounter_rate=p['aan'][m], mons=[dict(min_level=lo if n < half else mid, max_level=mid if n < half else hi, species='SPECIES_' + t[x]) for n, x in enumerate(rij)])
        E.append(e)
    open(pad, 'w', encoding='utf-8').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def hoofd():
    D = soortdata(); namen = open(os.path.join(REPO, 'docs/concept/NAMEN.md'), encoding='utf-8').read()
    deel = re.search(r'^## Evolutions of existing.*?(?=^## )', namen, re.S | re.M)[0]
    eigen = {re.sub(r'[^A-Z]', '', n.upper()) for n in re.findall(r'^\| "(.*?)"', deel, re.M)}
    S, P, tab, kwijt, fam = verdeel(D, eigen)
    for t in tab.values():                                 # Deerling en Sawsbuck: de game geeft zelf de vorm van het seizoen
        t[:] = list(dict.fromkeys(re.sub(r'^(DEERLING|SAWSBUCK)_\w+', r'\1_SPRING', x) for x in t))
    for k, naam, geb, fase, lv, kans, soorten in HAND:
        w = next(i for i, p in enumerate(P) if p['k'] == 'WOLKEN') + int(k[-1]) - 1; l = soorten.split(); assert len(l) == SLOTS['l'] and all(x in D for x in l), k
        P.insert(w, dict(k=k, naam=naam, geb=[geb], fase=fase, lv=lv, aan=dict(l=kans)))
        tab = {(i + (i >= w), m): x for (i, m), x in tab.items()}; tab[w, 'l'] = l
    G, B, T, mis = trek.lees(P, tab, D)
    import verslag
    fouten = verslag.controle(D, S, P, tab, kwijt, APART, G)
    for f in mis: print('FOUT:', f)
    fouten += mis
    if '--proef' not in sys.argv:
        json_uit(P, tab); trek.schrijf(G, B, T); verslag.schrijf(D, S, P, tab, APART, toon, (G, B, T))
    return fouten


if __name__ == '__main__':
    sys.path.insert(0, HIER); sys.exit(1 if hoofd() else 0)
