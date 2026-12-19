#!/usr/bin/env python3
"""Cries batch 2 (18 dec): Cuyby, Cuychu, Tillegs, Harvestilt, Kiskiddo, Princadee, Sunperor, Zapacha.

Aanpak van de goedgekeurde starters (docs/lessen/CRIES.md): het geluid van het echte dier overdreven nadoen,
per soort een eigen klankbron (geen gedeelde generator), synthetisch (geen stem, geen opnames, geen geknipte cries),
typelaag erachter die niet overheerst, liever iets te lang dan te kort.
Gebruik: python3 tools/grounded/fu_cries_batch2.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, tik
from fu_cries_starters import curve, phase, saw, hp, env, norm, burst, eind, reso_stabiel, stoot

rng = np.random.default_rng(23)

# ---------- Normal: cavialijn ----------
def wiek(L, f0, f1, f2, vib=0.0):
    """Cavia-'wheek': heldere fluit-gil die snel omhoog schiet en blijft hangen (sinus + FM-randje)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.25, f1), (0.8, f2), (1, f2 * 0.92)], n)
    f = f * (1 + vib * np.sin(2 * np.pi * 9 * t))
    ph = phase(f)
    x = np.sin(ph + 0.6 * np.sin(2 * ph)) + 0.25 * np.sin(2 * ph)
    return norm(x) * env([(0, 0), (0.08, 1), (0.75, 0.9), (1, 0)], n)

def cuyby():
    # "wiek-wiek-WIEEEK!": twee korte, dan een lange overdreven gil (cavia's piepen om eten)
    out = np.zeros(int(1.0 * SR))
    place(out, 0.7 * wiek(0.12, 900, 1500, 1600), 0.00)
    place(out, 0.75 * wiek(0.12, 950, 1600, 1700), 0.17)
    place(out, 1.0 * wiek(0.48, 1000, 1900, 2050, vib=0.025), 0.36)
    return eind(out, echo_d=0.06, g=0.2)

def rommel(L, f=38):
    """Cavia-'rumble': lage, tjirpende pulsreeks (het brommen van een cavia), geen toon maar ratel."""
    n = int(L * SR); t = np.arange(n) / SR
    pulsen = (np.sin(2 * np.pi * f * t) > 0.6).astype(float)
    x = lowpass(pulsen * np.sin(2 * np.pi * 180 * t), 900)
    return norm(x) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], n)

def hooi(L):
    """Hooiberg: droog geknisper van stro (korte, hoge ruisknispers, willekeurig)."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * 45)):
        place(out, rng.uniform(0.2, 1) * burst(0.025, 2500, 5500, 0.006), rng.uniform(0, L - 0.03))
    return norm(out)

def cuychu():
    # lager en langer: grommende rumble, dan een volle, lagere "WIEEEK" met wiebel; stro knispert erachter
    out = np.zeros(int(1.35 * SR))
    place(out, 0.55 * rommel(0.4, 34), 0.0)
    place(out, 0.7 * wiek(0.13, 700, 1150, 1200), 0.38)
    place(out, 1.0 * wiek(0.6, 750, 1400, 1500, vib=0.035), 0.56)
    place(out, 0.4 * rommel(0.3, 30), 1.0)
    return eind(norm(out) + 0.16 * hooi(1.35), echo_d=0.07, g=0.22)

# ---------- Bug: langpootmug -> hooiwagen ----------
def zoem(L, f_pts, slag_pts, wankel=0.0):
    """Insectenvleugels: smalle zoem (pulsgolf) met de vleugelslag als ongelijke AM."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(f_pts, n) * (1 + wankel * np.sin(2 * np.pi * 3.3 * t) + 0.5 * wankel * np.sin(2 * np.pi * 7.1 * t))
    ph = phase(f)
    x = (((ph / (2 * np.pi)) % 1) < 0.18).astype(float) - 0.18
    slag = phase(curve(slag_pts, n))
    am = 0.55 + 0.45 * np.abs(np.sin(slag / 2)) ** 3
    x = reso_stabiel(x * am, curve([(0, 1800), (1, 2600)], n), q=1.2) + 0.4 * x
    return norm(x)

def tillegs():
    # slungelige, bange langpootmug: wankele, dunne zoem die zenuwachtig omhoog bibbert, poten tikken, en hup weg
    out = np.zeros(int(1.1 * SR))
    z = zoem(0.95, [(0, 300), (0.4, 340), (0.7, 420), (1, 520)], [(0, 28), (1, 40)], wankel=0.06)
    place(out, z * env([(0, 0), (0.1, 0.7), (0.55, 0.8), (0.75, 1), (1, 0)], len(z)), 0.0)
    for t0 in (0.12, 0.2, 0.34, 0.41, 0.55):                  # knokige pootjes tikken
        place(out, 0.35 * tik(1300 + rng.uniform(-150, 150), 0.03), t0)
    m = int(0.14 * SR)                                         # "iep!" van schrik aan het eind
    pf = np.sin(phase(curve([(0, 900), (0.6, 1700), (1, 1600)], m))) * env([(0, 0), (0.15, 1), (1, 0)], m)
    place(out, 0.55 * pf, 0.86)
    return eind(out, echo_d=0.05, g=0.18)

def motor(L, f, puf=0.0):
    """Landbouwvoertuig: tuffende motor (ontstoken pulsjes op een lage toerental) met dieselrasp."""
    n = int(L * SR); t = np.arange(n) / SR
    ff = curve(f, n)
    ph = phase(ff)
    klop = np.exp(-((ph / (2 * np.pi)) % 1) * 7)                # elke omwenteling een plof
    x = klop * (saw(phase(ff * 6)) + 0.6 * rng.normal(0, 1, n) * puf)
    return norm(lowpass(x, 1400))

def harvestilt():
    # vreedzame boer-machine: motor slaat aan, zware zoem van de poten, stampende poten in de aarde, tevreden afslaan
    out = np.zeros(int(1.5 * SR))
    m = motor(1.4, [(0, 6), (0.15, 11), (0.7, 12), (1, 7)], puf=0.2)
    place(out, 0.8 * m * env([(0, 0), (0.08, 1), (0.85, 0.9), (1, 0)], len(m)), 0.0)
    z = zoem(1.1, [(0, 110), (0.3, 140), (0.8, 130), (1, 100)], [(0, 14), (1, 18)], wankel=0.02)
    place(out, 0.55 * z * env([(0, 0), (0.2, 1), (0.85, 0.8), (1, 0)], len(z)), 0.2)
    for i, t0 in enumerate((0.25, 0.5, 0.75, 1.0)):            # poten ploegen: doffe aardklap + kruimel
        place(out, 0.75 * stoot(55 - 3 * i, 0.18), t0)
        place(out, 0.25 * burst(0.12, 300, 1600, 0.04), t0 + 0.02)
    return eind(out, echo_d=0.08, g=0.2)

# ---------- Normal/Flying -> Fire/Flying -> Fire/Psychic: kiskadielijn ----------
def fluit(L, pts, scherp=1.2, trill=0.0, trate=30):
    """Vogelfluit: sinus met FM-randje (scherpte), optioneel een triller (snelle toon-AM)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + trill * np.sin(2 * np.pi * trate * t))
    ph = phase(f)
    x = np.sin(ph + scherp * np.sin(ph)) + 0.2 * np.sin(2 * ph)
    return norm(x) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)

def kiskiddo():
    # de grote kiskadie roept zijn eigen naam: "kis-ka-DEE!" (bien-te-veo); jong = iets piepiger
    out = np.zeros(int(1.0 * SR))
    place(out, 0.75 * fluit(0.1, [(0, 2300), (1, 1900)], scherp=1.5), 0.00)
    place(out, 0.8 * fluit(0.12, [(0, 2000), (1, 1700)], scherp=1.5), 0.15)
    place(out, 1.0 * fluit(0.42, [(0, 1500), (0.25, 2500), (0.7, 2350), (1, 1900)], scherp=1.1, trill=0.02, trate=18), 0.34)
    return eind(out, echo_d=0.06, g=0.2)

def knetter(L, dichtheid=40, lo=1500, hi=5000):
    """Fire: houtvuur-geknetter (losse, scherpe ruisknapjes), willekeurig."""
    out = np.zeros(int(L * SR))
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.2, 1) * burst(0.012, lo, hi, 0.003), rng.uniform(0, L - 0.015))
    return norm(out)

def vlam(L):
    """Fire: zachte 'woesj' van een opflakkerende vlam (ruis, filter veegt omhoog en terug)."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 400), (0.4, 1800), (1, 600)], n), q=0.8)
    return norm(x) * env([(0, 0), (0.35, 1), (1, 0)], n)

def princadee():
    # koningstiran: scherp, druk gekwetter "pip-pip-pip" dat overgaat in een lange triller "trrrrííí", vuur knettert erachter
    out = np.zeros(int(1.25 * SR))
    for i, t0 in enumerate((0.0, 0.09, 0.18)):
        place(out, 0.75 * fluit(0.06, [(0, 2600 + 100 * i), (1, 2200)], scherp=1.4), t0)
    tr = fluit(0.75, [(0, 1700), (0.3, 2200), (0.8, 2600), (1, 2300)], scherp=1.2, trill=0.07, trate=34)
    place(out, 1.0 * tr, 0.3)
    laag = np.zeros(len(out)); place(laag, vlam(0.7), 0.25)
    laag = norm(laag + 0.8 * knetter(1.25, 35))
    return eind(norm(out) + 0.3 * laag, echo_d=0.06, g=0.2)

def kras(L, pts, rasp=1.0):
    """Caracara-'karr': schorre, raspende kreet (blokgolf, ruis-AM, smalle middenband)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    ruis = lowpass(rng.normal(0, 1, n), 120)
    x = np.sign(np.sin(phase(f))) * (0.6 + 0.4 * rasp * norm(ruis)) + 0.5 * saw(phase(f * 1.5))
    x = reso_stabiel(x, curve([(0, 1100), (0.3, 1700), (1, 1000)], n), q=2.0) + 0.3 * x
    return norm(np.tanh(1.8 * norm(x))) * env([(0, 0), (0.05, 1), (0.6, 0.85), (1, 0)], n)

def zonneglans(L):
    """Psychic/zon: warm, langzaam zwevend akkoord (grondtoon, kwint, octaaf) met trage beving."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t * (1 + 0.004 * np.sin(2 * np.pi * 0.7 * t + k)))
            for k, (a, f) in enumerate(((1, 660), (0.7, 990), (0.5, 1320), (0.3, 1980))))
    x *= 1 + 0.25 * np.sin(2 * np.pi * 4.5 * t)
    return norm(x) * env([(0, 0), (0.25, 1), (0.8, 0.9), (1, 0)], n)

def sunperor():
    # Sapa Inca / bergcaracara: kop in de nek, schorre kakel-reeks "kra-kra-kra-KRAAAH", gloed van zon (Psychic/Fire) erachter
    out = np.zeros(int(1.75 * SR))
    for i, t0 in enumerate((0.0, 0.14, 0.28)):
        place(out, 0.7 * kras(0.11, [(0, 520 - 20 * i), (1, 430)]), t0)
    place(out, 1.0 * kras(0.85, [(0, 420), (0.15, 600), (0.6, 540), (1, 360)], rasp=1.2), 0.45)
    laag = np.zeros(len(out))
    place(laag, zonneglans(1.2), 0.4)
    place(laag, 0.5 * vlam(0.6), 0.45)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.09, g=0.25)

# ---------- Electric: viscacha ----------
def zap(L):
    """Electric: korte stroomstoot (zoemende 50 Hz-blokgolf met hoge ruisvonk)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 50 * t)) * np.sign(np.sin(2 * np.pi * 1450 * t)) * 0.5
    x += hp(rng.normal(0, 1, n), 2500) * 0.7
    return norm(x) * env([(0, 0), (0.05, 1), (0.4, 0.4), (1, 0)], n)

def kwiek(L, pts, hik=0.0):
    """Knaagdier-'kwiek': nasale, smalle pulsgolf door een resonantie die met de toon meeloopt (geen fluit),
    met een hikje (korte toonknik) in het midden."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 - hik * np.exp(-((t / L - 0.45) ** 2) / 0.003))
    ph = phase(f)
    x = (((ph / (2 * np.pi)) % 1) < 0.25).astype(float) - 0.25
    x = reso_stabiel(x, f * 2.2, q=4) + 0.3 * x
    return norm(x) * env([(0, 0), (0.05, 1), (0.6, 0.9), (1, 0)], n)

def zapacha():
    # viscacha's alarmroep: korte, nasale "kwiek!"-piepjes, schattig en alert, laatste lang met een hikje; vonkjes ertussen
    out = np.zeros(int(1.0 * SR))
    place(out, 0.8 * kwiek(0.09, [(0, 900), (0.4, 1250), (1, 1000)]), 0.0)
    place(out, 0.8 * kwiek(0.09, [(0, 950), (0.4, 1300), (1, 1050)]), 0.15)
    place(out, 1.0 * kwiek(0.45, [(0, 850), (0.25, 1400), (0.7, 1300), (1, 950)], hik=0.12), 0.33)
    laag = np.zeros(len(out))
    for t0 in (0.1, 0.26, 0.5, 0.74):
        place(laag, rng.uniform(0.6, 1) * zap(0.07), t0)
    return eind(norm(out) + 0.28 * norm(laag), echo_d=0.06, g=0.2)

SOORTEN = [('cuyby', cuyby), ('cuychu', cuychu), ('tillegs', tillegs), ('harvestilt', harvestilt),
           ('kiskiddo', kiskiddo), ('princadee', princadee), ('sunperor', sunperor), ('zapacha', zapacha)]

# ======================= ronde 2: elk een eigen melodie =======================
# Jordi over r1: "op zich prima, maar ze maken bijna allemaal dezelfde melodie?" (zes van de acht: kort-kort-LANG omhoog).
# Nu per soort een eigen ritme en toonverloop. Kiskiddo houdt "kis-ka-DEE" (de echte roep), Tillegs en Harvestilt blijven r1.

def cuyby2():
    # één doorlopende gil die in drie traptreden omhoog springt: "wieee-EEE-IEEEK!" (opgewonden cavia)
    n = int(0.85 * SR); t = np.arange(n) / SR
    f = curve([(0, 950), (0.08, 1350), (0.3, 1380), (0.36, 1650), (0.6, 1680), (0.66, 2000), (0.9, 2050), (1, 1850)], n)
    f = f * (1 + 0.02 * np.sin(2 * np.pi * 10 * t))
    ph = phase(f)
    x = np.sin(ph + 0.6 * np.sin(2 * ph)) + 0.25 * np.sin(2 * ph)
    x = norm(x) * env([(0, 0), (0.05, 0.8), (0.33, 0.75), (0.37, 0.95), (0.63, 0.9), (0.67, 1), (0.92, 0.9), (1, 0)], n)
    return eind(x, echo_d=0.06, g=0.2)

def cuychu2():
    # zware cavia: rumble, dan één lange gil die hoog inzet en langzaam omlaag zakt (moe, vol), rumble eronder door
    out = np.zeros(int(1.45 * SR))
    place(out, 0.55 * rommel(0.35, 34), 0.0)
    n = int(0.85 * SR); t = np.arange(n) / SR
    f = curve([(0, 900), (0.1, 1500), (0.3, 1450), (0.75, 1050), (1, 800)], n) * (1 + 0.035 * np.sin(2 * np.pi * 7 * t))
    ph = phase(f)
    g = norm(np.sin(ph + 0.8 * np.sin(2 * ph)) + 0.3 * np.sin(2 * ph)) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)
    place(out, g, 0.3)
    place(out, 0.35 * rommel(0.7, 30), 0.65)
    return eind(norm(out) + 0.16 * hooi(1.45), echo_d=0.07, g=0.22)

def princadee2():
    # omgekeerd: eerst een lange, felle triller die van hoog omlaag duikt (als een duikvlucht naar een insect), dan twee harde "pip! pip!"
    out = np.zeros(int(1.2 * SR))
    tr = fluit(0.65, [(0, 3000), (0.3, 2700), (0.8, 1800), (1, 1600)], scherp=1.2, trill=0.08, trate=30)
    place(out, tr, 0.0)
    place(out, 0.9 * fluit(0.07, [(0, 2200), (1, 2700)], scherp=1.4), 0.72)
    place(out, 1.0 * fluit(0.08, [(0, 2300), (1, 2900)], scherp=1.4), 0.86)
    laag = np.zeros(len(out)); place(laag, vlam(0.7), 0.1)
    laag = norm(laag + 0.8 * knetter(1.2, 35))
    return eind(norm(out) + 0.3 * laag, echo_d=0.06, g=0.2)

def sunperor2():
    # bergcaracara gooit de kop in de nek: één lange, doorlopende ratel-kakel ("krrrrraaaaaaa") die als een boog
    # omhoog gaat en zakt, het ratelen vertraagt naar het eind; zonnegloed en vlam erachter
    n = int(1.4 * SR); t = np.arange(n) / SR
    k = kras(1.4, [(0, 380), (0.3, 560), (0.55, 600), (1, 330)], rasp=1.2)
    rate = curve([(0, 16), (0.6, 12), (1, 6)], n)
    puls = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(rate) / SR)) ** 2
    out = np.zeros(int(1.75 * SR))
    place(out, k * puls, 0.0)
    laag = np.zeros(len(out)); place(laag, zonneglans(1.4), 0.15); place(laag, 0.5 * vlam(0.6), 0.1)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.09, g=0.25)

def zapacha2():
    # alarm: eerst één scherpe, lange "KWIEEEK" die omlaag valt, dan een snel struikelend "kwi-kwi-kwi" steeds lager (wegrennen)
    out = np.zeros(int(1.05 * SR))
    place(out, 1.0 * kwiek(0.38, [(0, 1500), (0.15, 1600), (1, 900)]), 0.0)
    for i, t0 in enumerate((0.48, 0.58, 0.68, 0.78)):
        place(out, (0.8 - 0.1 * i) * kwiek(0.06, [(0, 1200 - 80 * i), (1, 1000 - 80 * i)]), t0)
    laag = np.zeros(len(out))
    for t0 in (0.05, 0.3, 0.55, 0.75):
        place(laag, rng.uniform(0.6, 1) * zap(0.07), t0)
    return eind(norm(out) + 0.28 * norm(laag), echo_d=0.06, g=0.2)

SOORTEN2 = [('cuyby', cuyby2), ('cuychu', cuychu2), ('princadee', princadee2), ('sunperor', sunperor2), ('zapacha', zapacha2)]

# ======================= ronde 3: Cuyby en Cuychu minder vogel =======================
# Jordi over r2: "allemaal prima, al vind ik cuyby en cuychu iets teveel als vogels klinken".
# Oorzaak: schone sinus+FM-fluit = vogel. Nu een knaagdier-piep: zaag met ruwe ondertoon (halve toon, period doubling = 'schurend'),
# vaste nasale resonantie ("ie") in plaats van een fluit die meeloopt, en kleine haperingen in de toon. Melodie van r2 blijft.
def piep_knaag(f, n, nasaal=2300, ruw=0.45, drive=1.5):
    t = np.arange(n) / SR
    jitter = 1 + 0.012 * lowpass(rng.normal(0, 1, n), 25) / 0.05
    ff = f * jitter
    ph = phase(ff)
    x = saw(ph) + ruw * saw(ph / 2) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t))   # ruwe ondertoon die aan- en uitgaat
    x = reso_stabiel(x, np.full(n, nasaal), q=3) + 0.5 * reso_stabiel(x, ff * 1.0, q=2) + 0.15 * x
    return norm(np.tanh(drive * norm(x)))

def cuyby3():
    n = int(0.85 * SR); t = np.arange(n) / SR
    f = curve([(0, 950), (0.08, 1350), (0.3, 1380), (0.36, 1650), (0.6, 1680), (0.66, 2000), (0.9, 2050), (1, 1850)], n)
    x = piep_knaag(f, n, 2600)
    x = x * env([(0, 0), (0.05, 0.8), (0.33, 0.75), (0.37, 0.95), (0.63, 0.9), (0.67, 1), (0.92, 0.9), (1, 0)], n)
    return eind(x, echo_d=0.06, g=0.2)

def cuychu3():
    out = np.zeros(int(1.45 * SR))
    place(out, 0.55 * rommel(0.35, 34), 0.0)
    n = int(0.85 * SR)
    f = curve([(0, 900), (0.1, 1500), (0.3, 1450), (0.75, 1050), (1, 800)], n)
    g = piep_knaag(f, n, 2000) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)
    place(out, g, 0.3)
    place(out, 0.35 * rommel(0.7, 30), 0.65)
    return eind(norm(out) + 0.16 * hooi(1.45), echo_d=0.07, g=0.22)

SOORTEN3 = [('cuyby', cuyby3), ('cuychu', cuychu3)]

# ======================= ronde 4: Cuyby kleiner =======================
# Jordi over r3: "cuyby is wat té voor een early route knaagdier". Zelfde knaagdier-piep, maar kleiner:
# korter (0,55 i.p.v. 0,85 s), twee kleine treetjes i.p.v. drie grote sprongen, minder ruwe ondertoon en vervorming, zachter einde.
def cuyby4():
    n = int(0.55 * SR)
    f = curve([(0, 1000), (0.1, 1250), (0.45, 1280), (0.52, 1450), (0.88, 1480), (1, 1350)], n)
    x = piep_knaag(f, n, 2500, ruw=0.2, drive=1.1)
    x = x * env([(0, 0), (0.07, 0.8), (0.48, 0.75), (0.53, 0.9), (0.85, 0.8), (1, 0)], n)
    return eind(x, echo_d=0.05, g=0.15)

SOORTEN4 = [('cuyby', cuyby4)]

# ======================= ronde 5: Cuyby meer cavia, korter =======================
# Jordi over r4: "het klinkt nog niet genoeg als een cavia he, mag nog korter".
# Echte cavia-'wheek': begint laag en glijdt steil omhoog ("oe-ìèk"), houdt dan kort de hoge toon vast en knakt
# een fractie omlaag; meestal twee keer kort achter elkaar. Geen traptreden meer, geen fluit-triller.
def wheek(L, lo, hi):
    n = int(L * SR)
    f = curve([(0, lo), (0.35, hi * 0.97), (0.5, hi), (0.85, hi * 0.98), (1, hi * 0.88)], n)
    x = piep_knaag(f, n, 2400, ruw=0.15, drive=1.2)
    adem = burst(L, 1500, 4000, L / 4) * 0.12                  # klein beetje lucht bij de aanzet
    return norm(x + adem) * env([(0, 0), (0.12, 0.85), (0.45, 1), (0.85, 0.9), (1, 0)], n)

def cuyby5():
    out = np.zeros(int(0.42 * SR))
    place(out, 0.75 * wheek(0.13, 650, 1500), 0.0)
    place(out, 1.0 * wheek(0.2, 700, 1650), 0.17)
    return eind(out, echo_d=0.05, g=0.15)

SOORTEN5 = [('cuyby', cuyby5)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch2/r5')
