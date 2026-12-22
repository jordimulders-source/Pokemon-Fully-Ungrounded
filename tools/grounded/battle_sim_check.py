#!/usr/bin/env python3
"""Battle sim: controleert de showcase-teams (src/data/battle_sim/showcase.party) tegen de huidige data.

Gebruik: python3 tools/grounded/battle_sim_check.py              alle teams; exitcode 1 bij fouten
         python3 tools/grounded/battle_sim_check.py CHOLUCHA ...  types, stats, abilities en alle leerbare moves

Een set klopt als de soort in de ROM zit, de ability bij de soort hoort, alle vier de moves te leren zijn (level-up,
TM/tutor of egg, ook via voorevoluties, zoals de bouwer), de EV's binnen 252/510 blijven en een Choice-item of
Assault Vest niet samengaat met een statusmove. Draai dit na een wijziging in learnsets of abilities.
Eerst een keer gebouwd hebben (teachable_learnsets.h wordt door make gemaakt)."""
import os, re, subprocess, sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def cpp(path):
    return subprocess.run(['arm-none-eabi-cpp', '-I', 'include', '-iquote', 'include', '-I', 'tools/agbcc/include', '-iquote', 'src',
                           '-Wno-trigraphs', '-DMODERN=1', '-DTESTING=0', '-DBATTLE_SIM=1', '-DEMERALD', '-std=gnu17', '-P', path],
                          cwd=REPO, capture_output=True, text=True, check=True).stdout


def entries(text, prefix):
    parts = re.split(r'\n    \[' + prefix + r'(\w+)\] =\s*', text)
    return zip(parts[1::2], parts[2::2])


def field(body, name):
    m = re.search(r'\.%s = (.*?),\s*(?=\.|\n)' % name, body, re.S)
    return m.group(1) if m else ''


def value(expr):
    """Getal uit een veld, ook '((8 >= 5) ? 90 : 80)' (GEN_LATEST-keuzes)."""
    m = re.fullmatch(r'\(*\s*(\d+) (>=|==) (\d+)(?: \+ (\d+))?\)?\s*\?\s*(\d+)\s*:\s*(\d+)\s*\)*', expr.strip())
    if m:
        a, b = int(m[1]), int(m[3]) + int(m[4] or 0)
        return int(m[5] if (a >= b if m[2] == '>=' else a == b) else m[6])
    return int(expr) if expr.strip().isdigit() else expr


def load():
    text = cpp('src/pokemon.c')
    learnsets = {m[1]: re.findall(r'MOVE_(\w+)', m[2]) for m in
                 re.finditer(r'const (?:struct LevelUpMove|u16) (\w+Learnset)\[\] = \{(.*?)\n?\};', text, re.S)}
    species = {}
    for name, body in entries(text[text.index('gSpeciesInfo['):], 'SPECIES_'):
        species[name] = dict(
            types=re.findall(r'TYPE_(\w+)', field(body, 'types')), abilities=re.findall(r'ABILITY_(\w+)', field(body, 'abilities')),
            stats=[value(field(body, 'base' + s)) for s in ('HP', 'Attack', 'Defense', 'SpAttack', 'SpDefense', 'Speed')],
            evos=re.findall(r'SPECIES_(\w+)', ''.join(re.findall(r'\.evolutions = (.*?)\n', body)[:1])),
            learnsets=[k for f in ('levelUpLearnset', 'teachableLearnset', 'eggMoveLearnset') for k in re.findall(r's\w+Learnset', field(body, f))])
    moves = {}
    for name, body in entries(cpp('src/move.c'), 'MOVE_'):
        moves.setdefault(name, dict(power=value(field(body, 'power') or '0'), type=(re.findall(r'TYPE_(\w+)', field(body, 'type')) or ['?'])[-1],
                                    category=field(body, 'category').replace('DAMAGE_CATEGORY_', '')))
    return species, learnsets, moves


def learnable(name, species, learnsets, moves):
    before = {}
    for s, d in species.items():
        for e in d['evos']:
            before.setdefault(e, s)
    found = set()
    for _ in range(3):
        if name is None:
            break
        for k in species[name]['learnsets']:
            found |= set(learnsets.get(k, []))
        name = before.get(name)
    return sorted(m for m in found if m in moves and m not in ('NONE', 'UNAVAILABLE'))


def check(species, learnsets, moves):
    subprocess.run([sys.executable, 'tools/grounded/battle_sim_teams.py'], cwd=REPO, check=True, env=dict(os.environ, VERBOSE='0'))
    text = open(os.path.join(REPO, 'src/data/battle_sim/showcase_teams.h')).read()
    titles = re.findall(r'COMPOUND_STRING\("(.*?)"\)', text)
    teams = re.split(r'\n    \[\d+\] =\n', text)[1:]
    errors, sets = [], 0
    for title, team in zip(titles, teams):
        dex = []
        for mon in re.split(r'\.species = SPECIES_', team)[1:]:
            name = re.match(r'\w+', mon)[0]
            where = '%s / %s: ' % (title, name)
            sets += 1
            if name not in species:
                errors.append(where + 'zit niet in de ROM')
                continue
            if name in dex:
                errors.append(where + 'dubbel')
            dex.append(name)
            ability = re.search(r'ABILITY_(\w+)', mon)
            if not ability or ability[1] not in species[name]['abilities']:
                errors.append(where + 'ability %s hoort niet bij de soort' % (ability and ability[1]))
            evs = [int(x) for x in re.search(r'PARTY_EVS\((.*?)\)', mon)[1].split(',')]
            if max(evs) > 252 or sum(evs) > 510:
                errors.append(where + 'te veel EVs')
            mine = re.findall(r'MOVE_(\w+)', mon)
            if len(set(mine)) != 4:
                errors.append(where + 'geen vier verschillende moves')
            can = learnable(name, species, learnsets, moves)
            errors += [where + 'kan %s niet leren' % m for m in mine if m not in can]
            item = re.search(r'ITEM_(\w+)', mon)
            if item and re.match('CHOICE_|ASSAULT_VEST', item[1]):
                errors += [where + '%s met statusmove %s' % (item[1], m) for m in mine if m in moves and moves[m]['category'] == 'STATUS']
        if len(dex) != 6:
            errors.append('%s: %d Pokémon' % (title, len(dex)))
        if len(title) > 20:
            errors.append('%s: titel te lang' % title)
    print('\n'.join(errors))
    print('teams: %d | sets: %d | fouten: %d' % (len(teams), sets, len(errors)))
    return 1 if errors else 0


if __name__ == '__main__':
    data = load()
    if len(sys.argv) == 1:
        sys.exit(check(*data))
    for s in sys.argv[1:]:
        d = data[0][s]
        print('##', s, '/'.join(dict.fromkeys(d['types'])), d['stats'], d['abilities'])
        print(' '.join('%s(%s %s %s)' % (m, data[2][m]['type'], data[2][m]['power'], data[2][m]['category'][:4]) if data[2][m]['category'] != 'STATUS'
                       else m for m in learnable(s, *data)))
