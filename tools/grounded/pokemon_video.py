#!/usr/bin/env python3
"""Video met alle eigen Pokémon na elkaar: naam, type, cry, beide frames van de frontsprite en de evolutiemethode.

Gebruik: python3 tools/grounded/pokemon_video.py uit.mp4 [--vel vel.png] [--lijst]
Leest alles uit de game zelf: volgorde uit docs/concept/NAMEN.md, de rest uit species_info, graphics/pokemon en
sound/direct_sound_samples/cries. Na een wijziging dus gewoon opnieuw draaien. Alleen GEPLAND staat met de hand.
"""
import glob, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
W, H, ZOOM, FPS, RATE = 480, 270, 2, 20, 48000   # getekend op 480x270, tekst onderin op 960x540, video 1920x1080
WISSEL, MIN_DUUR, CRY_OP = 0.6, 4.2, 0.45   # seconden

# Besloten, maar nog niet in de ROM omdat het gebied nog niet bestaat (POKEMON.md)
GEPLAND = {'PURRPILLAR': [('LANYMPH', 'met een level-up op de tepuis')],
           'GNOMAD': [('GNOMETROTTER_ROCK', 'met een level-up na 2000 stappen vooraan in het team; '
                       'de plek bepaalt de vorm')]}

# ------------------------------------------------------------ data uit de broncode
blok = {}
for p in sorted(glob.glob('src/data/pokemon/species_info/*families.h')):
    # het uitgeschakelde Dudunsparce-deel telt niet mee (FU_DUDUNSPARCE = FALSE)
    t = re.sub(r'#if P_GEN_9_CROSS_EVOS && FU_DUDUNSPARCE\n(?:(?!#endif).)*?#else\n(.*?)\s*#endif', r'\1', open(p).read(), flags=re.S)
    for b in re.split(r'\n    \[SPECIES_(?=\w+\])', t)[1:]:
        blok.setdefault(b[:b.index(']')], b)
gfx = open('src/data/graphics/pokemon.h').read()
cry_bin = dict(re.findall(r'^Cry_(\w+)::(?:\n(?!Cry_).*?)*?\n\s*\.incbin "([^"]+)\.bin"', open('sound/direct_sound_data.inc').read(), re.M))
cry_bin = {k.upper(): v + '.wav' for k, v in cry_bin.items()}


def veld(c, k):
    m = re.search(r'\.%s\s*=\s*(.*)' % k, blok[c])
    assert m, (c, k)
    return m.group(1)


def naam(c):
    if c == 'ROTOM_DJ':
        return 'DJ Rotom'
    return re.search(r'_\("([^"]+)"\)', veld(c, 'speciesName')).group(1)


def mooi(s):
    return s.split('_', 1)[1].replace('_', ' ').title()


def voorwaarde(k, a):
    if k == 'IF_KNOWS_MOVE': return f'als hij {mooi(a[0])} kent'
    if k == 'IF_KNOWS_MOVE_TYPE': return f'als hij een {mooi(a[0])}-move kent'
    if k == 'IF_TIME' and a[0] == 'TIME_NIGHT': return "'s nachts"
    if k == 'IF_NOT_TIME' and a[0] == 'TIME_NIGHT': return 'overdag'
    if k == 'IF_TYPE_IN_PARTY': return f'met een {mooi(a[0])}-type in het team'
    if k == 'IF_SPECIES_IN_PARTY': return f'met een {naam(a[0][8:])} in het team'
    if k == 'IF_GENDER' and a[0] == 'MON_FEMALE': return '(alleen vrouwtjes)'
    if k == 'IF_USED_MOVE_X_TIMES': return f'nadat hij {a[1]} keer {mooi(a[0])} heeft gebruikt'
    if k == 'IF_REGION': return f'in {mooi(a[0])}'
    if k == 'IF_ATK_GT_DEF': return 'als Attack hoger is dan Defense'
    if k == 'IF_ATK_LT_DEF': return 'als Defense hoger is dan Attack'
    raise SystemExit(f'onbekende voorwaarde {k} {a}')


def evoluties(c):
    b = re.sub(r'//.*', '', blok[c])
    m = re.search(r'\.evolutions\s*=\s*EVOLUTION\((.*?)\),\s*\n\s*(?=[.#}])', b, re.S)
    uit = {}
    for meth, par, doel, cond in re.findall(r'\{(EVO_\w+),\s*(\w+),\s*SPECIES_(\w+)(?:,\s*CONDITIONS\(((?:\{[^{}]*\},?\s*)+)\))?\}', m.group(1) if m else ''):
        uit.setdefault(doel, []).append((meth, par, [re.split(r',\s*', x) for x in re.findall(r'\{([^{}]*)\}', cond)]))
    return uit


def methode(opties):
    teksten = []
    for meth, par, cond in opties:
        if meth == 'EVO_LEVEL':
            t = f'vanaf level {par}' if int(par) else 'met een level-up'
        elif meth == 'EVO_ITEM':
            t = f'met een {mooi(par)}'
        else:
            raise SystemExit(f'onbekende methode {meth}')
        teksten.append((t, [voorwaarde(c[0], c[1:]) for c in sorted(cond, key=lambda c: c[0] != 'IF_REGION')]))
    t, eerste = teksten[0]
    uit = ' '.join([t] + eerste)
    for _, e in teksten[1:]:   # twee soorten waarvan er een in het team moet zitten (Solclipse, Lunacrim)
        a = re.fullmatch(r'met een (\S+) in het team', e[0]).group(1)
        uit = uit.replace(' in het team', f' of {a} in het team')
    return uit


# ------------------------------------------------------------ soorten in de volgorde van NAMEN.md
sectie, soorten = '', []
per_map = {}
for c, b in blok.items():
    m = re.search(r'\.frontPic\s*=\s*gMonFrontPic_(\w+)', b)
    q = m and re.search(r'gMonFrontPic_%s\[\]\s*=\s*INCGFX_U32\("([^"]+)"' % m.group(1), gfx)
    if q:
        per_map.setdefault(q.group(1), c)
for l in open('docs/concept/NAMEN.md'):
    if l.startswith('## '):
        sectie = l[3:]
    m = re.match(r'^\| (.+?) \| ([\w/]+) \| (.*?) \| `([^`]+)` \|', l)
    if not m or not sectie:
        continue
    stam = os.path.basename(m.group(4))[:-4]
    pad = {'grimer_regional': 'grimer/hoenn', 'muk_regional': 'muk/hoenn'}.get(stam, stam)
    c = per_map[f'graphics/pokemon/{pad}/anim_front.png']
    types = list(dict.fromkeys(re.findall(r'TYPE_(\w+)', veld(c, 'types'))))
    assert [t.title() for t in types] == m.group(2).split('/'), (c, types, m.group(2))
    vorm = re.search(r'\((\w+)\)$', m.group(1))
    if 'Legendar' in sectie: label = 'Legendary'
    elif c == 'ROTOM_DJ': label = 'Vorm van Rotom'
    elif c.startswith(('ORICORIO', 'GNOMETROTTER')): label = f'{vorm.group(1).title()}-vorm'
    elif c.endswith(('_REGIONAL', '_GAUCHO', '_HOENN')): label = 'Regional form'
    elif 'Regional' in sectie: label = 'Regional / convergent'
    elif 'Evolutions' in sectie: label = 'Nieuwe evolutie'
    else: label = 'Nieuwe Pokémon'
    soorten.append(dict(c=c, pad=pad, types=types, label=label))

eigen = {s['c'] for s in soorten}
van = {}   # evoluties uit soorten die zelf niet in de video zitten
for c in blok:
    if c not in eigen:
        for d, o in evoluties(c).items():
            if d in eigen:
                van.setdefault(d, []).append((c, methode(o)))
for s in soorten:
    s['evo'] = [f'Evolueert in {naam(d)} {methode(o)}.' for d, o in evoluties(s['c']).items()]
    doel = list(evoluties(s['c']))
    if s['c'] in GEPLAND:
        assert not s['evo'], f'{s["c"]} evolueert nu in de ROM: haal hem uit GEPLAND'
        s['evo'] = [f'Evolueert in {naam(d)} {t} (gepland, nog niet in de ROM).' for d, t in GEPLAND[s['c']]]
        doel = [d for d, _ in GEPLAND[s['c']]]
    s['evo'] += [f'{naam(b)} evolueert in {naam(s["c"])} {t}.' for b, t in van.get(s['c'], [])]
    if s['c'] == 'ERRORLOG':
        s['evo'][0] = s['evo'][0].replace('met een Errorlog', 'met nog een Errorlog')
    assert s['evo'] or s['label'] != 'Nieuwe evolutie', s['c']
    s['doel'] = doel[0] if doel else None

if '--lijst' in sys.argv:
    for i, s in enumerate(soorten, 1):
        print(i, naam(s['c']), '|', s['label'], '|', '/'.join(s['types']), '|', veld(s['c'], 'cryId'), '|', ' '.join(s['evo']))

# ------------------------------------------------------------ tekenen
font = np.array(Image.open('graphics/fonts/latin_normal.png'))
breedte = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\}', open('src/fonts.c').read(), re.S).group(1))]
kaart = {' ': 0}
for l in open('charmap.txt'):
    m = re.match(r"^'(\\?.)'\s*=\s*([0-9A-F]{2})\s*(@.*)?$", l)
    if m:
        kaart.setdefault(m.group(1)[-1], int(m.group(2), 16))
kaart["'"] = kaart.get("'", kaart.get('’', 0xB4))


def meet(t): return sum(breedte[kaart[ch]] for ch in t)


def schrijf(im, x, y, t, schaal=1, kleur=(255, 255, 255), schaduw=(20, 22, 34)):
    m = np.zeros((16, meet(t) + 1), np.uint8); cx = 0
    for ch in t:
        i, w = kaart[ch], breedte[kaart[ch]]
        g = font[i // 16 * 16:i // 16 * 16 + 16, i % 16 * 16:i % 16 * 16 + w]
        m[:, cx:cx + w] = g; cx += w
    m = m.repeat(schaal, 0).repeat(schaal, 1)
    im.paste(schaduw, (x, y), Image.fromarray(((m == 2) * 255).astype(np.uint8)))
    im.paste(kleur, (x, y), Image.fromarray(((m == 1) * 255).astype(np.uint8)))


def afbreken(t, maxb):
    regels = ['']
    for w in t.split():
        if regels[-1] and meet(regels[-1] + ' ' + w) > maxb:
            regels.append(w)
        else:
            regels[-1] = (regels[-1] + ' ' + w).strip()
    return regels


KLEUR = dict(NORMAL=(168, 168, 120), FIGHTING=(192, 48, 40), FLYING=(140, 130, 230), POISON=(150, 60, 160), GROUND=(214, 178, 90),
             ROCK=(176, 152, 60), BUG=(160, 176, 40), GHOST=(104, 82, 146), STEEL=(150, 150, 180), FIRE=(236, 120, 50),
             WATER=(90, 134, 230), GRASS=(110, 190, 76), ELECTRIC=(238, 196, 50), PSYCHIC=(236, 84, 130), ICE=(130, 204, 206),
             DRAGON=(104, 56, 236), DARK=(108, 84, 70), FAIRY=(224, 134, 176), COSMIC=(50, 64, 140))
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def achtergrond(types):
    a, b = [np.array(KLEUR[t], float) for t in (types[0], types[-1])]
    yy, xx = np.mgrid[0:H, 0:W]
    t = np.clip((xx / W + yy / H) / 2, 0, 1) * 7
    t = (np.floor(t) + (t % 1 > np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W])) / 7
    bg = (a * .42 + 14) * (1 - t[..., None]) + (b * .42 + 14) * t[..., None]
    mid = (a + b) / 2
    for r, f in ((1.0, .62), (.86, .76)):                       # platform onder de Pokémon
        bg[((xx - 240) / (130 * r)) ** 2 + ((yy - 212) / (17 * r)) ** 2 < 1] = mid * f + 26
    return Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))


def met_palet(png, pal, vak):
    im = np.array(Image.open(png).crop(vak))
    p = np.array([list(map(int, l.split())) for l in open(pal).read().split('\n')[3:19]], np.uint8)
    return Image.fromarray(np.dstack([p[im & 15], ((im & 15) > 0) * np.uint8(255)]))


def icoon(c):
    n = re.search(r'gMonIcon_(\w+)', veld(c, 'iconSprite')).group(1)
    p = re.search(r'gMonIcon_%s\[\]\s*=\s*INCGFX_U8\("([^"]+)"' % n, gfx).group(1)
    i = re.search(r'\d+', veld(c, 'iconPalIndex')).group()
    return met_palet(p, f'graphics/pokemon/icon_palettes/pal{i}.pal', (0, 0, 32, 32))


def beelden(nr, s):
    im = achtergrond(s['types'])
    schrijf(im, 12, 8, naam(s['c']), 2)
    schrijf(im, 13, 40, s['label'], 1, (222, 226, 238))
    x = W - 12
    for t in reversed(s['types']):
        f = Image.open(f'graphics/types/{ {"FIGHTING": "fight"}.get(t, t.lower())}.png')
        f = f.convert('RGBA').crop((0, 0, 32, 16)).resize((64, 32), 0)
        x -= 64; im.paste(f, (x, 10), f); x -= 4
    t = f'{nr}/{len(soorten)}'
    schrijf(im, W - 12 - meet(t), 44, t, 1, (222, 226, 238))
    if s['evo']:
        ImageDraw.Draw(im).rectangle((0, H - 42, W, H), fill=(24, 26, 40))
        ImageDraw.Draw(im).line((0, H - 42, W, H - 42), fill=KLEUR[s['types'][0]], width=2)
        links = 12
        if s['doel']:
            ic = icoon(s['doel']); im.paste(ic, (8, H - 38), ic); links = 48
    d = f'graphics/pokemon/{s["pad"]}'
    fr = [met_palet(f'{d}/anim_front.png', f'{d}/normal.pal', (0, 64 * k, 64, 64 * k + 64)) for k in (0, 1)]
    onder = fr[0].getbbox()[3]
    uit = []
    for f in fr:
        k = im.copy(); g = f.resize((192, 192), 0)
        k.paste(g, (144, 220 - onder * 3), g); k = k.resize((W * 2, H * 2), 0)
        if s['evo']:   # zo groot mogelijk: een regel op 4x, anders twee op 3x of 2x
            for schaal, maxr in ((4, 1), (3, 2), (2, 2)):
                r = [q for e in s['evo'] for q in afbreken(e, (W - links - 10) * 2 // schaal)]
                if len(r) <= maxr:
                    break
            assert len(r) <= maxr, r
            stap = 13 * schaal
            for i, q in enumerate(r):
                schrijf(k, links * 2, H * 2 - 41 - len(r) * stap // 2 - schaal + i * stap, q, schaal)
        uit.append(np.array(k))
    assert (uit[0] != uit[1]).any(), s['c']
    return uit


def cry(s):
    sym = re.sub('^CRY_', '', veld(s['c'], 'cryId').split(',')[0]).replace('_', '')
    with wave.open(cry_bin[sym]) as w:
        d, r, sw = w.readframes(w.getnframes()), w.getframerate(), w.getsampwidth()
        assert w.getnchannels() == 1
    a = (np.frombuffer(d, np.uint8) - 128.) / 128 if sw == 1 else np.frombuffer(d, '<i2') / 32768.
    n = int(len(a) * RATE / r)
    return np.interp(np.arange(n) * r / RATE, np.arange(len(a)), a) * .8


uit = sys.argv[1]
if '--vel' in sys.argv:
    kol = 8
    vel = Image.new('RGB', (kol * W // 2, -(-len(soorten) // kol) * H // 2))
    for i in range(len(soorten)):
        vel.paste(Image.fromarray(beelden(i + 1, soorten[i])[i % 2]).resize((W // 2, H // 2), 1), (i % kol * W // 2, i // kol * H // 2))
    vel.save(sys.argv[sys.argv.index('--vel') + 1])
tmp = tempfile.mktemp('.wav')
geluid, lengtes = [], []
for s in soorten:
    c = cry(s)
    n = round(max(MIN_DUUR, CRY_OP + len(c) / RATE + .6) * FPS)
    a = np.zeros(n * RATE // FPS); o = int(CRY_OP * RATE); a[o:o + len(c)] = c
    geluid.append(a); lengtes.append(n)
with wave.open(tmp, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes((np.concatenate(geluid).clip(-1, 1) * 32767).astype('<i2').tobytes())
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * 2}x{H * 2}', '-r', str(FPS), '-i', '-',
                       '-i', tmp, '-vf', f'scale={W * 2 * ZOOM}:{H * 2 * ZOOM}:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-crf', '22', '-preset', 'medium',
                       '-tune', 'animation', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', uit], stdin=subprocess.PIPE)
for i, (s, n) in enumerate(zip(soorten, lengtes)):
    b = beelden(i + 1, s)
    for k in range(n):
        f = b[int(k / FPS / WISSEL) % 2]
        licht = min(1, (k + 1) / 4, (n - k) / 4)             # korte in- en uitfade
        ff.stdin.write((f if licht == 1 else (f * licht).astype(np.uint8)).tobytes())
ff.stdin.close()
assert ff.wait() == 0
os.remove(tmp)
print(f'{len(soorten)} Pokémon, {sum(lengtes) / FPS / 60:.1f} minuten: {uit}')
