#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon' (19 dec): Hitmongroove, Krassault, Shuppetto, Skinguin, Dundragoon,
Alphyena, Bibuilder, Sunova, Krickestro, Solclipse, Lunacrim, Volugo, Batango, Ledinaut.

Jordi: "Tijd om cries te bouwen, ga verder met de nieuwe evolutions van bestaande pokemon".
Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): het geluid van de inspiratie overdreven nadoen,
per soort een eigen klankbron EN een eigen ritme/toonverloop, synthetisch (geen stem, geen opnames, geen geknipte
cries), typelaag erachter die niet overheerst. Allemaal eindevoluties: 1,5-2,0 s, vol en groot.
Gebruik: python3 tools/grounded/fu_cries_evos.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, knock
from fu_cries_batch3 import bl_saw, bl_sq
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel, stoot, bel

rng = np.random.default_rng(57)

# Bandbegrensd (les batch 3): een kale zaag/blokgolf vouwt boven 6,7 kHz terug = vals gesis. De toon wordt uit de fase
# afgeleid, zodat de aanroepen saw(phase(f)) en pulse(ph, duty) gelijk blijven.
def _f(ph):
    return np.abs(np.gradient(ph)) * SR / (2 * np.pi)

def saw(ph):
    return bl_saw(ph, _f(ph)) / 0.6 * 0.55

def pulse(ph, duty):
    f = _f(ph)
    return (bl_saw(ph, f) - bl_saw(ph - 2 * np.pi * duty, f)) / 0.6 * 0.9

def sq(ph):
    return bl_sq(ph, _f(ph)) * 1.2

def drv(y):
    """Vervorming, daarna lowpass zodat de nieuwe boventonen niet terugvouwen."""
    return lowpass(np.tanh(y), 4500)

def leeg(L):
    return np.zeros(int(L * SR))

def ruis(n):
    return rng.normal(0, 1, n)

def fonkel(L, aantal, lo, hi, start=0.0, eind_t=None):
    out = leeg(L); eind_t = eind_t or L - 0.2
    for _ in range(aantal):
        place(out, rng.uniform(0.4, 1) * bel(rng.uniform(lo, hi), 0.25), rng.uniform(start, eind_t))
    return out

# ---------- Hitmongroove (Fighting/Ground, capoeira): berimbau-toque + meia lua-trap ----------
def berimbau(L, f, open_=True):
    """Berimbau: geplukte snaar (Karplus-Strong) + kalebas die open/dicht gaat (wah) = 'dooiing'."""
    n = int(L * SR); d = int(SR / f)
    buf = list(ruis(d) * 0.8); out = np.empty(n)
    for i in range(n):
        v = buf[i % d]
        out[i] = v
        buf[i % d] = 0.996 * 0.5 * (v + buf[(i + 1) % d])
    wah = curve([(0, 500), (0.3, 1500), (1, 700)] if open_ else [(0, 900), (1, 900)], n)
    x = reso_stabiel(out, wah, q=2.5) + 0.4 * out
    return norm(x) * env([(0, 1), (1, 0)], n)

def caxixi(L=0.07):
    """Ratel (caxixi): korte hoge ruisschud."""
    return burst(L, 3000, 6000, 0.02)

def zwiep_laag(L=0.3):
    n = int(L * SR)
    x = reso_stabiel(ruis(n), curve([(0, 300), (0.6, 2200), (1, 600)], n), q=1.0)
    return norm(x) * env([(0, 0), (0.6, 1), (1, 0)], n)

def aarde(L=0.35):
    """Ground: zware landing + wat losse aarde."""
    n = int(L * SR); t = np.arange(n) / SR
    x = stoot(55, L) + 0.4 * lowpass(ruis(n), 900) * np.exp(-t / 0.08)
    return norm(x)

def hitmongroove():
    # ginga-ritme van een capoeira-toque: tsj-tsj DONG-DING (gesyncopeerd), dan de draaitrap (zwiep) en een landing
    L = 1.65; out = leeg(L)
    place(out, 0.45 * caxixi(), 0.00); place(out, 0.45 * caxixi(), 0.12)
    place(out, 1.0 * berimbau(0.45, 98), 0.24)                    # DONG (open, laag)
    place(out, 0.85 * berimbau(0.35, 131, open_=False), 0.50)      # DING (steen tegen de snaar, hoger)
    place(out, 0.45 * caxixi(), 0.62)
    place(out, 0.9 * berimbau(0.55, 98), 0.74)                     # DONG die doorzingt onder de trap
    place(out, 0.8 * zwiep_laag(0.32), 0.95)
    place(out, 0.6 * aarde(0.4), 1.24)
    return eind(out, echo_d=0.07, g=0.2)

# ---------- Krassault (Water/Steel, tank-octopus): rupsband, hydrauliek, twee kanonschoten ----------
def metaalklank(fr, L=0.08):
    """Stalen schakel: inharmonische boventonen (1; 2,4; 3,9), kort."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * fr * m * t) for a, m in ((1, 1), (0.6, 2.41), (0.35, 3.93)))
    return x * np.exp(-t / 0.02)

def hydrauliek(L, pts):
    """Zware stalen kreun: zaag door een smal, langzaam bewegend filter, met trillende wrijving."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 11 * t))
    x = saw(phase(f)) * (0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 23 * t)))
    x = reso_stabiel(x, curve([(0, 600), (1, 1400)], n), q=4) + 0.5 * lowpass(x, 500)
    return norm(drv(1.5 * norm(x))) * env([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], n)

def kanon(L=0.45):
    n = int(L * SR); t = np.arange(n) / SR
    knal = lowpass(ruis(n), 1500) * np.exp(-t / 0.05)
    x = 1.0 * stoot(45, L) + 0.8 * norm(knal) + 0.25 * metaalklank(420, L)
    return norm(drv(2 * norm(x)))

def spat(L=0.4):
    n = int(L * SR)
    return norm(hp(ruis(n), 1500)) * env([(0, 0), (0.05, 1), (1, 0)], n) ** 2

def krassault():
    # rupsband rammelt steeds sneller, hydraulische kreun omhoog, dan BOEM ... BOEM met een plens water
    L = 1.9; out = leeg(L); t, stap = 0.0, 0.11
    while t < 0.65:
        place(out, 0.8 * metaalklank(rng.choice([520, 610, 700])), t)
        t += stap; stap = max(0.045, stap * 0.82)
    place(out, 0.7 * hydrauliek(0.6, [(0, 70), (1, 105)]), 0.35)
    place(out, 1.0 * kanon(), 0.92); place(out, 0.35 * spat(), 0.97)
    place(out, 1.0 * kanon(), 1.30); place(out, 0.35 * spat(), 1.35)
    return eind(out, echo_d=0.12, g=0.28)

# ---------- Shuppetto (Ghost/Dark, poppenspeler): houten klakjes, krakend touw, sinistere lach ----------
def touwkraak(L):
    """Marionettedraad die kraakt: stick-slip (onregelmatige pulsjes) door een hoog filter."""
    n = int(L * SR); out = np.zeros(n); i = 0
    while i < n:
        out[i] = 1; i += int(SR / rng.uniform(55, 90))
    return norm(reso_stabiel(out, np.full(n, 1700), q=6)) * env([(0, 0), (0.2, 1), (1, 0)], n)

def heh(L, f0, f1):
    """Sinister 'heh': nasale, zoemende pulsgolf, korte aanzet, zakt een beetje."""
    n = int(L * SR); t = np.arange(n) / SR
    ph = phase(curve([(0, f0), (1, f1)], n))
    x = pulse(ph, 0.15) + 0.5 * saw(ph * 0.5)
    x = reso_stabiel(x, np.full(n, 1100), q=3) + 0.4 * lowpass(x, 700)
    return norm(drv(1.8 * norm(x))) * env([(0, 0), (0.08, 1), (0.6, 0.7), (1, 0)], n)

def miniblip(f):
    n = int(0.09 * SR); t = np.arange(n) / SR
    return np.sin(phase(curve([(0, f), (1, f * 1.4)], n))) * np.exp(-t / 0.03)

def shuppetto():
    # twee houten klakjes (de poppenspeler pakt de kruizen), krakende draden, 'heh-heh-heh' dat in halve tonen
    # zakt, dan een lange lage uithaal; twee mini-Shuppets piepen mee
    L = 1.85; out = leeg(L)
    place(out, 0.7 * knock(780, L=0.05, decay=0.01), 0.00); place(out, 0.7 * knock(640, L=0.05, decay=0.01), 0.09)
    place(out, 0.35 * touwkraak(0.35), 0.12)
    for i, f in enumerate((330, 311, 294, 277)):
        place(out, 0.9 * heh(0.13, f, f * 0.94), 0.38 + i * 0.15)
    lang = heh(0.75, 262, 150)
    place(out, 1.0 * lang, 0.98)
    place(out, 0.3 * miniblip(1500), 0.62); place(out, 0.3 * miniblip(1750), 0.92)
    n = len(out); t = np.arange(n) / SR
    schaduw = lowpass(saw(phase(np.full(n, 55))), 300) * env([(0, 0), (0.4, 0.3), (0.8, 1), (1, 0)], n)
    return eind(norm(out) + 0.2 * norm(schaduw), echo_d=0.1, g=0.3)

# ---------- Skinguin (Ice/Water, koningspinguïn op ski's): skizwiep + trompetterende roep ----------
def zwiep_ski(L):
    n = int(L * SR)
    x = reso_stabiel(ruis(n), curve([(0, 1200), (0.5, 4000), (1, 1800)], n), q=1.2)
    return norm(x) * env([(0, 0), (0.45, 1), (1, 0)], n)

def trompetroep(L, pts):
    """Koningspinguïn: twee stemmen (iets andere toon -> zweving) die snel pulseren ('trrraaa')."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    puls = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * curve([(0, 16), (1, 22)], n) * t))
    puls = lowpass(puls, 120)
    x = saw(phase(f)) + 0.8 * saw(phase(f * 1.07)) + 0.3 * np.sin(phase(f * 2))
    x = reso_stabiel(x, curve([(0, 1000), (0.3, 1900), (1, 1300)], n), q=2.0) + 0.3 * x
    return norm(drv(1.4 * norm(x)) * puls) * env([(0, 0), (0.06, 1), (0.8, 0.9), (1, 0)], n)

def ijskraak(L, aantal=8):
    out = leeg(L)
    for _ in range(aantal):
        place(out, rng.uniform(0.4, 1) * knock(rng.uniform(1900, 3200), L=0.02, decay=0.003), rng.uniform(0, L - 0.05))
    return out

def skinguin():
    # piste af: korte skizwiep met ijsgeknisper, dan één lange trompetroep die stijgt, blijft hangen en terugzakt
    L = 1.75; out = leeg(L)
    place(out, 0.6 * zwiep_ski(0.35), 0.0)
    place(out, 0.4 * ijskraak(0.4), 0.05)
    place(out, 1.0 * trompetroep(1.25, [(0, 330), (0.25, 470), (0.7, 440), (1, 350)]), 0.28)
    return eind(out, echo_d=0.09, g=0.25)

# ---------- Dundragoon (Dragon/Normal, lome draak): gapende brul + boortje ----------
def gaap(L, pts):
    """Lome drakengaap: ruwe zaag, filter gaat open en dicht als een bek, trage wiebel."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.025 * np.sin(2 * np.pi * 3.2 * t))
    x = saw(phase(f)) + 0.7 * saw(phase(f * 1.008)) + 0.5 * sq((phase(f * 0.5)))
    x *= 0.75 + 0.25 * np.sin(2 * np.pi * 31 * t)                  # drakengrom
    x = reso_stabiel(x, curve([(0, 400), (0.45, 1500), (0.8, 900), (1, 350)], n), q=1.6) + 0.4 * lowpass(x, 400)
    return norm(drv(1.6 * norm(x))) * env([(0, 0), (0.2, 1), (0.8, 0.85), (1, 0)], n)

def boortje(L):
    """Dunsparce-boorstaart: korte zoemende 'brrrt' die oploopt."""
    n = int(L * SR); t = np.arange(n) / SR
    x = saw(phase(curve([(0, 260), (1, 520)], n))) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t)))
    return norm(reso_stabiel(x, np.full(n, 1800), q=2)) * env([(0, 0), (0.1, 1), (0.8, 1), (1, 0)], n)

def dundragoon():
    # lui: brommend wakker worden, dan één trage, lange gaap-brul die opengaat en wegzakt, op het eind 'brrrt' + hupje
    L = 1.95; out = leeg(L)
    place(out, 0.6 * gaap(0.4, [(0, 85), (1, 80)]), 0.0)
    place(out, 1.0 * gaap(1.05, [(0, 90), (0.35, 175), (0.7, 150), (1, 70)]), 0.3)
    place(out, 0.4 * boortje(0.28), 1.38)
    n = int(0.12 * SR); tt = np.arange(n) / SR
    hup = pulse(phase(curve([(0, 220), (1, 330)], n)), 0.3) * np.exp(-tt / 0.05)
    place(out, 0.2 * lowpass(hup, 2500), 1.7)
    return eind(out, echo_d=0.08, g=0.22)

# ---------- Alphyena (Dark/Fighting, hyena-clanleider): whoop + gegiechel ----------
def whoop(L, pts):
    """Gevlekte hyena 'ooo-WHUP': ronde, holle toon die lang omhoog trekt (sinus + zaag, filter volgt de toon)."""
    n = int(L * SR)
    f = curve(pts, n)
    x = np.sin(phase(f)) + 0.35 * saw(phase(f)) + 0.2 * np.sin(phase(f * 2))
    x = reso_stabiel(x, f * 1.8, q=1.5) + 0.6 * x
    return norm(x) * env([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], n)

def giechel(L, f):
    """Hyena-'giggle': hoge, ruwe staccato-noot die zakt."""
    n = int(L * SR); t = np.arange(n) / SR
    ph = phase(curve([(0, f), (1, f * 0.8)], n))
    x = saw(ph) + 0.6 * pulse(ph * 0.5, 0.3) * (0.5 + 0.5 * np.sin(2 * np.pi * 45 * t))
    x = reso_stabiel(x, np.full(n, f * 2.2), q=2.5) + 0.3 * x
    return norm(drv(1.5 * norm(x))) * env([(0, 0), (0.1, 1), (0.5, 0.6), (1, 0)], n)

def alphyena():
    # één lange whoop die omhoog trekt, dan het gegiechel: steeds sneller en lager, met een lage grom eronder en een stoot
    L = 1.85; out = leeg(L)
    place(out, 0.6 * whoop(0.55, [(0, 280), (0.6, 520), (1, 760)]), 0.0)
    t, stap, f = 0.6, 0.1, 980
    while t < 1.5:
        place(out, 1.0 * giechel(stap * 0.85, f), t)
        t += stap; stap = max(0.055, stap * 0.9); f *= 0.96
    n = len(out); tt = np.arange(n) / SR
    grom = lowpass(saw(phase(np.full(n, 65))) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * tt)), 450)
    grom *= env([(0, 0), (0.3, 0), (0.45, 1), (0.85, 1), (1, 0)], n)
    place(out, 0.7 * stoot(60, 0.2), 0.58)
    return eind(norm(out) + 0.3 * norm(grom), echo_d=0.08, g=0.22)

# ---------- Bibuilder (Water/Fighting, bouwvakker-bever): staartklap, druk geknaag, gezeur ----------
def staartklap(L=0.3):
    n = int(L * SR); t = np.arange(n) / SR
    klap = lowpass(ruis(n), 3000) * np.exp(-t / 0.015)
    return norm(0.8 * stoot(80, L) + norm(klap) + 0.7 * spat(L))

def tok(fr):
    """Houten klop/knaagtik: getoond + houtig ruisje."""
    n = int(0.05 * SR); t = np.arange(n) / SR
    return knock(fr, L=0.05, decay=0.012) + 0.3 * lowpass(ruis(n), 2500) * np.exp(-t / 0.006)

def zeur(L, pts):
    """Bever-zeur: nasale, ietwat knorrige zaag met vaste neusresonantie."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.02 * np.sin(2 * np.pi * 9 * t))
    x = saw(phase(f)) + 0.4 * saw(phase(f * 0.5))
    x = reso_stabiel(x, np.full(n, 1600), q=3) + 0.5 * reso_stabiel(x, f * 2, q=2)
    return norm(drv(1.6 * norm(x))) * env([(0, 0), (0.1, 1), (0.8, 0.9), (1, 0)], n)

def bibuilder():
    # PATS (staart op het water), dan druk getok/geknaag (snel, onregelmatig), kort zeurtje omhoog-omlaag, laatste harde tik
    L = 1.6; out = leeg(L)
    place(out, 1.0 * staartklap(), 0.0)
    t = 0.3
    while t < 0.85:
        place(out, 1.0 * tok(rng.choice([520, 600, 690])), t)
        t += rng.choice([0.05, 0.06, 0.08])
    place(out, 0.7 * zeur(0.5, [(0, 300), (0.4, 420), (1, 260)]), 0.9)
    place(out, 0.8 * tok(480) + 0, 1.42); place(out, 0.6 * stoot(70, 0.15), 1.42)
    return eind(out, echo_d=0.07, g=0.2)

# ---------- Sunova (Grass/Cosmic, kosmische zonnebloem, heel blij): zonsopkomst + blij gegiechel + bloei ----------
def zonakkoord(L, grond):
    """Warme majeurgloed die aanzwelt (sinussen + zachte zaag, langzame zweving)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * (np.sin(2 * np.pi * grond * m * t * (1 + 0.003 * np.sin(2 * np.pi * 0.7 * t))) + 0.2 * saw(phase(np.full(n, grond * m))))
            for a, m in ((1, 1), (0.7, 1.25), (0.6, 1.5), (0.4, 2)))
    return norm(lowpass(x, 2500)) * env([(0, 0), (0.6, 1), (1, 0.7)], n)

def blij(L, f_lo, f_hi, rate):
    """Blij gegiechel: heldere FM-toon die snel heen en weer springt (grote terts), stijgt."""
    n = int(L * SR); t = np.arange(n) / SR
    sprong = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * rate * t))
    sprong = lowpass(sprong, 60)
    f = curve([(0, f_lo), (1, f_hi)], n) * (1 + 0.25 * sprong)
    ph = phase(f)
    x = np.sin(ph + 0.9 * np.sin(2 * ph))
    return norm(x) * env([(0, 0), (0.1, 1), (0.85, 0.9), (1, 0)], n)

def sunova():
    # zon komt op (warme gloed zwelt), daaruit een blij, huppelend gegiechel dat stijgt, dan een bloei: majeurdrieklank-belletjes omhoog
    L = 1.9; out = leeg(L)
    place(out, 0.5 * zonakkoord(1.6, 196), 0.0)
    place(out, 0.9 * blij(0.75, 520, 780, 9.5), 0.45)
    for i, f in enumerate((1047, 1319, 1568, 2093)):
        place(out, 0.55 * bel(f, 0.5), 1.18 + i * 0.07)
    place(out, 0.3 * fonkel(L, 10, 1700, 2400, 1.2, 1.6), 0)
    n = len(out)
    blad = leeg(L)
    for tt in (0.2, 0.55, 0.9):
        m = int(0.08 * SR); place(blad, rng.uniform(0.5, 1) * hp(ruis(m), 2500) * np.hanning(m), tt)
    return eind(norm(out) + 0.08 * norm(blad), echo_d=0.1, g=0.28)

# ---------- Krickestro (Bug/Fairy, dirigent-krekel): tik-tik met het stokje, krekelorkest zwelt aan ----------
def krekel(L, fr, tempo, start_vol=0.2):
    """Krekelstridulatie: draaggolf met pulsjes (syllaben van 3 tandjes), aanzwellend."""
    n = int(L * SR); t = np.arange(n) / SR
    syl = ((t * tempo) % 1)
    tandjes = (syl < 0.5) * (0.5 + 0.5 * np.cos(2 * np.pi * syl * 6))
    x = np.sin(2 * np.pi * fr * t) * lowpass(tandjes.astype(float), 400)
    return x * env([(0, start_vol), (0.85, 1), (1, 0)], n)

def krickestro():
    # tik-tik (stokje op de lessenaar), adem, dan drie krekels in een majeurakkoord die samen aanzwellen (tutti),
    # afslag met een harde slotnoot en een feeënfonkeling
    L = 1.9; out = leeg(L)
    place(out, 0.8 * knock(2100, L=0.04, decay=0.006), 0.0); place(out, 0.8 * knock(2100, L=0.04, decay=0.006), 0.18)
    for fr, tempo, vol in ((2093, 7.0, 0.3), (2637, 7.0, 0.15), (3136, 7.0, 0.05)):
        place(out, 0.5 * krekel(1.05, fr, tempo, vol), 0.42)
    n = int(0.35 * SR); t = np.arange(n) / SR
    slot = sum(np.sin(2 * np.pi * f * t) for f in (1047, 1319, 1568, 2093)) * np.exp(-t / 0.12)
    place(out, 0.6 * norm(slot), 1.47)
    place(out, 0.7 * knock(1800, L=0.04, decay=0.006), 1.47)
    place(out, 0.3 * fonkel(L, 8, 1800, 2400, 1.5, 1.7), 0)
    return eind(out, echo_d=0.1, g=0.3)

# ---------- Solclipse (Rock/Cosmic, zonsverduistering): zon-dreun zwelt, stenen schuren, 'diamantring' ----------
def zondreun(L, pts):
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = np.sin(phase(f)) + 0.6 * np.sin(phase(f * 2.003)) + 0.5 * saw(phase(f * 1.5)) * (0.6 + 0.4 * np.sin(2 * np.pi * 4 * t))
    x = reso_stabiel(x, curve([(0, 300), (0.8, 1600), (1, 900)], n), q=1.3) + 0.6 * lowpass(x, 350)
    return norm(drv(1.5 * norm(x))) * env([(0, 0), (0.75, 1), (0.85, 1), (1, 0)], n)

def schuur(L):
    """Zwevende stenen die langs elkaar schuren: lage ratelende ruis met losse tikjes."""
    n = int(L * SR); t = np.arange(n) / SR
    x = lowpass(ruis(n), 500) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t)))
    x = norm(x)
    for _ in range(int(L * 12)):
        place(x, rng.uniform(0.3, 0.7) * knock(rng.uniform(180, 380), L=0.05, decay=0.01), rng.uniform(0, L - 0.06))
    return norm(x)

def corona(L):
    """Zonnevlam: heldere ruis die omhoog veegt."""
    n = int(L * SR)
    x = reso_stabiel(ruis(n), curve([(0, 800), (0.5, 3200), (1, 1500)], n), q=1.0)
    return norm(x) * env([(0, 0), (0.3, 1), (1, 0)], n)

def solclipse():
    # één lange, langzaam stijgende zon-dreun met schurende stenen eronder; op de top flitst de 'diamantring' (één
    # heldere klank) met een coronavlam, dan valt het licht weg
    L = 2.0; out = leeg(L)
    place(out, 1.0 * zondreun(1.75, [(0, 55), (0.75, 98), (1, 92)]), 0.0)
    place(out, 0.35 * schuur(1.8), 0.0)
    n = int(0.6 * SR); t = np.arange(n) / SR
    ring = (np.sin(2 * np.pi * 1760 * t) + 0.5 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t / 0.15)
    place(out, 0.7 * ring, 1.3)
    place(out, 0.5 * corona(0.55), 1.25)
    return eind(out, echo_d=0.13, g=0.3)

# ---------- Lunacrim (Rock/Cosmic, brokkelende bloedmaan): drie dalende hartslag-dreunen + gebrokkel ----------
def maanhuil(L, pts):
    """Bloedmaan: klagende, zwevende toon met tremolo (twee ontstemde blokgolven), gedempt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = pulse(phase(f), 0.35) + pulse(phase(f * 1.012), 0.35) + 0.5 * np.sin(phase(f * 0.5))
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * 6.5 * t)
    x = lowpass(x, 1300)
    return norm(x) * env([(0, 0), (0.1, 1), (0.7, 0.8), (1, 0)], n)

def gruis(L, dichtheid=40):
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.2, 0.8) * knock(rng.uniform(300, 900), L=0.03, decay=0.005), rng.uniform(0, L - 0.04))
    return norm(out)

def lunacrim():
    # klop... klop... klooop: drie zware hartslagen, elke keer lager, met een klagende maantoon die mee zakt;
    # puin brokkelt er los omheen (niet op de tel)
    L = 2.0; out = leeg(L)
    for i, (t0, f) in enumerate(((0.0, 196), (0.5, 175), (1.0, 147))):
        place(out, 0.9 * stoot(48, 0.3), t0); place(out, 0.6 * stoot(48, 0.25), t0 + 0.14)
        lang = 0.45 if i < 2 else 0.95
        place(out, 0.75 * maanhuil(lang, [(0, f * 1.06), (1, f * 0.94 if i < 2 else f * 0.7)]), t0 + 0.05)
    place(out, 0.3 * gruis(1.9), 0.05)
    return eind(out, echo_d=0.15, g=0.32)

# ---------- Volugo (Electric/Flying, wingsuit-colugo): wind zwelt, doppler-gil scheert voorbij, vonken ----------
def windruk(L):
    n = int(L * SR)
    x = reso_stabiel(ruis(n), curve([(0, 300), (1, 1400)], n), q=0.9)
    return norm(x) * env([(0, 0), (0.9, 1), (1, 0.6)], n)

def dopplergil(L, f):
    """Colugo-gil (schel, nasaal) die voorbijscheert: toon hoog -> laag, luid in het midden."""
    n = int(L * SR); t = np.arange(n) / SR
    fc_ = curve([(0, f * 1.25), (0.4, f * 1.2), (0.55, f), (1, f * 0.78)], n)
    ph = phase(fc_)
    x = saw(ph) + 0.5 * pulse(ph, 0.2)
    x = reso_stabiel(x, fc_ * 2.5, q=2) + 0.3 * x
    return norm(drv(1.5 * norm(x))) * env([(0, 0), (0.45, 1), (0.6, 1), (1, 0)], n)

def vonk(L=0.05):
    n = int(L * SR)
    return hp(ruis(n), 2500) * np.exp(-np.arange(n) / SR / 0.01) * np.sign(np.sin(2 * np.pi * 50 * np.arange(n) / SR) + 0.5)

def volugo():
    # wind die aanzwelt (de duik), dan één schelle gil die voorbijscheert (doppler), vonken knetteren in het kielzog
    L = 1.6; out = leeg(L)
    place(out, 0.6 * windruk(0.75), 0.0)
    place(out, 1.0 * dopplergil(0.75, 880), 0.55)
    for _ in range(9):
        place(out, rng.uniform(0.3, 0.6) * vonk(), rng.uniform(0.95, 1.45))
    return eind(out, echo_d=0.08, g=0.24)

# ---------- Batango (Electric/Flying, fruitvampier): ruziënd gekwetter, twee honks, ondersteboven ----------
def kwetter_vleer(L, f):
    n = int(L * SR); t = np.arange(n) / SR
    ph = phase(curve([(0, f), (0.5, f * 1.25), (1, f * 0.9)], n))
    x = saw(ph) * (0.6 + 0.4 * np.sin(2 * np.pi * 70 * t))
    return norm(reso_stabiel(x, np.full(n, f * 2), q=3)) * env([(0, 0), (0.1, 1), (1, 0)], n)

def honk(L, f):
    """Hamerkopvleerhond-'honk': luide, nasale blokgolf met smalle neusresonantie."""
    n = int(L * SR)
    ph = phase(curve([(0, f * 0.95), (0.3, f), (1, f * 0.97)], n))
    x = pulse(ph, 0.3)
    x = reso_stabiel(x, np.full(n, 900), q=4) + 0.5 * reso_stabiel(x, np.full(n, 2100), q=3)
    return norm(drv(2 * norm(x))) * env([(0, 0), (0.05, 1), (0.8, 0.9), (1, 0)], n)

def vleugelflap(L=0.12):
    n = int(L * SR)
    return norm(reso_stabiel(ruis(n), np.full(n, 700), q=1)) * env([(0, 0), (0.3, 1), (1, 0)], n)

def batango():
    # ondersteboven: het gekwetter zwelt áán uit niets en breekt af, twee honks, vleugels klappen dicht, stroomzoem
    L = 1.65; out = leeg(L); t = 0.0
    while t < 0.65:
        place(out, 0.6 * kwetter_vleer(rng.uniform(0.04, 0.07), rng.uniform(1500, 2300)), t)
        t += rng.uniform(0.04, 0.09)
    out = 0.9 * norm(out)
    out *= env([(0, 0.25), (0.39, 1), (0.4, 0.0), (1, 0)], len(out))   # zwelt aan en knapt af (omgekeerd)
    place(out, 0.65 * honk(0.22, 280), 0.72)
    place(out, 0.65 * honk(0.32, 250), 1.0)
    place(out, 0.5 * vleugelflap(), 1.38); place(out, 0.4 * vleugelflap(), 1.48)
    n = len(out); tt = np.arange(n) / SR
    zoem = np.sign(np.sin(2 * np.pi * 60 * tt)) * sq(2 * np.pi * 1200 * tt) * env([(0, 0), (0.4, 0), (0.6, 1), (1, 0)], n)
    return eind(norm(out) + 0.08 * zoem, echo_d=0.07, g=0.22)

# ---------- Ledinaut (Bug/Cosmic, ruimtesuperheld): fanfare 'ta-DAAA', dan wegraketten met keverzoem ----------
def fanfare(L, f):
    """Heldhaftige koper-achtige toon, licht robotachtig (FM met metalen ratio)."""
    n = int(L * SR); t = np.arange(n) / SR
    idx = curve([(0, 3.0), (0.15, 1.6), (1, 1.2)], n)
    ph = phase(np.full(n, f) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)))
    x = np.sin(ph + idx * np.sin(ph * 1.0)) + 0.5 * saw(ph) + 0.25 * np.sin(ph * 2.01 + np.sin(ph * 3.5))
    x = lowpass(x, 3200)
    return norm(x) * env([(0, 0), (0.04, 1), (0.85, 0.9), (1, 0)], n)

def raketzoem(L):
    """Keverschilden open + raket: zoemende vleugels (pulsgolf ±150 Hz) en een ruisstraal die wegschiet."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, 140), (1, 240)], n)
    vl = pulse(phase(f), 0.2) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 35 * t)))
    vl = reso_stabiel(vl, np.full(n, 1400), q=1.5)
    straal = reso_stabiel(ruis(n), curve([(0, 600), (1, 3500)], n), q=1.0)
    x = norm(vl) + 0.8 * norm(straal)
    return norm(x) * env([(0, 0), (0.15, 1), (0.6, 0.8), (1, 0)], n)

def ledinaut():
    # ta-DAAA (kwart omhoog, held landt), dan de raket aan: zoem en straal die omhoog wegschieten, sterrenfonkel
    L = 1.9; out = leeg(L)
    place(out, 0.9 * fanfare(0.16, 392), 0.0)
    place(out, 1.0 * fanfare(0.7, 523), 0.18)
    place(out, 0.7 * raketzoem(0.9), 0.82)
    place(out, 0.25 * fonkel(L, 10, 1700, 2400, 1.1, 1.65), 0)
    return eind(out, echo_d=0.09, g=0.25)

SOORTEN = [('hitmongroove', hitmongroove), ('krassault', krassault), ('shuppetto', shuppetto), ('skinguin', skinguin),
           ('dundragoon', dundragoon), ('alphyena', alphyena), ('bibuilder', bibuilder), ('sunova', sunova),
           ('krickestro', krickestro), ('solclipse', solclipse), ('lunacrim', lunacrim), ('volugo', volugo),
           ('batango', batango), ('ledinaut', ledinaut)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r1')
