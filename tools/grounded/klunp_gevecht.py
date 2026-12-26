#!/usr/bin/env python3
"""Een nummer onder een echt gevecht met Klunp (Jordi, 26 dec: "geef Klunp een Beheeyem met Dimensional Warp [...] wij vechten met een
Singulord, moves mogen random, is puur voor het idee"). Bouwt tijdelijk een test-ROM (nummer op 661, team en muziek van Klunp aangepast),
zet alle bestanden precies terug en neemt op vanaf de gevechtsintro, met geluid. HP wordt nergens aangepast: het is een echt gevecht.
Gebruik (hoofdmap): python3.11 tools/grounded/klunp_gevecht.py <werkmap> <naam zonder mus_fu_> <seconden> [neem]   (neem = niet opnieuw bouwen)
Vooraf de midi maken (fu_klunp.py). Daarna `make -j4` voor een schone ROM. Uitvoer: <werkmap>/<naam>.mp4 en <naam>_vel.png"""
import os, re, subprocess, sys, time, wave
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MT = os.path.abspath('tools/grounded/maptools'); sys.path.insert(0, MT)
werk, naam, sec = os.path.abspath(sys.argv[1]), sys.argv[2], float(sys.argv[3])
os.makedirs(werk, exist_ok=True)
SCRIPT = ('setflag FLAG_SYS_POKEMON_GET; ' + ('setflag FLAG_KLUNP_EIGEN_THEMA;' if naam == 'vs_klunp' else '') + ' givemon SPECIES_SINGULORD, 63, move1=MOVE_COSMIC_POWER, move2=MOVE_DARK_PULSE, move3=MOVE_DRAGON_PULSE, move4=MOVE_EVENT_HORIZON; '
          'trainerbattle_no_intro TRAINER_KLUNP, TestMap_Text_KlunpDefeat')
TEAM = """BEHEEYEM
Level: 62
Ability: Dimensional Warp
IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 0 Spe
- Shadow Ball
- Signal Beam
- Thunderbolt
- Recover

"""
if len(sys.argv) < 5:
    B = ['include/constants/songs.h', 'sound/song_table.inc', 'sound/songs/midi/midi.cfg', 'src/pokemon.c', 'src/data/trainers.party']
    oud = {f: open(f).read() for f in B}
    def zet(f, a, b):
        s = open(f).read(); assert s.count(a) == 1, (f, a, s.count(a)); open(f, 'w').write(s.replace(a, b))
    try:
        if naam not in ('vs_klunp', 'vs_bleb'):                     # die twee zitten al in de game
          m = re.search(r'#define MUS_FU_VS_KLUNP.*\n', oud[B[0]]).group(0); zet(B[0], m, m + '#define MUS_FU_%s 661\n' % naam.upper())
          r = '\tsong mus_fu_vs_klunp, MUSIC_PLAYER_BGM, 0 @ 660\n'; zet(B[1], r, r + '\tsong mus_fu_%s, MUSIC_PLAYER_BGM, 0\n' % naam)
          open(B[2], 'a').write('mus_fu_%s.mid: -E -R50 -G_fu -V120\n' % naam)
          zet(B[3], 'return MUS_FU_VS_BLEB;', 'return MUS_FU_%s;' % naam.upper())
        s = oud[B[4]]; i = s.index('SIGILYPH', s.index('=== TRAINER_KLUNP ===')); j = s.index('=== TRAINER_FLOYL ===', i)
        open(B[4], 'w').write(s[:i] + TEAM + s[j:])
        r = subprocess.run([sys.executable, MT + '/testrom.py', werk, SCRIPT], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stdout[-2500:] + r.stderr[-1500:])
        open(werk + '/test.nm', 'w').write(subprocess.run(['arm-none-eabi-nm', 'pokeemerald.elf'], capture_output=True, text=True).stdout)
    finally:
        for f in B: open(f, 'w').write(oud[f])
os.environ['TZ'] = 'Etc/GMT-12'; time.tzset()
import numpy as np
from PIL import Image, ImageDraw
from emu import Emu, load
sym, keuze = {}, set()
for l in open(werk + '/test.nm'):
    w = l.split()
    if len(w) == 3:
        sym[w[2]] = int(w[0], 16)
        if w[2] == 'HandleInputChooseAction': keuze.add(int(w[0], 16) & ~1)
e = Emu(werk + '/test.gba'); load(e, werk + '/intro.bin'); mem = e.core.memory
RATE = 32768; buf = e.core.get_audio_channels(); buf.set_rate(RATE)
rec, n, vel, orig = [], [0], [], e.core.run_frame
vid = werk + '/v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '240x160', '-r', '59.7275', '-i', '-',
                      '-vf', 'scale=720:480:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', vid], stdin=subprocess.PIPE)
def rf():
    orig()
    s = buf.read(buf.available) if buf.available else []
    if n[0] or mem.u32[sym['sTransitionData']]:
        rec.extend(s); im = e.img.to_pil().convert('RGB'); p.stdin.write(im.tobytes())
        if n[0] % 120 == 0: vel.append((n[0], im))
        n[0] += 1
e.core.run_frame = rf
e.press('START', after=30); e.press('SELECT', after=30)
for _ in range(5): e.press('DOWN', after=6)
e.press('A', after=30); e.press('A', after=0)
for i in range(900):
    if n[0]: break
    e.run(1)
else: sys.exit('gevecht start niet')
N, beurt, wacht = int(sec * 59.7275), 0, 0
ctrl = lambda: mem.u32[sym['gBattlerControllerFuncs']] & ~1
while n[0] < N and not mem.u8[sym['gBattleOutcome']]:
    if ctrl() in keuze:
        e.run(35)                                                   # even nadenken, zoals een speler
        print('beurt %d op %.1f s, HP %d tegen %d' % (beurt + 1, n[0] / 59.7275, mem.u16[sym['gBattleMons'] + 42], mem.u16[sym['gBattleMons'] + 152 + 42]))
        e.press('A', after=40)
        doel = beurt % 4                                            # cursor staat op de vorige move: met de knoppen erheen
        if mem.u8[sym['gMoveSelectionCursor']] % 2 != doel % 2: e.press('RIGHT' if doel % 2 else 'LEFT', after=15)
        if mem.u8[sym['gMoveSelectionCursor']] // 2 != doel // 2: e.press('DOWN' if doel // 2 else 'UP', after=15)
        e.press('A', after=20); beurt += 1
    elif wacht > 150:                                               # tekst die op een knop wacht
        e.press('A', after=0); wacht = 0
    else:
        e.run(1); wacht += 1
h = mem.u32[sym['gMPlayInfo_BGM']]; print('nummer:', [k for k, v in sym.items() if v == h and k.startswith('mus_')])
print('uitslag', mem.u8[sym['gBattleOutcome']], 'op %.1f s' % (n[0] / 59.7275))
if mem.u8[sym['gBattleOutcome']]: e.run(min(120, max(0, N - n[0])))
p.stdin.close(); p.wait()
a = np.array(rec, dtype=np.int16).reshape(-1, 2).astype(float)
for c in (0, 1):                                                    # losse tikken van mGBA overbruggen, zoals in movevideo.py
    x = a[:, c]
    for i in np.where(abs(np.diff(x)) > 12000)[0]:
        lo, hi = max(0, i - 16), min(len(x) - 1, i + 17); x[lo:hi + 1] = np.linspace(x[lo], x[hi], hi + 1 - lo)
a = a.astype(np.int16)
w = wave.open(werk + '/g.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(a.tobytes()); w.close()
d = n[0] / 59.7275
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', werk + '/g.wav', '-c:v', 'copy', '-af', 'volume=2dB,afade=t=out:st=%.2f:d=1.5' % (d - 1.5),
                '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{werk}/{naam}.mp4'], check=True)
k = Image.new('RGB', (240 * 6, 160 * -(-len(vel) // 6)))
for i, (t, im) in enumerate(vel):
    ImageDraw.Draw(im).text((3, 2), '%.0f s' % (t / 59.7275), fill='white', stroke_width=1, stroke_fill='black'); k.paste(im, (i % 6 * 240, i // 6 * 160))
k.save(f'{werk}/{naam}_vel.png'); print('klaar, %.1f s, piek %d' % (d, abs(a.astype(int)).max()))
