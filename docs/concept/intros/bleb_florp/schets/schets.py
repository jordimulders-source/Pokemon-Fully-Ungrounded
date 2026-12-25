"""Bewegende schets van de ringen op de muziek (niet voor de ROM). Alles volgt uit de tijd t.
python3 schets.py <1|2> uit.mp4   1 = scheve ringen die vloeiend draaien, 2 = de vorm verandert en draait"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
V, UIT = int(sys.argv[1]), sys.argv[2]
MP3 = 'docs/concept/muziek/previews/fu_vs_bleb_v15_4_slotnoot_1.05s.mp3'
ROZE, BLAUW, DONKER, KAART = map(np.array, ((248,152,176),(64,112,184),(32,48,96),(112,168,112)))
KICK = [i * 60 / 172 for i in range(8)]
ACC = [2.79, 3.31, 3.84, 4.36, 4.88, 5.41]
SLOT, STIL, BLEH, SNARE, RIFF = 5.58, 6.70, 7.08, [7.41, 7.50, 7.59], 7.67
B, H, N, S = 240, 160, 15, 18.2
Y, X = np.mgrid[0:H, 0:B]; X = X - 119.5; Y = Y - 79.5
uit = lambda p: 1 - (1 - np.clip(p, 0, 1)) ** 3
glad = lambda p: (lambda q: q * q * (3 - 2 * q))(np.clip(p, 0, 1))
# omtrek van een cilinder (rechte zijden, bolle boven- en onderkant) als straal per hoek
_a = np.linspace(0, np.pi / 2, 721); _k = np.linspace(.01, 2, 4000)
def _can(a, w=.68, h=.86, b=.24):
    x, y = _k * np.cos(a), _k * np.sin(a)
    binnen = (x <= w) & (y <= h + b * np.sqrt(np.clip(1 - (x / w) ** 2, 0, 1)))
    return _k[binnen].max()
CAN = np.array([_can(a) for a in _a])
def straal(x, y, hoeken, mix):
    r = np.hypot(x, y)
    if hoeken == 'cilinder':
        return r * (1 - mix) + mix * r / np.interp(np.arctan2(abs(y), abs(x)), _a, CAN)
    if not hoeken or mix <= 0: return r
    a = np.arctan2(y, x); st = 2 * np.pi / hoeken
    return r * (1 - mix) + mix * r * np.cos((a % st) - st / 2) / np.cos(st / 2) * 1.25
def beeld(t):
    im = np.empty((H, B, 3)); im[:] = KAART if t < KICK[-1] + .2 else ROZE
    if t >= STIL: im[:] = ROZE
    else:
        dicht = uit((t - SLOT) / .22)
        # draaiing: elke accent een ruk van een halve slag die uitloopt
        th = sum(np.pi * uit((t - a) / .5) for a in ACC)
        if V == 1: th = np.pi * t / (60 / 172 * 1.5)    # vaste snelheid: een hele slag per twee accenten
        ex = glad((t - 2.44) / 2.6) if V == 1 else sum(uit((t - a) / .15) for a in ACC) / 6
        na = [i for i, a in enumerate(ACC) if t >= a]
        k = na[-1] if na else -1
        vorm = [4, 'cilinder', 3, 0, 4, 'cilinder']    # kubus, cilinder, piramide, bol, kubus, cilinder
        for n in range(N, 0, -1):
            if t < SLOT and n <= 8:
                j = n - 1
                if t < KICK[j]: continue
                g = uit((t - KICK[j] + .05) / .16); R = S * (n - 1) + S * g
            elif t < KICK[-1] + .1: continue
            else: R = S * n
            R = R * (1 - dicht) + (9 if n == 1 else 0) * dicht
            if R < 1: continue
            if V == 1:
                A = 15 * ex * (1 - dicht); f = th + n * .55
                x, y = X - A * np.cos(f), Y - A * np.sin(f); d = np.hypot(x, y)
            else:
                f = (th + n * .09 * ex) * (1 - dicht); x = X*np.cos(f)+Y*np.sin(f); y = Y*np.cos(f)-X*np.sin(f)
                oud = vorm[k-1] if k > 0 else 0; nu = vorm[k] if k >= 0 else 0
                m = uit((t - ACC[k]) / .12) if k >= 0 else 0
                d = straal(x, y, oud, 1 if oud == 'cilinder' else .8) * (1 - m) + straal(x, y, nu, 1 if nu == 'cilinder' else .8) * m if t < SLOT else straal(x, y, nu, .8 * (1 - dicht))
            im[d < R] = BLAUW if n % 2 else ROZE
        if t >= SLOT + .22:
            im[:] = ROZE; tr = 1.5 * np.sin(t * 90); im[np.hypot(X - tr, Y) < 9 + 2 * np.sin(t * 40)] = BLAUW
        for a in ACC:                      # klap: twee beelden omgekeerde kleuren
            if 0 <= t - a < .034: 
                bl = (im == BLAUW).all(-1); im[:] = BLAUW; im[bl] = ROZE
    p = Image.fromarray(im.astype('uint8'))
    if t >= BLEH:
        d = ImageDraw.Draw(p)
        z = 1 + .35 * sum(t >= s for s in SNARE)
        if t - BLEH < .034: d.rectangle((0, 0, 240, 160), fill=tuple(DONKER))
        if t < RIFF: d.text((120, 80), 'HOOFD', font=ImageFont.load_default(int(44 * z)), fill=tuple(DONKER), anchor='mm')
        else: d.rectangle((0, 0, 240, 160), fill='white'); d.text((120, 80), 'gevecht', font=ImageFont.load_default(24), fill='black', anchor='mm')
    return p.resize((720, 480), 0)
pr = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x480','-r','60','-i','-','-i',MP3,
    '-t','8.6','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',UIT], stdin=subprocess.PIPE)
vel = Image.new('RGB', (720 * 4 // 2, 480 * 4 // 2))
toon = [1.1, 2.7, 3.0, 3.25, 3.5, 3.78, 4.3, 4.8, 5.1, 5.35, 5.45, 5.56, 5.62, 5.67, 6.2, 7.2]
for i in range(int(8.6 * 60)):
    b = beeld(i / 60); pr.stdin.write(b.tobytes())
    for j, q in enumerate(toon):
        if i == round(q * 60): vel.paste(b.resize((360, 240)), (j % 4 * 360, j // 4 * 240))
pr.stdin.close(); pr.wait()
vel.save(f'/tmp/claude-0/s/336544652305/scratchpad/vel{V}.png')
