"""Gevechtsintro opnemen (beeld + geluid) vanaf de start van de transitie tot in het gevecht.
Gebruik: python3.11 tools/grounded/maptools/introvideo.py <romdir> <k> <naam> <uitmap> [beelden na de start, standaard 900]
<romdir> = uitmap van testrom.py; de repo moet nog dezelfde build bevatten (pokeemerald.elf). Debugscript k bijv.
'givemon SPECIES_MEWTWO, 100; setwildbattle SPECIES_X, 70; special BattleSetup_StartLegendaryBattle; waitstate'.
Maakt <uitmap>/<naam>.mp4 (met audio), <naam>.gif en <naam>_vel.png (contactvel, elke 15 beelden) en meldt hoe lang de
transitie duurt."""
import os, sys, time, subprocess, wave
os.environ['TZ'] = 'Etc/GMT-12'; time.tzset()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import numpy as np
from PIL import Image, ImageDraw
from emu import Emu, load
d, k, naam, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
N = int(sys.argv[5]) if len(sys.argv) > 5 else 900
os.makedirs(out, exist_ok=True)
sym = {}
for l in subprocess.run(['arm-none-eabi-nm', REPO + '/pokeemerald.elf'], capture_output=True, text=True).stdout.splitlines():
    w = l.split()
    if len(w) == 3: sym[w[2]] = int(w[0], 16)
e = Emu(d + '/test.gba'); load(e, d + '/intro.bin')
mem = e.core.memory
RATE = 32768
buf = e.core.get_audio_channels(); buf.set_rate(RATE)
rec, frames, info = [], [], []
trans = lambda: mem.u32[sym['sTransitionData']]
orig = e.core.run_frame
def rf():
    orig()
    s = buf.read(buf.available) if buf.available else []
    if trans() or frames:
        rec.extend(s)
        frames.append(e.img.to_pil().convert('RGB'))
        info.append(bool(trans()))
e.core.run_frame = rf
e.press('START', after=30); e.press('SELECT', after=30)
for _ in range(5): e.press('DOWN', after=6)
e.press('A', after=30)
for _ in range(k - 1): e.press('DOWN', after=6)
e.press('A', after=0)
for i in range(600):
    if frames: break
    e.run(1)
    if i == 200: e.press('A', after=0)
else: sys.exit('transitie start niet')
while len(frames) < N: e.run(1)
print('transitie:', sum(info), 'beelden =', round(sum(info) / 59.7275, 2), 's')
vid = f'{out}/{naam}_v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '240x160', '-r', '59.7275', '-i', '-',
                      '-vf', 'scale=960:640:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '18', vid], stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
a = np.array(rec, dtype=np.int16).reshape(-1, 2)
wav = f'{out}/{naam}.wav'
w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(a.tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{out}/{naam}.mp4'], check=True)
os.remove(vid); os.remove(wav)
g = [f.resize((480, 320), 0) for f in frames[:sum(info) + 90:3]]
g[0].save(f'{out}/{naam}.gif', save_all=True, append_images=g[1:], duration=50, loop=0)
sel = list(range(0, min(len(frames), sum(info) + 150), 15))
vel = Image.new('RGB', (240 * 6, 160 * -(-len(sel) // 6)))
for i, n in enumerate(sel):
    f = frames[n].copy(); ImageDraw.Draw(f).text((3, 2), str(n), fill='white', stroke_width=1, stroke_fill='black')
    vel.paste(f, (i % 6 * 240, i // 6 * 160))
vel.save(f'{out}/{naam}_vel.png')
