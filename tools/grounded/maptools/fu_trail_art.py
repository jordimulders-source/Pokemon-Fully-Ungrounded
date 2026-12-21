#!/usr/bin/env python3
"""Tekent de padstukken van Hiking Trail (Gnometrotter): 9 frames van 32x16 per vorm.
0-1 groot, 2-3 middel, 4-5 klein, 6 schoenafdruk groot, 7 schoenafdruk klein, 8 brokje/blad."""
import random, os
from PIL import Image
uit = os.path.join(os.path.dirname(__file__), '../../../graphics/battle_anims/sprites')
# 1 rand, 2 donker, 3 midden, 4 licht, 5 glans, 6 accent donker, 7 accent licht, 8 schoen, 9 schoen rand
PAL = {
 'rock':  [(255,0,255),(56,40,40),(112,88,80),(160,136,120),(200,176,152),(240,224,200),(88,64,56),(224,152,88),(64,40,32),(104,72,56)],
 'ice':   [(255,0,255),(24,72,144),(72,136,208),(120,184,232),(176,224,248),(248,248,255),(48,104,176),(216,240,255),(32,72,136),(80,136,200)],
 'grass': [(255,0,255),(88,56,24),(136,96,48),(184,136,80),(216,176,112),(240,216,160),(24,104,40),(104,200,72),(80,48,24),(136,96,56)],
}
def ell(x, y, cx, cy, rx, ry): return ((x-cx)/rx)**2+((y-cy)/ry)**2
def steen(px, ox, cx, cy, rx, ry, vorm, r):
    """platte steen/schots: hoekige omtrek, lichte bovenkant, dikke donkere onderrand"""
    k = [r.uniform(.86, 1.06) for _ in range(9)]
    import math
    def binnen(x, y):
        a = (math.atan2((y-cy)/ry, (x-cx)/rx)/(2*math.pi) % 1)*8; i = int(a); f = a-i
        return math.sqrt(ell(x, y, cx, cy, rx, ry)) <= (k[i]*(1-f)+k[(i+1) % 8]*f)
    B = {(x, y) for x in range(32) for y in range(16) if binnen(x, y)}
    for x, y in B:
        rand = any((x+a, y+b) not in B for a, b in ((1,0),(-1,0),(0,1),(0,-1)))
        c = 3
        if rand: c = 1 if (x, y+1) not in B or (x+1, y) not in B else 2
        elif (x, y+2) not in B: c = 2
        elif (x, y-2) not in B: c = 5 if vorm == 'ice' else 4
        elif (x-cx)/rx+(y-cy)/ry < -.3: c = 4
        px[ox+x, y] = c
    return B
def pad(px, f, vorm, maat, r):
    ox = 0; rx, ry = ((15, 6.6), (11, 4.8), (7.4, 3.3))[maat]; cy = 8
    def zet(x, y, c):
        if 0 <= x < 32 and 0 <= y < 16: px[x, y+f*16] = c
    class P:
        def __setitem__(s, k, v): zet(k[0], k[1], v)
    q = P()
    if vorm == 'grass':
        B = {(x, y) for x in range(32) for y in range(16) if ell(x, y, 15.5, cy, rx, ry) < r.uniform(.9, 1.05)}
        for x, y in B:
            e = ell(x, y, 15.5, cy, rx, ry); c = 3 if e > .72 else 4
            if (x*7+y*5+f*3) % 23 == 0: c = 2
            elif (x*5+y*11+f) % 31 == 0: c = 5
            q[x, y] = c
        n = (9, 7, 5)[maat]
        import math
        for i in range(n):                      # graspollen langs de rand
            a = 2*math.pi*(i+r.random()*.6)/n; x = round(15.5+rx*.95*math.cos(a)); y = round(cy+ry*.95*math.sin(a)); h = (4, 3, 2)[maat]
            for j in range(h): q[x, y-j] = 6 if j < h-1 else 7
            q[x-1, y-(h-2)] = 7; q[x+1, y-(h-2)] = 6; q[x-1, y] = 6; q[x+1, y] = 6
    else:
        # een grote plaat met een kleinere ernaast, als stapstenen
        s = -1 if f % 2 else 1
        steen(q, 0, 15.5+s*rx*.62, cy+ry*.35, rx*.38, ry*.55, vorm, r)
        steen(q, 0, 15.5-s*rx*.22, cy-ry*.05, rx*.78, ry*.88, vorm, r)
        x0 = round(15.5-s*rx*.3)
        if vorm == 'ice':                       # glansstrepen
            for j in range((5, 4, 2)[maat]): q[x0+j-2, cy-j//2] = 5
            if maat < 2:
                for j in range(3): q[x0+j+3, cy+2-j//2] = 7
        else:                                   # barst en kiezel
            for j in range((5, 4, 2)[maat]): q[x0+j-1, cy-1+(j*2)//3] = 2
            if maat < 2: q[x0-4, cy] = 5; q[x0+5, cy-2] = 5
SCHOEN = ["......8888.", "..8888.8888", ".88888.8888", "888888.888.", ".8888......"]   # hak links, neus rechtsboven
def main():
    for vorm, pal in PAL.items():
        r = random.Random(7); im = Image.new('P', (32, 144), 0); px = im.load()
        for f in range(6): pad(px, f, vorm, f//2, r)
        # schoenafdruk schuin omhoog (hak linksonder, zool rechtsboven), met profiel
        groot = ["........888..", "......888888.", ".....88988988", "....88988988.", "....8988988..", ".....88888...", ".888.........", "88988........", "8988.........", ".88.........."]
        klein = [".....888.", "...889888", "...8988..", ".88......", "888......"]
        for f, m in ((6, groot), (7, klein)):
            for y, l in enumerate(m):
                for x, c in enumerate(l):
                    if c != '.': px[16-len(l)//2+x, f*16+8-len(m)//2+y] = int(c)
        if vorm == 'grass':
            m = [".....67.", "...6777.", ".667767.", "6767776.", ".67766..", "6.66...."]
        else:
            m = ["..122...", ".144321.", "1443321.", "1433221.", ".13221..", "..111..."]
        for y, l in enumerate(m):
            for x, c in enumerate(l):
                if c != '.': px[12+x, 8*16+5+y] = int(c)
        im.putpalette([v for c in pal+[(0, 0, 0)]*(16-len(pal)) for v in c])
        im.save(os.path.join(uit, f'fu_trail_{vorm}.png'), bits=4)
main()
