#!/usr/bin/env python3
"""Battle sim: laat de AI tegen zichzelf vechten in pokeemerald-sim.gba en meld vastlopers.

python3.11 tools/grounded/battle_sim_autotest.py [uitvoermap] [--ungrounded] [--traag] [--seconden N]
  standaard: elk showcase-team één keer aan elke kant + een paar random/Ungrounded-gevechten, zonder move-animaties
  --ungrounded    in plaats daarvan alle 113 Ungrounded-teams als tegenstander (±200 seconden)
  --traag    met move-animaties
  --doubles  alleen de doubles-gevechten
Verdeeld over 4 processen; stopt met nieuwe gevechten na --seconden (standaard 90) en meldt wat niet gedraaid is.
Een gevecht dat 3600 beeldjes lang niet verandert (schade, beurt, actieve Pokémon) is 'VAST': screenshot in de uitvoermap."""
import argparse, os, re, subprocess, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'maptools'))
ROM = os.path.join(REPO, 'pokeemerald-sim.gba')
KINDS = {'random singles': 0, 'random doubles': 1, 'singles': 2, 'doubles': 3}
RANDOM, RANDOM_UNGROUNDED, RANDOM_SHOWCASE, UNGROUNDED, SHOWCASE = 0xFF, 0xFE, 0xFD, 0x100, 0x200
OUTCOMES = {1: 'gewonnen', 2: 'verloren', 3: 'gelijk'}


def symbols():
    out = subprocess.run(['arm-none-eabi-nm', ROM.replace('.gba', '.elf')], capture_output=True, text=True).stdout
    return {p[2]: int(p[0], 16) for p in (l.split() for l in out.splitlines()) if len(p) == 3}


def open_menu(syms, anims=False):
    """Nieuwe emulator in het hoofdmenu van de sim."""
    from emu import Emu
    e = Emu(ROM)
    e.run(400)
    for i in range(60):
        if e.core.memory.u32[syms['gMain'] + 4] & ~1 == syms['MainCB2_Sim'] & ~1:
            break
        e.press('START' if i % 2 else 'A', after=40)
    e.run(60)
    m = e.core.memory
    sb2 = m.u32[syms['gSaveBlock2Ptr']]
    e.opt = sb2 + 0x14
    # optionsTextSpeed:3 ... optionsBattleSceneOff: bit 10
    m.u16[e.opt] = (m.u16[e.opt] & ~7) | 2 | (0 if anims else 0x400)
    m.u8[syms['sSim'] + 15] |= 1  # hasLastBattle: 'Play again' verschijnt na een keer Team Builder in en uit
    for _ in range(4):
        e.press('DOWN', after=6)
    e.press('A', after=20)
    e.press('B', after=20)
    return e


def start(e, syms, kind, player, opponent, seed, autoplay=1):
    """Zet het laatste gevecht klaar en kies 'Play again' (regel 5)."""
    m, sim = e.core.memory, syms['sSim']
    m.u32[syms['gRngValue']] = seed * 0x9E3779B1 & 0xFFFFFFFF
    m.u8[sim + 2] = KINDS[kind]
    m.u16[sim + 4], m.u16[sim + 6] = player, opponent
    m.u8[sim + 14] = seed % 3
    m.u8[sim + 15] |= 1
    m.u8[syms['gBattleSimAutoplay']] = autoplay
    for _ in range(9):
        e.press('UP', after=4)
    for _ in range(4):
        e.press('DOWN', after=4)
    e.press('A', after=60)


def fight(e, syms, job, outdir):
    name, kind, player, opponent, seed = job
    m = e.core.memory
    menu, frames, last, same, turns = syms['MainCB2_Sim'] & ~1, 0, None, 0, 0
    start(e, syms, kind, player, opponent, seed)
    left = False
    while frames < 400000:
        e.press('B', hold=2, after=28)
        frames += 30
        pc = e.core.cpu.pc
        if not (pc < 0x4000 or 0x3000000 <= pc < 0x3008000 or 0x8000000 <= pc < 0xA000000):
            return (job, 'VAST (ontspoord, pc 0x%X)' % pc, turns, frames)  # doorgaan kan de emulator zelf laten hangen
        in_menu = m.u32[syms['gMain'] + 4] & ~1 == menu
        left = left or not in_menu
        if in_menu and (left or frames > 1200):
            e.run(40)
            return (job, OUTCOMES.get(m.u8[syms['sSim'] + 16], 'uitslag %d' % m.u8[syms['sSim'] + 16]) if left else 'NIET GESTART', turns, frames)
        mons = syms['gBattleMons']
        size = SIZE[0]
        now = (tuple(m.u16[mons + size * i] for i in range(4)), m.u8[syms['gBattleResults'] + TURN[0]], tuple(m.u16[mons + size * i + HP[0]] for i in range(4)))
        turns = max(turns, now[1])
        same = same + 30 if now == last else 0
        last = now
        if same > 3600:
            break
    shot = os.path.join(outdir, 'vast_%s.png' % re.sub(r'\W+', '_', name))
    e.shot(shot)
    return (job, 'VAST ' + shot, turns, frames)


SIZE, HP, TURN = [0], [0], [0]


def layout():
    """Offsets uit de debuginfo of, zonder debuginfo, uit een klein los gecompileerd bestand."""
    src = '#include "global.h"\n#include "battle.h"\n#include "pokemon.h"\nconst int a[3] = {sizeof(struct BattlePokemon), offsetof(struct BattlePokemon, hp), offsetof(struct BattleResults, battleTurnCounter)};\n'
    r = subprocess.run('arm-none-eabi-cpp -iquote include -DMODERN=1 -DTESTING=0 -DBATTLE_SIM=1 -DEMERALD -std=gnu17 - | '
                       'arm-none-eabi-gcc -x c -S -o - -mthumb -mabi=apcs-gnu -mcpu=arm7tdmi -std=gnu17 -w -', shell=True, cwd=REPO, input=src, capture_output=True, text=True)
    return [int(x) for x in re.findall(r'\.word\t(\d+)', r.stdout[r.stdout.index('\na:'):])[:3]]


def worker(args):
    jobs, outdir, anims, deadline = args
    syms = symbols()
    SIZE[0], HP[0], TURN[0] = layout()
    e, out = open_menu(syms, anims), []
    for job in jobs:
        if time.time() > deadline:
            out.append((job, 'overgeslagen', 0, 0))
            continue
        out.append(fight(e, syms, job, outdir))
        if out[-1][1].startswith(('VAST', 'NIET')):
            e = open_menu(syms, anims)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('outdir', nargs='?', default='.')
    p.add_argument('--ungrounded', action='store_true')
    p.add_argument('--doubles', action='store_true')
    p.add_argument('--traag', action='store_true')
    p.add_argument('--seconden', type=int, default=90)
    p.add_argument('--zaad', type=int, default=1)
    a = p.parse_args()
    text = open(os.path.join(REPO, 'src/data/battle_sim/showcase_teams.h')).read()
    titles = re.findall(r'COMPOUND_STRING\("(.*?)"\)', text)
    doubles = ['TRAINER_BATTLE_TYPE_DOUBLES' in t for t in re.split(r'\n    \[\d+\] =\n', text)[1:]]
    jobs = []
    for d in (False, True):
        group = [i for i in range(len(titles)) if doubles[i] == d]
        for k, i in enumerate(group):
            j = group[(k + a.zaad) % len(group)]
            jobs.append(('%s - %s' % (titles[i], titles[j]), 'doubles' if d else 'singles', SHOWCASE + i, SHOWCASE + j))
    for k in range(4):
        jobs += [('random singles %d' % k, 'random singles', 0, 0), ('random doubles %d' % k, 'random doubles', 0, 0)]
    jobs += [('showcase - ungrounded s', 'singles', RANDOM_SHOWCASE, RANDOM_UNGROUNDED), ('showcase - ungrounded d', 'doubles', RANDOM_SHOWCASE, RANDOM_UNGROUNDED)]
    if a.ungrounded:
        jobs = [('ungrounded %d' % n, 'doubles' if n % 3 == 0 else 'singles', RANDOM_SHOWCASE, UNGROUNDED + n) for n in range(113)]
    if a.doubles:
        jobs = [j for j in jobs if 'doubles' in j[1]]
    jobs = [j + (a.zaad * 1000 + n + 1,) for n, j in enumerate(jobs)]
    deadline = time.time() + a.seconden
    with Pool(4) as pool:
        rows = [r for part in pool.map(worker, [(jobs[w::4], a.outdir, a.traag, deadline) for w in range(4)]) for r in part]
    bad = [r for r in rows if r[1].startswith(('VAST', 'NIET', 'uitslag'))]
    for job, result, turns, frames in sorted(rows, key=lambda r: r[0][4]):
        print('%-45s %-14s beurten %3d  beeldjes %6d  zaad %d' % (job[0], result, turns, frames, job[4]))
    print('gevechten: %d | overgeslagen: %d | problemen: %d' % (len(rows), sum(r[1] == 'overgeslagen' for r in rows), len(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
