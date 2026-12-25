#!/usr/bin/env python3
"""Welke scripts en teksten in data/ zijn nergens vandaan te bereiken?

Begint bij alles wat C-code, kaarten (map.json en data/maps) en tabellen in data/*.s noemen en loopt van daaruit alle
verwijzingen af (ook doorvallen naar het volgende label). Wat overblijft is dood. `extern`-regels in headers tellen niet
als gebruik. Net als ongebruikte_teksten.py is de linker de echte controle: na het weghalen moet alles nog bouwen.

  python3 tools/grounded/dode_scripts.py [--lijst [bestand ...]]
  python3 tools/grounded/dode_scripts.py --weg <bestand of label> ...
"""
import collections, os, re, sys
from ongebruikte_teksten import bestanden, zonder_commentaar, zonder_strings, WOORD, LABEL, OVERSLAAN

EINDE = re.compile(r'^\s*(end|return|goto|gotostd|step_end|releaseall_end|\.string.*\$"|killscript|returnram|gotoram|endram)\b|\$"\s*$|step_end\s*$')


def blokken(f):
    regels = open(f, encoding='utf-8').read().split('\n')
    kaal = zonder_commentaar('\n'.join(regels), True).split('\n')
    start = [i for i, r in enumerate(regels) if LABEL.match(r)]
    for n, i in enumerate(start):
        j = start[n + 1] if n + 1 < len(start) else len(regels)
        inhoud = [r for r in kaal[i + 1:j] if r.strip()]
        yield LABEL.match(regels[i]).group(1), i, j, zonder_strings('\n'.join(inhoud)), not inhoud or not EINDE.search(inhoud[-1])


def analyse():
    alle = bestanden()
    scripts = [f for f in alle if f.startswith('data/') and f.endswith('.inc') and not OVERSLAAN.search(f)
               and not f.startswith(('data/maps/', 'data/tilesets', 'data/layouts'))] + ['data/event_scripts.s']
    blok, volgorde = {}, {}
    wortels = set()
    for f in scripts:
        vorige = None
        eerste = True
        for naam, i, j, tekst, valt in blokken(f):
            if eerste:
                kop = '\n'.join(open(f, encoding='utf-8').read().split('\n')[:i])
                wortels |= set(WOORD.findall(zonder_strings(zonder_commentaar(kop, True))))
                eerste = False
            blok[naam] = (f, i, j, set(WOORD.findall(tekst)))
            if vorige:
                volgorde[vorige] = naam
            vorige = naam if valt else None
    voor, na = set(), set()
    for f in alle:
        if f in scripts:
            continue
        t = open(f, encoding='utf-8', errors='replace').read()
        if f.endswith('.h'):
            t = re.sub(r'(?m)^\s*extern\b[^;]*;', '', t)
        if f.endswith(('.c', '.h')):
            t = zonder_commentaar(t, False)
            for a, b in re.findall(r'\b([A-Za-z0-9_]*)[ \t]*##[ \t]*([A-Za-z0-9_]*)', t):
                voor.add(a), na.add(b)
        if not f.endswith(('.json', '.party')):
            t = zonder_strings(t)
        wortels |= set(WOORD.findall(t))
    voor = tuple(x for x in voor if len(x) > 5)
    na = tuple(x for x in na if len(x) > 5)
    todo = [n for n in blok if n in wortels or n.startswith(voor) or n.endswith(na)]
    # gStdScripts en andere tabellen in event_scripts.s
    todo += [n for n in blok if blok[n][0] == 'data/event_scripts.s' and n in ('gStdScripts', 'gSpecialVars')]
    leeft = set()
    while todo:
        n = todo.pop()
        if n in leeft:
            continue
        leeft.add(n)
        todo += [m for m in blok[n][3] if m in blok]
        if n in volgorde:
            todo.append(volgorde[n])
    dood = collections.defaultdict(list)
    for n, (f, i, j, _) in blok.items():
        if n not in leeft:
            dood[f].append((n, i, j))
    return dood, collections.Counter(b[0] for b in blok.values())


def main():
    dood, aantal = analyse()
    if '--weg' in sys.argv:
        keus = set(sys.argv[sys.argv.index('--weg') + 1:])
        for f, l in dood.items():
            l = [x for x in l if f in keus or x[0] in keus]
            if not l:
                continue
            regels = open(f, encoding='utf-8').read().split('\n')
            for _, i, j in sorted(l, key=lambda x: -x[1]):
                # voorwaardelijke regels en includes in het blok blijven staan
                regels[i:j] = [r for r in regels[i + 1:j] if re.match(r'\s*(#|\.if|\.else|\.endif|\.include)', r)]
            open(f, 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(regels)).rstrip('\n') + '\n')
            print(f'{len(l):5} weg uit {f}')
        return
    rest = [a for a in sys.argv[1:] if not a.startswith('--')]
    for f in sorted(dood, key=lambda f: -len(dood[f])):
        if rest and f not in rest:
            continue
        print(f'{len(dood[f]):5} van {aantal[f]:5}  {f}')
        if '--lijst' in sys.argv:
            print('       ', ' '.join(n for n, *_ in dood[f]))
    print('totaal dood:', sum(map(len, dood.values())))


if __name__ == '__main__':
    main()
