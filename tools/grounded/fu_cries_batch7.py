#!/usr/bin/env python3
"""Cries batch 7 (19 dec): Flytron, Buzzquito, Impyre, Blasphlamous, Sputnot, Orbiwatch, Cosmodome.

De soorten na Rowmate in NAMEN.md (Gnome-lijn heeft al cries). Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md):
het geluid van de inspiratie overdreven, per soort een eigen klankbron en een eigen ritme, altijd een doorlopende
'stem' met een toonlijn, evoluties volgen het motief van de voorganger (groter, lager), vroege soorten kort en klein.
Cosmodome krijgt de langste cry van de game (Jordi, 19 dec); langste tot nu: Cryomet 4,44 s, stock: Cetitan 4,01 s.
Gebruik: python3 tools/grounded/fu_cries_batch7.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel
from fu_cries_batch3 import bl_saw, bl_sq, GRENS
from fu_cries_regionaal import vervorm, ruimtegalm

rng = np.random.default_rng(107)

def leeg(L):
    return np.zeros(int(L * SR))

def trap(f, stap=0.025):
    """Robot: de toonlijn springt in kleine treetjes (sample-and-hold) in plaats van te glijden."""
    k = max(1, int(stap * SR))
    return np.repeat(f[::k], k)[:len(f)]

def puls(ph, f, kmax=40):
    """Bandbegrensde smalle pulsgolf (alle boventonen even sterk) = zoemend, 'bzz'."""
    x = np.zeros_like(ph)
    for k in range(1, kmax + 1):
        m = (k * f) < GRENS
        if not m.any():
            break
        x += np.where(m, np.cos(k * ph), 0.0)
    return x

# ---------- Bug/Electric -> Poison/Electric: robotvlieg en robotmug ----------
def vliegzoem(L, pts, nasaal=1500):
    """Vlieg: het zoemen van de vleugels als stem (smalle pulsgolf), toon in robottreetjes; dichterbij = hoger en luider."""
    n = int(L * SR)
    f = trap(curve(pts, n))
    x = puls(phase(f), f)
    x = reso_stabiel(x, np.full(n, float(nasaal)), q=2.5) + 0.4 * reso_stabiel(x, f * 3, q=2) + 0.1 * x
    luid = (f - f.min()) / (f.max() - f.min() + 1e-9)
    return norm(lowpass(np.tanh(1.3 * norm(x)), 4500)) * (0.55 + 0.45 * luid)

def zap(L=0.07, f0=2600, f1=700):
    """Electric: kort 'tsik' van een vonk: blokgolf die omlaag schiet + knal van ruis."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (1, f1)], n)
    x = bl_sq(phase(f), f) + 0.8 * burst(L, 1500, 5000, L / 5)
    return norm(lowpass(x, 5000)) * np.exp(-t / (L / 2.5))

def flytron():
    # één doorlopend zoemen dat twee rondjes om je hoofd vliegt (omhoog-omlaag, omhoog-omlaag), stopt met een vonkje
    L = 0.85; out = leeg(L)
    z = vliegzoem(0.72, [(0, 190), (0.22, 300), (0.45, 205), (0.75, 330), (1, 260)])
    z *= env([(0, 0), (0.06, 1), (1, 1)], len(z))
    place(out, z, 0.0)
    place(out, 0.8 * zap(), 0.71)
    return eind(out, echo_d=0.05, g=0.15)

def muggewhine(L, pts, vib=9.0):
    """Mug: dunne hoge 'nyeeee' (sinus met sterke 2e/3e boventoon, vleugeltrilling), toon in robottreetjes."""
    n = int(L * SR); t = np.arange(n) / SR
    f = trap(curve(pts, n), 0.03) * (1 + 0.012 * np.sin(2 * np.pi * vib * t))
    ph = phase(f)
    x = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.45 * np.sin(3 * ph) + 0.2 * np.sin(4 * ph)
    return norm(lowpass(np.tanh(1.6 * norm(x)), 4500))

def hoogspanning(L, f=100):
    """Electric: brommende hoogspanning eronder (lage blokgolf met zoemrand)."""
    n = int(L * SR)
    x = bl_sq(phase(np.full(n, float(f))), np.full(n, float(f)))
    return norm(reso_stabiel(x, np.full(n, 700.0), q=2) + 0.3 * x)

def gifblup(f=220, L=0.06):
    """Poison: klein gifbelletje (sinus die snel omhoog schiet)."""
    n = int(L * SR); t = np.arange(n) / SR
    return np.sin(phase(curve([(0, f), (1, f * 2.4)], n))) * np.exp(-t / (L / 3))

def buzzquito():
    # Flytrons motief (twee rondjes) als muggengezeur dat steeds dichterbij komt (aanzwellen), hoogspanning bromt mee;
    # dan stilte en de steek: een felle vonk omlaag, en een paar gifbelletjes
    L = 1.45; out = leeg(L)
    w = muggewhine(1.0, [(0, 470), (0.22, 640), (0.45, 500), (0.75, 700), (1, 610)])
    w *= env([(0, 0), (0.1, 0.35), (0.55, 0.6), (0.9, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    h = hoogspanning(1.0) * env([(0, 0), (0.3, 0.2), (0.9, 0.35), (1, 0)], int(1.0 * SR))
    place(out, h, 0.0)
    place(out, 1.0 * zap(0.12, 3200, 350), 1.07)
    for i, t0 in enumerate((1.22, 1.29, 1.34)):
        place(out, (0.45 - 0.1 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.06, g=0.18)

# ---------- Fire/Dark: duiveltje (sater) -> bokkenduivel ----------
def mekker(L, pts, trem=11.0, diep=0.06, nasaal=1100, ruw=0.3):
    """Geit/sater: mekkerende stem (bandbegrensde zaag door één neusresonantie), toon- en volumetrilling = 'mèèh'."""
    n = int(L * SR); t = np.arange(n) / SR
    tp = [(0, trem), (1, trem)] if np.isscalar(trem) else trem
    tr = np.sin(phase(curve(tp, n)))
    f = curve(pts, n) * (1 + diep * tr)
    ph = phase(f)
    x = bl_saw(ph, f) + ruw * bl_sq(ph / 2, f / 2)
    x = reso_stabiel(x, np.full(n, float(nasaal)), q=2.5) + 0.5 * reso_stabiel(x, f * 2, q=2) + 0.15 * x
    x = norm(lowpass(np.tanh(1.5 * norm(x)), 4500)) * (0.7 + 0.3 * tr)
    return x * env([(0, 0), (0.07, 1), (0.75, 0.85), (1, 0)], n)

def fwip(L=0.16, f0=700, f1=3200):
    """Fire: vlammetje flakkert op (ruis door een filter dat snel omhoog gaat)."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, f0), (1, f1)], n), q=2)
    return norm(x) * env([(0, 0), (0.2, 1), (1, 0)], n)

def knisper(L, dichtheid, lo=1800, hi=4500):
    """Fire: losse knetterende vonkjes."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * burst(0.012, lo, hi, 0.002), rng.uniform(0, L - 0.02))
    return norm(out)

def impyre():
    # ondeugend duiveltje: kort vragend "mè?" omhoog, dan een giechelende mekker-cascade die versnelt en omlaag
    # huppelt ("hè-hè-hè-hè"), en een vlammetje dat oplaait met wat knetter
    L = 1.05; out = leeg(L)
    place(out, 0.8 * mekker(0.13, [(0, 560), (1, 760)], trem=14, diep=0.04), 0.0)
    t0 = 0.22
    for i, (d, f) in enumerate(((0.11, 800), (0.095, 740), (0.08, 680), (0.075, 610), (0.12, 560))):
        place(out, (1.0 - 0.06 * i) * mekker(d, [(0, f * 1.06), (1, f * 0.94)], trem=16, diep=0.05), t0)
        t0 += d + 0.025 - 0.004 * i
    place(out, 0.55 * fwip(), 0.82)
    place(out, 0.25 * knisper(0.2, 40), 0.84)
    return eind(out, echo_d=0.05, g=0.18)

def vuurgebrul(L, pts=((0, 0), (0.15, 1), (0.8, 0.8), (1, 0))):
    """Fire: laag brullende vlam (ruis door een laag, traag wiebelend filter)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 380 + 120 * np.sin(2 * np.pi * 3.3 * t) + 60 * np.sin(2 * np.pi * 7.1 * t)
    x = reso_stabiel(rng.normal(0, 1, n), f, q=1.2) + 0.5 * lowpass(rng.normal(0, 1, n), 250)
    return norm(x) * env(list(pts), n)

def fwoom(L=0.4):
    """Vuur in de handpalm laait op: lage ruis-zwiep omhoog die openbloeit."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 180), (0.7, 1400), (1, 900)], n), q=1.5)
    return norm(x) * env([(0, 0), (0.6, 1), (1, 0.3)], n)

def blasphlamous():
    # Impyre groot en ernstig: het vuur laait op in zijn hand, dan één korte zware "MÈ" omhoog (Impyre's vraagje)
    # en een lange, diepe duivelse mekker die omlaag zakt; de giechel van Impyre is een trage, dreigende trilling
    # geworden (7 -> 4 per seconde); vlam brult eronder, knetter na
    L = 2.6; out = leeg(L)
    place(out, 0.5 * fwoom(), 0.0)
    place(out, 0.85 * vervorm(mekker(0.2, [(0, 120), (1, 165)], trem=9, diep=0.04, nasaal=700, ruw=0.6), 2.5), 0.3)
    m = mekker(1.75, [(0, 160), (0.25, 150), (0.7, 115), (1, 92)], trem=[(0, 7), (1, 4)], diep=0.07, nasaal=650, ruw=0.7)
    place(out, 1.0 * vervorm(m, 3.0), 0.56)
    place(out, 0.14 * vuurgebrul(2.2), 0.25)
    place(out, 0.2 * knisper(0.5, 30), 2.05)
    return eind(out, echo_d=0.12, g=0.25)

# ---------- Steel/Cosmic: Spoetnik -> satelliet -> ruimtestation ----------
def piep(L, f0, f1=None, buig=0.06):
    """Het Spoetnik-signaal als stem: radiotoon (sinus + wat blokgolf) die bij de aanzet even omhoog buigt ('bie-oep')."""
    n = int(L * SR); t = np.arange(n) / SR
    f1 = f0 if f1 is None else f1
    f = curve([(0, f0 * (1 - buig)), (0.15, f0), (1, f1)], n)
    ph = phase(f)
    x = np.sin(ph) + 0.25 * bl_sq(ph, f)
    return norm(lowpass(x, 3500)) * env([(0, 0), (0.05, 1), (0.85, 0.9), (1, 0)], n)

def ruis_radio(L, luid=1.0):
    """Kortegolf: zacht geruis met losse knispers."""
    n = int(L * SR)
    x = 0.3 * hp(lowpass(rng.normal(0, 1, n), 3000), 600)
    for _ in range(int(L * 25)):
        place(x, rng.uniform(0.3, 1) * burst(0.008, 1500, 4000, 0.0015), rng.uniform(0, L - 0.01))
    return norm(x) * luid

def sputnot():
    # het echte Spoetnik-signaal als stem: vier piepjes om en om hoog-laag, alles zakt een beetje (hij vliegt over),
    # het laatste langer en vragend omhoog ("bie-oop?"); kortegolfgeruis zacht eronder
    L = 0.95; out = leeg(L)
    t0 = 0.0
    for i, f in enumerate((1400, 1050, 1370, 1020)):
        d = 0.1
        place(out, piep(d, f * (1 - 0.02 * i)), t0); t0 += d + 0.06
    place(out, 1.0 * piep(0.24, 1300, 1650, buig=0.1), t0)
    place(out, 0.12 * ruis_radio(L), 0.0)
    return eind(out, echo_d=0.07, g=0.2)

def servo(L, pts):
    """Het telescoopoog stelt scherp: zoemende servomotor (lage blokgolf door een filter) die omhoog draait."""
    n = int(L * SR)
    f = curve(pts, n)
    x = bl_sq(phase(f), f)
    x = reso_stabiel(x, f * 9, q=3) + 0.3 * x
    return norm(lowpass(x, 4000)) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], n)

def satpiep(L, f0, f1=None, buig=0.06):
    """Sputnots piep, voller: octaaf eronder en een glanzende FM-rand."""
    n = int(L * SR)
    f1 = f0 if f1 is None else f1
    f = curve([(0, f0 * (1 - buig)), (0.12, f0), (1, f1)], n)
    ph = phase(f)
    x = np.sin(ph + 0.6 * np.sin(2 * ph)) + 0.6 * np.sin(ph / 2) + 0.2 * bl_sq(ph, f)
    return norm(lowpass(x, 3500)) * env([(0, 0), (0.05, 1), (0.85, 0.9), (1, 0)], n)

def orbiwatch():
    # het oog zoomt in (servo, twee rukjes), dan Sputnots piepjes lager en voller (drie, om en om), en het
    # vragende eind is een lange scan-piep geworden die omhoog en weer omlaag zwaait; galm van de ruimte
    L = 1.75; out = leeg(L)
    place(out, 0.45 * servo(0.13, [(0, 85), (1, 120)]), 0.0)
    place(out, 0.5 * servo(0.17, [(0, 110), (1, 160)]), 0.17)
    t0 = 0.4
    for f in (980, 740, 950):
        place(out, satpiep(0.13, f), t0); t0 += 0.19
    place(out, 1.0 * satscan(0.62), t0)
    place(out, 0.1 * ruis_radio(L), 0.0)
    y = ruimtegalm(norm(out), d=0.11, g=0.3, k=3)
    return eind(y, echo_d=0.05, g=0.1)

def satscan(L):
    n = int(L * SR)
    f = curve([(0, 700), (0.4, 1250), (0.75, 1000), (1, 880)], n)
    ph = phase(f)
    x = np.sin(ph + 0.6 * np.sin(2 * ph)) + 0.6 * np.sin(ph / 2) + 0.2 * bl_sq(ph, f)
    return norm(lowpass(x, 3500)) * env([(0, 0), (0.05, 1), (0.8, 0.85), (1, 0)], n)

def klonk(L=0.9):
    """Koppelen: zware metalen klonk (lage dreun + inharmonische metaaltonen die lang naklinken)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = 1.2 * np.sin(2 * np.pi * curve([(0, 90), (1, 50)], n).cumsum() / SR) * np.exp(-t / 0.15)
    for r, a, d in ((1, 1, 0.5), (1.83, 0.7, 0.35), (2.95, 0.45, 0.2), (4.21, 0.3, 0.1)):
        x += a * 0.6 * np.sin(2 * np.pi * 180 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    return norm(x + 0.5 * burst(L, 300, 3000, 0.01))

def rotatie(L):
    """De ring draait: lage brom die traag aanzwelt en wegebt (1,2 per seconde) en een zachte hoge zoem van de modules."""
    n = int(L * SR); t = np.arange(n) / SR
    f = np.full(n, 55.0)
    x = bl_sq(phase(f), f) + 0.6 * np.sin(phase(f * 2))
    x = reso_stabiel(x, np.full(n, 330.0), q=1.5) + 0.2 * x
    x = norm(x) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.2 * t))
    return x + 0.15 * norm(np.sin(phase(np.full(n, 880.0))) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.6 * t)))

def akkoordpiep(L, f0, stemmen, f1=None, buig=0.05):
    """Meerdere satellieten piepen samen (grondtoon, kwint, octaaf, licht ontstemd)."""
    x = 0
    for r, a in ((1, 1.0), (1.5, 0.6), (2, 0.45), (0.5, 0.7))[:stemmen]:
        d = 1 + rng.uniform(-0.004, 0.004)
        x = x + a * satpiep(L, f0 * r * d, None if f1 is None else f1 * r * d, buig)
    return norm(x)

def cosmodome():
    # de langste cry van de game: het station koppelt aan (zware klonk), de ring gaat draaien; daarna Orbiwatchs piepjes
    # als akkoorden waarin steeds meer modules meedoen (1, 2, 3 stemmen), en de scan als één enorme, lange
    # akkoordpiep die omhoog zwaait en langzaam omlaag zakt, met de galm van de ruimte
    L = 5.0; out = leeg(L)
    place(out, 1.0 * klonk(), 0.0)
    place(out, 0.35 * rotatie(4.6) * env([(0, 0), (0.12, 1), (0.85, 1), (1, 0)], int(4.6 * SR)), 0.3)
    t0 = 1.0
    for i, f in enumerate((440, 330, 430)):
        place(out, 0.85 * akkoordpiep(0.3, f, i + 2), t0); t0 += 0.45
    n = int(2.4 * SR)
    lang = 0
    for r, a in ((1, 1.0), (1.5, 0.6), (2, 0.45), (0.5, 0.7)):
        f = curve([(0, 300), (0.3, 520), (0.6, 430), (1, 280)], n) * r * (1 + rng.uniform(-0.004, 0.004))
        ph = phase(f)
        lang = lang + a * (np.sin(ph + 0.6 * np.sin(2 * ph)) + 0.2 * bl_sq(ph, f))
    lang = norm(lowpass(lang, 3500)) * env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    place(out, 1.0 * lang, t0 + 0.05)
    place(out, 0.08 * ruis_radio(L), 0.0)
    y = ruimtegalm(norm(out), d=0.14, g=0.35, k=4)
    return eind(y, echo_d=0.05, g=0.1)

SOORTEN = [('flytron', flytron), ('buzzquito', buzzquito), ('impyre', impyre), ('blasphlamous', blasphlamous),
           ('sputnot', sputnot), ('orbiwatch', orbiwatch), ('cosmodome', cosmodome)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch7/r1')
