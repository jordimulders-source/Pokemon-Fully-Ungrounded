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
from fu_cries_batch6 import bijsnijden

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


# ---------- ronde 2 ----------
def flytron2():
    # r1, maar niet afgekapt: het zoemen loopt door na het vonkje en vliegt zoemend weg (zakt en dooft uit)
    L = 1.35; out = leeg(L)
    z = vliegzoem(1.25, [(0, 190), (0.17, 300), (0.34, 205), (0.55, 330), (0.75, 250), (1, 200)])
    z *= env([(0, 0), (0.05, 1), (0.6, 1), (1, 0)], len(z))
    place(out, z, 0.0)
    place(out, 0.75 * zap(), 0.68)
    return eind(out, echo_d=0.05, g=0.15)

def muggezoem(L, pts):
    """Echte mug: hoog, dun, zeurend 'nnnjiiiieee' vol scherpe boventonen; twee vleugelparen net niet gelijk
    (zwevend), kleine nerveuze toonschokjes, door een scherpe neusresonantie (irritant, niet lief)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.006 * norm(lowpass(rng.normal(0, 1, n), 30)))
    x = 0
    for d in (1.0, 1.012):
        ph = phase(f * d)
        x = x + puls(ph, f * d)
    x = reso_stabiel(x, np.full(n, 2600.0), q=3) + 0.7 * reso_stabiel(x, f * 3, q=3) + 0.15 * x
    return norm(lowpass(np.tanh(2.2 * norm(x)), 5000))

def buzzquito2():
    # het gevreesde gezoem bij je oor: zeurt aan vanuit de verte, komt steeds dichterbij (luider, iets hoger,
    # doppler), cirkelt één keer langs; hoogspanning bromt eronder; dan de steek en de gifbelletjes
    L = 1.55; out = leeg(L)
    w = muggezoem(1.1, [(0, 560), (0.35, 600), (0.6, 690), (0.72, 640), (0.9, 720), (1, 700)])
    w *= env([(0, 0), (0.15, 0.3), (0.55, 0.55), (0.92, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    h = hoogspanning(1.1, 120) * env([(0, 0), (0.3, 0.2), (0.92, 0.4), (1, 0)], int(1.1 * SR))
    place(out, h, 0.0)
    place(out, 1.0 * zap(0.12, 3200, 350), 1.12)
    for i, t0 in enumerate((1.27, 1.34, 1.39)):
        place(out, (0.45 - 0.1 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.06, g=0.15)

def duivelstem(L, pts, rasp=38, ring=0.45, drive=2.5, open_=(900, 2000)):
    """Duivel: raspende, nasale stem (zaag met snelle rasp-AM) met een ringmodulatie die hem 'fout' en metalig maakt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    ph = phase(f)
    x = bl_saw(ph, f) + 0.5 * bl_sq(ph * 0.5, f * 0.5)
    x *= 0.6 + 0.4 * np.tanh(3 * np.sin(2 * np.pi * rasp * t))
    x = (1 - ring) * x + ring * x * np.sin(phase(f * 1.41))
    x = reso_stabiel(x, curve([(0, open_[0]), (0.3, open_[1]), (1, open_[0])], n), q=3) + 0.2 * x
    return vervorm(x, drive, 4800) * env([(0, 0), (0.05, 1), (0.8, 0.85), (1, 0)], n)

def vlammen(L, luid_pts, f=(500, 1600)):
    """Fire: brandende vlammen (rommelend gebrul + flakkerend filter) met dicht geknetter: echt vuur."""
    n = int(L * SR); t = np.arange(n) / SR
    fc = f[0] + (f[1] - f[0]) * (0.5 + 0.5 * np.sin(2 * np.pi * 5.3 * t) * np.sin(2 * np.pi * 1.7 * t))
    x = reso_stabiel(rng.normal(0, 1, n), fc, q=1.0) + 0.8 * lowpass(rng.normal(0, 1, n), 300)
    x = norm(x) * (0.7 + 0.3 * norm(lowpass(rng.normal(0, 1, n), 12)))
    x = x + 0.7 * knisper(L, 60)
    return norm(x) * env(luid_pts, n)

def vuurbal(L=0.5):
    """Fire: 'FWOESJ': vuurbal die opvlamt (ruis die snel openbloeit) + lage plof."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 300), (0.25, 2200), (1, 700)], n), q=1.2)
    x = norm(x) * env([(0, 0), (0.15, 1), (1, 0)], n)
    return norm(x + 0.8 * np.sin(2 * np.pi * curve([(0, 120), (1, 50)], n).cumsum() / SR) * np.exp(-t / 0.08))

def rms(x):
    return np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) + 1e-9

def onder(x, ref, verh):
    """Schaal laag x zodat zijn rms verh keer die van de stem ref is (stem voorop, laag eronder hoorbaar)."""
    return x * verh * rms(ref) / rms(x)

def impyre2():
    # vuurduiveltje: een vlammetje springt aan, dan een korte, gemene duivelse snik-lach "khe-khe-khe-KHEE" (raspend,
    # metalig, steeds hoger en brutaler), met vuur dat knettert onder zijn stem, en een vuurbal-'fwoesj' als slot
    L = 1.35; out = leeg(L)
    place(out, 0.6 * fwip(0.14, 500, 2800), 0.0)
    stem = leeg(L)
    t0 = 0.15
    for i, (d, f) in enumerate(((0.07, 420), (0.07, 460), (0.07, 500), (0.22, 560))):
        pts = [(0, f), (1, f * 1.1)] if i < 3 else [(0, f), (0.4, f * 1.35), (1, f * 1.2)]
        place(stem, (0.85 + 0.05 * i) * duivelstem(d, pts, rasp=42, ring=0.25, drive=1.8), t0)
        t0 += d + 0.045
    place(out, stem, 0.0)
    place(out, onder(vlammen(1.1, [(0, 0), (0.15, 1), (0.8, 0.8), (1, 0)]), stem, 0.45), 0.08)
    place(out, 0.8 * vuurbal(0.42), 0.88)
    return eind(out, echo_d=0.05, g=0.15)

def blasphlamous2():
    # gewoon kwaad, geen lach: een vuurbal vlamt op in zijn hand, dan één lange, diepe, duivelse brul (raspend,
    # ringgemoduleerd, onderoctaaf) die even aanzwelt en dreigend omlaag zakt; de vlammen razen luid de hele cry
    # en knetteren na
    L = 3.0; out = leeg(L)
    place(out, 0.9 * vuurbal(0.6), 0.0)
    s1 = duivelstem(1.9, [(0, 105), (0.2, 135), (0.6, 120), (1, 80)], rasp=31, ring=0.3, drive=2.4, open_=(500, 1300))
    place(out, 1.0 * s1, 0.4)
    v = vlammen(2.9, [(0, 0), (0.08, 1), (0.85, 0.85), (1, 0)], f=(350, 1300))
    place(out, onder(v, s1, 0.45), 0.05)
    return eind(out, echo_d=0.12, g=0.22)

def zender(L, f_hoog, f_laag, d, gat, start=0.0, luid=1.0, buig=0.06):
    """Eén Sputnot die zendt: zijn piepjes om en om hoog-laag (zoals sputnot()), eigen toon en tempo."""
    out = leeg(L); t0 = start; i = 0
    while t0 < L - d:
        f = f_hoog if i % 2 == 0 else f_laag
        place(out, luid * piep(d, f * (1 + rng.uniform(-0.01, 0.01)), buig=buig), t0)
        t0 += d + gat; i += 1
    return out

def cosmodome2():
    # sneller en rijker: koppelklonk, de ring draait, en een hele zwerm Sputnots begint te zenden: één voor één
    # vallen ze in, elk met eigen toon en tempo, tot een drukke, rijke wolk van piepjes; dan zenden ze allemaal
    # tegelijk één groot "bie-oop?"-akkoord omhoog met de galm van de ruimte. Langer dan Cetitan (4,01 s).
    L = 4.6; out = leeg(L)
    place(out, 0.9 * klonk(0.8), 0.0)
    place(out, 0.3 * rotatie(4.3) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], int(4.3 * SR)), 0.2)
    zwerm = leeg(L)
    stemmen = [(1400, 1050, 0.07, 0.04), (1180, 880, 0.06, 0.035), (1650, 1240, 0.05, 0.03), (930, 700, 0.08, 0.05),
               (2000, 1500, 0.045, 0.03), (1050, 790, 0.065, 0.04), (1320, 990, 0.055, 0.03), (780, 590, 0.09, 0.05),
               (1760, 1320, 0.05, 0.035), (1240, 930, 0.06, 0.03)]
    eindzwerm = 3.0
    for k, (fh, fl, d, gat) in enumerate(stemmen):
        st = 0.55 + 0.17 * k
        z = zender(eindzwerm, fh, fl, d, gat, start=st, luid=0.8 + 0.2 * rng.uniform())
        place(zwerm, z, 0.0)
    zwerm = norm(zwerm) * curve([(0, 0.6), (0.55 / L, 0.6), (2.4 / L, 1.0), (1, 1.0)], len(zwerm))
    place(out, 0.75 * zwerm, 0.0)
    n = int(1.4 * SR); slot = 0
    for r in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
        f = curve([(0, 560 * r * 0.94), (0.12, 560 * r), (0.6, 720 * r), (1, 680 * r)], n) * (1 + rng.uniform(-0.004, 0.004))
        ph = phase(f)
        slot = slot + np.sin(ph + 0.5 * np.sin(2 * ph)) + 0.25 * bl_sq(ph, f)
    slot = norm(lowpass(slot, 3800)) * env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    place(out, 1.0 * slot, eindzwerm)
    place(out, 0.06 * ruis_radio(L), 0.0)
    y = ruimtegalm(norm(out), d=0.13, g=0.32, k=4)
    return eind(y, echo_d=0.05, g=0.1)


# ---------- ronde 3 ----------
def crush(x, hold=3):
    """Robot: sample-and-hold (digitaal, korrelig), daarna lowpass tegen terugvouwen (lessen: hold <= 4)."""
    y = np.repeat(x[::hold], hold)[:len(x)]
    return lowpass(y, 3600)

def robotmug(L, pts):
    """Robotmug: het muggengezeur van r2, maar als machine: toon springt in harde treetjes, metalige ringmodulatie
    (elektromotor), 100-Hz-netbrom die het zoemen hakt, digitaal korrelig."""
    n = int(L * SR); t = np.arange(n) / SR
    f = trap(curve(pts, n), 0.045) * (1 + 0.004 * norm(lowpass(rng.normal(0, 1, n), 30)))
    x = 0
    for d in (1.0, 1.012):
        x = x + puls(phase(f * d), f * d)
    x = reso_stabiel(x, np.full(n, 2600.0), q=3) + 0.7 * reso_stabiel(x, f * 3, q=3) + 0.15 * x
    x = norm(x)
    x = 0.6 * x + 0.4 * x * np.sin(2 * np.pi * 173 * t)            # motor/metaal
    x *= 0.65 + 0.35 * np.sign(np.sin(2 * np.pi * 100 * t))         # netbrom hakt het zoemen
    return norm(crush(np.tanh(2.0 * norm(x)), 3))

def buzzquito3():
    L = 1.6; out = leeg(L)
    w = robotmug(1.12, [(0, 560), (0.35, 600), (0.6, 690), (0.72, 640), (0.9, 720), (1, 700)])
    w *= env([(0, 0), (0.15, 0.3), (0.55, 0.55), (0.92, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    h = hoogspanning(1.12, 100) * env([(0, 0), (0.3, 0.25), (0.92, 0.45), (1, 0)], int(1.12 * SR))
    place(out, h, 0.0)
    place(out, 1.0 * zap(0.12, 3200, 350), 1.14)
    for i, t0 in enumerate((1.29, 1.36, 1.41)):
        place(out, (0.45 - 0.1 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.06, g=0.15)

def sis(L, band=(2500, 4200)):
    """Sissen tussen de tanden / smeulend vuur: smalle ruisband."""
    n = int(L * SR)
    return norm(hp(lowpass(rng.normal(0, 1, n), band[1]), band[0]))

def impyre3():
    # geniepig, niet vrolijk: vuur smeult en sist zacht, dan een binnensmonds, laag gegniffel "hn-hn-hn" door de neus
    # dat omlaag sluipt (r2 ging omhoog = vrolijk), en één lang, sluw uitgerekt "hehhhh" dat wegzakt in een sis
    L = 1.5; out = leeg(L)
    stem = leeg(L)
    t0 = 0.2
    for i, (d, f) in enumerate(((0.06, 360), (0.06, 340), (0.06, 320))):
        place(stem, 0.75 * duivelstem(d, [(0, f * 1.04), (1, f * 0.95)], rasp=46, ring=0.4, drive=1.6, open_=(600, 1100)), t0)
        t0 += d + 0.07
    place(stem, 1.0 * duivelstem(0.5, [(0, 380), (0.15, 400), (1, 250)], rasp=40, ring=0.45, drive=1.8, open_=(700, 1400)), t0 + 0.04)
    place(out, stem, 0.0)
    smeul = vlammen(1.4, [(0, 0), (0.2, 0.7), (0.7, 0.6), (1, 0)], f=(400, 1100))
    place(out, onder(smeul, stem, 0.3), 0.0)
    place(out, onder(sis(0.45) * env([(0, 0), (0.2, 1), (1, 0)], int(0.45 * SR)), stem, 0.25), t0 + 0.38)
    return eind(out, echo_d=0.06, g=0.15)

def blasphlamous3():
    # nog kwader, duivels: na de vuurbal één diepe brul uit drie stemmen tegelijk: zijn eigen stem, een octaaf eronder
    # en een tritonus (de duivelsinterval) erboven, met harde ringmodulatie; hij zakt aan het eind diep weg naar de
    # hel; vlammen razen de hele cry, knetteren na
    L = 3.3; out = leeg(L)
    place(out, 0.45 * vuurbal(0.6), 0.0)
    pts = [(0, 105), (0.2, 135), (0.65, 115), (1, 62)]
    s1 = duivelstem(2.1, pts, rasp=29, ring=0.45, drive=2.6, open_=(500, 1300))
    s2 = duivelstem(2.1, [(a, f * 0.5) for a, f in pts], rasp=23, ring=0.5, drive=3.0, open_=(300, 800))
    s3 = duivelstem(2.1, [(a, f * 1.414) for a, f in pts], rasp=31, ring=0.5, drive=2.2, open_=(700, 1700))
    stem = norm(s1 + 0.8 * s2 + 0.45 * s3)
    place(out, 1.0 * stem, 0.4)
    v = vlammen(3.2, [(0, 0), (0.08, 1), (0.85, 0.85), (1, 0)], f=(350, 1300))
    place(out, onder(v, stem, 0.4), 0.05)
    return eind(out, echo_d=0.13, g=0.24)

def cosmodome3():
    # een nette, ordelijke satelliet die rogue gaat: eerst piepen de Sputnots keurig samen in de maat (om en om
    # hoog-laag, allemaal tegelijk, één akkoord), dan raakt het ontregeld: steeds meer zenders (tot 24) vallen in,
    # elk zijn eigen tempo, ze versnellen, de tonen gaan schuiven en stotteren over elkaar heen; tot slot zenden ze
    # één groot "bie-oop?" dat vals uit elkaar trekt. Langer dan Cetitan (4,01 s).
    L = 5.0; out = leeg(L)
    place(out, 0.9 * klonk(0.8), 0.0)
    place(out, 0.3 * rotatie(4.7) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], int(4.7 * SR)), 0.2)
    # netjes: 4 akkoord-piepjes in de maat
    t0 = 0.6
    for i in range(4):
        f = 880 if i % 2 == 0 else 660
        place(out, 0.7 * akkoordpiep(0.1, f, 3, buig=0.0), t0); t0 += 0.18
    # rogue: steeds meer zenders, elk sneller wordend, met schuivende toon
    zwerm = leeg(L); start_rogue = 1.3; eind_rogue = 3.55
    for k in range(24):
        st = start_rogue + 0.09 * k
        fh = rng.uniform(700, 2100); fl = fh * rng.choice([0.75, 0.71, 0.8, 0.66])
        d0 = rng.uniform(0.05, 0.09); gat0 = rng.uniform(0.03, 0.06)
        t = st; i = 0
        while t < eind_rogue:
            vord = (t - start_rogue) / (eind_rogue - start_rogue)
            d = d0 * (1 - 0.5 * vord); gat = gat0 * (1 - 0.6 * vord)
            f = (fh if i % 2 == 0 else fl) * (1 + 0.15 * vord * np.sin(k + 3 * t))
            p = piep(d, f, f * (1 + rng.uniform(-0.2, 0.2) * vord), buig=0.06 + 0.2 * vord)
            if rng.uniform() < 0.25 * vord:                    # stotter: hetzelfde piepje 2-3x snel herhaald
                for j in range(int(rng.integers(2, 4))):
                    place(zwerm, 0.7 * p[:len(p) // 2], t + j * d * 0.5)
            else:
                place(zwerm, p, t)
            t += d + gat; i += 1
    zwerm = norm(zwerm) * curve([(0, 0), (start_rogue / L, 0.55), (2.4 / L, 0.85), (eind_rogue / L, 1.0), (1, 1.0)], len(zwerm))
    place(out, 0.8 * zwerm, 0.0)
    # slot: groot bie-oop dat vals uit elkaar trekt
    n = int(1.4 * SR); slot = 0
    for r in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
        uit = rng.uniform(-0.12, 0.12)
        f = curve([(0, 560 * r * 0.94), (0.12, 560 * r), (0.6, 720 * r * (1 + uit / 2)), (1, 680 * r * (1 + uit))], n)
        ph = phase(f)
        slot = slot + np.sin(ph + 0.5 * np.sin(2 * ph)) + 0.25 * bl_sq(ph, f)
    slot = norm(lowpass(slot, 3800)) * env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    place(out, 1.0 * slot, eind_rogue)
    place(out, 0.06 * ruis_radio(L), 0.0)
    y = ruimtegalm(norm(out), d=0.13, g=0.32, k=4)
    return eind(y, echo_d=0.05, g=0.1)


# ---------- ronde 4 ----------
def bzzz(L, pts, gruis=70):
    """De 'bzzzzt' van een mug: zoemende pulsgolf met een snelle raspende trilling (het 'z'), nasaal; robot alleen
    licht (kleine treetjes, netbrom)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = trap(curve(pts, n), 0.02)
    x = puls(phase(f), f) + 0.7 * puls(phase(f * 1.01), f * 1.01)
    x = reso_stabiel(x, np.full(n, 1900.0), q=2.5) + 0.6 * reso_stabiel(x, f * 2, q=3) + 0.2 * x
    x = norm(x) * (0.55 + 0.45 * np.tanh(4 * np.sin(2 * np.pi * gruis * t)))      # het raspende 'zzz'
    x *= 0.8 + 0.2 * np.sign(np.sin(2 * np.pi * 100 * t))
    return norm(lowpass(np.tanh(2.4 * norm(x)), 4500))

def buzzquito4():
    # "bzzzzz" komt aan en vliegt langs je oor (luider, toon schiet omhoog en valt bij het passeren), draait om,
    # komt terug "bzzzzzZZZT" en steekt: het zoemen breekt af in de vonk; gifbelletjes
    L = 1.75; out = leeg(L)
    a = bzzz(0.65, [(0, 470), (0.55, 560), (0.62, 600), (0.75, 440), (1, 420)])
    a *= env([(0, 0), (0.15, 0.35), (0.6, 1), (0.8, 0.5), (1, 0.25)], len(a))
    place(out, a, 0.0)
    b = bzzz(0.6, [(0, 430), (0.6, 520), (1, 620)])
    b *= env([(0, 0.25), (0.7, 0.8), (0.97, 1), (1, 0)], len(b))
    place(out, b, 0.65)
    place(out, 0.4 * hoogspanning(1.2, 100) * env([(0, 0), (0.3, 0.4), (0.95, 0.7), (1, 0)], int(1.2 * SR)), 0.05)
    place(out, 1.0 * zap(0.12, 3200, 350), 1.24)
    for i, t0 in enumerate((1.4, 1.47, 1.52)):
        place(out, (0.45 - 0.1 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.06, g=0.15)

def hellevuur(L, f=(150, 900)):
    """Het vuur van de hel: diep rommelend inferno (lage ruis + trage brul), met vlagen die opvlammen."""
    n = int(L * SR); t = np.arange(n) / SR
    fc = f[0] + (f[1] - f[0]) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.9 * t) * np.sin(2 * np.pi * 2.3 * t + 1))
    x = reso_stabiel(rng.normal(0, 1, n), fc, q=0.9) + 1.2 * lowpass(rng.normal(0, 1, n), 160)
    x = norm(x) * (0.6 + 0.4 * norm(lowpass(rng.normal(0, 1, n), 6)))
    for t0 in np.arange(0.1, L - 0.5, 0.55) + rng.uniform(-0.1, 0.1, len(np.arange(0.1, L - 0.5, 0.55))):
        place(x, 0.8 * vuurbal(0.5), max(0, t0))
    return norm(x + 0.5 * knisper(L, 50))

def galm_hel(x, d=0.19, g=0.42, k=4):
    """Grote, donkere grot: lange echo's die steeds doffer worden."""
    out = np.concatenate([x, np.zeros(int(d * k * SR))])
    for j in range(1, k + 1):
        o = int(d * j * SR); out[o:o + len(x)] += (g ** j) * lowpass(x, max(600, 2500 - 450 * j))
    return out

def blasphlamous4():
    # de hel gaat open: het inferno raast aan (diep gerommel, vlagen die opvlammen), dan zijn brul uit drie stemmen
    # (octaaf eronder, tritonus erboven), nog lager en met een trage wiebel in de toon, die diep wegzakt in de vlammen;
    # alles in een grote, donkere galm
    L = 3.6; out = leeg(L)
    pts = [(0, 95), (0.2, 125), (0.5, 112), (0.75, 100), (1, 52)]
    n = int(2.2 * SR); tt = np.arange(n) / SR
    s1 = duivelstem(2.2, pts, rasp=27, ring=0.5, drive=2.8, open_=(450, 1200))
    s2 = duivelstem(2.2, [(a, f * 0.5) for a, f in pts], rasp=21, ring=0.55, drive=3.2, open_=(280, 700))
    s3 = duivelstem(2.2, [(a, f * 1.414) for a, f in pts], rasp=33, ring=0.55, drive=2.4, open_=(650, 1600))
    stem = norm(s1 + 0.9 * s2 + 0.5 * s3)
    place(out, stem, 0.55)
    v = hellevuur(3.5) * env([(0, 0), (0.12, 1), (0.85, 0.9), (1, 0)], int(3.5 * SR))
    place(out, onder(v, stem, 0.75), 0.0)
    return eind(galm_hel(norm(out)), echo_d=0.1, g=0.1)

def modem(L, f0=1200):
    """Datastoot: snel springende tonen (FSK), schel, als een modem dat er dwars doorheen kraakt."""
    n = int(L * SR); k = int(0.012 * SR)
    stappen = rng.choice([f0, f0 * 1.83, f0 * 1.27, f0 * 2.1], size=n // k + 1)
    f = np.repeat(stappen, k)[:n].astype(float)
    return norm(np.sin(phase(f)) + 0.3 * bl_sq(phase(f), f))

def ruisstoot(L):
    """Statische ruis die ineens hard openbarst (verkeerde frequentie)."""
    n = int(L * SR)
    return norm(hp(lowpass(rng.normal(0, 1, n), 4500), 500)) * env([(0, 0), (0.05, 1), (0.6, 0.7), (1, 0)], n)

def achterstevoren(x):
    return x[::-1].copy()

def cosmodome4():
    # netjes, en dan echt fout: de keurige Sputnot-maat begint, maar al snel lopen er dingen dwars doorheen die er
    # niet horen: modem-datastoten, statische ruisuitbarstingen, piepjes achterstevoren, een zender die vastloopt en
    # stottert, toonglijders die omlaag kieperen, tonen die net vals tegen elkaar in zitten, en de nette maat die
    # ernaast blijft doorlopen in het verkeerde tempo; steeds dichter, dan een vals, kapot 'bie-oop?'.
    L = 5.2; out = leeg(L)
    place(out, 0.9 * klonk(0.8), 0.0)
    place(out, 0.3 * rotatie(4.9) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], int(4.9 * SR)), 0.2)
    t0 = 0.6
    for i in range(4):
        place(out, 0.7 * akkoordpiep(0.1, 880 if i % 2 == 0 else 660, 3, buig=0.0), t0); t0 += 0.18
    a, b = 1.3, 3.75
    chaos = leeg(L)
    # de nette maat loopt door, maar in twee tempo's tegelijk tegen elkaar in
    for tempo, f in ((0.18, 880), (0.137, 622)):
        t = a
        while t < b:
            place(chaos, 0.5 * akkoordpiep(0.09, f, 2, buig=0.0), t); t += tempo
    # de zwerm uit r3, dichter
    for k in range(30):
        t = a + rng.uniform(0, 1.2); fh = rng.uniform(600, 2300); fl = fh * rng.choice([0.71, 0.66, 0.94, 1.06])
        d0 = rng.uniform(0.035, 0.08); i = 0
        while t < b:
            vord = (t - a) / (b - a)
            f = (fh if i % 2 == 0 else fl) * (1 + 0.25 * vord * np.sin(k + 5 * t))
            place(chaos, 0.8 * piep(d0, f, f * (1 + rng.uniform(-0.35, 0.35) * vord), buig=0.1 + 0.3 * vord), t)
            t += d0 + rng.uniform(0.01, 0.06) * (1 - 0.6 * vord); i += 1
    # dingen die er niet horen
    for _ in range(9):
        place(chaos, 0.9 * modem(rng.uniform(0.12, 0.3), rng.uniform(900, 1700)), rng.uniform(a + 0.2, b - 0.2))
    for _ in range(6):
        place(chaos, 1.0 * ruisstoot(rng.uniform(0.06, 0.18)), rng.uniform(a + 0.3, b - 0.1))
    for _ in range(8):
        place(chaos, 0.8 * achterstevoren(satpiep(rng.uniform(0.15, 0.3), rng.uniform(500, 1500))), rng.uniform(a, b - 0.2))
    for _ in range(5):                                       # zender die vastloopt: één stukje 6-10x herhaald
        p = piep(0.05, rng.uniform(700, 1800)); t = rng.uniform(a + 0.3, b - 0.5)
        for j in range(int(rng.integers(6, 11))):
            place(chaos, 0.9 * p, t + j * 0.035)
    for _ in range(5):                                       # toonglijder die omlaag kiepert
        f0 = rng.uniform(1500, 2600)
        place(chaos, 0.8 * satpiep(0.35, f0, f0 * 0.25, buig=0.0), rng.uniform(a + 0.4, b - 0.3))
    chaos = norm(chaos) * curve([(0, 0), (a / L, 0.55), (2.6 / L, 0.85), (b / L, 1.0), (1, 1.0)], len(chaos))
    place(out, 0.85 * chaos, 0.0)
    # kapot slot: bie-oop dat vals uit elkaar trekt, digitaal gekraakt en stotterend afbreekt
    n = int(1.4 * SR); slot = 0
    for r in (0.5, 0.71, 1.0, 1.41, 1.5, 2.0):
        uit = rng.uniform(-0.18, 0.18)
        f = curve([(0, 560 * r * 0.94), (0.12, 560 * r), (0.6, 720 * r * (1 + uit / 2)), (1, 680 * r * (1 + uit))], n)
        ph = phase(f)
        slot = slot + np.sin(ph + 0.5 * np.sin(2 * ph)) + 0.25 * bl_sq(ph, f)
    slot = norm(crush(norm(slot), 4)) * env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    tt = np.arange(n) / SR
    slot *= np.where(tt > 0.95, (np.sin(2 * np.pi * 14 * tt) > 0).astype(float), 1.0)
    place(out, 1.0 * slot, b)
    place(out, 0.06 * ruis_radio(L), 0.0)
    y = ruimtegalm(norm(out), d=0.13, g=0.3, k=4)
    return eind(y, echo_d=0.05, g=0.1)


# ---------- ronde 5 ----------
def echtemug(L, f0=560, pad=None):
    """Een echte mug: dunne, bijna zuivere fluittoon van de vleugels (grondtoon sterk, 2e en 3e zwak), heel licht
    trillend; het 'mug-gevoel' zit in de vlucht: luidheid zwelt sterk aan en af (dicht bij je oor) en de toon
    wiebelt mee (doppler). pad = [(t, afstand)] met afstand 0 = bij je oor."""
    n = int(L * SR); t = np.arange(n) / SR
    afst = curve(pad, n)
    k = int(0.12 * SR); afst = np.convolve(np.pad(afst, k, mode='edge'), np.hanning(k) / np.hanning(k).sum(), 'same')[k:-k]
    snelheid = np.gradient(afst) * SR                       # naderen = negatief = toon omhoog
    f = f0 * (1 - 0.035 * np.clip(snelheid, -2, 2)) * (1 + 0.004 * norm(lowpass(rng.normal(0, 1, n), 40)))
    ph = phase(f)
    x = np.sin(ph) + 0.28 * np.sin(2 * ph + 0.5) + 0.12 * np.sin(3 * ph + 1) + 0.05 * np.sin(4 * ph)
    luid = 1 / (0.12 + afst) ** 1.3
    return norm(x * luid / luid.max())

def buzzquito5():
    # het gevreesde 'ieeeeee' in het donker: hij zwiept één keer vlak langs je oor (zwelt aan, toon schiet omhoog,
    # valt weg), komt terug en blijft hangen, zeurend dichtbij, dan de steek: een klein elektrisch vonkje (het
    # robotje verraadt zich alleen daar) en de gifbelletjes
    L = 1.85; out = leeg(L)
    w = echtemug(1.3, 560, [(0, 1.0), (0.18, 0.4), (0.26, 0.05), (0.34, 0.45), (0.5, 0.8), (0.7, 0.3), (0.85, 0.08), (0.92, 0.12), (1, 0.04)])
    w *= env([(0, 0), (0.05, 1), (0.98, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    place(out, 0.8 * zap(0.1, 3000, 500), 1.3)
    for i, t0 in enumerate((1.45, 1.52, 1.57)):
        place(out, (0.4 - 0.08 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.05, g=0.12)

def compressie(x, drive=2.5):
    """Alles luider: zachte delen omhoog, pieken afgerond (gemiddelde luidheid omhoog bij dezelfde piek)."""
    return vervorm(x, drive, 5500)

def cosmodome5():
    # luider en echt uit de hand: de nette maat duurt maar kort en hapert al; dan barst het los en blijft het
    # escaleren: alles van r4 dubbel zo dicht, harder vervormd, met tonen die van hoog naar laag duiken, zenders die
    # elkaar overstemmen, ruisuitbarstingen als knallen, een gierende feedbacktoon die steeds hoger klimt; de chaos
    # zelf hard samengeperst (luid); slot-'bie-oop?' kapot en stotterend. Langer dan Cetitan (4,01 s).
    L = 5.3; out = leeg(L)
    place(out, 1.0 * klonk(0.8), 0.0)
    place(out, 0.35 * rotatie(5.0) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], int(5.0 * SR)), 0.2)
    t0 = 0.55
    for i, dt in enumerate((0.18, 0.18, 0.15)):              # netjes... maar hapert al
        place(out, 0.75 * akkoordpiep(0.1, 880 if i % 2 == 0 else 660, 3, buig=0.0), t0); t0 += dt
    a, b = 1.05, 3.85
    chaos = leeg(L)
    for tempo, f in ((0.18, 880), (0.137, 622), (0.11, 1245)):
        t = a
        while t < b:
            place(chaos, 0.5 * akkoordpiep(0.08, f * (1 + 0.1 * (t - a) / (b - a)), 2, buig=0.0), t); t += tempo
    for k in range(60):
        t = a + rng.uniform(0, 1.6); fh = rng.uniform(500, 2500); fl = fh * rng.choice([0.71, 0.66, 0.94, 1.06, 0.5])
        d0 = rng.uniform(0.03, 0.08); i = 0
        while t < b:
            vord = (t - a) / (b - a)
            f = (fh if i % 2 == 0 else fl) * (1 + 0.35 * vord * np.sin(k + 6 * t))
            place(chaos, 0.8 * piep(d0, f, f * (1 + rng.uniform(-0.5, 0.5) * vord), buig=0.1 + 0.4 * vord), t)
            t += d0 + rng.uniform(0.005, 0.05) * (1 - 0.7 * vord); i += 1
    for _ in range(18):
        place(chaos, 1.0 * modem(rng.uniform(0.1, 0.35), rng.uniform(800, 1900)), rng.uniform(a, b - 0.2))
    for _ in range(14):
        place(chaos, 1.4 * ruisstoot(rng.uniform(0.05, 0.2)), rng.uniform(a + 0.1, b - 0.1))
    for _ in range(14):
        place(chaos, 0.9 * achterstevoren(satpiep(rng.uniform(0.12, 0.3), rng.uniform(400, 1700))), rng.uniform(a, b - 0.2))
    for _ in range(10):
        p = piep(0.04, rng.uniform(600, 2000)); t = rng.uniform(a, b - 0.5)
        for j in range(int(rng.integers(6, 14))):
            place(chaos, 0.9 * p, t + j * 0.03)
    for _ in range(10):
        f0 = rng.uniform(1400, 2800)
        place(chaos, 1.0 * satpiep(rng.uniform(0.25, 0.5), f0, f0 * rng.uniform(0.15, 0.3), buig=0.0), rng.uniform(a, b - 0.3))
    fb = satpiep(b - a - 0.4, 700, 2600, buig=0.0) * curve([(0, 0.1), (1, 1)], int((b - a - 0.4) * SR))
    place(chaos, 0.9 * fb, a + 0.4)                          # gierende feedbacktoon die klimt
    chaos = compressie(norm(chaos), 3.0) * curve([(0, 0), (a / L, 0.8), (2.2 / L, 0.95), (b / L, 1.0), (1, 1.0)], len(chaos))
    place(out, 1.1 * chaos, 0.0)
    n = int(1.3 * SR); slot = 0
    for r in (0.5, 0.71, 1.0, 1.41, 1.5, 2.0):
        uit = rng.uniform(-0.25, 0.25)
        f = curve([(0, 560 * r * 0.94), (0.12, 560 * r), (0.6, 720 * r * (1 + uit / 2)), (1, 600 * r * (1 + uit))], n)
        ph = phase(f)
        slot = slot + np.sin(ph + 0.5 * np.sin(2 * ph)) + 0.25 * bl_sq(ph, f)
    slot = compressie(norm(crush(norm(slot), 4)), 2.0) * env([(0, 0), (0.04, 1), (0.6, 0.9), (1, 0)], n)
    tt = np.arange(n) / SR
    slot *= np.where(tt > 0.8, (np.sin(2 * np.pi * 16 * tt) > 0).astype(float), 1.0)
    place(out, 1.0 * slot, b)
    y = ruimtegalm(norm(out), d=0.13, g=0.28, k=3)
    return compressie(eind(y, echo_d=0.05, g=0.1), 1.6) * 0.97


# ---------- ronde 6 ----------
def echtemug6(L, f0=680, pad=None):
    """echtemug(), irritanter: hoger, en de 2e-4e boventoon sterker (dun, nasaal, schel 'nyieeee'); twee vleugelparen
    net niet gelijk (zwevend, zeurend), sneller trillend."""
    n = int(L * SR); t = np.arange(n) / SR
    afst = curve(pad, n)
    k = int(0.12 * SR); afst = np.convolve(np.pad(afst, k, mode='edge'), np.hanning(k) / np.hanning(k).sum(), 'same')[k:-k]
    snelheid = np.gradient(afst) * SR
    f = f0 * (1 - 0.035 * np.clip(snelheid, -2, 2)) * (1 + 0.005 * norm(lowpass(rng.normal(0, 1, n), 60)))
    x = 0
    for d, a in ((1.0, 1.0), (1.009, 0.7)):
        ph = phase(f * d)
        x = x + a * (np.sin(ph) + 0.65 * np.sin(2 * ph + 0.5) + 0.5 * np.sin(3 * ph + 1) + 0.35 * np.sin(4 * ph) + 0.2 * np.sin(5 * ph + 2))
    x = norm(x) + 0.4 * norm(reso_stabiel(x, np.full(n, 2800.0), q=4))
    luid = 1 / (0.12 + afst) ** 1.3
    return norm(x * luid / luid.max())

def buzzquito6():
    L = 1.85; out = leeg(L)
    w = echtemug6(1.3, 680, [(0, 1.0), (0.18, 0.4), (0.26, 0.05), (0.34, 0.45), (0.5, 0.8), (0.7, 0.3), (0.85, 0.08), (0.92, 0.12), (1, 0.04)])
    w *= env([(0, 0), (0.05, 1), (0.98, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    place(out, 0.8 * zap(0.1, 3000, 500), 1.3)
    for i, t0 in enumerate((1.45, 1.52, 1.57)):
        place(out, (0.4 - 0.08 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.05, g=0.12)

def cosmodome6():
    # r5 ('perfect'), alleen ietsje zachter: dezelfde mix, minder hard samengeperst
    global compressie
    oud = compressie
    compressie = lambda x, drive=2.5: oud(x, max(1.0, drive * 0.7))
    import fu_cries_starters as fs
    st = fs.rng.bit_generator.state
    rng.bit_generator.state = np.random.default_rng(107).bit_generator.state
    buzzquito5()                                   # rng in dezelfde stand als bij ronde 5
    fs.rng.bit_generator.state = st
    try:
        y = cosmodome5()
    finally:
        compressie = oud
    return y


# ---------- ronde 7 ----------
PAD7 = [(0, 1.0), (0.1, 0.5), (0.16, 0.08), (0.24, 0.5), (0.36, 0.7), (0.48, 0.2), (0.55, 0.06), (0.62, 0.25),
        (0.72, 0.12), (0.8, 0.3), (0.9, 0.05), (0.95, 0.1), (1, 0.03)]

def echtemug7(L, f0, pad, rijk=False):
    """Langer zeuren. rijk=True: bandbegrensde zaag (boventonen 1/k^0,9) i.p.v. losse sinussen = zoemeriger."""
    n = int(L * SR)
    afst = curve(pad, n)
    k = int(0.12 * SR); afst = np.convolve(np.pad(afst, k, mode='edge'), np.hanning(k) / np.hanning(k).sum(), 'same')[k:-k]
    snelheid = np.gradient(afst) * SR
    f = f0 * (1 - 0.035 * np.clip(snelheid, -2, 2)) * (1 + 0.005 * norm(lowpass(rng.normal(0, 1, n), 60)))
    if not rijk:
        return echtemug6(L, f0, pad)
    x = 0
    for d, a in ((1.0, 1.0), (1.009, 0.7)):
        ph = phase(f * d); y = np.zeros(n)
        for h in range(1, 12):
            m = (h * f * d) < 5500
            y += np.where(m, np.sin(h * ph + h) / h ** 0.9, 0.0)
        x = x + a * y
    x = norm(x) + 0.3 * norm(reso_stabiel(x, np.full(n, 2800.0), q=4))
    luid = 1 / (0.12 + afst) ** 1.3
    return norm(lowpass(x, 5000) * luid / luid.max())

def buzzquito7(rijk):
    # langer: hij zeurt ±2,3 s rond je hoofd (een paar keer vlak langs je oor, weg, terug), dan de steek
    L = 2.85; out = leeg(L)
    w = echtemug7(2.3, 680 if not rijk else 620, PAD7, rijk)
    w *= env([(0, 0), (0.03, 1), (0.99, 1), (1, 0)], len(w))
    place(out, w, 0.0)
    place(out, 0.8 * zap(0.1, 3000, 500), 2.3)
    for i, t0 in enumerate((2.45, 2.52, 2.57)):
        place(out, (0.4 - 0.08 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.05, g=0.12)


# ---------- ronde 8 ----------
def vonkjes(L, dichtheid=9):
    """Electric: losse kleine statische knispers (vonkjes), droog en kort."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.4, 1) * zap(0.025, rng.uniform(2500, 3800), 1200), rng.uniform(0, L - 0.03))
    return out

def buzzquito8():
    # B (gekozen), iets elektrischer: het gezoem krijgt een lichte elektrische brom (100 Hz hakt het zacht,
    # meetrillend met de mug), een zachte hoogspanningsbrom eronder en af en toe een klein vonkje; de mug blijft voorop
    L = 2.85; out = leeg(L)
    n = int(2.3 * SR); t = np.arange(n) / SR
    w = echtemug7(2.3, 620, PAD7, True)
    w = w * (0.85 + 0.15 * np.tanh(3 * np.sin(2 * np.pi * 100 * t)))
    w *= env([(0, 0), (0.03, 1), (0.99, 1), (1, 0)], n)
    place(out, w, 0.0)
    h = hoogspanning(2.3, 100) * env([(0, 0), (0.1, 1), (0.95, 1), (1, 0)], n)
    place(out, onder(h, w, 0.18), 0.0)
    place(out, onder(vonkjes(2.25), w, 0.25), 0.05)
    place(out, 0.8 * zap(0.1, 3000, 500), 2.3)
    for i, t0 in enumerate((2.45, 2.52, 2.57)):
        place(out, (0.4 - 0.08 * i) * gifblup(200 + 60 * i), t0)
    return eind(out, echo_d=0.05, g=0.12)

SOORTEN = [('flytron', flytron), ('buzzquito', buzzquito), ('impyre', impyre), ('blasphlamous', blasphlamous),
           ('sputnot', sputnot), ('orbiwatch', orbiwatch), ('cosmodome', cosmodome)]

SOORTEN2 = [('flytron', flytron2), ('buzzquito', buzzquito2), ('impyre', impyre2), ('blasphlamous', blasphlamous2),
            ('cosmodome', cosmodome2)]

SOORTEN3 = [('buzzquito', buzzquito3), ('impyre', impyre3), ('blasphlamous', blasphlamous3), ('cosmodome', cosmodome3)]

SOORTEN4 = [('buzzquito', buzzquito4), ('blasphlamous', lambda: bijsnijden(blasphlamous4(), 0.02)), ('cosmodome', lambda: bijsnijden(cosmodome4(), 0.02))]

SOORTEN5 = [('buzzquito', buzzquito5), ('cosmodome', lambda: bijsnijden(cosmodome5(), 0.02))]

SOORTEN6 = [('buzzquito', buzzquito6), ('cosmodome', lambda: bijsnijden(cosmodome6(), 0.02))]

SOORTEN7 = [('buzzquito_a', lambda: buzzquito7(False)), ('buzzquito_b', lambda: buzzquito7(True))]

SOORTEN8 = [('buzzquito', buzzquito8)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6, 'r7': SOORTEN7, 'r8': SOORTEN8}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch7/r1')
