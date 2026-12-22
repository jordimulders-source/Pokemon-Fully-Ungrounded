"""Stof voor Malambo: fu_pole_dust.png met de lichtste kleur op index 3 (14 is bij Malambo de donkere aarde van de barst). Draaien vanuit de repo."""
from PIL import Image
im = Image.open('graphics/battle_anims/sprites/fu_pole_dust.png')
p = im.getpalette(); p[9:12] = (232, 216, 184)
im = im.point(lambda i: 3 if i == 14 else i); im.putpalette(p)
im.save('graphics/battle_anims/sprites/fu_malambo_dust.png', bits=4)
