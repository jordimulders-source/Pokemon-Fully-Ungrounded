#!/usr/bin/env python3
"""Battle sim: speelt move-animaties af in een doubles-gevecht en meet hoeveel van de 64 sprites ze gebruiken.

python3.11 tools/grounded/battle_sim_animtest.py            alle eigen (FU) moves
python3.11 tools/grounded/battle_sim_animtest.py --alles    alle moves (±2 minuten)
python3.11 tools/grounded/battle_sim_animtest.py 966 433    alleen deze move-nummers
64 = vol: CreateSprite geeft dan het scherm 'Out of sprite slots' en de game staat stil ('LOOPT NIET AF');
CreateSpriteUnchecked/CreateSpriteAndAnimate laten alleen een deeltje weg. 'Geen animatie gezien' = de move mislukte hier."""
import os, re, subprocess, sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'maptools')]
import battle_sim_autotest as sim


def move_names():
    src = '#include "constants/moves.h"\n' + open(os.path.join(sim.REPO, 'include/constants/moves.h')).read()
    body = re.sub(r'//[^\n]*', '', src[src.index('MOVE_NONE'):])
    names, n = {}, -1
    for name, val in re.findall(r'(\w+)(?:\s*=\s*(\w+))?\s*,', body):
        n = (int(val) if val.isdigit() else {v: k for k, v in names.items()}.get(val, n)) if val else n + 1
        names.setdefault(n, name)
        if name == 'MOVES_COUNT':
            break
    return names


def worker(moves):
    syms = sim.symbols()
    sim.SIZE[0], sim.HP[0], sim.TURN[0] = sim.layout()
    e = sim.open_menu(syms, True)
    m, S = e.core.memory, syms['gSprites']
    sim.start(e, syms, 'doubles', sim.SHOWCASE + 26, sim.SHOWCASE + 27, 5, autoplay=0)  # zelf kiezen
    menus = {int(l.split()[0], 16) & ~1 for l in subprocess.run(
        ['arm-none-eabi-nm', sim.ROM.replace('.gba', '.elf')], capture_output=True, text=True).stdout.splitlines() if l.endswith(' HandleInputChooseAction')}
    for _ in range(300):
        if m.u32[syms['gBattlerControllerFuncs']] & ~1 in menus:
            break
        e.press('B', after=10)
    else:
        sys.exit('geen actiemenu')
    e.run(40)
    state, out = e.core.save_raw_state(), []
    for move in moves:
        e.core.load_raw_state(state)
        for k in range(4):
            m.u16[syms['gBattleMons'] + 12 + 2 * k] = move
            m.u8[syms['gBattleMons'] + 37 + k] = 10
        for k in range(4):  # de gebruiker is altijd het eerst; hoge verdediging, zodat niemand vroeg uitvalt
            m.u16[syms['gBattleMons'] + sim.SIZE[0] * k + 6] = 1 if k else 999
            m.u16[syms['gBattleMons'] + sim.SIZE[0] * k + 4] = m.u16[syms['gBattleMons'] + sim.SIZE[0] * k + 10] = 999
        for _ in range(4):
            e.press('A', after=12)
        best, seen, off, bad = 0, False, 0, ''
        for n in range(1500):
            if n % 30 == 0:
                e.core.set_keys(0)
            if n % 30 == 2:
                e.core.set_keys()
            e.core.run_frame()
            pc = e.core.cpu.pc
            if not (pc < 0x4000 or 0x3000000 <= pc < 0x3008000 or 0x8000000 <= pc < 0xA000000):
                bad = 'ontspoord'
                break
            if m.u8[syms['gAnimScriptActive']] and m.u16[syms['gAnimMoveIndex']] == move:
                seen, off = True, 0
                if n % 2 == 0:
                    best = max(best, sum(m.u8[S + 68 * k + 62] & 1 for k in range(64)))
            elif seen:
                off += 1
                if off > 20:
                    break
        else:
            bad = 'LOOPT NIET AF' if seen else ''
        out.append((move, best, bad or ('' if seen else 'geen animatie gezien')))
    return out


if __name__ == '__main__':
    names = move_names()
    args = [int(a) for a in sys.argv[1:] if a.isdigit()]
    count = next(n for n, k in names.items() if k in ('MOVES_COUNT', 'MOVES_COUNT_GEN9'))
    own = [n for n, k in names.items() if n < count and re.search(k + r',\s*// FU', open(os.path.join(sim.REPO, 'include/constants/moves.h')).read())]
    todo = args or (list(range(1, count)) if '--alles' in sys.argv else own)
    with Pool(4) as pool:
        rows = sorted((r for part in pool.map(worker, [todo[i::4] for i in range(4)]) for r in part), key=lambda r: -r[1])
    for move, best, note in rows:
        if best >= 56 or note or len(rows) < 70:
            print('%4d %-28s sprites %2d %s' % (move, names[move][5:], best, 'VOL!' if best >= 64 else note))
    print('moves: %d | vol: %d | geen animatie: %d' % (len(rows), sum(r[1] >= 64 for r in rows), sum(bool(r[2]) for r in rows)))
