"""Graphics voor Concerto (signature Krickestro): concertzaal (achtergrond) en orkest (effectsprites). Draaien vanuit de repo (python3.11)."""
import math, struct
from PIL import Image, ImageDraw
S = 'graphics/battle_anims/sprites/fu_concerto_'
B = 'graphics/battle_anims/backgrounds/fu_concert_hall'
c5 = lambda r, g, b: (r * 8, g * 8, b * 8)
# 1 contour, 2-4 hout, 5-7 koper, 8 wit, 9-10 grijs, 11-12 rood, 13-14 roze, 15 goudgloed (zelfde volgorde als sFuConcertoPal)
PAL = [c5(12, 18, 12), c5(5, 3, 6), c5(15, 6, 3), c5(23, 11, 4), c5(29, 18, 8), c5(20, 13, 3), c5(28, 21, 5), c5(31, 29, 15),
       c5(31, 31, 31), c5(24, 23, 23), c5(11, 10, 13), c5(17, 4, 5), c5(28, 8, 9), c5(31, 19, 25), c5(31, 27, 30), c5(31, 26, 10)]
K = 8  # tekenen op 8x, per pixel de meest voorkomende kleur


class Doek:
    def __init__(s, w, h): s.w, s.h = w, h; s.im = Image.new('L', (w * K, h * K), 0); s.d = ImageDraw.Draw(s.im)
    def q(s, pts): return [(x * K, y * K) for x, y in pts]
    def poly(s, c, *pts): s.d.polygon(s.q(pts), fill=c)
    def oval(s, c, x, y, rx, ry): s.d.ellipse([(x - rx) * K, (y - ry) * K, (x + rx) * K, (y + ry) * K], fill=c)
    def lijn(s, c, w, *pts): s.d.line(s.q(pts), fill=c, width=int(w * K), joint='curve')
    def klaar(s, contour=True, hoek=0):
        im = s.im.rotate(hoek, Image.NEAREST) if hoek else s.im
        out = Image.new('P', (s.w, s.h), 0); p, a = out.load(), im.load()
        for x in range(s.w):
            for y in range(s.h):
                t = {}
                for i in range(1, K, 2):
                    for j in range(1, K, 2): v = a[x * K + i, y * K + j]; t[v] = t.get(v, 0) + 1
                if t.get(0, 0) < 9: t.pop(0, None); p[x, y] = max(t, key=t.get)
        if contour:
            q = out.copy().load()
            for x in range(s.w):
                for y in range(s.h):
                    if q[x, y] == 0 and any(0 <= x + i < s.w and 0 <= y + j < s.h and q[x + i, y + j] > 1 for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): p[x, y] = 1
        return out


def strip(naam, frames):
    w, h = frames[0].size; im = Image.new('P', (w, h * len(frames)), 0); im.putpalette([v for c in PAL for v in c])
    for i, f in enumerate(frames): im.paste(f, (0, i * h))
    im.save(S + naam + '.png')


def viool(stok):
    d = Doek(32, 32)
    # rechtop getekend, daarna gekanteld
    d.oval(2, 16, 22, 6.6, 5.6); d.oval(2, 16, 14.5, 5.2, 4.6); d.oval(3, 15.6, 21.6, 5.8, 4.9); d.oval(3, 15.6, 14.2, 4.4, 3.9)
    d.oval(4, 13.8, 20, 2.6, 2.6); d.oval(4, 14, 13.2, 1.9, 1.9)
    for x in (10, 22): d.oval(0, x, 18.1, 1.6, 1.5)                      # taille
    d.poly(1, (15, 3), (17, 3), (17, 19), (15, 19))                      # toets
    d.poly(2, (14.4, 1), (17.6, 1), (17.6, 4), (14.4, 4))
    d.lijn(1, 1, (12.4, 17), (12.4, 20.5)); d.lijn(1, 1, (19.6, 17), (19.6, 20.5))
    d.lijn(8, .9, (13.6, 21.5), (18.4, 21.5)); d.poly(1, (15, 23), (17, 23), (17, 27), (15, 27))
    im = d.im.rotate(-38, Image.NEAREST); d.im = im; d.d = ImageDraw.Draw(im)
    x = stok * 5                                                         # strijkstok schuift heen en weer
    d.lijn(1, 1.9, (3 + x, 27 - x * .35), (25 + x, 9 - x * .35)); d.lijn(8, .9, (3 + x, 27 - x * .35), (25 + x, 9 - x * .35))
    return d.klaar()


def trompet(toon):
    d = Doek(32, 32); o = -1.2 * toon
    d.lijn(6, 2.2, (3, 17 + o), (23, 17 + o)); d.lijn(7, .9, (3, 16.4 + o), (22, 16.4 + o))
    d.d.rounded_rectangle([7 * K, (17 + o) * K, 20 * K, (23.5 + o) * K], radius=3 * K, outline=6, width=int(1.7 * K))
    d.lijn(5, 1, (9, 23 + o), (18, 23 + o))
    d.poly(6, (20, 15.8 + o), (24, 14 + o), (28, 9.5 + o), (28, 24.5 + o), (24, 20 + o), (20, 18.2 + o))
    d.poly(7, (21, 16 + o), (24.5, 14.4 + o), (27.6, 10.5 + o), (27.6, 15 + o), (24, 16.6 + o))
    d.poly(5, (22, 18.4 + o), (28, 20 + o), (28, 24.5 + o), (24, 20 + o))
    d.oval(5, 28, 17 + o, 1.5, 7.4); d.oval(2, 28.2, 17 + o, .8, 5.6)
    for i, x in enumerate((10.5, 13.5, 16.5)):
        dip = 1.5 if toon and i != 1 else 0
        d.lijn(5, 1.7, (x, 13.5 + o + dip), (x, 21 + o)); d.oval(8, x, 13 + o + dip, 1.1, .9)
    d.lijn(7, 2.6, (2, 17 + o), (3.6, 17 + o))
    return d.klaar(hoek=18)


def pauk(slag):
    d = Doek(32, 32)
    for a, b in ((8, 5), (24, 27), (16, 16)): d.lijn(10, 1.4, (a, 24), (b, 30.4))
    d.d.pieslice([4 * K, 3 * K, 28 * K, 29 * K], 0, 180, fill=11)
    d.d.pieslice([5 * K, 4 * K, 20 * K, 27 * K], 20, 170, fill=12); d.oval(13, 10, 20.5, 1.6, 2.6)
    d.oval(6, 16, 15.6, 12.6, 4.4); d.oval(9, 16, 15.2, 11.2, 3.3); d.oval(8, 14.5, 14.8, 8, 2.1)
    for x in (6, 16, 26): d.lijn(7, 1.3, (x, 16.5 + (x == 16) * 2.6), (x, 21 + (x == 16) * 1.5))
    for i, (sx, tx) in enumerate(((3, 12), (29, 20))):
        neer = slag == i
        punt = (tx, 13) if neer else (tx - (3 if sx > 16 else -3) * -1, 3)
        d.lijn(4, 1.3, (sx, 7 if neer else 11), punt); d.oval(8, *punt, 2, 1.8)
    return d.klaar()


def bekkens(open_):
    d = Doek(32, 32); g = 7.5 if open_ else 1.4
    for z in (-1, 1):
        x = 16 + z * g
        d.poly(5, (x, 3), (x + z * 3.4, 10), (x + z * 3.4, 22), (x, 29))
        d.oval(6, x, 16, 3.2, 13); d.oval(7, x - .6, 12, 1.4, 7); d.oval(5, x, 16, 1.3, 2.6)
        d.lijn(12, 2, (x + z * 3, 16), (x + z * 6, 18))
    if not open_:
        for a in range(0, 360, 45):
            r = 15 if a % 90 else 13
            if a in (90, 270): continue
            d.lijn(8, 1, (16 + 9 * math.cos(math.radians(a)), 16 + 9 * math.sin(math.radians(a))), (16 + r * math.cos(math.radians(a)), 16 + r * math.sin(math.radians(a))))
    return d.klaar()


def noot(soort, licht, mid):
    d = Doek(16, 16)
    if soort == 0:
        d.oval(mid, 5.5, 12, 3.4, 2.6); d.lijn(mid, 1.7, (8, 12), (8, 2)); d.poly(mid, (8, 1.4), (13, 5), (13, 9), (11.4, 6.4), (8, 5.4)); d.oval(licht, 4.6, 11.2, 1.4, 1)
    elif soort == 1:
        d.oval(mid, 4, 12.2, 2.9, 2.2); d.oval(mid, 11.6, 10.8, 2.9, 2.2); d.lijn(mid, 1.5, (6, 12), (6, 3)); d.lijn(mid, 1.5, (13.6, 10.6), (13.6, 1.8))
        d.poly(mid, (5.3, 2.6), (14.4, .8), (14.4, 4), (5.3, 5.8)); d.oval(licht, 3.3, 11.6, 1.2, .9); d.oval(licht, 10.9, 10.2, 1.2, .9)
    else:
        d.oval(mid, 6.4, 11.8, 3.6, 2.8); d.lijn(mid, 1.7, (9.2, 11.6), (9.2, 1.4)); d.oval(licht, 5.4, 11, 1.4, 1)
    return d.klaar()


strip('viool', [viool(0), viool(1)]); strip('trompet', [trompet(0), trompet(1)])
strip('pauk', [pauk(0), pauk(1)]); strip('bekkens', [bekkens(1), bekkens(0)])
strip('noot', [noot(s, l, m) for l, m in ((8, 15), (8, 13)) for s in (0, 1, 2)])
# notenbalk: segment van 8 breed, vijf lijnen
bk = Image.new('P', (8, 16), 0)
for y in (1, 4, 7, 10, 13):
    for x in range(8): bk.putpixel((x, y), 15); bk.putpixel((x, y + 1), 5)
strip('balk', [bk])
# glinstering van het stokje (3) en rozenblaadje (2), 8x8
kl = []
for r in (3, 2, 1):
    im = Image.new('P', (8, 8), 0)
    for x in range(8):
        for y in range(8):
            a, b = abs(x - 3), abs(y - 3)
            if a + b <= r and (a == 0 or b == 0 or a + b < r): im.putpixel((x, y), 8 if a + b <= r - 2 or r == 1 else 7 if a + b < r else 15)
    kl.append(im)
for fl in (0, 1):
    im = Image.new('P', (8, 8), 0)
    for y, rij in enumerate(('.11..', '1cd1.', '1ccd1', '.1cc1', '..11.') if not fl else ('.....', '1111.', '1cdd1', '.1111', '.....')):
        for x, ch in enumerate(rij):
            if ch != '.': im.putpixel((x + 1, y + 1), {'1': 11, 'c': 12, 'd': 13}[ch])
    kl.append(im)
strip('glans', kl)
# treffer: gouden ster die openbarst, 32x32
tr = []
for r1, r2, n in ((8, 3, 8), (15, 5, 8), (15.5, 12.5, 8)):
    d = Doek(32, 32)
    pts = lambda f: [(16 + (r1 if i % 2 == 0 else r2) * f * math.cos(math.pi * i / n), 16 + (r1 if i % 2 == 0 else r2) * f * math.sin(math.pi * i / n)) for i in range(2 * n)]
    if r2 < 10: d.poly(15, *pts(1)); d.poly(7, *pts(.75)); d.poly(8, *pts(.5))
    else:
        for i in range(2 * n):
            a = math.pi * i / n; d.lijn(15 if i % 2 else 7, 1.6, (16 + 10 * math.cos(a), 16 + 10 * math.sin(a)), (16 + (15 if i % 2 else 13) * math.cos(a), 16 + (15 if i % 2 else 13) * math.sin(a)))
    tr.append(d.klaar(contour=False))
strip('treffer', tr)

# ---------------------------------------------------------------- concertzaal, 240x112
W, H = 240, 112
BP = [c5(0, 0, 0), c5(4, 2, 4), c5(8, 3, 5), c5(12, 4, 6), c5(17, 5, 7), c5(22, 8, 8),          # 1-5 fluweel
      c5(9, 6, 6), c5(13, 9, 7), c5(18, 13, 9), c5(23, 18, 12), c5(27, 23, 16),                 # 6-10 podiumhout
      c5(14, 10, 5), c5(21, 16, 7), c5(28, 24, 13), c5(7, 5, 8), c5(11, 8, 11)]                 # 11-13 goud, 14-15 wand
im = Image.new('P', (W, H), 14); im.putpalette([v for c in BP for v in c]); p = im.load(); d = ImageDraw.Draw(im)
half = W // 2
for x in range(half):
    for y in range(H):
        dx = half - x
        if y >= 60:                                                      # podium: planken lopen naar het midden
            t = (y - 60) / 52; u = dx / (1 + t * 1.5)
            r = math.hypot(dx / 100, (y - 100) / 44)                     # licht van de zaallampen
            zone = 10 - (r + ((x + y) % 2) * .09) / .30
            c = max(7, min(10, int(zone + .5)))
            if int(u) % 13 == 0: c = 7 if c > 7 else 6
            if y < 62: c = 6
        else:
            c = 14
            if (dx // 14) % 2 == 0 and y > 14: c = 15 if (dx % 14) in (4, 5, 6, 7, 8) else 14
        p[x, y] = c
# orgelpijpen achter het podium
for i in range(11):
    x = half - 5 - i * 8; top = 22 + abs(i - 3) * 3 if i < 9 else 40
    if x < 34: break
    for y in range(top, 56):
        for k, c in enumerate((11, 12, 13, 12, 11, 1)): p[x + k, y] = c if y > top + 1 or k in (1, 2, 3) else 14
    p[x + 1, 49] = p[x + 2, 49] = p[x + 3, 49] = 1; p[x + 1, 50] = p[x + 2, 50] = p[x + 3, 50] = 1
for x in range(32, half):
    for y in range(56, 60): p[x, y] = (13, 12, 11, 1)[y - 56]
# zijgordijn met plooien
for y in range(H - 4):
    rand = 30 + int(3 * math.sin(y / 17)) - (y > 70) * (y - 70) // 9
    for x in range(rand):
        f = (x + int(2 * math.sin(y / 23))) % 10
        p[x, y] = (2, 3, 4, 5, 4, 4, 3, 3, 2, 1)[f] if x < rand - 2 else (12 if x == rand - 2 else 1)
# lambrekijn met gouden franje
for x in range(half):
    k = x % 30; diep = 9 + int(7 * math.sin(math.pi * k / 30))
    for y in range(diep + 2):
        f = (k + y // 3) % 8
        p[x, y] = (3, 4, 5, 4, 4, 3, 2, 2)[f] if y < diep - 1 else 13 if y == diep - 1 else 12 if y == diep else 1
for x in range(half):
    for y in range(H): p[W - 1 - x, y] = p[x, y]
im.save('docs/concept/moves/concerto/zaal.png')
tiles, idx, tm = [bytes(64)], {bytes(64): (0, 0)}, []
for ty in range(32):
    for tx in range(32):
        if tx >= 30 or ty >= 14: tm.append(0x2000); continue
        t = [p[tx * 8 + i, ty * 8 + j] for j in range(8) for i in range(8)]
        for fl in range(4):
            v = bytes(t[(j if fl < 2 else 7 - j) * 8 + (i if fl % 2 == 0 else 7 - i)] for j in range(8) for i in range(8))
            if v in idx: tm.append(idx[v][0] | fl << 10 | 0x2000); break
        else:
            v = bytes(t); idx[v] = (len(tiles), 0); tm.append(len(tiles) | 0x2000); tiles.append(v)
n = (len(tiles) + 15) // 16; ti = Image.new('P', (128, n * 8), 0); ti.putpalette([v for c in BP for v in c])
for k, v in enumerate(tiles):
    q = Image.new('P', (8, 8)); q.putdata(list(v)); ti.paste(q, (k % 16 * 8, k // 16 * 8))
ti.save(B + '.png'); open(B + '.bin', 'wb').write(struct.pack('<1024H', *tm))
open(B + '.pal', 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in BP))
print(len(tiles), 'tegels')
