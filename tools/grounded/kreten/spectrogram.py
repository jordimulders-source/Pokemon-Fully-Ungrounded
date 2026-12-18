"""Spectrogrammen naast elkaar op één vel (PIL, geen matplotlib).
python3 tools/grounded/kreten/spectrogram.py uit.png pad1.wav pad2.wav ...
Vertikaal 0–6,7 kHz (logaritmisch kleurbereik 60 dB), horizontaal 100 px per seconde."""
import sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naar_gba
def spec(p, R=13379, n=512, hop=64):
    r, x = naar_gba.lees(p)
    if r != R: x = np.interp(np.linspace(0, len(x)-1, int(len(x)*R/r)), np.arange(len(x)), x)
    W = np.hanning(n); S = np.array([np.abs(np.fft.rfft(x[i:i+n]*W)) for i in range(0, len(x)-n, hop)]).T
    db = 20*np.log10(S/S.max()+1e-9); return np.clip((db+60)/60, 0, 1), len(x)/R
def kleur(v):
    return np.stack([np.clip(v*3-1.2,0,1), np.clip(v*2.2-0.6,0,1)**1.2, np.clip(np.sin(v*np.pi)*0.9+v*0.3,0,1)],-1)
if __name__ == '__main__':
    uit, paden = sys.argv[1], sys.argv[2:]
    rijen = []
    for p in paden:
        s, dur = spec(p); w = int(dur*100); img = Image.fromarray((kleur(s[::-1])*255).astype(np.uint8)).resize((w, 200))
        rijen.append((os.path.basename(p)[:-4], img))
    W = max(i.width for _, i in rijen) + 130; H = sum(i.height + 8 for _, i in rijen)
    vel = Image.new('RGB', (W, H), (20, 20, 20)); d = ImageDraw.Draw(vel); y = 0
    for naam, img in rijen:
        vel.paste(img, (130, y)); d.text((4, y + 4), naam, fill=(255, 255, 255))
        for k in (1000, 3000, 5000): d.text((100, y + 200 - k/6690*200 - 6), f'{k//1000}k', fill=(150, 150, 150))
        for s in range(0, img.width, 100): d.line([(130+s, y+195), (130+s, y+200)], fill=(255, 255, 255))
        y += img.height + 8
    vel.save(uit)
