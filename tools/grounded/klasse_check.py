#!/usr/bin/env python3
"""Controleert vaste teamregels per trainerklasse in alle .party-bestanden (vanuit de repo-root).
Kabouter (GNOME): altijd minstens een soort uit de Gnomini-lijn (Jordi, 23 dec)."""
import re, subprocess, sys

REGELS = {'GNOME': ('GNOMINI', 'GNOMAD', 'GNOMETROTTER')}
norm = lambda t: re.sub(r'[^A-Z0-9]+', '_', t.upper()).strip('_')

def controleer(tekst):
    """Geeft (aantal trainers met een regel, lijst fouten)."""
    n, fouten = 0, []
    delen = re.split(r'^=== *(\S+) *===[ \t]*$', re.sub(r'/\*.*?\*/', '', tekst, flags=re.S), flags=re.M)
    for tid, blok in zip(delen[1::2], delen[2::2]):
        klasse = re.search(r'^Class:(.*)$', blok, re.M)
        k = norm(klasse[1]).removeprefix('TRAINER_CLASS_') if klasse else ''
        if k not in REGELS:
            continue
        n += 1
        # eerste regel van elk blok na de trainerkop: "Bijnaam (Soort) (M) @ Item"
        koppen = [b.strip().split('\n')[0].split('@')[0] for b in re.split(r'\n\s*\n', blok.strip())[1:]]
        soorten = []
        for kop in koppen:
            kop = re.sub(r'\((M|F)\)\s*$', '', kop.strip()).strip()
            m = re.search(r'\(([^()]+)\)$', kop)
            soorten.append(norm(m[1] if m else kop).removeprefix('SPECIES_'))
        if not any(s == r or s.startswith(r + '_') for s in soorten for r in REGELS[k]):
            fouten.append(f'{tid} ({k}): niemand uit {"/".join(REGELS[k])} in {soorten}')
    return n, fouten

if __name__ == '__main__':
    totaal, alles = 0, []
    for pad in subprocess.check_output(['git', 'ls-files', '*.party'], text=True).split():
        n, f = controleer(open(pad, encoding='utf-8').read())
        totaal += n
        alles += [f'{pad}: {x}' for x in f]
    print('\n'.join(alles + [f'{totaal} trainers met een klasseregel, fouten: {len(alles)}']))
    sys.exit(bool(alles))
