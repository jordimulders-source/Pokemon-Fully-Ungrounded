#!/usr/bin/env python3
"""Cries batch 5 (19 dec): Globsnail, Clionice, Cryomet, Chiselcub, Mosaguar, Gumfish, Blobble.

Volgende in NAMEN.md na batch 3 (Jordi: "Tijd voor de volgende groep cries"); drie volledige lijnen.
Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): het geluid van de inspiratie overdreven nadoen, per soort
een eigen klankbron EN een eigen ritme/toonverloop, synthetisch (geen stem, geen opnames, geen geknipte cries),
typelaag erachter die niet overheerst; vroege soorten kort en klein, evoluties groter, de lijn deelt een motief.
Gebruik: python3 tools/grounded/fu_cries_batch5.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, tik, knock
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel, stoot, bel
from fu_cries_batch3 import bl_saw
from fu_cries_legendaries import bubbels

rng = np.random.default_rng(91)

def leeg(L):
    return np.zeros(int(L * SR))

def klik(f, L=0.05, decay=0.01):
    """Zoals knock(), maar de 2,7x-boventoon alleen als die onder 6 kHz blijft (anders vouwt hij terug)."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = f * (1 + 0.6 * np.exp(-t / 0.004))
    x = np.sin(phase(fr)) * np.exp(-t / decay)
    if 2.7 * f < 6000:
        x += 0.3 * np.sin(2 * np.pi * 2.7 * f * t) * np.exp(-t / (decay / 2))
    return x

# ---------- Sneeuwbolslak-lijn: Globsnail (Ice) -> Clionice (Ice) -> Cryomet (Ice/Cosmic) ----------
# Lijnmotief: "zingend ijs" (het echte geluid van bevroren meren: dalende laser-achtige 'piuuw'-chirps).
def ijszang(L, f0, f1, tau, helder=0.25):
    """Zingend ijs: dispersieve chirp, toon valt exponentieel van f0 naar f1 ('piuuw'), met een zachte boventoon."""
    n = int(L * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / tau)
    x = np.sin(phase(f)) + helder * np.sin(phase(f * 2)) * (f * 2 < 6000)
    return x * env([(0, 0), (0.02, 1), (0.4, 0.7), (1, 0)], n)

def ijsecho(x, d=0.07, g=0.45, k=4):
    """Ijs-echo's: elke echo doffer (zoals een chirp die over het meer wegrolt)."""
    out = np.concatenate([x, np.zeros(int(d * SR * k))]); y = x.copy()
    for i in range(1, k + 1):
        y = lowpass(y, 3000 / i)
        place(out, (g ** i) * y, d * i)
    return out

def slijm(L, pts):
    """Slak die zich uitrekt: nat 'sjlurp' = ruis door een meebewegende resonantie + kleine natte klikjes."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve(pts, n), q=4.0))
    kl = leeg(L)
    for _ in range(int(L * 60)):
        place(kl, rng.uniform(0.2, 1) * knock(rng.uniform(500, 1100), L=0.015, decay=0.002), rng.uniform(0, L - 0.02))
    return norm(x + 0.5 * norm(kl)) * env([(0, 0), (0.3, 1), (0.8, 0.7), (1, 0)], n)

def sneeuwglobe(L, dichtheid=40):
    """Geschudde sneeuwglobe: fijn gerinkel van vlokjes tegen het glas, gedempt door het water erin."""
    out = leeg(L + 0.2)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.2, 1) * bel(rng.uniform(2200, 3400), 0.12), rng.uniform(0, L))
    out = lowpass(out[:int(L * SR)], 3800)
    return norm(out) * env([(0, 0), (0.15, 1), (0.6, 0.6), (1, 0)], int(L * SR))

def globsnail():
    # klein en vroeg: slakje rekt zich nat uit, twee kleine ijs-piuw's (de tweede hoger), dan schudt de sneeuwglobe even na
    out = leeg(0.95)
    place(out, 0.6 * slijm(0.26, [(0, 450), (1, 950)]), 0.00)
    place(out, 0.9 * ijszang(0.16, 2600, 900, 0.05), 0.24)
    place(out, 1.0 * ijszang(0.2, 3100, 1000, 0.06), 0.40)
    laag = leeg(0.95); place(laag, sneeuwglobe(0.4), 0.52)
    return eind(norm(out) + 0.35 * norm(laag), echo_d=0.05, g=0.18)

def zwemslag(L=0.16, f=(350, 800)):
    """Clione-vleugelslag onder water: zachte 'wfoeh' (ruis door een resonantie die omhoog veegt), laag gefilterd."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, f[0]), (1, f[1])], n), q=2.5)
    return norm(lowpass(x, 1500)) * env([(0, 0), (0.35, 1), (1, 0)], n)

def binnenstorm(L):
    """Chaotische sneeuwstorm ín de bol: gierende wind (resonantie zwiept onregelmatig) die gedempt klinkt door glas."""
    n = int(L * SR)
    fr = 700 + 500 * norm(lowpass(rng.normal(0, 1, n), 6)) + 200 * np.sin(2 * np.pi * 3.0 * np.arange(n) / SR)
    x = reso_stabiel(rng.normal(0, 1, n), np.abs(fr) + 250, q=6.0)
    return norm(lowpass(x, 2200)) * env([(0, 0), (0.25, 1), (0.75, 0.8), (1, 0)], n)

def barst(L=0.22):
    """Glas/ijs dat barst: harde krak + een paar springende scherfjes."""
    out = leeg(L)
    place(out, burst(0.03, 1500, 5500, 0.006), 0.0)
    place(out, 0.8 * klik(2900, L=0.05, decay=0.01), 0.0)
    for i in range(5):
        place(out, rng.uniform(0.2, 0.5) * klik(rng.uniform(2400, 3600), L=0.03, decay=0.004), 0.03 + i * 0.03 + rng.uniform(0, 0.015))
    return norm(out)

def clionice():
    # vier regelmatige zwemslagen; op elke slag een ijs-piuw die steeds hoger inzet; dan barst de bol en raast de storm erin
    out = leeg(1.65)
    for k in range(4):
        t0 = k * 0.19
        place(out, 0.55 * zwemslag(), t0)
        place(out, 0.85 * ijszang(0.2, 1900 + 350 * k, 700 + 80 * k, 0.06), t0 + 0.06)
    place(out, 0.9 * barst(), 0.82)
    place(out, 0.75 * binnenstorm(0.75), 0.86)
    laag = leeg(1.65); place(laag, sneeuwglobe(0.7, dichtheid=60), 0.9)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.07, g=0.22)

def komeet(L):
    """Komeet die nadert: ruisstaart die aanzwelt, resonantie veegt omhoog (dopplergevoel), knapperend ijs erin."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 300), (0.8, 1800), (1, 2600)], n), q=1.6)
    x = norm(x) + 0.4 * norm(lowpass(rng.normal(0, 1, n), 250))
    return norm(x) * env([(0, 0), (0.7, 0.8), (0.95, 1), (1, 0.6)], n)

def schotsen(L, dichtheid=9):
    """IJsschotsen die tegen elkaar schuren: trage, krakende kreunen (klikjestrein ±25-45 Hz door een lage resonantie)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid / 3) + 1):
        b = rng.uniform(0.2, 0.45); m = int(b * SR)
        rate = curve([(0, rng.uniform(25, 35)), (1, rng.uniform(35, 50))], m)
        ph = np.cumsum(rate) / SR
        kl = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
        kl = np.convolve(kl, np.exp(-np.arange(60) / 8.0))[:m]
        y = reso_stabiel(kl + 0.1 * rng.normal(0, 1, m), np.full(m, rng.uniform(250, 450)), q=4.0)
        place(out, norm(y) * env([(0, 0), (0.3, 1), (1, 0)], m), rng.uniform(0, max(0.01, L - b)))
    return norm(out)

def kosmos(L, dichtheid=10):
    """Cosmic: ver, ijl gefonkel (hoge belletjes, zacht)."""
    out = leeg(L + 0.6)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * bel(rng.uniform(1600, 2600), 0.6), rng.uniform(0, L))
    return norm(out[:int(L * SR)])

def cryomet():
    # komeet zwelt aan en de kern ontploft; daarna de grote, sinistere ijs-piuw's (twee lagen een tritonus uit elkaar)
    # die ver wegrollen, schotsen kreunen eronder; helemaal aan het eind klinkt nog één klein Globsnail-piuwtje (tragisch)
    out = leeg(3.0)
    place(out, 0.6 * komeet(0.8), 0.00)
    place(out, 0.9 * stoot(55, 0.3), 0.78)
    place(out, 0.7 * barst(0.3), 0.78)
    groot = ijszang(0.9, 2200, 160, 0.22, helder=0.4) + 0.6 * ijszang(0.9, 2200 / 1.414, 113, 0.22, helder=0.4)
    place(out, 1.0 * ijsecho(norm(groot), d=0.11, g=0.5, k=4), 0.85)
    place(out, 0.18 * ijszang(0.16, 2600, 900, 0.05), 2.55)
    laag = leeg(3.0); place(laag, schotsen(2.1), 0.8); place(laag, 0.6 * kosmos(2.0), 0.9)
    return eind(norm(out) + 0.28 * norm(laag), echo_d=0.1, g=0.25)

# ---------- Steenmozaïek-jaguar: Chiselcub -> Mosaguar (Rock) ----------
# Lijnmotief: de "zaag-roep" van de jaguar (raspende uh-uh-uh, in- en uitademend) + steentjes van het mozaïek.
def grom(L, rate_pts, reso, ruis=0.25, q=3.0):
    """Raspende jaguargrom: klikjestrein (keel) door een lage resonantie, ruisrasp, lichte vervorming."""
    n = int(L * SR)
    rate = curve(rate_pts, n) * (1 + 0.06 * norm(lowpass(rng.normal(0, 1, n), 30)))
    ph = np.cumsum(rate) / SR
    kl = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    kl = np.convolve(kl, np.exp(-np.arange(50) / 7.0))[:n]
    x = kl + ruis * rng.normal(0, 1, n) * (0.4 + kl)
    rf = curve(reso, n)
    x = reso_stabiel(x, rf, q=q) + 0.5 * lowpass(x, 400)
    return norm(np.tanh(1.6 * norm(x))) * env([(0, 0), (0.15, 1), (0.6, 0.8), (1, 0)], n)

def beitel(f=2600):
    """Beitel op steen: hard metalen tikje + korte gruiskorrel."""
    out = 0.8 * klik(f, L=0.06, decay=0.008)
    place(out, 0.5 * burst(0.03, 2500, 6000, 0.005), 0.0)
    return norm(out)

def steentje(f, L=0.12):
    """Mozaïeksteentje dat klikt: getoonde steenklik (twee inharmonische tonen, kort)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.41 * t) * (f * 2.41 < 6000)
    return x * np.exp(-t / 0.018)

def chiselcub():
    # welp: twee beiteltikjes, dan een klein grommetje en een raspend welpen-"mrrah" dat omhoog en weer omlaag gaat
    out = leeg(0.95)
    place(out, 0.55 * beitel(2600), 0.00)
    place(out, 0.5 * beitel(3000), 0.10)
    place(out, 0.6 * grom(0.12, [(0, 120), (1, 110)], [(0, 700), (1, 600)]), 0.24)
    place(out, 1.0 * grom(0.42, [(0, 190), (0.35, 260), (1, 170)], [(0, 900), (0.4, 1500), (1, 800)], ruis=0.15, q=2.5), 0.40)
    laag = leeg(0.95); place(laag, 0.6 * steentje(1900), 0.82)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.05, g=0.18)

def edelsteen(f, L=1.0):
    """Gepolijst gesteente dat naklinkt (fase 2 = mooier materiaal): heldere, lang uitklinkende steenklok."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.15) + 0.2 * np.sin(2 * np.pi * f * 1.5 * t)
    return x * np.exp(-t / 0.3) * np.minimum(1, t / 0.004)

def mosaguar():
    # de echte jaguar-zaagroep: zeven raspende grommen (uit/in), eerst versnellend dan vertragend, de laatste lang;
    # na elke uitademing klikt een mozaïeksteentje (willekeurige toon), slot: gepolijst gesteente klinkt na
    out = leeg(2.6)
    tijden = [0.00, 0.34, 0.62, 0.86, 1.07, 1.30, 1.58]
    for k, t0 in enumerate(tijden):
        uit = k % 2 == 0
        L = 0.24 if uit else 0.15
        lang = k == len(tijden) - 1
        if lang:
            L = 0.5
        f = 62 + 6 * k if uit else 85
        g = grom(L, [(0, f), (1, f * 0.85)], [(0, 380), (0.5, 520), (1, 340)] if uit else [(0, 650), (1, 550)],
                 ruis=0.3 if uit else 0.6, q=2.5)
        place(out, (1.0 if uit else 0.6) * g, t0)
        if uit:
            place(out, 0.35 * steentje(rng.choice([1500, 1800, 2100, 2500])), t0 + L * 0.7)
    place(out, 0.45 * edelsteen(1250, 0.9), 2.0)
    laag = leeg(2.6)
    for _ in range(10):
        place(laag, rng.uniform(0.2, 0.6) * steentje(rng.uniform(1400, 2800), 0.08), rng.uniform(0.1, 2.2))
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.08, g=0.22)

# ---------- Blobfish-lijn: Gumfish -> Blobble (Water) ----------
# Lijnmotief: rubberachtige "boing" (winegum-wiebel); bij Blobble zakt hij als pudding in.
def boing(L, pts, vib=(9, 9), diep=(0.15, 0.03)):
    """Rubber-wiebel: bijna-sinus (zachte 2e en 3e boventoon) met vibrato dat uitdooft, onderwater gedempt."""
    n = int(L * SR); t = np.arange(n) / SR
    rate = curve([(0, vib[0]), (1, vib[1])], n)
    d = curve([(0, diep[0]), (1, diep[1])], n)
    f = curve(pts, n) * (1 + d * np.sin(phase(rate)))
    x = np.sin(phase(f)) + 0.35 * np.sin(phase(2 * f)) + 0.12 * np.sin(phase(3 * f))
    return norm(lowpass(np.tanh(1.3 * x), 1800)) * env([(0, 0), (0.04, 1), (0.6, 0.7), (1, 0)], n)

def lippen(L=0.08):
    """Dikke blobfish-lippen die opengaan: korte natte 'mwap' (doffe plop + smakje)."""
    n = int(L * SR); t = np.arange(n) / SR
    plop = np.sin(phase(curve([(0, 140), (1, 260)], n))) * np.exp(-t / 0.025)
    return norm(plop + 0.3 * burst(L, 600, 2500, 0.006))

def blub(f, L=0.07):
    """Eén blij belletje: korte sinus die snel omhoog glijdt ('bloep')."""
    n = int(L * SR)
    return np.sin(phase(curve([(0, f), (1, f * 2.2)], n))) * env([(0, 0), (0.1, 1), (1, 0)], n)

def gumfish():
    # derpy blij: lippen gaan open, één grote wiebelende "boing" die omhoog veert, dan twee blije belletjes
    out = leeg(1.0)
    place(out, 0.6 * lippen(), 0.00)
    place(out, 1.0 * boing(0.5, [(0, 170), (0.15, 330), (1, 300)]), 0.06)
    laag = leeg(1.0)
    place(laag, 0.8 * blub(450), 0.62)
    place(laag, 1.0 * blub(600), 0.76)
    return eind(norm(out) + 0.5 * norm(laag), echo_d=0.05, g=0.18)

def pudding(L):
    """Gesmolten pudding: slobberige, natte 'sjloerp' (lage ruis door een dalende resonantie + natte klikjes)."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 700), (1, 250)], n), q=3.0))
    kl = leeg(L)
    for _ in range(int(L * 45)):
        place(kl, rng.uniform(0.2, 1) * knock(rng.uniform(250, 600), L=0.02, decay=0.003), rng.uniform(0, L - 0.025))
    return norm(x + 0.6 * norm(kl)) * env([(0, 0), (0.3, 1), (1, 0)], n)

def plof(f, L=0.22):
    """Zware laag pudding die neerploft: lage plop met toonval + natte klets."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(phase(curve([(0, f * 1.6), (0.2, f), (1, f * 0.8)], n))) * np.exp(-t / 0.07)
    return norm(x + 0.25 * burst(L, 300, 1800, 0.015))

def blobble():
    # chagrijnig en ingezakt: slobberige sjloerp, dan zakt de boing als pudding: traag, steeds lager, wiebel vertraagt;
    # gemopper van dikke bellen eronder; drie lagen ploffen neer, elke laag lager (bovenkant, rood, bordeaux)
    out = leeg(2.1)
    place(out, 0.55 * pudding(0.3), 0.00)
    place(out, 1.0 * boing(1.0, [(0, 240), (0.2, 200), (1, 85)], vib=(8, 3), diep=(0.12, 0.06)), 0.22)
    for k, (t0, f) in enumerate(((1.30, 150), (1.52, 115), (1.74, 85))):
        place(out, (0.8 - 0.1 * k) * plof(f), t0)
    laag = leeg(2.1); place(laag, bubbels(1.2, dichtheid=22, lo=110, hi=300), 0.25)
    return eind(norm(out) + 0.3 * norm(lowpass(laag, 1200)), echo_d=0.08, g=0.2)

SOORTEN = [('globsnail', globsnail), ('clionice', clionice), ('cryomet', cryomet),
           ('chiselcub', chiselcub), ('mosaguar', mosaguar), ('gumfish', gumfish), ('blobble', blobble)]

# ================= Ronde 2 (Jordi over r1) =================
# "Globsnail moet veel meer als een ijsslak klinken, kruipend, beetje slimy, met sneeuwvlok geluiden en clionice trekt dat door.
#  Cryomet is erg goed, maar mag iets desastreuzer klinken. Chiselcub en Mosaguar slaan nergens op. Chiselcub moet echt klinken
#  alsof zijn cry ook gechiseld wordt. Mosaguar is veel te twinkly, moet wat meer klinken alsof mozaiek klakt terwijl die loopt.
#  Blobfish gemiste kans, die moet echt als een ultieme splashende chagrijinige pudding klinken die op de grond landt min of meer"
def kruip(L, f=(350, 700)):
    """Eén kruipgolf van een slak: kleverig, nat uitrekken (zacht sjloerpje) en loslaten van slijm (plakkerige plopjes)."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, f[0]), (0.6, f[1]), (1, f[0] * 1.2)], n), q=5.0))
    x = lowpass(x, 2500) * env([(0, 0), (0.45, 1), (1, 0)], n)
    kl = leeg(L)
    for _ in range(int(L * 35)):   # slijmdraadjes die loslaten: korte natte plopjes die omhoog glippen
        m = int(0.018 * SR); f0 = rng.uniform(500, 1100)
        pl = np.sin(phase(curve([(0, f0), (1, f0 * 1.8)], m))) * env([(0, 0), (0.1, 1), (1, 0)], m)
        place(kl, rng.uniform(0.2, 1) * pl, rng.uniform(L * 0.4, L - 0.02))
    return norm(norm(x) + 0.45 * norm(kl))

def vlokken(L, dichtheid=22, lo=2400, hi=3600):
    """Sneeuwvlokken: zachte, losse kristaltinkjes die neerdwarrelen (elk kort, een tikje omlaag glijdend)."""
    out = leeg(L + 0.2)
    for _ in range(int(L * dichtheid)):
        m = int(0.09 * SR); f0 = rng.uniform(lo, hi); tt = np.arange(m) / SR
        v = np.sin(phase(curve([(0, f0), (1, f0 * 0.94)], m))) * np.exp(-tt / 0.025) * np.minimum(1, tt / 0.002)
        place(out, rng.uniform(0.2, 1) * v, rng.uniform(0, L))
    return norm(out[:int(L * SR)])

def rijp(L, dichtheid=60):
    """Rijp/ijskorst onder de slak: fijn, droog geknisper."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.1, 1) * burst(0.006, 2500, 5500, 0.0012), rng.uniform(0, L - 0.007))
    return norm(out)

def globsnail2():
    # klein en vroeg: drie trage kruipgolven (kleverig nat uitrekken, slijm laat los), ijskorst knispert onder hem,
    # sneeuwvlokjes dwarrelen van zijn huisje; geen ijs-piuw meer
    out = leeg(1.4)
    for k, t0 in enumerate((0.0, 0.36, 0.72)):
        place(out, (0.9 - 0.1 * k) * kruip(0.34, (330 + 40 * k, 650 + 60 * k)), t0)
    laag = leeg(1.4)
    place(laag, 0.5 * rijp(1.1), 0.05)
    place(laag, 1.0 * vlokken(1.2, 18), 0.1)
    return eind(norm(out) + 0.45 * norm(laag), echo_d=0.05, g=0.18)

def slijmslag(L=0.22, f=(300, 750)):
    """Clione-vleugelslag, slijmerig: natte zwiep onder water + loslatend slijm."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, f[0]), (1, f[1])], n), q=3.0)
    x = norm(lowpass(x, 1600)) * env([(0, 0), (0.35, 1), (1, 0)], n)
    return norm(x + 0.5 * kruip(L, (f[0] * 1.2, f[1])))

def clionice2():
    # trekt Globsnail door: vier slijmerige zwemslagen (kruipgolf wordt vleugelslag), sneeuwvlokken dwarrelen steeds dichter;
    # dan barst de bol en raast de sneeuwstorm erin, vol vlokken (de storm en de barst uit r1)
    out = leeg(1.9)
    for k in range(4):
        place(out, (0.6 + 0.08 * k) * slijmslag(0.22, (300 + 50 * k, 750 + 80 * k)), k * 0.21)
    place(out, 0.9 * barst(), 0.9)
    place(out, 0.7 * binnenstorm(0.85), 0.94)
    laag = leeg(1.9)
    place(laag, 0.4 * rijp(0.9), 0.0)
    place(laag, 0.7 * vlokken(0.9, 22), 0.0)
    place(laag, 1.0 * vlokken(0.85, 55, 2200, 3800), 0.95)
    return eind(norm(out) + 0.4 * norm(laag), echo_d=0.07, g=0.22)

def inslag(L=0.9):
    """Rampzalige ontploffing: zware dreun met lange rommel en een scheurende knal."""
    n = int(L * SR); t = np.arange(n) / SR
    dreun = np.sin(phase(curve([(0, 120), (0.05, 50), (1, 32)], n))) * np.exp(-t / 0.35)
    rommel = norm(lowpass(rng.normal(0, 1, n), 180)) * np.exp(-t / 0.4)
    knal = burst(L, 300, 5000, 0.05)
    return norm(np.tanh(2.0 * norm(dreun + 0.8 * rommel + 0.6 * knal)))

def puin(L, dichtheid=30):
    """IJsbrokken die neerregenen en kapotvallen: getoonde brokken (laag-midden) en splinters, steeds minder."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        t0 = L * rng.uniform(0, 1) ** 1.8
        place(out, rng.uniform(0.3, 1) * klik(rng.uniform(600, 2400), L=0.08, decay=0.015), t0)
        place(out, rng.uniform(0.1, 0.4) * burst(0.02, 1500, 5000, 0.004), t0)
    return norm(out)

def cryomet2():
    # r1, desastreuzer: komeet zwelt aan, rampzalige inslag (dreun + rommel + knal), de grote piuw's ruwer en in drie
    # dissonante lagen, ijsbrokken regenen neer, schotsen kreunen luider; het kleine piuwtje aan het eind blijft
    out = leeg(3.4)
    place(out, 0.6 * komeet(0.8), 0.00)
    place(out, 1.0 * inslag(1.0), 0.78)
    place(out, 0.8 * barst(0.3), 0.78)
    groot = (ijszang(1.1, 2200, 160, 0.25, helder=0.4) + 0.6 * ijszang(1.1, 2200 / 1.414, 113, 0.25, helder=0.4)
             + 0.45 * ijszang(1.1, 2200 * 1.06, 170, 0.25, helder=0.4))
    groot = lowpass(np.tanh(1.8 * norm(groot)), 4500)
    place(out, 0.9 * ijsecho(norm(groot), d=0.11, g=0.55, k=5), 0.85)
    place(out, 0.18 * ijszang(0.16, 2600, 900, 0.05), 2.95)
    laag = leeg(3.4)
    place(laag, 1.0 * puin(1.6), 0.85)
    place(laag, 0.9 * schotsen(2.4, 14), 0.8)
    place(laag, 0.4 * kosmos(2.2), 0.9)
    return eind(norm(out) + 0.4 * norm(laag), echo_d=0.1, g=0.25)

def gebeiteld(f, L=0.07):
    """Eén beitelslag die een stukje cry uit de steen hakt: hamertik op de beitel + steen die op toon f klinkt + gruis."""
    n = int(L * SR); t = np.arange(n) / SR
    steen = (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 2 * t) * (2 * f < 6000)
             + 0.3 * np.sin(2 * np.pi * f * 3.1 * t) * (3.1 * f < 6000)) * np.exp(-t / 0.03)
    tik_ = klik(2700, L=L, decay=0.004)
    gruis = burst(L, 1800, 5500, 0.01)
    return norm(steen + 0.5 * tik_ + 0.35 * gruis)

def chiselcub2():
    # de cry zelf wordt gebeiteld: het welpen-"mrrah" (omhoog en weer omlaag) bestaat uit beitelslagen op toonhoogte,
    # eerst los en voorzichtig, dan snel achter elkaar; aan het eind valt er wat gruis af
    out = leeg(1.15)
    contour = [(0, 330), (0.35, 470), (0.55, 520), (1, 300)]
    tijden = [0.0, 0.16, 0.28, 0.38, 0.46, 0.53, 0.59, 0.65, 0.71, 0.77, 0.83, 0.90]
    for i, t0 in enumerate(tijden):
        f = float(curve(contour, 1001)[int(1000 * i / (len(tijden) - 1))])
        place(out, (0.7 if i < 3 else 1.0) * gebeiteld(f, 0.09 if i < 3 else 0.07), t0)
    laag = leeg(1.15)
    for _ in range(14):
        place(laag, rng.uniform(0.2, 0.7) * burst(0.015, 1500, 5000, 0.004), rng.uniform(0.85, 1.1))
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.05, g=0.18)

def klak(L=0.05):
    """Mozaïekstukjes die tegen elkaar klakken: droge, houterige steenklak (bandruis + korte lage toon, geen naklank)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = rng.uniform(700, 1300)
    x = reso_stabiel(rng.normal(0, 1, n), np.full(n, f), q=3.0) * np.exp(-t / 0.006)
    x = norm(x) + 0.5 * np.sin(2 * np.pi * f * 0.5 * t) * np.exp(-t / 0.008)
    return norm(x)

def pootstap(L=0.12):
    """Zware poot die neerkomt: doffe plof (lage toon met toonval)."""
    n = int(L * SR); t = np.arange(n) / SR
    return np.sin(phase(curve([(0, 140), (1, 70)], n))) * np.exp(-t / 0.03)

def stap_mozaiek(dichtheid=6):
    """Eén stap: poot + een trosje mozaïekstukjes die verschuiven en klakken."""
    out = leeg(0.2)
    place(out, 0.8 * pootstap(), 0.0)
    for _ in range(dichtheid):
        place(out, rng.uniform(0.4, 1) * klak(), rng.uniform(0.0, 0.12))
    return norm(out)

def mosaguar2():
    # loopt: viertakt-gang (achter-voor, achter-voor), elke stap een trosje klakkende mozaïekstukjes;
    # halverwege de jaguar-zaagroep (raspende grommen) erover, de stappen en het geklak lopen door; geen getinkel meer
    out = leeg(2.4)
    stappen = [0.0, 0.22, 0.5, 0.72, 1.0, 1.22, 1.5, 1.72, 2.0]
    for k, t0 in enumerate(stappen):
        place(out, (0.75 if k % 2 else 0.9) * stap_mozaiek(5 + k % 3), t0)
    for k, t0 in enumerate((0.55, 0.85, 1.12, 1.38)):
        uit = k % 2 == 0
        g = grom(0.26 if uit else 0.16, [(0, 70), (1, 60)] if uit else [(0, 85), (1, 85)],
                 [(0, 380), (0.5, 520), (1, 340)] if uit else [(0, 650), (1, 550)], ruis=0.3 if uit else 0.6, q=2.5)
        place(out, (0.85 if uit else 0.5) * g, t0)
    return eind(norm(out), echo_d=0.07, g=0.18)

def val(L=0.35):
    """Pudding die valt: korte zwiep (ruis, filter veegt omhoog)."""
    n = int(L * SR)
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 300), (1, 1400)], n), q=1.5)
    return norm(x) * env([(0, 0), (0.8, 1), (1, 0)], n)

def splets(L=0.7):
    """Ultieme pudding-SPLETS op de grond: zware natte klap + brede natte kletsruis + lage dreun."""
    n = int(L * SR); t = np.arange(n) / SR
    klap = np.sin(phase(curve([(0, 160), (0.1, 60), (1, 45)], n))) * np.exp(-t / 0.12)
    nat = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 1500), (0.3, 700), (1, 400)], n), q=1.2)) * np.exp(-t / 0.09)
    return norm(np.tanh(1.8 * norm(klap + 0.9 * nat)))

def spetters(L, dichtheid=40):
    """Rondvliegende puddingspetters die neerkletsen: natte plopjes en spatjes, steeds minder."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        t0 = L * rng.uniform(0, 1) ** 1.6; m = int(0.03 * SR); f0 = rng.uniform(300, 900)
        pl = np.sin(phase(curve([(0, f0), (1, f0 * 0.6)], m))) * env([(0, 0), (0.05, 1), (1, 0)], m)
        place(out, rng.uniform(0.2, 1) * (pl + 0.4 * burst(0.03, 800, 3500, 0.005)), t0)
    return norm(out)

def drilwiebel(L, f=55):
    """Na de landing drilt de pudding na: lage, natte wiebeling die uitdooft en vertraagt."""
    n = int(L * SR); t = np.arange(n) / SR
    am = 0.5 + 0.5 * np.sin(phase(curve([(0, 9), (1, 4)], n)))
    x = np.sin(phase(curve([(0, f * 1.3), (1, f)], n))) * am
    x += 0.4 * norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 350.0), q=4)) * am
    return norm(x) * np.exp(-t / (L / 2.5))

def mopper(L, pts):
    """Chagrijnig gemopper van een pudding: natte, blubberende 'brrrr' (lage klikjestrein door een dikke resonantie + gorgel)."""
    n = int(L * SR)
    rate = curve(pts, n)
    ph = np.cumsum(rate) / SR
    kl = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    kl = np.convolve(kl, np.exp(-np.arange(120) / 18.0))[:n]
    x = reso_stabiel(kl + 0.15 * rng.normal(0, 1, n), curve([(0, 380), (0.5, 300), (1, 220)], n), q=3.0) + 0.6 * lowpass(kl, 250)
    return norm(np.tanh(1.5 * norm(x))) * env([(0, 0), (0.15, 1), (0.7, 0.8), (1, 0)], n)

def blobble2():
    # valt, landt als een ultieme SPLETS, spetters vliegen rond en kletsen neer, hij drilt na,
    # en dan een chagrijnig, blubberend gemopper dat inzakt
    out = leeg(2.4)
    place(out, 0.4 * val(0.3), 0.0)
    place(out, 0.75 * splets(0.7), 0.3)
    place(out, 0.6 * drilwiebel(0.8), 0.42)
    place(out, 1.0 * mopper(0.9, [(0, 34), (0.5, 28), (1, 18)]), 1.15)
    laag = leeg(2.4)
    place(laag, spetters(1.3), 0.32)
    place(laag, 0.5 * bubbels(0.8, dichtheid=14, lo=110, hi=280), 1.2)
    return eind(norm(out) + 0.45 * norm(laag), echo_d=0.08, g=0.2)

SOORTEN2 = [('globsnail', globsnail2), ('clionice', clionice2), ('cryomet', cryomet2),
            ('chiselcub', chiselcub2), ('mosaguar', mosaguar2), ('blobble', blobble2)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        # controle: geen piek die het hele bestand domineert (les reso_stabiel), zwaartepunt
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch5/r1')
