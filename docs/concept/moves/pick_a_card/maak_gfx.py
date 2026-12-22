"""Tekent de kaarten van Pick a Card (signature Alakazam, regional): rug + harten, schoppen, klaver, ruiten.
Gebruik: python3 docs/concept/moves/pick_a_card/maak_gfx.py (vanuit de hoofdmap)."""
from PIL import Image
PAL = [(0, 255, 0), (24, 24, 32), (248, 248, 248), (208, 208, 224), (160, 160, 184), (224, 40, 48), (152, 16, 32),
       (48, 48, 64), (96, 80, 128), (248, 144, 144), (104, 104, 128)]
SUIT = [  # X = vol, o = schaduw, . = glans
 ["  XX   XX  ", " X..X XXXo ", "X..XXXXXXXo", "XXXXXXXXXXo", "XXXXXXXXXXo", " XXXXXXXXo ", "  XXXXXXo  ", "   XXXXo   ", "    XXo    ", "     o     "],
 ["     X     ", "    XXX    ", "   X.XXo   ", "  X.XXXXo  ", " X.XXXXXXo ", "XXXXXXXXXXo", "XXXXXXXXXXo", " XXX X XXo ", "     X     ", "    XXo    ", "   XXXXo   "],
 ["    XXX    ", "   X.XXo   ", "   XXXXo   ", "    XXo    ", " XX  X  XX ", "X.XX X XXXo", "XXXXXXXXXXo", " XXo X XXo ", "     X     ", "    XXo    ", "   XXXXo   "],
 ["     X     ", "    XXX    ", "   X.XXo   ", "  X.XXXXo  ", " X.XXXXXXo ", " XXXXXXXXo ", "  XXXXXXo  ", "   XXXXo   ", "    XXo    ", "     o     "]]
MINI = [["X X", "XXX", " X "], [" X ", "XXX", " X "], ["X X", " X ", "X X"], [" X ", "XXX", " X "]]
def kleuren(s): return {'X': 5, 'o': 6, '.': 9} if s in (0, 3) else {'X': 1, 'o': 7, '.': 10}
W, H = 18, 26; OX, OY = 7, 3
def teken(im, rows, x, y, k):
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c in k: im.putpixel((x + i, y + j), k[c])
def kaart(im, fy, s):
    for y in range(H):
        for x in range(W):
            hoek = x in (0, W - 1) and y in (0, H - 1)
            if hoek: continue
            rand = x in (0, W - 1) or y in (0, H - 1)
            c = 1 if rand else 4 if x == W - 2 and y == H - 2 else 3 if x == W - 2 or y == H - 2 else 2
            if s is None and not rand and 2 <= x < W - 2 and 2 <= y < H - 2:  # rug: ruitpatroon met een rode ruit
                binnen = x in (2, W - 3) or y in (2, H - 3)
                c = 7 if binnen else (8 if (x + y) % 4 == 0 or (x - y) % 4 == 1 else 7)
                d = abs(2 * x - (W - 1)) + abs(2 * y - (H - 1))
                if d <= 10: c = 1
                if d <= 8: c = 6 if x + y > (W + H - 2) / 2 else 5
            im.putpixel((OX + x, fy + OY + y), c)
    if s is not None:
        k = kleuren(s)
        rows = SUIT[s]
        teken(im, rows, OX + 4, fy + OY + 13 - len(rows) // 2, k)
        teken(im, MINI[s], OX + 2, fy + OY + 2, k)
        teken(im, [r[::-1] for r in MINI[s][::-1]], OX + W - 5, fy + OY + H - 5, k)
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in PAL + [(0, 0, 0)] * (16 - len(PAL)) for v in c]); return im
k = nieuw(32, 160); kaart(k, 0, None)
for s in range(4): kaart(k, 32 * (s + 1), s)
k.save('graphics/battle_anims/sprites/fu_card.png', bits=4)
t = nieuw(8, 32)
KLEIN = [[" XX XX ", "X.XXXXo", "XXXXXXo", " XXXXo ", "  XXo  ", "   o   "], ["   X   ", "  X.X  ", " XXXXo ", "XXXXXXo", " X X o ", "  XXo  "],
         ["  XXo  ", "  XXo  ", "XX X XX", "XXXXXXo", "XX X Xo", "  XXo  "], ["   X   ", "  X.X  ", " XXXXo ", "XXXXXXo", " XXXXo ", "  XXo  ", "   o   "]]
for s in range(4): teken(t, KLEIN[s], 0, 8 * s + 1 if s < 3 else 8 * s, kleuren(s))
t.save('graphics/battle_anims/sprites/fu_card_suit.png', bits=4)
v = Image.new('RGB', (32 * 5 * 4, 32 * 4 + 40), (120, 160, 120))
for f in range(5):
    q = k.crop((0, 32 * f, 32, 32 * f + 32)); r = q.convert('RGB').resize((128, 128), 0); m = q.point(lambda p: 255 if p else 0, 'L').resize((128, 128), 0); v.paste(r, (128 * f, 0), m)
    if f < 4:
        q = t.crop((0, 8 * f, 8, 8 * f + 8)); v.paste(q.convert('RGB').resize((32, 32), 0), (128 * f + 48, 132), q.point(lambda p: 255 if p else 0, 'L').resize((32, 32), 0))
v.save('docs/concept/moves/pick_a_card/kaarten.png')
print([tuple(c >> 3 for c in p) for p in PAL[1:]])
