"""Tekent de sprites van Time Stop (klok 64x64 x 13, sterren/glasscherven 16x16 x 7, zandkorrels 8x8 x 3).
Gebruik: python3 docs/concept/moves/time_stop/maak_gfx.py (vanuit de repo). Frames staan onder elkaar.
De kleuren hier zijn dezelfde als sFuTimePal in src/battle_anim_fu_time_stop.c."""
import math
from PIL import Image, ImageDraw
PAL5 = [(0,31,0),(9,5,3),(18,11,3),(26,18,5),(31,27,13),(22,21,23),(29,29,27),(5,5,11),(21,14,6),(28,21,9),(31,28,17),(9,18,27),(18,26,31),(31,31,31),(14,12,14),(25,25,25)]
pal = sum(([r*255//31, g*255//31, b*255//31] for r, g, b in PAL5), []) + [0]*(768-48)
def vel(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette(pal); return im
def bewaar(im, naam): im.save(f'graphics/battle_anims/sprites/{naam}.png', bits=4)
C = 31.5
def klok(uur, minuut, barst=False):
    im = vel(64, 64); px = im.load()
    for y in range(64):
        for x in range(64):
            dx, dy = x-C, y-C; r = math.hypot(dx, dy)
            licht = (-dx-dy)/(r*1.414+.01)           # licht van linksboven
            if r > 31.5: continue
            if r > 30.2: c = 1
            elif r > 26: c = 4 if licht > .55 else 3 if licht > -.35 else 2
            elif r > 24.8: c = 1
            elif r > 22.6: c = 5 if licht > -.2 else 15  # schaduwrand onder de lijst
            else: c = 6 if licht > -.75 or r < 15 else 15
            px[x, y] = c
    d = ImageDraw.Draw(im)
    for i in range(12):
        a = math.radians(i*30); s, k = math.sin(a), -math.cos(a)
        r0 = 17.5 if i % 3 == 0 else 20
        d.line([(round(C+s*r0), round(C+k*r0)), (round(C+s*22.5), round(C+k*22.5))], fill=7 if i % 3 == 0 else 14, width=2 if i % 3 == 0 else 1)
    def wijzer(hoek, lang, dik):
        s, k = math.sin(math.radians(hoek)), -math.cos(math.radians(hoek))
        for t in range(-6, lang*2+1):
            t /= 2; w = dik if t < lang-3 else 1
            for o in ([0, 1] if w == 2 else [0, 1, -1] if w == 3 else [0]):
                x, y = round(C+s*t-k*o*.8), round(C+k*t+s*o*.8); px[x, y] = 7
    wijzer(uur, 11, 3); wijzer(minuut, 18, 2)
    d.ellipse([29, 29, 34, 34], fill=3, outline=1); px[30, 30] = 4; px[31, 30] = 4
    if barst:
        for pts in ([(33,30),(40,24),(43,15),(50,9)], [(40,24),(49,27),(56,25)], [(30,33),(24,39),(25,47),(18,54)], [(24,39),(15,38),(8,42)], [(33,34),(38,42),(37,52)]):
            d.line(pts, fill=7); d.line([(x+1, y) for x, y in pts], fill=13)
    return im
strip = vel(64, 64*13)
for i in range(12): strip.paste(klok(i*30/12*4 % 360, i*30), (0, 64*i))
strip.paste(klok(0, 0, True), (0, 64*12)); bewaar(strip, 'fu_time_clock')
# 16x16: 0-2 treffer (klein, groot, uitdovend), 3-6 scherven (glas en goud)
s = vel(16, 16*7)
def ster(o, lang, kort, kern):
    for y in range(16):
        for x in range(16):
            dx, dy = abs(x-7.5), abs(y-7.5)
            if dx/lang+dy/kort <= 1 or dx/kort+dy/lang <= 1: s.putpixel((x, o+y), 13 if dx+dy < kern else 10)
ster(0, 5, 2, 4); ster(16, 8, 3, 6)
for x, y in [(0,7),(1,8),(15,7),(14,8),(7,0),(8,1),(7,15),(8,14),(3,3),(12,3),(3,12),(12,12)]: s.putpixel((x, 32+y), 10)
d = ImageDraw.Draw(s)
for i, (pts, vul, rand, glans) in enumerate([([(3,2),(12,5),(6,13)], 12, 11, 13), ([(2,8),(9,2),(13,11),(7,12)], 6, 14, 13), ([(3,4),(12,3),(13,7),(4,8)], 3, 1, 4), ([(5,3),(11,8),(5,11)], 12, 11, 13)]):
    p = [(x, y+16*(3+i)) for x, y in pts]; d.polygon(p, fill=vul, outline=rand)
    mx = sum(x for x, _ in p)//len(p); my = sum(y for _, y in p)//len(p); d.line([(mx-1, my), (mx+1, my-2)], fill=glans)
bewaar(s, 'fu_time_shard')
g = vel(8, 24)
for o, L in enumerate(([(3,2,9),(4,2,9),(2,3,10),(3,3,13),(4,3,9),(5,3,8),(2,4,9),(3,4,9),(4,4,8),(5,4,8),(3,5,8),(4,5,1)], [(3,3,10),(4,3,9),(3,4,9),(4,4,8),(3,5,8)], [(3,3,10),(4,3,9),(3,4,9),(4,4,8)])):
    for x, y, c in L: g.putpixel((x, y+8*o), c)
bewaar(g, 'fu_time_sand')
