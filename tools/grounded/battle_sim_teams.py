#!/usr/bin/env python3
"""Battle sim: Ungrounded-teams (Battle Stadium-pool) als tegenstanders.

Jordi, 17 dec: "En als mogelijke teams om tegen te vechten, voeg teams toe uit Ungrounded" (keuze: de Stadium-pool).

Gebruik (alleen opnieuw draaien als de pool of de teams veranderen):
  gh api -H "Accept: application/vnd.github.raw" \
     repos/jordimulders-source/projectgrounded/contents/src/data/trainers.party > /tmp/old_trainers.party
  python3 tools/grounded/battle_sim_teams.py /tmp/old_trainers.party

1. Leest de pool (trainer-id's) uit docs/ungrounded/STADIUM_TEAMS.md.
2. Knipt die trainers uit het Ungrounded-trainers.party -> src/data/battle_sim/ungrounded.party (bron, bewaard).
3. Zet ze met tools/trainerproc om naar C -> src/data/battle_sim/ungrounded_teams.h (alleen in de sim-ROM).
   Foto's, klassen en muziek die in Fully Ungrounded niet meer bestaan krijgen een standaardwaarde.
4. Per gebruikte soort ook types en BST uit de huidige species_info, zodat de sim een soort die niet (meer)
   in de ROM zit kan vervangen door een vergelijkbare (zelfde types, BST het dichtst in de buurt).
5. Zet ook showcase.party (kant-en-klare teams, met de hand te bewerken) om -> showcase_teams.h. Een onbekende
   naam is daar een fout; learnsets en abilities controleren: python3 tools/grounded/battle_sim_check.py.
"""
import os, re, subprocess, sys, glob

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT_DIR = os.path.join(REPO, 'src/data/battle_sim')
PARTY_OUT = os.path.join(OUT_DIR, 'ungrounded.party')
H_OUT = os.path.join(OUT_DIR, 'ungrounded_teams.h')
SHOW_PARTY = os.path.join(OUT_DIR, 'showcase.party')
SHOW_OUT = os.path.join(OUT_DIR, 'showcase_teams.h')


# De evil teams (Aqua, Magma, Rocket, Neo Plasma, Galactic en N) zijn eruit (Jordi, 23 dec: "die mogen ook uit de battle sim")
ERUIT = set('''ARCHIE_SOOTOPOLIS MAXIE_SOOTOPOLIS COLRESS_MAGMA MATT SHELLY_SEAFLOOR_CAVERN TABITHA_MOSSDEEP STADIUM_GIOVANNI
STADIUM_GHETSIS STADIUM_ZINZOLIN STADIUM_ROOD STADIUM_SHADOW_TRIAD STADIUM_PLASMA_GRUNT_M STADIUM_PLASMA_GRUNT_F STADIUM_PETREL PLASMA_NIGEL
STADIUM_CYRUS STADIUM_MARS STADIUM_JUPITER STADIUM_SATURN STADIUM_N'''.split())


def pool_ids():
    ids = []
    for line in open(os.path.join(REPO, 'docs/ungrounded/STADIUM_TEAMS.md')):
        m = re.match(r'^\| ([A-Z0-9_]+) \| \d+ \|', line)
        if m and m.group(1) not in ids and m.group(1) not in ERUIT:
            ids.append(m.group(1))
    return ids


def split_party(text):
    blocks, cur, name = {}, [], None
    for line in text.splitlines():
        m = re.match(r'^=== (TRAINER_[A-Z0-9_]+) ===', line)
        if m:
            if name:
                blocks[name] = cur
            name, cur = m.group(1), [line]
        elif name:
            cur.append(line)
    if name:
        blocks[name] = cur
    return blocks


def constants(prefix, files):
    found = set()
    for f in files:
        for path in glob.glob(os.path.join(REPO, f)):
            found |= set(re.findall(r'\b(' + prefix + r'[A-Z0-9_]+)\b', open(path, errors='ignore').read()))
    return found


def species_hints(species_used):
    """types + BST per soort uit de huidige species_info (ook als de familie uitstaat)."""
    hints = {}
    for path in glob.glob(os.path.join(REPO, 'src/data/pokemon/species_info/*.h')):
        text = open(path, errors='ignore').read()
        for m in re.finditer(r'\[(SPECIES_[A-Z0-9_]+)\]\s*=\s*\{(.*?)\n    \},', text, re.S):
            sp, body = m.group(1), m.group(2)
            if sp not in species_used or sp in hints:
                continue
            stats = [re.search(r'\.base' + s + r'\s*=\s*(\w+)', body) for s in
                     ('HP', 'Attack', 'Defense', 'Speed', 'SpAttack', 'SpDefense')]
            types = re.search(r'\.types\s*=\s*MON_TYPES\(([A-Z_]+)(?:\s*,\s*([A-Z_]+))?\)', body)
            if not all(stats) or not types:
                continue
            values = []
            for st in stats:
                v = st.group(1)
                if not v.isdigit():  # macro (revisie per generatie): eerste getal-#define nemen
                    d = re.search(r'#define\s+' + v + r'\s+(\d+)', text)
                    v = d.group(1) if d else '80'
                values.append(int(v))
            t1 = types.group(1)
            t2 = types.group(2) or t1
            hints[sp] = (t1, t2, sum(values))
    return hints


def main():
    # Zonder argument: alleen de C-header opnieuw maken uit de bewaarde ungrounded.party (dat doet de
    # Makefile bij elke build, zodat types/BST van de vervangingshints altijd die van de huidige data zijn,
    # bv. als een soort Cosmic wordt).
    missing = []
    if len(sys.argv) > 1:
        missing = extract(sys.argv[1])
    build_header(missing)
    build_showcase()


def extract(path):
    old = open(path, errors='ignore').read()
    blocks = split_party(old)
    ids = pool_ids()
    missing = [i for i in ids if 'TRAINER_' + i not in blocks]
    ids = [i for i in ids if 'TRAINER_' + i in blocks]
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(PARTY_OUT, 'w') as f:
        f.write('/* Battle sim: Ungrounded-trainers uit de Battle Stadium-pool (gegenereerd door tools/grounded/battle_sim_teams.py) */\n\n')
        for i in ids:
            f.write('\n'.join(blocks['TRAINER_' + i]).rstrip() + '\n\n')
    return missing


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


def build_header(missing):
    c, order, replaced = convert(PARTY_OUT, H_OUT)

    species_used = sorted(set(re.findall(r'\.species = (SPECIES_[A-Z0-9_]+)', c)))
    hints = species_hints(species_used)

    import io
    f = io.StringIO()
    if True:
        f.write('// Battle sim: Ungrounded-teams (Battle Stadium-pool). NIET met de hand aanpassen:\n')
        f.write('// gegenereerd door tools/grounded/battle_sim_teams.py uit src/data/battle_sim/ungrounded.party.\n\n')
        f.write('static const struct Trainer sSimUngroundedTrainers[] =\n{\n')
        f.write(c.rstrip() + '\n};\n\n')
        f.write('// types en BST van elke gebruikte soort, om ontbrekende soorten te vervangen\n')
        f.write('static const struct SimSpeciesHint sSimSpeciesHints[] =\n{\n')
        for sp in species_used:
            if sp in hints:
                t1, t2, bst = hints[sp]
                f.write('    {%s, %s, %s, %d},\n' % (sp, t1, t2, bst))
        f.write('};\n')
    new = f.getvalue()
    write_if_changed(H_OUT, new)
    if os.environ.get('VERBOSE', '1') == '1':
        print('trainers:', len(order), '| niet gevonden in Ungrounded:', missing)
        print('soorten:', len(species_used), '| zonder types/BST:', [s for s in species_used if s not in hints])
        print('vervangen door standaard:', sorted(set(replaced)))


if __name__ == '__main__':
    main()
