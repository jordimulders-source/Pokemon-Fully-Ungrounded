#!/usr/bin/env python3
"""Zoekt (en verwijdert) tekstlabels in data/ waar niets meer naar verwijst.

Een tekst is een label dat alleen .string-regels bevat. Hij is ongebruikt als zijn naam nergens anders als heel woord
staat (data, src, include, test, asm; ook gegenereerde .inc/.h), behalve in commentaar, en hij ook niet door een macro
met ## of \\naam\\() wordt samengesteld. Echte zekerheid geeft de linker: een label dat toch nodig is, geeft na het
weghalen een fout "undefined reference".

Gebruik:
  python3 tools/grounded/ongebruikte_teksten.py              telling per bestand
  python3 tools/grounded/ongebruikte_teksten.py --lijst      ook de labels
  python3 tools/grounded/ongebruikte_teksten.py --weg <bestand of label> ...
      weghalen in die bestanden, of alleen die labels (eerst --lijst lezen; algemene teksten laten staan)
Overgeslagen: FRLG-bestanden (zitten niet in de ROM, komen van upstream), debug.inc en map_compat_stubs.inc (gegenereerd).
"""
import collections, glob, os, re, subprocess, sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(REPO)
WOORD = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
LABEL = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*)::?\s*(?:@.*)?$')
OVERSLAAN = re.compile(r'_frlg\.inc$|(trainer_tower|flavor_text|debug|map_compat_stubs)\.inc$|/test_')


def bestanden():
    uit = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', 'data', 'src', 'include', 'test', 'asm'],
                         capture_output=True, text=True, check=True).stdout.split('\n')
    return [f for f in uit if f.endswith(('.inc', '.s', '.c', '.h', '.json', '.party', '.pory')) and os.path.exists(f)]


def zonder_commentaar(tekst, asm):
    if asm:
        # @ binnen een string blijft staan
        return re.sub(r'^((?:[^"@\n]|"(?:\\.|[^"\\\n])*")*)@.*$', r'\1', tekst, flags=re.M)
    return re.sub(r'/\*.*?\*/', ' ', re.sub(r'//.*', '', tekst), flags=re.S)


def zonder_strings(tekst):
    return re.sub(r'"(?:\\.|[^"\\\n])*"', '""', tekst)


def blokken(regels):
    """(naam, begin, eind) van elk label dat uit alleen .string-regels bestaat; begin neemt '@ Unused' erboven mee."""
    i = 0
    while i < len(regels):
        m = LABEL.match(regels[i])
        if not m:
            i += 1
            continue
        j = i + 1
        laatste = None
        while j < len(regels) and (not regels[j].strip() or regels[j].strip().startswith(('.string', '@'))):
            if regels[j].strip().startswith('.string'):
                laatste = j
            elif laatste is not None and regels[j].strip().startswith('@'):
                break
            j += 1
        if laatste is not None and re.search(r'\$"\s*(?:@.*)?$', regels[laatste]):
            begin = i
            if begin and re.match(r'@\s*unused', regels[begin - 1].strip(), re.I):
                begin -= 1
            eind = laatste + 1
            while eind < len(regels) and not regels[eind].strip():
                eind += 1
            # een label direct erboven (zonder eigen inhoud) wijst naar dezelfde tekst
            if not (i and LABEL.match(regels[i - 1])):
                yield m.group(1), begin, eind
        i = max(j, i + 1)


CACHE = {}


def tel(f):
    """(woorden, samenstellingen) van een bestand; onthouden zolang het bestand niet verandert."""
    sleutel = os.stat(f).st_mtime_ns
    if f in CACHE and CACHE[f][0] == sleutel:
        return CACHE[f][1:]
    t = open(f, encoding='utf-8', errors='replace').read()
    asm = f.endswith(('.inc', '.s', '.pory'))
    if f.endswith('.h'):
        t = re.sub(r'(?m)^\s*extern\b[^;]*;', '', t)  # een declaratie is geen gebruik
    if '//' in t or '/*' in t or asm:
        t = zonder_commentaar(t, asm)
    if not f.endswith(('.json', '.party')):
        t = zonder_strings(t)
    # voor- en achtervoegsels van samengestelde namen: Foo_##x, x##_Bar, Foo_\naam\()_Bar
    stukken = set()
    if '##' in t:
        for a, b in re.findall(r'\b([A-Za-z0-9_]*)[ \t]*##[ \t]*([A-Za-z0-9_]*)', t):
            stukken.update((('voor', a), ('na', b)))
    if asm and '\\' in t:
        stukken.update(('voor', a) for a in re.findall(r'\b([A-Za-z][A-Za-z0-9_]{3,})\\[a-z]', t))
    CACHE[f] = (sleutel, collections.Counter(w for w in WOORD.findall(t) if len(w) > 5), stukken)
    return CACHE[f][1:]


def zoek():
    telling = collections.Counter()
    stukken = set()
    for f in bestanden():
        woorden, s = tel(f)
        telling.update(woorden)
        stukken |= s
    voor = tuple(s for soort, s in stukken if soort == 'voor' and len(s) >= 6)
    na = tuple(s for soort, s in stukken if soort == 'na' and len(s) >= 6)
    gevonden = {}
    for f in sorted(glob.glob('data/**/*.inc', recursive=True) + ['data/event_scripts.s']):
        if OVERSLAAN.search(f):
            continue
        regels = open(f, encoding='utf-8').read().split('\n')
        alle = list(blokken(regels))
        weg = [b for b in alle if telling[b[0]] <= 1 and not b[0].startswith(voor) and not b[0].endswith(na)]
        twijfel = [b[0] for b in alle if telling[b[0]] <= 1 and (b[0].startswith(voor) or b[0].endswith(na))]
        if weg or twijfel:
            gevonden[f] = (weg, len(alle), twijfel, regels)
    return gevonden


def main():
    if '--weg' in sys.argv:
        keus = set(sys.argv[sys.argv.index('--weg') + 1:])
        if not keus:
            sys.exit('geef bestanden of labels op')
        totaal = 0
        for f, (weg, _, _, regels) in zoek().items():
            weg = [w for w in weg if f in keus or w[0] in keus]
            if not weg:
                continue
            for _, a, b in reversed(weg):
                del regels[a:b]
            open(f, 'w', encoding='utf-8').write('\n'.join(regels).rstrip('\n') + '\n')
            print(f'{len(weg):5}  {f}')
            totaal += len(weg)
        print('weggehaald:', totaal)
        return
    g = zoek()
    som = 0
    for f, (weg, alle, twijfel, _) in g.items():
        som += len(weg)
        print(f'{len(weg):5} van {alle:5}  {f}' + (f'  (+{len(twijfel)} mogelijk via macro)' if twijfel else ''))
        if '--lijst' in sys.argv:
            for n, *_ in weg:
                print('        ', n)
            for n in twijfel:
                print('        ?', n)
    print('totaal ongebruikt:', som)


if __name__ == '__main__':
    main()
