#!/usr/bin/env python3
"""Houdt de repo leesbaar voor Claude: controleert CLAUDE.md, regels, stand en verwijzingen, en maakt de indexen.

python3 tools/grounded/repo_check.py            controle (exit 1 bij fouten)
python3 tools/grounded/repo_check.py --index    maakt docs/concept/sprites/README.md en tools/grounded/README.md opnieuw
"""
import ast, os, re, subprocess, sys

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(R)
SPR = 'docs/concept/sprites/'
PKM = 'docs/concept/pokemon/'
KOP = '<!-- Gemaakt door tools/grounded/repo_check.py --index; niet met de hand wijzigen. -->\n'
MAX_KB = {'CLAUDE.md': 20, 'TODO.md': 20, '.claude/rules/*': 12, 'docs/stand/*': 40}

# Mappen in docs/concept/sprites/ zonder eigen rij in NAMEN.md
OVERIG = {
    'graphics_proef': 'overige graphics van alle soorten: frame 2, ruggen, shiny, positie, voetafdruk (begin bij `OVERDRACHT.md`)',
    'icoon_pijplijn': 'party-iconen: werkvoorraad en keuringen (`WACHTRIJ.md`)',
    'icoon_proefrit': 'naslag: proeven met icoonroutes', 'rug_icoon_studie': 'studie ruggen en iconen (`STUDIE.md`)',
    'extra_sprites': 'welke Pokémon nog een overworld, scène of model nodig hebben (`LIJST.md`)', 'frame2_studie': 'studie frame 2 (`STUDIE.md`)', 'showcase': 'overzichtsvel van alle fronts (`maak_vel.py`)',
    'protagonist': 'de negen protagonisten', 'trainers_sielo': 'trainers van Sielo', 'gymleaders': 'gymleaders van Sielo', 'trainers_proef': 'naslag: eerste trainerproef',
    'dada_team': 'Bleb Florp', 'datol_berry': 'item Datol Berry', 'overzichten': 'naslag: oude overzichtsvellen per ronde',
    'olinguito': 'naslag: eerste, afgekeurde versie van Bandolingo (zie `olinguito_v2`)',
    'checklist_keuring': 'naslag: keuring', 'keuring_ronde5': 'naslag: keuring', 'kritiek': 'naslag: keuring', 'naslag': 'naslag',
    'spritewerkplaats': 'naslag: vergelijkingsvel', 'spaceworld': 'naslag: Spaceworld \'97-sprites',
}

GROEPEN = [
    ('Cries', r'^fu_cries'),
    ('Muziek: nummers en klanken', r'^(fu_(bleb|bleb_vrij|concerto|disco|huacasa2?|klunp|samples|sfeer|themes|title|title_stijlen|trainer_battle)|mamallpa_theme|trio_\w+|dada_samples|keccles_(samples|theme)|gm_samples|sample_utils|resample_wav|musiclib|trainer_intro_proef|gitaar_proef|rijker_proef|motief_\w+|genre_\w+|kaseko_ritme|kjarkas_genres|loopjes)$'),
    ('Muziek: meten, opnemen, controleren', r'(_check|_studie|_lint|meting|_opnemen|^neurie\w*|^midi_|_midi|^mp2k|^archief_|^balan[cs]\w*|^akkoorden|^dissonantie|^opbouw|^schel|^solo_rms|^ritme_|^gba_sim|^merge_music|^jukebox)'),
    ('Battle sim', r'^battle_sim'),
    ('Soorten, vindplaatsen en balans', r'^(fu_soorten|levelcurve\w*|typen_per_lijn|check_levels|dex_\w+|proefpop|pokemon_video|berry_tree_locations|trainers_eruit)$'),
    ('Intro\'s, schermen en effecten', r'(intro|introsync|transition|^film|^opening|titelscherm|gevechts|^pc_|^tas_tabs|evolutielicht|wolkenschaduw|glitch_types|regiokaart_rom)'),
    ('Controle en opruimen', r'^(audit|dode_scripts|ongebruikte_teksten|namen_hoofdletters|plaatsnamen|ruimte|repo_check|debug_zone_warps|ow_species_keep)$'),
]
GEEN_MUZIEK = {'dex_check', 'item_check', 'klasse_check', 'repo_check', 'stijlmeting', 'klunp_intro_check'}
SUBMAPPEN = [
    ('maptools/', 'kaarten bouwen, renderen, emulator en testen (`maptools/README.md`)'),
    ('vindplaatsen/', 'verdeling van alle Pokémon over de regio (`plekken.txt`)'),
    ('protagonist/', 'sprites van de negen protagonisten voor de ROM (`maak.py`; armen: `ledematen.py`)'),
    ('gemini_app/', 'Gemini-balie (`README.md`)'), ('jukebox_app/', 'pagina van de jukebox-app'),
    ('toernooi/', 'singles-toernooi via qemu'), ('gevechtsfuzz/', 'willekeurige gevechten om crashes en vastlopers te vinden, via qemu'), ('variants/', 'kleurvarianten (`AGENT_BRIEF.md`)'),
    ('spritegen/', 'model → sprite (`METHODE.md`)'), ('balance/', 'balansberekeningen uit Ungrounded'),
    ('spc/', 'SNES-muziek omzetten'), ('art/', 'losse bronplaatjes'),
    ('archief/', 'scripts voor verdwenen kaarten en personages uit Ungrounded (`archief/README.md`)'),
]


def lees(p):
    return open(p, encoding='utf-8', errors='ignore').read()


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout.split('\n')


MD = [f for f in git('ls-files', '-co', '--exclude-standard', '*.md') if os.path.exists(f)]


def soorten():
    """(map, naam, type, pad) uit NAMEN.md"""
    for l in lees('docs/concept/NAMEN.md').split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) == 4 and re.fullmatch(r'`[^`]+\.png`', c[3]):
            p = c[3].strip('`')
            yield p.split('/')[0], c[0].strip('"'), c[1], p


def index_sprites():
    per = {}
    for m, n, t, p in soorten():
        per.setdefault(m, []).append((n, t, p))
    o = [KOP, '# Sprites: overzicht van de mappen\n',
         'Elke map heet naar zijn Pokémon; staan er meer fases in één map, dan heet hij `<eerste soort>_lijn`. Namen en types komen uit '
         '`../NAMEN.md`. In elke map: `SPEC.md` (besluiten) en `af/` (eindversie). Al het andere (`sprite_r*`, `kleur_*`, `icoon`, '
         '`gemini`, `silhouet`) zijn tussenrondes: alleen openen als je die nodig hebt.\n',
         '| Pokémon | Type | Map | Eindsprite |', '|---|---|---|---|']
    for n, t, m, p in sorted((n, t, m, p) for m, l in per.items() for n, t, p in l):
        o.append(f'| {n} | {t} | `{m}/` | `{p}` |')
    o += ['\n## Overige mappen\n', '| Map | Wat |', '|---|---|']
    for d in sorted({f.split('/')[3] for f in git('ls-files', SPR) if f.count('/') > 3} - set(per)):
        w = OVERIG.get(d)
        if w is None:
            s = f'{SPR}{d}/SPEC.md'
            w = lees(s).split('\n')[0].lstrip('# ') if os.path.exists(s) else 'idee of proef zonder eigen SPEC'
        o.append(f'| `{d}/` | {w} |')
    return SPR + 'README.md', '\n'.join(o) + '\n'


def omschrijving(f):
    t = lees(f)
    try:
        d = ast.get_docstring(ast.parse(t)) or ''
    except SyntaxError:
        d = ''
    if not d:
        d = ' '.join(l.strip('# ') for l in t.split('\n')[:6] if l.startswith('#') and not l.startswith('#!'))
    d = re.sub(r'\s+', ' ', d.split('\n\n')[0]).replace('|', '/')
    d = re.sub(r'^(Project Grounded|Fully Ungrounded): ', '', d)
    return (d[:150].rsplit(' ', 1)[0] + ' …' if len(d) > 150 else d) or '(geen omschrijving)'


def index_pokemon():
    """docs/concept/pokemon/README.md: soort -> bestand, uit de regel "Soorten:" bovenaan elk bestand"""
    import glob
    waar = {}
    for f in sorted(glob.glob(PKM + '*.md')):
        m = re.search(r'^Soorten: (.+)$', lees(f), re.M)
        for n in (m.group(1).split('; ') if m else []):
            waar[n] = os.path.basename(f)
    o = [KOP, '# Pokémon: welk bestand hoort bij welke soort\n',
         'Eén bestand per lijn, met alles wat besloten is (types, stats, moves, lore, Pokédex). Heet naar de eerste soort van de lijn. '
         'Algemene besluiten en ideeën zonder eigen lijn: `../POKEMON.md`. Paden als `sprites/…` in deze bestanden zijn vanaf `docs/concept/`. '
         'Nieuwe lijn: maak een bestand met bovenaan `Soorten: naam; naam` en draai `repo_check.py --index`.\n',
         '| Pokémon | Type | Besluiten | Sprites |', '|---|---|---|---|']
    gezien = set()
    for m, n, t, p in sorted(soorten(), key=lambda x: x[1]):
        n = n.replace('"', '')
        f = next((b for s, b in waar.items() if s == n or (n not in waar and s == n.split(' (')[0])), None)
        gezien.add(n)
        o.append(f'| {n} | {t} | {"`" + f + "`" if f else "nog geen eigen bestand"} | `../sprites/{m}/` |')
    return PKM + 'README.md', '\n'.join(o) + '\n'


def index_tools():
    fs = [f for f in git('ls-files', '-co', '--exclude-standard', 'tools/grounded/*.py') if f.count('/') == 2 and os.path.exists(f)]
    vak = {}
    for f in sorted(set(fs)):
        n = os.path.basename(f)[:-3]
        for g, rx in GROEPEN:
            if re.search(rx, n) and not (n in GEEN_MUZIEK and g.startswith('Muziek')):
                break
        else:
            g = 'Graphics en overig'
        vak.setdefault(g, []).append(f'| `{n}.py` | {omschrijving(f)} |')
    o = [KOP, '# Gereedschap van Fully Ungrounded\n',
         'Draai alles vanuit de root van de repo (`python3 tools/grounded/<script>.py`; alles met de emulator: `python3.11`). '
         'De uitleg komt uit de docstring van elk script. Kaarten tekenen en bouwen: `tools/concept/kaarten/`.\n',
         '| Map | Wat |', '|---|---|'] + [f'| `{a}` | {b} |' for a, b in SUBMAPPEN]
    for g in [x[0] for x in GROEPEN] + ['Graphics en overig']:
        if g in vak:
            o += [f'\n## {g}\n', '| Script | Wat |', '|---|---|'] + vak[g]
    return 'tools/grounded/README.md', '\n'.join(o) + '\n'


def verwijzingen(f):
    """Paden tussen backticks of in links die vanaf de root, docs/concept/, docs/lessen/ of de map zelf moeten bestaan."""
    basis = ['', os.path.dirname(f) + '/', 'docs/concept/', 'docs/lessen/', 'tools/grounded/']
    for l, t in enumerate(lees(f).split('\n'), 1):
        for p in re.findall(r'`([^`\s]+)`', t) + re.findall(r'\]\(([^)\s#]+)', t):
            p = p.rstrip('.,:;')
            if not re.match(r'(docs|tools|src|include|data|graphics|sound|bronnen|tilesets|\.claude|test)/', p) \
                    and not re.fullmatch(r'[\w/.-]+\.md', p):
                continue
            if re.search(r'[*<>{}$…]|\.\.\.', p) or p.startswith('http'):
                continue
            if '/' not in p or not re.match(r'(docs|tools|src|include|data|\.claude)/', p):
                if p.endswith('.md') and any(x.endswith('/' + p) for x in MD):
                    continue  # korte vorm: map/BESTAND.md
            if not any(os.path.exists(b + p) for b in basis):
                yield l, p


def main():
    if '--index' in sys.argv:
        for p, t in (index_sprites(), index_pokemon(), index_tools()):
            open(p, 'w', encoding='utf-8').write(t)
            print('geschreven:', p)
        return 0
    import glob
    fout = []
    for pat, kb in MAX_KB.items():
        for f in glob.glob(pat):
            g = os.path.getsize(f) / 1024
            if g > kb and 'ARCHIEF' not in f:
                fout.append(f'{f}: {g:.0f} KB, grens {kb} KB: details verplaatsen')
    doc = ['CLAUDE.md', 'TODO.md', 'docs/concept/CONCEPT.md', 'tools/grounded/maptools/README.md'] + glob.glob('.claude/rules/*.md') \
        + [f for f in glob.glob('docs/stand/*.md') if 'ARCHIEF' not in f]
    for f in doc:
        fout += [f'{f}:{l}: bestaat niet: {p}' for l, p in verwijzingen(f)]
    alles = '\n'.join(lees(f) for f in doc)
    for f in sorted(glob.glob('docs/lessen/*.md') + glob.glob('docs/concept/*.md')):
        if os.path.basename(f) not in alles:
            fout.append(f'{f}: staat in geen enkele index (CLAUDE.md, CONCEPT.md, stand of regels)')
    for m, n, t, p in soorten():
        if not os.path.exists(SPR + p):
            fout.append(f'NAMEN.md: {n}: {SPR}{p} bestaat niet')
    for p, t in (index_sprites(), index_pokemon(), index_tools()):
        if not os.path.exists(p) or lees(p) != t:
            fout.append(f'{p} is verouderd: draai repo_check.py --index')
    print('\n'.join(fout) or 'alles klopt')
    return 1 if fout else 0


sys.exit(main())
