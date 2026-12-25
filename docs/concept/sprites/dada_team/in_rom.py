"""Kopieert de vier fronts, de vier overworlds en de rug van Klunp naar graphics/ met een palet van 16 kleuren.
Gebruik (repo-root): python3 docs/concept/sprites/dada_team/in_rom.py"""
from PIL import Image
D = 'docs/concept/sprites/dada_team/'
NAAM = {'klunp': 'zwartwit', 'floyl': 'witzwart', 'slunk': 'blauwroze', 'ooump': 'roodgeel'}
taken = [(f'af/{b}_front.png', f'trainers/front_pics/{n}.png') for n, b in NAAM.items()]
taken += [(f'af/{b}_overworld.png', f'object_events/pics/people/{n}.png') for n, b in NAAM.items()]
taken += [('rug/samen_64.png', 'trainers/back_pics/klunp.png')]
for van, naar in taken:
    im = Image.open(D + van)
    n = im.getextrema()[1]
    assert im.mode == 'P' and n < 16, (van, im.mode, n)
    uit = Image.frombytes('P', im.size, im.tobytes())
    uit.putpalette((im.getpalette()[:3 * (n + 1)] + [0] * 48)[:48])
    uit.save('graphics/' + naar, bits=4)
    print(naar, im.size, n + 1, 'kleuren')
