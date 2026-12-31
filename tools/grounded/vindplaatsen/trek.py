"""Levend Sielo: leest trek.txt en maakt src/data/fu_ecologie.h (tabellen voor src/fu_ecologie.c). Wordt aangeroepen door vindplaatsen.py."""
import json, os
HIER = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HIER, '..', '..', '..')
SEIZOEN = dict(lente=1, zomer=2, herfst=4, winter=8)       # volgorde van enum SieloSeason
WEER = ('SNOW', 'FOG', 'RAIN', 'SANDSTORM', 'ASH')
GEBIED = dict(l='WILD_AREA_LAND', s='WILD_AREA_WATER', v='WILD_AREA_FISHING')


def lees(P, tab, D):
    lv = {p['k']: p['lv'] for p in P}; land = [p for p in P if 'l' in p['aan']]; niet = set(); G = []; B = []; T = []; duo = 0; fout = []
    def soorten(t):
        uit = [(x.split()[0], int(x.split()[1])) for x in t.split(',')]
        for s, _ in uit:
            if s not in D: fout.append(f'trek.txt: {s} bestaat niet')
        return uit
    def gast(s, k, m, pm, wanneer=15, paar=0, kant=0):
        if k not in lv: fout.append(f'trek.txt: plek {k} bestaat niet'); return
        if (i := next(i for i, p in enumerate(P) if p['k'] == k)) is not None and s in tab.get((i, m), []) and paar: fout.append(f'trek.txt: {s} woont al in {k}')
        G.append(dict(s=s, k=k, m=m, pm=pm, w=wanneer, paar=paar, kant=kant, lv=lv[k]))
    for r in open(os.path.join(HIER, 'trek.txt'), encoding='utf-8'):
        if not r.strip() or r[0] == '#': continue
        v = [x.strip() for x in r.split('|')]; h = v[0]
        if h == 'ruil':
            t = tab[next(i for i, p in enumerate(P) if p['k'] == v[1]), 'l']
            if v[2] in t and v[3] not in t: t[t.index(v[2])] = v[3]
            else: fout.append(f'trek.txt: ruil {v[2]} -> {v[3]} in {v[1]} kan niet (meer)')
        elif h == 'niet': niet = set(v[1].split())
        elif h == 'ronde':
            if v[3] == '*':
                l = [p['k'] for p in land if p['k'] not in niet]; paren = [l[i:i + 2] for i in range(0, len(l), 2)]; basis = 1
            else: paren = [x.split() for x in v[3].split(',')]; basis = 100 + duo; duo += len(paren)
            for n, paar in enumerate(paren):
                for kant, k in enumerate(paar):
                    if v[2] == '-19' and lv[k][0] >= 20 or v[2] == '20-' and lv[k][0] < 20: continue
                    for s, pm in soorten(v[1]): gast(s, k, 'l', pm, 15, basis + n if len(paar) == 2 else 0, kant)
        elif h == 'weer':
            weer = {}
            import glob
            for f in glob.glob(os.path.join(REPO, 'data/maps/*/map.json')):
                j = json.load(open(f, encoding='utf-8')); weer[j['id'][4:]] = j['weather']
            soort_weer = [t for w, t in (('SNOW', 'snow'), ('FOG', 'fog'), ('RAIN', 'storms'), ('SANDSTORM', 'sandstorms'), ('ASH', 'ash')) if any(w in weer.get(p['k'], '') for p in land)]
            lees.weer = [(s, ', '.join(soort_weer)) for s, _ in soorten(v[1])]   # tekst voor de Pokédex
            for p in land:
                if any(w in weer.get(p['k'], '') for w in WEER):
                    for s, pm in soorten(v[1]): gast(s, p['k'], 'l', pm)
        elif h == 'gast':
            w = 15 if v[4] == 'altijd' else sum(SEIZOEN[x] for x in v[4].split())
            for k in v[3].split():
                for s, pm in soorten(v[1]): gast(s, k, v[2], pm, w)
        elif h == 'plek':
            z, he, wi, le = map(int, v[4:8])
            for s in v[1].split():
                if s not in D: fout.append(f'trek.txt: {s} bestaat niet')
                for k in v[3].split():
                    if k != '*':
                        i = next((i for i, p in enumerate(P) if p['k'] == k), None)
                        if i is None: fout.append(f'trek.txt: plek {k} bestaat niet')
                        elif s not in tab.get((i, v[2]), []) : print(f'let op: trek.txt: {s} woont niet in {k} ({v[2]})')
                    B.append(dict(s=s, m=v[2], k=k, pct=(le, z, he, wi)))
        elif h == 'tijd':
            for s in v[1].split():
                if s not in D: fout.append(f'trek.txt: {s} bestaat niet')
                T.append((s, int(v[2]), int(v[3])))
        else: fout.append(f'trek.txt: onbekende regel {h}')
    # nooit helemaal uit de game: in elk seizoen moet elke soort die hier verdwijnt nog ergens zitten
    for s in {b['s'] for b in B}:
        for q in range(4):
            woont = any(s in t and not any(b['s'] == s and b['m'] == m and b['k'] in ('*', P[i]['k']) and b['pct'][q] == 0 for b in B) for (i, m), t in tab.items())
            if not woont and not any(g['s'] == s and g['w'] >> q & 1 for g in G): fout.append(f'{s} is in seizoen {q} nergens')
    return G, B, T, fout


def schrijf(G, B, T):
    o = ['// Gemaakt door tools/grounded/vindplaatsen/vindplaatsen.py uit trek.txt; niet met de hand wijzigen.\n', 'static const struct EcoGuest sGuests[] =\n{']
    K = lambda k: f'MAP_GROUP(MAP_{k}), MAP_NUM(MAP_{k})'
    for g in G: o.append(f"    {{ SPECIES_{g['s']}, {K(g['k'])}, {GEBIED[g['m']]}, {g['pm']}, {g['lv'][0]}, {g['lv'][1]}, {g['w']}, {g['paar']}, {g['kant']} }},")
    o.append('};\n\n// kans in procenten: lente, zomer, herfst, winter\nstatic const struct EcoPlace sPlaces[] =\n{')
    for b in B: o.append(f"    {{ SPECIES_{b['s']}, {K(b['k']) if b['k'] != '*' else 'ECO_ANY_MAP, ECO_ANY_MAP'}, {GEBIED[b['m']]}, {{ {', '.join(map(str, b['pct']))} }} }},")
    o.append('};\n\n// kans in procenten: overdag, nacht\nstatic const struct EcoTime sTimes[] =\n{')
    for s, d, n in T: o.append(f'    {{ SPECIES_{s}, {d}, {n} }},')
    o.append('};\n\nstatic const struct EcoWeather sWeathers[] =\n{')
    for s, t in lees.weer: o.append(f'    {{ SPECIES_{s}, COMPOUND_STRING("{t}") }},')
    open(os.path.join(REPO, 'src/data/fu_ecologie.h'), 'w', encoding='utf-8').write('\n'.join(o) + '\n};\n')


def verslag(G, B, T, naam, N, w):
    """Per lijn wat er beweegt, voor VINDPLAATSEN.md"""
    SZ = ['lente', 'zomer', 'herfst', 'winter']
    w('## Levend Sielo: wie er beweegt\n\nBron: `trek.txt` (besluiten in `ecologie/LIJST.md`). De tabellen hierboven geven de gewone kans; dit komt eroverheen.\n')
    w('| Gast | Waar | Kans | Wanneer |'); w('|---|---|---|---|')
    groep = {}
    for g in G:
        t = 'elke dag op de helft van deze plekken' if g['paar'] else 'altijd' if g['w'] == 15 else ', '.join(s for q, s in enumerate(SZ) if g['w'] >> q & 1)
        groep.setdefault((g['s'], g['pm'], t), []).append(naam[g['k']])
    for (s, pm, t), pl in groep.items(): w(f"| {N(s)} | {', '.join(pl) if len(pl) < 12 else f'{len(pl)} plekken, van {pl[0]} tot {pl[-1]}'} | {pm / 10:g}% | {t} |")
    w('\n| Bewoner | Waar | Lente | Zomer | Herfst | Winter |'); w('|---|---|---|---|---|---|')
    for b in B: w(f"| {N(b['s'])} | {naam.get(b['k'], 'overal')}{dict(l='', s=' (surfen)', v=' (vissen)')[b['m']]} | " + ' | '.join(f'{x}%' for x in b['pct']) + ' |')
    w('\n| Buiten, niet in grotten | Overdag | ’s Nachts (20:00–6:00) |'); w('|---|---|---|')
    tijd = {}
    for s, d, n in T: tijd.setdefault((d, n), []).append(N(s))
    for (d, n), l in tijd.items(): w(f"| {', '.join(l)} | {d}% | {n}% |")
    w('\nDe percentages in deze twee tabellen zijn van de gewone kans: 33% = zeldzaam, 0% = weg, 150% = gewoner.\n')
