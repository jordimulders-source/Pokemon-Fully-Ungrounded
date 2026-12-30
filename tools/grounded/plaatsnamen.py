#!/usr/bin/env python3
"""Zet werktitels van plaatsen (Startstad) om naar de vastgelegde namen (La Caltura) in de documenten waar we nog uit werken.

  python3 tools/grounded/plaatsnamen.py            # melden wat er nog staat (exit 1 als er iets staat)
  python3 tools/grounded/plaatsnamen.py --zet      # omzetten: eerste keer per bestand 'La Caltura (Startstad)', daarna 'La Caltura'

Bron: docs/concept/LOCATIENAMEN.md. Blijft staan: citaten ("..."), code en bestandsnamen (`...`), links, en regels waar de naam al bij staat.
Woorden die ook iets gewoons betekenen (TWIJFEL) worden nooit vanzelf omgezet; --twijfel toont ze met hun regel.
Logboeken, SPEC's, proeven en IDEEEN.md (Jordi's eigen woorden) horen er bewust niet bij."""
import glob, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
C = 'docs/concept/'
DOCS = ['CLAUDE.md', 'TODO.md', '.claude/rules/*.md', 'docs/stand/*.md', 'docs/lessen/KAARTEN.md', C + 'pokemon/*.md', C + 'muziek/OST_PLAN.md', C + 'interface/sfeerbeeld/README.md',
        *(C + n + '.md' for n in 'CONCEPT REGIO MAPPING WERELDPLAN DUNGEONS GYMS VERHAAL POKEMON GEVECHTSACHTERGRONDEN ROUTEPLAN COSMIC PRESENTATIE MUZIEK RUIMTEBEGROTING IDEEEN_OPEN DEX_NOMINATIES'.split()),
        *(C + 'kaarten/' + n for n in 'dungeons/README.md disco/README.md gyms/README.md gyms/zalen/README.md interieur/README.md keuring_27dec/README.md vergelijking/*.md proto5/README.md proto6/README.md proto7/README.md proto8/README.md'.split())]
TWIJFEL = {'Haven', 'Waterval', 'Wolken', 'Ruimte', 'Meren', 'League', 'Gletsjer', 'Galápagos', 'Glitch city'}
NAAM = {w: n for n, w in re.findall(r'^\| \*\*(.+?)\*\*[^|]*\| ([^|(]+?) (?:\([^|]*)?\|', open(R + C + 'LOCATIENAMEN.md', encoding='utf-8').read(), re.M)}
OVERAL_PLAATS = ('/vergelijking/', '/keuring_27dec/', '/dungeons/README', '/WERELDPLAN')                    # hier zijn ook die woorden altijd plaatsen (behalve League: ook het instituut)
ZOEK = {w.lower(): w for w in NAAM}
DICHT = re.compile(r'"[^"]*"|“[^”]*”|`[^`]*`|\]\([^)]*\)|https?://\S+|[\w./-]+\.(?:png|py|md|mp4|gif|bin)\b')
RX = re.compile(r'(?<![\w/_-])(' + '|'.join(sorted(map(re.escape, NAAM), key=len, reverse=True)) + r')(?![\w/_])', re.I)


def regel(l, gezien, zet=(), blok=False):
    """geeft (nieuwe regel, gevonden, twijfel)"""
    dicht = [m.span() for m in DICHT.finditer(l)]; uit = []; pos = 0; ja = []; tw = []
    for m in RX.finditer(l):
        w = ZOEK[m[1].lower()]; n = NAAM[w]
        if not m[1][0].isupper() or any(a <= m.start() < b for a, b in dicht): continue
        if n in l[max(0, m.start() - len(n) - 6):m.end() + len(n) + 6]: gezien.add(w); continue       # de naam staat er al bij
        if w in TWIJFEL and (w not in zet or re.match(r':\*?\*? |, eil', l[m.end():])): tw.append(w); continue
        ja.append(w); voor = l[pos:m.start()]; pos = m.end()
        if l[pos:pos + 1] != '-': voor = re.sub(r'(?<![\w])(?:[Dd]e|[Hh]et) (\**)$', r'\1', voor)                   # 'de Waterval' -> 'Garganta Falls'
        uit.append(voor)
        if w in gezien or blok: uit.append(n); continue
        gezien.add(w); k = re.match(r' \((?=[^)]*\))', l[pos:])
        if k: uit.append(f'{n} ({m[1]}; '); pos += k.end()
        else: uit.append(f'{n} ({m[1]})')
    return ''.join(uit) + l[pos:], ja, tw


if __name__ == '__main__':
    totaal = 0
    for f in sorted({f for d in DOCS for f in glob.glob(R + d)}):
        s = open(f, encoding='utf-8').read(); gezien = set(); o = []; n = 0; blok = False; zet = TWIJFEL - {'League'} if any(x in f for x in OVERAL_PLAATS) else ()
        for i, l in enumerate(s.split('\n'), 1):
            blok ^= l.startswith('```'); nl, ja, tw = regel(l, gezien, zet, blok); n += len(ja); o.append(nl)
            if tw and '--twijfel' in sys.argv:
                for w in dict.fromkeys(tw):
                    for m in re.finditer(rf'(?<![\w/_-]){w}(?![\w/_])', l, re.I):
                        if m[0][0].isupper(): print(f'{f[len(R):]}:{i}: …{l[max(0, m.start() - 50):m.end() + 40]}…')
        if n: print(n, f[len(R):])
        totaal += n
        if n and '--zet' in sys.argv: open(f, 'w', encoding='utf-8').write('\n'.join(o))
    print(totaal, 'werktitels', 'omgezet' if '--zet' in sys.argv else 'gevonden')
    sys.exit(bool(totaal) and '--zet' not in sys.argv)
