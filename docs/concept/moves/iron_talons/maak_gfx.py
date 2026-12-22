"""Stalen klauwnagel voor Iron Talons (signature Harpiary): 32x32, punt omlaag; frame 0 krult naar rechts, 1 gespiegeld.
Kleurindexen zoals sFuTalonColors in src/battle_anim_fu_iron_talons.c: 1 contour, 2-4 staal, 5 wit."""
import math
from PIL import Image
S = 'graphics/battle_anims/sprites/'
W = 32
K = [(12, 7), (9, 15), (13, 24), (23, 30)]  # Bézier: wortel, twee stuurpunten, punt
def punt(t):
    a, b, c, d = K; u = 1 - t
    return tuple(u**3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t**3 * d[i] for i in (0, 1))
lijn = [punt(i / 200) for i in range(201)]
kleur = {}
for y in range(W):
    for x in range(W):
        i = min(range(201), key=lambda i: (lijn[i][0] - x)**2 + (lijn[i][1] - y)**2)
        t = i / 200
        dx, dy = lijn[min(200, i + 1)][0] - lijn[max(0, i - 1)][0], lijn[min(200, i + 1)][1] - lijn[max(0, i - 1)][1]
        n = math.hypot(dx, dy); px, py = x - lijn[i][0], y - lijn[i][1]
        zij = (px * dy - py * dx) / n                      # negatief = buitenbocht (licht)
        half = 6.2 * (1 - t)**1.05 + 0.4                   # dik bij de wortel, scherp bij de punt
        if math.hypot(px, py) > half: continue
        r = zij / half
        kleur[x, y] = 5 if -0.62 < r < -0.3 and 0.12 < t < 0.75 else 4 if r < -0.05 else 3 if r < 0.45 else 2
rand = {(x + a, y + b) for x, y in kleur for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))} - set(kleur)
im = Image.new('P', (W, 2 * W), 0)
pal = [(0, 255, 0), (40, 40, 64), (88, 96, 120), (136, 152, 176), (200, 216, 232), (255, 255, 255)]
im.putpalette([c for k in pal + [(0, 0, 0)] * 10 for c in k])
for q, v in list(kleur.items()) + [(q, 1) for q in rand]:
    if 0 <= q[0] < W and 0 <= q[1] < W:
        im.putpixel(q, v); im.putpixel((W - 1 - q[0], q[1] + W), v)
im.save(S + 'fu_iron_talon.png', bits=4)
