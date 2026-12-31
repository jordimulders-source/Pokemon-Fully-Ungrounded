"""Bugjacht in de emulator (apentest = willekeurige knoppen, SEC en SEED uit de omgeving): alle warp-landingen, alle scripts (mensen, trainers, items, borden) en per kaart een wild gevecht.
python3.11 sweep.py <map met test.gba en intro.bin (testrom.py)> warps|scripts|wild|aap [deel/totaal] [kaart ...]
Script 1 van de test-ROM: 'warp MAP_START_TOWN, 0; waitstate', script 2: flags + givemon 2x Mewtwo lv 100 + HM's.
Een script wordt rechtstreeks in de scriptcontext gezet, met de speler naast het object. Meldt alleen fouten; screenshot in <map>/."""
import sys, os, re, json, subprocess, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emu import *
R = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
M, WAT = sys.argv[1], sys.argv[2]
DEEL, TOT = map(int, (sys.argv[3] if len(sys.argv) > 3 else '0/1').split('/'))
ALLEEN = sys.argv[4:]
SYM = {}
for l in subprocess.run(['arm-none-eabi-nm', '-n', R + 'pokeemerald.elf'], capture_output=True, text=True).stdout.splitlines():
    q = l.split()
    if len(q) == 3: SYM.setdefault(q[2], []).append(int(q[0], 16))
adr = sorted((v, n) for n, vs in SYM.items() for v in vs if 0x8000000 <= v < 0xA000000)
s = lambda n: SYM[n][0]
CB, OW, SB = s('gMain') + 4, s('CB2_Overworld') & ~1, s('gSaveBlock1Ptr')
CTX, STAT, SLOT = s('sGlobalScriptContext'), s('sGlobalScriptContextStatus'), s('sLockFieldControls')
KEUZE = {a & ~1 for a in SYM['HandleInputChooseAction']}
CR = s('CrashScreen') & ~1; CR2 = min(a for a, _ in adr if a > CR + 4)
G = json.load(open(R + 'data/maps/map_groups.json')); G = [G[g] for g in G['group_order']]
LAY = {l['id']: l for l in json.load(open(R + 'data/layouts/layouts.json'))['layouts'] if 'id' in l}
fout = n_g = 0


def meld(t, shot=None):
    global fout; fout += 1; print('FOUT', t, flush=True)
    if shot: e.shot(f'{M}/{shot}.png')


def crash():
    pc = e.core.cpu.pc
    if CR <= pc < CR2 + 0x400 and m.u16[0x4000208] == 0: return 'foutscherm'
    if not (pc < 0x4000 or 0x2000000 <= pc < 0x2040000 or 0x3000000 <= pc < 0x3008000 or 0x8000000 <= pc < 0xA000000): return f'ontspoord pc={pc:x}'


def cb(): return m.u32[CB] & ~1
def plek(): p = m.u32[SB]; return G[m.u8[p + 4]][m.u8[p + 5]], (m.s16[p], m.s16[p + 2])


def J(k): return json.load(open(R + f'data/maps/{k}/map.json'))


def warp(g, n, w=-1, x=-1, y=-1):
    q = m.u32[SB]                                  # CB2_LoadMap laadt location; pos zet normaal WarpIntoMap
    for d in (s('sWarpDestination'), q + 4):
        m.u8[d], m.u8[d + 1], m.u8[d + 2] = g, n, w & 255
        for o, v in ((4, x), (6, y)): m.u16[d + o] = v & 65535
    if w >= 0: z = J(G[g][n])['warp_events'][w]; x, y = z['x'], z['y']
    m.u16[q], m.u16[q + 2] = x, y
    m.u32[s('gFieldCallback')] = 0; m.u8[s('gMain') + 0x438] = 0
    m.u32[CB] = s('CB2_LoadMap') | 1
    for _ in range(40):
        e.run(10)
        if crash(): return crash()
        if cb() == OW: break
    else: return 'laadt niet'
    for _ in range(30):
        e.run(10)
        if crash(): return crash()
        if m.u8[STAT] == 2 and m.u8[SLOT] == 0: break
    e.run(30); return crash()


def zwart(): return np.asarray(e.img.to_pil().convert('L')).std() < 3


def gevecht(naam):
    """Van de start tot het actiemenu; daarna winnen en terug naar het veld."""
    for i in range(200):
        e.press('A', after=10)
        if crash(): return crash()
        if m.u32[s('gBattlerControllerFuncs')] & ~1 in KEUZE and cb() == s('BattleMainCB2') & ~1: break
    else: return 'geen actiemenu'
    global n_g; n_g += 1
    if os.environ.get('SHOT'): e.shot(f'{M}/g_{n_g}.png')
    m.u8[s('gBattleOutcome')] = 1
    m.u32[s('gBattleMainFunc')] = s('HandleEndTurn_BattleWon') | 1
    for i in range(200):
        e.press('A' if i % 3 else 'B', after=14)
        if crash(): return crash()
        if cb() == OW: return None
    return 'komt niet terug uit het gevecht'


def script(adres, obj=None):
    m.u8[CTX], m.u8[CTX + 1] = 0, 1; m.u32[CTX + 8] = adres; m.u8[SLOT] = 1; m.u8[STAT] = 0
    if obj:
        m.u16[s('gSpecialVar_LastTalked')] = obj
        for i in range(16):
            o = s('gObjectEvents') + i * OE
            if m.u8[o] & 1 and m.u8[o + LID] == obj: m.u8[s('gSelectedObjectEvent')] = i
    soort = ''
    for i in range(260):
        e.press('A' if i < 140 or i % 8 == 0 else 'B', hold=3, after=9)
        if crash(): return crash()
        if cb() == s('BattleMainCB2') & ~1 or cb() == s('CB2_InitBattle') & ~1:
            f = gevecht(''); soort = 'gevecht'
            if f: return f
        if m.u8[STAT] == 2 and cb() == OW: break
        if i > 100 and m.u8[STAT] == 1 and not m.u8[SLOT] and cb() == OW: break   # wandklok: script wacht, speler is vrij (ook in vanilla)
    else: return f'script stopt niet (callback {naam(cb())})'
    e.run(20)
    if m.u8[SLOT]:   # een trainer ernaast kan de speler net gezien hebben: speel door; volgt er een gevecht, dan is het goed
        for i in range(60):
            e.press('A', hold=3, after=9)
            if crash(): return crash()
            if cb() in (s('BattleMainCB2') & ~1, s('CB2_InitBattle') & ~1): return gevecht('')
        return 'speler zit vast na het script'
    return crash()


def naam(a): return next((n for v, n in adr if v & ~1 == a), hex(a))


OE = (SYM['gObjectEvents'][0] and int(subprocess.run(['arm-none-eabi-nm', '-S', R + 'pokeemerald.elf'], capture_output=True, text=True).stdout.split(' gObjectEvents')[0].split()[-2], 16)) // 16
LID = 8
e = Emu(M + '/test.gba'); m = e.core.memory; load(e, M + '/intro.bin'); e.run(30)
debug_script(e, 1); debug_script(e, 2); [e.press('B', after=30) for _ in range(12)]
basis = bytes(e.core.save_raw_state()); t0 = time.time(); n_t = 0
wild = {x['map'] for g in json.load(open(R + 'src/data/wild_encounters.json'))['wild_encounter_groups'] for x in g['encounters'] if 'map' in x}


LOS = ['EventScript_PC', 'StartTown_PokemonCenter_1F_EventScript_Nurse', 'Debug_EventScript_WildFromMap']
def start(r, kaart):
    """Begin van een apenronde: vrij rondlopen, een script van de kaart, of iets algemeens (pc, zuster, winkel, wild gevecht)."""
    z = r.random(); j = J(kaart)
    if z < .4: return
    k = [o['script'] for o in j['object_events'] if o['script'] in SYM and 'FindItem' not in o['script'] and 'attle' not in o['script']] if z < .6 else [x for x in LOS + [q for q in SYM if q.endswith('_Mart_EventScript_Clerk')] if x in SYM]
    if not k: return
    m.u8[CTX], m.u8[CTX + 1] = 0, 1; m.u32[CTX + 8] = SYM[r.choice(k)][0]; m.u8[SLOT] = 1; m.u8[s('gSelectedObjectEvent')] = 1; m.u8[STAT] = 0; e.run(20)


def aap(seed, sec):
    """Willekeurige knoppen op willekeurige kaarten; bij een crash: laatste toetsen + savestate van het begin van de ronde."""
    import random, collections
    global n_t; r = random.Random(seed); gezien = collections.Counter(); lijst = [(g, n, k) for g, l in enumerate(G) for n, k in enumerate(l)]
    while time.time() - t0 < sec:
        g, n, kaart = r.choice(lijst); e.core.load_raw_state(basis); f = warp(g, n, 0 if J(kaart)['warp_events'] else -1); hist = []; n_t += 1
        start(r, kaart)
        begin = bytes(e.core.save_raw_state()); vorig = None; stil = 0
        for i in range(700):
            c = cb(); gezien[c] += 1
            w = {'A': 6, 'B': 2, 'UP': 3, 'DOWN': 3, 'LEFT': 3, 'RIGHT': 3, 'START': 2, 'L': 1, 'R': 1, 'SELECT': 0 if c == OW else 1}
            t, h, a = r.choices(list(w), w.values())[0], r.choice((2, 4, 16, 30)), r.choice((4, 12, 30, 60))
            hist.append((t, h, a)); e.press(t, hold=h, after=a); f = crash()
            nu = hash(bytes(e.img.to_pil().tobytes())); stil = stil + 1 if nu == vorig else 0; vorig = nu
            if stil > 150: f = f'beeld staat 150 knoppen stil in {naam(cb())}'
            if f:
                q = f'{M}/aap_{seed}_{n_t}'; open(q + '.bin', 'wb').write(begin); json.dump(hist, open(q + '.json', 'w'))
                meld(f'aap {seed}: {kaart}, ronde {n_t}, knop {i}, scherm {naam(c)}: {f}', f'aap_{seed}_{n_t}'); break
    print('schermen gezien:', ', '.join(f'{naam(c)} {v}' for c, v in gezien.most_common()))


k = -1
if WAT == 'aap': aap(int(os.environ.get('SEED', 1)) * 100 + DEEL, int(os.environ.get('SEC', 75)))
for g, lijst in enumerate(G if WAT != 'aap' else []):
    for n, kaart in enumerate(lijst):
        if ALLEEN and kaart not in ALLEEN: continue
        k += 1
        if k % TOT != DEEL: continue
        j = json.load(open(R + f'data/maps/{kaart}/map.json')); L = LAY[j['layout']]
        b = np.fromfile(R + L['blockdata_filepath'], '<u2').reshape(L['height'], L['width'])
        if WAT == 'warps':
            for i, w in enumerate(j['warp_events'] or [None]):
                load_ = e.core.load_raw_state(basis); f = warp(g, n, i if w else -1, *( (-1, -1) if w else (5, 5))); n_t += 1
                if f: meld(f'{kaart} warp {i}: {f}', f'w_{kaart}_{i}'); continue
                if plek()[0] != kaart and not w: meld(f'{kaart} warp {i}: nu {plek()}', f'w_{kaart}_{i}')
                if zwart(): meld(f'{kaart} warp {i}: leeg beeld', f'w_{kaart}_{i}')
                p = plek()
                if p[0] == kaart and 0 <= p[1][0] < b.shape[1] and 0 <= p[1][1] < b.shape[0] and b[p[1][1], p[1][0]] >> 10 & 3 and w: 
                    # deur: speler hoort eruit gelopen te zijn
                    meld(f'{kaart} warp {i}: speler staat in een muur op {p[1]}', f'w_{kaart}_{i}')
        elif WAT == 'wild':
            if j['id'] not in wild: continue
            for r in range(3):
                e.core.load_raw_state(basis); f = warp(g, n, 0 if j['warp_events'] else -1); n_t += 1
                e.run(17 * r)
                f = f or script(SYM['Debug_EventScript_WildFromMap'][0])
                if f: meld(f'{kaart} wild: {f}', f'wild_{kaart}')
        else:
            taken = [(o['script'], i + 1, o['x'], o['y']) for i, o in enumerate(j['object_events']) if o['script'] not in ('0x0', 'NULL')]
            taken += [(o['script'], None, o['x'], o['y']) for o in j['bg_events'] if o.get('script')]
            taken += [(o['script'], None, o['x'], o['y']) for o in j['coord_events'] if o.get('script')]
            gezien = set()
            for sc, i, x, y in taken:
                if (sc, i if 'Item' in sc else 0) in gezien: continue
                gezien.add((sc, i if 'Item' in sc else 0))
                H, W = b.shape
                vrij = [(x + dx, y + dy) for a in (1, 2, 3) for dx, dy in ((0, a), (a, 0), (-a, 0), (0, -a)) if 0 <= x + dx < W and 0 <= y + dy < H and not b[y + dy, x + dx] >> 10 & 3]
                px, py = vrij[0] if vrij else (x, y + 1)
                e.core.load_raw_state(basis); f = warp(g, n, -1, px, py); n_t += 1
                f = f or script(SYM[sc][0], i)
                if f: meld(f'{kaart} {sc} ({x},{y}): {f}', f's_{kaart}_{sc.split("_")[-1]}')
print(f'{WAT} {DEEL}/{TOT}: {n_t} getest ({n_g} gevechten), fouten {fout}, {time.time() - t0:.0f} s')
