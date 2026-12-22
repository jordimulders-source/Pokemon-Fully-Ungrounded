"""Video met geluid + GIF's van een move die meerdere beurten duurt (Concerto, Rollout), van beide kanten.
Gebruik: python3.11 tools/grounded/maptools/movevideo.py <uitmap> <SPECIES_GEBRUIKER> <MOVE_X> <naam> <beurten> [SPECIES_TEGENSTANDER]
Meerdere moves uit één ROM: zet er ' + ' tussen (per move de vijf/zes argumenten na <uitmap>); alles wordt tegelijk opgenomen (max. 4 moves).
Bouwt één test-ROM en neemt daarna 'speler' en 'vijand' tegelijk op (twee processen). Per kant: <naam>_<kant>.mp4,
<naam>_<kant>_<beurt>.gif en in <uitmap>/<naam>_<kant>/ losse frames (f<beurt>_<frame>.png, elke 12 frames; frame 0 = begin van de animatie).
De gebruiker is lv 50, de andere battler lv 100 (overleeft alle beurten) en doet Splash. Bouw daarna de gewone ROM opnieuw (make -j4)."""
import os, sys, time, subprocess, wave
os.environ['TZ'] = 'Etc/GMT-1'; time.tzset()
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
kant, nr = None, 0
if sys.argv[1] in ('speler', 'vijand'): kant = sys.argv.pop(1); nr = int(sys.argv.pop(1))
if kant is None:
    out, groepen = sys.argv[1], [[]]
    for a in sys.argv[2:]:
        if a == '+': groepen.append([])
        else: groepen[-1].append(a)
    zet = 'setflag FLAG_SYS_POKEMON_GET; givemon %s, %d, move1=%s, move2=%s, move3=MOVE_NONE, move4=MOVE_NONE; setwildbattle %s, %d; dowildbattle'
    scripts = []
    for g in groepen:
        user, move, foe = g[0], g[1], g[4] if len(g) > 4 else 'SPECIES_SLOWPOKE'
        scripts += [zet % (user, 50, move, 'MOVE_SPLASH', foe, 100), zet % (foe, 100, 'MOVE_SPLASH', move, user, 50)]
    r = subprocess.run(['python3.11', HERE + '/testrom.py', out, *scripts], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stdout[-1500:] + r.stderr[-1500:])
    open(out + '/test.nm', 'w').write(subprocess.run(['arm-none-eabi-nm', REPO + '/pokeemerald.elf'], capture_output=True, text=True).stdout)
    ps = [subprocess.Popen(['python3.11', os.path.abspath(__file__), k, str(2 * i + j), out, *g]) for i, g in enumerate(groepen) for j, k in enumerate(('speler', 'vijand'))]
    sys.exit(max(p.wait() for p in ps))
out, user, move, naam, beurten = sys.argv[1:6]; beurten = int(beurten)
import numpy as np
from PIL import Image
from emu import Emu, load
sym, keuze = {}, set()
for l in open(out + '/test.nm'):
    w = l.split()
    if len(w) == 3:
        sym[w[2]] = int(w[0], 16)
        if w[2] == 'HandleInputChooseAction': keuze.add(int(w[0], 16) & ~1)
werk = f'{out}/{naam}_{kant}'; os.makedirs(werk, exist_ok=True)
e = Emu(out + '/test.gba'); load(e, out + '/intro.bin'); mem = e.core.memory
RATE = 32768; buf = e.core.get_audio_channels(); buf.set_rate(RATE)
rec, frames, on = [], [], [False]; orig = e.core.run_frame
def rf():
    orig(); av = buf.available
    if av:
        s = buf.read(av)
        if on[0]: rec.extend(s)
    if on[0]: frames.append(e.img.to_pil().convert('RGB'))
e.core.run_frame = rf
ctrl = lambda: mem.u32[sym['gBattlerControllerFuncs']] & ~1
e.press('START', after=30); e.press('SELECT', after=30)
for _ in range(5): e.press('DOWN', after=6)
e.press('A', after=30)
for _ in range(nr): e.press('DOWN', after=6)
e.press('A', after=30)
def menu():
    for f in range(4000):
        if ctrl() in keuze: return
        if f % 90 == 89: e.press('A', after=0)
        e.run(1)
    sys.exit(kant + ': geen actiemenu')
menu()
BM, B = 152, sym['gBattleMons']; doet, ander = (0, 1) if kant == 'speler' else (1, 0)
m1, m2 = mem.u16[B + 12], mem.u16[B + 14]; mid, splash = (m1, m2) if kant == 'speler' else (m2, m1)
for b, m in ((doet, mid), (ander, splash)):
    if b == 1:
        for k in range(4): mem.u16[B + BM + 12 + 2 * k] = m; mem.u8[B + BM + 37 + k] = 10
on[0] = True
begin, eind, bezig = [], [], False
e.press('A', after=30); e.press('A', hold=4, after=0)
for f in range(beurten * 1500):
    e.run(1)
    a = mem.u8[sym['gAnimScriptActive']] and mem.u16[sym['gAnimMoveIndex']] == mid and mem.u8[sym['gBattleAnimAttacker']] == doet
    if a and not bezig: begin.append(len(frames)); bezig = True
    if not a and bezig:
        eind.append(len(frames)); bezig = False
    if len(eind) == beurten and len(frames) > eind[-1] + 100: break
    if not a and ctrl() in keuze: e.press('A', after=10); e.press('A', hold=4, after=0)
on[0] = False
for i, (b, z) in enumerate(zip(begin, eind), 1):
    print(f'{kant} beurt {i}: {z - b} frames = {(z - b) / 59.73:.1f} s')
    for f in range(b, z + 8, 12): frames[f].save(f'{werk}/f{i}_{f - b:03d}.png')
    fr = [im.resize((480, 320), Image.NEAREST) for im in frames[b - 6:z + 40:2]]
    fr[0].save(f'{out}/{naam}_{kant}_{i}.gif', save_all=True, append_images=fr[1:], duration=33, loop=0)
vid, wav = f'{werk}/v.mp4', f'{werk}/geluid.wav'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '240x160', '-r', '59.7275', '-i', '-',
                      '-vf', 'scale=720:480:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '20', vid], stdin=subprocess.PIPE)
for im in frames: p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
a = np.array(rec, dtype=np.int16).reshape(-1, 2).astype(np.float64)
for c in (0, 1):   # mGBA-bursts lineair overbruggen
    x = a[:, c]
    for i in np.where(abs(np.diff(x)) > 12000)[0]:
        lo, hi = max(0, i - 16), min(len(x) - 1, i + 17); x[lo:hi + 1] = np.linspace(x[lo], x[hi], hi + 1 - lo)
w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(a.astype(np.int16).tobytes()); w.close()
print(kant, 'piek', int(abs(a).max()), 'rms per 0,5 s', [int(np.sqrt((a[i:i + RATE // 2] ** 2).mean())) for i in range(0, len(a), RATE // 2)])
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{out}/{naam}_{kant}.mp4'], check=True)
