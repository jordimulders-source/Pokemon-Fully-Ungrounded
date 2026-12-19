#!/usr/bin/env python3
"""Cries batch 4 (19 dec): Sloshie, Saunowman, Yetitowel, Stinkling, Hoatoxin, Grainglass, Brainglass, Mainglass.

Midden van NAMEN.md (Jordi: "we gaan meer cries bouwen, ga ongeveer in het midden verder").
Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): het geluid van de inspiratie overdreven nadoen, per soort
een eigen klankbron EN een eigen ritme/toonverloop, synthetisch (geen stem, geen opnames, geen geknipte cries),
typelaag erachter die niet overheerst; vroege soorten kort en klein, evoluties groter.
Gebruik: python3 tools/grounded/fu_cries_batch4.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, tik, knock
from fu_cries_starters import curve, phase, saw, hp, env, norm, burst, eind, reso_stabiel, stoot, bel
from fu_cries_batch2 import knetter
from fu_cries_legendaries import pulse, bubbels, psy_glans

rng = np.random.default_rng(57)

def leeg(L):
    return np.zeros(int(L * SR))

def ijs(L, dichtheid=10):
    """Ice: getoonde krakjes + een paar ijstinkels (zoals ice2 uit fu_cries, maar elke lengte en onder Nyquist)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 0.8) * knock(rng.uniform(1800, 3200), L=0.02, decay=0.003), rng.uniform(0, L - 0.03))
    for _ in range(max(1, int(L * 2.5))):
        fr = rng.uniform(1700, 2300); n = int(0.25 * SR); tt = np.arange(n) / SR
        place(out, 0.6 * (np.sin(2 * np.pi * fr * tt) + 0.4 * np.sin(2 * np.pi * fr * 2.76 * tt)) * np.exp(-tt / 0.06), rng.uniform(0, max(0.01, L - 0.25)))
    return norm(out)

# ---------- Sneeuwmonster-lijn: Sloshie (Ice) -> Saunowman -> Yetitowel (Ice/Fire) ----------
def knerp(L, luid=1.0):
    """Voetstap in verse sneeuw: dichte, droge korreltjes (knerp) met een piepje van samengedrukte sneeuw."""
    out = leeg(L); n = len(out)
    for _ in range(int(L * 700)):
        place(out, rng.uniform(0.1, 1) * burst(0.005, 1200, 5000, 0.0015), rng.uniform(0, L - 0.006))
    t = np.arange(n) / SR
    piep = np.sin(phase(curve([(0, 1700), (1, 2100)], n))) * (rng.uniform(0.5, 1, n) > 0.6)
    return luid * norm(norm(out) + 0.25 * lowpass(piep, 3000)) * env([(0, 0), (0.1, 1), (0.5, 0.6), (1, 0)], n)

def ijsfluit(L, pts, q=7.0):
    """Koude puf: luchtstroom door een smalle resonantie (fluitende wind) + een vleugje sinus voor de toon."""
    n = int(L * SR); f = curve(pts, n)
    x = norm(reso_stabiel(rng.normal(0, 1, n), f, q=q)) + 0.35 * np.sin(phase(f))
    return norm(x) * env([(0, 0), (0.15, 1), (0.7, 0.8), (1, 0)], n)

def sloshie():
    # klein en vroeg: twee waggelstapjes in de sneeuw, dan een kort koud pufje dat omhoog fluit en knakt
    out = leeg(0.75)
    place(out, 0.7 * knerp(0.11), 0.00)
    place(out, 0.8 * knerp(0.11), 0.16)
    place(out, 1.0 * ijsfluit(0.36, [(0, 1100), (0.55, 1900), (0.75, 2000), (1, 1500)]), 0.30)
    laag = leeg(0.75); place(laag, ijs(0.4), 0.35)
    return eind(norm(out) + 0.12 * norm(laag), echo_d=0.06, g=0.2)

def stoom(L):
    """Sauna-opgieting: water op hete stenen, harde 'TSSSH' die uitsist; stenen knappen erin."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 3200), (1, 2600)], n), q=1.0) + 0.5 * hp(rng.normal(0, 1, n), 4000)
    x = norm(x) * env([(0, 0), (0.03, 1), (0.25, 0.6), (1, 0)], n)
    return norm(x + 0.3 * knetter(L, 18, 1500, 4000))

def zucht(L, pts):
    """Tevreden sauna-zucht als instrument: warme, licht hese zaag (twee lagen) waarvan het filter langzaam sluit."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.008 * np.sin(2 * np.pi * 4.5 * t))
    x = saw(phase(f)) + 0.6 * saw(phase(f * 1.006)) + 0.4 * np.sin(phase(f * 0.5))
    x = reso_stabiel(x, curve([(0, 1600), (0.4, 1200), (1, 500)], n), q=1.8) + 0.4 * lowpass(x, 800)
    x = x * (0.85 + 0.15 * norm(lowpass(rng.normal(0, 1, n), 40)))
    return norm(np.tanh(1.2 * norm(x))) * env([(0, 0), (0.12, 1), (0.6, 0.85), (1, 0)], n)

def saunowman():
    # tok van de houten emmer, een sis van stoom op de gloeiende stenen, dan één lange tevreden zucht die rustig omlaag zakt
    out = leeg(1.5)
    place(out, 0.55 * tik(520, 0.08), 0.00)
    place(out, 0.45 * stoom(0.45), 0.07)
    place(out, 1.0 * zucht(1.0, [(0, 330), (0.15, 360), (0.6, 280), (1, 220)]), 0.38)
    laag = leeg(1.5); place(laag, knerp(0.12, 0.6), 1.3); place(laag, 0.5 * ijs(1.0), 0.4)
    return eind(norm(out) + 0.12 * norm(laag), echo_d=0.08, g=0.24)

def yetibrul(L, pts):
    """Grote yeti-brul: ruwe zaag + blok-onderoctaaf met ruisrasp, twee resonanties, flinke vervorming."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))
    rasp = 0.7 + 0.3 * norm(lowpass(rng.normal(0, 1, n), 120))
    x = (saw(phase(f)) + 0.7 * np.sign(np.sin(phase(f * 0.5)))) * rasp
    x = reso_stabiel(x, curve([(0, 600), (0.4, 1300), (1, 800)], n), q=2.0) + 0.6 * lowpass(x, 600)
    return norm(np.tanh(2.0 * norm(x))) * env([(0, 0), (0.3, 1), (0.8, 0.9), (1, 0)], n)

def grinnik(f, L=0.16):
    """Eén lage, goedmoedige borst-'ho': korte zaagstoot met toonvalletje en een doffe borstklop."""
    n = int(L * SR)
    x = saw(phase(curve([(0, f * 1.12), (0.3, f), (1, f * 0.92)], n)))
    x = lowpass(x, 1300) * env([(0, 0), (0.1, 1), (0.5, 0.6), (1, 0)], n)
    return norm(norm(x) + 0.3 * stoot(60, L))

def yetitowel():
    # groot en gevaarlijk: een brul die aanzwelt en omhoog gaat... en dan een gemoedelijk "ho-ho-ho" (hij is vriendelijk);
    # stoom en knappende gloeiende stenen erachter
    out = leeg(2.0)
    place(out, 1.0 * yetibrul(0.95, [(0, 95), (0.45, 150), (0.8, 160), (1, 130)]), 0.00)
    for k, (t0, f) in enumerate(((1.05, 125), (1.25, 115), (1.45, 105))):
        place(out, (0.75 - 0.08 * k) * grinnik(f), t0)
    laag = leeg(2.0); place(laag, stoom(0.7), 1.0); place(laag, 0.6 * knetter(1.8, 14, 1200, 3500), 0.1)
    return eind(norm(out) + 0.15 * norm(laag), echo_d=0.1, g=0.26)

# ---------- Hoatzin-lijn: Stinkling -> Hoatoxin (Poison/Dark) ----------
def kwaak(L, rate_pts, reso_pts, ruis=0.2, jitter=0.08):
    """Hese hoatzin-kwaak: een trein van klikjes (raspende keel, geen stem) door twee resonanties, ruisrasp erbij."""
    n = int(L * SR)
    rate = curve(rate_pts, n) * (1 + jitter * rng.normal(0, 1, n).cumsum() / np.sqrt(n))
    ph = np.cumsum(rate) / SR
    klik = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    klik = np.convolve(klik, np.exp(-np.arange(40) / 6.0))[:n]
    x = klik + ruis * rng.normal(0, 1, n) * (0.5 + klik)
    rf = curve(reso_pts, n)
    x = reso_stabiel(x, rf, q=3.0) + 0.6 * reso_stabiel(x, rf * 2.1, q=4.0)
    return norm(np.tanh(1.5 * norm(x))) * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], n)

def stinkling():
    # lelijk kuiken: vier hese kwaakjes die steeds sneller en hoger worden, dan een piepend snakje (je vertrouwt hem niet)
    out = leeg(0.85)
    t0 = 0.0
    for k, (L, r, rf) in enumerate(((0.09, 70, 900), (0.08, 80, 1000), (0.07, 92, 1150), (0.07, 105, 1300))):
        place(out, (0.6 + 0.1 * k) * kwaak(L, [(0, r), (1, r * 1.1)], [(0, rf), (1, rf * 1.1)]), t0)
        t0 += [0.14, 0.12, 0.10, 0.09][k]
    place(out, 0.7 * ijsfluit(0.2, [(0, 1800), (0.6, 2700), (1, 2300)], q=10), 0.5)
    laag = leeg(0.85); place(laag, bubbels(0.7, dichtheid=12, lo=300, hi=800), 0.1)
    return eind(norm(out) + 0.1 * norm(laag), echo_d=0.06, g=0.2)

def gifsis(L):
    """Dreigende sis door het snavelmasker: ruisband die opzwelt, met een lichte ratel."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 2000), (1, 2900)], n), q=1.5)
    x = x * (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 19 * t)))
    return norm(x) * env([(0, 0), (0.8, 1), (1, 0.4)], n)

def zuur(L):
    """Poison: zuur dat bubbelt en sist (lage bellen + fijn gesis)."""
    n = int(L * SR)
    s = norm(hp(lowpass(rng.normal(0, 1, n), 5500), 3000)) * env([(0, 0), (0.2, 1), (1, 0)], n)
    return norm(bubbels(L, dichtheid=22, lo=200, hi=600) + 0.3 * s)

def hoatoxin():
    # pestmasker in aanval: sis zwelt aan, dan één lange, krakende kras die vertraagt en omlaag zakt; zuur borrelt na
    out = leeg(1.8)
    place(out, 0.5 * gifsis(0.45), 0.00)
    place(out, 1.0 * kwaak(1.05, [(0, 95), (0.3, 80), (1, 38)], [(0, 1400), (0.25, 1550), (1, 700)], ruis=0.25), 0.38)
    laag = leeg(1.8); place(laag, zuur(0.8), 0.95)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.09, g=0.25)

# ---------- Zandloper-lijn: Grainglass -> Brainglass -> Mainglass (Ground/Psychic) ----------
def zand(L, dichtheid=1400):
    """Ground: zand dat door de zandloper rinkelt (heel dichte, fijne korreltjes)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.1, 1) * burst(0.003, 2200, 6000, 0.0008), rng.uniform(0, L - 0.004))
    return norm(out) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], len(out))

def glastik(f, L=0.25):
    """Klop tegen glas: inharmonische boventonen, kort en helder (onder Nyquist gehouden)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, a, d in ((1, 1, 0.08), (2.32, 0.5, 0.05), (4.25, 0.25, 0.03)) if f * m < 6500)
    return x * np.minimum(1, t / 0.002)

def glasharmonica(L, pts, wieb=0.02):
    """Natte vinger over glas: zuivere sinus + derde harmonische, trage wiebel en zwelling (iets zit erin opgesloten)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + wieb * np.sin(2 * np.pi * 5.5 * t))
    ph = phase(f)
    x = np.sin(ph) + 0.3 * np.sin(3 * ph) + 0.12 * np.sin(5 * ph) * (f * 5 < 6500)
    return norm(x * (1 + 0.25 * np.sin(2 * np.pi * 3 * t))) * env([(0, 0), (0.3, 1), (0.75, 0.85), (1, 0)], n)

def grainglass():
    # zand rinkelt, twee klopjes van binnenuit tegen het glas, dan een wiebelende glastoon (op-neer-op): er zit iets in
    out = leeg(1.0)
    place(out, 0.8 * glastik(1500), 0.06)
    place(out, 0.75 * glastik(1350), 0.22)
    place(out, 1.0 * glasharmonica(0.55, [(0, 700), (0.3, 880), (0.6, 780), (1, 990)], 0.025), 0.38)
    laag = leeg(1.0); place(laag, zand(0.95), 0.0)
    return eind(norm(out) + 0.22 * norm(laag), echo_d=0.07, g=0.22)

def scherven(L=0.32):
    """Barst + springend glas: harde krak, dan een handvol losse glastikjes die kleiner worden."""
    out = leeg(L)
    place(out, burst(0.06, 1500, 6000, 0.012), 0.0)
    for k in range(6):
        place(out, (0.8 - 0.1 * k) * glastik(rng.uniform(1300, 1500), 0.15), 0.02 + k * 0.035 + rng.uniform(0, 0.015))
    return norm(out)

def vraag(L, pts):
    """'Hm?': een FM-toon met vragende buiging omhoog (glazig, geen stem)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n); ph = phase(f)
    idx = curve([(0, 2.5), (1, 0.8)], n)
    x = np.sin(ph + idx * np.sin(1.5 * ph)) * (1 + 0.15 * np.sin(2 * np.pi * 6 * t))
    return norm(lowpass(x, 3500)) * env([(0, 0), (0.15, 1), (0.8, 0.9), (1, 0)], n)

def uitroep(L=0.14):
    """'!': korte, harde steek (blokgolf met snelle toonval + tik)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 1250 * (1 + 0.6 * np.exp(-t / 0.01))
    x = lowpass(pulse(phase(f), 0.3), 3800) * np.exp(-t / 0.05)
    return norm(x + 0.5 * glastik(1600, L))

def brainglass():
    # het glas barst, zand stroomt eruit; een vragende toon omhoog ("?"), dan een felle steek ("!")
    out = leeg(1.35)
    place(out, 0.8 * scherven(), 0.00)
    place(out, 0.9 * vraag(0.5, [(0, 480), (0.5, 520), (1, 880)]), 0.3)
    place(out, 1.0 * uitroep(), 0.88)
    laag = leeg(1.35); place(laag, zand(1.25, 1900), 0.05); place(laag, 0.4 * psy_glans(0.9), 0.35)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.24)

def wervel(L):
    """Zandhoos: ruis door een resonantie die rondcirkelt (steeds sneller) + lage rommel."""
    n = int(L * SR); t = np.arange(n) / SR
    draai = np.cumsum(curve([(0, 2), (1, 7)], n)) / SR
    fr = 900 + 600 * np.sin(2 * np.pi * draai)
    x = norm(reso_stabiel(rng.normal(0, 1, n), fr, q=2.5)) + 0.5 * norm(lowpass(rng.normal(0, 1, n), 300))
    return norm(x) * env([(0, 0), (0.5, 1), (0.85, 0.9), (1, 0)], n)

def djinn(L, pts):
    """Djinn verschijnt: grote, glazige toon (zaag + kwint + glasboventoon), filter zwiept mee met de toon."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.008 * np.sin(2 * np.pi * 5 * t))
    x = saw(phase(f)) + 0.6 * saw(phase(f * 1.5 * 1.003)) + 0.5 * saw(phase(f * 0.5))
    x = reso_stabiel(x, np.clip(f * 3.2, 300, 3000), q=2.0) + 0.4 * lowpass(x, 900)
    x = norm(np.tanh(1.5 * norm(x))) + 0.35 * glasharmonica(L, [(0, pts[0][1] * 4), (1, pts[-1][1] * 4)], 0.01)
    return norm(x) * env([(0, 0), (0.1, 1), (0.75, 0.9), (1, 0)], n)

def mainglass():
    # een zandhoos zwelt aan, de djinn zwiept eruit (omhoog, zakt, nog hoger), daarna zakt het zand rinkelend neer
    out = leeg(2.1)
    place(out, 0.6 * wervel(0.75), 0.00)
    place(out, 1.0 * djinn(1.15, [(0, 165), (0.25, 330), (0.5, 247), (0.8, 370), (1, 330)]), 0.55)
    laag = leeg(2.1); place(laag, zand(0.6, 1600), 1.45); place(laag, 0.5 * psy_glans(1.2), 0.6)
    return eind(norm(out) + 0.22 * norm(laag), echo_d=0.12, g=0.28)

SOORTEN = [('sloshie', sloshie), ('saunowman', saunowman), ('yetitowel', yetitowel),
           ('stinkling', stinkling), ('hoatoxin', hoatoxin),
           ('grainglass', grainglass), ('brainglass', brainglass), ('mainglass', mainglass)]

# ======================= ronde 2: alles behalve Sloshie =======================
# Jordi: "ik vind alleen sloshie goed, Saunowman moet veel relaxter klinken, met een korte ow, alsof die gewoon aan het
# chillen is met wat gloeiende stenen. en yetitowel trekt dat helemaal naar het extreme. Stinkling moet een paar korte
# krgrghhrgh als een klein smerig vogeltje. Hoatoxin prima maar meer poison gebubbel. Grainglass moet eerst het geluid van
# snel lopend zand zijn en dan een kort geluidje daarna, dat zand wordt steeds aanweziger bij brainglass en mainglass.
# Brainglass is gewoon puur lopend zand en dan zon gloeilamp geluidje alsof die een idee heeft. Mainglass is een combi van
# lopend zand en wat genie geluids effecten, die mag best 3 sec duren"

def ow(L, pts, open_=(500, 1300), drive=1.1):
    """Relaxte 'ow' als instrument: warme zaag waarvan het filter even opengaat en weer dichtvalt (o -> w), lome wiebel."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 3.5 * t))
    x = saw(phase(f)) + 0.5 * saw(phase(f * 1.005)) + 0.5 * np.sin(phase(f * 0.5))
    lo, hi = open_
    x = reso_stabiel(x, curve([(0, lo), (0.3, hi), (1, lo * 0.7)], n), q=1.6) + 0.5 * lowpass(x, 600)
    return norm(np.tanh(drive * norm(x))) * env([(0, 0), (0.2, 1), (0.55, 0.85), (1, 0)], n)

def gloeistenen(L, sis=0.5):
    """Gloeiende stenen: zacht gesis (smal, niet de harde opgieting van r1) met af en toe een knapje."""
    n = int(L * SR); t = np.arange(n) / SR
    x = norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 3000.0), q=1.2)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * t))
    return norm(sis * x + 0.6 * knetter(L, 6, 1200, 3500)) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], n)

def saunowman2():
    # zacht sissende gloeistenen, één korte, lome "ow" omlaag: gewoon aan het chillen
    out = leeg(1.3)
    place(out, 1.0 * ow(0.55, [(0, 290), (0.3, 300), (1, 235)]), 0.15)
    laag = leeg(1.3); place(laag, gloeistenen(1.2), 0.0)
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.08, g=0.22)

def yetitowel2():
    # hetzelfde naar het extreme: een diepe, heel lange, lome "OOOOW" die ver wegzakt; stenen sissen en knappen volop
    out = leeg(2.4)
    place(out, 1.0 * ow(1.7, [(0, 150), (0.25, 165), (0.7, 120), (1, 95)], open_=(380, 1100), drive=1.5), 0.2)
    laag = leeg(2.4); place(laag, gloeistenen(2.3, sis=0.8), 0.0); place(laag, 0.5 * knetter(2.2, 16, 1200, 3500), 0.1)
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.11, g=0.26)

def krgrgh(L, f=650):
    """'krgrghhrgh': kort, nat ratelend keelgeluidje (lage gorgel-ratel van 30-40 Hz op een hese kwaakbron)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = kwaak(L, [(0, 120), (0.5, 140), (1, 110)], [(0, f), (0.5, f * 1.3), (1, f * 0.9)], ruis=0.35, jitter=0.2)
    gorgel = 0.35 + 0.65 * (np.sin(2 * np.pi * curve([(0, 32), (1, 40)], n).cumsum() / SR) > -0.2)
    return norm(lowpass(x * gorgel, 3500)) * env([(0, 0), (0.05, 1), (0.8, 0.8), (1, 0)], n)

def stinkling2():
    # een paar korte krgrghhrgh's van een klein smerig vogeltje, elk iets anders
    out = leeg(0.9)
    for t0, L, f, a in ((0.0, 0.2, 800, 0.8), (0.26, 0.15, 950, 0.7), (0.47, 0.26, 750, 1.0)):
        place(out, a * krgrgh(L, f), t0)
    laag = leeg(0.9); place(laag, bubbels(0.8, dichtheid=10, lo=300, hi=800), 0.05)
    return eind(norm(out) + 0.08 * norm(laag), echo_d=0.05, g=0.18)

def gifbubbel(L, dichtheid=40):
    """Poison: veel meer gebubbel dan r1: dichte bellen (laag en hoog) + 'plop'-knapjes van spattende bellen."""
    n = int(L * SR)
    b = bubbels(L, dichtheid=dichtheid, lo=150, hi=500) + 0.7 * bubbels(L, dichtheid=dichtheid // 2, lo=500, hi=1100)
    return norm(b) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], n)

def hoatoxin2():
    # zoals r1 (sis + lange krakende kras), maar het gif borrelt de hele cry door en blijft na
    out = leeg(2.0)
    place(out, 0.5 * gifsis(0.45), 0.00)
    place(out, 1.0 * kwaak(1.05, [(0, 95), (0.3, 80), (1, 38)], [(0, 1400), (0.25, 1550), (1, 700)], ruis=0.25), 0.38)
    laag = leeg(2.0); place(laag, gifbubbel(1.9), 0.05)
    return eind(norm(out) + 0.45 * norm(laag), echo_d=0.09, g=0.25)

def lopend_zand(L, sterkte=1.0):
    """Snel lopend zand: een gestage, droge 'sssh'-stroom (ruisband) met daarin dichte korreltjes, licht golvend."""
    n = int(L * SR); t = np.arange(n) / SR
    stroom = norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 2600.0), q=0.8)) * (0.85 + 0.15 * np.sin(2 * np.pi * 9 * t))
    korrels = zand(L, int(2200 * sterkte))
    return norm(0.7 * stroom + korrels) * env([(0, 0), (0.06, 1), (0.88, 1), (1, 0)], n)

def gloeilamp():
    """'Ik heb een idee': klikje van de schakelaar, dan een heldere 'ting' die even omhoog glanst."""
    out = leeg(0.6)
    place(out, 0.6 * tik(2200, 0.03), 0.0)
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = curve([(0, 1320), (0.08, 1760), (1, 1760)], n)
    ting = (np.sin(phase(f)) + 0.35 * np.sin(phase(f * 2)) + 0.15 * np.sin(phase(f * 3))) * np.exp(-t / 0.18) * np.minimum(1, t / 0.004)
    place(out, ting, 0.04)
    return norm(out)

def grainglass2():
    # eerst snel lopend zand, dan een kort glazig geluidje
    out = leeg(1.0)
    place(out, 1.0 * lopend_zand(0.6, 0.8), 0.0)
    place(out, 0.6 * glasharmonica(0.22, [(0, 880), (1, 1050)], 0.02), 0.6)
    return eind(out, echo_d=0.07, g=0.2)

def brainglass2():
    # puur lopend zand (meer aanwezig dan bij Grainglass), dan het gloeilampgeluidje
    out = leeg(1.4)
    place(out, 1.0 * lopend_zand(0.95, 1.2), 0.0)
    place(out, 0.7 * gloeilamp(), 0.9)
    return eind(out, echo_d=0.07, g=0.22)

def harpzwiep(L, f0, f1, stap=0.025):
    """Genie-effect: magische glissando van belletjes (zoals een harp/klokkenspel die omhoog veegt)."""
    out = leeg(L + 0.3); t0 = 0.0; k = 0
    toon = [1, 9/8, 5/4, 3/2, 5/3]
    while t0 < L:
        oct_ = f0 * (f1 / f0) ** (t0 / L)
        fr = oct_ * toon[k % 5]
        if fr * 2.76 < 6500:
            place(out, 0.8 * bel(fr, 0.3), t0)
        t0 += stap; k += 1
    return norm(out)

def poef(L=0.5):
    """Genie verschijnt: 'poef'-woesj (ruis die snel opengaat en wegblaast) met een lage plof."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 300), (0.2, 2200), (1, 600)], n), q=0.8)
    return norm(norm(x) * env([(0, 0), (0.12, 1), (1, 0)], n) + 0.4 * stoot(70, L))

def mainglass2():
    # ±3 s: zand loopt de hele tijd (het meest aanwezig van de lijn); een magische glissando omhoog, poef, de djinn
    # zweeft (wiebelende toon met zinderende glans), glissando omlaag terwijl het zand blijft lopen
    out = leeg(2.9)
    place(out, 0.8 * harpzwiep(0.55, 600, 1900), 0.25)
    place(out, 0.7 * poef(), 0.8)
    place(out, 0.75 * djinn(1.0, [(0, 220), (0.3, 330), (0.6, 294), (1, 330)]), 1.0)
    place(out, 0.6 * harpzwiep(0.5, 1900, 700), 1.95)
    laag = leeg(2.9); place(laag, lopend_zand(2.85, 1.4), 0.0); place(laag, 0.5 * psy_glans(1.6), 0.9)
    return eind(norm(out) + 0.6 * norm(laag), echo_d=0.12, g=0.26)

SOORTEN2 = [('saunowman', saunowman2), ('yetitowel', yetitowel2), ('stinkling', stinkling2), ('hoatoxin', hoatoxin2),
            ('grainglass', grainglass2), ('brainglass', brainglass2), ('mainglass', mainglass2)]

# ======================= ronde 3 =======================
# Jordi: "saunowman mag iets langer het gloei geluid, yetitowel ook, stinkling mag iets meer krgkrg keel geluid, iets minder
# vol, Grainglass iets minder hard zand en iets langer, de brainglass bliep is te mechanisch en niet genoeg tekenfilm oh ik
# heb een idee lightbulb. Mainglass bijna goed, maar je doet dezelfde uhhhhhuuuh als bij de meeste cries, dat is geen genie"

def saunowman3():
    # r2, maar de gloeistenen klinken langer door (voor en na de ow)
    out = leeg(1.9)
    place(out, 1.0 * ow(0.55, [(0, 290), (0.3, 300), (1, 235)]), 0.2)
    laag = leeg(1.9); place(laag, gloeistenen(1.85), 0.0)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.22)

def yetitowel3():
    # r2, maar de gloeistenen sissen en knappen langer door na de OOOOW
    out = leeg(3.0)
    place(out, 1.0 * ow(1.7, [(0, 150), (0.25, 165), (0.7, 120), (1, 95)], open_=(380, 1100), drive=1.5), 0.2)
    laag = leeg(3.0); place(laag, gloeistenen(2.95, sis=0.8), 0.0); place(laag, 0.5 * knetter(2.8, 16, 1200, 3500), 0.1)
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.11, g=0.26)

def krgkrg(L, f=1000, rate=(55, 70)):
    """Dunne keelratel: losse, droge klikjes die je apart hoort (krg-krg), weinig lijf (hoogdoorlaat), smalle resonantie."""
    n = int(L * SR)
    r = curve([(0, rate[0]), (0.5, rate[1]), (1, rate[0] * 0.9)], n) * (1 + 0.25 * rng.normal(0, 1, n).cumsum() / np.sqrt(n))
    klik = (np.diff(np.floor(np.cumsum(r) / SR), prepend=0) > 0).astype(float)
    klik = np.convolve(klik, rng.normal(0, 1, 30) * np.exp(-np.arange(30) / 5.0))[:n]
    x = reso_stabiel(klik, curve([(0, f), (0.5, f * 1.25), (1, f)], n), q=4.0) + 0.5 * reso_stabiel(klik, np.full(n, 2600.0), q=5.0)
    x = hp(x, 600)
    return norm(np.tanh(2.0 * norm(x))) * env([(0, 0), (0.04, 1), (0.8, 0.85), (1, 0)], n)

def stinkling3():
    # een paar korte, dunne krgkrg's: meer keelratel, minder vol dan r2
    out = leeg(0.9)
    for t0, L, f, a, rt in ((0.0, 0.17, 1000, 0.8, (50, 65)), (0.24, 0.13, 1150, 0.7, (60, 75)), (0.43, 0.24, 950, 1.0, (45, 60))):
        place(out, a * krgkrg(L, f, rt), t0)
    return eind(out, echo_d=0.05, g=0.15)

def grainglass3():
    # r2, maar het zand zachter en langer, dan hetzelfde korte glazige geluidje
    out = leeg(1.3)
    place(out, 0.5 * lopend_zand(0.85, 0.6), 0.0)
    place(out, 0.6 * glasharmonica(0.22, [(0, 880), (1, 1050)], 0.02), 0.82)
    return eind(out, echo_d=0.07, g=0.2)

def idee():
    """Tekenfilm-'oh, ik heb een idee!': slide-fluitje dat omhoog schiet, dan een warme 'pling' met vibrato en fonkeltjes."""
    out = leeg(1.0)
    n = int(0.16 * SR)
    sw = np.sin(phase(curve([(0, 700), (0.7, 1500), (1, 1600)], n))) * env([(0, 0), (0.2, 1), (1, 0.6)], n)
    place(out, 0.6 * sw, 0.0)
    n = int(0.75 * SR); t = np.arange(n) / SR
    f = 1568 * (1 + 0.012 * np.sin(2 * np.pi * 7 * t) * np.minimum(1, t / 0.15))
    ph = phase(f)
    pling = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * np.exp(-t / 0.3) * np.minimum(1, t / 0.006)
    place(out, pling, 0.15)
    for k, fr in enumerate((2093, 2349, 2637)):
        place(out, 0.3 * bel(fr, 0.25), 0.2 + 0.06 * k)
    return norm(out)

def brainglass3():
    # puur lopend zand, dan de tekenfilm-gloeilamp: "oh! ik heb een idee"
    out = leeg(1.8)
    place(out, 1.0 * lopend_zand(0.95, 1.2), 0.0)
    place(out, 0.8 * idee(), 0.9)
    return eind(out, echo_d=0.07, g=0.2)

def magiewolk(L, dichtheid=30):
    """Genie-magie in plaats van de djinn-toon: zinderende wolk hoge belletjes die rondwervelt (toonhoogte cirkelt)."""
    out = leeg(L + 0.3)
    for i in range(int(L * dichtheid)):
        t0 = i / dichtheid + rng.uniform(0, 0.02)
        fr = 1500 + 700 * np.sin(2 * np.pi * 1.6 * t0) + rng.uniform(-150, 150)
        place(out, rng.uniform(0.4, 1) * bel(fr, 0.3), t0)
    return norm(out[:int(L * SR)]) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], int(L * SR))

def mainglass3():
    # r2 zonder de djinn-toon: zand loopt de hele tijd; glissando omhoog, poef, rondwervelende magie, glissando omlaag
    out = leeg(2.9)
    place(out, 0.8 * harpzwiep(0.55, 600, 1900), 0.25)
    place(out, 0.7 * poef(), 0.8)
    place(out, 0.7 * magiewolk(1.0), 1.0)
    place(out, 0.7 * harpzwiep(0.5, 1900, 700), 1.95)
    laag = leeg(2.9); place(laag, lopend_zand(2.85, 1.4), 0.0)
    return eind(norm(out) + 0.6 * norm(laag), echo_d=0.12, g=0.26)

SOORTEN3 = [('saunowman', saunowman3), ('yetitowel', yetitowel3), ('stinkling', stinkling3),
            ('grainglass', grainglass3), ('brainglass', brainglass3), ('mainglass', mainglass3)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        # controle: geen piek die het hele bestand domineert (les reso_stabiel), zwaartepunt
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch4/r3')
