#!/usr/bin/env python3
"""Cries legendaries (19 dec): Regiaqua, Regicosmo, Kunturay, Pumakay, Yakuray, Mamallpa.

Achteraan NAMEN.md begonnen (Jordi: "begin achteraan met een aantal pokemon cries maken").
Aanpak van de goedgekeurde starters en batch 2 (docs/lessen/CRIES.md): het geluid van de inspiratie overdreven
nadoen, per soort een eigen klankbron EN een eigen ritme/toonverloop, synthetisch (geen stem, geen opnames,
geen geknipte cries), typelaag erachter die niet overheerst. Legendaries: langer en groter (2-2,6 s).
Regi's: de echte Regi's hebben elektronische, digitale piepcries; die familieklank houden, elk met een eigen vorm.
Gebruik: python3 tools/grounded/fu_cries_legendaries.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write
from fu_cries_starters import curve, phase, saw, hp, env, norm, burst, eind, reso_stabiel, stoot, bel

rng = np.random.default_rng(41)

def pulse(ph, duty):
    return np.where((ph / (2 * np.pi)) % 1 < duty, 1.0, -1.0)

# ---------- Regi-familie: digitale bliepjes ----------
def bliep(L, f0, f1, duty=0.25, crush=3):
    """Regi-bliep: smalle pulsgolf, toon glijdt, sample-and-hold (bitcrush) = digitaal/robotachtig."""
    n = int(L * SR)
    x = pulse(phase(curve([(0, f0), (1, f1)], n)), duty)
    x = lowpass(np.repeat(x[::crush], crush)[:n], 3500)   # licht digitaal, geen ruis over het hele spectrum
    return x * env([(0, 0), (0.05, 1), (0.8, 0.9), (1, 0)], n)

def bubbels(L, dichtheid=18, lo=250, hi=900):
    """Water: losse 'bloep'-bellen (korte sinus die snel omhoog glijdt), willekeurig."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        b = rng.uniform(0.04, 0.09); n = int(b * SR); f0 = rng.uniform(lo, hi)
        s = np.sin(phase(curve([(0, f0), (1, f0 * 2.2)], n))) * env([(0, 0), (0.1, 1), (1, 0)], n)
        place(out, rng.uniform(0.3, 1) * s, rng.uniform(0, L - b))
    return norm(out)

def regiaqua():
    # sonar-ping, dan een stroom bliepjes die als een draaikolk rondtolt (toon cirkelt, steeds sneller), duikt aan het eind omlaag
    L = 2.1; out = np.zeros(int(L * SR))
    n = int(0.35 * SR); t = np.arange(n) / SR
    ping = np.sin(2 * np.pi * 1300 * t) * np.exp(-t / 0.09)
    place(out, 0.8 * ping, 0.0)
    t0, i = 0.3, 0
    while t0 < 1.75:
        voortgang = (t0 - 0.3) / 1.45
        stap = 0.085 - 0.05 * voortgang                     # draait steeds sneller
        hoek = i * 0.9
        mid = 900 - 380 * max(0, voortgang - 0.7) / 0.3     # zakt in de trechter aan het eind
        f = mid * (1 + 0.35 * np.sin(hoek))
        place(out, 0.75 * bliep(stap * 0.85, f, f * (1 + 0.15 * np.cos(hoek))), t0)
        t0 += stap; i += 1
    n2 = int(0.45 * SR)
    duik = pulse(phase(curve([(0, 520), (1, 140)], n2)), 0.4) * env([(0, 1), (1, 0)], n2)
    place(out, 0.8 * lowpass(duik, 1800), 1.65)
    laag = np.zeros(len(out)); place(laag, bubbels(1.9), 0.2)
    return eind(norm(out) + 0.25 * laag, echo_d=0.11, g=0.3)

def pulsar(L, tempo=11.0):
    """Cosmic: regelmatige pulsar-tikjes (kosmische radiobron), hoog en droog."""
    out = np.zeros(int(L * SR)); t0 = 0.0
    while t0 < L - 0.02:
        place(out, burst(0.015, 2500, 5000, 0.003), t0); t0 += 1 / tempo
    return norm(out)

def regicosmo():
    # stotterende, gebroken bliepjes die trap voor trap omhoog klimmen (planeet na planeet), dan één lange
    # glinsterende toon die blijft hangen en langzaam omlaag zwiept; pulsar tikt erachter
    L = 2.2; out = np.zeros(int(L * SR))
    treden = [330, 440, 554, 660, 880]
    t0 = 0.0
    for k, f in enumerate(treden):
        for j in range(3):                                  # elke trede = drie stotterende bliepjes
            place(out, 0.7 * bliep(0.045, f, f * 1.02, duty=0.125, crush=4), t0 + j * 0.055)
        t0 += 0.2
    n = int(1.15 * SR); t = np.arange(n) / SR
    f = curve([(0, 1100), (0.5, 1120), (1, 700)], n) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
    lang = pulse(phase(f), 0.25) * 0.6 + np.sin(phase(f * 1.5)) * 0.4
    lang = lang * (0.7 + 0.3 * np.sin(2 * np.pi * 23 * t))  # ringmod-beving = buitenaards
    lang = lowpass(np.repeat(lang[::3], 3)[:n], 3500) * env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    place(out, lang, 1.0)
    laag = np.zeros(len(out)); place(laag, pulsar(2.1), 0.05)
    return eind(norm(out) + 0.2 * laag, echo_d=0.13, g=0.32)

# ---------- Kunturay: condor, Fire/Flying ----------
def vleugelslag(L=0.32):
    """Grote vleugelslag: lage ruis-'whoemp' (filter veegt omhoog en terug) + doffe druk."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 200), (0.35, 900), (1, 250)], n), q=0.9)
    x = norm(x) * env([(0, 0), (0.3, 1), (1, 0)], n)
    return norm(x + 0.5 * stoot(55, L))

def roofkreet(L, pts):
    """Grote roofvogelschreeuw: twee ontstemde zaaggolven + FM-randje, helder bandfilter, lichte vervorming."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + curve([(0, 0), (0.6, 0.005), (1, 0.03)], n) * np.sin(2 * np.pi * 7 * t))
    ph = phase(f)
    x = saw(ph) + 0.6 * saw(phase(f * 1.006)) + 0.4 * np.sin(2 * ph + 1.5 * np.sin(ph))
    x = reso_stabiel(x, curve([(0, 1500), (0.25, 2600), (1, 1700)], n), q=1.6) + 0.35 * x
    return norm(np.tanh(1.6 * norm(x))) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)

def sis(L):
    """Condors sissen (geen stem): hoge ruis met snelle aanzet en lange afloop."""
    n = int(L * SR)
    return norm(hp(lowpass(rng.normal(0, 1, n), 5000), 2200)) * env([(0, 0), (0.1, 1), (1, 0)], n)

def vuurgloed(L):
    """Fire: brullende vlammenzee (lage ruis met trage golving) + knapjes."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 500), (0.5, 1100), (1, 600)], n), q=0.7)
    x = norm(x) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.5 * t))
    kn = np.zeros(n)
    for _ in range(int(L * 25)):
        place(kn, rng.uniform(0.3, 1) * burst(0.012, 1800, 5000, 0.003), rng.uniform(0, L - 0.015))
    return norm(x + 0.5 * norm(kn)) * env([(0, 0), (0.3, 1), (0.8, 1), (1, 0)], n)

def kunturay():
    # twee machtige vleugelslagen, dan één lange heroïsche kreet die stijgt en langzaam zakt (één boog), condor-sis aan het eind
    L = 2.4; out = np.zeros(int(L * SR))
    place(out, 0.55 * vleugelslag(), 0.0)
    place(out, 0.65 * vleugelslag(), 0.3)
    place(out, 1.0 * roofkreet(1.3, [(0, 520), (0.12, 900), (0.35, 980), (0.75, 820), (1, 560)]), 0.55)
    place(out, 0.18 * sis(0.5), 1.85)
    laag = np.zeros(len(out)); place(laag, vuurgloed(1.6), 0.5)
    return eind(norm(out) + 0.18 * laag, echo_d=0.12, g=0.3)

# ---------- Pumakay: poema, Grass/Psychic ----------
def grom(L, f=70):
    """Lage kattengrom: ruwe zaag met snelle AM (purr-ratel), zwaar gefilterd."""
    n = int(L * SR); t = np.arange(n) / SR
    x = saw(phase(curve([(0, f), (1, f * 1.15)], n))) * (0.55 + 0.45 * np.sin(2 * np.pi * 26 * t))
    return norm(lowpass(x, 700)) * env([(0, 0), (0.2, 1), (0.85, 1), (1, 0)], n)

def poemagil(L, pts):
    """Poema-'scream': schelle, rauwe kattengil (zaag + blok, ruisrasp) die opzwelt; nasaal door vaste resonantie."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t))
    rasp = 0.75 + 0.25 * norm(lowpass(rng.normal(0, 1, n), 90))
    x = (saw(phase(f)) + 0.5 * np.sign(np.sin(phase(f * 0.5)))) * rasp
    x = reso_stabiel(x, np.full(n, 2100.0), q=2.5) + reso_stabiel(x, curve([(0, 900), (0.4, 1400), (1, 1000)], n), q=2.0)
    return norm(np.tanh(1.4 * norm(x))) * env([(0, 0), (0.25, 1), (0.75, 0.9), (1, 0)], n)

def tjirp(L, f0, f1):
    """Poema-'chirp': kort, vogelachtig piepje dat zakt (poema's fluiten echt zo naar hun jongen)."""
    n = int(L * SR)
    ph = phase(curve([(0, f0), (1, f1)], n))
    return norm(lowpass(saw(ph) * 0.4, 3500) + np.sin(ph)) * env([(0, 0), (0.15, 1), (1, 0)], n)

def ritsel(L, dichtheid=40):
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.2, 1) * burst(0.04, 1500, 4500, 0.012), rng.uniform(0, L - 0.05))
    return norm(out)

def psy_glans(L):
    """Psychic: twee zwevende sinussen die tegen elkaar in glijden (zacht, 'gedachtegolf')."""
    n = int(L * SR); t = np.arange(n) / SR
    a = np.sin(phase(curve([(0, 1200), (1, 1800)], n))); b = np.sin(phase(curve([(0, 1800), (1, 1250)], n)))
    return norm((a + b) * (1 + 0.4 * np.sin(2 * np.pi * 7 * t))) * env([(0, 0), (0.3, 1), (0.8, 0.8), (1, 0)], n)

def pumakay():
    # lage grom, dan de poemagil die snel omhoog schiet en lang blijft hangen, twee dalende tjirpjes erachteraan
    L = 2.3; out = np.zeros(int(L * SR))
    place(out, 0.7 * grom(0.55), 0.0)
    place(out, 1.0 * poemagil(1.2, [(0, 380), (0.2, 720), (0.5, 760), (0.8, 690), (1, 520)]), 0.42)
    place(out, 0.55 * tjirp(0.13, 1500, 1050), 1.72)
    place(out, 0.45 * tjirp(0.16, 1350, 900), 1.92)
    laag = np.zeros(len(out)); place(laag, psy_glans(1.4), 0.55); place(laag, 0.6 * ritsel(1.8, 30), 0.3)
    return eind(norm(out) + 0.22 * laag, echo_d=0.11, g=0.28)

# ---------- Yakuray: tweekoppige anaconda, Water/Ghost ----------
def slangsis(L):
    """Lange, aanzwellende slangensis (ruis, smalle hoge band)."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 2600), (1, 3400)], n), q=1.2)
    return norm(x) * env([(0, 0), (0.7, 1), (1, 0.3)], n)

def geestkop(L, pts, wob_rate, wob_diepte):
    """Eén kop: holle, theremin-achtige toon (driehoek + sinus) met trage wiebel; onderwater gedempt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + wob_diepte * np.sin(2 * np.pi * wob_rate * t))
    ph = phase(f)
    tri = 2 * np.abs(saw(ph)) - 1
    x = 0.7 * tri + 0.5 * np.sin(ph) + 0.25 * np.sin(2 * ph)
    x = x * (0.85 + 0.15 * np.sin(2 * np.pi * 4.3 * t))
    x = lowpass(x, 2200)
    return norm(x) * env([(0, 0), (0.15, 1), (0.75, 0.9), (1, 0)], n)

def yakuray():
    # aanzwellende sis, dan twee koppen tegelijk: een spookachtige tweeklank die uit elkaar glijdt (één omhoog, één omlaag)
    L = 2.5; out = np.zeros(int(L * SR))
    place(out, 0.4 * slangsis(0.7), 0.0)
    place(out, 0.8 * geestkop(1.6, [(0, 330), (0.3, 370), (1, 520)], 3.1, 0.02), 0.55)
    place(out, 0.75 * geestkop(1.6, [(0, 349), (0.3, 300), (1, 205)], 2.3, 0.025), 0.6)
    laag = np.zeros(len(out)); place(laag, bubbels(2.0, dichtheid=10, lo=150, hi=500), 0.4)
    return eind(norm(out) + 0.2 * laag, echo_d=0.16, g=0.36)

# ---------- Mamallpa: levende berg, Ground/Fairy ----------
def aardrommel(L):
    """Ground: diepe aardrommel (lage gefilterde ruis + sub-toon) met wat vallende steentjes."""
    n = int(L * SR); t = np.arange(n) / SR
    x = norm(lowpass(rng.normal(0, 1, n), 160)) + 0.6 * np.sin(2 * np.pi * 48 * t)
    st = np.zeros(n)
    for _ in range(int(L * 12)):
        b = 0.05; m = int(b * SR); tt = np.arange(m) / SR
        place(st, rng.uniform(0.3, 1) * np.sin(2 * np.pi * rng.uniform(300, 700) * tt) * np.exp(-tt / 0.012), rng.uniform(0, L - b))
    return norm(norm(x) + 0.35 * norm(st)) * env([(0, 0), (0.15, 1), (0.8, 0.8), (1, 0)], n)

def berghoorn(L, pts):
    """De berg roept: grote, warme hoorntoon (zaag + octaaf eronder) waarvan het filter langzaam opengaat (koper-zwelling)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.006 * np.sin(2 * np.pi * 5 * t))
    x = saw(phase(f)) + 0.7 * saw(phase(f * 0.5 * 1.003)) + 0.4 * saw(phase(f * 1.004))
    x = reso_stabiel(x, curve([(0, 400), (0.55, 2000), (0.8, 1700), (1, 600)], n), q=1.3) + 0.5 * lowpass(x, 900)
    return norm(np.tanh(1.3 * norm(x))) * env([(0, 0), (0.35, 0.9), (0.6, 1), (0.85, 0.7), (1, 0)], n)

def feeklokjes(L, start):
    """Fairy: heldere klokjes in een rijzend akkoord (bel uit de starters), bloeit op de top."""
    out = np.zeros(int(L * SR))
    for k, f in enumerate((1047, 1319, 1568, 2093, 1760, 2349)):   # 2,76x boventoon blijft onder Nyquist
        place(out, (1 - 0.08 * k) * bel(f, 0.7), start + 0.07 * k)
    return norm(out)

def mamallpa():
    # de grond rommelt, daaruit zwelt traag één grote hoorntoon die een kwint omhoog gaat; op de top bloeien klokjes, dan zakt alles terug
    L = 2.7; out = np.zeros(int(L * SR))
    place(out, 0.4 * aardrommel(L - 0.1), 0.0)
    hoorn = berghoorn(2.0, [(0, 98), (0.35, 110), (0.6, 147), (0.85, 147), (1, 130)])
    place(out, 1.4 * hoorn, 0.35)
    laag = np.zeros(len(out)); place(laag, feeklokjes(1.3, 0.0), 1.45)
    return eind(norm(out) + 0.3 * laag, echo_d=0.14, g=0.3)

SOORTEN = [('regiaqua', regiaqua), ('regicosmo', regicosmo), ('kunturay', kunturay),
           ('pumakay', pumakay), ('yakuray', yakuray), ('mamallpa', mamallpa)]

# ======================= ronde 2: alleen Yakuray en Mamallpa =======================
# Jordi: "yakuray mag meer hissend nog, en dan dubbel, dat je echt duidelijk hoort dat die twee koppen heeft, vind m wat zwakjes,
# mamallpa is wel grappig want klinkt bijna als een soort console start up, maar mag nog iets meer almighty klinken"

def kopsis(L, band, ratel=0.0):
    """Sis van één kop: ruis door een eigen band (elke kop een eigen kleur), harde aanzet, optioneel ratelend."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve(band, n), q=1.4) + 0.35 * hp(rng.normal(0, 1, n), 3000)
    if ratel:
        x *= 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * ratel * t))
    return norm(x) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)

def kopkreet(L, pts, wob_rate, wob_diepte, grit=0.6):
    """Holle geestkreet van één kop, maar met meer kracht dan r1: zaag-ruwheid erbij, minder gedempt, lichte vervorming."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + wob_diepte * np.sin(2 * np.pi * wob_rate * t))
    ph = phase(f)
    x = 0.6 * (2 * np.abs(saw(ph)) - 1) + 0.4 * np.sin(ph) + grit * saw(phase(f * 1.005))
    x = reso_stabiel(x, curve([(0, 900), (0.3, 1600), (1, 900)], n), q=1.5) + 0.4 * lowpass(x, 1500)
    return norm(np.tanh(1.6 * norm(x))) * env([(0, 0), (0.1, 1), (0.75, 0.9), (1, 0)], n)

def yakuray2():
    # kop 1 sist (lage, ratelende band) en roept; kop 2 antwoordt met een hogere sis en roep; dan beide tegelijk:
    # twee sissen + twee kreten die uit elkaar glijden (één omhoog, één omlaag)
    L = 2.7; out = np.zeros(int(L * SR))
    place(out, 0.8 * kopsis(0.45, [(0, 2000), (1, 2600)], ratel=28), 0.00)          # kop 1: lager, ratelend
    place(out, 0.75 * kopkreet(0.35, [(0, 300), (1, 340)], 3.1, 0.02), 0.30)
    place(out, 0.8 * kopsis(0.45, [(0, 3600), (1, 4300)]), 0.62)                     # kop 2: hoger, glad
    place(out, 0.75 * kopkreet(0.35, [(0, 400), (1, 360)], 2.3, 0.025), 0.92)
    place(out, 0.7 * kopsis(1.0, [(0, 2200), (1, 2800)], ratel=28), 1.28)            # samen
    place(out, 0.7 * kopsis(1.0, [(0, 3800), (1, 4400)]), 1.28)
    place(out, 0.9 * kopkreet(1.2, [(0, 330), (0.3, 370), (1, 520)], 3.1, 0.02), 1.35)
    place(out, 0.85 * kopkreet(1.2, [(0, 349), (0.3, 300), (1, 205)], 2.3, 0.025), 1.38)
    laag = np.zeros(len(out)); place(laag, bubbels(2.4, dichtheid=10, lo=150, hi=500), 0.2)
    return eind(norm(out) + 0.15 * laag, echo_d=0.14, g=0.32)

def inslag(L=0.9):
    """Almachtige aanzet: diepe klap (toonval 150 -> 60 Hz) + lage rommel-staart."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = 60 * (1 + 1.5 * np.exp(-t / 0.05))   # 35 Hz hoort een GBA-speaker niet; 60 wel
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / 0.35)
    x += 0.5 * norm(lowpass(rng.normal(0, 1, n), 250)) * np.exp(-t / 0.25)
    return norm(x)

def koperakkoord(L, grond_pts):
    """Een muur van koper: grondtoon, kwint en octaaf, elk drie ontstemde zaaggolven; filter gaat traag open."""
    n = int(L * SR); t = np.arange(n) / SR
    g = curve(grond_pts, n) * (1 + 0.004 * np.sin(2 * np.pi * 4.5 * t))
    x = np.zeros(n)
    for mult, a in ((0.5, 0.8), (1.0, 1.0), (1.5, 0.75), (2.0, 0.55)):
        for det in (0.996, 1.0, 1.004):
            x += a * saw(phase(g * mult * det))
    x = reso_stabiel(x, curve([(0, 250), (0.45, 1700), (0.8, 1500), (1, 500)], n), q=1.1) + 0.5 * lowpass(x, 700)
    return norm(np.tanh(1.5 * norm(x))) * env([(0, 0), (0.3, 0.85), (0.55, 1), (0.85, 0.8), (1, 0)], n)

def tempelklok(fr, L=1.4):
    """Grote, diepe klok (i.p.v. de lichte klokjes van r1): grondtoon + inharmonische boventonen, lange uitklank."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * fr * m * t) * np.exp(-t / (L / d))
            for m, a, d in ((1, 1, 2.5), (2.0, 0.5, 3), (2.76, 0.35, 4), (5.4, 0.15, 6)) if fr * m < 6500)
    return x * np.minimum(1, t / 0.005)

def mamallpa2():
    # diepe inslag, de grond rommelt, een muur van koper zwelt traag op en klimt een kwint; op de top slaan diepe klokken, dan zakt alles terug
    L = 3.0; out = np.zeros(int(L * SR))
    place(out, 0.55 * inslag(), 0.0)
    place(out, 0.45 * aardrommel(L - 0.1), 0.05)
    place(out, 1.5 * koperakkoord(2.3, [(0, 73), (0.35, 82), (0.6, 110), (0.85, 110), (1, 98)]), 0.3)
    laag = np.zeros(len(out))
    for k, f in enumerate((220, 330, 440)):
        place(laag, (1 - 0.15 * k) * tempelklok(f), 1.6 + 0.12 * k)
    return eind(norm(out) + 0.45 * norm(laag), echo_d=0.17, g=0.33)

SOORTEN2 = [('yakuray', yakuray2), ('mamallpa', mamallpa2)]

# ======================= ronde 3: alleen Yakuray =======================
# Jordi: "ik vind yakuray nog erg zwakjes klinken [...] Yakuray klinkt meer als een soort van bubbel pokemon,
# niet als een enorme legendarische spookhydra". Dus: geen bellen, geen holle wiebeltoon; laag, zwaar, monsterlijk.

def zware_sis(L, band, ratel=0.0):
    """Sis van een reuzenslang: hoge sisband + lage luchtstroom eronder (lijf), harde aanzet."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve(band, n), q=1.2) + 0.6 * norm(lowpass(rng.normal(0, 1, n), 400))
    if ratel:
        x *= 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * ratel * t))
    return norm(x) * env([(0, 0), (0.04, 1), (0.75, 0.85), (1, 0)], n)

def hydrabrul(L, pts, rasp=38, spook_mult=4.0):
    """Eén kop brult: lage zaag + blok, raspende AM, flinke vervorming, bandfilter dat opengaat;
    erboven een zachte, jankende spooktoon (Ghost) die met de brul meebuigt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = saw(phase(f)) + 0.7 * np.sign(np.sin(phase(f * 0.5 * 1.004))) + 0.5 * saw(phase(f * 1.007))
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * rasp * t)
    x = reso_stabiel(x, curve([(0, 500), (0.25, 1400), (0.7, 1100), (1, 500)], n), q=1.4) + 0.6 * lowpass(x, 600)
    x = np.tanh(2.2 * norm(x))
    spook = np.sin(phase(f * spook_mult * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t))))
    spook = spook * env([(0, 0), (0.3, 1), (1, 0.6)], n)
    return norm(norm(x) + 0.22 * spook) * env([(0, 0), (0.08, 1), (0.75, 0.9), (1, 0)], n)

def golf(L):
    """Water: diepe aanrollende golf (lage ruis die opzwelt en breekt), geen bellen."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 200), (0.6, 700), (1, 250)], n), q=0.8)
    return norm(x) * env([(0, 0), (0.6, 1), (1, 0)], n)

def yakuray3():
    # kop 1 sist en brult (laag, ratelende sis), kop 2 sist en brult (hoger, gladde sis), dan beide samen:
    # twee sissen, twee brullen die uit elkaar trekken (één omhoog, één omlaag), onderwereld-galm
    L = 3.0; out = np.zeros(int(L * SR))
    place(out, 0.45 * zware_sis(0.4, [(0, 2000), (1, 2500)], ratel=26), 0.00)
    place(out, 1.0 * hydrabrul(0.5, [(0, 120), (0.3, 150), (1, 110)], rasp=36), 0.28)
    place(out, 0.45 * zware_sis(0.4, [(0, 3400), (1, 4000)]), 0.78)
    place(out, 1.0 * hydrabrul(0.5, [(0, 160), (0.3, 190), (1, 145)], rasp=44, spook_mult=3.0), 1.06)
    place(out, 0.3 * zware_sis(0.9, [(0, 2100), (1, 2700)], ratel=26), 1.55)
    place(out, 0.3 * zware_sis(0.9, [(0, 3500), (1, 4100)]), 1.55)
    place(out, 1.0 * hydrabrul(1.25, [(0, 130), (0.3, 165), (1, 190)], rasp=36), 1.62)
    place(out, 1.0 * hydrabrul(1.25, [(0, 150), (0.3, 130), (1, 95)], rasp=44, spook_mult=3.0), 1.65)
    laag = np.zeros(len(out)); place(laag, golf(1.6), 1.3)
    return eind(norm(out) + 0.2 * laag, echo_d=0.17, g=0.38)

SOORTEN3 = [('yakuray', yakuray3)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/legendaries/r3')
