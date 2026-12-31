"""Cutscene nachtrit opnemen (beeld + geluid) en meten of hij het tempo haalt. Gebruik: python3.11 nachtritvideo.py <romdir> <uitmap> [beeldje waarop B wordt gedrukt]
<romdir> = uitmap van testrom.py met script 1 "warp MAP_SCHROOTHOOP, 40, 45; waitstate" en script 2 "fadescreen FADE_TO_BLACK; special FuNightRide_Start; waitstate; msgbox ..."."""
import os, sys, time, subprocess, wave
os.environ['TZ'] = 'Etc/GMT-12'; time.tzset()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
import numpy as np
from PIL import Image, ImageDraw
from emu import Emu, load
d, out = sys.argv[1:3]; skip = int(sys.argv[3]) if len(sys.argv) > 3 else 0; os.makedirs(out, exist_ok=True); sym = {}
for l in subprocess.run(['arm-none-eabi-nm', REPO + '/pokeemerald.elf'], capture_output=True, text=True).stdout.splitlines():
    w = l.split()
    if len(w) == 3: sym[w[2]] = int(w[0], 16)
e = Emu(d + '/test.gba'); load(e, d + '/intro.bin'); mem = e.core.memory; RATE = 32768; buf = e.core.get_audio_channels(); buf.set_rate(RATE); rec, frames, info = [], [], []; aan = [False]
cb = lambda: mem.u32[sym['gMain'] + 4] & ~1
orig = e.core.run_frame
def rf():
    orig(); s = buf.read(buf.available) if buf.available else []
    if aan[0]:
        rec.extend(s); frames.append(e.img.to_pil().convert('RGB')); p = mem.u32[sym['sNight']]; o = 3840 + 4096 * 2 + 2048 + 32
        info.append((mem.s16[p + o] if p else -1, cb() == sym['CB2_NightRide']))
e.core.run_frame = rf
def script(k, after):
    e.press('START', after=30); e.press('SELECT', after=30)
    for _ in range(5): e.press('DOWN', after=6)
    e.press('A', after=30)
    for _ in range(k - 1): e.press('DOWN', after=6)
    e.press('A', after=after)
script(1, 260); aan[0] = True; script(2, 0)
for i in range(1500):
    e.run(1)
    if skip and info[-1][1] and sum(q for _, q in info) == skip: e.press('B', after=0)
    if len(info) > 300 and not info[-1][1] and any(q for _, q in info): break
e.run(150); q = [i for i, (t, r) in enumerate(info) if r]; print('filmbeelden', len(q), 'van', q[0], 'tot', q[-1], '| terug op kaart:', hex(cb()), hex(sym['CB2_Overworld'] & ~1), '| heap vrij na afloop: sNight =', mem.u32[sym['sNight']])
T = [t for t, r in info if r]; print('gemiste beeldjes', [(i, T[i - 1]) for i in range(1, len(T)) if T[i] == T[i - 1] and T[i] >= 0][:40])
F = frames[q[0] - 20:q[-1] + 120]; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '240x160', '-r', '59.7275', '-i', '-', '-vf', 'scale=960:640:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '15', out + '/v.mp4'], stdin=subprocess.PIPE)
for f in F: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); a = np.array(rec, dtype=np.int16).reshape(-1, 2); k = len(a) / len(frames); a = a[int((q[0] - 20) * k):int((q[-1] + 120) * k)]
w = wave.open(out + '/g.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(a.tobytes()); w.close()
print('geluid per halve seconde', [int(np.sqrt((a[i:i + RATE // 2].astype(float) ** 2).mean())) for i in range(0, len(a), RATE // 2)], 'piek', abs(a.astype(int)).max())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '/v.mp4', '-i', out + '/g.wav', '-c:v', 'copy', '-c:a', 'aac', '-shortest', out + '/nachtrit_rom.mp4'], check=True)
S = [60, 200, 290, 312 + 60, 312 + 110, 312 + 150, 312 + 230, 312 + 310, 312 + 350, 312 + 480, 312 + 512, 312 + 535, 312 + 580, 312 + 650, len(q) + 60]; v = Image.new('RGB', (3 * 484, 5 * 324))
for i, n in enumerate(S): v.paste(frames[min(len(frames) - 1, q[0] + n)].resize((480, 320), 0), (i % 3 * 484, i // 3 * 324))
v.save(out + '/vel.png')
