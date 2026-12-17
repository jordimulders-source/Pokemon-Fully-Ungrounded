"""Stap 4 van ICOON_WERKWIJZE: draait half_icoon.py in de 4 rasterfasen (oy, ox = 0/1) en kiest de fase waarin elk
gezichtsonderdeel uit de GEZICHT-tabel (config "ogen") zijn opbouw houdt. Niets tekenen: alleen kiezen.

python3 docs/concept/sprites/icoon_pijplijn/maak_varianten.py <config.json>      (vanuit de repo-root)

Per vak in "ogen" ([x0,y0,x1,y1,modus] in frontcoördinaten):
  donker/licht/meest  -> OK als er minstens 1 icoonpixel uit het vak komt (donker: index 14 of 15);
  glans/pupil         -> OK als er minstens 2 icoonpixels met 2 verschillende kleuren uit het vak komen
                         (oog + glans, of oogwit + pupil); anders "glans/pupil weg" (mag: dan blijft het oog één kleur).
  altijd              -> minstens één pixel van het vak ligt los van de buitenomtrek (anders niet leesbaar).
Keuze: eerst de fase waarin alle vakken OK zijn, dan de fase waarin het kleinste oog het grootst is (beide ogen leesbaar;
ogen = alle vakken behalve het laatste als er 3 of meer zijn: zet de mond dus als laatste), dan de fase uit de config.
Uitvoer: <uit>/f<oy><ox>/ (alle fasen), <uit>/icon.png + icon_anim.gif (gekozen fase), <uit>/KEUZE.txt,
<uit>/varianten_8x.png (front | 4 fasen, gekozen fase met kader)."""
import os, sys, json, shutil, subprocess
from PIL import Image, ImageDraw
H_ = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = cfg['uit'].rstrip('/'); os.makedirs(R + U, exist_ok=True)
vakken = cfg.get('ogen', [])
res = []
for oy in (0, 1):
    for ox in (0, 1):
        c = dict(cfg, oy=oy, ox=ox, uit=f'{U}/f{oy}{ox}')
        p = R + c['uit'] + '.json'; json.dump(c, open(p, 'w'), ensure_ascii=False, indent=1)
        r = subprocess.run(['python3', H_ + '/half_icoon.py', p], capture_output=True, text=True, cwd=R)
        if r.returncode and 'AssertionError: (' in r.stderr:   # front 64 px breed/hoog: deze fase wordt 33 px, past niet in het icoon -> overslaan
            os.remove(p); print(f'oy{oy} ox{ox}: past niet in 32 px, overgeslagen'); continue
        if r.returncode: sys.exit(r.stderr)
        os.remove(p)
        g = json.load(open(R + c['uit'] + '/gezicht.json'))
        ic = __import__('numpy').array(Image.open(R + c['uit'] + '/icon.png'))[:32]
        def los(x, y):   # oogpixel ligt niet tegen de buitenomtrek (geen 4-buur die rand of leeg is)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                xx, yy = x + dx, y + dy
                if not (0 <= xx < 32 and 0 <= yy < 32) or ic[yy, xx] == 0: return False
                if ic[yy, xx] == 15 and any(not (0 <= xx + a < 32 and 0 <= yy + b < 32) or ic[yy + b, xx + a] == 0 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): return False
            return True
        oord = []
        for k, v in enumerate(vakken):
            px = g.get(str(k), []); kl = {q[2] for q in px}
            ok = len(px) >= 1 if v[4] not in ('glans', 'pupil') else (len(px) >= 2 and len(kl) >= 2)
            if v[4] == 'gf': ok = any(q[2] in (14, 15) for q in px)   # gf: de pupilpixel is er (wit is optioneel, zoals bij Game Freak)
            ok = ok and any(los(q[0], q[1]) for q in px)   # tegen de omtrek geplakt = niet leesbaar (keurder 16 dec)
            if v[4] == 'pupil' and px:   # pupil moet in het wit liggen, niet ernaast (Jordi 16 dec: Hauntflare-oog "lekt")
                from collections import Counter
                wit = Counter(q[2] for q in px).most_common(1)[0][0]; pw = {(q[0], q[1]) for q in px if q[2] == wit}
                ok = ok and any(sum((q[0] + a, q[1] + b) in pw for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 2 for q in px if q[2] != wit)
            if v[4] == 'donker': ok = ok and any(q[2] in (14, 15) for q in px)   # donker vak dat roze/zalm oplevert is weg (keurder ronde 3)
            oord.append((ok, len(px)))
        res.append(((oy, ox), oord, c['uit']))
start = (cfg.get('oy', 0), cfg.get('ox', 0))
ogen_i = list(range(len(vakken) - 1)) if len(vakken) > 2 else list(range(len(vakken)))   # bij 3+ vakken is het laatste de mond
best = max(res, key=lambda t: (all(o for o, _ in t[1]), min([t[1][k][1] for k in ogen_i] or [0]), t[0] == start))
if cfg.get('fase_vast'): best = next(t for t in res if list(t[0]) == list(cfg['fase_vast']))   # keuze van keurder of Jordi, met reden in NOTITIES
for f in ('icon.png', 'icon_anim.gif', 'rapport.txt', 'gezicht.json'):
    shutil.copy(R + best[2] + '/' + f, R + U + '/' + f)
regels = [f"gekozen fase oy{best[0][0]} ox{best[0][1]}" + ('' if all(o for o, _ in best[1]) else '  LET OP: niet elk gezichtsonderdeel is er; zie §3 (model of vak nalopen, niet tekenen)')]
for (f, oord, _) in res:
    regels.append(f"oy{f[0]} ox{f[1]}: " + ', '.join(f"vak{k} {vakken[k][4]} {'OK' if o else 'WEG'} ({n} px)" for k, (o, n) in enumerate(oord)))
open(R + U + '/KEUZE.txt', 'w').write('\n'.join(regels) + '\n'); print('\n'.join(regels))
# vel: front 8x (64 px -> 512) en de 4 fasen op 8x (32 -> 256), achtergrond als in het spel-menu
bg = (110, 190, 160); fr = Image.open(R + cfg['model']).convert('RGBA').crop((0, 0, 64, 64)).resize((256, 256), Image.NEAREST)
W = Image.new('RGB', (256 + 4 * 264, 286), bg); d = ImageDraw.Draw(W); W.paste(fr, (0, 24), fr); d.text((2, 2), 'front (4x)', fill=0)
for n, (f, oord, u) in enumerate(res):
    im = Image.open(R + u + '/icon.png').convert('RGBA').crop((0, 0, 32, 32)).resize((256, 256), Image.NEAREST)
    x = 264 + n * 264; W.paste(im, (x, 24), im)
    d.text((x + 2, 2), f"oy{f[0]} ox{f[1]} " + ('alles OK' if all(o for o, _ in oord) else 'gezicht mist iets'), fill=0)
    if f == best[0]: d.rectangle([x - 2, 22, x + 257, 281], outline=(200, 0, 0), width=3)
W.save(R + U + '/varianten_8x.png')
