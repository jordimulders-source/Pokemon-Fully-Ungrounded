# Frame 2 per script, batch E (18 dec): de 8 soorten die na batch A–D af kwamen.
# Zelfde regels als batch B–D: alleen bestaande pixels verschuiven/rekken/buigen/draaien (../batch_b/f2b.py),
# engine-animaties uit ../f2lib.py, frame 1 = front exact. Draaien vanuit deze map: python3 batch_e.py [soort ...]
import sys, os, numpy as np
from PIL import Image, ImageDraw
HIER = os.path.dirname(os.path.abspath(__file__)); os.chdir(HIER)
sys.path.insert(0, HIER); sys.path.insert(0, os.path.join(HIER, '..')); sys.path.insert(0, os.path.join(HIER, '..', 'batch_b'))
from f2lib import save_anim_front, render_gif
from f2b import *
B = '../../../'

SOORTEN = {
    'tillegs': 'langpootmug/af/tillegs.png',
    'harvestilt': 'hooiwagen/af/harvestilt.png',
    'stellet': 'ster_pseudo/fase1_ster/af/stellet.png',
    'supernyx': 'ster_pseudo/fase2_supernova/af/supernyx.png',
    'singulord': 'ster_pseudo/fase3_zwart_gat/af/singulord.png',
    'pumakay': 'kay_pacha/af/pumakay.png',
    'yakuray': 'uku_pacha/af/yakuray.png',
    'mamallpa': 'pachamama/af/mamallpa.png',
    # 18 dec, Jordi: "Picapau kan je laten springen, gnomini en gnomad op en neer laten waggelen. Terroraxe lijn ook een soort sprong"
    'picapau': 'picapau/af/picapau.png',
    'gnomini': 'gnomini/af/gnomini.png',
    'gnomad': 'gnomad/af/gnomad.png',
    'pecklith': 'terreurvogel/fase1/af/pecklith.png',
    'terroraxe': 'terreurvogel/fase2/af/terroraxe.png',
    # 18 dec, Jordi: "Poliwag kan je zelf doen, op en neer laten bewegen"
    'poliwag_regional': 'poliwag_regional/af/poliwag_regional.png',
}

def laad(p):
    im = Image.open(B+p); a = np.array(im)
    if a.shape == (128, 64): a = a[:64]
    assert a.shape == (64, 64) and im.mode == 'P' and a.max() < 16
    return a, im.getpalette()

def grootste(a, ruw):
    cs = sorted(comps(a, (a > 0) & ruw), key=lambda m: -m.sum()); return cs[0]

def tillegs(a):
    # voorvleugel slaat omhoog om de vleugelwortel (achtervleugel draaien kost zijn binnenlijn)
    R = (a > 0) & (XX >= 30) & (YY <= 30) & ~((XX <= 36) & (YY >= 27))
    o = rotsprite(a, R, 9, 31, 28)
    o[(a > 0) & ~R & (o == 0)] = a[(a > 0) & ~R & (o == 0)]
    return gaten_dicht(o, a, R), 'ANIM_V_SLIDE'

def harvestilt(a):
    # lijf zakt 2 px door de knieën: twee rijen van de bovenpoten vallen weg
    return knijp(a, KNIJP_H, 2), 'ANIM_V_SQUISH_AND_BOUNCE'
KNIJP_H = 42

def stellet(a):
    # vliesvleugel slaat omhoog om de aanhechting
    V = (a > 0) & (XX >= 39) & (YY <= 37)
    o = rotsprite(a, V, 12, 40, 36)
    o[(a > 0) & ~V & (o == 0)] = a[(a > 0) & ~V & (o == 0)]
    return gaten_dicht(o, a, V), 'ANIM_V_SLIDE'

def supernyx(a):
    # vleugels slaan omhoog, losse vonken 1 px naar buiten (de nova zet uit)
    cs = comps(a); romp = max(cs, key=lambda m: m.sum())
    vonk = [m for m in cs if m is not romp]
    L = romp & (XX <= 22) & (YY <= 38); R = romp & (XX >= 41) & (YY <= 39)
    o = a.copy(); 
    for m in vonk: o[m] = 0
    o = rotsprite(o, L, -8, 22, 34)
    o = rotsprite(o, R, 8, 41, 35)
    o[romp & ~(L | R) & (o == 0)] = a[romp & ~(L | R) & (o == 0)]
    o = gaten_dicht(o, a, L | R)
    for m in vonk:
        ys, xs = np.where(m); mx, my = xs.mean()-31, ys.mean()-40; Lh = np.hypot(mx, my) or 1
        dx, dy = int(round(1.4*mx/Lh)), int(round(1.4*my/Lh))
        ok = (ys+dy >= 0) & (ys+dy < 64) & (xs+dx >= 0) & (xs+dx < 64)
        o[ys[ok]+dy, xs[ok]+dx] = a[ys[ok], xs[ok]]
    return o, 'ANIM_V_SLIDE'

def singulord(a):
    # scherven 1 px naar buiten weg van het zwarte gat (pulseert)
    cs = comps(a); romp = max(cs, key=lambda m: m.sum())
    delen = [m for m in cs if m is not romp]
    return radiaal(a, delen, 30, 38, n=1), 'ANIM_V_SHAKE'

def pumakay(a):
    # bladlintstaarten zwiepen: boven de staartwortel buigen ze steeds verder naar rechts
    S = (a > 0) & (XX >= 37) & (YY <= 21)   # boven de mantel; onder rij 22 is de verschuiving toch 0
    o = rijschuif(a, S, lambda y: int(round(2.0*max(0, 24-y)/24)))
    return gaten_dicht(o, a, S), 'ANIM_V_SLIDE'

def yakuray(a):
    # beide koppen komen 1 px omhoog, de geestenstaart wappert
    rk = (XX >= 30) & (XX <= 52) & (YY <= 20)
    lk = (XX <= 22) & (YY <= 30)
    o = rek(a, 21, 1, rk)
    o = rek(o, 29, 1, lk)
    G = (XX >= 46) & (YY >= 17) & np.isin(a, [8, 9, 10])   # geestkleuren
    o2 = rijschuif(o, G & (o > 0), lambda y: int(round(1.5*np.sin((y-17)/7.0))))
    return o2, 'ANIM_V_SLIDE'

def mamallpa(a):
    # de berg rijst op: alles boven de rokbanden 2 px omhoog (rijen verdubbeld), daarna rommelen
    return rek(a, 48, 2), 'ANIM_V_SHAKE'

def til(a, m, dy):
    # deel dy px verplaatsen en bovenop de rest leggen; wat het deel achterlaat wordt leeg
    o = a.copy(); o[m] = 0
    ys, xs = np.where(m); o[ys+dy, xs] = a[ys, xs]
    return o

def picapau(a):
    # afzet: lijf strekt 2 px omhoog (rijen boven de voeten dubbel), voeten blijven staan
    o = rek(a, 54, 2, XX < 37)
    st = (a > 0) & (XX >= 37)          # vleugelpunt + staart als één stuk mee, anders knikt de staart
    o[XX >= 37] = 0; ys, xs = np.where(st); o[ys-2, xs] = a[ys, xs]
    return o, 'ANIM_V_JUMPS_SMALL'

def pecklith(a):
    return rek(a, 55, 2), 'ANIM_V_JUMPS_SMALL'

def terroraxe(a):
    # in de lucht: beide poten 2 px opgetrokken
    return til(a, (a > 0) & (YY >= 50), -2), 'ANIM_V_JUMPS_BIG'

def gnomini(a):
    # waggel: rechtervoet 2 px van de grond
    return til(a, (a > 0) & (XX >= 37) & (YY >= 54), -2), 'ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL'

def gnomad(a):
    return til(a, (a > 0) & (XX >= 35) & (YY >= 55), -2), 'ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL'

def poliwag_regional(a):
    # lijf zakt 2 px in (twee rijen midden in het lijf vallen weg), engine veert op en neer
    return knijp(a, 40, 2), 'ANIM_V_SQUISH_AND_BOUNCE'

FUN = dict(poliwag_regional=poliwag_regional, picapau=picapau, pecklith=pecklith, terroraxe=terroraxe, gnomini=gnomini, gnomad=gnomad, tillegs=tillegs, harvestilt=harvestilt, stellet=stellet, supernyx=supernyx, singulord=singulord,
           pumakay=pumakay, yakuray=yakuray, mamallpa=mamallpa)

def stofjes_weg(f2, a):
    if any(m.sum() <= 2 for m in comps(a)): return f2
    o = f2.copy()
    for m in comps(f2):
        if m.sum() <= 2: o[m] = 0
    return o

def vel(rij, pad='batch_e_vel.png', Z=4, K=3):
    W = 64*Z; n = len(rij); R = (n+K-1)//K
    sh = Image.new('RGB', (8+K*(2*W+28), R*(W+40)+4), 'white'); d = ImageDraw.Draw(sh)
    for i, (s, anim) in enumerate(rij):
        x0, y0 = 8+(i % K)*(2*W+28), 4+(i//K)*(W+40)
        im = Image.open(f'{s}_anim_front.png').convert('RGBA')
        for j in range(2):
            bg = Image.new('RGBA', (64, 64), (255, 255, 255, 255)); bg.alpha_composite(im.crop((0, 64*j, 64, 64*j+64)))
            sh.paste(bg.convert('RGB').resize((W, W), Image.NEAREST), (x0+j*(W+4), y0))
            d.rectangle([x0+j*(W+4), y0, x0+j*(W+4)+W-1, y0+W-1], outline=(210, 210, 210))
        d.text((x0, y0+W+4), f'{s}: frame 1 | frame 2', fill=(0, 0, 0))
        d.text((x0, y0+W+18), anim, fill=(0, 0, 0))
    sh.save(pad)

if __name__ == '__main__':
    kies = sys.argv[1:] or list(SOORTEN)
    regels = []
    for s in kies:
        a, pal = laad(SOORTEN[s])
        f2, anim = FUN[s](a)
        f2 = stofjes_weg(f2, a)
        assert f2.shape == (64, 64) and f2.max() < 16
        save_anim_front(a, f2, pal, f'{s}_anim_front.png')
        chk = np.array(Image.open(f'{s}_anim_front.png'))
        assert chk.shape == (128, 64) and (chk[:64] == a).all() and (chk[64:] == f2).all(), s
        render_gif(a, f2, pal, anim, f'{s}_anim.gif')
        regels.append((s, anim))
        print(s, anim, 'pixels anders:', int((f2 != a).sum()))
    if not sys.argv[1:]:
        open('animids.txt', 'w').write(''.join(f'{s} {an}\n' for s, an in regels))
        vel(regels)
    else:
        vel(regels, '/tmp/claude-0/s/975285335072/scratchpad/proef_vel.png')
