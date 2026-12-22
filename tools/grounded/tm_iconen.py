"""TM- en HM-iconen (24x24) met het typesymbool in het midden: python3 tools/grounded/tm_iconen.py [vel.png]
Schrijft graphics/items/icons/fu_tm/<type>.png, fu_hm/<type>.png en src/data/graphics/fu_tm_icons.h.
Symbolen en kleuren komen uit src/data/fu_battle_ui_types.h (zelfde als in het gevecht)."""
import math, os, re, sys
from PIL import Image
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
VERSIE = 'b'
bron = open(R + '/src/data/fu_battle_ui_types.h').read()
sym, kleur = (dict((n, [int(x, 0) for x in v.split(',')]) for n, v in re.findall(r'\[TYPE_(\w+)\] = \{([^}]*)\}', deel))
              for deel in bron.split('sTypeColors[')[:2])

def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
WIT, DONKER = (255, 255, 255), (20, 20, 36)
ZILVER, GOUD = (176, 186, 208), (232, 184, 72)

def ramp(c):
    # donker naar licht, schaduw iets naar blauw
    return [mix(c, (24, 16, 56), .55), mix(c, (24, 16, 56), .28), tuple(c), mix(c, WIT, .32), mix(c, WIT, .66)]

def glans(x, y):
    """0..4: twee lichtwaaiers over de schijf zoals op een cd, met schaduw rechtsonder"""
    h = math.degrees(math.atan2(-y, x)) % 180
    d = abs(h - 128); d = min(d, 180 - d)
    v = 4 if d < 9 else 3 if d < 24 else 2 if d < 58 else 1
    if x + y > 9 and v > 0: v -= 1
    return v

def icoon(t, versie=None, hm=False):
    versie = versie or VERSIE
    c = kleur.get(t, [104, 160, 144]); s = sym.get(t)
    tr, zr = ramp(c), ramp(GOUD if hm else ZILVER)
    beeld = {}
    cx = cy = 11.5
    straal = 11.4
    label = {'a': 6.6, 'b': 5.4, 'c': 6.6}[versie]
    for y in range(24):
        for x in range(24):
            dx, dy = x - cx, y - cy; r = math.hypot(dx, dy)
            if r > straal: continue
            if r > straal - 1.05: k = mix(tr[0], DONKER, .55); beeld[x, y] = k; continue
            g = glans(dx, dy)
            if versie == 'a':       # zilveren schijf, gekleurd label
                k = zr[g] if r > label + .9 else tr[0] if r > label else tr[2] if dy < 2.5 else tr[1]
            elif versie == 'b':     # hele schijf in de typekleur, donker hart
                k = tr[g] if r > label + .9 else zr[3] if r > label else mix(tr[0], DONKER, .5)
            else:                   # gekleurde schijf met zilveren rand
                k = zr[g] if r > 9.2 else tr[0] if r > 8.4 else tr[g] if r > label else tr[1]
            beeld[x, y] = k
    if s:
        for schaduw in (1, 0):
            for j in range(8):
                for i in range(8):
                    if s[j] & (1 << i):
                        beeld[8 + i + schaduw, 8 + j + schaduw] = mix(tr[0], DONKER, .4) if schaduw else WIT
    return beeld

def png(beeld, pad):
    q = lambda c: tuple(v >> 3 << 3 for v in c)
    pal = [(148, 214, 156)]
    im = Image.new('P', (24, 24), 0)
    for p, c in beeld.items():
        c = q(c)
        if c not in pal: pal.append(c)
        im.putpixel(p, pal.index(c))
    assert len(pal) <= 16, len(pal)
    pal += [(0, 0, 0)] * (16 - len(pal))
    im.putpalette([v for c in pal for v in c])
    im.save(pad, bits=4)

def vel(pad):
    types = [t for t in sym if t != 'STELLAR']
    v = Image.new('RGB', (len(types) * 28 + 4, 28 * 6 + 4), (24, 27, 43))
    for rij, (versie, hm) in enumerate([(a, h) for a in 'abc' for h in (0, 1)]):
        for k, t in enumerate(types):
            for (x, y), c in icoon(t, versie, hm).items():
                v.putpixel((4 + k * 28 + x, 4 + rij * 28 + y), c)
    v.resize((v.width * 3, v.height * 3), 0).save(pad)

if __name__ == '__main__':
    if len(sys.argv) > 1: vel(sys.argv[1]); sys.exit()
    uit = ['// Gemaakt door tools/grounded/tm_iconen.py\n']
    for soort in ('tm', 'hm'):
        m = f'graphics/items/icons/fu_{soort}'; os.makedirs(f'{R}/{m}', exist_ok=True)
        for t in sym:
            png(icoon(t, hm=soort == 'hm'), f'{R}/{m}/{t.lower()}.png')
            uit.append(f'static const u32 sFu{soort.upper()}Icon_{t}[] = INCGFX_U32("{m}/{t.lower()}.png", ".4bpp.smol");\n')
            uit.append(f'static const u16 sFu{soort.upper()}Pal_{t}[] = INCGFX_U16("{m}/{t.lower()}.png", ".gbapal");\n')
        for wat, ctype in (('Icon', 'u32'), ('Pal', 'u16')):
            uit.append(f'static const {ctype} *const sFu{soort.upper()}{wat}s[NUMBER_OF_MON_TYPES] =\n{{\n' +
                       ''.join(f'    [TYPE_{t}] = sFu{soort.upper()}{wat}_{t},\n' for t in sym) + '};\n')
    open(R + '/src/data/graphics/fu_tm_icons.h', 'w').write(''.join(uit))
