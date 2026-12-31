"""Controle en documentatie bij vindplaatsen.py (schrijft docs/concept/VINDPLAATSEN.md)."""
import collections, os, re, sys
import dex_check as dc
import trek
from vindplaatsen import HENGEL, PROCENT, REPO, SLOTS, VIS, WAAR

KANSNAAM = ['gewoon', 'ongewoon', 'zeldzaam']
CONDITIE = dict(IF_TIME='’s nachts', IF_NOT_TIME='overdag', IF_GENDER='alleen {g}', IF_HOLD_ITEM='met {i}', IF_KNOWS_MOVE='kent {i}', IF_KNOWS_MOVE_TYPE='kent een {i}-move',
                IF_TYPE_IN_PARTY='{i}-type in het team', IF_SPECIES_IN_PARTY='{i} in het team', IF_USED_MOVE_X_TIMES='{i} {n}x gebruikt', IF_MIN_OVERWORLD_STEPS='na {i} stappen',
                IF_RECOIL_DAMAGE_GE='na {i} recoilschade', IF_WEATHER='bij {i}', IF_ATK_GT_DEF='Attack > Defense', IF_ATK_LT_DEF='Attack < Defense', IF_ATK_EQ_DEF='Attack = Defense',
                IF_AMPED_NATURE='naar nature', IF_LOW_KEY_NATURE='naar nature', IF_BAG_ITEM_COUNT='met een {i} over')


def net(x): return re.sub(r'^(ITEM|MOVE|TYPE|SPECIES|WEATHER)_', '', x).replace('_', ' ').title()


def methode(e):
    me, w, _, c = e
    if me == 'TRADE': return None
    b = f'lv {w}' if me == 'LEVEL' and w != '0' else 'level-up' if me == 'LEVEL' else net(w) if me == 'ITEM' else 'tegelijk met Ninjask' if me == 'SPLIT_FROM_EVO' else me.lower()
    t = [CONDITIE[q[0]].format(g='vrouwelijk' if q[-1] in ('0xFE', '254') else 'mannelijk', i=net(q[1]) if len(q) > 1 else '', n=q[2] if len(q) > 2 else '') for q in c if q[0] in CONDITIE]
    return ', '.join([b] + t)


def kansen(i, m, t):
    """soort -> kans in procenten (vissen: beste hengel)"""
    n = collections.Counter()
    if m != 'v':
        for s, pr in enumerate(PROCENT[m]): n[t[s % len(t)]] += pr
        return {k: (v, '') for k, v in n.items()}
    best = {}
    for naam, pr, af in HENGEL:
        n = collections.Counter()
        for s, q in enumerate(pr): n[t[VIS[af + s] % len(t)]] += q
        for k, v in n.items():
            if v > best.get(k, (0,))[0]: best[k] = (v, naam)
    return best


def controle(D, S, P, tab, kwijt, APART, G):
    fout = [f'geen plek voor {k}' for k in kwijt]
    for (i, m), t in tab.items():
        if not t: fout.append(f"{P[i]['k']}: niets voor {WAAR[m]}")
        elif m != 'v' and len(t) < SLOTS[m]: print(f"let op: {P[i]['k']} {WAAR[m]}: {len(t)} van {SLOTS[m]} soorten")
        if len(set(t)) != len(t): fout.append(f"{P[i]['k']}: dubbele soort")
        for x in t:
            for y in D:
                for e in D[y]['evo']:
                    if e[2] == x and e[0] == 'LEVEL' and int(e[1]) > P[i]['lv'][0]: fout.append(f"{P[i]['k']}: {x} kan daar nog niet bestaan (lv {e[1]})")
    wild = {x for t in tab.values() for x in t} | {g['s'] for g in G}; apart = {x for v in APART.values() for x in v.split()}
    kan = set(wild) | apart; groei = True
    while groei:
        nieuw = {e[2] for x in kan if x in D for e in D[x]['evo'] if e[0] != 'TRADE'} - kan; kan |= nieuw; groei = bool(nieuw)
    sys.stdout.flush(); res, items = dc.main(); alle = [r['key'][8:] for r in res if r['cat'] != 'vorm']
    fout += [f'{k} is nergens te krijgen' for k in alle if k not in kan]
    laat = [f"{k} (fase {S[k]['fase']}, pas in {min(P[i]['fase'] for (i, m), t in tab.items() if k in t)})" for k in S if any(k in t for t in tab.values()) and min(P[i]['fase'] for (i, m), t in tab.items() if k in t) > S[k]['fase'] + 1]
    if laat: print('meer dan één fase later dan gevraagd:', ', '.join(laat))
    nodig = collections.defaultdict(list); evoitems = collections.defaultdict(list)
    for x in sorted(k for k in kan if k in D):
        for e in D[x]['evo']:
            for it in ([e[1]] if e[0] == 'ITEM' else []) + [q[1] for q in e[3] if q[0] == 'IF_HOLD_ITEM' and e[0] != 'TRADE']:
                if e[2] not in D: continue
                if e[2] not in evoitems[it]: evoitems[it].append(e[2])
                if it not in items and e[2] not in nodig[it]: nodig[it].append(e[2])
    controle.uit = dict(items=items, evoitems=evoitems, alle=alle, wild=wild, nodig={k: v for k, v in nodig.items() if v}, dex=len({D[k]['dex'] for k in alle}), res=res, kan=kan)
    print(f"{len(alle)} soorten (met regional forms), {controle.uit['dex']} dexnummers; {sum(k in wild for k in alle)} in het wild, {len(fout)} fouten")
    for f in fout: print('FOUT:', f)
    return fout


def schrijf(D, S, P, tab, APART, toon, eco):
    U = controle.uit; N = lambda k: toon(k, D); o = []; w = o.append
    naam = {}
    vast = dict((w_, n) for n, w_ in re.findall(r'^\| \*\*(.+?)\*\*[^|]*\| ([^|(]+?) (?:\([^|]*)?\|', open(os.path.join(REPO, 'docs/concept/LOCATIENAMEN.md'), encoding='utf-8').read(), re.M))
    for p in P:                                            # 'Inkapad 2' krijgt de naam van Inkapad, met zijn nummer
        kaal, nr = re.match(r'(.+?)( \d+)?$', p['naam']).groups()
        naam[p['k']] = f"{vast[kaal]}{nr or ''} ({kaal})" if kaal in vast else p['naam']
    zoek = collections.defaultdict(list)
    for (i, m), t in tab.items():
        for k, (pr, h) in kansen(i, m, t).items(): zoek[k].append((P[i]['fase'], -pr, naam[P[i]['k']], m, pr, h))
    reist = collections.defaultdict(set)
    for g in eco[0]:
        if g['s'] not in zoek or g['paar']: reist[g['s']].add(naam[g['k']])
    ouder = {}
    for x in D:
        for e in D[x]['evo']:
            t = methode(e)
            if t and x in U['kan']: ouder.setdefault(e[2], []).append((x, t))
    in_apart = {x: g for g, v in APART.items() for x in v.split()}
    w('# Vindplaatsen: elke Pokémon in Sielo\n')
    w('> **Gemaakt door `tools/grounded/vindplaatsen/vindplaatsen.py`; niet met de hand wijzigen.** Invoer: `soorten.txt` (leefgebied, fase en kans per soort) en `plekken.txt` (één regel per plek) in die map.\n')
    w('**Status (26 dec):** voorstel van Claude. Jordi vond de opzet "prima en uitstekend idee"; de invulling moet hij nog bekijken. Wat van Jordi zelf komt, staat in `soorten.txt` met "J:".\n')
    alle = U['alle']; wild = U['wild']; evo = [k for k in alle if k not in wild and k not in in_apart]
    w('## In cijfers\n')
    w(f"- **{len(alle)} soorten**, regional forms meegeteld ({U['dex']} dexnummers).")
    w(f"- **{sum(k in wild for k in alle)}** in het wild, **{len(evo)}** alleen via evolutie, **{sum(k in in_apart for k in alle)}** apart (zie onderaan). Losse vormen (dansen, seizoenen, bloemkleuren) staan in de tabellen maar tellen niet mee.")
    w(f"- {len(P)} plekken, {sum(m == 'l' for _, m in tab)} gras- en grottabellen, {sum(m == 's' for _, m in tab)} surftabellen, {sum(m == 'v' for _, m in tab)} vistabellen.\n")
    w('## Zo werkt het\n')
    w('- **De kaart verandert:** pas de regel van die plek aan in `plekken.txt` (of voeg er een toe) en draai `python3 tools/grounded/vindplaatsen/vindplaatsen.py`. De tabellen in de ROM en dit document worden opnieuw gemaakt; daarna `make -j4`. Met `--proef` wordt er niets geschreven.')
    w('- **Een soort hoort ergens anders:** pas zijn regel aan in `soorten.txt`.')
    w('- **Hengels:** Old Rod op Altiplano Trail (Hoogvlakte), Good Rod bij Locro Lagoon (Rode lagune), Super Rod bij Alto Bay (Hoog meer); steeds van de visser.')
    w('- **Regels:** elke eerste fase krijgt een plek, zo vroeg en passend mogelijk. Een evolutie komt pas in het wild voor als het level van die plek het toelaat. Een grastabel heeft twaalf verschillende soorten. Wie door een steen, een move of iets bijzonders evolueert, komt niet in het wild voor, net als eindfases vanaf lv 45 en de veertien nieuwe evoluties van bestaande Pokémon.')
    w('- **Fase** = vóór welke gym je een plek hoort te bereiken, volgens het hoofdpad van regiokaart v5; 9 = League.')
    w('- **Levels** komen uit de beta-wereld en zijn nog niet doorgerekend. De levelcurve komt pas als de kaart vaststaat. Nu al zichtbaar: het Inti Trail (Inkapad) en de Verlaten ruïnes (lv 34–38) horen bij de League maar zijn veel te laag.\n')
    nieuw = collections.defaultdict(set)
    for k in S:
        if k in zoek: nieuw[min(zoek[k])[0]].add(k)
    alletypes = sorted({t for k in alle for t in D[k]['types']} - {'None'}); tot = collections.Counter()
    w('## Welke types heb je wanneer?\n\nAantal lijnen dat je vóór die gym in het wild kunt vangen (opgeteld, op type van de eerste fase).\n')
    w('| Vóór | ' + ' | '.join(alletypes) + ' |'); w('|---' * (len(alletypes) + 1) + '|')
    for f in range(1, 10):
        for k in nieuw[f]:
            for t in D[k]['types']: tot[t] += 1
        w(f"| {'gym %d' % f if f < 9 else 'League'} | " + ' | '.join(str(tot[t]) for t in alletypes) + ' |')
    w('\n## Per plek\n\nVan gewoon naar zeldzaam. Vet = hier voor het eerst.\n')
    gezien = set()
    for f in range(1, 10):
        w(f"### {'Vóór gym %d' % f if f < 9 else 'League en daarna'}\n"); w('| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |'); w('|---|---|---|---|---|---|'); nu = set()
        for i, p in enumerate(P):
            if p['fase'] != f: continue
            c = [', '.join(N(k) if k in gezien else f'**{N(k)}**' for k in tab.get((i, m), [])) or '–' for m in 'lsv']
            nu |= {k for m in 'lsv' for k in tab.get((i, m), [])}
            w(f"| {naam[p['k']]} | {', '.join(g.replace('~', '') + (' (water)' if g[0] == '~' else '') for g in p['geb'])} | {p['lv'][0]}–{p['lv'][1]} | " + ' | '.join(c) + ' |')
        gezien |= nu; w('')
    w('## Per soort\n\nAlle soorten op dexvolgorde. Percentage = kans per ontmoeting op die plek; bij vissen met de genoemde hengel. Hooguit vier plekken per soort.\n')
    w('| Soort | Type | Zo krijg je hem |'); w('|---|---|---|')
    def hoe(k):
        d = []
        if k in in_apart: d.append(f'apart: {in_apart[k].lower()}')
        for fase, _, pl, m, pr, h in sorted(zoek.get(k, []))[:4]: d.append(f"{pl} {pr}%" + (f' ({h})' if h else ' (surfen)' if m == 's' else ''))
        if len(zoek.get(k, [])) > 4: d.append(f'en {len(zoek[k]) - 4} meer')
        if k in reist: d.append(f'trekt rond over {len(reist[k])} plekken')
        r = '; '.join(d); e = [f'{N(x)}, {t}' for x, t in ouder.get(k, [])]
        return r + ((' · ' if r else '') + 'evolutie: ' + ' of '.join(list(dict.fromkeys(e))[:2]) if e else '')
    for k in alle: w(f"| {N(k)} | {'/'.join(D[k]['types'])} | {hoe(k)} |")
    vorm = [k for k in zoek if k not in alle]
    w('\n### Losse vormen in het wild\n'); w('| Vorm | Zo krijg je hem |'); w('|---|---|')
    for k in S:
        if k in vorm: w(f'| {N(k)} | {hoe(k)} |')
    w(''); trek.verslag(*eco, naam, N, w)
    w('## Open voor Jordi\n')
    for g, v in APART.items(): w(f"- **{g}:** {', '.join(N(k) for k in v.split())}.")
    w('- **Twee andere starters:** nergens te krijgen na je keuze. Dat botst met "alle Pokémon zijn te krijgen".')
    w('- **Vormen zonder plek:** de andere letters van Unown, de andere Vivillon-patronen en de andere kleuren van Minior.')
    if U['nodig']:
        w('- **Evolutie-items die nog nergens liggen of te koop zijn** (dus deze evoluties lukken nu nog niet):')
        for it, v in sorted(U['nodig'].items()): w(f"  - {net(it)}: {', '.join(N(k) for k in v)}")
    plek = {w_.lower(): f'{n} ({w_})' for w_, n in vast.items()}; plek.update({p['k'].replace('_', '').lower(): naam[p['k']] for p in P})
    w('\n## Waar liggen de evolutie-items?\n\nVoorlopige plekken (Jordi, 27 dec: "al is het tijdelijk"). Elk item ligt er één keer per genoemde plek; evolutiestenen komen later ook te koop op de bodem van La Caltura.\n')
    w('| Item | Voor | Plek |'); w('|---|---|---|')
    for it, v in sorted(U['evoitems'].items()):
        pl = list(dict.fromkeys(plek.get(q.lower(), q) for q in U['items'].get(it, [])))
        w(f"| {net(it)} | {', '.join(N(k) for k in v)} | {', '.join(pl)} |")
    open(os.path.join(REPO, 'docs/concept/VINDPLAATSEN.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
