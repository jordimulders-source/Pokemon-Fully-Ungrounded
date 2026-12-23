#!/usr/bin/env python3
"""Typeblokjes voor de animatie van Glitch City: alle 19 types, uit de type-iconen van de game (graphics/types/), in hun eigen kleuren.
Drie paletten: move_types_1 (0), move_types_2 (1) en move_types_3 met de kleuren van Cosmic op 10-12 (2).
Schrijft graphics/battle_anims/sprites/fu_glitch_types.png/.pal; de volgorde en de paletten staan ook in
src/battle_anim_fu_glitch_city.c (sFuGCTypePal). Nieuw type: hier en daar toevoegen, FUGC_TYPES ophogen."""
import os
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TYPES = [('normal', 0), ('fire', 0), ('water', 1), ('grass', 2), ('electric', 0), ('ice', 1), ('fight', 0), ('poison', 1), ('ground', 0),
         ('flying', 1), ('psychic', 1), ('bug', 2), ('rock', 0), ('ghost', 1), ('dragon', 2), ('dark', 0), ('steel', 0), ('fairy', 1), ('cosmic', 2)]


def pal(n):
    return [tuple(map(int, r.split())) for r in open(f'graphics/types/move_types_{n}.pal').read().split('\n')[3:19]]


p, cos = [pal(1), pal(2), pal(3)], pal('cosmic')
assert p[2][15] == cos[15]
p[2][10:13] = cos[1:4]
out = Image.new('P', (32, 16 * len(TYPES)))
out.putpalette([c for q in p for col in q for c in col][:48])
for k, (n, _) in enumerate(TYPES):
    im = Image.open(f'graphics/types/{n}.png')
    if n == 'cosmic':
        im = im.point([i + 9 if 1 <= i <= 3 else i for i in range(256)])
    out.paste(im, (0, 16 * k))
out.save('graphics/battle_anims/sprites/fu_glitch_types.png', bits=4)
open('graphics/battle_anims/sprites/fu_glitch_types.pal', 'w', newline='').write(
    'JASC-PAL\r\n0100\r\n48\r\n' + ''.join('%d %d %d\r\n' % c for q in p for c in q))
print('sFuGCTypePal: { %s }' % ', '.join(str(q) for _, q in TYPES))
