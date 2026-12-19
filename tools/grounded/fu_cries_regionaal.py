#!/usr/bin/env python3
"""Cries regionale soorten met eigen cry (19 dec): Dustly, Hauntflare, Gengas, Harpiary, Mr. Prime, DJ Rotom, Salticonda.

Jordi: "volgende groep cries, begin van achter, vanaf de dustly lijn". Regional forms krijgen geen nieuwe cries, behalve
de Dustly-lijn; Salticonda, Harpiary, Mr. Prime en DJ Rotom wel (docs/lessen/CRIES.md).
Aanpak van de goedgekeurde batches: geluid van de inspiratie overdreven, eigen klankbron en eigen ritme per soort,
evoluties volgen het gemeten motief van de voorganger (Gastly/Haunter/Gengar, Rufflet, Mr. Mime, Silicobra) met eigen
klanken. Uitzondering: DJ Rotom scratcht de echte Rotom-cry (remix van dezelfde soort, zoals bij de evos).
Gebruik: python3 tools/grounded/fu_cries_regionaal.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel, bel
from fu_cries_batch3 import bl_saw, bl_sq
from fu_cries_batch5 import klik
from fu_cries_evos3 import laad, tape
from fu_cries_evos6 import speel, sample

rng = np.random.default_rng(73)

def leeg(L):
    return np.zeros(int(L * SR))

def ruis(n):
    return rng.normal(0, 1, n)

# ---------- Dustly-lijn (Cosmic/Poison): Bok-globule -> protoster met jets -> bruine dwerg ----------
# Lijnmotief: een fluitende gaswervel (ruis door een smalle, draaiende band = spookwind) en een sluw lachje aan het eind,
# zoals Gastly/Haunter/Gengar elk eindigen met een paar hogere tonen.
def wervel(L, pts, q=14, draai=3.0):
    """Gas dat rondwervelt: ruis door een smalle band die op en neer draait = fluitende spookwind."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.12 * np.sin(2 * np.pi * draai * t))
    return norm(reso_stabiel(ruis(n), f, q=q))

def stofje(L, dichtheid, lo=2500, hi=5500):
    """Stofkorrels: fijne, droge tikjes."""
    out = leeg(L)
    for t0 in rng.uniform(0, L - 0.01, int(L * dichtheid)):
        place(out, rng.uniform(0.2, 1) * burst(0.006, lo, hi, 0.0015), t0)
    return norm(out)

def kek(L, f0, f1, duty=0.25):
    """Eén 'ke' van het lachje: korte, nasale pulsgolf met een wipje (Gen 3-achtig, geen stem)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.3, f1), (1, f1 * 0.92)], n)
    ph = phase(f)
    x = bl_sq(ph, f, kmax=15) * 0.6 + bl_saw(ph * 1.003, f, kmax=20) * 0.4
    x = reso_stabiel(x, f * 3, q=2.5) + 0.5 * x
    return norm(lowpass(x, 4500)) * env([(0, 0), (0.08, 1), (0.6, 0.6), (1, 0)], n)

def fonkels(L, aantal, lo, hi):
    hi = min(hi, 2150); lo = min(lo, hi - 300)              # bel() heeft een 2,76x-boventoon: boven 6 kHz vouwt die terug
    out = leeg(L)
    for _ in range(aantal):
        place(out, rng.uniform(0.4, 1) * bel(rng.uniform(lo, hi), 0.25), rng.uniform(0, L - 0.25))
    return norm(out)

def dustly():
    # Gastly: lange sisfase hoog, dan een paar lage tonen die omhoog wippen. Dustly: een stofwolkje dat fluitend
    # rondwervelt (wervel omhoog en weer omlaag), stofkorrels knisperen erin, dan een klein sluw "ke-ke-kee" omhoog.
    L = 1.25
    out = leeg(L)
    place(out, 0.8 * wervel(0.75, [(0, 1300), (0.4, 2100), (1, 1500)], q=16, draai=2.5)
          * env([(0, 0), (0.15, 1), (0.8, 0.8), (1, 0)], int(0.75 * SR)), 0.0)
    place(out, 0.35 * stofje(0.75, 90), 0.0)
    for k, (t0, f0, f1) in enumerate(((0.72, 420, 520), (0.84, 480, 600), (0.96, 560, 760))):
        place(out, (0.75 + 0.1 * k) * kek(0.1 if k < 2 else 0.2, f0, f1), t0)
    place(out, 0.2 * fonkels(1.0, 4, 2600, 3600), 0.2)
    return eind(out, echo_d=0.08, g=0.25)

def straalstroom(L, pts, luid_pts):
    """Herbig-Haro-jet: brullende gasstraal (ruisband die omhoog raast) met een gierende kern."""
    n = int(L * SR)
    f = curve(pts, n)
    x = norm(reso_stabiel(ruis(n), f, q=2.0)) + 0.4 * norm(reso_stabiel(ruis(n), f * 1.6, q=10))
    return norm(np.tanh(1.5 * x)) * env(luid_pts, n)

def klop(L, f, rate, diepte=0.8):
    """Protoster: kloppende, lage kern (bandbegrensde zaag met suboctaaf, pulserend)."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = curve(f, n) if not np.isscalar(f) else np.full(n, float(f))
    x = bl_saw(phase(fr), fr, kmax=25) + 0.8 * np.sin(phase(fr * 0.5))
    x = lowpass(x, 1800)
    am = (1 - diepte) + diepte * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t - np.pi / 2)) ** 2
    return norm(x * am) * env([(0, 0), (0.05, 1), (0.85, 1), (1, 0)], n)

def jank(L, pts):
    """Rijzende spookjank aan het eind (Haunter eindigt op 550-650 Hz): nasale toon met vibrato, door de wervel heen."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.03 * np.sin(2 * np.pi * 7 * t) * np.minimum(1, t / 0.1))
    ph = phase(f)
    x = bl_sq(ph, f, kmax=13) * 0.5 + bl_saw(ph * 1.004, f, kmax=18) * 0.5
    x = reso_stabiel(x, curve([(0, 900), (1, 2200)], n), q=3) + 0.4 * x
    return norm(lowpass(np.tanh(1.4 * norm(x)), 4500)) * env([(0, 0), (0.1, 1), (0.75, 0.85), (1, 0)], n)

def hauntflare():
    # Haunter: laag gebrom rond 170-200 Hz in twee stukken, dan omhoog naar 550-650. Hauntflare: de protoster klopt
    # laag (zelfde hoogte), twee jets spuiten eruit (FWOOSH... FWOOSH, de tweede hoger), dan een spookjank die
    # omhoog trekt, met de gaswervel van Dustly eronder.
    L = 1.75
    out = leeg(L)
    place(out, 0.75 * klop(0.95, [(0, 165), (0.5, 185), (1, 200)], rate=7.5), 0.0)
    place(out, 0.85 * straalstroom(0.38, [(0, 700), (1, 2600)], [(0, 0), (0.1, 1), (0.6, 0.7), (1, 0)]), 0.18)
    place(out, 0.95 * straalstroom(0.42, [(0, 900), (1, 3200)], [(0, 0), (0.1, 1), (0.6, 0.7), (1, 0)]), 0.6)
    place(out, 1.0 * jank(0.7, [(0, 380), (0.35, 560), (0.7, 680), (1, 620)]), 0.95)
    place(out, 0.3 * wervel(1.5, [(0, 1100), (0.5, 1600), (1, 1300)], q=14, draai=4.0)
          * env([(0, 0), (0.2, 1), (0.85, 0.8), (1, 0)], int(1.5 * SR)), 0.1)
    place(out, 0.18 * fonkels(1.4, 5, 2400, 3400), 0.15)
    return eind(out, echo_d=0.09, g=0.27)

def wolkenband(L, f=48):
    """Bruine dwerg: diepe gasreus-rommel met zwevende banden (twee ontstemde lage tonen + lage ruis die golft)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * f * 1.013 * t) + 0.5 * np.sin(2 * np.pi * f * 2.02 * t)
    r = norm(lowpass(ruis(n), 260)) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.7 * t))
    return norm(np.tanh(1.8 * norm(x + 0.8 * r))) * env([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], n)

def lach(L, pts, rasp=28):
    """Gengas' lach: lage, raspende pulsgolf door een wah die meebeweegt (geen stem), dik vervormd."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.015 * np.sin(2 * np.pi * 6 * t))
    ph = phase(f)
    x = bl_sq(ph, f, kmax=21) * 0.6 + bl_saw(ph * 1.006, f, kmax=30) * 0.5 + 0.6 * np.sin(ph * 0.5)
    x = x * (0.7 + 0.3 * np.sin(2 * np.pi * rasp * t))
    x = reso_stabiel(x, f * 2.6, q=2.8) + 0.5 * x
    return norm(lowpass(np.tanh(2.2 * norm(x)), 4200)) * env([(0, 0), (0.06, 1), (0.7, 0.85), (1, 0)], n)

def radioknetter(L, dichtheid):
    """Cosmic: radio-uitbarstingen van een bruine dwerg (aurora): korte, getoonde knetterreeksjes."""
    out = leeg(L)
    for t0 in rng.uniform(0, L - 0.08, int(L * dichtheid)):
        f = rng.uniform(1800, 3200)
        for j in range(rng.integers(3, 7)):
            place(out, rng.uniform(0.3, 1) * klik(f * rng.uniform(0.9, 1.1), 0.02, 0.003), t0 + j * 0.012)
    return norm(out)

def gengas():
    # Gengar: mid-laag-HOOG-laag-hoog (350 > 267 > 575 > 290 > 520) in 0,7 s. Gengas: hetzelfde lachfiguur, langer en
    # zwaarder, als raspende pulsgolf; eronder de diepe, golvende wolkenbanden van de bruine dwerg; de gaswervel van
    # de lijn draait erdoor en radioknetter (aurora) flitst erin.
    L = 2.0
    g = leeg(L)
    noten = ((0.00, 0.22, [(0, 300), (1, 290)]), (0.22, 0.30, [(0, 240), (1, 225)]), (0.55, 0.22, [(0, 470), (0.4, 520), (1, 500)]),
             (0.80, 0.28, [(0, 250), (1, 235)]), (1.12, 0.55, [(0, 400), (0.3, 470), (0.8, 450), (1, 380)]))
    for t0, Ln, pts in noten:
        place(g, lach(Ln, pts), t0 + 0.05)
    laag = leeg(L)
    place(laag, wolkenband(1.9), 0.0)
    place(laag, 0.5 * wervel(1.8, [(0, 900), (0.5, 1300), (1, 1000)], q=12, draai=2.0)
          * env([(0, 0), (0.2, 1), (0.85, 0.8), (1, 0)], int(1.8 * SR)), 0.1)
    place(laag, 0.45 * radioknetter(1.8, 4), 0.1)
    return eind(1.0 * norm(g) + 0.6 * norm(laag), echo_d=0.11, g=0.3)

# ---------- Harpiary (Steel/Flying): harpij-arend ----------
# Rufflet: hoge kreet 1480 Hz die snel naar 900-1000 zakt. Echte harpij-arend: een dunne, lange, klagende fluitroep
# ("wiiiieee-ooo"), opvallend iel voor zo'n grote vogel. Overdreven: een lange, schelle jammerkreet met rasp.
def staal_shing(L=0.4):
    """Steel: stalen klauwen die opengaan, 'SJING': metalen schraap omhoog + heldere inharmonische klank."""
    n = int(L * SR); t = np.arange(n) / SR
    s = norm(reso_stabiel(ruis(n), curve([(0, 1800), (0.25, 4200), (1, 4000)], n), q=6)) * np.exp(-t / 0.06)
    m = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in
            ((1320, 1, 0.25), (1320 * 2.32, 0.5, 0.15), (1320 * 3.9, 0.25, 0.08)) if f < 6000)
    return norm(0.8 * s + m) * np.minimum(1, t / 0.002)

def harpijkreet(L, pts, rasp=0.35):
    """Harpij: lange, schelle, klagende kreet; bandbegrensde zaag door een smalle hoge resonantie, met trillende rasp."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t) + 0.006 * norm(lowpass(ruis(n), 40)))
    ph = phase(f)
    x = bl_saw(ph, f, kmax=8) + 0.4 * bl_saw(ph * 1.005, f * 1.005, kmax=8)
    x = x * (1 - rasp + rasp * (0.5 + 0.5 * np.sin(2 * np.pi * 47 * t)))
    x = reso_stabiel(x, f * 1.9, q=5) + 0.35 * x             # geen tanh: die vouwde boventonen terug (X-lijnen)
    return norm(lowpass(x, 5200)) * env([(0, 0), (0.04, 1), (0.6, 0.9), (1, 0)], n)

def vleugelslag(L=0.25):
    """Zware vleugelslag: lage luchtstoot."""
    n = int(L * SR); t = np.arange(n) / SR
    x = norm(lowpass(ruis(n), 700)) * np.exp(-t / 0.05) + 0.6 * np.sin(2 * np.pi * 80 * t) * np.exp(-t / 0.04)
    return norm(x) * np.minimum(1, t / 0.006)

def harpiary():
    # SJING (klauwen) -> één lange jammerkreet die hoog inzet, nog iets klimt en dan langzaam wegzakt (Rufflets
    # dalende kreet, maar uitgerekt tot een harpijroep) -> twee zware vleugelslagen met een staalklank erin.
    L = 2.0
    out = leeg(L)
    place(out, 0.8 * staal_shing(), 0.0)
    place(out, 1.0 * harpijkreet(0.28, [(0, 1250), (1, 1500)], rasp=0.2), 0.12)
    place(out, 1.0 * harpijkreet(1.15, [(0, 1450), (0.15, 1750), (0.45, 1650), (1, 980)]), 0.42)
    for t0 in (1.48, 1.72):
        place(out, 0.7 * vleugelslag(), t0)
        place(out, 0.25 * staal_shing(0.25), t0 + 0.02)
    return eind(out, echo_d=0.1, g=0.25)

# ---------- Mr. Prime (Fighting/Psychic): oude gentleman met wandelstok (bartitsu) ----------
# Mr. Mime (de voorganger, de bokser houdt Mr. Mimes cry): stapjes omhoog 176 > 300 > 349 > 244 > 381 > 431 > 514.
def stokzwiep(L=0.16, f0=600, f1=2400):
    """Wandelstok door de lucht: korte zwiep (ruisband die snel omhoog veegt)."""
    n = int(L * SR)
    x = norm(reso_stabiel(ruis(n), curve([(0, f0), (1, f1)], n), q=3))
    return x * env([(0, 0), (0.5, 1), (1, 0)], n)

def tok(vol=1.0):
    """Stok die neerkomt: de houten klap van de game (hyoushigi)."""
    d, sr, _ = sample('ethnic_flavours_hyoushigi')
    return vol * norm(tape(d, sr / SR))

def prime():
    # zwiep-zwiep met de stok (en-garde), TOK op de grond; dan een deftig "hm-hm-HMM" op de tuba langs Mr. Mimes
    # stapjes omhoog (lager en trager: een oude heer), een monocle-pling op de laatste noot en een psychische zweem.
    L = 2.0
    out = leeg(L)
    place(out, 0.7 * stokzwiep(0.14, 700, 2600), 0.0)
    place(out, 0.8 * stokzwiep(0.16, 600, 3000), 0.17)
    place(out, 1.0 * tok(), 0.36)
    tuba = leeg(L)
    for t0, f, d in ((0.52, 98, 0.14), (0.70, 116.5, 0.14), (0.90, 146.8, 0.5)):
        place(tuba, speel('tuba', f, d, a=0.02, r=0.15), t0)
    hoorn = leeg(L)
    for t0, f, d in ((0.52, 196, 0.14), (0.70, 233, 0.14), (0.90, 293.7, 0.5)):
        place(hoorn, speel('hoorn', f, d, a=0.03, r=0.15), t0)
    place(out, 0.9 * norm(tuba) + 0.45 * norm(hoorn), 0.0)
    pl = leeg(L)
    place(pl, speel('klokkenspel', 2349, 0.05, a=0.001, r=0.5), 0.95)
    place(pl, 0.5 * speel('klokkenspel', 3136, 0.05, a=0.001, r=0.4), 1.02)
    place(out, 0.35 * norm(pl), 0.0)
    place(out, 0.12 * fonkels(0.8, 4, 1800, 2600), 1.0)
    return eind(out, echo_d=0.09, g=0.22)

# ---------- DJ Rotom (Electric/Steel): Rotom-vorm, DJ ----------
# Rotom: laag 450 > hoog 1680 dat zakt naar 1430 > laag 190 > omhoog naar 620. DJ Rotom scratcht die echte cry
# op een beat (kick/hihat/snare uit de game), met een vonk op de drop en een plaat die stopt aan het eind.
def drum(naam, vol=1.0):
    d, sr, _ = sample(naam)
    return vol * norm(tape(d, sr / SR))

def scratch(x, pts, L):
    """Vinyl-scratch: de cry wordt heen en weer over de naald getrokken (positie volgt pts in seconden)."""
    n = int(L * SR)
    pos = curve(pts, n) * SR
    pos = np.clip(pos, 0, len(x) - 2)
    i = pos.astype(int); fr = pos - i
    y = x[i] * (1 - fr) + x[i + 1] * fr
    snel = np.abs(np.gradient(pos))
    return y * np.clip(snel * 1.5, 0, 1)                    # stilstaande plaat = stil

def vonk(L=0.12):
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, 3500), (1, 900)], n)
    x = bl_sq(phase(f), f, kmax=5) * (rng.random(n) > 0.4)
    return norm(lowpass(x, 5000)) * np.exp(-t / 0.04)

def djrotom():
    x = laad('rotom')
    tel = 60 / 140 / 4                                      # zestienden op 140 bpm
    L = 2.1
    beat = leeg(L)
    for k in range(16):
        t0 = k * tel
        if k in (0, 6, 8, 11):
            place(beat, drum('drum_and_percussion_kick', 1.0), t0)
        if k in (4, 12):
            place(beat, drum('sc88pro_rnd_snare', 0.7), t0)
        place(beat, drum('unknown_close_hihat', 0.25 if k % 2 else 0.4), t0)
    sc = leeg(L)
    # 1: het begin van de cry vooruit (laag > hoog), dan heen-en-weer over de hoge noot ("wikka-wikka")
    place(sc, x[:int(0.45 * SR)], 0.0)
    place(sc, scratch(x, [(0, 0.25), (0.25, 0.42), (0.5, 0.25), (0.75, 0.42), (1, 0.25)], 0.43), 0.43)
    # 2: baby-scratch over de lage noot, sneller
    place(sc, scratch(x, [(0, 0.62), (0.2, 0.78), (0.4, 0.62), (0.6, 0.78), (0.8, 0.62), (1, 0.78)], 0.43), 0.86)
    # 3: drop: de cry speelt de rest vooruit, dan stopt de plaat (toon zakt weg)
    rest = x[int(0.6 * SR):]
    place(sc, rest, 1.29)
    stop = x[int(0.35 * SR):int(0.6 * SR)]
    n = int(0.45 * SR); snel = np.linspace(1, 0.05, n); pos = np.cumsum(snel)
    pos = pos[pos < len(stop) - 2]
    i = pos.astype(int); fr = pos - i
    place(sc, (stop[i] * (1 - fr) + stop[i + 1] * fr) * np.linspace(1, 0.2, len(pos)), 1.62)
    out = 0.55 * norm(beat) + 1.0 * norm(sc)
    place(out, 0.4 * vonk(), 1.29)
    place(out, 0.3 * vonk(), 0.86)
    return eind(out, echo_d=0.06, g=0.15)

# ---------- Salticonda (Ground/Electric): opgerolde zoutkegel, accu, bulky wall ----------
# Silicobra (= de Uyuni-Silicobra): zanderig gesis dat zakt van 1400-1560 naar 650 Hz. Salticonda: hetzelfde dalende
# gesis, maar lager, trager en zwaarder; zoutkristallen knarsen als de windingen draaien; een accu zoemt aan.
def zoutknars(L, dichtheid=260, lo=1500, hi=5000):
    """Zoutkorst die onder druk kraakt: dichte, korrelige kristalkrakjes in groepjes."""
    n = int(L * SR)
    out = leeg(L)
    for t0 in rng.uniform(0, L - 0.01, int(L * dichtheid)):
        place(out, rng.uniform(0.2, 1) * burst(0.008, lo, hi, 0.002), t0)
    return norm(out) * env([(0, 0), (0.15, 1), (0.8, 0.9), (1, 0)], n)

def schuif(L=0.28):
    """Een zware winding die verschuift: lage, schurende rommel."""
    n = int(L * SR); t = np.arange(n) / SR
    x = norm(lowpass(ruis(n), 400)) + 0.6 * np.sin(2 * np.pi * 55 * t)
    return norm(x) * env([(0, 0), (0.3, 1), (1, 0)], n)

def slangsis(L, pts, q=1.6):
    """Slangengesis als Silicobra's: ruis door een dalende band, maar breder en zwaarder."""
    n = int(L * SR)
    x = norm(reso_stabiel(ruis(n), curve(pts, n), q=q))
    return x * env([(0, 0), (0.08, 1), (0.7, 0.85), (1, 0)], n)

def accuzoem(L, f=100):
    """Electric: accu die aanslaat: brommende pulsgolf (net-brom) die aanzwelt, met boventoon-knetter."""
    n = int(L * SR); t = np.arange(n) / SR
    x = bl_sq(phase(np.full(n, float(f))), np.full(n, float(f)), kmax=31) + 0.5 * bl_saw(phase(np.full(n, 2.0 * f)), np.full(n, 2.0 * f), kmax=20)
    x = x * (0.8 + 0.2 * (rng.random(n) > 0.02))
    return norm(lowpass(x, 3000)) * env([(0, 0), (0.6, 1), (0.9, 1), (1, 0)], n)

def kreun(L, pts):
    """Sandaconda's lange, lage toon (±450 Hz met een dip), als zware, raspende zoutkegel-kreun (pulsgolf + suboctaaf)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 5 * t))
    ph = phase(f)
    x = bl_sq(ph, f, kmax=13) * 0.5 + bl_saw(ph * 1.005, f, kmax=15) * 0.5 + 0.7 * np.sin(ph * 0.5)
    x = x * (0.75 + 0.25 * np.sin(2 * np.pi * 33 * t))
    x = reso_stabiel(x, curve([(0, 700), (0.5, 1100), (1, 600)], n), q=2.5) + 0.4 * x
    return norm(lowpass(x, 3500)) * env([(0, 0), (0.1, 1), (0.75, 0.9), (1, 0)], n)

def salticonda():
    # drie zware windingen schuiven (krrr... krrr... KRRR, zout knarst), dan een lang, laag gesis dat zakt
    # (Silicobra's vorm, trager); de accu zoemt eronder aan en ontlaadt aan het eind in een vonk + doffe plof.
    L = 2.3
    out = leeg(L)
    for k, t0 in enumerate((0.0, 0.3, 0.6)):
        place(out, (0.55 + 0.15 * k) * schuif(0.3), t0)
        place(out, (0.35 + 0.1 * k) * kreun(0.22, [(0, 230 + 30 * k), (1, 210 + 30 * k)]), t0 + 0.04)
        place(out, (0.4 + 0.15 * k) * zoutknars(0.3, 200 + 60 * k), t0)
    place(out, 0.5 * slangsis(1.2, [(0, 1300), (0.3, 1100), (0.6, 800), (1, 520)]), 0.85)
    place(out, 1.0 * kreun(1.15, [(0, 330), (0.25, 300), (0.45, 340), (0.7, 325), (0.85, 250), (1, 200)]), 0.85)
    place(out, 0.25 * zoutknars(1.1, 120, 2000, 5000), 0.9)
    place(out, 0.5 * accuzoem(1.3), 0.75)
    place(out, 0.7 * vonk(0.15), 1.95)
    n = int(0.3 * SR); t = np.arange(n) / SR
    place(out, 0.8 * np.sin(2 * np.pi * np.cumsum(60 * (1 + 1.5 * np.exp(-t / 0.015))) / SR) * np.exp(-t / 0.07), 1.96)
    return eind(out, echo_d=0.09, g=0.22)

# =================== Ronde 2 ===================
# Jordi over r1: "dustly lijn echt vreselijk, klinken helemaal niet zoals de pokemon eruit zien, het zijn een soort
# hemellichamen he. Harpiary veel te hoog in alles, mr prime moet veel meer gentlemanly en correct klinken, dj rotom ok
# idee, maar mag veel meer scratches, remix achtig, alsof die actief een hele vette mix van de cry aan het maken is.
# Salticonda goed".

def ruimtegalm(x, d=0.13, g=0.45, k=5):
    """Ruimte: lange, wijde galm (veel echo's die steeds donkerder worden) = de leegte om een hemellichaam."""
    out = np.concatenate([x, np.zeros(int(d * k * SR))])
    for j in range(1, k + 1):
        o = int(d * j * SR); out[o:o + len(x)] += (g ** j) * lowpass(x, max(900, 4000 - 550 * j))
    return out

def slot(x):
    x = norm(x); f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f)
    return norm(lowpass(x, 6000)) * 0.97

def nevel(L, fs, pts=((0, 0), (0.3, 1), (0.8, 0.9), (1, 0)), zweef=0.004):
    """Hemellichaam: wijde, zwevende klankwolk; elke toon drie licht ontstemde lagen met trage zweving (geen stem)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for j, f in enumerate(fs):
        fr = np.full(n, float(f)) if np.isscalar(f) else (np.asarray(f, float)[:n] if isinstance(f, np.ndarray) else curve(f, n))
        for d in (1 - zweef, 1.0, 1 + zweef):
            ph = phase(fr * d) + rng.uniform(0, 6.28)
            x += (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) / (1 + 0.4 * j)
    return norm(x) * env(list(pts), n)

def fluiter(L, f0, f1, luid=1.0):
    """'Whistler' (echt ruimtegeluid uit de magnetosfeer): een zuivere fluittoon die snel en dan traag omlaag glijdt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / (L / 3))
    return luid * np.sin(phase(f)) * env([(0, 0), (0.03, 1), (0.6, 0.6), (1, 0)], n)

def koortjirp(L, f0, f1):
    """'Chorus'-golf (ook echt ruimtegeluid): korte stijgende tjirp, als een vogeltje in de ruimte."""
    n = int(L * SR)
    f = curve([(0, f0), (1, f1)], n)
    return np.sin(phase(f)) * env([(0, 0), (0.2, 1), (1, 0)], n)

def gloed(L, f, aantal=10):
    """Gloeiend gas: fonkelende hoge glinstering (belletjes onder 2,1 kHz grondtoon, zie bel())."""
    return fonkels(L, aantal, f * 0.8, f)

def dustly2():
    # Bok-globule: een donkere stofwolk die langzaam samentrekt. Een zachte, wijde klankwolk die aanzwelt en een
    # halve toon stijgt (samentrekken), roze gas glinstert, twee kleine ruimte-tjirpjes omhoog als Gastly's tonen
    # aan het eind; lange ruimtegalm.
    L = 1.3
    out = leeg(L)
    place(out, nevel(1.2, [[(0, 196), (1, 208)], [(0, 294), (1, 311)], [(0, 392), (1, 415)]],
                     ((0, 0), (0.45, 1), (0.8, 0.8), (1, 0))), 0.0)
    place(out, 0.3 * gloed(1.0, 2000, 8), 0.15)
    place(out, 0.55 * koortjirp(0.14, 700, 1100), 0.78)
    place(out, 0.65 * koortjirp(0.2, 850, 1500), 0.95)
    return slot(ruimtegalm(out, 0.12, 0.4, 4))

def straal(L, pts, luid_pts):
    """Herbig-Haro-jet als lichtstraal: heldere, brede toon die omhoog schiet (drie lagen in kwinten) met een ruisrand."""
    n = int(L * SR)
    f = curve(pts, n); x = np.zeros(n)
    for r, a in ((1, 1), (1.5, 0.6), (2, 0.4)):
        for d in (0.995, 1.005):
            x += a * np.sin(phase(f * r * d))
    x = norm(x) + 0.25 * norm(reso_stabiel(ruis(n), f * 2, q=4))
    return norm(x) * env(luid_pts, n)

def hauntflare2():
    # protoster: de kern zwelt op als een diepe, kloppende klankwolk (Haunters lage hoogte), ontbrandt (een
    # whistler-flits), twee lichtstralen schieten eruit (de tweede hoger), dan een stijgende gloed naar Haunters
    # eindhoogte (550-650 Hz); lange ruimtegalm.
    L = 1.8
    out = leeg(L)
    n = int(1.6 * SR); t = np.arange(n) / SR
    kern = nevel(1.6, [[(0, 98), (1, 110)], [(0, 147), (1, 165)], [(0, 196), (1, 220)]], ((0, 0), (0.25, 1), (0.85, 0.9), (1, 0)))
    place(out, 0.85 * kern * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * t) ** 2), 0.0)
    place(out, 0.6 * fluiter(0.35, 3200, 900), 0.3)
    place(out, 0.8 * straal(0.4, [(0, 300), (1, 700)], [(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)]), 0.42)
    place(out, 0.9 * straal(0.45, [(0, 360), (1, 880)], [(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)]), 0.82)
    place(out, 0.8 * nevel(0.6, [[(0, 440), (1, 587)], [(0, 660), (1, 880)]], ((0, 0), (0.3, 1), (1, 0))), 1.15)
    place(out, 0.3 * gloed(1.2, 2100, 10), 0.5)
    return slot(ruimtegalm(out, 0.14, 0.45, 5))

def radiostoot(L, f0, f1):
    """Radio-uitbarsting (zoals Jupiter, ook bruine dwergen): snelle, schorre dalende zwiep van een getoonde ruisband."""
    n = int(L * SR)
    f = curve([(0, f0), (1, f1)], n)
    x = norm(reso_stabiel(ruis(n), f, q=18)) + 0.5 * np.sin(phase(f))
    return norm(x) * env([(0, 0), (0.1, 1), (1, 0)], n)

def gengas2():
    # bruine dwerg: een enorm, traag draaiend hemellichaam. Diepe, wijde klankwolk met banden die zweven (rotatie),
    # Gengars lachfiguur (mid-laag-HOOG-laag-hoog) als zware, ronde planeetklokken (buisklok + koor uit de game
    # laag gespeeld), radio-uitbarstingen van de aurora erdoor; lange ruimtegalm.
    L = 2.3
    out = leeg(L)
    n = int(2.2 * SR); t = np.arange(n) / SR
    band = nevel(2.2, [55, 82.4, 110, 165], ((0, 0), (0.15, 1), (0.85, 0.9), (1, 0)), zweef=0.008)
    place(out, 0.8 * band * (0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * t)), 0.0)
    noten = ((0.10, 349.2, 0.25), (0.38, 261.6, 0.3), (0.72, 523.3, 0.25), (1.0, 293.7, 0.3), (1.35, 466.2, 0.6))
    kl = leeg(L)
    for t0, f, d in noten:
        place(kl, speel('buisklok', f, d, a=0.002, r=0.6), t0)
        place(kl, 0.6 * speel('strijkers', f / 2, d, a=0.04, r=0.3), t0)
    place(out, 0.9 * norm(kl), 0.0)
    for t0, f0, f1 in ((0.55, 2400, 900), (1.2, 2800, 1100), (1.7, 2200, 700)):
        place(out, 0.3 * radiostoot(0.25, f0, f1), t0)
    return slot(ruimtegalm(out, 0.16, 0.45, 5))

def harpiary2():
    # zelfde opbouw als r1 ("SJING", lange kreet, vleugelslagen), maar alles een octaaf lager: een zware roofvogel.
    # Lagere, dikkere kreet met meer rasp, stalen klauwen als lage zware klank.
    L = 2.1
    out = leeg(L)
    n = int(0.45 * SR); t = np.arange(n) / SR
    s = norm(reso_stabiel(ruis(n), curve([(0, 700), (0.25, 2000), (1, 1800)], n), q=6)) * np.exp(-t / 0.07)
    m = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((520, 1, 0.3), (520 * 2.32, 0.5, 0.18), (520 * 3.9, 0.25, 0.1)))
    place(out, 0.8 * norm(0.7 * s + m), 0.0)
    place(out, 1.0 * harpijkreet(0.3, [(0, 600), (1, 720)], rasp=0.35), 0.12)
    place(out, 1.0 * harpijkreet(1.2, [(0, 700), (0.15, 860), (0.45, 800), (1, 480)], rasp=0.5), 0.45)
    for t0 in (1.55, 1.8):
        place(out, 0.8 * vleugelslag(0.28), t0)
    return eind(out, echo_d=0.1, g=0.25)

def prime2():
    # een correcte heer: één nette tik met de stok, een beleefd "ahum" (tuba, twee noten omlaag), dan een keurig,
    # afgemeten frasetje als een buiging (strijkers + hobo, klassieke slotcadans), Mr. Mimes stapjes omhoog
    # (F - D - F - B - C), monocle-pling, en een laatste nette tik. Niets wilds: alles precies op de tel.
    L = 2.3
    out = leeg(L)
    tel = 0.2
    place(out, 0.8 * tok(), 0.0)
    place(out, 0.8 * speel('tuba', 87.3, 0.12, a=0.02, r=0.1), 0.2)          # a-
    place(out, 0.8 * speel('tuba', 73.4, 0.2, a=0.02, r=0.15), 0.36)         # -hum
    fr = leeg(L)
    for k, (f, d) in enumerate(((349.2, 1), (587.3, 1), (698.5, 1), (493.9, 1), (523.3, 3))):
        t0 = 0.7 + k * tel
        place(fr, speel('hobo', f, d * tel * 0.9, a=0.015, r=0.15), t0)
        place(fr, 0.7 * speel('strijkers', f / 2, d * tel * 0.95, a=0.02, r=0.2), t0)
    bas = leeg(L)
    for t0, f, d in ((0.7, 87.3, 0.38), (1.1, 98.0, 0.18), (1.3, 130.8, 0.5)):  # IV - V - I
        place(bas, speel('strijkers', f * 2, d, a=0.02, r=0.2), t0)
    place(out, 0.9 * norm(fr) + 0.45 * norm(bas), 0.0)
    place(out, 0.3 * norm(speel('klokkenspel', 2093, 0.05, a=0.001, r=0.5)), 1.32)
    place(out, 0.7 * tok(), 1.9)
    return eind(out, echo_d=0.08, g=0.18)

def chop(x, a, b):
    s = x[int(a * SR):int(b * SR)].copy(); f = min(40, len(s) // 4)
    s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    return s

def transformer(s, rate):
    """Transformer-scratch: de fader hakt de klank snel aan en uit."""
    t = np.arange(len(s)) / SR
    return s * ((t * rate) % 1 < 0.55)

def sub808(L, pts):
    """Vette bas (808): zuivere lage toon met toonval, licht vervormd; volgt de melodie van de cry."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 1.5 * np.exp(-t / 0.02))
    return norm(np.tanh(2 * np.sin(phase(f)))) * env([(0, 0), (0.02, 1), (0.7, 0.8), (1, 0)], n)

def djrotom2():
    # DJ Rotom maakt live een vette mix van de Rotom-cry: intro met de cry door een filter dat opengaat, dan
    # scratch op scratch over de beat (wikka's, chirps, transformer, stotter-edits van de hoge noot), een bas die de
    # melodie van de cry volgt, een backspin, drop: de hele cry over de volle beat met nog een laatste scratch-rol,
    # en de plaat stopt.
    x = laad('rotom')
    tel = 60 / 140 / 4
    L = 3.6
    beat = leeg(L)
    for k in range(int(2.9 / tel)):
        t0 = k * tel; s = k % 16
        if t0 < 0.45:
            continue
        if s in (0, 6, 8, 11) or (t0 > 2.0 and s in (3, 14)):
            place(beat, drum('drum_and_percussion_kick', 1.0), t0)
        if s in (4, 12):
            place(beat, drum('sc88pro_rnd_snare', 0.75), t0)
        place(beat, drum('unknown_close_hihat', 0.25 if k % 2 else 0.4), t0)
        if s == 14 and t0 > 2.0:
            place(beat, drum('unknown_open_hihat', 0.3), t0)
    sc = leeg(L)
    n = int(0.45 * SR)
    intro = x[:n] * curve([(0, 0.3), (1, 1)], n)
    place(sc, lowpass(intro, 900) * 0.6 + hp(intro, 900) * curve([(0, 0), (1, 1)], n), 0.0)
    t0 = 0.45
    acties = [
        ('scr', [(0, 0.25), (0.5, 0.42), (1, 0.25)], 2),          # wikka-wikka
        ('scr', [(0, 0.25), (0.5, 0.42), (1, 0.25)], 1),
        ('stot', (0.26, 0.31), 2),                                # stotter-edit van de hoge noot
        ('chirp', [(0, 0.62), (0.3, 0.78), (1, 0.62)], 1),        # chirp op de lage noot
        ('trans', (0.25, 0.45), 2),                               # transformer
        ('scr', [(0, 0.05), (0.5, 0.3), (1, 0.05)], 2),
        ('stot', (0.62, 0.68), 2),
        ('scr', [(0, 0.62), (0.25, 0.8), (0.5, 0.62), (0.75, 0.8), (1, 0.62)], 2),
        ('back', None, 2),                                        # backspin naar de drop
    ]
    for soort, arg, tellen in acties:
        Lt = tellen * tel
        if soort in ('scr', 'chirp'):
            s = scratch(x, arg, Lt)
            if soort == 'chirp':
                s = transformer(s, 1 / tel)
        elif soort == 'stot':
            st = chop(x, *arg); s = np.concatenate([st] * tellen)[:int(Lt * SR)]
        elif soort == 'trans':
            s = transformer(chop(x, *arg), 2 / tel)[:int(Lt * SR)]
        else:
            s = scratch(x, [(0, 0.9), (1, 0.0)], Lt) * curve([(0, 1), (1, 0.3)], int(Lt * SR))
        place(sc, s, t0); t0 += Lt
    drop = t0
    place(sc, x[:int(0.62 * SR)], drop)
    place(sc, 0.9 * scratch(x, [(0, 0.3), (0.25, 0.42), (0.5, 0.3), (0.75, 0.42), (1, 0.3)], 4 * tel), drop + 0.62)
    stop = x[int(0.6 * SR):]
    m = int(0.5 * SR); pos = np.cumsum(np.linspace(1, 0.05, m)); pos = pos[pos < len(stop) - 2]
    i = pos.astype(int); f = pos - i
    eindt = drop + 0.62 + 4 * tel
    place(sc, (stop[i] * (1 - f) + stop[i + 1] * f) * np.linspace(1, 0.2, len(pos)), eindt)
    bas = leeg(L)
    for t, f, d in ((drop, 55, 0.25), (drop + 0.25, 98, 0.3), (drop + 0.6, 41, 0.3)):  # Rotom: laag-hoog-laag
        place(bas, sub808(d, [(0, f), (1, f)]), t)
    out = 0.5 * norm(beat) + 1.0 * norm(sc) + 0.55 * norm(bas)
    place(out, 0.4 * vonk(), drop)
    return eind(out[:int((eindt + 0.55) * SR)], echo_d=0.06, g=0.12)

SOORTEN2 = [('dustly', dustly2), ('hauntflare', hauntflare2), ('gengas', gengas2), ('harpiary', harpiary2),
            ('mrprime', prime2), ('djrotom', djrotom2)]

# =================== Ronde 3 ===================
# Jordi over r2: "harpiary is te hoog en niet staal genoeg, de dustly lijn goed begin, maar moeten nog iets giftiger
# en fouter klinken, mr prime is nu teveel een muziekje, dj rotom is nu echt een bende, het klinkt niet als een
# fatsoenlijke remix maar eerder als een glitch".
from fu_cries_legendaries import bubbels

def gifbel(L, dichtheid=14, lo=120, hi=380):
    """Poison: dikke, trage gifbellen die opborrelen en ploppen (laag, stroperig)."""
    return bubbels(L, dichtheid, lo, hi)

def vals(L, f, pts=((0, 0), (0.3, 1), (0.8, 0.9), (1, 0)), zak=0.0):
    """Fout: een valse klankwolk (grondtoon, tritonus, kleine secunde erboven) die aan het eind omlaag wegzakt."""
    n = int(L * SR)
    buig = curve([(0, 1), (0.6, 1), (1, 1 - zak)], n)
    return nevel(L, [f * buig, f * 1.414 * buig, f * 1.06 * buig], pts, zweef=0.006)

def zuur(x, f=37):
    """Giftig: ringmodulatie op een lage frequentie geeft een zure, rotte zweem over de klank."""
    t = np.arange(len(x)) / SR
    return 0.6 * x + 0.4 * x * np.sin(2 * np.pi * f * t)

def dustly3():
    # r2 + giftig en fout: onder de samentrekkende wolk een valse klankwolk (tritonus, kleine secunde) die zuur
    # zweeft, gifbellen borrelen op, de twee tjirpjes buigen aan het eind gemeen omlaag.
    L = 1.4
    out = leeg(L)
    place(out, 0.8 * nevel(1.2, [[(0, 196), (1, 208)], [(0, 294), (1, 311)], [(0, 392), (1, 415)]],
                           ((0, 0), (0.45, 1), (0.8, 0.8), (1, 0))), 0.0)
    place(out, 0.6 * zuur(vals(1.2, 277, ((0, 0), (0.5, 1), (0.85, 0.8), (1, 0)), zak=0.06)), 0.0)
    place(out, 0.35 * gifbel(1.1, 10), 0.1)
    place(out, 0.25 * gloed(1.0, 2000, 6), 0.15)
    n = int(0.16 * SR)
    place(out, 0.55 * np.sin(phase(curve([(0, 700), (0.5, 1100), (1, 800)], n))) * env([(0, 0), (0.2, 1), (1, 0)], n), 0.8)
    n = int(0.3 * SR)
    place(out, 0.65 * np.sin(phase(curve([(0, 850), (0.4, 1500), (1, 950)], n))) * env([(0, 0), (0.15, 1), (1, 0)], n), 0.98)
    return slot(ruimtegalm(out, 0.12, 0.4, 4))

def hauntflare3():
    # r2 + giftig en fout: de kern klopt als een vals akkoord, de lichtstralen trekken een zure ringmod-zweem mee,
    # gifbellen, en de stijgende gloed eindigt op een tritonus die omlaag wegzakt.
    L = 1.9
    out = leeg(L)
    n = int(1.6 * SR); t = np.arange(n) / SR
    kern = nevel(1.6, [[(0, 98), (1, 110)], [(0, 139), (1, 156)], [(0, 104), (1, 117)]], ((0, 0), (0.25, 1), (0.85, 0.9), (1, 0)))
    place(out, 0.85 * zuur(kern * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * t) ** 2), 29), 0.0)
    place(out, 0.6 * fluiter(0.35, 3200, 900), 0.3)
    place(out, 0.8 * zuur(straal(0.4, [(0, 300), (1, 700)], [(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)])), 0.42)
    place(out, 0.9 * zuur(straal(0.45, [(0, 360), (1, 880)], [(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)])), 0.82)
    m = int(0.7 * SR); buig = curve([(0, 1), (0.55, 1.3), (1, 1.12)], m)
    place(out, 0.8 * nevel(0.7, [440 * buig, 622 * buig], ((0, 0), (0.3, 1), (1, 0))), 1.15)
    place(out, 0.4 * gifbel(1.5, 12, 100, 300), 0.2)
    place(out, 0.25 * gloed(1.2, 2100, 8), 0.5)
    return slot(ruimtegalm(out, 0.14, 0.45, 5))

def gengas3():
    # r2 + giftig en fout: de planeetklokken krijgen een valse tweede klok (kleine secunde erboven), de wolkenbanden
    # een zure rotte zweem en een tritonus, gifbellen borrelen; het slot zakt gemeen weg.
    L = 2.4
    out = leeg(L)
    n = int(2.2 * SR); t = np.arange(n) / SR
    band = nevel(2.2, [55, 77.8, 110, 116.5], ((0, 0), (0.15, 1), (0.85, 0.9), (1, 0)), zweef=0.008)
    place(out, 0.8 * zuur(band * (0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * t)), 23), 0.0)
    noten = ((0.10, 349.2, 0.25), (0.38, 261.6, 0.3), (0.72, 523.3, 0.25), (1.0, 293.7, 0.3), (1.35, 466.2, 0.6))
    kl = leeg(L)
    for k, (t0, f, d) in enumerate(noten):
        place(kl, speel('buisklok', f, d, a=0.002, r=0.6), t0)
        place(kl, 0.45 * speel('buisklok', f * 1.06, d, a=0.002, r=0.5), t0 + 0.01)      # valse klok
        lijn = curve([(0, f / 2), (0.7, f / 2), (1, f / 2 * (0.85 if k == 4 else 1))], int((d + 0.3) * SR))
        place(kl, 0.6 * speel('strijkers', lijn, d, a=0.04, r=0.3), t0)
    place(out, 0.9 * norm(kl), 0.0)
    for t0, f0, f1 in ((0.55, 2400, 900), (1.2, 2800, 1100), (1.7, 2200, 700)):
        place(out, 0.3 * radiostoot(0.25, f0, f1), t0)
    place(out, 0.35 * gifbel(2.0, 10, 80, 260), 0.1)
    return slot(ruimtegalm(out, 0.16, 0.45, 5))

STAALMODI = ((1, 1.0, 14), (2.32, 0.7, 18), (3.87, 0.5, 22), (5.41, 0.35, 26))
def staalstem(x, f0):
    """Steel: de kreet door metalen resonanties (inharmonische modi van een stalen plaat) = de stem klinkt als metaal."""
    n = len(x)
    y = sum(a * reso_stabiel(x, np.full(n, f0 * m), q=q) for m, a, q in STAALMODI if f0 * m < 5800)
    return norm(y)

def aambeeld(f=240, L=0.6):
    """Zware staalklank (zwaard op aambeeld): lage inharmonische modi die lang naklinken + klap."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (0.35 / m ** 0.5)) for m, a, q in STAALMODI if f * m < 5800)
    return norm(x + 0.5 * burst(L, 800, 4000, 0.01)) * np.minimum(1, t / 0.001)

def harpiary3():
    # r2 nog een kwart lager (kreet 380-560 Hz) en van staal: de kreet gaat door metalen resonanties en krijgt
    # een schurende metaalrand; KLANG van de klauwen vooraan, vleugelslagen als stalen veren (zware klap + ring).
    L = 2.2
    out = leeg(L)
    place(out, 0.9 * aambeeld(230), 0.0)
    k1 = harpijkreet(0.3, [(0, 420), (1, 500)], rasp=0.4)
    k2 = harpijkreet(1.2, [(0, 480), (0.15, 580), (0.45, 540), (1, 330)], rasp=0.55)
    for kr, t0, f0 in ((k1, 0.12, 470), (k2, 0.45, 540)):
        place(out, 0.55 * kr + 0.75 * staalstem(kr, f0), t0)
    place(out, 0.3 * schraap_m(1.1, [(0, 1600), (0.4, 1900), (1, 1200)]), 0.5)
    for t0 in (1.55, 1.82):
        place(out, 0.8 * vleugelslag(0.28), t0)
        place(out, 0.45 * aambeeld(310, 0.35), t0 + 0.01)
    return eind(out, echo_d=0.1, g=0.25)

def schraap_m(L, pts):
    """Metaal over metaal: smalle ruisband die schokt."""
    n = int(L * SR)
    x = norm(reso_stabiel(ruis(n), curve(pts, n), q=10))
    return x * (0.5 + 0.5 * (norm(lowpass(ruis(n), 40)) > -0.2)) * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], n)

def prime3(variant):
    # geen muziekje meer: één cry. Een nette tik met de stok, dan Mr. Mimes stapjes omhoog als één doorlopende,
    # deftige glijdende toon (geen losse noten) en een monocle-ting.
    # A: de toon is de hobo uit de game een octaaf lager (fagot-achtig, beschaafd, neusje omhoog).
    # B: Mr. Mimes eigen cry, trager en lager (een oude heer), met tik en ting erbij.
    L = 1.7
    out = leeg(L)
    place(out, 0.8 * tok(), 0.0)
    if variant == 'a':
        lijn = [(0, 88), (0.12, 150), (0.3, 175), (0.42, 123), (0.55, 190), (0.7, 215), (0.85, 257), (1, 233)]
        n = int(1.15 * SR)
        f = curve(lijn, n) * (1 + 0.008 * np.sin(2 * np.pi * 5.5 * np.arange(n) / SR))
        toon_ = speel('hobo', f, 1.15, a=0.03, r=0.2)
        place(out, 1.0 * norm(lowpass(toon_, 2600)), 0.18)        # lowpass: spiegelbeelden van het ver omlaag gespeelde sample
    else:
        x = tape(laad('mr_mime'), 0.82)
        place(out, 1.0 * norm(lowpass(x, 4500)), 0.18)
    place(out, 0.3 * norm(speel('klokkenspel', 2093, 0.05, a=0.001, r=0.5)), 1.25)
    return eind(out, echo_d=0.08, g=0.18)

def zacht_scratch(x, a, b, L, heen=True):
    """Nette baby-scratch: de plaat gaat vloeiend (cosinus) van a naar b (heen) of terug, in precies één tel."""
    n = int(L * SR); u = 0.5 - 0.5 * np.cos(np.pi * np.arange(n) / n)
    pos = (a + (b - a) * u if heen else b + (a - b) * u) * SR
    i = np.clip(pos.astype(int), 0, len(x) - 2); fr = pos - i
    y = x[i] * (1 - fr) + x[i + 1] * fr
    snel = np.abs(np.gradient(pos))
    return y * np.clip(snel * 1.2, 0, 1) * env([(0, 0), (0.08, 1), (0.92, 1), (1, 0)], n)

def djrotom3():
    # een nette remix, alles op de tel (120 bpm): de beat loopt door; maat 1 speelt de Rotom-cry helder en heel;
    # maat 2 vier nette baby-scratches over de hoge noot op de achtsten, dan de cry in stukjes op de tel
    # ("laag - laag - HOOG"), het slot van de cry met een bas eronder en de plaat die stopt.
    x = laad('rotom')
    bt = 0.5; ac = bt / 2
    L = 4.0
    beat = leeg(L)
    for k in range(int(3.5 / ac)):
        t0 = k * ac; s = k % 8
        if s in (0, 3, 4):
            place(beat, drum('drum_and_percussion_kick', 1.0), t0)
        if s in (2, 6):
            place(beat, drum('sc88pro_rnd_snare', 0.7), t0)
        place(beat, drum('unknown_close_hihat', 0.35), t0)
    sc = leeg(L)
    place(sc, x, 0.0)                                                  # maat 1: de cry heel
    for k in range(4):                                                 # maat 2: vier scratches op de achtsten
        place(sc, zacht_scratch(x, 0.26, 0.42, ac, heen=(k % 2 == 0)), 2 * bt + k * ac)
    for k, (a, b) in enumerate(((0.05, 0.2), (0.05, 0.2), (0.26, 0.5))):  # stukjes op de tel
        place(sc, chop(x, a, b), 3 * bt + k * ac)
    place(sc, chop(x, 0.62, 1.0), 4 * bt + ac)
    stop = x[int(0.8 * SR):]
    m = int(0.5 * SR); pos = np.cumsum(np.linspace(1, 0.05, m)); pos = pos[pos < len(stop) - 2]
    i = pos.astype(int); fr = pos - i
    place(sc, (stop[i] * (1 - fr) + stop[i + 1] * fr) * np.linspace(1, 0.2, len(pos)), 5 * bt + ac)
    bas = leeg(L)
    for t0, f, d in ((0.0, 55, 0.45), (0.5, 55, 0.2), (1.0, 98, 0.45), (2.0, 82.4, 0.9), (3.0, 55, 0.45), (3.5, 98, 0.4), (4 * bt + ac, 49, 0.6)):
        place(bas, sub808(d, [(0, f), (1, f)]), t0)
    out = 0.45 * norm(beat) + 1.0 * norm(sc) + 0.5 * norm(bas)
    eindt = 5 * bt + ac + 0.55
    return eind(out[:int(eindt * SR)], echo_d=0.06, g=0.12)

SOORTEN3 = [('dustly', dustly3), ('hauntflare', hauntflare3), ('gengas', gengas3), ('harpiary', harpiary3),
            ('mrprime_a', lambda: prime3('a')), ('mrprime_b', lambda: prime3('b')), ('djrotom', djrotom3)]

# =================== Ronde 4 ===================
# Jordi over r3: "harpiary mag scherper, strenger, sterker, meer een roofvogel kreet met staal erin, mr prime b mag
# je nog iets strakker en netter, dan is die goed, dj rotom beter, maar kan nog iets meer een dj-beat worden, met
# een drum beat op de scratches en net wat beter getimed op de tel".
from fu_cries_evos3 import volume

def vervorm(x, drive, cutoff=5200):
    """Harde vervorming zonder terugvouwen: 4x overbemonsteren, tanh, alles boven cutoff weg, terug."""
    n = len(x); k = 4
    u = np.interp(np.arange(n * k) / k, np.arange(n), x)
    y = np.tanh(drive * norm(u))
    Y = np.fft.rfft(y); fr = np.fft.rfftfreq(len(y), 1 / (SR * k)); Y[fr > cutoff] = 0
    return norm(np.fft.irfft(Y, len(y))[::k])

def roofkreet(L, pts, rasp=0.5):
    """Roofvogelkreet: harde aanzet, scherpe bovenresonantie (2-3 kHz = snerpend), raspende ruis die meetrilt, hard
    vervormd; de grondtoon blijft laag (Harpiary r1 was te hoog)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 7 * t) + 0.008 * norm(lowpass(ruis(n), 50)))
    ph = phase(f)
    x = bl_saw(ph, f) + 0.5 * bl_sq(ph * 1.004, f * 1.004)
    am = 1 - rasp + rasp * (0.5 + 0.5 * np.sin(2 * np.pi * 53 * t)) ** 2
    x = x * am + 0.35 * rasp * norm(reso_stabiel(ruis(n), f * 4, q=3)) * am
    x = 0.5 * x + reso_stabiel(x, np.clip(f * 4.5, 0, 3200), q=4) + 0.6 * reso_stabiel(x, np.clip(f * 2.2, 0, 2000), q=3)
    return vervorm(x, 3.0) * env([(0, 0), (0.015, 1), (0.6, 0.9), (1, 0)], n)

def harpiary4():
    # KLANG + scherpe, strenge roofvogelkreet "KRIE-AAAH": korte felle aanzet omhoog, dan de lange kreet die hard
    # inzet en zakt; staal zit erin (metalen resonanties + ringmod-glans op de kreet), metaal snerpt mee;
    # twee zware vleugelslagen met staalklank.
    L = 2.2
    out = leeg(L)
    place(out, 1.0 * aambeeld(230), 0.0)
    k1 = roofkreet(0.22, [(0, 480), (1, 620)], rasp=0.4)
    k2 = roofkreet(1.15, [(0, 600), (0.1, 680), (0.4, 620), (1, 380)], rasp=0.6)
    for kr, t0, f0 in ((k1, 0.1, 540), (k2, 0.36, 620)):
        tt = np.arange(len(kr)) / SR
        glans_ = kr * np.sin(2 * np.pi * 1730 * tt)                    # inharmonische metaalglans
        place(out, 0.85 * kr + 0.55 * staalstem(kr, f0) + 0.25 * norm(lowpass(glans_, 5000)), t0)
    place(out, 0.3 * schraap_m(1.0, [(0, 2200), (0.4, 2600), (1, 1700)]), 0.4)
    for t0 in (1.5, 1.76):
        place(out, 0.8 * vleugelslag(0.28), t0)
        place(out, 0.5 * aambeeld(310, 0.35), t0 + 0.01)
    return eind(out, echo_d=0.09, g=0.2)

def inzet(x, drempel=0.2):
    """Eerste sample waar de klank echt begint (volume boven de drempel)."""
    e = volume(x, 4)
    return int(np.argmax(e > drempel))

def prime4b():
    # B strakker en netter: Mr. Mimes cry precies bijgesneden (geen aanloop, staart kort en netjes uitgedoofd),
    # tik vlak ervoor, ting precies op het eind; minder galm.
    x = tape(laad('mr_mime'), 0.82)
    e = volume(x, 4); a = inzet(x, 0.08); b = len(e) - int(np.argmax(e[::-1] > 0.08))
    x = x[a:b].copy(); f = int(0.04 * SR); x[-f:] *= np.linspace(1, 0, f)
    L = 0.14 + len(x) / SR + 0.45
    out = leeg(L)
    place(out, 0.75 * tok(), 0.0)
    place(out, 1.0 * norm(lowpass(x, 4500)), 0.14)
    place(out, 0.3 * norm(speel('klokkenspel', 2093, 0.05, a=0.001, r=0.4)), 0.14 + len(x) / SR - 0.02)
    return eind(out, echo_d=0.07, g=0.1)

def djrotom4():
    # DJ-beat (120 bpm, boom-bap): kick, snare + klap op 2 en 4, hihats op de achtsten, de hele tijd door, ook onder
    # de scratches. Elke klank begint precies op de tel (inzet gemeten en gelijkgezet). Maat 1: de cry heel op tel 1;
    # scratches op tel 3-4 (vier achtsten). Maat 2: stukjes op 1, 1-en, 2; het slot op tel 3 en de plaat stopt.
    x = laad('rotom')
    bt = 0.5; ac = bt / 2
    L = 4.2
    def op(dst, s, t):                                   # zet een klank zo neer dat zijn inzet precies op t valt
        place(dst, s, max(0.0, t - inzet(s) / SR))
    beat = leeg(L)
    kick = (0, 3, 4, 5)                                  # achtsten in de maat
    for k in range(int(3.5 / ac) + 1):
        t0 = k * ac; s = k % 8
        if s in kick:
            op(beat, drum('drum_and_percussion_kick', 1.0), t0)
        if s in (2, 6):
            op(beat, drum('sc88pro_rnd_snare', 0.8), t0)
            op(beat, 0.5 * norm(burst(0.08, 900, 4000, 0.02)), t0)           # klap
        op(beat, drum('unknown_close_hihat', 0.45 if s % 2 == 0 else 0.3), t0)
    sc = leeg(L)
    op(sc, x, 0.0)
    for k in range(4):
        place(sc, zacht_scratch(x, 0.26, 0.42, ac, heen=(k % 2 == 0)), 2 * bt + k * ac)
    for k, (a, b) in enumerate(((0.05, 0.2), (0.05, 0.2), (0.26, 0.5))):
        op(sc, chop(x, a, b), 4 * bt + k * ac)
    slot_ = chop(x, 0.62, 1.0)
    op(sc, slot_, 6 * bt)
    stop = x[int(0.8 * SR):]
    m = int(0.5 * SR); pos = np.cumsum(np.linspace(1, 0.05, m)); pos = pos[pos < len(stop) - 2]
    i = pos.astype(int); fr = pos - i
    place(sc, (stop[i] * (1 - fr) + stop[i + 1] * fr) * np.linspace(1, 0.2, len(pos)), 6 * bt + 0.38)
    bas = leeg(L)
    for t0, f, d in ((0.0, 55, 0.45), (0.75, 55, 0.2), (1.0, 98, 0.45), (2.0, 82.4, 0.45), (2.5, 82.4, 0.2),
                     (3.0, 49, 0.6)):
        place(bas, sub808(d, [(0, f), (1, f)]), t0)
    out = 0.55 * norm(beat) + 1.0 * norm(sc) + 0.5 * norm(bas)
    eindt = 6 * bt + 0.38 + 0.55
    return eind(out[:int(eindt * SR)], echo_d=0.06, g=0.1)

SOORTEN4 = [('harpiary', harpiary4), ('mrprime_b', prime4b), ('djrotom', djrotom4)]

# =================== Ronde 5 ===================
# Jordi over r4: "harpiary lijkt nergens op, veel te zwak, braviary krijst veel meer, dat mag harpiary ook, maar dan
# iets meer metallic, mr prime mag iets de mr mime cry in iets langzamer, zodat het meer classy klinkt. dj rotom moet
# de rotom cry veel eerder remixen, niet pas als die klaar is, wel 4 sec lengte idd".
from fu_cries_evos3 import rek, toon as transponeer, melodie

def metaal(x, f0=900):
    """Metallic maken: metalen resonanties (staalplaat-modi) + ringmodulatie-glans + vervorming, origineel blijft hoorbaar."""
    t = np.arange(len(x)) / SR
    m = staalstem(x, f0)
    rm = norm(lowpass(x * np.sin(2 * np.pi * 1370 * t), 5000))
    return norm(0.75 * norm(x) + 0.55 * m + 0.3 * rm)

def harpiary5(variant):
    # KLANG van de stalen klauwen, dan de krijs.
    # A: Braviary's eigen krijs (dezelfde vorm: hoog vasthouden, zakken, weer hoog, zakken), iets langer, metallic
    #    gemaakt; zo krijst hij net zo hard.
    # B: eigen roofvogelklank die Braviary's gemeten toonlijn en volume precies volgt, metallic.
    L = 1.9
    out = leeg(L)
    place(out, 0.8 * aambeeld(260, 0.5), 0.0)
    b = laad('braviary')
    b = b[inzet(b, 0.08):]
    if variant == 'a':
        k = vervorm(rek(b, 1.15), 1.6)
    else:
        f = melodie(b, 450, 2200)
        e = volume(b, 6)
        n = len(b); tt = np.arange(n) / SR
        ph = phase(f)
        x = bl_saw(ph, f) + 0.5 * bl_sq(ph * 1.004, f * 1.004)
        x = x * (0.6 + 0.4 * (0.5 + 0.5 * np.sin(2 * np.pi * 53 * tt)) ** 2)
        x = 0.5 * x + reso_stabiel(x, np.clip(f * 1.7, 0, 3400), q=4)
        k = rek(vervorm(x, 3.0) * e, 1.15)
    place(out, 1.0 * metaal(k, 820), 0.08)
    return eind(out, echo_d=0.09, g=0.2)

def prime5():
    # zoals r4-B (goedgekeurde opzet: tik, cry, ting), maar Mr. Mimes cry nog iets langzamer (zelfde toonhoogte als r4)
    x = rek(tape(laad('mr_mime'), 0.82), 1.25)
    e = volume(x, 4); a = inzet(x, 0.08); b = len(e) - int(np.argmax(e[::-1] > 0.08))
    x = x[a:b].copy(); f = int(0.05 * SR); x[-f:] *= np.linspace(1, 0, f)
    L = 0.14 + len(x) / SR + 0.45
    out = leeg(L)
    place(out, 0.75 * tok(), 0.0)
    place(out, 1.0 * norm(lowpass(x, 4500)), 0.14)
    place(out, 0.3 * norm(speel('klokkenspel', 2093, 0.05, a=0.001, r=0.4)), 0.14 + len(x) / SR - 0.02)
    return eind(out, echo_d=0.07, g=0.1)

def djrotom5():
    # de remix begint meteen (de cry speelt nooit eerst heel): 120 bpm, de beat loopt vanaf tel 1, alles op de tel.
    # Maat 1: laag - laag - HOOG (stukjes), dan vier baby-scratches over de hoge noot. Maat 2: het begin van de cry
    # (laag > hoog), twee scratches over de lage noot, het slot van de cry en de plaat stopt. 4 s.
    x = laad('rotom')
    bt = 0.5; ac = bt / 2
    L = 4.6
    def op(dst, s, t):
        place(dst, s, max(0.0, t - inzet(s) / SR))
    beat = leeg(L)
    for k in range(int(3.75 / ac) + 1):
        t0 = k * ac; s_ = k % 8
        if s_ in (0, 3, 4, 5):
            op(beat, drum('drum_and_percussion_kick', 1.0), t0)
        if s_ in (2, 6):
            op(beat, drum('sc88pro_rnd_snare', 0.8), t0)
            op(beat, 0.5 * norm(burst(0.08, 900, 4000, 0.02)), t0)
        op(beat, drum('unknown_close_hihat', 0.45 if s_ % 2 == 0 else 0.3), t0)
    sc = leeg(L)
    for k, (a, b) in enumerate(((0.05, 0.2), (0.05, 0.2), (0.26, 0.5))):     # maat 1, tel 1 - 1en - 2
        op(sc, chop(x, a, b), k * ac)
    for k in range(4):                                                      # tel 3-4: scratches
        place(sc, zacht_scratch(x, 0.26, 0.42, ac, heen=(k % 2 == 0)), 2 * bt + k * ac)
    op(sc, chop(x, 0.0, 0.48), 4 * bt)                                      # maat 2, tel 1-2: begin van de cry
    for k in range(2):                                                      # tel 2en-3: scratches laag
        place(sc, zacht_scratch(x, 0.62, 0.8, ac, heen=(k % 2 == 0)), 5 * bt + ac + k * ac)
    slot_ = chop(x, 0.62, 1.0)
    op(sc, slot_, 6 * bt + ac)                                              # tel 3en: slot
    stop = x[int(0.8 * SR):]
    m = int(0.5 * SR); pos = np.cumsum(np.linspace(1, 0.05, m)); pos = pos[pos < len(stop) - 2]
    i = pos.astype(int); fr = pos - i
    place(sc, (stop[i] * (1 - fr) + stop[i + 1] * fr) * np.linspace(1, 0.2, len(pos)), 7 * bt + 0.13)
    bas = leeg(L)
    for t0, f, d in ((0.0, 55, 0.2), (0.25, 55, 0.2), (0.5, 98, 0.45), (1.0, 82.4, 0.9), (2.0, 55, 0.45),
                     (2.5, 98, 0.45), (3.25, 49, 0.6)):
        place(bas, sub808(d, [(0, f), (1, f)]), t0)
    out = 0.55 * norm(beat) + 1.0 * norm(sc) + 0.5 * norm(bas)
    return eind(out[:int(3.95 * SR)], echo_d=0.06, g=0.1)

SOORTEN5 = [('harpiary_a', lambda: harpiary5('a')), ('harpiary_b', lambda: harpiary5('b')), ('mrprime_b', prime5),
            ('djrotom', djrotom5)]

SOORTEN = [('dustly', dustly), ('hauntflare', hauntflare), ('gengas', gengas), ('harpiary', harpiary),
           ('mrprime', prime), ('djrotom', djrotom), ('salticonda', salticonda)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5}.get(outdir.rstrip('/')[-2:], SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/regionaal/r5')
