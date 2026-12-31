"""Levend Sielo: leest trek.txt en maakt src/data/fu_ecologie.h (tabellen voor src/fu_ecologie.c). Wordt aangeroepen door vindplaatsen.py."""
import glob, json, os
HIER = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HIER, '..', '..', '..')
SEIZOEN = dict(lente=1, zomer=2, herfst=4, winter=8)       # volgorde van enum SieloSeason
VAST = (('SNOW', 'sneeuw'), ('FOG', 'mist'), ('THUNDER', 'onweer'), ('RAIN', 'regen'), ('SANDSTORM', 'zand'))
BIT = dict(regen='ECO_RAIN', onweer='ECO_STORM', mist='ECO_FOG', zand='ECO_SAND', sneeuw='ECO_SNOW', slecht='ECO_BAD')
KAARTWEER = dict(regen='WEATHER_RAIN', mist='WEATHER_FOG_HORIZONTAL', zand='WEATHER_SANDSTORM', sneeuw='WEATHER_SNOW')
NL = dict(regen='regen', onweer='onweer', mist='mist', zand='zandstorm', sneeuw='sneeuw')
ENGELS = dict(regen='rain', onweer='storms', mist='fog', zand='sandstorms', sneeuw='snow', slecht='bad weather')
GEBIED = dict(l='WILD_AREA_LAND', s='WILD_AREA_WATER', v='WILD_AREA_FISHING')


def lees(P, tab, D):
    lv = {p['k']: p['lv'] for p in P}; land = [p for p in P if 'l' in p['aan']]; niet = set(); G = []; B = []; T = []; W = dict(dag=[], meer=[]); duo = 0; fout = []
    def soorten(t):
        uit = [(x.split()[0], int(x.split()[1])) for x in t.split(',')]
        for s, _ in uit:
            if s not in D: fout.append(f'trek.txt: {s} bestaat niet')
        return uit
    vast = {}   # kaarten met vast weer uit map.json
    for f in glob.glob(os.path.join(REPO, 'data/maps/*/map.json')):
        j = json.load(open(f, encoding='utf-8')); vast[j['id'][4:]] = next((w for t, w in VAST if t in j['weather']), None)
    def kan(k, weer, wisselend=False):
        l = [] if wisselend or not vast.get(k) else [vast[k]] + ['regen'] * (vast[k] == 'onweer')
        for d in W['dag']:
            if d['k'] == k: l += [d['weer']] + ['onweer'] * any(d['storm'])
        return bool(l) if weer == 'slecht' else weer in l
    def gast(s, k, m, pm, wanneer=15, paar=0, kant=0, weer=None):
        if k not in lv: fout.append(f'trek.txt: plek {k} bestaat niet'); return
        if (i := next(i for i, p in enumerate(P) if p['k'] == k)) is not None and s in tab.get((i, m), []) and paar: fout.append(f'trek.txt: {s} woont al in {k}')
        G.append(dict(s=s, k=k, m=m, pm=pm, w=wanneer, paar=paar, kant=kant, lv=lv[k], weer=weer))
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
            z, he, wi, le = map(int, v[3:7])
            for k in v[2].split():
                k, _, als = k.partition('=')
                if k not in lv or als and als not in lv: fout.append(f'trek.txt: plek {k} bestaat niet')
                elif vast.get(k): fout.append(f'trek.txt: {k} heeft al vast weer')
                W['dag'].append(dict(k=k, als=als or k, weer=v[1], pct=(le, z, he, wi), storm=(0, 0, 0, 0)))
        elif h == 'storm':
            z, he, wi, le = map(int, v[2:6])
            for k in v[1].split(): next(d for d in W['dag'] if d['k'] == k and d['weer'] == 'regen')['storm'] = (le, z, he, wi)
        elif h == 'meer':
            for s in v[2].split():
                if s not in D: fout.append(f'trek.txt: {s} bestaat niet')
                if not any(s in t and kan(P[i]['k'], v[1], True) for (i, m), t in tab.items()): fout.append(f'trek.txt: {s} woont nergens waar het weer {v[1]} kan worden')
                W['meer'].append((s, v[1], int(v[3])))
        elif h == 'extra':
            for k in ([p['k'] for p in land if kan(p['k'], v[1])] if v[3] == '*' else v[3].split()):
                if not kan(k, v[1]): fout.append(f'trek.txt: {k} heeft nooit {v[1]}')
                for s, pm in soorten(v[2]): gast(s, k, 'l', pm, weer=v[1])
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
    lees.W = W
    return G, B, T, fout


def schrijf(G, B, T):
    o = ['// Gemaakt door tools/grounded/vindplaatsen/vindplaatsen.py uit trek.txt; niet met de hand wijzigen.\n', 'static const struct EcoGuest sGuests[] =\n{']
    K = lambda k: f'MAP_GROUP(MAP_{k}), MAP_NUM(MAP_{k})'
    for g in G: o.append(f"    {{ SPECIES_{g['s']}, {K(g['k'])}, {GEBIED[g['m']]}, {g['pm']}, {g['lv'][0]}, {g['lv'][1]}, {g['w']}, {g['paar']}, {g['kant']}, {BIT[g['weer']] if g['weer'] else 0} }},")
    o.append('};\n\n// kans in procenten: lente, zomer, herfst, winter\nstatic const struct EcoPlace sPlaces[] =\n{')
    for b in B: o.append(f"    {{ SPECIES_{b['s']}, {K(b['k']) if b['k'] != '*' else 'ECO_ANY_MAP, ECO_ANY_MAP'}, {GEBIED[b['m']]}, {{ {', '.join(map(str, b['pct']))} }} }},")
    o.append('};\n\n// kans in procenten: overdag, nacht\nstatic const struct EcoTime sTimes[] =\n{')
    for s, d, n in T: o.append(f'    {{ SPECIES_{s}, {d}, {n} }},')
    W = lees.W; plek = [d['k'] for d in W['dag']]
    o.append('};\n\n// weer dat per dag wisselt: kans in procenten en deel onweer, lente, zomer, herfst, winter\nstatic const struct EcoSky sSkies[] =\n{')
    for d in W['dag']: o.append(f"    {{ {K(d['k'])}, {KAARTWEER[d['weer']]}, {plek.index(d['als']) + 1}, {{ {', '.join(map(str, d['pct']))} }}, {{ {', '.join(map(str, d['storm']))} }} }},")
    o.append('};\n\n// kans in procenten bij dit weer\nstatic const struct EcoWeather sWeathers[] =\n{')
    for s, w, p in W['meer']: o.append(f'    {{ SPECIES_{s}, {BIT[w]}, {p} }},')
    o.append('};\n\n// tekst voor de Pokédex\nstatic const struct EcoWeatherText sWeatherTexts[] =\n{')
    tekst = {s: 'best in ' + ENGELS[w] for s, w, p in W['meer'] if p > 100}
    for g in G:
        if g['weer']: tekst.setdefault(g['s'], 'also in ' + ENGELS[g['weer']])
    for s, t in tekst.items(): o.append(f'    {{ SPECIES_{s}, COMPOUND_STRING("{t}") }},')
    open(os.path.join(REPO, 'src/data/fu_ecologie.h'), 'w', encoding='utf-8').write('\n'.join(o) + '\n};\n')


def verslag(G, B, T, naam, N, w):
    """Per lijn wat er beweegt, voor VINDPLAATSEN.md"""
    SZ = ['lente', 'zomer', 'herfst', 'winter']
    w('## Levend Sielo: wie er beweegt\n\nBron: `trek.txt` (besluiten in `ecologie/LIJST.md`). De tabellen hierboven geven de gewone kans; dit komt eroverheen.\n')
    w('| Gast | Waar | Kans | Wanneer |'); w('|---|---|---|---|')
    groep = {}
    for g in G:
        t = 'elke dag op de helft van deze plekken' if g['paar'] else ('bij slecht weer' if g['weer'] == 'slecht' else 'bij ' + NL[g['weer']]) if g['weer'] else 'altijd' if g['w'] == 15 else ', '.join(s for q, s in enumerate(SZ) if g['w'] >> q & 1)
        groep.setdefault((g['s'], g['pm'], t), []).append(naam[g['k']])
    for (s, pm, t), pl in groep.items(): w(f"| {N(s)} | {', '.join(pl) if len(pl) < 12 else f'{len(pl)} plekken, van {pl[0]} tot {pl[-1]}'} | {pm / 10:g}% | {t} |")
    w('\n| Bewoner | Waar | Lente | Zomer | Herfst | Winter |'); w('|---|---|---|---|---|---|')
    for b in B: w(f"| {N(b['s'])} | {naam.get(b['k'], 'overal')}{dict(l='', s=' (surfen)', v=' (vissen)')[b['m']]} | " + ' | '.join(f'{x}%' for x in b['pct']) + ' |')
    w('\n| Buiten, niet in grotten | Overdag | ’s Nachts (20:00–6:00) |'); w('|---|---|---|')
    tijd = {}
    for s, d, n in T: tijd.setdefault((d, n), []).append(N(s))
    for (d, n), l in tijd.items(): w(f"| {', '.join(l)} | {d}% | {n}% |")
    w('\n| Wisselend weer | Soort | Lente | Zomer | Herfst | Winter |'); w('|---|---|---|---|---|---|')
    for d in lees.W['dag']: w(f"| {naam[d['k']]} | {NL[d['weer']]} | " + ' | '.join(f"{x}%{f', helft daarvan onweer' if y == 50 else ''}" for x, y in zip(d['pct'], d['storm'])) + ' |')
    w('\n| Bij | Gewoner of zeldzamer, waar het weer wisselt | Kans |'); w('|---|---|---|')
    wm = {}
    for s, x, p in lees.W['meer']: wm.setdefault((x, p), []).append(N(s))
    for (x, p), l in wm.items(): w(f"| {NL[x]} | {', '.join(l)} | {p}% |")
    w('\nDe percentages van bewoners zijn van de gewone kans: 33% = zeldzaam, 0% = weg, 150% = gewoner.\n')
