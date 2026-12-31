#!/usr/bin/env python3
"""Battle sim: zet showcase.party (kant-en-klare teams, met de hand te bewerken) om naar showcase_teams.h.

Draait vanzelf bij `make` (Makefile). Een onbekende naam is een fout; learnsets en abilities controleren:
python3 tools/grounded/battle_sim_check.py. De 93 Ungrounded-teams zijn eruit (Jordi, 31 dec: "haal de fights met
oudere trainers uit de battle sim"), behalve Keccles (zijn team komt uit trainers.party); de lijst staat nog in docs/ungrounded/STADIUM_TEAMS.md.
"""
import os, re, subprocess, sys, glob

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT_DIR = os.path.join(REPO, 'src/data/battle_sim')
SHOW_PARTY = os.path.join(OUT_DIR, 'showcase.party')
SHOW_OUT = os.path.join(OUT_DIR, 'showcase_teams.h')


def constants(prefix, files):
    found = set()
    for f in files:
        for path in glob.glob(os.path.join(REPO, f)):
            found |= set(re.findall(r'\b(' + prefix + r'[A-Z0-9_]+)\b', open(path, errors='ignore').read()))
    return found


def convert(party, out):
    """.party -> C (trainerproc), met volgnummers i.p.v. trainer-id's. Geeft (C-tekst, volgorde, vervangen constanten)."""
    cpp = subprocess.run(['arm-none-eabi-cpp', '-I', os.path.join(REPO, 'include'), '-traditional-cpp', '-DMODERN=1', '-'],
                         input=open(party).read(), capture_output=True, text=True, check=True).stdout
    tmp = '%s.%d.tmp' % (out, os.getpid())
    proc = subprocess.run([os.path.join(REPO, 'tools/trainerproc/trainerproc'), '-o', tmp, '-i', os.path.relpath(party, REPO), '-'],
                          input=cpp, capture_output=True, text=True)
    if proc.returncode:
        print(proc.stdout, proc.stderr)
        sys.exit(1)
    c = open(tmp).read()
    os.remove(tmp)
    c = re.sub(r'^#line.*\n', '', c, flags=re.M)
    c = re.sub(r'^//.*\n', '', c, flags=re.M)

    # trainer-id's -> volgnummers
    order = []
    def repl(m):
        order.append(m.group(1))
        return '    [%d] =' % (len(order) - 1)
    c = re.sub(r'^\s*\[DIFFICULTY_[A-Z]+\]\[TRAINER_([A-Z0-9_]+)\] =', repl, c, flags=re.M)

    # constanten die niet (meer) bestaan
    checks = {
        'TRAINER_PIC_': (['include/constants/trainers.h'], 'TRAINER_PIC_COOLTRAINER_M'),
        'TRAINER_CLASS_': (['include/constants/trainers.h'], 'TRAINER_CLASS_COOLTRAINER'),
        'TRAINER_ENCOUNTER_MUSIC_': (['include/constants/trainers.h'], 'TRAINER_ENCOUNTER_MUSIC_COOL'),
        'TRAINER_MUGSHOT_': (['include/constants/trainers.h', 'include/constants/battle_transition.h'], '0'),
        'SPECIES_': (['include/constants/species.h'], 'SPECIES_NONE'),
        'MOVE_': (['include/constants/moves.h'], 'MOVE_NONE'),
        'ITEM_': (['include/constants/items.h'], 'ITEM_NONE'),
        'ABILITY_': (['include/constants/abilities.h'], 'ABILITY_NONE'),
        'BALL_': (['include/constants/items.h', 'include/constants/pokeball.h', 'include/constants/*.h'], 'POKEBALL_COUNT'),
    }
    replaced = []
    for prefix, (files, fallback) in checks.items():
        known = constants(prefix, files)
        def fix(m, known=known, fallback=fallback):
            if m.group(0) in known:
                return m.group(0)
            replaced.append(m.group(0))
            return fallback
        c = re.sub(r'\b' + prefix + r'[A-Z0-9_]+\b', fix, c)
    return c, order, replaced


def write_if_changed(path, new):
    if not os.path.exists(path) or open(path).read() != new:  # alleen schrijven bij een wijziging
        open(path, 'w').write(new)


def build_showcase():
    titles = re.findall(r'/\* Title: (.*?) \*/', open(SHOW_PARTY).read())
    c, order, replaced = convert(SHOW_PARTY, SHOW_OUT)
    if replaced:
        sys.exit('showcase.party: onbekende namen: ' + ', '.join(sorted(set(replaced))))
    if len(titles) != len(order):
        sys.exit('showcase.party: %d titels voor %d teams' % (len(titles), len(order)))
    write_if_changed(SHOW_OUT,
        '// Battle sim: showcase-teams. NIET met de hand aanpassen:\n'
        '// gegenereerd door tools/grounded/battle_sim_teams.py uit src/data/battle_sim/showcase.party.\n\n'
        'static const u8 *const sSimShowcaseTitles[] =\n{\n'
        + ''.join('    COMPOUND_STRING("%s"),\n' % x for x in titles) + '};\n\n'
        'static const struct Trainer sSimShowcaseTrainers[] =\n{\n' + c.rstrip() + '\n};\n')
    if os.environ.get('VERBOSE', '1') == '1':
        print('showcase-teams:', len(order))


def main():
    build_showcase()


if __name__ == '__main__':
    main()
