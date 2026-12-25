"""Bewegende schets van de ringen op de muziek (niet voor de ROM). Alles volgt uit de tijd t.
python3 schets.py <1|2> uit.mp4 [slunk|floyl|ooump|klunp]   1 = scheve ringen die vloeiend draaien, 2 = de vorm verandert en draait"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
V, UIT = int(sys.argv[1]), sys.argv[2]
MP3 = 'docs/concept/muziek/previews/fu_vs_bleb_v15_4_slotnoot_1.05s.mp3'
FLORP = sys.argv[3] if len(sys.argv) > 3 else 'slunk'
ROZE, BLAUW = map(np.array, dict(slunk=((248,152,176),(64,112,184)), floyl=((40,40,40),(240,240,240)), ooump=((248,216,80),(208,40,48)), klunp=((248,248,248),(24,24,24)))[FLORP])   # hoofdkleur, neuskleur
KAART = np.array((112,168,112))
HOOFD = Image.open(f'docs/concept/intros/bleb_florp/hoofden/r3/{FLORP}_64.png'); HOOFD = HOOFD.crop(HOOFD.getbbox())
KICK = [i * 60 / 172 for i in range(8)]
ACC = [2.79, 3.31, 3.84, 4.36, 4.88, 5.41]
WISSEL = [KICK[-1]] + ACC      # schets 2: laatste kick + zes accenten
VORM = [0, 4, 'cilinder', 3, 0, 4, 'cilinder', 3]   # bol (de cirkels), kubus, cilinder, piramide, en nog een keer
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
def ringen1(t):
    """Schets 1: alles beweegt aan een stuk door. Het front loopt gelijkmatig naar buiten (op elke kick precies een ring verder),
    de draaiing heeft een vaste snelheid, de accenten zijn een zachte zwelling en de slotnoot trekt alles in 1,1 s naar binnen."""
    im = np.empty((H, B, 3)); im[:] = KAART
    if t >= STIL: im[:] = ROZE; return im
    front = S * (t / (60 / 172) + 1)    # op de laatste kick (2,44) is het beeld vol
    dij = .8 + .2 * min(t / KICK[-1], 1)    # de rechte cirkels dijen zacht uit, zodat er tot de draai niets stilvalt
    front *= dij
    if front > 170: im[:] = ROZE
    th = np.pi * t / (60 / 172 * 1.5)
    A = 15 * (1 - np.exp(-max(t - KICK[-1], 0) / .7))    # pas spiralen als alle cirkels er zijn
    p = np.clip((t - SLOT) / (STIL - SLOT), 0, 1); krimp = (1 - p) ** 1.3
    zwel = 1 + .16 * sum(np.exp(-(t - a) / .16) * (1 - np.exp(-(t - a) / .02)) for a in ACC + [SLOT] if t >= a)
    for n in range(N, 0, -1):
        R = min(S * n * dij * zwel, front) * krimp
        if front < S * dij * (n - 1) or R < 1: continue
        f = th + n * .55
        im[np.hypot(X - A * krimp * np.cos(f), Y - A * krimp * np.sin(f)) < R] = BLAUW if n % 2 else ROZE
    return im
def driehoek(t):
    """Slot van schets 2 bij Klunp: de piramide draait rechtop, sluit zich tot precies de omtrek van zijn hoofd (2x) en blijft hangen tot de BLEH."""
    q = np.clip((t - SLOT) / .95, 0, 1); g = glad(q)
    th = sum(np.pi * uit((t - a) / .5) for a in WISSEL) + 7 * np.pi / 6 * uit(q)      # eindigt met de punt omhoog
    y0 = 18 * g; f = th
    x, y = X * np.cos(f) + (Y - y0) * np.sin(f), (Y - y0) * np.cos(f) - X * np.sin(f)
    d = straal(x, y, 3, .8 + .2 * g)
    front = 88 + 300 * (1 - g) ** 1.5
    n = np.ceil(d / (S * (1 - .15 * g)) + 5 * max(t - SLOT, 0) * g)    # de ringen blijven naar binnen lopen, ook als hij hangt
    im = np.empty((H, B, 3)); im[:] = ROZE; im[n % 2 == 1] = BLAUW
    im[d > front - 9] = ROZE; im[d > front] = BLAUW
    return im
def beeld(t):
    im = np.empty((H, B, 3)); im[:] = KAART if t < KICK[-1] + .2 else ROZE
    if V == 1: im = ringen1(t)
    elif FLORP == 'klunp' and SLOT <= t < BLEH: im = driehoek(t)
    elif t >= STIL: im[:] = ROZE
    else:
        dicht = 1 - (1 - np.clip((t - SLOT) / (STIL - SLOT), 0, 1)) ** 1.3    # de laatste piramide krimpt de hele slotnoot lang
        # draaiing: elke accent een ruk van een halve slag die uitloopt
        th = sum(np.pi * uit((t - a) / .5) for a in WISSEL) + 1.5 * np.pi * np.clip((t - SLOT) / (STIL - SLOT), 0, 1)
        ex = sum(uit((t - a) / .15) for a in WISSEL) / 7
        k = sum(t >= a for a in WISSEL)
        for n in range(N, 0, -1):
            if t < SLOT and n <= 8:
                j = n - 1
                if t < KICK[j]: continue
                g = uit((t - KICK[j] + .05) / .16); R = S * (n - 1) + S * g
            elif t < KICK[-1]: continue
            else: R = min(S * n, S * 7 + (t - KICK[-1]) / .12 * S * 8)
            R = R * (1 - dicht)
            if R < 1: continue
            if True:
                f = th + n * .09 * ex * (1 - glad(dicht * 2.5)); x = X*np.cos(f)+Y*np.sin(f); y = Y*np.cos(f)-X*np.sin(f)
                oud, nu = VORM[max(k - 1, 0)], VORM[k]
                m = uit((t - WISSEL[k-1]) / .12) if k else 1
                d = straal(x, y, oud, 1 if oud == 'cilinder' else .8) * (1 - m) + straal(x, y, nu, 1 if nu == 'cilinder' else .8) * m
            im[d < R] = BLAUW if n % 2 else ROZE
        for a in WISSEL:                   # klap: twee beelden omgekeerde kleuren
            if 0 <= t - a < .034: 
                bl = (im == BLAUW).all(-1); im[:] = BLAUW; im[bl] = ROZE
    p = Image.fromarray(im.astype('uint8'))
    if t >= BLEH:
        d = ImageDraw.Draw(p)
        # BLEH: achtergrond klapt om naar de neuskleur, het hoofd veert op en springt per snareslag dichterbij
        z = 2 + .45 * sum(t >= q for q in SNARE) + .5 * np.exp(-(t - BLEH) / .05)
        if t < RIFF:
            d.rectangle((0, 0, 240, 160), fill=tuple(int(v) for v in BLAUW))
            h = HOOFD.resize((round(HOOFD.width * z), round(HOOFD.height * z)), 0); p.paste(h, (120 - h.width // 2, 80 - h.height // 2), h)
        else: d.rectangle((0, 0, 240, 160), fill='white'); d.text((120, 80), 'gevecht', font=ImageFont.load_default(24), fill='black', anchor='mm')
    return p.resize((720, 480), 0)
pr = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x480','-r','60','-i','-','-i',MP3,
    '-t','8.6','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',UIT], stdin=subprocess.PIPE)
vel = Image.new('RGB', (720 * 4 // 2, 480 * 4 // 2))
toon = [.2, 1.1, 2.4, 2.72, 3.1, 3.7, 4.2, 4.7, 5.2, 5.5, 5.62, 5.8, 6.1, 6.5, 7.0, 7.3] if FLORP == 'klunp' else [.2, 1.1, 2.4, 2.55, 2.72, 3.1, 3.7, 4.2, 4.7, 5.2, 5.5, 5.56, 5.65, 5.9, 6.3, 7.3]
for i in range(int(8.6 * 60)):
    b = beeld(i / 60); pr.stdin.write(b.tobytes())
    for j, q in enumerate(toon):
        if i == round(q * 60): vel.paste(b.resize((360, 240)), (j % 4 * 360, j // 4 * 240))
pr.stdin.close(); pr.wait()
vel.save(f'/tmp/claude-0/s/336544652305/scratchpad/vel{V}.png')
