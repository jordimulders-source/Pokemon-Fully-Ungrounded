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
from fu_cries_batch2 import knetter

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

# ================= Ronde 3 (Jordi over r2: "allemaal precies dezelfde kritieken, niks beter"; "maak het gewoon beter";
# geen bestaande cries als basis: "nee voor allemaal"; "een slak is slijmerig, kruiperig"; "een pudding klinkt plakkerig en
# een geluid dat ik niet beschrijven wat echt typicsh is"; "en je bent scrapstack vergeten") =================
# Nieuw: elke soort krijgt een eigen STEM (eigen toonlijn, niets gemeten of geknipt) waar het materiaal zelf in zit
# (de slak kruipt en plakt in zijn stem, de cry van Chiselcub wordt in stukken gebeiteld, de pudding drilt en plakt);
# r1/r2 waren alleen losse geluidseffecten zonder stem.

def eigen(f_pts, v_pts, L, glad=0.02):
    """Eigen toonlijn en volume (punten op 0..1)."""
    n = int(L * SR); f = curve(f_pts, n)
    k = max(1, int(glad * SR)); f = np.convolve(np.pad(f, k, mode='edge'), np.ones(k) / k, 'same')[k:-k]
    return f, curve(v_pts, n)

def stem(f, kantel=1.2, grens=4800):
    """Bandbegrensde stem: harmonischen tot de grens, sterkte 1/k^kantel (lager = feller)."""
    ph = phase(f); x = np.zeros_like(f)
    for k in range(1, 40):
        m = k * f < grens
        if not m.any():
            break
        x += np.where(m, np.sin(k * ph) / k ** kantel, 0)
    return norm(x)

def kleef(n, golven, hangen=0.75):
    """Stick-slip van een kruipende slak: per kruipgolf blijft de stem eerst plakken (toon staat stil, volume dun) en
    glipt dan los (toon schiet door, volume zwelt). Geeft (toonfactor, volumefactor)."""
    t = np.linspace(0, golven, n); fase_ = t % 1
    plak = fase_ < hangen
    tf = np.where(plak, 1 - 0.04 * fase_ / hangen, 1 - 0.04 + 0.16 * np.sin(np.pi * (fase_ - hangen) / (1 - hangen)))
    vf = np.where(plak, 0.45 + 0.25 * fase_ / hangen, 0.7 + 0.3 * np.sin(np.pi * (fase_ - hangen) / (1 - hangen)))
    k = int(0.012 * SR)
    return np.convolve(tf, np.ones(k) / k, 'same'), np.convolve(vf, np.ones(k) / k, 'same')

def slijmstem(f, v, golven, slijm=1.0):
    """Slakkenstem: kruipt (stick-slip in toon en volume), nat (bellige ruwheid in de stem, natte wah die sluit bij het
    plakken en opengaat bij het losglippen), glazige ijsboventoon erover."""
    n = len(f)
    tf, vf = kleef(n, golven)
    bib = 1 + 0.035 * slijm * norm(lowpass(rng.normal(0, 1, n), 30))
    ff = f * tf * bib
    x = stem(ff, kantel=1.3)
    wah = 350 + 1500 * (vf - vf.min()) / (vf.max() - vf.min() + 1e-9)
    x = reso_stabiel(x, wah, q=3.5) + 0.4 * x
    nat = 0.75 + 0.25 * norm(lowpass(rng.normal(0, 1, n), 60)) * slijm
    ijs_ = np.sin(phase(ff * 3.0)) * (ff * 3 < 6000)
    return norm(norm(x) * nat + 0.18 * ijs_) * v * vf

def slijmdraad(n_):
    """Slijm dat loslaat bij het losglippen: natte plopjes die omhoog glippen."""
    out = leeg(0.12)
    for _ in range(n_):
        m = int(0.02 * SR); f0 = rng.uniform(500, 1000)
        pl = np.sin(phase(curve([(0, f0), (1, f0 * 1.9)], m))) * env([(0, 0), (0.1, 1), (1, 0)], m)
        place(out, rng.uniform(0.3, 1) * pl, rng.uniform(0, 0.09))
    return out

def globsnail3():
    # klein ijsslakje: de stem kruipt zelf: drie golven waarin hij plakt en dan nat losglipt, steeds een stapje hoger
    # ("mluu-mluu-mlúúp"); bij elk losglippen laat slijm los; ijskorst knispert, sneeuwvlokjes tinkelen
    L = 1.05; golven = 3
    f, v = eigen([(0, 560), (0.33, 600), (0.66, 660), (0.9, 760), (1, 700)], [(0, 0), (0.05, 1), (0.85, 1), (1, 0)], L)
    out = leeg(1.4)
    place(out, slijmstem(f, v, golven), 0.05)
    for k in range(golven):
        place(out, 0.35 * slijmdraad(5), 0.05 + (k + 0.78) * L / golven)
    laag = leeg(1.4); place(laag, 0.35 * rijp(1.2), 0.0); place(laag, vlokken(1.3, 22), 0.05)
    return eind(norm(out) + 0.35 * norm(laag), echo_d=0.05, g=0.16)

def clionice3():
    # trekt het door: dezelfde kruipende slijmstem, groter en langer (vier golven, zwelt naar een hoge zwemroep en zakt
    # terug), slijmerige vleugelslagen erbij, vlokken dichter; aan het eind barst de bol en raast de storm (uit r1/r2)
    L = 1.35; golven = 4
    f, v = eigen([(0, 440), (0.3, 520), (0.6, 700), (0.75, 760), (1, 520)], [(0, 0), (0.05, 1), (0.9, 1), (1, 0)], L)
    out = leeg(2.2)
    place(out, slijmstem(f, v, golven, slijm=1.2), 0.05)
    for k in range(golven):
        place(out, 0.3 * slijmslag(0.2, (300 + 40 * k, 700 + 60 * k)), 0.05 + (k + 0.7) * L / golven)
        place(out, 0.3 * slijmdraad(6), 0.05 + (k + 0.8) * L / golven)
    place(out, 0.8 * barst(), 1.42)
    place(out, 0.5 * binnenstorm(0.7), 1.45)
    laag = leeg(2.2); place(laag, 0.7 * vlokken(1.4, 30), 0.0); place(laag, vlokken(0.75, 60, 2200, 3800), 1.42)
    return eind(norm(out) + 0.35 * norm(laag), echo_d=0.07, g=0.2)

def jammerstem(L):
    """Cryomet: de slakkenstem, nu tragisch: lange, vervormde jammerklacht die bevend omhoog trekt en dan instort,
    met een tritonus eronder (onheilspellend) en een scheurende rasp."""
    f, v = eigen([(0, 900), (0.25, 1150), (0.55, 1100), (0.75, 700), (1, 330)], [(0, 0), (0.08, 1), (0.6, 0.9), (1, 0)], L)
    n = len(f); t = np.arange(n) / SR
    f = f * (1 + 0.035 * np.sin(2 * np.pi * curve([(0, 5), (1, 9)], n) * t))
    x = stem(f, kantel=0.9) + 0.6 * stem(f * 0.707, kantel=0.9)
    rasp = 0.55 + 0.45 * norm(lowpass(rng.normal(0, 1, n), 90))
    return norm(lowpass(np.tanh(2.5 * norm(x) * rasp), 4500)) * v

def cryomet3():
    # rampzalig (r2 verder doorgetrokken): komeet raast aan, enorme inslag, een tweede ineenstorting, de grote ijs-piuw's,
    # dan de tragische jammerstem dwars door het puin; ijsbrokken regenen lang neer, schotsen scheuren en kreunen
    out = leeg(3.9)
    place(out, 0.7 * komeet(0.8), 0.0)
    place(out, 1.0 * inslag(1.4), 0.78)
    place(out, 0.6 * inslag(0.9), 1.25)
    place(out, 0.9 * barst(0.3), 0.78); place(out, 0.7 * barst(0.3), 1.25)
    groot = ijszang(1.1, 2200, 160, 0.25, helder=0.4) + 0.6 * ijszang(1.1, 2200 / 1.414, 113, 0.25, helder=0.4)
    place(out, 0.6 * ijsecho(norm(lowpass(np.tanh(1.8 * norm(groot)), 4500)), d=0.11, g=0.55, k=4), 0.85)
    place(out, 0.9 * jammerstem(1.7), 1.45)
    laag = leeg(3.9)
    place(laag, puin(2.6, 40), 0.82)
    place(laag, schotsen(2.8, 18), 0.8)
    return eind(norm(out) + 0.5 * norm(laag), echo_d=0.12, g=0.28)

def steenstem(f):
    """Stem van steen: harmonischen door vaste steenresonanties (hol, hard), plus gruisrasp."""
    n = len(f)
    x = stem(f, kantel=1.0)
    x = reso_stabiel(x, np.full(n, 1100.0), q=5) + 0.7 * reso_stabiel(x, np.full(n, 2300.0), q=6) + 0.3 * x
    gr = lowpass(hp(rng.normal(0, 1, n), 1500), 4000) * 0.06
    return norm(norm(x) * (0.85 + 0.15 * norm(lowpass(rng.normal(0, 1, n), 40))) + gr)

def chiselcub3():
    # de cry wordt gebeiteld: een welpen-"mia-aauw" (eigen lijn: omhoog, dan zakkend) in een stenen stem, in acht stukken
    # gehakt: elk stuk begint met een beitelslag (tink + gruisspat) en klinkt dan even als steen op die toon; daarna gruis
    L = 0.85
    f, v = eigen([(0, 700), (0.25, 980), (0.45, 1050), (1, 650)], [(0, 0.8), (0.4, 1), (1, 0.6)], L)
    x = steenstem(f) * v
    out = leeg(1.25)
    grenzen = [0.0, 0.12, 0.22, 0.31, 0.42, 0.52, 0.61, 0.72, 0.85]
    for a, b in zip(grenzen[:-1], grenzen[1:]):
        i, j = int(a * SR), int(b * SR); m = j - i; tt = np.arange(m) / SR
        stuk = x[i:j] * np.exp(-tt / 0.06) * np.minimum(1, tt / 0.002)
        place(out, stuk, a + 0.05)
        place(out, 0.7 * klik(2800, L=0.05, decay=0.004), a + 0.05)
        place(out, 0.4 * burst(0.03, 2000, 5500, 0.006), a + 0.05)
    laag = leeg(1.25)
    for _ in range(16):
        place(laag, rng.uniform(0.2, 0.7) * burst(0.015, 1500, 5000, 0.004), rng.uniform(0.85, 1.2))
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.05, g=0.16)

def tegelklak(L=0.04):
    """Mozaïektegels die klakken: hard, droog, laag-midden (steen tegen steen), twee snelle tikken, geen naklank."""
    out = leeg(L)
    for d in (0.0, rng.uniform(0.006, 0.014)):
        m = int(0.02 * SR); tt = np.arange(m) / SR; f = rng.uniform(450, 900)
        k_ = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.7 * tt)) * np.exp(-tt / 0.004)
        place(out, rng.uniform(0.6, 1) * (k_ + 0.3 * burst(0.02, 300, 2000, 0.003)), d)
    return norm(out)

def mozaiekstap():
    out = leeg(0.22)
    place(out, 0.7 * pootstap(), 0.0)
    for _ in range(rng.integers(3, 6)):
        place(out, rng.uniform(0.5, 1) * tegelklak(), rng.uniform(0.0, 0.14))
    return norm(out)

def mosaguar3():
    # loopt (mozaïek klakt bij elke stap) en brult halverwege: raspende jaguarstem (eigen lijn: korte hoge aanzet, dan
    # lange grom die zakt) waarbij de tegels op zijn lijf meeratelen op het ritme van de grom; daarna loopt hij door
    out = leeg(2.4)
    for k, t0 in enumerate([0.0, 0.2, 0.45, 0.65, 1.55, 1.75, 2.0]):
        place(out, (0.6 if k % 2 else 0.75) * mozaiekstap(), t0)
    f, v = eigen([(0, 420), (0.1, 620), (0.25, 360), (1, 230)], [(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], 0.8)
    n = len(f)
    x = stem(f * (1 + 0.04 * norm(lowpass(rng.normal(0, 1, n), 35))), kantel=0.9)
    rasp = 0.55 + 0.45 * norm(lowpass(rng.normal(0, 1, n), 70))
    x = reso_stabiel(x * rasp, curve([(0, 900), (0.3, 1300), (1, 600)], n), q=2.0) + 0.5 * lowpass(x * rasp, 500)
    place(out, 1.0 * norm(np.tanh(2.0 * norm(x))) * v, 0.75)
    rammel = leeg(0.8)
    for i in range(22):
        place(rammel, rng.uniform(0.3, 1) * tegelklak(), i * 0.036 + rng.uniform(0, 0.01))
    place(out, 0.35 * norm(rammel), 0.75)
    return eind(norm(out), echo_d=0.06, g=0.16)

def zuig(L=0.12, f0=180):
    """Plakkerig: pudding die ergens van loskomt: vacuüm-'sjlop' (lage plop + resonantie die snel omhoog zuigt)."""
    n = int(L * SR); t = np.arange(n) / SR
    plop = np.sin(phase(curve([(0, f0), (1, f0 * 2.4)], n))) * np.exp(-t / 0.04)
    zuig_ = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 300), (1, 1600)], n), q=6)) * env([(0, 0), (0.6, 1), (1, 0)], n)
    return norm(plop + 0.45 * zuig_)

def drilstem(L):
    """De puddingstem zelf drilt: een chagrijnige lage brom die met de puddingwiebel meeschudt in toon én volume
    (snel, dan uitdovend en vertragend = 'blbblbblb'), nat en dik gefilterd, zakt aan het eind in."""
    f, v = eigen([(0, 190), (0.2, 230), (0.5, 210), (1, 120)], [(0, 0), (0.05, 1), (0.75, 0.9), (1, 0)], L)
    n = len(f); t = np.arange(n) / SR
    wrate = curve([(0, 16), (0.5, 10), (1, 5)], n); wdiep = curve([(0, 0.18), (1, 0.05)], n)
    w = np.sin(phase(wrate))
    ff = f * (1 + wdiep * w)
    x = stem(ff, kantel=0.8, grens=3000)
    x = reso_stabiel(x, 400 + 300 * (0.5 + 0.5 * w), q=2.5) + 0.6 * lowpass(x, 400)
    return norm(np.tanh(1.6 * norm(x))) * v * (0.6 + 0.4 * (0.5 + 0.5 * w))

def blobble3():
    # ultieme pudding-landing: tekenfilmfluit omlaag, gigantische natte SPLETS, spetters overal; dan de chagrijnige
    # puddingstem die zelf drilt; plakkerig: hij zuigt telkens los van de grond (sjlop-sjlop) en plakt weer vast
    out = leeg(2.6)
    place(out, 0.35 * valfluit(), 0.0)
    place(out, 1.0 * splets(0.8), 0.45)
    place(out, 0.7 * splets(0.5), 0.47)
    place(out, 0.95 * drilstem(1.2), 0.75)
    for t0, f0 in ((1.0, 200), (1.35, 170), (1.75, 140), (2.1, 120)):
        place(out, 0.45 * zuig(0.13, f0), t0)
    laag = leeg(2.6); place(laag, spetters(1.8, 60), 0.47)
    return eind(norm(out) + 0.45 * norm(laag), echo_d=0.08, g=0.2)

def valfluit(L=0.45):
    """Tekenfilm-val: fluit die omlaag glijdt."""
    n = int(L * SR)
    return np.sin(phase(curve([(0, 1600), (1, 500)], n))) * env([(0, 0), (0.1, 1), (1, 0.8)], n)

# ---------- Scrapstack (Steel; fase 1 spooktrein-lijn): kleine, zwakke, levende schroothoop, nog geen geest ----------
def roestkraak(f, v, rauw=1.0):
    """Roestige stem: stick-slip-wrijving van roestig ijzer (onregelmatige klikjestrein op toon f) door twee metalen
    resonanties: het gekras van een roestig scharnier, maar dan als cry."""
    n = len(f)
    rate = f * (1 + 0.12 * rauw * norm(lowpass(rng.normal(0, 1, n), 120)))
    ph = np.cumsum(rate) / SR
    kl = (np.diff(np.floor(ph), prepend=0) > 0).astype(float) * (0.6 + 0.4 * rng.uniform(0, 1, n))
    kl = np.convolve(kl, np.exp(-np.arange(30) / 4.0))[:n]
    x = reso_stabiel(kl, np.full(n, 1700.0), q=7) + 0.8 * reso_stabiel(kl, np.full(n, 2900.0), q=9) + 0.4 * reso_stabiel(kl, f * 2, q=4)
    return norm(lowpass(np.tanh(1.5 * norm(x)), 4800)) * v

def schroot(L, dichtheid=25):
    """Schroot dat verschuift: losse metalen klinken en rammeltjes (getoond, kort), onregelmatig."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * klik(rng.uniform(700, 2000), L=0.07, decay=0.012), rng.uniform(0, L - 0.07))
    return norm(out)

def schoorsteenpuf(L=0.18):
    """Klein, zwak puffje uit de schoorsteen: hol fluitje + luchtje."""
    n = int(L * SR)
    x = np.sin(phase(curve([(0, 520), (1, 480)], n))) + 0.5 * norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 1000.0), q=4))
    return norm(x) * env([(0, 0), (0.2, 1), (1, 0)], n)

def scrapstack3():
    # zwak en klein: de hoop schuift (schroot rammelt), dan de roestige stem: een kras-"kriie-uh" (stick-slip als een roestig
    # scharnier, omhoog en dan moe omlaag), nog wat schroot glijdt af, een zwak puffje uit de schoorsteen
    out = leeg(1.3)
    place(out, 0.5 * schroot(0.3, 40), 0.0)
    f, v = eigen([(0, 260), (0.35, 420), (0.5, 400), (1, 210)], [(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], 0.65)
    place(out, 1.0 * roestkraak(f, v), 0.25)
    place(out, 0.35 * schroot(0.4, 20), 0.75)
    place(out, 0.35 * schoorsteenpuf(), 1.0)
    return eind(norm(out), echo_d=0.06, g=0.18)

SOORTEN3 = [('globsnail', globsnail3), ('clionice', clionice3), ('cryomet', cryomet3),
            ('chiselcub', chiselcub3), ('mosaguar', mosaguar3), ('blobble', blobble3), ('scrapstack', scrapstack3)]

# ================= Ronde 4 (Jordi over r3) =================
# "Cryomet klinkt nu als een valse gillende keukenmeid, stap achteruit. Chiselcub is te licht, klinkt niet alsof iemand echt
#  in steen aan het hakken is. Mosagaur klinkt meer als iemand die op een deur klopt dan echt het geklak van mozaieken.
#  Globsnail heb je nog steeds niet het slijmerige slakkengekruip, clionice samen. Blobble zelfde probleem. Scrapstack mag
#  klinken als een hoop roestig afval dat op een hoop gesmeten wordt"

def slijmkorrels(L, dichtheid_pts, lo=180, hi=700, nat=1.0):
    """Slijmerig gekruip als hoofdgeluid: een dichte stroom natte korrels (kleine bel-plopjes die omhoog glippen, kleverige
    tikjes waar slijm loslaat) waarvan de dichtheid met het kruipen meegolft, plus een taaie, natte zuig-ruis eronder."""
    n = int(L * SR); out = np.zeros(n)
    d = curve(dichtheid_pts, n)
    t = 0.0
    while t < L - 0.03:
        i = int(t * SR); m = int(rng.uniform(0.008, 0.025) * SR); f0 = rng.uniform(lo, hi)
        tt = np.arange(m) / SR
        g = np.sin(phase(curve([(0, f0), (1, f0 * rng.uniform(1.4, 2.6))], m))) * np.exp(-tt / (m / SR / 3)) * np.minimum(1, tt / 0.001)
        place(out, rng.uniform(0.2, 1) * g, t)
        if rng.uniform() < 0.3:
            place(out, rng.uniform(0.1, 0.4) * burst(0.006, 600, 2500, 0.0015), t)
        t += rng.exponential(1 / max(d[i], 1))
    zuig_ = reso_stabiel(rng.normal(0, 1, n), 300 + 400 * d / (d.max() + 1e-9), q=6.0)
    zuig_ = lowpass(zuig_, 1200) * (d / (d.max() + 1e-9))
    return norm(norm(lowpass(out, 3500)) + 0.5 * nat * norm(zuig_))

def golfpunten(golven, lo, hi, L):
    """Dichtheid per kruipgolf: laag terwijl hij plakt, piek als hij losglipt."""
    pts = []
    for k in range(golven):
        a = k / golven; b = (k + 1) / golven
        pts += [(a, lo), (a + 0.65 * (b - a), lo * 1.5), (a + 0.8 * (b - a), hi), (b - 0.001, lo)]
    return pts

def globsnail4():
    # het slijmerige slakkengekruip is nu het hoofdgeluid: drie trage kruipgolven van natte, kleverige korrels en taaie
    # zuig; aan het eind een klein, kort slijmstemmetje omhoog; sneeuwvlokjes erboven
    L = 1.3
    out = leeg(1.6)
    place(out, 1.0 * slijmkorrels(L, golfpunten(3, 25, 110, L)), 0.0)
    f, v = eigen([(0, 600), (1, 820)], [(0, 0), (0.15, 1), (1, 0)], 0.25)
    place(out, 0.45 * slijmstem(f, v, 1), 1.1)
    laag = leeg(1.6); place(laag, vlokken(1.5, 16), 0.05)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.05, g=0.14)

def clionice4():
    # trekt het door: hetzelfde gekruip, maar het wordt zwemmen: vier golven, natter en voller, de slijmstem zwelt er
    # aan het eind uit op; dan barst de bol en raast de storm vol vlokken
    L = 1.5
    out = leeg(2.3)
    place(out, 1.0 * slijmkorrels(L, golfpunten(4, 30, 150, L), lo=150, hi=600, nat=1.3), 0.0)
    for k in range(4):
        place(out, 0.3 * zwemslag(0.16, (300, 650)), (k + 0.7) * L / 4)
    f, v = eigen([(0, 450), (0.6, 700), (1, 560)], [(0, 0), (0.2, 1), (1, 0)], 0.45)
    place(out, 0.45 * slijmstem(f, v, 2), 1.15)
    place(out, 0.7 * barst(), 1.6)
    place(out, 0.45 * binnenstorm(0.6), 1.63)
    laag = leeg(2.3); place(laag, 0.6 * vlokken(1.5, 20), 0.0); place(laag, vlokken(0.6, 55, 2200, 3800), 1.6)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.07, g=0.18)

def cryomet4():
    # stap terug: r3 zonder de jammerstem (de "gillende keukenmeid"): komeet, enorme inslag + tweede ineenstorting,
    # de grote ijs-piuw's (zoals r1/r2), ijsbrokken regenen lang neer, schotsen scheuren en kreunen
    out = leeg(3.6)
    place(out, 0.7 * komeet(0.8), 0.0)
    place(out, 1.0 * inslag(1.4), 0.78)
    place(out, 0.6 * inslag(0.9), 1.4)
    place(out, 0.9 * barst(0.3), 0.78); place(out, 0.7 * barst(0.3), 1.4)
    groot = ijszang(1.1, 2200, 160, 0.25, helder=0.4) + 0.6 * ijszang(1.1, 2200 / 1.414, 113, 0.25, helder=0.4)
    place(out, 0.9 * ijsecho(norm(lowpass(np.tanh(1.8 * norm(groot)), 4500)), d=0.11, g=0.55, k=5), 0.85)
    laag = leeg(3.6)
    place(laag, puin(2.5, 40), 0.82)
    place(laag, schotsen(2.7, 18), 0.8)
    return eind(norm(out) + 0.5 * norm(laag), echo_d=0.12, g=0.28)

def hakslag(f, zwaar=1.0):
    """Echte hakslag in steen: zware hamer op de beitel (doffe dreun + korte stalen klank), steen die splijt (brede,
    knerpende krak met veel laag), brokjes die wegspringen."""
    L = 0.2; n = int(L * SR); t = np.arange(n) / SR
    hamer = np.sin(phase(curve([(0, 260), (0.15, 140), (1, 110)], n))) * np.exp(-t / 0.035)
    staal = klik(f, L=L, decay=0.012)
    krak = norm(lowpass(rng.normal(0, 1, n), 3500)) * np.exp(-t / 0.025)
    knerp = np.zeros(n)
    for _ in range(12):
        place(knerp, rng.uniform(0.3, 1) * burst(0.008, 500, 4000, 0.002), rng.uniform(0, 0.06))
    x = 1.0 * zwaar * hamer + 0.35 * staal + 0.8 * krak + 0.6 * norm(knerp)
    return norm(np.tanh(1.5 * norm(x)))

def brokjes(L, dichtheid=30):
    """Stukjes steen die wegspringen en neerkomen: getoonde steenklikjes (laag-midden) + gruis."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        t0 = rng.uniform(0, L - 0.05)
        place(out, rng.uniform(0.2, 0.8) * klik(rng.uniform(700, 1600), L=0.04, decay=0.006), t0)
    return norm(out)

def chiselcub4():
    # iemand hakt echt in steen: zware hakslagen (hamer + splijtende steen + brokjes); tussen de slagen klinkt telkens een
    # stuk van de stenen welpenstem (de cry die uit de steen gehakt wordt), lager en voller dan r3; gruis en brokjes na
    L = 0.85
    f, v = eigen([(0, 420), (0.25, 600), (0.45, 640), (1, 380)], [(0, 0.8), (0.4, 1), (1, 0.6)], L)
    x = steenstem(f) * v
    out = leeg(1.3)
    grenzen = [0.0, 0.16, 0.3, 0.43, 0.55, 0.67, 0.78, 0.85]
    for i_, (a, b) in enumerate(zip(grenzen[:-1], grenzen[1:])):
        i, j = int(a * SR), int(b * SR); m = j - i; tt = np.arange(m) / SR
        stuk = x[i:j] * np.exp(-tt / 0.07) * np.minimum(1, tt / 0.003)
        place(out, 0.7 * stuk, a + 0.06)
        place(out, (1.0 if i_ % 2 == 0 else 0.8) * hakslag(rng.uniform(1800, 2300)), a + 0.05)
    laag = leeg(1.3); place(laag, brokjes(1.1, 28), 0.08)
    for _ in range(14):
        place(laag, rng.uniform(0.2, 0.6) * burst(0.015, 800, 4000, 0.004), rng.uniform(0.9, 1.25))
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.05, g=0.14)

def tesserae(L=0.1, aantal=12):
    """Mozaïekstukjes (kleine geglazuurde steentjes) die tegen elkaar klakken: een vlaag piepkleine, heldere, droge
    tikjes (2-4,5 kHz, korte glazige naklank) die over elkaar heen ratelen, geen dreun."""
    out = leeg(L + 0.03)
    for _ in range(aantal):
        m = int(0.012 * SR); tt = np.arange(m) / SR; f = rng.uniform(2000, 4500)
        k_ = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 1.3 * tt)) * np.exp(-tt / 0.0025)
        place(out, rng.uniform(0.3, 1) * (k_ + 0.3 * burst(0.012, 2500, 5500, 0.0015)), rng.uniform(0, L) ** 1.0)
    return norm(out)

def mosaguar4():
    # loopt: bij elke stap ratelt het mozaïek op zijn lijf (vlaag kleine klakkende steentjes, zachte poot eronder, geen
    # klop meer); halverwege de raspende brul (r3), het mozaïek ratelt de hele brul mee; loopt door
    out = leeg(2.5)
    stappen = [0.0, 0.22, 0.47, 0.69, 1.6, 1.82, 2.07]
    for k, t0 in enumerate(stappen):
        place(out, 0.15 * pootstap(), t0)
        place(out, (0.7 if k % 2 else 0.85) * tesserae(0.12, 14), t0 + 0.01)
    f, v = eigen([(0, 420), (0.1, 620), (0.25, 360), (1, 230)], [(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], 0.8)
    n = len(f)
    x = stem(f * (1 + 0.04 * norm(lowpass(rng.normal(0, 1, n), 35))), kantel=0.9)
    rasp = 0.55 + 0.45 * norm(lowpass(rng.normal(0, 1, n), 70))
    x = reso_stabiel(x * rasp, curve([(0, 900), (0.3, 1300), (1, 600)], n), q=2.0) + 0.5 * lowpass(x * rasp, 500)
    place(out, 0.9 * norm(np.tanh(2.0 * norm(x))) * v, 0.78)
    for i in range(8):
        place(out, 0.4 * tesserae(0.1, 10), 0.78 + i * 0.1)
    return eind(norm(out), echo_d=0.05, g=0.14)

def blobble4():
    # ultieme pudding-landing, nu met het natte plakkerige geluid als hoofdzaak: fluit omlaag, SPLETS, en dan blijft hij
    # nat en kleverig nadrillen en loszuigen (dichte stroom natte korrels die in golven meedrilt, sjlops); de chagrijnige
    # drilstem eronder
    out = leeg(2.7)
    place(out, 0.3 * valfluit(), 0.0)
    place(out, 1.0 * splets(0.8), 0.45)
    L = 1.7
    pts = [(0, 160), (0.1, 60)] + [(0.1 + 0.9 * k / 7, 60 + 80 * (k % 2)) for k in range(8)] + [(1, 15)]
    place(out, 1.0 * slijmkorrels(L, pts, lo=120, hi=450, nat=1.5), 0.5)
    place(out, 0.55 * drilstem(1.2), 0.75)
    for t0, f0 in ((1.1, 200), (1.5, 170), (1.9, 140), (2.25, 120)):
        place(out, 0.5 * zuig(0.13, f0), t0)
    laag = leeg(2.7); place(laag, spetters(1.6, 50), 0.47)
    return eind(norm(out) + 0.35 * norm(laag), echo_d=0.08, g=0.18)

def metaalklang(f, L=0.6):
    """Stuk roestig ijzer dat klettert: inharmonische metaalklank (plaat/buis), dof door roest (hoge tonen sterven snel)."""
    n = int(L * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for r, a, d in ((1, 1, 0.25), (2.32, 0.7, 0.12), (4.25, 0.45, 0.06), (6.63, 0.3, 0.03)):
        if f * r < 6000:
            x += a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    return norm(x + 0.6 * burst(L, 400, 4000, 0.01))

def scrapstack4():
    # een hoop roestig afval wordt op een hoop gesmeten: grote klap, dan tuimelend schroot (platen, buizen, bouten)
    # dat klettert en rammelt en tot stilstand komt, roestig geschraap; als slot het zwakke roestkrasje van de hoop zelf
    out = leeg(1.9)
    place(out, 1.0 * norm(np.tanh(2 * norm(inslag(0.6)))) * 0.6, 0.0)
    for _ in range(22):
        t0 = 1.1 * rng.uniform(0, 1) ** 1.7
        place(out, rng.uniform(0.3, 1) * metaalklang(rng.uniform(180, 900), rng.uniform(0.3, 0.6)), t0)
    place(out, 0.5 * schroot(1.2, 40), 0.05)
    n = int(0.5 * SR)
    schraap = reso_stabiel(rng.normal(0, 1, n), curve([(0, 1800), (1, 900)], n), q=5) * env([(0, 0), (0.2, 1), (1, 0)], n)
    place(out, 0.35 * norm(schraap), 0.5)
    f, v = eigen([(0, 300), (0.4, 380), (1, 220)], [(0, 0), (0.1, 1), (1, 0)], 0.4)
    place(out, 0.5 * roestkraak(f, v), 1.35)
    return eind(norm(out), echo_d=0.06, g=0.18)

SOORTEN4 = [('globsnail', globsnail4), ('clionice', clionice4), ('cryomet', cryomet4),
            ('chiselcub', chiselcub4), ('mosaguar', mosaguar4), ('blobble', blobble4), ('scrapstack', scrapstack4)]

# ================= Ronde 5 (Jordi over r4) =================
# "Slakken prima, cryomet mag echt nog veel desastreuzer klinken, alsof die heel hard door de lucht vliegt en er geen
#  terugweg is, maar houd de basis. Chiselcub nog steeds niet genoeg chisel steen geluid, Mosaguar prima voor nu.
#  Blobble klinkt nog steeds niet plakkerig, pudding, plop-achtig genoeg"

def razen(L):
    """Komeet die keihard door de lucht raast: brullende luchtstroom die steeds harder, hoger en dichterbij komt
    (twee resonanties schuiven omhoog, lage rommel zwelt), knetterend ijs dat eraf brandt; versnelt tot de inslag."""
    n = int(L * SR); t = np.arange(n) / SR
    sweep = curve([(0, 250), (0.6, 900), (0.9, 2000), (1, 2800)], n)
    x = reso_stabiel(rng.normal(0, 1, n), sweep, q=2.0) + 0.7 * reso_stabiel(rng.normal(0, 1, n), sweep * 0.5, q=2.5)
    rommel = norm(lowpass(rng.normal(0, 1, n), 150)) * curve([(0, 0.3), (1, 1)], n)
    flap = 1 + 0.25 * np.sin(phase(curve([(0, 6), (1, 30)], n)))          # turbulentie die versnelt
    x = norm(norm(x) * flap + 0.9 * rommel)
    kn = knetter(L, 30, 1500, 5000) * curve([(0, 0.2), (1, 1)], n)
    x = norm(np.tanh(1.8 * (x + 0.35 * kn)))
    return x * curve([(0, 0.05), (0.5, 0.4), (0.9, 0.9), (1, 1)], n)

def cryomet5():
    # r4 als basis (inslag, tweede ineenstorting, ijs-piuw's, brokken, schotsen), maar eerst raast hij 1,6 s keihard door
    # de lucht, steeds sneller, dichterbij en luider, ijs brandt knetterend af; geen terugweg: vlak voor de inslag valt
    # alles even weg (zuig) en dan de klap
    out = leeg(5.1)
    place(out, 1.0 * razen(1.6), 0.0)
    n = int(0.12 * SR); place(out, 0.4 * norm(lowpass(rng.normal(0, 1, n), 400)) * env([(0, 1), (1, 0)], n), 1.6)
    t0 = 1.75
    place(out, 1.0 * inslag(1.5), t0)
    place(out, 0.7 * inslag(1.0), t0 + 0.6)
    place(out, 0.9 * barst(0.3), t0); place(out, 0.7 * barst(0.3), t0 + 0.6)
    groot = ijszang(1.1, 2200, 160, 0.25, helder=0.4) + 0.6 * ijszang(1.1, 2200 / 1.414, 113, 0.25, helder=0.4)
    place(out, 0.9 * ijsecho(norm(lowpass(np.tanh(1.8 * norm(groot)), 4500)), d=0.11, g=0.55, k=5), t0 + 0.07)
    laag = leeg(5.1)
    place(laag, puin(2.6, 45), t0 + 0.04)
    place(laag, schotsen(2.8, 20), t0)
    return eind(norm(out) + 0.5 * norm(laag), echo_d=0.12, g=0.28)

def beitelslag(f=2500, hard=1.0):
    """Hamer op beitel, beitel in steen: heldere stalen 'TSJINK' (korte ring, het beitelgeluid), harde steentik
    eronder, splinterende krak."""
    L = 0.12; n = int(L * SR); t = np.arange(n) / SR
    staal = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.47 * t) * (f * 1.47 < 6000)) * np.exp(-t / 0.03)
    steen = klik(rng.uniform(900, 1300), L=L, decay=0.008)
    krak = burst(L, 1200, 5500, 0.008)
    return norm(hard * staal + 0.7 * steen + 0.6 * krak)

def schraap(L):
    """Beitel die over steen schraapt: korrelig gekras (dichte steenkorreltjes + resonantie die meeschuift)."""
    n = int(L * SR)
    out = np.zeros(n)
    for _ in range(int(L * 500)):
        place(out, rng.uniform(0.2, 1) * burst(0.004, 1500, 5000, 0.001), rng.uniform(0, L - 0.005))
    x = norm(out) + 0.5 * norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 1800), (1, 2600)], n), q=6))
    return norm(x) * env([(0, 0), (0.2, 1), (1, 0)], n)

def chiselcub5():
    # veel meer beitelgeluid: snel tik-tik-tik van hamer op beitel (heldere stalen tsjinks met steen en splinters),
    # tussendoor schraapt de beitel over de steen; de stenen welpenstem (r4) klinkt zachter mee in stukjes tussen de
    # slagen; aan het eind een harde laatste slag en brokjes die wegspringen
    out = leeg(1.45)
    tijden = [0.0, 0.09, 0.18, 0.27, 0.42, 0.5, 0.58, 0.66, 0.74, 0.95]
    for i, t0 in enumerate(tijden):
        place(out, (1.0 if i in (0, 4, 9) else 0.7) * beitelslag(rng.uniform(2300, 2800), 1.2 if i == 9 else 1.0), t0)
    place(out, 0.4 * schraap(0.12), 0.31)
    place(out, 0.4 * schraap(0.16), 0.79)
    f, v = eigen([(0, 420), (0.25, 600), (0.45, 640), (1, 380)], [(0, 0.8), (0.4, 1), (1, 0.6)], 0.9)
    x = steenstem(f) * v
    for a, b in ((0.02, 0.09), (0.11, 0.18), (0.2, 0.27), (0.44, 0.5), (0.52, 0.58), (0.6, 0.66), (0.68, 0.74), (0.76, 0.9)):
        i, j = int(a * SR), int(b * SR); tt = np.arange(j - i) / SR
        place(out, 0.35 * x[i:j] * np.exp(-tt / 0.05) * np.minimum(1, tt / 0.003), a)
    laag = leeg(1.45); place(laag, brokjes(0.45, 40), 0.97); place(laag, 0.5 * brokjes(0.9, 15), 0.05)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.05, g=0.12)

def puddingplop(f, L=0.22, dik=1.0):
    """Dikke puddingplop: de typische 'bloop' van iets stroperigs: lage toon die snel omhoog schiet en meteen dooft,
    met een dik klokje erin (stroperig) en een kleverig tikje bij het loslaten."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = f * (1 + 2.2 * (1 - np.exp(-t / (0.03 * dik))))
    x = np.sin(phase(fr)) + 0.3 * np.sin(phase(2 * fr)) * (2 * fr < 6000)
    x = x * np.exp(-t / (0.05 * dik)) * np.minimum(1, t / 0.002)
    kleef_ = np.zeros(n); place(kleef_, burst(0.008, 800, 3000, 0.0015), 0.005)
    return norm(x + 0.25 * kleef_)

def plakker(L=0.09):
    """Plakkerig: twee kleverige vlakken die van elkaar loskomen: korte 'tsjak' (ritsje kleine tikjes) + mini-zuigplop."""
    out = leeg(L)
    for i in range(6):
        place(out, rng.uniform(0.3, 1) * burst(0.004, 700, 3500, 0.001), i * 0.006 + rng.uniform(0, 0.003))
    place(out, 0.8 * puddingplop(rng.uniform(250, 400), 0.06, 0.5), 0.035)
    return norm(out)

def blobble5():
    # pudding, plop en plakkerig voorop (minder ruis): valfluit, landt met een GIGANTISCHE dikke PLOP (plus een zachte
    # natte klets), dan drilt hij in een reeks puddingplops (groot-klein-groot, steeds trager en lager) met telkens een
    # plakkerige tsjak waar hij loskomt van de grond; chagrijnige drilstem zacht eronder; slot: laatste dikke plop
    out = leeg(2.8)
    place(out, 0.3 * valfluit(), 0.0)
    place(out, 1.0 * puddingplop(55, 0.5, 3.0), 0.45)
    place(out, 0.35 * splets(0.5), 0.45)
    plops = [(0.78, 140, 1.4), (0.95, 220, 1.0), (1.1, 120, 1.6), (1.3, 200, 1.0), (1.48, 105, 1.8), (1.72, 170, 1.2),
             (1.95, 95, 2.0)]
    for t0, f, d in plops:
        place(out, 0.7 * puddingplop(f, 0.25, d), t0)
        place(out, 0.35 * plakker(), t0 + 0.08)
    place(out, 0.3 * drilstem(1.3), 0.8)
    place(out, 0.9 * puddingplop(70, 0.4, 2.5), 2.25)
    place(out, 0.4 * plakker(), 2.35)
    return eind(norm(out), echo_d=0.07, g=0.16)

SOORTEN5 = [('cryomet', cryomet5), ('chiselcub', chiselcub5), ('blobble', blobble5)]

# ================= Ronde 6 (Jordi over r5: "blobble mag korter en nog wat overdrevener, cryomet ietsje korter, chiselcub goed") =================
def cryomet6():
    # r5 ietsje korter: raast 1,3 s i.p.v. 1,6, tweede ineenstorting eerder, puin en schotsen korter (5,3 -> ±4,4 s)
    out = leeg(4.2)
    place(out, 1.0 * razen(1.3), 0.0)
    n = int(0.1 * SR); place(out, 0.4 * norm(lowpass(rng.normal(0, 1, n), 400)) * env([(0, 1), (1, 0)], n), 1.3)
    t0 = 1.42
    place(out, 1.0 * inslag(1.4), t0)
    place(out, 0.7 * inslag(0.9), t0 + 0.5)
    place(out, 0.9 * barst(0.3), t0); place(out, 0.7 * barst(0.3), t0 + 0.5)
    groot = ijszang(1.0, 2200, 160, 0.25, helder=0.4) + 0.6 * ijszang(1.0, 2200 / 1.414, 113, 0.25, helder=0.4)
    place(out, 0.9 * ijsecho(norm(lowpass(np.tanh(1.8 * norm(groot)), 4500)), d=0.11, g=0.55, k=4), t0 + 0.07)
    laag = leeg(4.2)
    place(laag, puin(2.1, 45), t0 + 0.04)
    place(laag, schotsen(2.3, 20), t0)
    out = norm(out) + 0.5 * norm(laag)
    k = int(0.4 * SR); out[-k:] *= np.linspace(1, 0, k)
    return eind(out, echo_d=0.12, g=0.28)

def blobble6():
    # korter en overdrevener: kortere val, een nog dikkere MEGA-PLOP met harde plakkerige tsjak, dan maar vier drilplops
    # die groter en wijder zwiepen (verder omhoog, groot-klein-groot), elk met een vette tsjak; slot één dikke plop
    out = leeg(1.75)
    place(out, 0.3 * valfluit(0.25), 0.0)
    place(out, 1.0 * puddingplop(45, 0.45, 3.5), 0.25)
    place(out, 0.4 * splets(0.4), 0.25)
    place(out, 0.6 * plakker(0.12), 0.4)
    for t0, f, d in ((0.55, 110, 1.8), (0.7, 240, 1.0), (0.84, 95, 2.0), (1.0, 200, 1.2)):
        place(out, 0.85 * puddingplop(f, 0.22, d), t0)
        place(out, 0.55 * plakker(), t0 + 0.07)
    place(out, 0.3 * drilstem(0.8), 0.5)
    place(out, 1.0 * puddingplop(60, 0.4, 3.0), 1.18)
    place(out, 0.6 * plakker(0.12), 1.27)
    return eind(norm(out), echo_d=0.06, g=0.14)

SOORTEN6 = [('cryomet', cryomet6), ('blobble', blobble6)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        # controle: geen piek die het hele bestand domineert (les reso_stabiel), zwaartepunt
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch5/r1')
