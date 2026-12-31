"""DJ Rotoms jukebox: maakt de liedlijst (src/data/jukebox_songs.h) en de achtergrond/noot (graphics/jukebox/).
Draaien vanuit de repo: python3.11 tools/grounded/jukebox.py
Nieuw nummer = regel (song, naam) in SONGS; nummers die in song_table.inc naar mus_dummy of een plaatshouder wijzen vallen er vanzelf uit.
Vrij te spelen nummer = derde veld met een flag, bv. ('MUS_X', 'Naam', 'FLAG_Y'); zonder flag altijd te kiezen."""
import re, struct
from PIL import Image, ImageDraw

SONGS = [
 ('Sielo', [  # eigen muziek; van schetsen met varianten alleen de versie die nog in de race is
  ('MUS_FU_TITLE_CUMBIA', 'Title Screen'), ('MUS_FU_ALTIPLANO', 'Altiplano'), ('MUS_FU_BOSSA_VILLAGE', 'Bossa Nova Village'), ('MUS_FU_RAINFOREST', 'Town at Night'), ('MUS_FU_CALTURA', 'La Caltura'), ('MUS_FU_ROUTE', 'Riel Road'), ('MUS_FU_JUNGLE', 'Jungle'), ('MUS_FU_HELADO', 'Helado Heights'), ('MUS_FU_VS_GANG_FINALE', 'Battle! Gang'), ('MUS_FU_VS_TRAINER_A', 'Battle! Trainer'),
  ('MUS_FU_VS_BLEB', 'Battle! BLEB FLORP'), ('MUS_FU_VS_KLUNP', 'Battle! KLUNP'), ('MUS_FU_AFRO', 'Battle! Afrobeat'), ('MUS_FU_VS_TRIO_P', 'Battle! Realm Trio'), ('MUS_FU_VS_MAMALLPA_SIKURI_B', 'Battle! Mamallpa'), ('MUS_GROUNDED_VS_KECCLES', 'Battle! Keccles')]),
 ('Battles', [
  ('MUS_VS_WILD', 'Wild Pokémon'), ('MUS_VS_TRAINER', 'Trainer'), ('MUS_VS_GYM_LEADER', 'Gym Leader'), ('MUS_VS_RIVAL', 'Rival'),
  ('MUS_VS_AQUA_MAGMA', 'Aqua & Magma'), ('MUS_VS_AQUA_MAGMA_LEADER', 'Aqua/Magma Leader'), ('MUS_VS_ELITE_FOUR', 'Elite Four'),
  ('MUS_VS_CHAMPION', 'Champion'), ('MUS_VS_KYOGRE_GROUDON', 'Kyogre & Groudon'), ('MUS_VS_RAYQUAZA', 'Rayquaza'), ('MUS_VS_REGI', 'Regis'),
  ('MUS_VS_MEW', 'Mew'), ('MUS_VS_FRONTIER_BRAIN', 'Frontier Brain'), ('MUS_RG_VS_WILD', 'Kanto Wild'), ('MUS_RG_VS_TRAINER', 'Kanto Trainer'),
  ('MUS_RG_VS_GYM_LEADER', 'Kanto Gym Leader'), ('MUS_RG_VS_CHAMPION', 'Kanto Champion'), ('MUS_RG_VS_LEGEND', 'Kanto Legends'),
  ('MUS_RG_VS_MEWTWO', 'Mewtwo'), ('MUS_RG_VS_DEOXYS', 'Deoxys'), ('MUS_C_VS_LEGEND_BEAST', 'Legendary Beasts')]),
 ('Towns', [
  ('MUS_LITTLEROOT', 'Littleroot Town'), ('MUS_OLDALE', 'Oldale Town'), ('MUS_PETALBURG', 'Petalburg City'), ('MUS_RUSTBORO', 'Rustboro City'),
  ('MUS_DEWFORD', 'Dewford Town'), ('MUS_SLATEPORT', 'Slateport City'), ('MUS_VERDANTURF', 'Verdanturf Town'), ('MUS_FALLARBOR', 'Fallarbor Town'),
  ('MUS_FORTREE', 'Fortree City'), ('MUS_LILYCOVE', 'Lilycove City'), ('MUS_SOOTOPOLIS', 'Sootopolis City'), ('MUS_EVER_GRANDE', 'Ever Grande City'),
  ('MUS_RG_PALLET', 'Pallet Town'), ('MUS_RG_PEWTER', 'Pewter City'), ('MUS_RG_VERMILLION', 'Vermilion City'), ('MUS_RG_LAVENDER', 'Lavender Town'),
  ('MUS_RG_CELADON', 'Celadon City'), ('MUS_RG_FUCHSIA', 'Fuchsia City'), ('MUS_RG_CINNABAR', 'Cinnabar Island'),
  ('MUS_RG_SEVII_45', 'Sevii Islands 4-5'), ('MUS_RG_SEVII_67', 'Sevii Islands 6-7'), ('MUS_GSC_PEWTER', 'Pewter (Johto)')]),
 ('Routes', [
  ('MUS_ROUTE101', 'Route 101'), ('MUS_ROUTE104', 'Route 104'), ('MUS_ROUTE110', 'Route 110'), ('MUS_ROUTE113', 'Route 113'),
  ('MUS_ROUTE119', 'Route 119'), ('MUS_ROUTE120', 'Route 120'), ('MUS_ROUTE122', 'Route 122'), ('MUS_DESERT', 'Desert'),
  ('MUS_CYCLING', 'Cycling'), ('MUS_SURF', 'Surfing'), ('MUS_UNDERWATER', 'Underwater'), ('MUS_SAILING', 'Sailing'), ('MUS_CABLE_CAR', 'Cable Car'),
  ('MUS_RG_ROUTE1', 'Kanto Route 1'), ('MUS_RG_ROUTE3', 'Kanto Route 3'), ('MUS_RG_ROUTE11', 'Kanto Route 11'), ('MUS_RG_ROUTE24', 'Kanto Route 24'),
  ('MUS_RG_CYCLING', 'Kanto Cycling'), ('MUS_RG_SURF', 'Kanto Surfing'), ('MUS_RG_SEVII_ROUTE', 'Sevii Route'), ('MUS_GSC_ROUTE38', 'Johto Route 38')]),
 ('Places', [
  ('MUS_POKE_CENTER', 'Pokémon Center'), ('MUS_POKE_MART', 'Poké Mart'), ('MUS_GYM', 'Pokémon Gym'), ('MUS_BIRCH_LAB', "Birch's Lab"),
  ('MUS_SCHOOL', 'Trainers’ School'), ('MUS_PETALBURG_WOODS', 'Petalburg Woods'), ('MUS_MT_CHIMNEY', 'Mt. Chimney'), ('MUS_MT_PYRE', 'Mt. Pyre'),
  ('MUS_MT_PYRE_EXTERIOR', 'Mt. Pyre Summit'), ('MUS_ABANDONED_SHIP', 'Abandoned Ship'), ('MUS_SAFARI_ZONE', 'Safari Zone'),
  ('MUS_GAME_CORNER', 'Game Corner'), ('MUS_OCEANIC_MUSEUM', 'Oceanic Museum'), ('MUS_LILYCOVE_MUSEUM', 'Lilycove Museum'),
  ('MUS_TRICK_HOUSE', 'Trick House'), ('MUS_AQUA_MAGMA_HIDEOUT', 'Team Hideout'), ('MUS_SEALED_CHAMBER', 'Sealed Chamber'),
  ('MUS_CAVE_OF_ORIGIN', 'Cave of Origin'), ('MUS_VICTORY_ROAD', 'Victory Road'), ('MUS_B_FRONTIER', 'Battle Frontier'), ('MUS_B_TOWER', 'Battle Tower'),
  ('MUS_B_DOME', 'Battle Dome'), ('MUS_B_PALACE', 'Battle Palace'), ('MUS_B_ARENA', 'Battle Arena'), ('MUS_B_FACTORY', 'Battle Factory'),
  ('MUS_B_PIKE', 'Battle Pike'), ('MUS_B_PYRAMID', 'Battle Pyramid'), ('MUS_B_PYRAMID_TOP', 'Pyramid Top'),
  ('MUS_RG_OAK_LAB', "Oak's Lab"), ('MUS_RG_VIRIDIAN_FOREST', 'Viridian Forest'), ('MUS_RG_MT_MOON', 'Mt. Moon'), ('MUS_RG_SS_ANNE', 'S.S. Anne'),
  ('MUS_RG_ROCKET_HIDEOUT', 'Rocket Hideout'), ('MUS_RG_POKE_TOWER', 'Pokémon Tower'), ('MUS_RG_SILPH', 'Silph Co.'),
  ('MUS_RG_POKE_MANSION', 'Pokémon Mansion'), ('MUS_RG_GAME_CORNER', 'Kanto Game Corner'), ('MUS_RG_GYM', 'Kanto Gym'),
  ('MUS_RG_VICTORY_ROAD', 'Kanto Victory Road'), ('MUS_RG_TRAINER_TOWER', 'Trainer Tower'), ('MUS_RG_UNION_ROOM', 'Union Room'),
  ('MUS_RG_NET_CENTER', 'Network Center')]),
 ('Events', [
  ('MUS_TITLE', 'Title (Emerald)'), ('MUS_INTRO', 'Opening'), ('MUS_CREDITS', 'Credits'), ('MUS_HALL_OF_FAME', 'Hall of Fame'), ('MUS_EVOLUTION', 'Evolution'),
  ('MUS_FOLLOW_ME', 'Follow Me'), ('MUS_HELP', 'Help Me!'), ('MUS_ABNORMAL_WEATHER', 'Abnormal Weather'), ('MUS_ROULETTE', 'Roulette'),
  ('MUS_CONTEST', 'Contest'), ('MUS_CONTEST_LOBBY', 'Contest Lobby'), ('MUS_ENCOUNTER_BRENDAN', 'Brendan'), ('MUS_ENCOUNTER_MAY', 'May'),
  ('MUS_ENCOUNTER_AQUA', 'Team Aqua'), ('MUS_ENCOUNTER_MAGMA', 'Team Magma'), ('MUS_ENCOUNTER_ELITE_FOUR', 'Elite Four Appears'),
  ('MUS_ENCOUNTER_CHAMPION', 'Champion Appears'), ('MUS_VICTORY_WILD', 'Victory! Wild'), ('MUS_VICTORY_TRAINER', 'Victory! Trainer'),
  ('MUS_VICTORY_GYM_LEADER', 'Victory! Gym Leader'), ('MUS_VICTORY_LEAGUE', 'Victory! League'), ('MUS_VICTORY_AQUA_MAGMA', 'Victory! Team'),
  ('MUS_RG_OAK', 'Professor Oak'), ('MUS_RG_FOLLOW_ME', 'Kanto Follow Me'), ('MUS_RG_ENCOUNTER_RIVAL', 'Kanto Rival'),
  ('MUS_RG_ENCOUNTER_ROCKET', 'Team Rocket'), ('MUS_RG_CREDITS', 'Kanto Credits'), ('MUS_RG_HALL_OF_FAME', 'Kanto Hall of Fame'),
  ('MUS_RG_POKE_JUMP', 'Pokémon Jump'), ('MUS_RG_BERRY_PICK', 'Berry Picking')]),
]

# ---------- liedlijst ----------
nums = {a: int(b) for a, b in re.findall(r'#define (MUS_\w+)\s+(\d+)', open('include/constants/songs.h').read())}
table = [l.split()[1].rstrip(',') for l in open('sound/song_table.inc') if l.strip().startswith('song ')]
src = open('src/fonts.c').read() + open('src/data/fu_fonts.h').read()
B = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\};', src, re.S).group(1))]
cm = {m.group(1): int(m.group(2), 16) for m in re.finditer(r"^'(.)'\s*= ([0-9A-F]{2})\s*$", open('charmap.txt').read(), re.M)}
width = lambda s: sum(B[cm[c]] for c in s.replace("'", '’'))
o = '// Gemaakt door tools/grounded/jukebox.py\n'; cats = ''; weg = []; tot = 0
for cat, lst in SONGS:
    rows = ''
    for song, name, *flag in lst:
        if song not in nums or table[nums[song]] != song.lower(): weg.append(song); continue
        assert width(name) <= 104, (name, width(name))
        rows += '    {%s, %s, COMPOUND_STRING("%s")},\n' % (song, flag[0] if flag else '0', name.replace("'", '’')); tot += 1
    if not rows: continue   # categorie zonder eigen nummers
    o += 'static const struct JukeboxSong sSongs_%s[] =\n{\n%s};\n\n' % (cat, rows)
    cats += '    {COMPOUND_STRING("%s"), sSongs_%s, ARRAY_COUNT(sSongs_%s)},\n' % (cat, cat, cat)
o += 'static const struct JukeboxCategory sCategories[] =\n{\n%s};\n' % cats
open('src/data/jukebox_songs.h', 'w').write(o)
print(tot, 'nummers; niet in de ROM:', ' '.join(weg) or '-')

# ---------- achtergrond: donkere club, spots, dansvloer die op de maat van kleur wisselt ----------
# 1 navy, 2 lijst-navy, 3 rand, 4 oranje, 5 mint, 6 spot zacht, 7 spot kern, 8-11 vloertegels (wisselen), 12 vloervoeg, 13 schaduw
PAL = [(0, 0, 0), (24, 24, 48), (32, 36, 64), (72, 80, 112), (224, 104, 40), (104, 208, 160), (40, 40, 80), (56, 56, 104),
       (200, 72, 56), (232, 144, 48), (72, 176, 136), (72, 104, 192), (16, 16, 32), (16, 16, 32), (255, 255, 255), (0, 0, 0)]
W, H, FY, SX = 240, 160, 88, 112        # FY = bovenrand vloer, SX = breedte van het podium
im = Image.new('P', (W, H), 1); im.putpalette([c for k in PAL for c in k]); d = ImageDraw.Draw(im)
for bx, tx in ((10, 34), (102, 78)):    # twee spots van boven
    d.polygon([(bx - 4, 16), (bx + 4, 16), (tx + 24, FY), (tx - 24, FY)], fill=6)
for y in range(16, FY):                 # waar de spots elkaar kruisen is het lichter
    f = (y - 16) / (FY - 16)
    a = 10 + 24 * f; b = 102 - 24 * f; r = 4 + 20 * f
    lo, hi = max(a - r, b - r), min(a + r, b + r)
    if hi > lo: d.line([(int(lo), y), (int(hi), y)], fill=7)
for y in range(FY, 136):                # vloer in perspectief
    z = 1 / (y - FY + 14); rij = int(z * 170); schaal = 0.42 + (y - FY) / 60
    zn = 1 / (y + 1 - FY + 14)
    for x in range(SX):
        u = (x - SX / 2) / schaal + 1000
        kol = int(u // 24); rand = u % 24 < 1.2 / schaal or int(zn * 170) != rij
        im.putpixel((x, y), 12 if rand else 8 + (kol + rij * 3) % 4)
d.ellipse([22, 106, 92, 118], fill=13)   # schaduw van DJ Rotom (hij zweeft)
d.rectangle([SX, 16, W - 1, 135], fill=2); d.line([(SX, 16), (SX, 135)], fill=3)
d.rectangle([0, 0, W - 1, 15], fill=2); d.line([(0, 15), (W - 1, 15)], fill=4)
d.rectangle([0, 136, W - 1, 159], fill=2); d.line([(0, 136), (W - 1, 136)], fill=3)
tiles = [bytes(64)]; idx = {tiles[0]: 0}; m = []
for ty in range(32):
    for tx in range(32):
        if ty >= 20 or tx >= 30: m.append(0); continue
        t = im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8)).tobytes()
        if t not in idx: idx[t] = len(tiles); tiles.append(t)
        m.append(idx[t])
n = (len(tiles) + 15) // 16 * 16
ts = Image.new('P', (128, n // 16 * 8), 0); ts.putpalette(im.getpalette())
for i, t in enumerate(tiles): ts.paste(Image.frombytes('P', (8, 8), t), (i % 16 * 8, i // 16 * 8))
ts.save('graphics/jukebox/bg.png', bits=4); open('graphics/jukebox/bg.bin', 'wb').write(struct.pack('<1024H', *m))
print(len(tiles), 'tegels')
# ---------- muzieknoten (2 frames van 16x16 onder elkaar) ----------
N = [['......####......', '......######....', '......##..###...', '......##...##...', '......##...##...', '......##..##....', '......##........', '......##........', '..######........', '.#######........', '.#######........', '..#####.........'],
     ['....##########..', '....##########..', '....##......##..', '....##......##..', '....##......##..', '....##......##..', '....##......##..', '....##......##..', '..####....####..', '.#####...#####..', '.#####...#####..', '..###.....###...']]
nt = Image.new('P', (16, 32), 0); nt.putpalette([0, 0, 0, 255, 255, 255, 16, 16, 32] + [0] * 39)
for f in range(2):
    px = {(x + 1, y + 2) for y, r in enumerate(N[f]) for x, c in enumerate(r) if c == '#'}
    for x in range(16):
        for y in range(16):
            if (x, y) in px: nt.putpixel((x, y + 16 * f), 1)
            elif any((x + a, y + b) in px for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): nt.putpixel((x, y + 16 * f), 2)
nt.save('graphics/jukebox/note.png', bits=4)
