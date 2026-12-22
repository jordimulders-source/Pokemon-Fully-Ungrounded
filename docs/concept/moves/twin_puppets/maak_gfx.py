"""Twin Puppets: knipt de twee mini-Shuppets 1-op-1 uit de frontsprite van Shuppetto (geen hertekening) en maakt een stuk touw.
Gebruik (vanuit de repo): python3 docs/concept/moves/twin_puppets/maak_gfx.py"""
from PIL import Image
im = Image.open('docs/concept/sprites/banette_evo/af/shuppetto.png'); pal = im.getpalette()[:48]
TOUW = 13  # kleur van de touwtjes; de losse touwtjes tekent de animatie zelf
def nieuw(w, h): n = Image.new('P', (w, h), 0); n.putpalette(pal); return n
p = nieuw(16, 64)
for f, (x0, y0, x1, y1) in enumerate(((4, 41, 16, 59), (48, 43, 61, 62))):
    ox, oy = (16 - (x1 - x0)) // 2, 32 * f + 30 - (y1 - y0)
    for y in range(y0, y1):
        for x in range(x0, x1):
            c = im.getpixel((x, y))
            if c and c != TOUW: p.putpixel((x - x0 + ox, y - y0 + oy), c)
p.save('graphics/battle_anims/sprites/fu_puppet_shuppet.png', bits=4)
t = nieuw(8, 16)
for y in range(16): t.putpixel((1, y), TOUW); t.putpixel((6, y), TOUW)
t.save('graphics/battle_anims/sprites/fu_puppet_string.png', bits=4)
