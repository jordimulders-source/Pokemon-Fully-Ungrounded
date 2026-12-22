#!/usr/bin/env python3
"""Zet alle eigen soorten (docs/concept/NAMEN.md) in de ROM: graphics, cry, constanten, Pokédex, species_info.

Gebruik: python3 tools/grounded/fu_soorten.py   (vanuit de repo; daarna make)
- Bron per soort: NAMEN.md (naam, type, frontsprite), graphics_proef/ (frame 2, rug, shiny, voetafdruk, positie),
  <spritemap>/icoon/af/icon.png, docs/concept/cries/*/af/<stam>.wav.
- Besloten of voorgestelde waarden: tools/grounded/fu_data.json. Al het andere is VOORLOPIG (gemarkeerd in de code).
- Schrijft alleen tussen FU_SOORTEN-markers, het hele species_info/fu_families.h en regels met '// FU' in pokedex_orders.h.
  Opnieuw draaien is veilig. Grimer en Muk (regional) zitten al in de ROM (SPECIES_*_HOENN) en worden overgeslagen.
"""
import atexit, csv, glob, hashlib, json, os, re, shutil
from PIL import Image

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SP = f'{R}/docs/concept/sprites'
GP = f'{SP}/graphics_proef'
F2 = f'{GP}/frame2'
os.chdir(R)


def inhoud():  # (mtime, hash) van alles waar dit script in schrijft
    uit = {}
    for m in ('graphics/pokemon', 'sound/direct_sound_samples/cries', 'src/data', 'include'):
        for d, _, fs in os.walk(m):
            for f in fs:
                if f.endswith(('.png', '.pal', '.wav', '.h', '.inc', '.json')):
                    q = os.path.join(d, f)
                    uit[q] = (os.stat(q).st_mtime_ns, hashlib.md5(open(q, 'rb').read()).digest())
    return uit


def herstel_tijden(oud):  # ongewijzigde bestanden houden hun tijd: anders zet make 800+ sprites en cries opnieuw om
    for q, (tijd, h) in oud.items():
        if os.path.exists(q) and os.stat(q).st_mtime_ns != tijd and hashlib.md5(open(q, 'rb').read()).digest() == h:
            os.utime(q, ns=(tijd, tijd))


atexit.register(herstel_tijden, inhoud())

# ---------------------------------------------------------------- soorten uit NAMEN.md
SECTIE = {'New': 'new', 'Evolutions of existing': 'evo', 'Regional forms': 'reg', 'Legendaries': 'leg'}
rows, sectie = [], None
for line in open('docs/concept/NAMEN.md'):
    if line.startswith('## '):
        sectie = next((v for k, v in SECTIE.items() if line[3:].startswith(k)), None)
    m = re.match(r'^\| (.+?) \| ([\w/]+) \| (.*?) \| `([^`]+)` \|', line)
    if m and sectie:
        rows.append(dict(naam=m.group(1), types=m.group(2).split('/'), wat=m.group(3), sprite=m.group(4), sectie=sectie))

# regionale vormen: (basisconstante, achtervoegsel); de rest met een eigen naam krijgt een eigen dexnummer
REGIONAAL = {
    '"Silicobra" (regional)': ('SILICOBRA', 'REGIONAL'), 'Abra (regional)': ('ABRA', 'REGIONAL'),
    'Kadabra (regional)': ('KADABRA', 'REGIONAL'), 'Alakazam (regional)': ('ALAKAZAM', 'REGIONAL'),
    'Rufflet (regional)': ('RUFFLET', 'REGIONAL'), 'Oddish (regional)': ('ODDISH', 'REGIONAL'),
    'Gloom (regional)': ('GLOOM', 'REGIONAL'), 'Vileplume (regional)': ('VILEPLUME', 'REGIONAL'),
    'Baltoy (regional)': ('BALTOY', 'REGIONAL'), 'Claydol (regional)': ('CLAYDOL', 'REGIONAL'),
    'Swablu (regional)': ('SWABLU', 'REGIONAL'), 'Altaria (regional)': ('ALTARIA', 'REGIONAL'),
    'Oricorio (cumbia)': ('ORICORIO', 'CUMBIA'), 'Oricorio (tango)': ('ORICORIO', 'TANGO'),
    'Oricorio (samba)': ('ORICORIO', 'SAMBA'), 'Pincurchin (regional)': ('PINCURCHIN', 'REGIONAL'),
    'Staryu (regional)': ('STARYU', 'REGIONAL'), 'Starmie (regional)': ('STARMIE', 'REGIONAL'),
    'Lotad (gaucho)': ('LOTAD', 'GAUCHO'), 'Lombre (gaucho)': ('LOMBRE', 'GAUCHO'),
    'Ludicolo (gaucho)': ('LUDICOLO', 'GAUCHO'), 'Mr. Mime (regional)': ('MR_MIME', 'REGIONAL'),
    'Jynx (regional)': ('JYNX', 'REGIONAL'), 'Poliwag (regional)': ('POLIWAG', 'REGIONAL'),
    'Poliwhirl (regional)': ('POLIWHIRL', 'REGIONAL'), 'Poliwrath (regional)': ('POLIWRATH', 'REGIONAL'),
    'Hitmonlee (regional)': ('HITMONLEE', 'REGIONAL'), 'Hitmonchan (regional)': ('HITMONCHAN', 'REGIONAL'),
    '"DJ Rotom"': ('ROTOM', 'DJ'),
}
# regionale vormen met een eigen cry (Jordi, 19 dec: "Ja eigen cries")
REGIONAAL_EIGEN_CRY = {'ROTOM_DJ'}
AL_IN_ROM = {'Grimer (regional)', 'Muk (regional)'}
STARTERS = {'PALPACA', 'LLAMAULER', 'CHOLUCHA', 'BANDOLINGO', 'COATHIEF', 'VIGILOOT', 'NOCTICUE', 'MOONKEY', 'CURIQUI'}
# vormen van één eigen soort (zelfde dexnummer; de eerste is de basis)
VORMEN = {'"Gnometrotter" (Rock)': ('GNOMETROTTER', 'ROCK'), '"Gnometrotter" (Ice)': ('GNOMETROTTER', 'ICE'),
          '"Gnometrotter" (Grass)': ('GNOMETROTTER', 'GRASS')}

def pascal(c):
    return ''.join(w.capitalize() for w in c.split('_'))

soorten = []
for r in rows:
    if r['naam'] in AL_IN_ROM:
        continue
    stam = os.path.basename(r['sprite'])[:-4]
    if r['naam'] in REGIONAAL:
        base, suf = REGIONAAL[r['naam']]
        const, dex, disp = f'{base}_{suf}', base, None
    elif r['naam'] in VORMEN:
        base, suf = VORMEN[r['naam']]
        const, dex, disp = f'{base}_{suf}', base, 'Gnometrotter'
    else:
        disp = re.sub(r'^"([^"]+)".*$', r'\1', r['naam'])
        const = re.sub(r'[^A-Z0-9]+', '_', disp.upper()).strip('_')
        dex, base = const, None
    if disp is None:  # regionale vorm houdt de naam van de soort
        disp = re.sub(r'\s*\(.*\)$', '', r['naam']).strip('"')
        if disp == 'DJ Rotom':
            disp = 'Rotom'
    soorten.append(dict(r, stam=stam, const=const, dex=dex, disp=disp, regional=r['naam'] in REGIONAAL,
                        eigen_dex=r['naam'] not in REGIONAAL and not (r['naam'] in VORMEN and VORMEN[r['naam']][1] != 'ROCK')))
assert all(len(s['disp']) <= 12 for s in soorten), [s['disp'] for s in soorten if len(s['disp']) > 12]

# ---------------------------------------------------------------- bronbestanden
pos = {r[1]: r for r in list(csv.reader(open(f'{GP}/positie/positie.tsv'), delimiter='\t'))[1:]}
cries = {os.path.basename(p)[:-4]: p for p in glob.glob('docs/concept/cries/*/af/*.wav')}

# frame 2: af/ (Gemini), batch_a-e (script, soms oude werknamen), vijf soorten met een eigen map
f2 = {os.path.basename(p)[:-len('_anim_front.png')]: p for p in glob.glob(f'{F2}/af/*_anim_front.png')}
oud2stam = {}
for p in glob.glob(f'{F2}/batch_*/*.py'):
    for k, v in re.findall(r"'(\w+)'\s*[:,]\s*'([\w/]+\.png)'", open(p).read()):
        oud2stam[k] = os.path.basename(v)[:-4]
for p in glob.glob(f'{F2}/batch_*/*_anim_front.png'):
    k = os.path.basename(p)[:-len('_anim_front.png')]
    f2.setdefault(oud2stam.get(k, k), p)
f2.update(cuyby=f'{SP}/cuyby/af/cuyby.png', cuychu=f'{SP}/cuyby_evo/af/cuychu.png',
          zapacha=f'{SP}/viscacha/frame2/viscacha_anim_front.png', gengas=f'{SP}/gengas/frame2/gengas_anim_front.png',
          soulibri=f'{SP}/kolibrie/af/anim_front.png')

anim, frames = {}, {}
for p in [f'{F2}/af/animids.txt'] + sorted(glob.glob(f'{F2}/batch_*/animids.txt')):
    for line in open(p):
        m = re.match(r'^(\w+) (ANIM_\w+)(.*)$', line.strip())
        if not m:
            continue
        k = oud2stam.get(m.group(1), m.group(1))
        anim.setdefault(k, m.group(2))
        ft = re.search(r'frametabel: ((?:FRAME\(\d+,\s*\d+\)\s*)+)', m.group(3))
        if ft:
            frames.setdefault(k, re.findall(r'FRAME\((\d+),\s*(\d+)\)', ft.group(1)))
# eigen animaties (v0.0.1141; af/animids.txt)
EIGEN = {'kunturay': ('ANIM_FU_KUNTURAY', 'BACK_ANIM_FU_KUNTURAY'), 'pumakay': ('ANIM_FU_PUMAKAY', 'BACK_ANIM_FU_PUMAKAY'),
         'yakuray': ('ANIM_FU_YAKURAY', 'BACK_ANIM_FU_YAKURAY'), 'mamallpa': ('ANIM_FU_MAMALLPA', 'BACK_ANIM_FU_MAMALLPA'),
         'regicosmo': ('ANIM_FU_REGICOSMO', None), 'hitmonchan_regional': ('ANIM_FU_SHORYUKEN', None)}
frames['hitmonchan_regional'] = [('0', '6'), ('1', '36'), ('0', '1')]

ICON_PALS = []
for i in range(6):
    v = [int(x) for x in open(f'graphics/pokemon/icon_palettes/pal{i}.pal').read().split()[3:]]
    ICON_PALS.append([tuple(v[j:j + 3]) for j in range(0, 48, 3)])

def icoon(s):
    d = os.path.dirname(os.path.dirname(s['sprite']))
    for p in (f'{SP}/{d}/icoon/af/icon.png', f'{SP}/{d}/icoon/{s["stam"]}/af/icon.png'):
        if os.path.exists(p):
            return p
    raise SystemExit(f'geen icoon voor {s["naam"]}')

def icoonpalet(p):
    im = Image.open(p)
    pal = im.getpalette()[:48]
    pal = [tuple(pal[j:j + 3]) for j in range(0, 48, 3)]
    used = set(im.getdata())
    for i, ip in enumerate(ICON_PALS):
        if all(pal[u] == ip[u] for u in used if u):
            return i
    raise SystemExit(f'icoonpalet onbekend: {p}')

KLEUR = {'BODY_COLOR_RED': (200, 50, 50), 'BODY_COLOR_BLUE': (60, 90, 200), 'BODY_COLOR_YELLOW': (230, 210, 60),
         'BODY_COLOR_GREEN': (70, 170, 70), 'BODY_COLOR_BLACK': (40, 40, 40), 'BODY_COLOR_BROWN': (140, 90, 50),
         'BODY_COLOR_PURPLE': (140, 70, 170), 'BODY_COLOR_GRAY': (140, 140, 140), 'BODY_COLOR_WHITE': (235, 235, 230),
         'BODY_COLOR_PINK': (240, 150, 180)}

def lichaamskleur(im):
    pal = im.getpalette()[:48]
    cnt = {}
    for v in list(im.getdata())[:64 * 64]:
        if v:
            cnt[v] = cnt.get(v, 0) + 1
    # de omlijning (donkerste kleur) telt niet mee
    def l(i): return sum(pal[3 * i:3 * i + 3])
    donker = min(cnt, key=l)
    cnt.pop(donker, None)
    rgb = [0, 0, 0]; n = 0
    for i, c in sorted(cnt.items(), key=lambda x: -x[1])[:4]:
        for k in range(3): rgb[k] += pal[3 * i + k] * c
        n += c
    rgb = [x / n for x in rgb]
    return min(KLEUR, key=lambda k: sum((a - b) ** 2 for a, b in zip(KLEUR[k], rgb)))

def schrijf_pal(fn, cols):
    open(fn, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in cols))

def voetafdruk(src, dst):
    f = Image.open(src)
    out = Image.new('P', (16, 16)); out.putpalette([255, 255, 255, 98, 98, 98] + [0] * 762)
    if f.mode == '1' or f.mode == 'L':
        out.putdata([1 if v == 0 else 0 for v in f.getdata()])
    else:
        out.putdata([1 if v else 0 for v in f.convert('P').getdata()])
    out.save(dst)

# ---------------------------------------------------------------- graphics en cries kopiëren
def geen_dubbele(paren):  # na een merge kan een soort dubbel staan; json houdt dan stil alleen de laatste
    d = {}
    for k, v in paren:
        if k in d and d[k] != v:
            raise SystemExit(f'fu_data.json: {k} staat dubbel met verschillende waarden; voeg ze samen')
        d[k] = v
    return d


data = json.load(open('tools/grounded/fu_data.json'), object_pairs_hook=geen_dubbele)
for s in soorten:
    st = s['stam']
    d = f'graphics/pokemon/{st}'
    os.makedirs(d, exist_ok=True)
    src = f2.get(st)
    assert src, f'geen frame 2 voor {s["naam"]}'
    im = Image.open(src)
    assert im.size == (64, 128) and im.mode == 'P', (src, im.size, im.mode)
    im.save(f'{d}/anim_front.png')
    rug = Image.open(f'{GP}/rug_af/{st}.png')
    if rug.getpalette()[:48] == im.getpalette()[:48]:
        shutil.copy(f'{GP}/rug_af/{st}.png', f'{d}/back.png')
    else:  # andere volgorde in het palet (Scrapstack, glitch-lijn): per kleur naar de dichtstbijzijnde frontkleur
        pa, pb = im.getpalette()[:48], rug.getpalette()[:48]
        ca = [tuple(pa[3 * i:3 * i + 3]) for i in range(16)]
        cb = [tuple(pb[3 * i:3 * i + 3]) for i in range(16)]
        kaart = [0] + [min(range(1, 16), key=lambda j: sum((x - y) ** 2 for x, y in zip(ca[j], cb[i]))) for i in range(1, 16)]
        nr = Image.new('P', rug.size); nr.putpalette(pa + [0] * (768 - 48))
        nr.putdata([kaart[v] for v in rug.getdata()]); nr.save(f'{d}/back.png')
    p = im.getpalette()[:48]
    schrijf_pal(f'{d}/normal.pal', [tuple(p[j:j + 3]) for j in range(0, 48, 3)])
    sh = [tuple(map(int, l.split())) for l in open(f'{GP}/shiny/af/{st}_shiny.pal').read().split('\n')[3:19]]
    schrijf_pal(f'{d}/shiny.pal', sh)
    ic = icoon(s)
    shutil.copy(ic, f'{d}/icon.png')
    s['iconPal'] = icoonpalet(ic)
    voetafdruk(f'{GP}/voetafdruk/af/{st}.png', f'{d}/footprint.png')
    s['kleur'] = lichaamskleur(im)
    if not s['regional'] or s['const'] in REGIONAAL_EIGEN_CRY:
        shutil.copy(cries[st], f'sound/direct_sound_samples/cries/{st}.wav')
        s['cry'] = f'CRY_{s["const"]}' if s['const'] not in ('GNOMETROTTER_ICE', 'GNOMETROTTER_GRASS') else 'CRY_GNOMETROTTER_ROCK'
    else:
        base = REGIONAAL[s['naam']][0]
        s['cry'] = {'ORICORIO': 'CRY_ORICORIO_BAILE'}.get(base, f'CRY_{base}')
    pz = pos[st]
    s['pos'] = dict(fy=int(pz[2]), fs=pz[3], by=int(pz[4]) if pz[4] != '-' else 0,
                    bs=pz[5] if pz[5] != '-' else pz[3], elev=int(pz[6] or 0))
    s['symbool'] = pascal(s['const'])

eigen = [s for s in soorten if s['eigen_dex']]
eigen_cry = [s for s in soorten if (not s['regional'] or s['const'] in REGIONAAL_EIGEN_CRY) and s['const'] not in ('GNOMETROTTER_ICE', 'GNOMETROTTER_GRASS')]

# ---------------------------------------------------------------- code schrijven
def regio(path, begin, end, body):
    t = open(path).read()
    i = t.index(begin) + len(begin)
    j = t.index(end)
    open(path, 'w').write(t[:i] + '\n' + body + t[j:] if body else t[:i] + '\n' + t[j:])

GUARD_C = '#if P_FU_SOORTEN\n{}#endif //P_FU_SOORTEN\n'
regio('include/constants/species.h', '    // FU_SOORTEN_BEGIN', '    // FU_SOORTEN_END',
      ''.join(f'    SPECIES_{s["const"]},\n' for s in soorten))
regio('include/constants/pokedex.h', '    // FU_SOORTEN_BEGIN', '    // FU_SOORTEN_END',
      ''.join(f'    NATIONAL_DEX_{s["dex"]},\n' for s in eigen))
t = open('include/constants/pokedex.h').read()
t = re.sub(r'#define NATIONAL_DEX_COUNT  NATIONAL_DEX_\w+ // FU_LAATSTE', f'#define NATIONAL_DEX_COUNT  NATIONAL_DEX_{eigen[-1]["dex"]} // FU_LAATSTE', t)
open('include/constants/pokedex.h', 'w').write(t)
regio('include/constants/cries.h', '// FU_SOORTEN_BEGIN', '// FU_SOORTEN_END',
      GUARD_C.format(''.join(f'    CRY_{s["const"]},\n' for s in eigen_cry)))
GUARD_S = '.if P_FU_SOORTEN == TRUE\n{}.endif @ P_FU_SOORTEN\n'
regio('sound/cry_tables.inc', '@ FU_SOORTEN_BEGIN', '@ FU_SOORTEN_END',
      GUARD_S.format(''.join(f'\tcry Cry_{s["symbool"]}\n' for s in eigen_cry)))
regio('sound/cry_tables.inc', '@ FU_SOORTEN_REV_BEGIN', '@ FU_SOORTEN_REV_END',
      GUARD_S.format(''.join(f'\tcry_reverse Cry_{s["symbool"]}\n' for s in eigen_cry)))
regio('sound/direct_sound_data.inc', '@ FU_SOORTEN_BEGIN', '@ FU_SOORTEN_END', GUARD_S.format(''.join(
    f'\t.align 2\nCry_{s["symbool"]}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/{s["stam"]}.bin"\n.endif\n'
    for s in eigen_cry)))

g = ''
for s in soorten:
    n, st = s['symbool'], s['stam']
    g += (f'    const u32 gMonFrontPic_{n}[] = INCGFX_U32("graphics/pokemon/{st}/anim_front.png", ".4bpp.smol");\n'
          f'    const u16 gMonPalette_{n}[] = INCGFX_U16("graphics/pokemon/{st}/normal.pal", ".gbapal");\n'
          f'    const u32 gMonBackPic_{n}[] = INCGFX_U32("graphics/pokemon/{st}/back.png", ".4bpp.smol");\n'
          f'    const u16 gMonShinyPalette_{n}[] = INCGFX_U16("graphics/pokemon/{st}/shiny.pal", ".gbapal");\n'
          f'    const u8 gMonIcon_{n}[] = INCGFX_U8("graphics/pokemon/{st}/icon.png", ".4bpp");\n'
          f'#if P_FOOTPRINTS\n    const u8 gMonFootprint_{n}[] = INCGFX_U8("graphics/pokemon/{st}/footprint.png", ".1bpp");\n#endif //P_FOOTPRINTS\n')
regio('src/data/graphics/pokemon.h', '// FU_SOORTEN_BEGIN', '// FU_SOORTEN_END', GUARD_C.format(g))

# learnsets
lu, eg = '', ''
for s in soorten:
    d = data.get(s['const'], {})
    moves = d.get('levelUp', [[1, 'MOVE_TACKLE'], [1, 'MOVE_GROWL']])
    v = '' if 'levelUp' in d and 'levelUp' not in d.get('voorlopig', []) else ' // VOORLOPIG (moves in overleg)'
    lu += f'static const struct LevelUpMove s{s["symbool"]}LevelUpLearnset[] = {{{v}\n'
    lu += ''.join(f'    LEVEL_UP_MOVE({l:2d}, {m}),\n' for l, m in moves) + '    LEVEL_UP_END\n};\n'
    em = d.get('eggMoves', [])
    eg += f'static const u16 s{s["symbool"]}EggMoveLearnset[] = {{{v}\n' + ''.join(f'    {m},\n' for m in em) + '    MOVE_UNAVAILABLE,\n};\n'
regio('src/data/pokemon/level_up_learnsets/gen_9.h', '// FU_SOORTEN_BEGIN', '// FU_SOORTEN_END', GUARD_C.format(lu))
regio('src/data/pokemon/egg_moves.h', '// FU_SOORTEN_BEGIN', '// FU_SOORTEN_END', GUARD_C.format(eg))
al_path = 'src/data/pokemon/all_learnables.json'
al = json.load(open(al_path))
for s in soorten:
    key = re.sub(r'(?!^)([A-Z]+)', r'_\1', s['symbool']).upper()
    d = data.get(s['const'], {})
    if key not in al or 'tm' in d:   # met een besloten TM-lijst: learnables = level-up + egg moves + TM/HM's
        al[key] = sorted({m for _, m in d.get('levelUp', [[1, 'MOVE_TACKLE'], [1, 'MOVE_GROWL']])} | set(d.get('eggMoves', [])) | set(d.get('tm', [])))
open(al_path, 'w').write(json.dumps(al, indent=2) + '\n')

# species_info
def tekst(t): return t.replace('"', '\\"')
out = ['// GEGENEREERD door tools/grounded/fu_soorten.py uit docs/concept/NAMEN.md en tools/grounded/fu_data.json.',
       '// Niet met de hand aanpassen: waarden in fu_data.json zetten en het script opnieuw draaien.',
       '// VOORLOPIG = nog niet besproken met Jordi (stats, abilities, moves, geslacht, Pokédex, evoluties).',
       '#ifdef __INTELLISENSE__', 'const struct SpeciesInfo gSpeciesInfoFU[] =', '{', '#endif', '', '#if P_FU_SOORTEN']
for s in soorten:
    d = data.get(s['const'], {})
    vl = set(d.get('voorlopig', [])) | ({'stats', 'abilities', 'gender', 'levelUp', 'eggMoves', 'height', 'weight', 'category',
                                         'description', 'catchRate', 'expYield', 'evYield', 'growthRate', 'eggGroups'} - set(d))
    V = lambda k: ' // VOORLOPIG' if k in vl else ''
    leg = s['sectie'] == 'leg'
    stats = d.get('stats', [90] * 6 if leg else [60] * 6)
    ab = d.get('abilities', ['ABILITY_BALL_FETCH', 'ABILITY_NONE', 'ABILITY_NONE'])
    gender = d.get('gender', 'MON_GENDERLESS' if leg else 'PERCENT_FEMALE(12.5)' if s['const'] in STARTERS else 'PERCENT_FEMALE(50)')
    ev = d.get('evYield', {'HP': 3} if leg else {'HP': 1})
    desc = d.get('description', ['Data on this Pokémon is still being', 'gathered.'])
    types = ', '.join(f'TYPE_{t.upper()}' for t in s['types'])
    pz = s['pos']
    fr = frames.get(s['stam'], [('0', '10'), ('1', '15'), ('0', '10')])
    fa, ba = EIGEN.get(s['stam'], (anim.get(s['stam'], 'ANIM_V_SLIDE'), None))
    ba = ba or 'BACK_ANIM_CONCAVE_ARC_SMALL'
    breed = int(re.search(r'\((\d+),', pz['fs']).group(1))
    sh = 'SHADOW_SIZE_S' if breed <= 40 else 'SHADOW_SIZE_M' if breed <= 56 else 'SHADOW_SIZE_L'
    dexc = f'NATIONAL_DEX_{s["dex"]}'
    L = [f'    [SPECIES_{s["const"]}] = // {s["naam"]}', '    {']
    for k, v in zip(['baseHP', 'baseAttack', 'baseDefense', 'baseSpeed', 'baseSpAttack', 'baseSpDefense'], stats):
        L.append(f'        .{k:<13} = {v},{V("stats")}')
    L += [f'        .types = MON_TYPES({types}),',
          f'        .catchRate = {d.get("catchRate", 3 if leg else 45)},{V("catchRate")}',
          f'        .expYield = {d.get("expYield", 270 if leg else 100)},{V("expYield")}']
    L += [f'        .evYield_{k} = {v},{V("evYield")}' for k, v in ev.items()]
    L += [f'        .genderRatio = {gender},{V("gender")}',
          f'        .eggCycles = {d.get("eggCycles", 120 if leg else 20)},',
          f'        .friendship = {d.get("friendship", "0" if leg else "STANDARD_FRIENDSHIP")},',
          *([f'        .itemRare = {d["itemRare"]},'] if d.get('itemRare') else []),
          f'        .growthRate = {d.get("growthRate", "GROWTH_SLOW" if leg else "GROWTH_MEDIUM_FAST")},{V("growthRate")}',
          f'        .eggGroups = MON_EGG_GROUPS({", ".join(d.get("eggGroups", ["EGG_GROUP_NO_EGGS_DISCOVERED"] if leg else ["EGG_GROUP_FIELD"]))}),{V("eggGroups")}',
          f'        .abilities = {{ {", ".join(ab)} }},{V("abilities")}',
          f'        .bodyColor = {d.get("bodyColor", s["kleur"])},',
          f'        .speciesName = _("{s["disp"]}"),',
          f'        .cryId = {s["cry"]},',
          f'        .natDexNum = {dexc},',
          f'        .categoryName = _("{d.get("category", "Unknown")}"),{V("category")}',
          f'        .height = {d.get("height", 10)},{V("height")}',
          f'        .weight = {d.get("weight", 100)},{V("weight")}',
          f'        .description = COMPOUND_STRING({V("description").strip()}']
    L += [f'            "{tekst(x)}{chr(92) + "n" if i < len(desc) - 1 else ""}"' + (')' if i == len(desc) - 1 else '') + (',' if i == len(desc) - 1 else '') for i, x in enumerate(desc)]
    L += [f'        .pokemonScale = {d.get("pokemonScale", 256)},', f'        .pokemonOffset = {d.get("pokemonOffset", 0)},',
          f'        .trainerScale = {d.get("trainerScale", 256)},', f'        .trainerOffset = {d.get("trainerOffset", 0)},',
          f'        .frontPic = gMonFrontPic_{s["symbool"]},', f'        .frontPicSize = {pz["fs"]},',
          f'        .frontPicYOffset = {pz["fy"]},', '        .frontAnimFrames = ANIM_FRAMES(']
    L += [f'            ANIMCMD_FRAME({a}, {b}),' for a, b in fr]
    L += ['        ),', f'        .frontAnimId = {fa},',
          f'        .enemyMonElevation = {pz["elev"]},',
          f'        .backPic = gMonBackPic_{s["symbool"]},', f'        .backPicSize = {pz["bs"]},',
          f'        .backPicYOffset = {d.get("backPicYOffset", pz["by"])},', f'        .backAnimId = {ba},',
          f'        .palette = gMonPalette_{s["symbool"]},', f'        .shinyPalette = gMonShinyPalette_{s["symbool"]},',
          f'        .iconSprite = gMonIcon_{s["symbool"]},', f'        .iconPalIndex = {s["iconPal"]},',
          f'        .pokemonJumpType = PKMN_JUMP_TYPE_{"NONE" if leg or pz["elev"] else "NORMAL"},',
          f'        SHADOW(0, {2 + pz["elev"]}, {sh})' if not pz['elev'] else f'        SHADOW(0, {pz["elev"] + 4}, {sh})',
          f'        FOOTPRINT({s["symbool"]})']
    if leg:
        L += ['        .isSubLegendary = TRUE,' if s['const'].startswith('REGI') else '        .isRestrictedLegendary = TRUE,',
              '        .isFrontierBanned = TRUE,', '        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,']
    for k in ('formSpeciesIdTable', 'formChangeTable'):  # vorm die met een item wisselt (DJ Rotom)
        if k in d:
            L.append(f'        .{k} = {d[k]},')
    if d.get('evolutions'):
        L += ['        .evolutions = EVOLUTION(' + ',\n                                '.join(('{%s, %s, SPECIES_%s, CONDITIONS({%s})}' if len(e) == 4 else '{%s, %s, SPECIES_%s}') % tuple(e) for e in d['evolutions']) + '),']
    L += [f'        .levelUpLearnset = s{s["symbool"]}LevelUpLearnset,',
          f'        .teachableLearnset = s{s["symbool"]}TeachableLearnset,',
          f'        .eggMoveLearnset = s{s["symbool"]}EggMoveLearnset,']
    if d.get('formTables'):  # vormen die met een item in elkaar veranderen (Oricorio)
        L += [f'        .formSpeciesIdTable = s{d["formTables"]}FormSpeciesIdTable,', f'        .formChangeTable = s{d["formTables"]}FormChangeTable,']
    L += ['    },', '']
    out += L
out += ['#endif //P_FU_SOORTEN', '', '#ifdef __INTELLISENSE__', '};', '#endif', '']
open('src/data/pokemon/species_info/fu_families.h', 'w').write('\n'.join(out))

# Pokédex-volgorde (A-Z, gewicht, lengte); alle FU-regels opnieuw
po = 'src/data/pokemon/pokedex_orders.h'
L = [l for l in open(po).read().split('\n') if not l.endswith('// FU')]
def blok(start, stop):
    a = next(i for i, l in enumerate(L) if l.startswith(start))
    b = next(i for i in range(a + 1, len(L)) if L[i].startswith('};'))
    return a, b
def invoeg_alfabet(s):
    a, b = blok('const u16 gPokedexOrder_Alphabetical', '')
    naam = s['disp'].upper().replace('.', '').replace(' ', '_')
    for i in range(a + 2, b):
        m = re.match(r'\s*NATIONAL_DEX_(\w+),', L[i])
        if m and m.group(1) > naam:
            L.insert(i, f'    NATIONAL_DEX_{s["dex"]}, // FU'); return
    L.insert(b, f'    NATIONAL_DEX_{s["dex"]}, // FU')
def invoeg_maat(s, lijst, waarde, pat):
    a, b = blok(lijst, '')
    plek = None
    for i in range(a, b):
        m = re.search(pat, L[i])
        if m and float(m.group(1)) > waarde:
            plek = i; break
    if plek is None:
        plek = b
    L.insert(plek, f'    NATIONAL_DEX_{s["dex"]}, // FU')
for s in eigen:
    d = data.get(s['const'], {})
    invoeg_alfabet(s)
    invoeg_maat(s, 'const u16 gPokedexOrder_Weight', d.get('weight', 100) / 10, r'/ ([\d.]+) kg')
    invoeg_maat(s, 'const u16 gPokedexOrder_Height', d.get('height', 10) / 10, r'/ ([\d.]+)m')
open(po, 'w').write('\n'.join(L))

print(f'{len(soorten)} soorten, {len(eigen)} met een eigen dexnummer (laatste: {eigen[-1]["dex"]}), {len(eigen_cry)} eigen cries')
