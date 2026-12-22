"""Neemt de animatie van een move op als GIF, in een echt gevecht (wilde Pokémon).
Gebruik: python3.11 tools/grounded/maptools/movegif.py <uitmap> <SPECIES_GEBRUIKER> <MOVE_X> <uit.gif> [SPECIES_TEGENSTANDER] [--hp N]
--vijand: de tegenstander gebruikt de move (de gebruiker doet Splash); neemt alleen die animatie op.
--na N: neem door tot N frames na het eind van de animatie (standaard 40; ±110 voor moves die twee keer raken).
--eerst MOVE_Y N: gebruikt eerst N beurten MOVE_Y (bijv. dam-lagen), neemt daarna pas op.
--zet SYMBOOL OFFSET WAARDE: houdt een byte in een struct vast (keuze die anders willekeurig is).
--hergebruik: niet opnieuw bouwen (zelfde uitmap, gebruiker en move als de vorige keer).
--hp N zet de HP van de gebruiker vóór de beurt op N (voor helende moves die bij volle HP falen).
Bouwt een test-ROM met testrom.py (lv 5, dus gehoorzaam), wacht op het actiemenu, kiest de move
en neemt op vanaf het kiezen van de move tot 40 frames na het eind van de animatie (gAnimScriptActive)."""
import os, sys, time, subprocess
os.environ['TZ'] = 'Etc/GMT-1'; time.tzset()
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
args = [a for a in sys.argv[1:]]
hp = None
vijand = '--vijand' in args
if vijand: args.remove('--vijand')
na_max = 40
if '--na' in args:
    i = args.index('--na'); na_max = int(args[i + 1]); del args[i:i + 2]
eerst, keren = 'MOVE_NONE', 0
if '--eerst' in args:
    i = args.index('--eerst'); eerst, keren = args[i + 1], int(args[i + 2]); del args[i:i + 3]
zet = None  # --zet gBattleStruct 0x2c9 3: houdt die byte (pointer + offset) op die waarde, bijv. de kaart van Pick a Card
if '--zet' in args:
    i = args.index('--zet'); zet = (args[i + 1], int(args[i + 2], 0), int(args[i + 3], 0)); del args[i:i + 4]
hergebruik = '--hergebruik' in args  # test-ROM en savestate van de vorige keer in <uitmap> gebruiken
if hergebruik: args.remove('--hergebruik')
if '--hp' in args:
    i = args.index('--hp'); hp = int(args[i + 1]); del args[i:i + 2]
out, user, move, gif = args[:4]; foe = args[4] if len(args) > 4 else 'SPECIES_PALPACA'
scr = ('setflag FLAG_SYS_POKEMON_GET; givemon %s, 5, move1=%s, move2=%s, move3=MOVE_NONE, move4=MOVE_NONE; '
       'setwildbattle %s, 5; dowildbattle' % ((user, 'MOVE_SPLASH', move, foe) if vijand else (user, move, eerst, foe)))
r = None if hergebruik else subprocess.run(['python3.11', os.path.join(HERE, 'testrom.py'), out, scr], capture_output=True, text=True)
if r and r.returncode: print(r.stdout[-1500:], r.stderr[-1500:]); sys.exit(1)
nm = subprocess.run(['arm-none-eabi-nm', os.path.join(REPO, 'pokeemerald.elf')], capture_output=True, text=True).stdout
sym, keuze = {}, set()
for l in nm.splitlines():
    w = l.split()
    if len(w) == 3:
        sym[w[2]] = int(w[0], 16)
        if w[2] == 'HandleInputChooseAction': keuze.add(int(w[0], 16) & ~1)  # statisch, in meerdere controllers
from emu import Emu, load, debug_script
from PIL import Image
e = Emu(os.path.join(out, 'test.gba')); load(e, os.path.join(out, 'intro.bin'))
mem = e.core.memory
ctrl = lambda: mem.u32[sym['gBattlerControllerFuncs']] & ~1
debug_script(e, 1); e.press('A', after=30)
for _ in range(4000):
    if ctrl() in keuze: break
    e.run(1)
else: sys.exit('geen actiemenu')
for _ in range(keren):  # opbouwbeurten met slot 2
    e.press('A', after=30); e.press('RIGHT', after=10); e.press('A', after=60)
    for _ in range(6000):
        if ctrl() in keuze: break
        e.run(1)
    else: sys.exit('geen nieuwe beurt')
if hp is not None: mem.u16[sym['gBattleMons'] + 42] = hp
BM = 152  # sizeof(struct BattlePokemon): moves op +12 (u16), pp op +37
if vijand:  # de tegenstander krijgt alleen deze move (id gelezen uit slot 2 van de gebruiker)
    mid = mem.u16[sym['gBattleMons'] + 14]
    for k in range(4): mem.u16[sym['gBattleMons'] + BM + 12 + 2 * k] = mid; mem.u8[sym['gBattleMons'] + BM + 37 + k] = 10
e.press('A', after=30)
if keren: e.press('LEFT', after=10)
e.press('A', hold=4, after=0)
# vanaf hier elk frame bewaren (de animatie kan direct beginnen); een doelkeuze meteen bevestigen
doel = sym.get('HandleInputShowTargets', 0) & ~1
frames, actief, na, eerste, laatste = [], False, 0, None, None
for f in range(6000 if vijand else 3000):
    if f < 120 and ctrl() == doel: e.press('A', hold=4, after=0)
    if zet: mem.u8[mem.u32[sym[zet[0]]] + zet[1]] = zet[2]
    e.run(1); frames.append(e.img.to_pil().convert('RGB'))
    if vijand and eerste is None and len(frames) > 30: frames.pop(0)
    on = mem.u8[sym['gAnimScriptActive']]
    if vijand: on = on and mem.u8[sym['gBattleAnimAttacker']] & 1 and mem.u16[sym['gAnimMoveIndex']] == mid
    if on:
        actief, na, laatste = True, 0, f
        if eerste is None: eerste = f
    elif actief:
        na += 1
        if na > na_max: break
if not actief: sys.exit('geen animatie gezien')
fr = [im.resize((480, 320), Image.NEAREST) for im in frames[::2]]
fr[0].save(gif, save_all=True, append_images=fr[1:], duration=33, loop=0)
print('opgenomen:', gif, len(frames), 'frames; animatie %d frames = %.1f s' % (laatste - eerste + 1, (laatste - eerste + 1) / 59.73))
