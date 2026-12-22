"""Titelscherm en hoofdmenu ronde 1: schetsen op 240x160. Hergebruikt de lagen van de gevechtsintro's (niets nieuw getekend
behalve de letters FULLY UNGROUNDED). Gebruik: python3.11 docs/concept/interface/titel_r1/maak.py"""
import os, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(H + '/../../../..')
sys.path[:0] = [R + '/tools/grounded', H + '/../menus_r1']
import numpy as np
from PIL import Image, ImageDraw
import mamallpa_intro as mm, realm_intro as re_
import importlib.util
sp = importlib.util.spec_from_file_location('menus', H + '/../menus_r1/maak.py')
src = open(H + '/../menus_r1/maak.py').read()
menus = {'__file__': H + '/../menus_r1/maak.py', '__name__': 'menus'}
exec(compile(src[:src.index('def start_a')], 'menus', 'exec'), menus)
T, tw, kn, box, icon = (menus[k] for k in ('T', 'tw', 'kn', 'box', 'icon'))
WH, NV, NL, SD, LB, W2 = menus['W'], menus['NV'], menus['NL'], menus['SD'], menus['LB'], (24, 27, 43)
dark, light = menus['dark'], menus['light']

# ---- lagen van de Realm-intro's opvangen zonder de spelbestanden te overschrijven
tmp = tempfile.mkdtemp(); os.makedirs(tmp + '/src/data')
re_.OUT = re_.REPO = tmp
scenes, casts, cur = [], [], re_.compose
def grab(ls): scenes.append(ls); return cur(ls)
cast0 = re_.cast
def grabc(a, sil, x, y, col, k): casts.append((sil, x, y, col, k)); return cast0(a, sil, x, y, col, k)
re_.compose, re_.cast = grab, grabc
stdout, sys.stdout = sys.stdout, open(os.devnull, 'w'); re_.main(); sys.stdout = stdout
KUN, PUM, YAK, FLOOR = scenes[:4]

def small(sil, h):
    w = round(sil.shape[1] * h / sil.shape[0])
    return (np.array(Image.fromarray((sil * 255).astype(np.uint8)).resize((w, h), Image.BOX)) > 127).astype(int)
def world(k, h=112, base=158, cx=120):
    """wereld k (0 lucht, 1 land, 2 diepte) met de schaduw op hoogte h, voeten op base"""
    a = cur([KUN, PUM, YAK][k]); sil, _, _, col, al = casts[k]; s = small(sil, h)
    a = cast0(a, s, cx - s.shape[1] // 2, base - h, col, al)
    if k == 2:
        f = cur(FLOOR); m = FLOOR[0][0][:, :240] > 0; a[m] = f[m]
    return a

# ---- logo
G = {'F': '######## ######## ###..... ###..... ###..... ######.. ######.. ###..... ###..... ###..... ###.....',
     'U': '###..### ###..### ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## .######.',
     'L': '###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ######## ########',
     'Y': '###..### ###..### ###..### ###..### ######## .######. ..####.. ..####.. ..####.. ..####.. ..####..',
     'N': '###..### ####.### ####.### ######## ######## ######## ###.#### ###.#### ###..### ###..### ###..###',
     'G': '.######. ######## ###..### ###..... ###..... ###.#### ###.#### ###..### ###..### ######## .######.',
     'R': '#######. ######## ###..### ###..### ###..### #######. ######.. ###.###. ###..### ###..### ###..###',
     'O': '.######. ######## ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## .######.',
     'D': '#######. ######## ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## #######.',
     'E': '######## ######## ###..... ###..... ###..... ######.. ######.. ###..... ###..... ######## ########'}
def version(cols, edge, text='FULLY UNGROUNDED'):
    w = sum(6 if c == ' ' else 10 for c in text) + 2; m = np.zeros((16, w), bool); x = 2
    for c in text:
        if c != ' ':
            m[2:13, x:x + 8] |= np.array([[q == '#' for q in r] for r in G[c].split()])
        x += 6 if c == ' ' else 10
    p = np.pad(m, 2); o = np.zeros_like(p)
    for dy in (-1, 0, 1, 2):
        for dx in (-1, 0, 1): o |= np.roll(p, (dy, dx), (0, 1))
    im = Image.new('RGBA', (p.shape[1], p.shape[0]))
    for y, x in zip(*np.where(o)): im.putpixel((int(x), int(y)), edge + (255,))
    for y, x in zip(*np.where(p)):
        k = (y - 4) / 10; c = cols[0] if k < .3 else cols[1] if k < .55 else cols[2]
        im.putpixel((int(x), int(y)), c + (255,))
    return im
def logo():
    i = Image.open(R + '/graphics/title_screen/pokemon_logo.png'); a = i.convert('RGBA'); bg = i.getpixel((0, 0))
    for y in range(i.height):
        for x in range(i.width):
            if i.getpixel((x, y)) == bg: a.putpixel((x, y), (0, 0, 0, 0))
    return a.crop(a.getbbox())
LOGO = logo()
CHROME = [(255, 255, 255), (216, 224, 240), (160, 176, 208)], (24, 24, 56)
GOLD = [(255, 250, 208), (255, 220, 104), (240, 160, 56)], (72, 28, 40)
def title(a, y=4, style=CHROME, start=True, fg=WH):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)) if not isinstance(a, Image.Image) else a.copy()
    im.paste(LOGO, (120 - LOGO.width // 2, y), LOGO)
    v = version(*style); im.paste(v, (120 - v.width // 2, y + LOGO.height - 3), v)
    if start:
        s = 'Press Start'; T(im, 120 - tw(s) // 2, 143, s, fg, SD)
    return im

# ---- A: de berg, met het uur van de dag
PAL = mm.palettes(); SKY, FAR, MOU, LAND = mm.make_sky(), mm.make_far(), mm.make_mountain(), mm.make_fore()
def berg(s, dy=42, dl=12):
    a = np.array(PAL['Sky'][s])[SKY][:160, :240].astype(float)
    for img, nm, d in ((FAR, 'Far', 24), (MOU, 'Mountain', dy), (LAND, 'Land', dl)):
        q = np.zeros_like(img); q[d:] = img[:max(0, 160 - d)]
        q = q[:, :240]; a = np.where((q > 0)[..., None], np.array(PAL[nm][s])[q], a)
    return a

# ---- B: Mamallpa wordt wakker (haar gekozen model, groot)
HER = mm.make_her()
def mama(dy, tint, add, ogen=True):
    a = berg(0, 160)
    img, m = HER['noarm']; face = HER['hole']
    for y in range(160 - dy):
        for x in range(240):
            if m[y, x]: a[y + dy, x] = np.clip(img[y, x] * tint + add, 0, 255)
    rgb = HER['rgb']
    for x0, y0, x1, y1 in mm.EYES:
        for y in range(y0 - 1, y1 + 2):
            for x in range(x0 - 1, x1 + 2):
                e = ((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + .5)) ** 2 + ((y - (y0 + y1) / 2) / ((y1 - y0) / 2 + .5)) ** 2 < 1
                Y, X = y + mm.HY + dy, x + mm.HX
                if e and Y < 160:
                    a[Y, X] = np.clip(rgb[y, x] * 1.15, 0, 255) if ogen else np.array([34, 32, 44]) + (14 if y < y1 - 1 else -14)
    return a

# ---- C: drie werelden naast elkaar, schuine naden
def drie():
    pos = [(41, 92, 146), (120, 92, 156), (200, 92, 152)]
    ws = [world(k, h, b, 120) for k, (x, h, b) in enumerate(pos)]
    a = np.zeros((160, 240, 3))
    for y in range(160):
        s1, s2 = 92 - y // 5, 172 - y // 5
        for x in range(240):
            k = 0 if x < s1 else 1 if x < s2 else 2
            sx = x - pos[k][0] + 120
            a[y, x] = ws[k][y, min(239, max(0, sx))]
            if x in (s1, s1 + 1, s2, s2 + 1): a[y, x] = (255, 244, 208)
    return a

# ---- hoofdmenu
TEAM = ['coathief', 'sunperor', 'moonkey', 'zapacha', 'mosaguar', 'cryomet']
BLU, GRN, GRY = menus['BLU'], menus['GRN'], menus['GRY']
def strook(back):
    im = title(back, start=False); d = ImageDraw.Draw(im); y = 94
    d.rectangle([0, y, 239, 159], fill=NV); d.line([0, y, 239, y], fill=SD); d.line([0, y + 1, 239, y + 1], fill=NL)
    T(im, 8, y + 3, 'Jordi', WH, SD); T(im, 8, y + 17, 'Startstad', LB, SD, 'small'); T(im, 8, y + 28, '12:34   3 badges', LB, SD, 'small')
    for i, n in enumerate(TEAM):
        s = icon(n); im.paste(s, (92 + i * 24, y + 6), s)
    for i, (n, c) in enumerate((('Continue', GRN), ('New Game', BLU), ('Options', GRY))):
        kn(d, 6 + i * 78, 139, 71, 16, c, i == 0); T(im, 6 + i * 78 + 36 - tw(n) // 2, 139, n, WH, dark(c, .45))
    return im
def kaart(back):
    im = Image.fromarray(np.clip(back, 0, 255).astype(np.uint8)); im = Image.blend(im, Image.new('RGB', im.size, (8, 8, 28)), .35)
    d = ImageDraw.Draw(im)
    d.rectangle([12, 12, 227, 101], fill=NV); d.rectangle([12, 12, 227, 101], outline=WH)
    d.polygon([(13, 13), (100, 13), (83, 30), (13, 30)], fill=GRN); T(im, 20, 14, 'Continue', WH, dark(GRN, .45))
    T(im, 220, 15, 'Startstad', LB, SD, 'small', True)
    s = icon(TEAM[0])
    for i, n in enumerate(TEAM):
        s = icon(n); im.paste(s, (20 + i * 33, 33), s)
    for i, (a, b) in enumerate((('Name', 'Jordi'), ('Time', '12:34'), ('Badges', '3'), ('Pokédex', '87'))):
        x, y = 22 + i % 2 * 104, 68 + i // 2 * 15; T(im, x, y, a, LB, SD, 'small'); T(im, x + 88, y, b, WH, SD, 'small', True)
    for i, (n, c) in enumerate((('New Game', BLU), ('Options', GRY))):
        kn(d, 12, 108 + i * 23, 215, 18, dark(c, .85)); T(im, 20, 109 + i * 23, n, WH, dark(c, .45))
    return im

def vel(rows, name):
    cw, ch = 484, 344; w = max(len(r) for r in rows); o = Image.new('RGB', (w * cw - 4, len(rows) * ch), (20, 20, 28)); d = ImageDraw.Draw(o)
    from PIL import ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
    for j, r in enumerate(rows):
        for i, (t, im) in enumerate(r):
            d.text((i * cw + 4, j * ch + 2), t, fill=(255, 255, 255), font=f); o.paste(im.resize((480, 320), 0), (i * cw, j * ch + 21))
    o.save(f'{H}/{name}.png')

if __name__ == '__main__':
    A = [title(berg(s), style=CHROME if s != 1 else GOLD) for s in range(3)]
    n = np.array([.42, .48, .78])
    B = [title(mama(42, n, np.array([2, 4, 16]), o)) for o in (False, True)]
    D = [title(world(k, 92, (150, 156, 152)[k]), style=(GOLD, CHROME, CHROME)[k]) for k in range(3)]
    C = title(drie(), style=GOLD)
    vel([[('A  De berg - nacht', A[0]), ('A  ochtend/avond', A[1]), ('A  dag (volgt je klok)', A[2])],
         [('B  Mamallpa slaapt', B[0]), ('B  na Start: ogen open', B[1]), ('C  Drie werelden tegelijk', C)],
         [('D  Drie werelden om de beurt - lucht', D[0]), ('D  land', D[1]), ('D  diepte', D[2])]], 'titel_schetsen')
    vel([[('Menu 1  Strook onder het titelbeeld', strook(berg(1))), ('Menu 2  Kaart met je avontuur', kaart(berg(1)))]], 'hoofdmenu_schetsen')
