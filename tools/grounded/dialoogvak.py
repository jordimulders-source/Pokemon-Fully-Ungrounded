"""Dialoogvak A en de keuzevakjes ernaast (Fully Ungrounded).
Schrijft de tegels en paletten in graphics/text_window/ en graphics/interface/std_menu.pal, en
src/data/fu_window_frames.h (de twintig kleuren van de optie Frame).
Kleuren volgens docs/concept/ARTSTIJL.md; ontwerp: docs/concept/interface/visueel_r1/9_dialoogvak_oud_A_B_C.png (A).
Gebruik: python3 tools/grounded/dialoogvak.py"""
import os
from PIL import Image
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
T = R + '/graphics/text_window/'

VAK, RAND, DONKER, WIT = (24, 24, 41), (74, 82, 115), (8, 8, 24), (255, 255, 255)
# Zelfde nummers als de tekstkleuren van het spel: 1 = vak, 2 = tekst, 3 = schaduw, dan rood/groen/blauw met hun schaduw.
TEKST = [(0, 0, 0), VAK, WIT, DONKER,
         (255, 120, 104), (90, 24, 40), (128, 224, 112), (16, 72, 40), (152, 200, 255), (32, 56, 112),
         (128, 136, 168)]                       # 10 = gedempte tekst
def lijn(boven, onder, schaduw): return TEKST + [VAK, VAK, boven, onder, schaduw]  # 13-15: lijn, onderkant lijn, schaduw in het naamvlak
ROOD = lijn((208, 64, 64), (120, 40, 56), (120, 24, 32))
HOUT = lijn((216, 152, 72), (120, 72, 40), (120, 72, 40))   # borden

def png(pad, kaart, pal):
    im = Image.new('P', (len(kaart[0]), len(kaart)))
    im.putpalette(sum((list(c) for c in (pal + [(0, 0, 0)] * 16)[:16]), []))
    im.putdata([int(c, 16) if c != '.' else 0 for r in kaart for c in r])
    im.save(pad)
def palet(pad, kl):
    kl = (list(kl) + [(0, 0, 0)] * 16)[:16]
    open(pad, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in kl))

# message_box: tegel 1 = bovenrand (lijn op 5 pixels van boven), tegel 2 = vulling; de rest leeg
leeg, rij = ['.' * 8] * 8, ['.' * 8] * 5 + ['d' * 8, 'e' * 8, '1' * 8]
t = [leeg, rij, ['1' * 8] * 8] + [leeg] * 4
png(T + 'message_box.png', [''.join(x[y] for x in t) for y in range(8)] + ['.' * 56] * 8, ROOD)
palet(T + 'text_pal1.pal', HOUT)
palet(R + '/graphics/interface/std_menu.pal', TEKST)

# rand van de keuzevakjes: 1 = vak, 2 = lijn, 3 = donkere buitenlijn (zelfde vorm als FuLoadMenuFrame)
def rand():
    k = [['.'] * 24 for _ in range(24)]
    for y in range(24):
        for x in range(24):
            a, b = min(x, 23 - x) - 3, min(y, 23 - y) - 3
            if a < 0 or b < 0 or a + b < 2: continue
            k[y][x] = '3' if min(a, b) == 0 or a + b == 2 else '2' if min(a, b) == 1 or a + b == 3 else '1'
    return [''.join(r) for r in k]
png(T + 'fu_frame.png', rand(), [(0, 0, 0), VAK, RAND, DONKER])

# pijltje: wit driehoekje onderaan, zoals in de schets
pijl = ['........'] * 10 + ['2222222.', '.22222..', '..222...', '...2....'] + ['........'] * 10
png(T + 'fu_down_arrow.png', pijl, TEKST)

# optie Frame: twintig lijnkleuren, 1 = de vaste stijl
KLEUREN = [RAND, (208, 64, 64), (232, 136, 48), (240, 200, 72), (136, 200, 72), (56, 168, 88), (56, 184, 168), (80, 176, 232),
           (72, 112, 224), (128, 96, 216), (192, 96, 208), (240, 128, 176), (176, 112, 72), (216, 184, 136), (152, 160, 184),
           (232, 232, 240), (200, 48, 104), (32, 120, 136), (112, 136, 72), (248, 152, 128)]
with open(R + '/src/data/fu_window_frames.h', 'w') as f:
    f.write('// Gegenereerd door tools/grounded/dialoogvak.py: vak, lijn en buitenlijn per keuze van de optie Frame\n')
    f.write('static const u16 sFuWindowFramePals[WINDOW_FRAMES_COUNT][16] =\n{\n')
    for k in KLEUREN:
        f.write('    {0, ' + ', '.join('RGB(%d, %d, %d)' % tuple(v >> 3 for v in c) for c in (VAK, k, DONKER)) + '},\n')
    f.write('};\n')
