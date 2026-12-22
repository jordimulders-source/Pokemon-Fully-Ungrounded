"""Gevechtsvideo met geluid (cries horen): wilde verschijning + send-out + één beurt (move 1).
Gebruik: python3.11 tools/grounded/maptools/sendoutvideo.py <romdir> <k> <naam> <uitmap>
<romdir> = uitmap van testrom.py (test.gba, intro.bin) plus een kopie van pokeemerald.elf als test.elf;
debugscript k bijv. 'givemon SPECIES_X, 50; setwildbattle SPECIES_X, 50; dowildbattle'.
Maakt <uitmap>/<naam>.mp4 (720x480, met audio), <naam>.wav en <naam>.png (actiemenu)."""
import os, sys, time, subprocess, wave
os.environ['TZ'] = 'Etc/GMT-1'; time.tzset()
REPO = '/home/user/Pokemon-Fully-Ungrounded'
sys.path.insert(0, REPO + '/tools/grounded/maptools')
import numpy as np
from emu import Emu, load
d, k, naam, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
os.makedirs(out, exist_ok=True)
nm = subprocess.run(['arm-none-eabi-nm', d + '/test.elf'], capture_output=True, text=True).stdout
sym, keuze = {}, set()
for l in nm.splitlines():
    w = l.split()
    if len(w) == 3:
        sym[w[2]] = int(w[0], 16)
        if w[2] == 'HandleInputChooseAction': keuze.add(int(w[0], 16) & ~1)
e = Emu(d + '/test.gba'); load(e, d + '/intro.bin')
mem = e.core.memory
RATE = 32768
buf = e.core.get_audio_channels(); buf.set_rate(RATE)
rec, frames, on = [], [], [False]
orig = e.core.run_frame
def rf():
    orig(); av = buf.available
    if av:
        s = buf.read(av)
        if on[0]: rec.extend(s)
    if on[0]: frames.append(bytes(e.img.to_pil().convert('RGB').tobytes()))
e.core.run_frame = rf
ctrl = lambda: mem.u32[sym['gBattlerControllerFuncs']] & ~1
e.press('START', after=30); e.press('SELECT', after=30)
for _ in range(5): e.press('DOWN', after=6)
e.press('A', after=30)
for _ in range(k - 1): e.press('DOWN', after=6)
on[0] = True
e.press('A', after=200)
e.press('A', after=0)
for f in range(3000):
    if ctrl() in keuze: break
    e.run(1)
else: sys.exit(naam + ': geen actiemenu')
e.run(40)
e.img.to_pil().convert('RGB').save(f'{out}/{naam}.png')
e.press('A', after=30); e.press('A', after=0)
for f in range(3000):
    if ctrl() in keuze or mem.u8[sym['gBattleOutcome']]: break
    if f > 600 and f % 120 == 0: e.press('A', after=0)   # tekst die op A wacht
    e.run(1)
e.run(30)
on[0] = False
# video
W, H = 240, 160
vid = f'{out}/{naam}_v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '59.7275',
                      '-i', '-', '-vf', 'scale=720:480:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '20', vid], stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(fr)
p.stdin.close(); p.wait()
a = np.array(rec, dtype=np.int16).reshape(-1, 2).astype(np.float64)
for c in (0, 1):   # mGBA-bursts lineair overbruggen
    x = a[:, c]; bad = np.where(abs(np.diff(x)) > 12000)[0]
    for i in bad:
        lo, hi = max(0, i - 16), min(len(x) - 1, i + 17); x[lo:hi + 1] = np.linspace(x[lo], x[hi], hi + 1 - lo)
wav = f'{out}/{naam}.wav'
w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE)
w.writeframes(np.clip(a, -32768, 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{out}/{naam}.mp4'], check=True)
os.remove(vid)
print(naam, 'ok', len(frames), 'frames', 'uitkomst', mem.u8[sym['gBattleOutcome']])
