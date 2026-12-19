#!/usr/bin/env python3
"""Cries batch 9 (19 dec): Missingraph., Errorlog, Malhydra, Guaraneye, Guarangle, Pecklith, Terroraxe, Glyptot, Glyptitan.

De laatste New-soorten zonder cry. Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): het geluid van de inspiratie
overdreven, per soort een eigen klankbron en een eigen ritme, altijd een stem met een toonlijn, evoluties volgen het motief
van de voorganger (groter, lager), vroege soorten kort en klein.
Jordi tijdens het werk: "pecklith en terroraxe mogen echt krijsen"; "de missingraph. lijn moeten allemaal echt heel glitchy
klinken" -> de corruptie zit door de hele cry (haperende herhalingen, toonsprongen, uitvallers, kapotte stukjes).
Gebruik: python3 tools/grounded/fu_cries_batch9.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write, breuk
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel
from fu_cries_batch3 import bl_saw, bl_sq
from fu_cries_batch5 import klik
from fu_cries_batch6 import explosie
from fu_cries_batch7 import hoogspanning, onder
from fu_cries_regionaal import vervorm, roofkreet

rng = np.random.default_rng(109)

def leeg(L):
    return np.zeros(int(L * SR))

def ruis(n):
    return rng.normal(0, 1, n)

# ---------- Missingraph. -> Errorlog -> Malhydra (Electric -> Electric/Bug): glitch, bug, virus ----------
# Lijnmotief: een digitale stem (GBA-blokgolf, "bwii-oo?") die kapotgaat zoals een gecorrumpeerde ROM: een stukje blijft
# hangen (buffer herhaalt), springt van toonhoogte, speelt achterstevoren, valt weg, wordt grof (minder bits/samplerate).
# Geen ruis als laag: de corruptie gebeurt áán de stem zelf.
def digistem(L, pts, duty=0.25, kmax=40):
    n = int(L * SR)
    f = curve(pts, n)
    ph = phase(f)
    x = bl_sq(ph, f, kmax=kmax) + 0.35 * bl_saw(ph * 2, f * 2, kmax=kmax // 2)   # GBA-kanaal 1/2-achtig
    return norm(x)

def crush(x, hold=3, bits=4):
    """Grof maken: sample-and-hold (<= 4) en weinig bits, daarna lowpass (Nyquist-spiegels weg)."""
    y = np.repeat(x[::hold], hold)[:len(x)]
    q = 2 ** (bits - 1)
    y = np.round(y * q) / q
    return norm(lowpass(y, 3600))

def hapering(x, t0, seg, keer, krimp=1.0):
    """Buffer blijft hangen: het stuk [t0, t0+seg] keer herhaald (eventueel steeds korter = versnellen)."""
    i = int(t0 * SR); out = []
    s = seg
    for k in range(keer):
        m = max(int(s * SR), 20)
        stuk = x[i:i + m].copy()
        stuk[-8:] *= np.linspace(1, 0, 8) if len(stuk) >= 8 else 1
        out.append(stuk); s *= krimp
    return np.concatenate(out)

def toonsprong(x, factor):
    """Stuk op een andere snelheid afspelen (toon springt, zoals een verkeerde pointer naar een andere samplerate)."""
    n = int(len(x) / factor)
    return np.interp(np.arange(n) * factor, np.arange(len(x)), x)

def plak(*stukken):
    return np.concatenate([np.atleast_1d(s) for s in stukken])

def gat(L):
    return np.zeros(int(L * SR))

def tik_digi(L=0.012):
    """Harde digitale klik (DC-sprong) waar de data breekt."""
    n = int(L * SR)
    return np.concatenate([np.ones(n // 2), -np.ones(n - n // 2)]) * np.exp(-np.arange(n) / (n / 2))

def missingraph():
    # één klein vragend "bwii-oo?" dat de game niet goed kan lezen: begint, blijft hangen, springt een octaaf omhoog,
    # speelt achterstevoren, valt weg, komt terug op de verkeerde toon en eindigt als grof blokje dat afkapt
    s = digistem(0.6, [(0, 520), (0.3, 880), (1, 640)])
    s *= env([(0, 0), (0.03, 1), (0.85, 0.9), (1, 0.6)], len(s))
    delen = plak(
        s[:int(0.10 * SR)],
        hapering(s, 0.10, 0.035, 5),                  # "bwi-i-i-i-i"
        tik_digi(), gat(0.03),
        toonsprong(s[int(0.18 * SR):int(0.30 * SR)], 2.0),   # octaaf omhoog
        s[int(0.20 * SR):int(0.34 * SR)][::-1],       # achterstevoren
        gat(0.045), tik_digi(),
        crush(toonsprong(s[int(0.30 * SR):int(0.50 * SR)], 0.75), hold=4, bits=3),   # verkeerde toon, grof
        hapering(crush(s, 3, 3), 0.48, 0.022, 4),
        s[int(0.50 * SR):] * 0.9,
    )
    out = leeg(len(delen) / SR + 0.08)
    place(out, delen, 0.0)
    place(out, onder(hoogspanning(len(out) / SR, 100) * env([(0, 0), (0.1, 1), (0.9, 1), (1, 0)], len(out)), delen, 0.18), 0)
    f = int(0.004 * SR); out[-int(0.08 * SR) - f:-int(0.08 * SR)] *= np.linspace(1, 0, f)   # kapt hard af
    return eind(out, echo_d=0.05, g=0.08)

def ha(L, f0, f1):
    """Eén digitale lach-lettergreep: blokgolfstem die snel opengaat en dichtvalt (wah), zakt van toon."""
    x = digistem(L, [(0, f0), (0.25, f0 * 1.05), (1, f1)])
    n = len(x)
    x = reso_stabiel(x, curve([(0, 700), (0.2, 2300), (1, 900)], n), q=2.2) + 0.4 * x
    return norm(x) * env([(0, 0), (0.06, 1), (0.6, 0.7), (1, 0)], n)

def errorbiep(L, f):
    n = int(L * SR)
    x = bl_sq(phase(np.full(n, float(f))), np.full(n, float(f)), kmax=25)
    return norm(x) * env([(0, 0), (0.02, 1), (0.85, 1), (1, 0)], n)

def errorlog():
    # Missingraph.'s "bwii" hapert even, dan breekt een gemene schaterlach los "ha-ha-ha-HA" die zakt; de lach loopt vast,
    # elk "ha" wordt door de corruptie anders (toonsprong, achterstevoren, grof), de laatste blijft hangen en versnelt tot
    # een zoem; dan een foutmelding: twee lage biepjes
    s = digistem(0.25, [(0, 480), (1, 820)])
    s *= env([(0, 0), (0.05, 1), (1, 0.8)], len(s))
    lach = []
    fs = [(760, 620), (700, 560), (820, 600), (640, 470), (900, 520)]
    for k, (a, b) in enumerate(fs):
        h = ha(0.11, a, b)
        if k == 1: h = toonsprong(h, 1.5)
        if k == 2: h = h[::-1]
        if k == 3: h = crush(h, 4, 3)
        lach += [h, gat(0.025 if k % 2 else 0.05)]
    vast = hapering(ha(0.13, 680, 420), 0.02, 0.05, 11, krimp=0.8)
    delen = plak(
        s[:int(0.08 * SR)], hapering(s, 0.08, 0.03, 3), tik_digi(), gat(0.04),
        *lach,
        vast, tik_digi(), gat(0.07),
        0.55 * errorbiep(0.13, 196), gat(0.05), 0.55 * errorbiep(0.22, 147),
    )
    out = leeg(len(delen) / SR + 0.05)
    place(out, delen, 0.0)
    place(out, onder(hoogspanning(len(out) / SR, 100), delen, 0.15) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], len(out)), 0)
    return eind(out, echo_d=0.05, g=0.1)

def malhydra():
    # Errorlogs lach, lager; dan kopieert hij zich: de lach komt terug in 2, dan 4, dan 6 kopieën die elk net anders
    # gecorrumpeerd zijn en over elkaar heen lachen; alles loopt vast in één enorme hapering die omlaag zakt (systeem
    # crasht), harde klik, stilte, één lage foutbiep
    def lach(f0, stap=0.13, n=4, kap=0):
        d = []
        for k in range(n):
            h = ha(0.12, f0 * (1.1 - 0.06 * k), f0 * (0.85 - 0.06 * k))
            if (k + kap) % 3 == 1: h = toonsprong(h, 1.33)
            if (k + kap) % 3 == 2: h = h[::-1]
            if (k + kap) % 4 == 3: h = crush(h, 4, 3)
            d += [h, gat(max(0.0, stap - 0.12) + 0.01)]
        return plak(*d)
    L = 3.3; out = leeg(L)
    eerst = lach(560)
    place(out, eerst, 0.0)
    t = len(eerst) / SR
    kopie = [(2, 0.0), (4, 0.42), (6, 0.82)]
    for aantal, dt in kopie:
        for c in range(aantal):
            fac = 2 ** (rng.choice([-7, -5, -3, 0, 2, 4, 7]) / 12)
            x = lach(560 * fac, stap=rng.uniform(0.1, 0.15), n=3, kap=c)
            if c % 2: x = crush(x, 3, 4)
            place(out, (0.75 / np.sqrt(aantal)) * x, t + dt + rng.uniform(0, 0.12))
    t2 = t + 1.25
    # alles loopt vast: één stuk van de wolk blijft hangen, steeds korter en lager (tape-stop van de crash)
    stuk = out[int((t2 - 0.08) * SR):int(t2 * SR)].copy()
    vast = []
    for k in range(14):
        vast.append(toonsprong(stuk, 1.0 - 0.05 * k))
    vast = crush(plak(*vast), 3, 4) * env([(0, 1), (0.8, 1), (1, 0.2)], sum(len(v) for v in vast))
    out[int(t2 * SR):] = 0
    place(out, vast, t2)
    t3 = t2 + len(vast) / SR
    place(out, tik_digi(0.02), t3)
    place(out, 0.8 * errorbiep(0.35, 98), t3 + 0.16)
    out = out[:int((t3 + 0.56) * SR)]
    place(out, onder(hoogspanning(t3, 100), out, 0.15) * env([(0, 0), (0.1, 1), (1, 1)], int(t3 * SR)), 0)
    return eind(out, echo_d=0.06, g=0.12)

# ---------- Guaraneye -> Guarangle (Grass/Ghost): kruipende guaraná-liaan met ogen ----------
# Lijnmotief: de liaan kraakt als stem (een getoonde kraak = stick-slip, zoals een deur die langzaam opengaat: "iiieeeh?"),
# daarna gaan de ogen open (natte "plik"-jes). Onbehaaglijk, geen bubbel en geen schone sinus.
def kraakstem(L, pts, hout=(520, 1250, 2400), jitter=0.18):
    n = int(L * SR)
    rate = curve(pts, n) * (1 + jitter * norm(lowpass(ruis(n), 25)))
    ph = np.cumsum(rate) / SR
    tik = (np.diff(np.floor(ph), prepend=0) > 0) * rng.uniform(0.5, 1.0, n)
    tik = np.convolve(tik, np.exp(-np.arange(40) / 5.0))[:n]
    x = sum(a * reso_stabiel(tik, np.full(n, f), q=q) for f, a, q in zip(hout, (1, 0.8, 0.45), (7, 9, 11)))
    x = norm(x) + 0.5 * norm(reso_stabiel(tik, curve(pts, n) * 6, q=3))   # klinkerkleur die met de toon meegaat
    return norm(lowpass(np.tanh(1.8 * norm(x)), 4800))

def plik(f=1500, L=0.06):
    """Oog dat opengaat: nat lipje (snelle toonsprong omhoog, gedempt)."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = f * (0.55 + 0.45 * (1 - np.exp(-t / 0.008)))
    return np.sin(phase(fr)) * np.exp(-t / 0.015) * np.minimum(1, t / 0.001)

def ritsel(L, dichtheid=30):
    out = leeg(L)
    for t0 in rng.uniform(0, L - 0.05, int(dichtheid * L)):
        place(out, rng.uniform(0.3, 1) * burst(0.04, 2000, 4500, 0.008), t0)
    return out

def guaraneye():
    # de liaan kruipt naar je toe (blaadjes ritselen), kraakt langzaam vragend omhoog "iiieeeh?", stopt; dan gaan
    # een paar ogen open, één voor één, en kijken je aan
    L = 1.35; out = leeg(L)
    place(out, 0.35 * ritsel(0.35), 0.0)
    v = kraakstem(0.75, [(0, 55), (0.5, 90), (0.85, 140), (1, 120)])
    v *= env([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], len(v))
    place(out, v, 0.12)
    for t0, f in ((0.92, 1300), (1.03, 1700), (1.11, 1500)):
        place(out, 0.7 * plik(f), t0)
    return eind(out, echo_d=0.07, g=0.15)

def guarangle():
    # drie trossen draaien zich één voor één naar je toe: drie krakende liaanstemmen na elkaar, elk een eigen toon,
    # dan kraken ze samen vals door elkaar en zakt de liaan laag weg; overal gaan ogen open (staren), sneller en sneller
    L = 2.5; out = leeg(L)
    place(out, 0.4 * ritsel(0.6, 40), 0.0)
    stemmen = [(0.08, [(0, 40), (0.6, 72), (1, 78)], (480, 1150, 2200)),
               (0.42, [(0, 50), (0.6, 92), (1, 100)], (560, 1300, 2500)),
               (0.74, [(0, 46), (0.6, 64), (1, 69)], (430, 1050, 2100))]
    for t0, pts, hout in stemmen:
        L1 = 1.55 - t0
        v = kraakstem(L1, pts + [(1.0, pts[-1][1])], hout=hout)
        v *= env([(0, 0), (0.12, 1), (0.8, 0.9), (1, 0)], len(v))
        place(out, 0.75 * v, t0)
    laag = kraakstem(0.75, [(0, 70), (1, 30)], hout=(380, 900, 1900))
    place(out, laag * env([(0, 0), (0.1, 1), (1, 0)], len(laag)), 1.5)
    tijden = np.sort(rng.uniform(1.05, 2.25, 14))
    for t0 in tijden:
        place(out, 0.55 * plik(rng.uniform(1100, 2000)), t0)
    return eind(out, echo_d=0.08, g=0.18)

# ---------- Pecklith -> Terroraxe (Rock/Fighting): terreurvogel ----------
# Levende verwant: de seriema, beroemd om zijn harde, keffende krijsreeks. Jordi: "pecklith en terroraxe mogen echt
# krijsen": de krijs is de hoofdstem, hard en vervormd (roofkreet() van Harpiary r5), met een stenen bijlsnavel die klakt.
def snavelklak(f=900, groot=1.0):
    """Stenen snavel die dichtklapt: harde klak + korte steenrommel."""
    x = klik(f, 0.06, 0.006) + 0.8 * burst(0.06, 700, 4500, 0.006)
    out = leeg(0.2)
    place(out, norm(x), 0)
    place(out, 0.6 * groot * breuk(0.18), 0.01)
    return norm(out)

def pecklith():
    # kuiken met een veel te grote kop: zet een harde krijs in "KRIIEE" die halverwege overslaat (stem slaat over naar
    # een lager, onhandig "-èèh"), klakt met zijn stenen snavel en probeert het nog eens kort: "krie!"
    L = 1.25; out = leeg(L)
    k1 = roofkreet(0.38, [(0, 620), (0.3, 760), (1, 720)], rasp=0.45)
    place(out, k1, 0.0)
    k2 = roofkreet(0.26, [(0, 430), (1, 360)], rasp=0.6)       # stem slaat over
    place(out, 0.85 * k2, 0.37)
    place(out, 0.9 * snavelklak(950, 0.6), 0.68)
    k3 = roofkreet(0.17, [(0, 650), (0.4, 800), (1, 700)], rasp=0.4)
    place(out, 0.9 * k3, 0.92)
    return eind(out, echo_d=0.06, g=0.15)

def pootstap(L=0.07):
    n = int(L * SR); t = np.arange(n) / SR
    return norm(np.sin(phase(110 * (1 + 2 * np.exp(-t / 0.01)))) * np.exp(-t / 0.02) + 0.4 * burst(L, 200, 1500, 0.01))

def terroraxe():
    # sprint aan (harde poten, steeds sneller), dan een reeks seriema-krijsen die versnellen en zakken, lager en
    # zwaarder dan Pecklith; de laatste is één lange, harde krijs die overslaat zoals bij Pecklith; dan hakt de bijlsnavel
    L = 2.15; out = leeg(L)
    t0 = 0.0; d = 0.13
    while t0 < 1.55:
        place(out, 0.45 * pootstap(), t0); t0 += d; d = max(0.07, d * 0.9)
    kr = [(0.12, 0.2, 470, 560), (0.38, 0.17, 450, 520), (0.6, 0.15, 420, 480), (0.79, 0.13, 400, 450)]
    for t, Lk, a, b in kr:
        place(out, 0.85 * roofkreet(Lk, [(0, a), (0.35, b), (1, a * 0.9)], rasp=0.6), t)
    lang = roofkreet(0.55, [(0, 430), (0.25, 540), (1, 470)], rasp=0.65)
    place(out, lang, 0.97)
    place(out, 0.85 * roofkreet(0.22, [(0, 300), (1, 240)], rasp=0.75), 1.5)   # overslaan, laag
    place(out, snavelklak(700, 1.0), 1.74)
    place(out, 0.7 * breuk(0.3), 1.76)
    return eind(out, echo_d=0.06, g=0.15)

# ---------- Glyptot -> Glyptitan (Rock/Normal): glyptodon, reuzengordeldier ----------
# Lijnmotief: gordeldieren snuffelen en knorren: "snf-snf" en een grom die zakt; het schild klinkt hol (steen/bot).
def snuif(L=0.09, band=(500, 1600)):
    n = int(L * SR)
    x = reso_stabiel(ruis(n), np.full(n, (band[0] + band[1]) / 2), q=1.8)
    return norm(lowpass(x, band[1] * 1.5)) * env([(0, 0), (0.15, 1), (1, 0)], n)

def knor(L, pts, rasp=30, open_=(600, 1300), drive=2.0):
    """Lage knorstem: zaag met raspende AM, filter gaat open en dicht (geen klinkers)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = bl_saw(phase(f), f) + 0.6 * bl_sq(phase(f * 0.5), f * 0.5, kmax=20)
    x = x * (0.55 + 0.45 * np.tanh(3 * np.sin(2 * np.pi * rasp * t)))
    x = reso_stabiel(x, curve([(0, open_[0]), (0.25, open_[1]), (1, open_[0])], n), q=2) + 0.4 * x
    return vervorm(x, drive, 4200) * env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], n)

def schildklop(f=260, L=0.18):
    """Hol schild: doffe klop met holle resonantie (bot/steen, geen metaal)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) for m, a in ((1, 1), (2.3, 0.4), (3.9, 0.2))) * np.exp(-t / 0.05)
    return norm(x + 0.5 * burst(L, 300, 2500, 0.012)) * np.minimum(1, t / 0.001)

def glyptot():
    # klein: snuffelt twee keer, knort kort omhoog-omlaag "hmh-HRM" en trekt zijn kop in: holle klop van het schild
    L = 1.05; out = leeg(L)
    place(out, 0.6 * snuif(), 0.0)
    place(out, 0.6 * snuif(0.08, (600, 1800)), 0.13)
    place(out, 0.8 * knor(0.14, [(0, 150), (1, 175)], rasp=34), 0.26)
    place(out, knor(0.3, [(0, 190), (0.3, 205), (1, 140)], rasp=30), 0.42)
    place(out, 0.55 * schildklop(240), 0.76)
    return eind(out, echo_d=0.06, g=0.15)

def glyptitan():
    # Glyptots snuffel-snuffel-knor, maar zwaar: twee diepe snuiven, een lange lage brul die aanzwelt en zakt; dan
    # zet hij zich schrap: het schild slaat op de grond (dreun, steen rommelt) en de knor rommelt na
    L = 2.35; out = leeg(L)
    place(out, 0.7 * snuif(0.13, (300, 1000)), 0.0)
    place(out, 0.7 * snuif(0.12, (350, 1100)), 0.2)
    place(out, 0.75 * knor(0.18, [(0, 95), (1, 110)], rasp=26, open_=(450, 1000), drive=2.5), 0.38)
    b = knor(0.95, [(0, 105), (0.3, 125), (0.7, 115), (1, 72)], rasp=23, open_=(450, 1100), drive=2.8)
    place(out, b, 0.6)
    place(out, 0.3 * explosie(0.7), 1.5)
    place(out, 0.5 * schildklop(150, 0.3), 1.5)
    place(out, 0.6 * breuk(0.3), 1.62)
    place(out, 0.45 * knor(0.45, [(0, 80), (1, 60)], rasp=20, open_=(350, 700)), 1.82)
    return eind(out, echo_d=0.07, g=0.15)

SOORTEN = [('missingraph', missingraph), ('errorlog', errorlog), ('malhydra', malhydra),
           ('guaraneye', guaraneye), ('guarangle', guarangle), ('pecklith', pecklith), ('terroraxe', terroraxe),
           ('glyptot', glyptot), ('glyptitan', glyptitan)]

# ======================= RONDE 2 (19 dec) =======================
# Jordi over r1: "missingraph ok idee, maar het is een soort van early route rodent die glitcht, dat klinkt nergens
# naar, het moet veel meer computer geluiden zijn, terroraxe krijst niet, de rest prima" / "de hele missingraph lijn
# bedoel ik dus he". De hele glitch-lijn nu uit echte computergeluiden (nagebouwd, niets geknipt): pc-speaker-biepjes,
# modem (DTMF, antwoordtoon, FSK-datagepiep, "kshhh"), diskettestation (stappenmotor die toon zingt, koppen ratelen),
# harde schijf (opspinnen, zoeken), BIOS-foutcodes; de corruptie (hangen, springen, uitvallen) zit erdoorheen.

def pcspeaker(L, pts, kmax=12):
    """PC-speaker: kale blokgolf (weinig boventonen boven 6 kHz), hard aan en uit."""
    n = int(L * SR); f = curve(pts, n)
    return norm(bl_sq(phase(f), f, kmax=kmax)) * env([(0, 0), (0.01, 1), (0.97, 1), (1, 0)], n)

def stappenmotor(L, pts, ratel=0.0):
    """Diskettestation: elke stap van de motor is een tik door metalen resonanties; snel achter elkaar zingt hij een
    zoemende toon (floppy-muziek). De toonlijn = de stapsnelheid."""
    n = int(L * SR)
    f = curve(pts, n)
    ph = np.cumsum(f) / SR
    tik = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    tik = np.convolve(tik, np.exp(-np.arange(24) / 3.0))[:n]
    x = sum(a * reso_stabiel(tik, np.full(n, fr), q=q) for fr, a, q in ((900, 1, 6), (2300, 0.7, 10), (3700, 0.4, 14)))
    x = norm(x) + 0.6 * norm(bl_sq(phase(f), f, kmax=10))
    if ratel:
        x = x * (1 - ratel + ratel * (np.sin(phase(np.full(n, 23.0))) > 0))
    return norm(lowpass(np.tanh(1.5 * norm(x)), 5000))

def kopratel(L, dichtheid=40, f=3000):
    """Harde schijf zoekt: snelle droge tikjes van de leeskop, onregelmatig."""
    out = leeg(L)
    t0 = 0.0
    while t0 < L - 0.02:
        place(out, rng.uniform(0.5, 1) * klik(f * rng.uniform(0.85, 1.15), 0.02, 0.003), t0)
        t0 += rng.exponential(1 / dichtheid) + 0.008
    return norm(out)

def opspinnen(L, pts):
    """Schijf spint op: dunne gierende toon die meestijgt (grondtoon + 2e harmonische, zacht)."""
    n = int(L * SR); f = curve(pts, n)
    return norm(np.sin(phase(f)) + 0.35 * np.sin(phase(2 * f))) * env([(0, 0), (0.2, 1), (0.85, 1), (1, 0)], n)

def fsk(L, pts, shift=1.35, baud=90, glad=True):
    """Modem-datagepiep: willekeurige bits die tussen twee tonen springen (fase loopt door); het midden volgt de toonlijn."""
    n = int(L * SR); f = curve(pts, n)
    bits = rng.integers(0, 2, int(L * baud) + 2)
    b = bits[(np.arange(n) * baud / SR).astype(int)]
    fr = f * np.where(b, shift, 1.0)
    x = np.sin(phase(fr)) + 0.3 * np.sin(phase(3 * fr) ) * (3 * fr.max() < 6000)
    return norm(x) * env([(0, 0), (0.02, 1), (0.95, 1), (1, 0)], n)

def dtmf(cijfer, L=0.07):
    rij = {'1': 697, '5': 770, '9': 852, '0': 941}[cijfer]
    kol = {'1': 1209, '5': 1336, '9': 1477, '0': 1336}[cijfer]
    n = int(L * SR); t = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * rij * t) + np.sin(2 * np.pi * kol * t)) * env([(0, 0), (0.05, 1), (0.95, 1), (1, 0)], n)

def kshh(L):
    """Modem-'kshhh': versleutelde data, ruis in de telefoonband, hard aan/uit."""
    n = int(L * SR)
    x = norm(hp(lowpass(ruis(n), 3400), 300))
    return x * env([(0, 0), (0.03, 1), (0.97, 1), (1, 0)], n)

def missingraph2():
    # klein en kort, alleen computer: schijfje spint op en de kop ratelt, de stappenmotor zingt het vragende motief
    # ("bwii-oo?" als floppy-toon), modem-gepiep piept ertussen; alles hapert, springt en valt weg; eindigt op één
    # pc-speaker-biepje dat blijft hangen en afkapt
    motor = stappenmotor(0.5, [(0, 260), (0.3, 440), (1, 330)])
    data = fsk(0.24, [(0, 900), (1, 1300)], baud=110)
    biep = pcspeaker(0.12, [(0, 1480), (1, 1480)])
    delen = plak(
        motor[:int(0.12 * SR)],
        hapering(motor, 0.12, 0.03, 4),                         # motor blijft hangen: "rrr-rrr-rrr"
        tik_digi(), gat(0.035),
        toonsprong(data[:int(0.12 * SR)], 0.7),                  # modem op de verkeerde snelheid
        data[int(0.12 * SR):][::-1],                             # achterstevoren
        gat(0.04),
        crush(motor[int(0.3 * SR):], 3, 4),                      # rest van het motief, grof
        hapering(biep, 0.0, 0.025, 5), tik_digi(),
    )
    out = leeg(len(delen) / SR + 0.06)
    place(out, delen, 0.0)
    place(out, onder(opspinnen(len(delen) / SR, [(0, 400), (1, 1600)]), delen, 0.2), 0)
    place(out, onder(kopratel(0.35, 45), delen, 0.4), 0.02)
    return eind(out, echo_d=0.04, g=0.06)

def errorlog2():
    # gemeen en lachend, alleen computer: Missingraph.'s floppy-motief hapert kort, dan lacht de stappenmotor:
    # "ha-ha-ha-ha" als floppy-toontjes die zakken, met de kop ratelend eronder; elk "ha" anders kapot; de lach blijft
    # hangen tot een gierende biep, dan een BIOS-foutcode: lang-kort-kort
    out_d = [stappenmotor(0.12, [(0, 300), (1, 460)])[:int(0.08 * SR)]]
    out_d += [hapering(stappenmotor(0.12, [(0, 300), (1, 460)]), 0.06, 0.025, 3), tik_digi(), gat(0.04)]
    fs = [(520, 410), (480, 380), (560, 400), (440, 330), (600, 360)]
    for k, (a, b) in enumerate(fs):
        h = stappenmotor(0.11, [(0, a), (0.2, a * 1.05), (1, b)], ratel=0.3) * env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], int(0.11 * SR))
        if k == 1: h = toonsprong(h, 1.5)
        if k == 2: h = h[::-1]
        if k == 3: h = crush(h, 4, 3)
        out_d += [h, gat(0.025 if k % 2 else 0.05)]
    vast = hapering(stappenmotor(0.14, [(0, 500), (1, 320)]), 0.02, 0.05, 10, krimp=0.78)
    out_d += [vast, pcspeaker(0.12, [(0, 2000), (1, 2000)]), tik_digi(), gat(0.08)]
    out_d += [0.6 * pcspeaker(0.32, [(0, 600), (1, 600)]), gat(0.07), 0.6 * pcspeaker(0.1, [(0, 600), (1, 600)]),
              gat(0.07), 0.6 * pcspeaker(0.1, [(0, 600), (1, 600)])]
    delen = plak(*out_d)
    out = leeg(len(delen) / SR + 0.05)
    place(out, delen, 0.0)
    place(out, onder(kopratel(1.1, 35), delen, 0.3), 0.15)
    return eind(out, echo_d=0.05, g=0.1)

def malhydra2():
    # het virus belt in: modem kiest (DTMF), antwoordtoon, piepende handshake en "kshhh"; de verbinding staat en hij
    # verspreidt zich: Errorlogs floppy-lach komt terug in 2, 4, 6 kopieën, harde schijven ratelen, datagepiep overal;
    # dan crasht alles: één stuk blijft hangen en zakt weg, pc-speaker blijft hangen op één toon, stroom eraf (klik)
    L = 6.0; out = leeg(L)
    t = 0.0
    for c in '1905':
        place(out, 0.55 * dtmf(c), t); t += 0.09
    t += 0.03
    place(out, 0.45 * fsk(0.18, [(0, 2100), (1, 2100)], shift=1.0), t); t += 0.2
    place(out, 0.6 * fsk(0.3, [(0, 1000), (1, 1650)], shift=1.4, baud=70), t); t += 0.3
    place(out, 0.18 * kshh(0.18), t); t += 0.2
    def lach(f0, n=4, kap=0):
        d = []
        for k in range(n):
            a, b = f0 * (1.1 - 0.06 * k), f0 * (0.8 - 0.06 * k)
            h = stappenmotor(0.12, [(0, a), (0.2, a * 1.05), (1, b)], ratel=0.3) * env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], int(0.12 * SR))
            if (k + kap) % 3 == 1: h = toonsprong(h, 1.33)
            if (k + kap) % 3 == 2: h = h[::-1]
            if (k + kap) % 4 == 3: h = crush(h, 4, 3)
            d += [h, gat(0.015)]
        return plak(*d)
    eerst = lach(420)
    place(out, eerst, t); t += len(eerst) / SR
    for aantal, dt in ((2, 0.0), (4, 0.4), (6, 0.8)):
        for c in range(aantal):
            fac = 2 ** (rng.choice([-7, -5, -3, 0, 2, 4, 7]) / 12)
            x = lach(420 * fac, n=3, kap=c)
            if c % 2: x = crush(x, 3, 4)
            place(out, (0.75 / np.sqrt(aantal)) * x, t + dt + rng.uniform(0, 0.12))
        place(out, 0.25 * fsk(0.35, [(0, rng.uniform(900, 1500))] * 2, baud=120), t + dt + 0.05)
    place(out, 0.3 * kopratel(1.2, 60), t)
    t2 = t + 1.1
    stuk = out[int((t2 - 0.05) * SR):int(t2 * SR)].copy()
    vast = plak(*[toonsprong(stuk, 1.0 - 0.06 * k) for k in range(9)])
    vast = crush(vast, 3, 4) * env([(0, 1), (0.8, 1), (1, 0.2)], len(vast))
    out[int(t2 * SR):] = 0
    place(out, vast, t2)
    t3 = t2 + len(vast) / SR
    place(out, 0.6 * pcspeaker(0.35, [(0, 880), (1, 880)]), t3)              # blijft hangen op één toon
    place(out, tik_digi(0.02), t3 + 0.35)                                    # stroom eraf
    out = out[:int((t3 + 0.45) * SR)]
    return eind(out, echo_d=0.06, g=0.1)

def krijs(L, pts, vol_pts, rasp=0.7):
    """Harde roofvogelkrijs: roofkreet() met een eigen volumeverloop, een tweede stem een octaaf eronder voor gewicht."""
    k = roofkreet(L, pts, rasp=rasp)
    k2 = roofkreet(L, [(a, b * 0.5) for a, b in pts], rasp=rasp)
    n = len(k)
    return vervorm(k + 0.45 * k2, 2.2, 4800) * env(vol_pts, n)

def terroraxe2(variant):
    # r1 krijste niet (korte keffertjes). Nu staat een lange harde krijs voorop.
    # A: twee korte sprintstappen, dan één lange krijs "KRAAAAAAH" (die het verloop van Archeops' krijs volgt: hoog
    #    inzetten, lang vasthouden, langzaam zakken; gemeten, niets geknipt), dan de bijlsnavel.
    # B: seriema-reeks, maar elke roep is nu een echte krijs (hoog, lang), de laatste het langst; dan de bijlsnavel.
    L = 2.2; out = leeg(L)
    if variant == 'a':
        for t0 in (0.0, 0.1):
            place(out, 0.35 * pootstap(), t0)
        pts = [(0, 750), (0.05, 980), (0.12, 1250), (0.18, 760), (0.3, 740), (0.55, 690), (0.75, 620), (1, 560)]
        vol = [(0, 0), (0.02, 1), (0.15, 0.85), (0.3, 1), (0.6, 0.9), (0.75, 0.75), (0.9, 0.5), (1, 0)]
        place(out, krijs(1.35, pts, vol), 0.16)
        place(out, 0.7 * snavelklak(700, 1.0), 1.58)
        out = out[:int(1.95 * SR)]
    else:
        for t, Lk, a, b in ((0.0, 0.35, 820, 1050), (0.42, 0.33, 790, 1000), (0.8, 0.8, 760, 980)):
            pts = [(0, a), (0.15, b), (0.5, b * 0.95), (1, a * 0.75)]
            place(out, krijs(Lk, pts, [(0, 0), (0.03, 1), (0.7, 0.9), (1, 0)]), t)
        place(out, 0.7 * snavelklak(700, 1.0), 1.65)
        out = out[:int(2.0 * SR)]
    return eind(out, echo_d=0.07, g=0.15)

SOORTEN2 = [('missingraph', missingraph2), ('errorlog', errorlog2), ('malhydra', malhydra2),
            ('terroraxe_a', lambda: terroraxe2('a')), ('terroraxe_b', lambda: terroraxe2('b'))]

# ======================= RONDE 3 (19 dec): Terroraxe =======================
# Jordi over r2: "terroraxe krijst niet, moltres krijst, of ho oh, nu moet het niet als een legendary klinken maar dit
# is te synthetisch". Zoals Harpiary r5-A (goedgekeurd): de krijs van de genoemde cry zelf als basis, iets lager, korter
# en droger (geen legendary-galm), rauwer; eromheen twee sprintstappen en de stenen bijlsnavel.
def terroraxe3(bron):
    from fu_cries_evos3 import laad, toon
    from fu_cries_regionaal import inzet
    x = laad(bron)
    x = x[inzet(x, 0.08):]
    x = toon(x, -2 if bron == 'moltres' else -3)
    x = x[:int(0.95 * SR)]
    x = vervorm(x, 1.6, 5000) * env([(0, 1), (0.85, 1), (1, 0)], len(x))
    L = 1.5; out = leeg(L)
    for t0 in (0.0, 0.09):
        place(out, 0.35 * pootstap(), t0)
    place(out, x, 0.16)
    place(out, 0.6 * snavelklak(700, 1.0), 1.14)
    return eind(out, echo_d=0.05, g=0.08)

SOORTEN3 = [('terroraxe_a', lambda: terroraxe3('moltres')), ('terroraxe_b', lambda: terroraxe3('ho_oh'))]

# ======================= RONDE 4 (19 dec): Terroraxe =======================
# Jordi over r3: "nee je moet niet de cries overnemen....". Moltres en Ho-Oh zijn de maatstaf voor wat krijsen is, niet de
# bron. Gemeten (spectrale vlakheid; energie per 500 Hz): Moltres 0,63, Ho-Oh 0,46, Archeops 0,39, Braviary 0,46, met
# energie tot 6,5 kHz (-20 tot -29 dB); onze r1/r2-krijs 0,20 (schone boventonen = synthetisch) en boven 5 kHz leeg.
# Dus een eigen bron die zo ruw is: een pulstrein waarvan elke periode willekeurig verspringt (jitter) en in sterkte
# wisselt (shimmer), met subharmonischen (elke 2e puls zwakker) en ruis die op de pulsen meeblaast, door vaste
# snavel/syrinx-resonanties, en helder tot ±6,3 kHz.
def ruwe_krijs(L, pts, vol_pts, jitter=0.07, shimmer=0.35, sub=0.35, adem=0.8, res=(1300, 2600, 3900, 5200)):
    n = int(L * SR)
    f = curve(pts, n)
    puls = np.zeros(n); i = 0.0; k = 0
    while i < n - 1:
        a = max(0.1, 1 + shimmer * rng.normal()) * (1 - sub if k % 2 else 1)
        puls[int(i)] += a
        i += SR / f[int(i)] * (1 + jitter * rng.normal()); k += 1
    puls = np.convolve(puls, np.exp(-np.arange(12) / 2.0))[:n]
    hull = np.convolve(np.abs(puls), np.ones(int(SR / 900)) / int(SR / 900), 'same')
    adem_ = norm(hp(ruis(n), 500)) * norm(hull + 1e-9)
    bron = norm(puls) + adem * adem_
    x = 0.35 * bron + sum(a * norm(reso_stabiel(bron, np.full(n, fr), q=q))
                          for fr, a, q in zip(res, (1, 0.9, 0.7, 0.45), (2.5, 3, 3.5, 4)))
    return vervorm(x, 2.0, 6300) * env(vol_pts, n)

def terroraxe4(variant):
    # A: één lange krijs "KRAAAAAH": scherpe aanzet omhoog, lang vasthouden, zakt en breekt aan het eind; B: drie krijsen
    # na elkaar (seriema), de laatste het langst. Sprintstappen ervoor, stenen bijlsnavel erna; geen galm.
    L = 2.2; out = leeg(L)
    for t0 in (0.0, 0.09):
        place(out, 0.35 * pootstap(), t0)
    if variant == 'a':
        k = ruwe_krijs(1.0, [(0, 700), (0.06, 1050), (0.2, 900), (0.6, 840), (0.85, 720), (1, 560)],
                       [(0, 0), (0.02, 1), (0.6, 0.9), (0.85, 0.75), (1, 0)])
        place(out, k, 0.16); te = 1.2
    else:
        t = 0.16
        for Lk, a, b in ((0.3, 800, 1080), (0.28, 780, 1020), (0.75, 760, 1000)):
            k = ruwe_krijs(Lk, [(0, a), (0.15, b), (0.6, b * 0.92), (1, a * 0.72)], [(0, 0), (0.03, 1), (0.7, 0.9), (1, 0)])
            place(out, k, t); t += Lk + 0.06
        te = t
    place(out, 0.6 * snavelklak(700, 1.0), te)
    return eind(out[:int((te + 0.3) * SR)], echo_d=0.05, g=0.06)

SOORTEN4 = [('terroraxe_a', lambda: terroraxe4('a')), ('terroraxe_b', lambda: terroraxe4('b'))]

# ======================= RONDE 4 (19 dec): Missingraph.-lijn =======================
# Jordi tijdens r4: "je moet niet cries overnemen, je maakt een soort elektrisch vastslaande computer geluid voor
# missingraph. en voor de evoluties breid je dat uit en maak je het meer virus achtiger, meer creepy, de hartaanval die
# je krijgt wanneer je pc door een trojan wordt overgenomen".
# Jordi over r2: "missingraph lijn klinkt nergens naar, nog steeds niet glitchy genoeg, te hoog"; over r3: "nee je moet niet
# de cries overnemen". Nu: lager (grondtoon 150-330 Hz i.p.v. 500-900), de klank van de GB/GBA-geluidschip zelf
# (blokgolfkanaal + ruiskanaal: een LFSR die in de korte 7-bit-stand metalig zoemt en in de lange stand sist) en
# corruptie door de hele cry: om de 15-60 ms wordt een stukje herhaald, omgedraaid, verschoven, verkeerd afgespeeld, grof
# gemaakt, weggelaten of verwisseld; eindigt zoals een game die vastloopt (het laatste stukje geluid blijft brommen).
def lfsr_rij(kort):
    bits = 7 if kort else 15
    r = 1; out = []
    for _ in range(2 ** bits - 1):
        b = (r ^ (r >> 1)) & 1
        r = (r >> 1) | (b << (bits - 1))
        out.append(1.0 if r & 1 else -1.0)
    return np.array(out)

LF7, LF15 = lfsr_rij(True), lfsr_rij(False)

def ruiskanaal(L, klok_pts, kort=True):
    """GB-ruiskanaal: LFSR op een klok; kort = periodiek (metalige zoemtoon op klok/127), lang = sis."""
    n = int(L * SR)
    rij = LF7 if kort else LF15
    idx = (np.cumsum(curve(klok_pts, n)) / SR).astype(int) % len(rij)
    return norm(lowpass(rij[idx], 5500))

def chipstem(L, pts, ruis_mix=0.6):
    """Lage chipstem: blokgolf (12,5% puls) + het korte ruiskanaal op dezelfde toon (klok = 127 x f)."""
    n = int(L * SR); f = curve(pts, n)
    ph = phase(f)
    x = norm(bl_sq(ph, f, kmax=20) + 0.6 * bl_saw(ph, f, kmax=20))
    rk = ruiskanaal(L, [(t, v * 127) for t, v in pts], kort=True)
    return norm(x + ruis_mix * rk)

def corrumpeer(x, kans=0.75, lo=0.015, hi=0.06, sterk=1.0):
    """Corruptie door de hele klank: stukjes van 15-60 ms krijgen een willekeurige ingreep."""
    i = 0; uit = []
    while i < len(x):
        m = int(rng.uniform(lo, hi) * SR)
        st = x[i:i + m].copy()
        if len(st) < 16: uit.append(st); break
        if rng.random() < kans:
            op = rng.choice(['herhaal', 'omdraai', 'toon', 'grof', 'gat', 'wissel', 'lfsr'],
                            p=[0.25, 0.12, 0.18, 0.15, 0.08, 0.12, 0.10])
            if op == 'herhaal':
                kort = st[:max(16, int(len(st) * rng.uniform(0.15, 0.5)))]
                st = np.tile(kort, int(rng.integers(2, 6)))
            elif op == 'omdraai':
                st = st[::-1]
            elif op == 'toon':
                st = toonsprong(st, rng.choice([0.5, 0.67, 1.5, 2.0]))
            elif op == 'grof':
                st = crush(st, int(rng.integers(3, 5)), int(rng.integers(2, 4)))
            elif op == 'gat':
                st = np.zeros(len(st) // 2)
            elif op == 'wissel':
                j = int(rng.integers(0, max(1, len(x) - m))); st = x[j:j + m].copy()
            elif op == 'lfsr':
                st = 0.8 * ruiskanaal(len(st) / SR, [(0, rng.uniform(2000, 9000))] * 2, kort=rng.random() < 0.5)
            st = st * sterk + (1 - sterk) * x[i:i + len(st)] if len(st) == m and sterk < 1 else st
        st = st.copy(); r = min(6, len(st) // 2)
        if r: st[:r] *= np.linspace(0, 1, r); st[-r:] *= np.linspace(1, 0, r)
        uit.append(st)
        i += m
    return np.concatenate(uit)

def vastloper(stuk, L):
    """Game loopt vast: het laatste stukje geluid herhaalt eindeloos (brom op de herhaalsnelheid), hard afgekapt."""
    n = int(L * SR)
    return np.tile(stuk, n // len(stuk) + 1)[:n]

def vonkboog(L, dichtheid=180, band=(1800, 5000)):
    """Elektrische boog: dichte, onregelmatige knetter (losse ontladingen door een heldere band), in pakketjes."""
    n = int(L * SR)
    imp = np.zeros(n)
    t = rng.exponential(1 / dichtheid, int(dichtheid * L * 2)).cumsum()
    t = t[t < L - 0.002]
    imp[(t * SR).astype(int)] = rng.uniform(0.3, 1, len(t)) * np.sign(rng.normal(size=len(t)))
    x = hp(lowpass(np.convolve(imp, np.exp(-np.arange(20) / 3.0))[:n], band[1]), band[0])
    pak = (norm(lowpass(ruis(n), 12)) > -0.3)
    return norm(x) * pak

def spanningsklap(L=0.12):
    """Spanningspiek: harde klap met een vonk die omlaag zakt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 3200 * np.exp(-t / 0.03) + 200
    return norm(np.sin(phase(f)) * np.exp(-t / 0.04) + 0.8 * burst(L, 800, 5000, 0.015))

def computerklank(L, pts):
    """Wat de computer net aan het doen was: lage chipstem met datagepiep erdoor (wordt bevroren)."""
    n = int(L * SR)
    return norm(chipstem(L, pts, 0.25) + 0.25 * fsk(L, [(0, 700), (1, 900)], baud=140))

def vastslaan(stuk, L, pts=None, brom=0.35):
    """Vastgeslagen: één stukje geluid blijft hangen (lus = brom op de herhaalsnelheid), met netbrom eronder en
    knetterende vonken; pts = lusverkorting over de tijd (toonlijn van de brom: hoe korter, hoe hoger)."""
    n = int(L * SR); uit = np.zeros(n); i = 0
    while i < n:
        fac = 1.0 if pts is None else float(curve(pts, n)[i])
        m = max(24, int(len(stuk) * fac))
        st = np.interp(np.linspace(0, len(stuk) - 1, m), np.arange(len(stuk)), stuk)
        e = min(n, i + m); uit[i:e] = st[:e - i]; i = e
    uit = crush(uit, 2, 5)
    return norm(uit + brom * onder(hoogspanning(L, 100), uit, 1.0) + 0.18 * onder(vonkboog(L), uit, 1.0))

def stroomweg(L=0.35):
    """Stroom eraf: klik, de brom zakt weg en sterft."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 100 * np.exp(-t / 0.12)
    return norm(bl_sq(phase(f), f, kmax=15) * np.exp(-t / 0.1))

def missingraph4():
    # elektrisch vastslaande computer (Jordi): een vonk, de computer pruttelt even (lage chipstem "bwo-oo?" met
    # datagepiep), dan slaat hij vast: dat stukje blijft brommend en knetterend hangen, hapert, de brom schiet even
    # omhoog en zakt; hard afgekapt met een vonk
    L = 1.3; out = leeg(L)
    place(out, 0.7 * spanningsklap(), 0.0)
    c = computerklank(0.32, [(0, 170), (0.5, 280), (1, 240)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.32 * SR))
    place(out, corrumpeer(c, kans=0.5), 0.06)
    stuk = c[-int(0.035 * SR):]
    v = vastslaan(stuk, 0.75, [(0, 1.0), (0.3, 1.0), (0.4, 0.55), (0.55, 1.2), (1, 1.4)])
    place(out, v * env([(0, 1), (0.92, 1), (1, 0)], len(v)), 0.38)
    place(out, 0.8 * spanningsklap(0.1), 1.12)
    return eind(out[:int(1.25 * SR)], echo_d=0.04, g=0.05)

def keyboard(L, tempo=14):
    """Toetsenbord dat vanzelf typt: droge klikjes, net onregelmatig."""
    out = leeg(L); t = 0.0
    while t < L - 0.03:
        place(out, rng.uniform(0.5, 1) * norm(klik(rng.uniform(1700, 2600), 0.03, 0.004) + 0.5 * burst(0.03, 1500, 4500, 0.004)), t)
        t += rng.exponential(1 / tempo) + 0.03
    return out

def dreun(L, pts):
    """Onheilspellende lage dreun: twee lage zaagtonen die net niet gelijk lopen (zweving), langzaam zakkend."""
    n = int(L * SR); f = curve(pts, n)
    x = bl_saw(phase(f), f, kmax=30) + bl_saw(phase(f * 1.013), f * 1.013, kmax=30) + 0.6 * bl_saw(phase(f * 1.498), f * 1.498, kmax=20)
    return norm(lowpass(x, 1200)) * env([(0, 0), (0.2, 1), (0.85, 1), (1, 0)], n)

def errorlog4():
    # zoals Missingraph.: vonk, computer pruttelt, slaat vast in de brommende lus; maar hij komt niet meer los: er
    # neemt iets het over. De vastgeslagen brom gaat vanzelf bewegen en zakt omlaag tot een lage, gemene, haperende
    # lach (de lus wordt telkens langer: "hhrr-hhrr-hhrr"), het toetsenbord typt vanzelf, een lage dreun komt op
    L = 2.2; out = leeg(L)
    place(out, 0.7 * spanningsklap(), 0.0)
    c = computerklank(0.28, [(0, 160), (0.5, 250), (1, 220)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.28 * SR))
    place(out, corrumpeer(c, kans=0.5), 0.06)
    stuk = c[-int(0.035 * SR):]
    place(out, vastslaan(stuk, 0.45), 0.34)
    # de lus begint vanzelf te lachen: pakketjes lus die steeds langer (lager) worden, met stiltes ertussen
    t = 0.8
    for k, (Lp, fac) in enumerate(((0.13, 1.3), (0.13, 1.6), (0.14, 1.9), (0.15, 2.3), (0.3, 2.8))):
        v = vastslaan(stuk, Lp, [(0, fac), (1, fac * 1.15)], brom=0.2)
        place(out, v * env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], len(v)), t)
        t += Lp + 0.04
    place(out, 0.3 * keyboard(1.1), 0.85)
    place(out, onder(dreun(1.3, [(0, 65), (1, 52)]), out[int(0.8 * SR):int(2.0 * SR)], 0.55), 0.8)
    return eind(out[:int((t + 0.1) * SR)], echo_d=0.05, g=0.08)

def ventilator(L, pts):
    """Ventilator/processor die opgejaagd wordt: gierende toon die stijgt, met luchtgeruis."""
    n = int(L * SR); f = curve(pts, n)
    x = np.sin(phase(f)) + 0.4 * np.sin(phase(2 * f)) + 0.3 * norm(reso_stabiel(ruis(n), f * 0.5, q=3))
    return norm(x) * env([(0, 0), (0.3, 1), (1, 1)], n)

def malhydra4():
    # de hartaanval van een trojan (Jordi): vonk, vastslaan zoals Missingraph.; dan neemt hij alles over: de ventilator
    # jaagt op, de schijf ratelt, het toetsenbord typt vanzelf, overal springen foutvensters open (biepjes die zich
    # vermenigvuldigen), en de vastgeslagen lus lacht in steeds meer kopieën tegelijk boven een lage dreun; dan zwelt
    # alles aan en valt in één klap weg: stroom eraf, stilte
    L = 4.0; out = leeg(L)
    place(out, 0.8 * spanningsklap(), 0.0)
    c = computerklank(0.26, [(0, 140), (0.5, 220), (1, 190)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.26 * SR))
    place(out, corrumpeer(c, kans=0.5), 0.06)
    stuk = c[-int(0.04 * SR):]
    place(out, vastslaan(stuk, 0.5), 0.32)
    t0 = 0.85
    place(out, 0.35 * ventilator(2.2, [(0, 400), (1, 1500)]), t0)
    place(out, 0.3 * kopratel(2.2, 70), t0 + 0.2)
    place(out, 0.3 * keyboard(2.0, 18), t0 + 0.1)
    # foutvensters: biepjes die zich verdubbelen
    t = t0 + 0.3; d = 0.3
    while t < t0 + 2.1:
        place(out, 0.3 * pcspeaker(0.07, [(0, rng.choice([440, 523, 587, 659, 784]))] * 2), t)
        t += d; d = max(0.035, d * 0.72)
    # de lus lacht in kopieën
    for k in range(7):
        st = t0 + 0.25 + 0.27 * k
        fac = rng.choice([1.6, 1.9, 2.3, 2.8, 3.4])
        for j in range(1 + k // 2):
            v = vastslaan(stuk, 0.14, [(0, fac * (1 + 0.2 * j)), (1, fac * (1.15 + 0.2 * j))], brom=0.15)
            place(out, (0.6 / np.sqrt(1 + k // 2)) * v * env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], len(v)), st + 0.05 * j)
    deel = out[int(t0 * SR):int((t0 + 2.2) * SR)]
    place(out, onder(dreun(2.3, [(0, 60), (1, 45)]), deel, 0.6), t0)
    eind_t = t0 + 2.25
    out[int(eind_t * SR):] = 0
    place(out, spanningsklap(0.1), eind_t)
    place(out, 0.6 * stroomweg(), eind_t + 0.02)
    out = out * env([(0, 1), (eind_t / L - 0.05, 1), (eind_t / L, 1), (1, 1)], len(out))
    return eind(out[:int((eind_t + 0.45) * SR)], echo_d=0.06, g=0.08)

SOORTEN4 = SOORTEN4 + [('missingraph', missingraph4), ('errorlog', errorlog4), ('malhydra', malhydra4)]

# ======================= RONDE 5 (19 dec): Missingraph.-lijn =======================
# Jordi over r4: "het begin van malhydra is ok, maar dan stop je met het stuk crashen en wordt het opeens heel iets anders,
# de twee ervoor niet goed, te random, terroraxe a goed". Dus: geen willekeurige corruptie meer in Missingraph. en
# Errorlog, alles geordend (vaste ritmes, één verloop); Malhydra houdt zijn r4-begin en blijft daarna crashen: de
# vastgeslagen lus loopt door tot het eind en wordt steeds erger, er komt niets anders tussen.
def lees_wav(pad):
    import wave
    w = wave.open(pad)
    return (np.frombuffer(w.readframes(w.getnframes()), np.uint8).astype(float) - 128) / 128

def poort(L, tempo, duty=0.6):
    """Vast ritme aan/uit (zacht afgerond), voor een geordende hapering."""
    n = int(L * SR); t = np.arange(n) / SR
    x = ((t * tempo) % 1 < duty).astype(float)
    return np.convolve(x, np.ones(40) / 40, 'same')

def missingraph5():
    # vonk, de computer pruttelt kort (lage chipstem "bwo-oo?"), dan slaat hij vast: dat stukje blijft gelijkmatig
    # brommen en knetteren en zakt langzaam (de computer hangt); vonk, uit
    L = 1.25; out = leeg(L)
    place(out, 0.7 * spanningsklap(), 0.0)
    c = computerklank(0.25, [(0, 150), (0.5, 240), (1, 210)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.25 * SR))
    place(out, c, 0.06)
    v = vastslaan(c[-int(0.035 * SR):], 0.75, [(0, 1.0), (1, 1.35)])
    place(out, v * env([(0, 1), (0.92, 1), (1, 0)], len(v)), 0.31)
    place(out, 0.8 * spanningsklap(0.1), 1.05)
    return eind(out[:int(1.18 * SR)], echo_d=0.04, g=0.05)

def errorlog5():
    # zoals Missingraph.: vonk, pruttelen, vastslaan; dan gaat de vastgeslagen brom in een vast ritme haperen en dat
    # wordt een lage gemene lach: zes stoten op gelijke afstand, elk een stap lager, de laatste lang; lage dreun eronder
    L = 2.1; out = leeg(L)
    place(out, 0.7 * spanningsklap(), 0.0)
    c = computerklank(0.25, [(0, 150), (0.5, 230), (1, 200)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.25 * SR))
    place(out, c, 0.06)
    stuk = c[-int(0.035 * SR):]
    place(out, vastslaan(stuk, 0.4), 0.31)
    t = 0.75
    for k in range(6):
        Lp = 0.13 if k < 5 else 0.4
        fac = 1.2 + 0.25 * k
        v = vastslaan(stuk, Lp, [(0, fac), (1, fac * (1.1 if k < 5 else 1.4))], brom=0.2)
        place(out, v * env([(0, 0), (0.08, 1), (0.7, 0.85), (1, 0)], len(v)), t)
        t += 0.17
    t += 0.25
    place(out, onder(dreun(t - 0.7, [(0, 62), (1, 50)]), out[int(0.75 * SR):int(t * SR)], 0.5), 0.7)
    return eind(out[:int((t + 0.05) * SR)], echo_d=0.05, g=0.08)

def malhydra5():
    # begin = r4 (goedgekeurd), daarna blijft hij crashen: dezelfde vastgeslagen lus loopt door tot het eind; om de
    # 0,4 s neemt het virus er een kopie bij (1, 2, 3, 4, 5 lussen op een eigen toon, samen een vals brommend koor),
    # de lussen zakken langzaam, vonken en een lage dreun groeien; dan in één klap alles weg: vonk, stroom eraf
    r4 = lees_wav('docs/concept/cries/batch9/r4/malhydra.wav')
    t0 = 0.82
    begin = r4[:int(t0 * SR)]
    stuk = r4[int((t0 - 0.04) * SR):int(t0 * SR)]
    L = 4.0; out = leeg(L)
    place(out, begin, 0.0)
    lengte = 2.3
    lus = vastslaan(stuk, lengte, [(0, 1.0), (1, 1.5)], brom=0.35)
    place(out, lus * env([(0, 1), (1, 1)], len(lus)), t0)
    for k, fac in enumerate((0.75, 1.33, 0.6, 1.7, 0.5)):
        st = 0.4 * (k + 1)
        Lk = lengte - st
        v = vastslaan(stuk, Lk, [(0, fac), (1, fac * 1.5)], brom=0.1)
        place(out, 0.55 * v * env([(0, 0), (0.06, 1), (1, 1)], len(v)), t0 + st)
    deel = out[int(t0 * SR):int((t0 + lengte) * SR)]
    place(out, onder(vonkboog(lengte, 260) * env([(0, 0.3), (1, 1)], int(lengte * SR)), deel, 0.3), t0)
    place(out, onder(dreun(lengte, [(0, 60), (1, 42)]) * env([(0, 0.4), (1, 1)], int(lengte * SR)), deel, 0.6), t0)
    eind_t = t0 + lengte
    out[int(eind_t * SR):] = 0
    place(out, spanningsklap(0.1), eind_t)
    place(out, 0.6 * stroomweg(), eind_t + 0.02)
    return eind(out[:int((eind_t + 0.42) * SR)], echo_d=0.06, g=0.08)

SOORTEN5 = [('missingraph', missingraph5), ('errorlog', errorlog5), ('malhydra', malhydra5)]

# ======================= RONDE 6 (19 dec): Errorlog =======================
# Jordi over r5: "errorlog heeft dat crash geluid niet meer, alsof je pc vastslaat". In r5 hield de vastgeslagen brom na
# 0,4 s op en werd hij losse stoten met stilte ertussen. Nu blijft de crash doorlopen tot het eind: de vastgeslagen lus
# loopt ononderbroken door, en de lach zit erin als zes harde sprongen omlaag van de lus zelf (elke sprong een tik),
# de laatste lang; vonken en lage dreun eronder; eindigt zoals Malhydra in één klap (vonk, stroom eraf).
def errorlog6():
    L = 2.6; out = leeg(L)
    place(out, 0.7 * spanningsklap(), 0.0)
    c = computerklank(0.25, [(0, 150), (0.5, 230), (1, 200)]) * env([(0, 0), (0.05, 1), (1, 1)], int(0.25 * SR))
    place(out, c, 0.06)
    stuk = c[-int(0.035 * SR):]
    t = 0.31
    delen = [(0.45, 1.0, 1.05)] + [(0.17, 1.2 + 0.25 * k, 1.25 + 0.25 * k) for k in range(5)] + [(0.45, 2.45, 2.9)]
    for Lp, f0, f1 in delen:
        v = vastslaan(stuk, Lp, [(0, f0), (1, f1)], brom=0.35)
        place(out, v, t)
        if t > 0.5:
            place(out, 0.6 * tik_digi(0.015), t)
        t += Lp
    deel = out[int(0.31 * SR):int(t * SR)]
    place(out, onder(dreun(t - 0.7, [(0, 62), (1, 48)]), out[int(0.76 * SR):int(t * SR)], 0.5), 0.7)
    out[int(t * SR):] = 0
    place(out, spanningsklap(0.1), t)
    place(out, 0.6 * stroomweg(0.3), t + 0.02)
    return eind(out[:int((t + 0.36) * SR)], echo_d=0.05, g=0.08)

SOORTEN6 = [('errorlog', errorlog6)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch9/r1')
