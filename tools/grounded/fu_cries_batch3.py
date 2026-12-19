#!/usr/bin/env python3
"""Cries batch 3 (19 dec): Hummlet, Soulibri, Picapau, Picaraio, Pupoodle, Purrpillar, Lanymph, Bootoo.

Volgende acht in NAMEN.md na batch 2. Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): het geluid van het
echte dier overdreven nadoen, per soort een eigen klankbron EN een eigen ritme/toonverloop, synthetisch (geen stem,
geen opnames, geen geknipte cries), typelaag erachter die niet overheerst; vroege soorten kort en klein.
Gebruik: python3 tools/grounded/fu_cries_batch3.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, tik
from fu_cries_starters import curve, phase, saw, hp, env, norm, burst, eind, reso_stabiel, bel

rng = np.random.default_rng(57)

# ---------- bandbegrensde oscillatoren ----------
# Een kale zaag/blokgolf vouwt bij 13379 Hz boven 6,7 kHz terug (zigzaglijnen in het spectrogram = vals gesis).
# Deze tellen alleen boventonen op die onder de grens blijven.
GRENS = 6000.0

def bl_saw(ph, f, kmax=60):
    x = np.zeros_like(ph)
    for k in range(1, kmax + 1):
        m = (k * f) < GRENS
        if not m.any():
            break
        x += np.where(m, np.sin(k * ph) / k, 0.0)
    return x * 0.6

def bl_sq(ph, f, kmax=61):
    x = np.zeros_like(ph)
    for k in range(1, kmax + 1, 2):
        m = (k * f) < GRENS
        if not m.any():
            break
        x += np.where(m, np.sin(k * ph) / k, 0.0)
    return x

def piep_knaag(f, n, nasaal=2300, ruw=0.45, drive=1.5):
    """Knaagdier/pup-piep uit batch 2, maar met bandbegrensde zaag."""
    t = np.arange(n) / SR
    ff = f * (1 + 0.012 * lowpass(rng.normal(0, 1, n), 25) / 0.05)
    ph = phase(ff)
    x = bl_saw(ph, ff) + ruw * bl_saw(ph / 2, ff / 2) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t))
    x = reso_stabiel(x, np.full(n, nasaal), q=3) + 0.5 * reso_stabiel(x, ff * 1.0, q=2) + 0.15 * x
    return norm(lowpass(np.tanh(drive * norm(x)), 4500))

# ---------- Flying -> Ghost/Flying: kolibrielijn ----------
def vleugelzoem(L, f_pts, am=0.0):
    """Kolibrievleugels: het echte gezoem (de 'hum' van hummingbird): lage, luchtige toon + ruis, snelle slag-AM."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(f_pts, n)
    ph = phase(f)
    x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    lucht = reso_stabiel(rng.normal(0, 1, n), f * 6, q=1.0)
    x = norm(x) + 0.5 * norm(lucht)
    x *= 1 - am * (0.5 + 0.5 * np.sin(phase(f / 2)))
    return norm(lowpass(x, 2500))

def tsip(L, f0, f1):
    """Kolibrie-'tsip': heel kort, hoog, droog tikje-piepje (snelle FM-veeg omlaag)."""
    n = int(L * SR)
    ph = phase(curve([(0, f0), (1, f1)], n))
    x = np.sin(ph + 0.3 * np.sin(ph))
    return norm(x) * env([(0, 0), (0.08, 1), (0.4, 0.6), (1, 0)], n)

def hummlet():
    # klein vogeltje: vleugelzoem zwelt aan (komt aanvliegen), dan een snel struikelend "tsi-tsi-tsi-tsip" dat zakt
    out = np.zeros(int(0.75 * SR))
    z = vleugelzoem(0.7, [(0, 70), (0.4, 85), (1, 80)], am=0.5)
    place(out, 0.45 * z * env([(0, 0), (0.35, 1), (0.75, 0.7), (1, 0)], len(z)), 0.0)
    for i, t0 in enumerate((0.2, 0.27, 0.33, 0.41)):
        place(out, (0.75 + 0.08 * i) * tsip(0.045, 4200 - 250 * i, 3300 - 250 * i), t0)
    return eind(out, echo_d=0.05, g=0.15)

def geestfluit(L, pts, wob=0.03, rate=5.0):
    """Ghost: holle, ijle fluit (sinus + octaaf eronder zacht) met trage golvende toon, aanzwellend als een zucht."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + wob * np.sin(2 * np.pi * rate * t) * curve([(0, 0.3), (1, 1)], n))
    ph = phase(f)
    x = np.sin(ph) + 0.35 * np.sin(ph / 2) + 0.15 * np.sin(3 * ph)
    return norm(x) * env([(0, 0), (0.3, 1), (0.7, 0.85), (1, 0)], n)

def kwetter_kolibrie(L, f, rate=22):
    """Kolibrie-'zang': krakerig, zoemend gekwetter (snelle reeks piepjes met een zoemrand)."""
    n = int(L * SR); t = np.arange(n) / SR
    ff = curve(f, n) * (1 + 0.12 * np.tanh(4 * np.sin(2 * np.pi * rate * t)))
    ph = phase(ff)
    x = np.sin(ph + 0.5 * np.sin(ph))
    gate = 0.4 + 0.6 * (np.sin(2 * np.pi * rate * t) > -0.3)
    return norm(x * gate) * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], n)

def soulibri():
    # geest-kolibrie: krakerig kolibriegekwetter, dat overgaat in één lange, ijle spookfluit die golvend omlaag zweeft;
    # vleugelzoem blijft eronder hangen (hij zweeft stil in de lucht)
    L = 1.5; out = np.zeros(int(L * SR))
    place(out, 0.7 * kwetter_kolibrie(0.35, [(0, 3000), (1, 3600)]), 0.0)
    place(out, 1.0 * geestfluit(1.05, [(0, 2600), (0.2, 2300), (0.7, 1500), (1, 1100)], wob=0.04, rate=4.5), 0.3)
    z = vleugelzoem(L, [(0, 75), (1, 65)], am=0.6)
    laag = z * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], len(z))
    return eind(norm(out) + 0.3 * laag, echo_d=0.11, g=0.3)

# ---------- Electric/Flying: spechtlijn ----------
def klop(fr=1100, L=0.04):
    """Snavel op hout: tik + korte holle resonantie van de boom."""
    n = int(L * SR); t = np.arange(n) / SR
    return tik(fr, L) + 0.5 * np.sin(2 * np.pi * fr * 0.45 * t) * np.exp(-t / 0.012)

def roffel(L, start_rate, eind_rate, fr=1100):
    """Specht-roffel: reeks kloppen die versnelt of vertraagt."""
    out = np.zeros(int(L * SR)); t = 0.0; i = 0
    while t < L - 0.04:
        place(out, (0.7 + 0.3 * rng.uniform()) * klop(fr * (1 + 0.03 * rng.uniform(-1, 1))), t)
        r = start_rate + (eind_rate - start_rate) * t / L
        t += 1 / r; i += 1
    return norm(out)

def vonk(L=0.05):
    """Electric: knetterende vonk (hoge ruis-knal met zoemrand)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = hp(rng.normal(0, 1, n), 2500) + 0.6 * bl_sq(2 * np.pi * 1200 * t, np.full(n, 1200.0))
    return norm(x) * np.exp(-t / (L / 4))

def kiew(L, pts):
    """Spechtroep: schel, nasaal 'kiew!' (zaag + pulsgolf door een smalle neus-resonantie), geen ronde fluit."""
    n = int(L * SR)
    f = curve(pts, n); ph = phase(f)
    x = bl_saw(ph, f) + 0.5 * bl_sq(ph, f)
    x = reso_stabiel(x, np.full(n, 2400.0), q=3) + 0.6 * reso_stabiel(x, f * 2, q=2) + 0.15 * x
    return norm(lowpass(np.tanh(1.4 * norm(x)), 4500)) * env([(0, 0), (0.06, 1), (0.6, 0.85), (1, 0)], n)

def picapau():
    # roffel op een boom (snel, versnellend), elke klop met een vonkje, dan één schelle "kie-EW!" die omhoog knikt
    out = np.zeros(int(1.05 * SR))
    place(out, 0.7 * roffel(0.45, 16, 26), 0.0)
    laag = np.zeros(len(out))
    for t0 in (0.05, 0.17, 0.28, 0.38):
        place(laag, rng.uniform(0.6, 1) * vonk(), t0)
    place(out, 1.0 * kiew(0.38, [(0, 1100), (0.3, 1700), (0.6, 1800), (1, 1450)]), 0.55)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.06, g=0.2)

def donderslag(L=0.5):
    """Electric: korte donderklap (scherpe krak, dan lage rommel die wegrolt)."""
    n = int(L * SR); t = np.arange(n) / SR
    krak = hp(rng.normal(0, 1, n), 1500) * np.exp(-t / 0.02)
    rommel = lowpass(rng.normal(0, 1, n), 250) * np.exp(-t / 0.18) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
    return norm(krak + 1.6 * norm(rommel))

def picaraio():
    # grote specht: lachende spechtroep "kie-ke-ke-ke-ke" die steeds lager tuimelt (spechten 'lachen' echt zo),
    # afgesloten met een donderslag; trage roffel op de achtergrond
    L = 1.6; out = np.zeros(int(L * SR))
    tijden = (0.0, 0.16, 0.29, 0.41, 0.52, 0.63)
    for i, t0 in enumerate(tijden):
        Lk = 0.2 if i == 0 else 0.09
        f0 = 1500 - 110 * i
        place(out, (1.0 if i == 0 else 0.85) * kiew(Lk, [(0, f0 * 0.8), (0.3, f0), (1, f0 * 0.85)]), t0)
    place(out, 0.9 * donderslag(0.7), 0.85)
    laag = np.zeros(len(out))
    place(laag, roffel(0.6, 20, 12, fr=800), 0.0)
    for t0 in (0.82, 0.9, 1.0):
        place(laag, vonk(0.06), t0)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.25)

# ---------- Bug/Normal -> Bug/Fairy -> Bug/Fairy: poedel-mot-lijn ----------
def yip(L, pts):
    """Puppy-'yip': hoge, schelle blafje (knaagdierpiep-bron, maar breder, met korte blaf-aanzet)."""
    n = int(L * SR)
    f = curve(pts, n)
    x = piep_knaag(f, n, nasaal=1800, ruw=0.35, drive=1.8)
    aanzet = burst(L, 600, 3000, L / 6) * 0.35
    return norm(x + aanzet) * env([(0, 0), (0.05, 1), (0.35, 0.8), (1, 0)], n)

def knabbel(L, dichtheid=22):
    """Rups eet een blad: droge knabbeltikjes, onregelmatig."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * burst(0.02, 1800, 4500, 0.004), rng.uniform(0, L - 0.02))
    return norm(out)

def pupoodle():
    # poedel-rupsje: één schel "yip!" van een poedelpup, dan een klein jankend piepje dat wiebelend wegzakt; knabbelt erachter
    out = np.zeros(int(0.7 * SR))
    place(out, 1.0 * yip(0.13, [(0, 1100), (0.3, 1500), (1, 1200)]), 0.0)
    n = int(0.38 * SR); t = np.arange(n) / SR
    f = curve([(0, 1400), (0.4, 1250), (1, 950)], n) * (1 + 0.04 * np.sin(2 * np.pi * 8 * t))
    jank = piep_knaag(f, n, nasaal=2200, ruw=0.1, drive=1.1) * env([(0, 0), (0.15, 0.7), (0.6, 0.55), (1, 0)], n)
    place(out, 0.7 * jank, 0.2)
    return eind(norm(out) + 0.15 * knabbel(0.7), echo_d=0.05, g=0.15)

def spinnen(L, rate=26, f=60):
    """Kattenspinnen: lage ratel (snelle pulsen op een brommende grondtoon), in- en uitademen wisselen."""
    n = int(L * SR); t = np.arange(n) / SR
    adem = 0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 1.6 * t))
    puls = np.exp(-((rate * t) % 1) * 6)
    x = puls * (bl_saw(phase(np.full(n, f)), np.full(n, f)) + 0.5 * lowpass(rng.normal(0, 1, n), 600))
    return norm(lowpass(x * adem, 900))

def trill_kat(L, pts):
    """Katten-'trill' (brrrp?): rollende, rijzende piep (zaag met snelle AM-roll), vraagtoon omhoog."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = bl_saw(phase(f), f) * (0.5 + 0.5 * np.sin(2 * np.pi * 30 * t))
    x = reso_stabiel(x, f * 2.5, q=2.5) + 0.3 * lowpass(x, 2000)
    return norm(x) * env([(0, 0), (0.15, 1), (0.8, 0.9), (1, 0)], n)

def pluis(L, dichtheid=60):
    """Harige rups: zacht, heel fijn geritsel van pluis (zachte, korte hoge ruisjes)."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.1, 0.5) * burst(0.03, 3000, 6000, 0.01), rng.uniform(0, L - 0.03))
    return norm(out)

def purrpillar():
    # 'purr'-rups: doorlopend spinnen (mysterieus, laag), dat eindigt in een rollend vraagtrilletje "brrrp?" omhoog;
    # pluis ritselt en een paar feeënbelletjes (Fairy) heel zacht
    L = 1.25; out = np.zeros(int(L * SR))
    s = spinnen(1.15)
    place(out, 1.0 * s * env([(0, 0), (0.15, 1), (0.75, 0.9), (1, 0)], len(s)), 0.0)
    place(out, 0.8 * trill_kat(0.35, [(0, 380), (0.6, 560), (1, 640)]), 0.82)
    laag = 0.6 * pluis(L)
    for t0 in (0.3, 0.95, 1.05):
        place(laag, 0.5 * bel(rng.uniform(2200, 2800), 0.3), t0)
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.07, g=0.2)

def fladder(L, rate=11):
    """Motvleugels: zacht, papierachtig fladderen (ruisstootjes op de vleugelslag), wat onregelmatig."""
    n = int(L * SR); t = np.arange(n) / SR
    slag = np.abs(np.sin(np.pi * rate * t * (1 + 0.08 * np.sin(2 * np.pi * 0.9 * t)))) ** 4
    x = reso_stabiel(rng.normal(0, 1, n), np.full(n, 1100.0), q=0.8) * slag
    return norm(x)

def jank_huil(L, pts):
    """Hondenhuil 'awooo' zonder stem: zachte zaag door een resonantie die met de toon meeloopt (open->dicht),
    vibrato dat groeit."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + curve([(0, 0), (0.4, 0.006), (1, 0.02)], n) * np.sin(2 * np.pi * 6 * t))
    ph = phase(f)
    x = bl_saw(ph, f) * 0.8 + np.sin(ph) + 0.3 * np.sin(2 * ph)
    x = reso_stabiel(x, curve([(0, 700), (0.3, 1500), (1, 900)], n), q=1.8) + 0.5 * np.sin(ph)
    return norm(x) * env([(0, 0), (0.2, 1), (0.75, 0.85), (1, 0)], n)

def lanymph():
    # cryptid-mot: zacht fladderen zwelt aan uit het niets, daaruit één lange, ijle poedel-huil die stijgt en weer zakt
    # ("aaw-ooooo"), feeënstof dwarrelt erachter
    L = 1.9; out = np.zeros(int(L * SR))
    fl = fladder(L)
    place(out, 0.4 * fl * env([(0, 0), (0.25, 1), (0.5, 0.5), (1, 0.3)], len(fl)), 0.0)
    place(out, 1.0 * jank_huil(1.3, [(0, 520), (0.25, 860), (0.55, 900), (1, 640)]), 0.4)
    laag = np.zeros(len(out))
    for _ in range(12):
        place(laag, rng.uniform(0.3, 0.8) * bel(rng.uniform(2000, 3000), 0.3), rng.uniform(0.3, 1.5))
    return eind(norm(out) + 0.15 * norm(laag), echo_d=0.1, g=0.28)

# ---------- Ghost/Normal: Bootoo (great potoo) ----------
def bwaar(L, pts):
    """Great potoo: rauwe, keelachtige 'BWAAARR' (lage blokgolf met harde ruisrasp, sterk vervormd), een brul, geen fluit."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.02 * lowpass(rng.normal(0, 1, n), 30) / 0.05)
    rasp = 0.55 + 0.45 * norm(lowpass(rng.normal(0, 1, n), 160))
    x = (bl_sq(phase(f), f) + 0.7 * bl_saw(phase(f * 1.01), f * 1.01)) * rasp
    x = reso_stabiel(x, curve([(0, 600), (0.2, 1100), (1, 500)], n), q=2.2) + 0.4 * lowpass(x, 900)
    return norm(lowpass(np.tanh(2.2 * norm(x)), 4000)) * env([(0, 0), (0.04, 1), (0.5, 0.85), (1, 0)], n)

def bootoo():
    # stil, en dan opeens: één harde, rauwe potoo-brul die zakt (de echte roep is berucht eng), met een ijle,
    # dalende spookfluit erachteraan die blijft hangen (Ghost)
    L = 1.7; out = np.zeros(int(L * SR))
    place(out, 1.0 * bwaar(0.75, [(0, 240), (0.15, 300), (0.6, 230), (1, 150)]), 0.05)
    place(out, 0.4 * geestfluit(0.9, [(0, 900), (0.4, 760), (1, 560)], wob=0.02, rate=4), 0.7)
    return eind(out, echo_d=0.13, g=0.32)

SOORTEN = [('hummlet', hummlet), ('soulibri', soulibri), ('picapau', picapau), ('picaraio', picaraio),
           ('pupoodle', pupoodle), ('purrpillar', purrpillar), ('lanymph', lanymph), ('bootoo', bootoo)]

# ======================= ronde 2 =======================
# Jordi over r1: "wat is dat gebrom bij hummlet en soulibri? Soulibri mag iets langer ook qua cry. Picapau en Picaraio super
# cool idee, maar zou grappig zijn om de cries qua vorm iets meer op pikachu en raichu te laten lijken, maar wel met het
# soundfont dat je nu doet. Pupoodle moet lekker cozy klinken alsof die een beetje aan het schuifelen is met die dikke vacht,
# purrpillar ook, maar net ietsje kruiperiger en viezer. Lanymph mag echt een lange cry, wat meer fairy cryptid achtig, maar
# uitbouwend uit de huidige basis. Bootoo mag nog iets mysterieuzer/ghost achtiger, iets hoger en iets minder luid"

def vleugelruis(L, rate=45):
    """Kolibrievleugels zonder gebrom: luchtig, hoog geruis dat snel trilt (geen lage toon meer)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), np.full(n, 2600.0), q=0.9)
    x *= 0.55 + 0.45 * np.abs(np.sin(np.pi * rate * t))
    return norm(hp(x, 1200))

def hummlet2():
    out = np.zeros(int(0.75 * SR))
    z = vleugelruis(0.7)
    place(out, 0.3 * z * env([(0, 0), (0.35, 1), (0.75, 0.6), (1, 0)], len(z)), 0.0)
    for i, t0 in enumerate((0.2, 0.27, 0.33, 0.41)):
        place(out, (0.75 + 0.08 * i) * tsip(0.045, 4200 - 250 * i, 3300 - 250 * i), t0)
    return eind(out, echo_d=0.05, g=0.15)

def soulibri2():
    # zelfde opbouw als r1, langer: gekwetter, spookfluit zweeft in twee golven omlaag, ijle nagalm; vleugelruis i.p.v. gebrom
    L = 2.3; out = np.zeros(int(L * SR))
    place(out, 0.7 * kwetter_kolibrie(0.45, [(0, 3000), (1, 3600)]), 0.0)
    place(out, 1.0 * geestfluit(1.7, [(0, 2600), (0.15, 2300), (0.4, 1900), (0.55, 2050), (0.85, 1350), (1, 1050)], wob=0.04, rate=4.5), 0.38)
    z = vleugelruis(L)
    laag = z * env([(0, 0), (0.1, 1), (0.85, 0.6), (1, 0)], len(z))
    return eind(norm(out) + 0.2 * laag, echo_d=0.12, g=0.32)

def picapau2():
    # vorm van Pikachu ("pi-ka-CHUUU!"): twee korte lettergrepen, dan een lange die omhoog buigt en zakt;
    # zelfde klank (schelle spechtroep), korte roffel vooraf en vonkjes
    out = np.zeros(int(1.15 * SR))
    place(out, 0.5 * roffel(0.22, 22, 28), 0.0)
    place(out, 0.85 * kiew(0.09, [(0, 1700), (1, 1900)]), 0.26)          # pi
    place(out, 0.85 * kiew(0.09, [(0, 1500), (1, 1400)]), 0.38)          # ka
    place(out, 1.0 * kiew(0.5, [(0, 1300), (0.25, 1900), (0.55, 1850), (1, 1200)]), 0.5)   # CHUUU
    laag = np.zeros(len(out))
    for t0 in (0.27, 0.39, 0.55, 0.8):
        place(laag, rng.uniform(0.6, 1) * vonk(), t0)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.06, g=0.2)

def picaraio2():
    # vorm van Raichu ("rai-CHUUU"): één korte, zware lettergreep, dan een lange die hoog inzet en ver omlaag zakt;
    # lager en ruwer dan Picapau, donderslag als slot, trage roffel erachter
    L = 1.7; out = np.zeros(int(L * SR))
    place(out, 0.9 * kiew(0.16, [(0, 900), (0.4, 1250), (1, 1100)]), 0.0)                # rai
    place(out, 1.0 * kiew(0.75, [(0, 1100), (0.2, 1550), (0.45, 1450), (1, 750)]), 0.2)  # CHUUU
    place(out, 0.75 * donderslag(0.7), 0.95)
    laag = np.zeros(len(out))
    place(laag, roffel(0.5, 18, 12, fr=800), 0.0)
    for t0 in (0.05, 0.3, 0.6, 0.95):
        place(laag, vonk(0.06), t0)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.25)

def vacht(L, stappen, zacht=1.0):
    """Schuifelen met een dikke vacht: zachte, warme ruiszwiepjes (laag-midden) op elke schuifelstap."""
    out = np.zeros(int(L * SR))
    for t0 in stappen:
        m = int(0.16 * SR)
        x = reso_stabiel(rng.normal(0, 1, m), curve([(0, 500), (0.5, 900), (1, 450)], m), q=0.7)
        place(out, rng.uniform(0.7, 1) * norm(lowpass(x, 1800 * zacht)) * env([(0, 0), (0.4, 1), (1, 0)], m), t0)
    return norm(out)

def warme_yip(L, pts):
    """Zachter, warmer blafje dan r1 (lagere neus-resonantie, minder vervorming, afgerond)."""
    n = int(L * SR)
    x = piep_knaag(curve(pts, n), n, nasaal=1300, ruw=0.2, drive=1.0)
    return norm(lowpass(x, 2500)) * env([(0, 0), (0.1, 1), (0.45, 0.8), (1, 0)], n)

def pupoodle2():
    # cozy: schuifelt in zijn dikke vacht (zachte zwiepjes), een warm, zacht "yip" en een tevreden, dalend piepje
    out = np.zeros(int(0.95 * SR))
    place(out, 0.55 * vacht(0.95, (0.0, 0.17, 0.34, 0.62, 0.78)), 0.0)
    place(out, 0.9 * warme_yip(0.14, [(0, 900), (0.35, 1200), (1, 1000)]), 0.22)
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = curve([(0, 1100), (0.4, 1000), (1, 800)], n) * (1 + 0.03 * np.sin(2 * np.pi * 7 * t))
    tevreden = piep_knaag(f, n, nasaal=1400, ruw=0.05, drive=0.9)
    place(out, 0.6 * lowpass(tevreden, 2200) * env([(0, 0), (0.2, 0.8), (0.6, 0.6), (1, 0)], n), 0.42)
    return eind(out, echo_d=0.05, g=0.12)

def slijm(L, dichtheid=9):
    """Vies: natte, kleverige smakjes (korte resonantie die snel omlaag glijdt + nat ruisje)."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        m = int(rng.uniform(0.05, 0.09) * SR); f0 = rng.uniform(500, 900)
        s_ = reso_stabiel(rng.normal(0, 1, m), curve([(0, f0), (1, f0 * 0.4)], m), q=6)
        place(out, rng.uniform(0.4, 1) * norm(s_) * env([(0, 0), (0.1, 1), (1, 0)], m), rng.uniform(0, L - 0.1))
    return norm(out)

def purrpillar2():
    # als Pupoodle schuifelend in een dikke vacht, maar kruiperiger en viezer: het spinnen is korrelig en ongelijk,
    # trage kruipende schuifelstappen, natte smakjes; het vraagtrilletje glijdt sluw omhoog en weer omlaag
    L = 1.5; out = np.zeros(int(L * SR))
    s_ = spinnen(1.35, rate=22, f=52)
    korrel = 0.7 + 0.3 * norm(lowpass(rng.normal(0, 1, len(s_)), 12))
    s_ = norm(np.tanh(2.0 * s_ * korrel))
    place(out, 0.9 * s_ * env([(0, 0), (0.15, 1), (0.75, 0.9), (1, 0)], len(s_)), 0.0)
    place(out, 0.5 * vacht(L, (0.05, 0.35, 0.65, 0.95, 1.25), zacht=0.7), 0.0)
    place(out, 0.75 * trill_kat(0.42, [(0, 360), (0.45, 560), (0.75, 600), (1, 450)]), 0.95)
    laag = 0.7 * slijm(L) + 0.3 * pluis(L)
    for t0 in (0.4, 1.15):
        place(laag, 0.35 * bel(rng.uniform(2000, 2500), 0.3), t0)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.07, g=0.2)

def lanymph2():
    # uitgebouwd uit r1: zelfde fladderen en poedelhuil, nu lang: de huil stijgt, zakt en roept een tweede keer hoger;
    # daarna antwoordt een verre, ijle echo van de huil (cryptid in de mist) en dwarrelt feeënstof omlaag (Fairy)
    L = 3.4; out = np.zeros(int(L * SR))
    fl = fladder(L)
    place(out, 0.4 * fl * env([(0, 0), (0.12, 1), (0.3, 0.5), (0.8, 0.4), (1, 0)], len(fl)), 0.0)
    place(out, 1.0 * jank_huil(1.3, [(0, 520), (0.25, 860), (0.55, 900), (1, 640)]), 0.4)
    place(out, 0.9 * jank_huil(1.0, [(0, 640), (0.3, 1000), (0.6, 1050), (1, 820)]), 1.55)
    ver = lowpass(jank_huil(1.0, [(0, 700), (0.35, 1150), (1, 900)]), 1400)
    ver = ver * (0.8 + 0.2 * np.sin(2 * np.pi * 5.5 * np.arange(len(ver)) / SR))
    place(out, 0.35 * ver, 2.35)
    laag = np.zeros(len(out))
    for i in range(14):                                       # feeënstof dwarrelt omlaag
        place(laag, 0.7 * bel(3000 - 110 * i, 0.4), 0.5 + 0.17 * i)
    for _ in range(10):
        place(laag, rng.uniform(0.2, 0.5) * bel(rng.uniform(2200, 3200), 0.3), rng.uniform(0.3, 3.0))
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.13, g=0.33)

def bootoo2():
    # mysterieuzer en hoger, minder luid: ijle spookfluit zweeft vooraf aan, dan de potoo-roep hoger en minder
    # vervormd (meer klaaglijk dan brul), en de spookfluit neemt het over en zakt weg in een lange galm
    L = 2.2; out = np.zeros(int(L * SR))
    place(out, 0.35 * geestfluit(0.5, [(0, 700), (1, 900)], wob=0.03, rate=3.5), 0.0)
    n = int(0.75 * SR); t = np.arange(n) / SR
    f = curve([(0, 330), (0.15, 420), (0.6, 360), (1, 250)], n)
    rasp = 0.75 + 0.25 * norm(lowpass(rng.normal(0, 1, n), 140))
    x = (bl_sq(phase(f), f) + 0.6 * bl_saw(phase(f * 1.01), f * 1.01)) * rasp
    x = reso_stabiel(x, curve([(0, 800), (0.25, 1300), (1, 700)], n), q=2.0) + 0.3 * lowpass(x, 900)
    roep = norm(lowpass(np.tanh(1.3 * norm(x)), 3500)) * env([(0, 0), (0.12, 1), (0.55, 0.8), (1, 0)], n)
    place(out, 0.85 * roep, 0.35)
    place(out, 0.55 * geestfluit(1.2, [(0, 1000), (0.4, 850), (1, 600)], wob=0.03, rate=4), 0.95)
    return eind(out, echo_d=0.16, g=0.38) * 0.6                 # minder luid

SOORTEN2 = [('hummlet', hummlet2), ('soulibri', soulibri2), ('picapau', picapau2), ('picaraio', picaraio2),
            ('pupoodle', pupoodle2), ('purrpillar', purrpillar2), ('lanymph', lanymph2), ('bootoo', bootoo2)]

# ======================= ronde 3 =======================
# Jordi over r2: "purrpillar moet die kreet aan het einde weg, dat moet gewoon viezig gerommel alleen zijn, picapau en raio
# zijn minder goed, de goede dingen die je deed zijn weg en hoor er nog steeds geen pikachu of raichu in"
# Spechten: terug naar de r1-basis (volle versnellende roffel met vonken; lach-ketting en donder), en de Pikachu/Raichu-vorm
# herkenbaarder: medeklinkers (p-klikje, k-klik, 'tsj'-sis) en de klinkers i / a / oe als bewegend filter op de spechtklank.

def lettergreep(L, pts, klinker, mk=None, mk_luid=0.6):
    """Spechtklank (zaag + puls) door één resonantie die de klinker volgt (i hoog, a open, oe dicht); medeklinker vooraf:
    'p' = droog klikje, 'k' = harde klik, 'tsj' = korte hoge sis, 'r' = rollende aanzet."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n); ph = phase(f)
    x = bl_saw(ph, f) + 0.5 * bl_sq(ph, f)
    if mk == 'r':
        x *= 1 - 0.7 * (t < 0.07) * (0.5 + 0.5 * np.sin(2 * np.pi * 45 * t))
    x = reso_stabiel(x, curve(klinker, n), q=3.0) + 0.5 * reso_stabiel(x, f * 2, q=2) + 0.12 * x
    x = norm(lowpass(np.tanh(1.4 * norm(x)), 4500)) * env([(0, 0), (0.05, 1), (0.6, 0.85), (1, 0)], n)
    m = int(0.05 * SR)
    if mk == 'p':
        pre = burst(0.02, 800, 3000, 0.003)
    elif mk == 'k':
        pre = burst(0.03, 1200, 4500, 0.005) + 0.5 * tik(1800, 0.03)
    elif mk == 'tsj':
        pre = burst(0.08, 3000, 6000, 0.03)
    else:
        pre = None
    if pre is not None:
        uit = np.zeros(len(pre) + n)
        place(uit, mk_luid * norm(pre), 0.0)
        place(uit, x, len(pre) / SR * 0.6)
        return norm(uit)
    return x

I, A, OE = 2500, 1300, 750

def picapau3():
    # r1: volle versnellende roffel met een vonkje op elke paar kloppen; dan "pi-ka-CHUUU!" (Pikachu-vorm):
    # pi kort en hoog, ka kort met harde k, CHUUU met tsj-sis die omhoog buigt en weer zakt
    out = np.zeros(int(1.45 * SR))
    place(out, 0.7 * roffel(0.45, 16, 26), 0.0)
    laag = np.zeros(len(out))
    for t0 in (0.05, 0.17, 0.28, 0.38, 0.6, 0.95):
        place(laag, rng.uniform(0.6, 1) * vonk(), t0)
    place(out, 0.85 * lettergreep(0.1, [(0, 1600), (1, 1750)], [(0, I), (1, I)], 'p'), 0.52)
    place(out, 0.85 * lettergreep(0.1, [(0, 1450), (1, 1400)], [(0, A), (1, A)], 'k'), 0.66)
    place(out, 1.0 * lettergreep(0.55, [(0, 1350), (0.3, 1900), (0.55, 1850), (1, 1250)],
                                 [(0, 1100), (0.3, OE), (1, OE)], 'tsj'), 0.8)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.06, g=0.2)

def picaraio3():
    # "rai-CHUUUU" (Raichu-vorm): rollende r en een a die naar i glijdt, dan een lange, lagere CHUU met tsj-sis die hoog inzet
    # en ver zakt; de CHUU breekt uit in de lachende "ke-ke-ke-ke" van r1 die omlaag tuimelt, donderslag als slot;
    # trage roffel en vonken erachter zoals in r1
    L = 2.2; out = np.zeros(int(L * SR))
    place(out, 0.9 * lettergreep(0.22, [(0, 950), (0.5, 1250), (1, 1150)], [(0, A), (1, I)], 'r'), 0.0)
    place(out, 1.0 * lettergreep(0.6, [(0, 1150), (0.2, 1550), (0.5, 1400), (1, 1000)], [(0, 1100), (0.25, OE), (1, OE)], 'tsj'), 0.24)
    for i, t0 in enumerate((0.9, 1.01, 1.12, 1.23)):
        f0 = 1150 - 100 * i
        place(out, 0.75 * kiew(0.09, [(0, f0 * 0.8), (0.3, f0), (1, f0 * 0.85)]), t0)
    place(out, 0.85 * donderslag(0.7), 1.4)
    laag = np.zeros(len(out))
    place(laag, roffel(0.6, 20, 12, fr=800), 0.0)
    for t0 in (0.3, 0.6, 1.0, 1.38, 1.45, 1.55):
        place(laag, vonk(0.06), t0)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.25)

def purrpillar3():
    # r2 zonder de kreet aan het eind: alleen viezig gerommel (korrelig spinnen, kruipende schuifelstappen, natte smakjes)
    L = 1.5; out = np.zeros(int(L * SR))
    s_ = spinnen(1.4, rate=22, f=52)
    korrel = 0.7 + 0.3 * norm(lowpass(rng.normal(0, 1, len(s_)), 12))
    s_ = norm(np.tanh(2.0 * s_ * korrel))
    place(out, 1.0 * s_ * env([(0, 0), (0.12, 1), (0.8, 0.9), (1, 0)], len(s_)), 0.0)
    place(out, 0.5 * vacht(L, (0.05, 0.35, 0.65, 0.95, 1.25), zacht=0.7), 0.0)
    laag = 0.7 * slijm(L) + 0.3 * pluis(L)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.07, g=0.2)

SOORTEN3 = [('picapau', picapau3), ('picaraio', picaraio3), ('purrpillar', purrpillar3)]

# ======================= ronde 4: vorm gemeten op de echte cries =======================
# Jordi: "ben je maar wat aan het doen met picapau en raio of ben je het echt aan het baseren op de chu's?" / "ja dat was het
# hele idee". r2/r3 waren gebaseerd op de anime-stem uit het geheugen. Nu gemeten op sound/direct_sound_samples/cries/
# pikachu.wav en raichu.wav (sterkste toon per 20 ms; alleen de vorm overgenomen, niets geknipt of gestapeld).
# Pikachu (0,78 s): lage zoem glijdt snel omhoog 120->300 Hz (0,1 s) -> hoge piek ~900-1060 (0,12 s) -> dipje 760->460->620
#   (0,1 s) -> lang, snel rondtollend getril tot het eind (elke ~0,08 s 630->370->270->320), zakt langzaam weg.
# Raichu (1,12 s): vaste hoge toon ~1160 Hz met lichte beving (0,55 s) -> ruisige ruwe brul met een zwervende klankkleur
#   570->1500->700->1080 Hz (0,4 s) -> lagere zoem die wegebt (0,15 s).

def specht_lijn(pts, L, wah=2400.0, q=3.0, vib=0.0, vrate=7.0):
    """Doorlopende spechtklank (zelfde bron als kiew) op een vrij toonverloop."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + vib * np.sin(2 * np.pi * vrate * t))
    ph = phase(f)
    x = bl_saw(ph, f) + 0.5 * bl_sq(ph, f)
    w = wah if not np.isscalar(wah) else np.full(n, wah)
    x = reso_stabiel(x, w, q=q) + 0.6 * reso_stabiel(x, f * 2, q=2) + 0.15 * x
    return norm(lowpass(np.tanh(1.4 * norm(x)), 4500))

def picapau4():
    # r1: versnellende roffel met vonkjes vooraf; dan de Pikachu-vorm (x1,5 omhoog, in de spechtklank)
    out = np.zeros(int(1.35 * SR)); t0 = 0.42
    place(out, 0.65 * roffel(0.4, 16, 26), 0.0)
    L = 0.8; n = int(L * SR)
    # toonverloop: glijder, piek, dipje, dan het rondtollende getril
    pts = [(0, 180), (0.12, 450), (0.15, 1000), (0.22, 1400), (0.28, 1200), (0.32, 700), (0.37, 930)]
    cyc = [945, 555, 405, 480]                                    # 630/370/270/320 x1,5
    k = 0.4
    while k < 1.0:
        for j, c in enumerate(cyc):
            pts.append((min(k + j * 0.025, 1.0), c * (1 - 0.15 * (k - 0.4))))
        k += 0.1
    pts = sorted(dict(pts).items())
    x = specht_lijn(pts, L, wah=2400.0)
    x *= env([(0, 0), (0.04, 0.8), (0.15, 1), (0.4, 0.95), (0.8, 0.7), (1, 0)], n)
    place(out, x, t0)
    laag = np.zeros(len(out))
    for tv in (0.05, 0.17, 0.28, 0.36, t0 + 0.12, t0 + 0.45, t0 + 0.65):
        place(laag, rng.uniform(0.6, 1) * vonk(), tv)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.06, g=0.2)

def picaraio4():
    # Raichu-vorm, lager (x0,8): lange vaste spechtkreet met beving, dan een ruisige ruwe brul met zwervende klankkleur
    # (met de donderslag uit r1 op de overgang), dan de lagere uitloop als de lachende "ke-ke-ke" van r1;
    # trage roffel en vonken erachter zoals in r1
    L = 1.75; out = np.zeros(int(L * SR)); t0 = 0.1
    held = specht_lijn([(0, 800), (0.1, 930), (0.9, 920), (1, 900)], 0.55, wah=2200.0, vib=0.012, vrate=8)
    place(out, 1.0 * held * env([(0, 0), (0.05, 1), (0.9, 0.95), (1, 0.6)], len(held)), t0)
    n = int(0.45 * SR); tt = np.arange(n) / SR
    band = curve([(0, 460), (0.2, 1200), (0.45, 560), (0.7, 860), (1, 700)], n)
    ruis = reso_stabiel(rng.normal(0, 1, n), band, q=2.5)
    buzz = bl_saw(phase(np.full(n, 110.0)), np.full(n, 110.0))
    brul = norm(norm(ruis) + 0.5 * reso_stabiel(buzz, band, q=2)) * env([(0, 0), (0.05, 1), (0.8, 0.85), (1, 0.4)], n)
    place(out, 0.9 * brul, t0 + 0.55)
    place(out, 0.55 * donderslag(0.6), t0 + 0.55)
    for i, tv in enumerate((t0 + 1.0, t0 + 1.08, t0 + 1.16)):
        f0 = 900 - 110 * i
        place(out, 0.6 * kiew(0.07, [(0, f0 * 0.8), (0.3, f0), (1, f0 * 0.85)]), tv)
    laag = np.zeros(len(out))
    place(laag, roffel(0.5, 20, 12, fr=800), 0.0)
    for tv in (0.2, 0.45, t0 + 0.55, t0 + 0.62, t0 + 0.75):
        place(laag, vonk(0.06), tv)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.08, g=0.25)

SOORTEN4 = [('picapau', picapau4), ('picaraio', picaraio4)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch3/r4')
