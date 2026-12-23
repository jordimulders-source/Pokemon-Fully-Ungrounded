"""Titelscherm (of de opening) opnemen, met beeld en geluid, vanaf het aanzetten van de game.
Gebruik: python3.11 tools/grounded/maptools/titelvideo.py <rom.gba> <naam> <uitmap> [beelden] [titel|begin] [stap van het vel] [save.sav] [beeld waarop Start wordt ingedrukt]
titel = opening overslaan en opnemen vanaf het titelscherm; begin = opnemen vanaf het aanzetten. De repo moet dezelfde build bevatten.
Maakt <naam>.mp4 en <naam>_vel.png."""
import os, sys, subprocess, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import numpy as np
from PIL import Image, ImageDraw
from emu import Emu, KEYS
rom, naam, out = sys.argv[1:4]
N = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
mode = sys.argv[5] if len(sys.argv) > 5 else 'titel'
step = int(sys.argv[6]) if len(sys.argv) > 6 else 60
os.makedirs(out, exist_ok=True)
sym = {}
for l in subprocess.run(['arm-none-eabi-nm', REPO + '/pokeemerald.elf'], capture_output=True, text=True).stdout.splitlines():
    w = l.split()
    if len(w) == 3: sym[w[2]] = int(w[0], 16)
start = int(sys.argv[8]) if len(sys.argv) > 8 else -9
e = Emu(rom, sys.argv[7] if len(sys.argv) > 7 else None); buf = e.core.get_audio_channels(); buf.set_rate(32768)
def init_title():
    m = e.core.memory; return m.u32[sym['gMain'] + 4] & ~1 == sym['CB2_InitTitleScreen'] & ~1
if mode == 'titel':
    for i in range(400):
        e.press('START', after=8) if i % 2 else e.run(8)
        if init_title(): break
    else: sys.exit('titelscherm niet bereikt')
elif buf.available: buf.read(buf.available)
vid = f'{out}/{naam}_v.mp4'; rec, vel = [], []
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '240x160', '-r', '59.7275', '-i', '-',
                      '-vf', 'scale=960:640:flags=neighbor', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '19', vid], stdin=subprocess.PIPE)
if buf.available: buf.read(buf.available)
for n in range(N):
    if n == start: e.core.set_keys(KEYS['START'])
    elif n == start + 4: e.core.set_keys()
    e.core.run_frame()
    if buf.available: rec.extend(buf.read(buf.available))
    f = e.img.to_pil().convert('RGB'); p.stdin.write(f.tobytes())
    if n % step == 0: vel.append((n, f.copy()))
p.stdin.close(); p.wait()
a = np.array(rec, dtype=np.int16).reshape(-1, 2); wav = f'{out}/{naam}.wav'
w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(32768); w.writeframes(a.tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{out}/{naam}.mp4'], check=True)
os.remove(vid); os.remove(wav)
o = Image.new('RGB', (240 * 7, 160 * -(-len(vel) // 7)))
for i, (n, f) in enumerate(vel):
    ImageDraw.Draw(f).text((3, 2), str(n), fill='white', stroke_width=1, stroke_fill='black'); o.paste(f, (i % 7 * 240, i // 7 * 160))
o.save(f'{out}/{naam}_vel.png')
