"""Stap 2: omlijning bovenpoten/knieen (gids: outline base = eigen donkerste tint, zwart alleen aan de schaduwkant,
nooit twee lijnkleuren om en om op een rand) + 2 trapfouten in de bovenpoten (L2 rij 32, L6 rij 29)."""
import numpy as np
from PIL import Image
a = np.load('../stap1_idx.npy'); b = a.copy()
pal = Image.open('../../r9/sprite.png').getpalette()
E, A, C, R4 = 14, 10, 12, 4
log = []
def zet(x, y, v, waarom):
    assert b[y, x] != v, (x, y)
    log.append(f'({x},{y}) {b[y,x]:x}->{v:x}  {waarom}'); b[y, x] = v
# trap L2 bovenpoot: uitstekende pixel links (rij 32) weg -> linkerrand 21,20,20,19,18 evenwijdig aan de rechterrand
zet(18, 32, 0, 'L2 boven: uitsteeksel weg, trap 1-2-1-1 evenwijdig aan rechts')
# trap L6 bovenpoot: rij 29 een px naar rechts (sprong van 2 px in rij 30 weg)
row = list(b[29, 45:49]); b[29, 45:50] = 0; b[29, 46:50] = row
log.append('(45..49,29) rij 1 px naar rechts  L6 boven: randen 45,46,47,48,49 / 48,49,50,51 (was sprong van 2)')
# schaduwkant (rechts/onder) van rode bovenpoten en knieen: zwart i.p.v. bruin 'a' (was om en om e/a)
for x, y in [(18, 28), (16, 31), (14, 33)]:
    zet(x, y, E, 'L1 boven rechterrand: a->zwart (was om en om met zwart)')
for x, y in [(23, 29), (22, 30), (22, 31), (21, 32), (20, 33), (20, 34)]:
    zet(x, y, E, 'L2 boven rechterrand (schaduwkant): bruin->zwart zoals onderpoot')
for x, y in [(53, 32), (54, 33)]:
    zet(x, y, E, 'L6 boven/knie rechterrand: bruin->zwart (was om en om met zwart)')
zet(28, 28, E, 'buiklijn: losse bruine pixel in de zwarte onderlijn')
# lichtkant L6 bovenpoot: outline base in eigen donkerste rood (was bruin a / bordeaux c door elkaar)
for x, y in [(46, 29), (47, 30), (48, 31), (49, 32), (50, 33)]:
    zet(x, y, R4, 'L6 boven bovenrand: a/c door elkaar -> eigen donkerste rood 4')
np.save('../stap2_idx.npy', b)
im = Image.fromarray(b, 'P'); im.putpalette(pal); im.save('../stap2.png', transparency=0)
print('\n'.join(log)); print('px t.o.v. stap1:', int((a != b).sum()))
