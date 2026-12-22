"""Tekent de sprites van Zenith (zon 64x64 x 3, lichtkolom 32x64 x 6, lichtplek 64x32 x 2, vonken 16x16 x 6).
Gebruik: python3 docs/concept/moves/zenith/maak_gfx.py (vanuit de repo). Frames staan onder elkaar.
De kleuren hier zijn dezelfde als sFuZenithPal in src/battle_anim_fu_zenith.c."""
import math
from PIL import Image
PAL5 = [(0,31,0),(13,4,3),(24,8,2),(31,14,2),(31,20,4),(31,26,9),(31,30,17),(31,31,31),
        (5,4,12),(9,7,20),(15,11,27),(22,18,31),(28,26,31),(27,11,8),(31,23,14),(18,6,12)]
pal = sum(([r*255//31, g*255//31, b*255//31] for r, g, b in PAL5), []) + [0]*(768-48)
def vel(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette(pal); return im
def bewaar(im, naam): im.save(f'graphics/battle_anims/sprites/{naam}.png', bits=4)
C = 31.5
def zon(px, oy, draai, lang, heet):
    """schijf met korrel, 8 lange gouden en 8 kosmisch violette stralen (de ster van Sunova)"""
    R = 14 if not heet else 17
    for y in range(64):
        for x in range(64):
            dx, dy = x-C, y-C; r = math.hypot(dx, dy); a = math.degrees(math.atan2(dy, dx)) + draai
            c = 0
            if r <= R:
                l = (-dx-dy)/(R*1.414)                      # licht van linksboven
                k = math.sin(x*.9+y*.4)*.05 + math.cos(y*1.1-x*.3)*.05  # korrel van het zonsoppervlak
                v = (1-r/R)*.9 + l*.45 + k
                c = (7 if v > .75 else 6 if v > .35 else 5) if heet else (7 if v > .95 else 6 if v > .62 else 5 if v > .28 else 4 if v > -.08 else 3)
                if r > R-1.1: c = 6 if heet else 3 if l > 0 else 2
            else:
                for basis, L, half, kl in ((0, lang, 5.2, (7, 6, 5, 4, 3, 2)), (22.5, lang-6, 4.6, (12, 11, 11, 10, 9, 8))):
                    d = (a-basis+22.5) % 45 - 22.5          # hoek tot de dichtstbijzijnde straal
                    zij = r*math.sin(math.radians(d)); br = half*(L-r)/(L-R+3)
                    if br > 0 and abs(zij) <= br:
                        t = (r-R)/(L-R); i = min(5, int(t*4.2) + (1 if abs(zij) > br*.6 else 0) + (0 if zij < 0 else 1))
                        c = kl[max(0, i-(1 if heet else 0))]; break
            if c: px[x, y+oy] = c
s = vel(64, 192); p = s.load()
zon(p, 0, 0, 30, False); zon(p, 64, 11, 28, False); zon(p, 128, 0, 32, True); bewaar(s, 'fu_zenith_sun')
b = vel(32, 64*6); p = b.load()
for f, half in enumerate((3, 9, 15)):
    for y in range(64):
        for x in range(32):
            d = abs(x-15.5)
            if d > half: continue
            t = d/half + .12*math.sin(x*2.1+f)
            p[x, y+64*f] = 7 if t < .4 else 6 if t < .6 else 5 if t < .76 else 11 if t < .9 else 10
            # losse lichtstrepen vóór het doelwit: elke streep een eigen lengte en fase
            streep = (x*7+3) % 5
            if d < half and streep == 0 and ((y*2 + x*13 + f*21) % 64) < 40: p[x, y+64*(f+3)] = 7 if d < half*.5 else 6 if d < half*.8 else 12
bewaar(b, 'fu_zenith_beam')
g = vel(64, 64); p = g.load()
for f, (rx, ry) in enumerate(((20, 6), (31, 10))):
    for y in range(32):
        for x in range(64):
            r = math.hypot((x-C)/rx, (y-15.5)/ry)
            if r <= 1: p[x, y+32*f] = 7 if r < .45 else 6 if r < .65 else 5 if r < .82 else 11 if r < .93 else 10
bewaar(g, 'fu_zenith_pool')
v = vel(16, 96); p = v.load()
def ster(o, L, K, kern, mid, rand):
    for y in range(16):
        for x in range(16):
            dx, dy = abs(x-7.5), abs(y-7.5); m = min(dx/L+dy/K, dx/K+dy/L)
            if m <= 1: p[x, y+16*o] = kern if m < .45 else mid if m < .75 else rand
ster(0, 7.9, 3, 7, 6, 4); ster(1, 5, 2.2, 7, 5, 3); ster(2, 2.6, 1.6, 6, 4, 3)
ster(3, 7.9, 3, 7, 12, 10); ster(4, 5, 2.2, 12, 11, 9); ster(5, 2.6, 1.6, 11, 10, 9)
bewaar(v, 'fu_zenith_spark')
