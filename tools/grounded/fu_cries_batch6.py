#!/usr/bin/env python3
"""Cries batch 6 (19 dec): Wagogogon, Hexpress, Pitaling, Pitaleap, Pitarex, Axolaunch, Pyrowyrm, Sipmate, Rowmate.

Jordi: "ga verder met de volgende batch cries, startend bij wagogogon. Belangrijk bij die en zijn evolutie dat de
geestelijke snelheid echt uit de cry gemaakt moet worden. Alsof bij wagogogon echt een roestige mijnkart veel sneller
gaat dan zou moeten met een bijna kinderlijk lachende ghost en bij hexpress moet het hels en gevaarlijk klinken alsof
die veel te hard gaat en het fout gaat, met ghoul achtige geluiden erbij".
Aanpak van de goedgekeurde batches (docs/lessen/CRIES.md): geluid van de inspiratie overdreven, eigen klankbron en eigen
ritme per soort, evoluties volgen het motief van de voorganger, synthetisch (geen stem, niets geknipt).
Gebruik: python3 tools/grounded/fu_cries_batch6.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel, stoot, bel
from fu_cries_batch2 import knetter
from fu_cries_batch3 import bl_saw, bl_sq
from fu_cries_legendaries import bubbels

rng = np.random.default_rng(91)

def leeg(L):
    return np.zeros(int(L * SR))

def tijden(L, r0, r1):
    """Tijdstippen van een ritme dat van r0 naar r1 slagen per seconde gaat (versnellen)."""
    out, t = [], 0.0
    while t < L:
        out.append(t)
        t += 1.0 / (r0 + (r1 - r0) * t / L)
    return out

# ---------- Spooktrein-lijn: Wagogogon -> Hexpress (Steel/Ghost) ----------
def ijzer(fr, L=0.12, luid=1.0, roest=0.3):
    """Wiel over een railnaad: metalen klank (inharmonische boventonen) met een roestig ratelje erin."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * fr * m * t) * np.exp(-t / d) for m, a, d in
            ((1, 1, 0.05), (2.41, 0.6, 0.03), (3.93, 0.35, 0.02), (5.6, 0.2, 0.012)) if fr * m < 6000)
    x = x + roest * burst(L, 900, 4500, 0.01)
    return luid * norm(x) * np.minimum(1, t / 0.001)

def piepwiel(L, pts, ruw=0.5):
    """Roestig wiel dat piept: stick-slip-gepiep (bandbegrensde zaag die hapert en in toon schokt)."""
    n = int(L * SR)
    f = curve(pts, n) * (1 + 0.04 * norm(lowpass(rng.normal(0, 1, n), 25)))
    x = bl_saw(phase(f), f)
    hapert = 0.4 + 0.6 * (norm(lowpass(rng.normal(0, 1, n), 60)) > -0.3 + ruw * 0.2)
    x = reso_stabiel(x * hapert, f * 2, q=4.0) + 0.5 * x
    return norm(lowpass(np.tanh(1.5 * norm(x)), 4500)) * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], n)

def helder(ph, f, toon):
    """Heldere toon zonder terugvouwen (FM gaf spooklijnen boven in het spectrogram): boventonen alleen < 6 kHz."""
    return sum((toon ** (k - 1) / k) * np.where(k * f < 6000, np.sin(k * ph), 0.0) for k in range(1, 7))

def giechel(L, f0, toon, sprong=1.25):
    """Eén 'hi' van de geest: heldere FM-toon die omhoog wipt en terugvalt, met spookvibrato (geen stem)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0 * 0.9), (0.25, f0 * sprong), (1, f0)], n) * (1 + 0.03 * np.sin(2 * np.pi * 11 * t))
    ph = phase(f)
    x = helder(ph, f, toon) + 0.25 * np.sin(ph * 1.5)                    # kwint erbij = spookachtig hol
    return norm(lowpass(x, 4500)) * env([(0, 0), (0.15, 1), (0.5, 0.7), (1, 0)], n)

def wieee(L, pts):
    """'Wieee!': de geest juicht van de snelheid; lange FM-glijder omhoog met snel spookvibrato."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.035 * np.sin(2 * np.pi * 9 * t) * np.minimum(1, t / 0.1))
    ph = phase(f)
    x = helder(ph, f, 0.9) + 0.2 * np.sin(ph * 1.5)
    return norm(lowpass(x, 4500)) * env([(0, 0), (0.1, 1), (0.7, 0.9), (1, 0)], n)

def rammel(L, dichtheid, lo=1200, hi=4500):
    """Loszittende planken en bouten die rammelen (dichter naarmate het harder gaat)."""
    out = leeg(L)
    for t0 in sorted(rng.uniform(0, L - 0.02, int(L * dichtheid))):
        place(out, (0.3 + 0.7 * t0 / L) * rng.uniform(0.3, 1) * burst(0.015, lo, hi, 0.004), t0)
    return norm(out)

def spookgloed(L, f=220):
    """Ghost: het groene spookgas dat de kar aandrijft; zachte zwevende ringmodulatie."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.sin(2 * np.pi * (f * 1.47 + 6 * np.sin(2 * np.pi * 0.8 * t)) * t)
    return norm(x) * env([(0, 0), (0.3, 1), (0.8, 1), (1, 0)], n)

def wagogogon():
    # roestige wagon die véél te snel gaat: tadam-tadam over de railnaden, steeds sneller; wielen piepen, alles rammelt;
    # de geest giechelt kinderlijk "hi-hi-hi-hi" en juicht dan "wieee!" omhoog (de kar gaat nog harder)
    L = 1.85
    out = leeg(L)
    for k, t0 in enumerate(tijden(1.6, 5, 26)):        # versnelt van 5 naar 26 slagen per seconde
        place(out, (0.45 + 0.3 * t0 / 1.6) * ijzer(rng.uniform(420, 470) * (1 + 0.25 * t0 / 1.6), 0.1), t0)
    place(out, 0.35 * piepwiel(1.4, [(0, 900), (0.5, 1200), (1, 1700)]), 0.15)
    gi = leeg(L)
    for k in range(6):                                  # "hi-hi-hi-hi-hi-hi": hoog, huppelend, steeds iets hoger
        place(gi, (0.75 + 0.05 * k) * giechel(0.075, 1050 + 45 * k + (40 if k % 2 else 0), 0.8), 0.32 + 0.085 * k + rng.uniform(-0.012, 0.012))
    place(gi, 1.0 * wieee(0.62, [(0, 1000), (0.6, 1900), (0.85, 2200), (1, 2050)]), 0.88)
    laag = leeg(L); place(laag, rammel(1.6, 45), 0.1); place(laag, spookgloed(1.7), 0.05)
    return eind(0.75 * norm(out) + 0.85 * norm(gi) + 0.22 * norm(laag), echo_d=0.07, g=0.24)

def stoomstoot(L, helder=1.0):
    """Eén 'tsjoef' van de stoomlocomotief: harde ruisstoot (stoom) met een lage plof eronder."""
    n = int(L * SR); t = np.arange(n) / SR
    s = reso_stabiel(rng.normal(0, 1, n), curve([(0, 1800 * helder), (1, 900 * helder)], n), q=0.9)
    s = norm(s) * np.exp(-t / (L / 3)) * np.minimum(1, t / 0.003)
    plof = np.sin(2 * np.pi * np.cumsum(70 * (1 + 2 * np.exp(-t / 0.01))) / SR) * np.exp(-t / 0.04)
    return norm(s + 0.6 * plof)

def helfluit(L, pts):
    """Stoomfluit uit de hel: valse akkoord (grondtoon, kleine terts, tritonus, kwint te laag) die blijft gillen en
    halverwege wegzakt alsof de ketel het begeeft; ruwe lucht erdoor."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.012 * np.sin(2 * np.pi * 7 * t) + 0.02 * norm(lowpass(rng.normal(0, 1, n), 15)))
    x = sum(a * bl_sq(phase(f * r), f * r, kmax=9) for r, a in ((1, 1), (1.19, 0.8), (1.41, 0.7), (1.47, 0.6)))
    x = x * (0.8 + 0.2 * norm(lowpass(rng.normal(0, 1, n), 300)))
    x = reso_stabiel(x, f * 2.2, q=1.8) + 0.5 * x
    return norm(lowpass(np.tanh(2.2 * norm(x)), 4800)) * env([(0, 0), (0.05, 1), (0.75, 0.9), (1, 0)], n)

def remgil(L, pts):
    """Remmen die het niet houden: snerpend metaal op metaal, schurende ruisband die schokt."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = curve(pts, n)
    x = norm(reso_stabiel(rng.normal(0, 1, n), fr, q=12.0)) + 0.4 * np.sin(phase(fr))
    x = x * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 23 * t)))
    return norm(lowpass(x, 4500)) * env([(0, 0), (0.1, 1), (0.85, 0.8), (1, 0)], n)

def ghoul(L, pts, rasp=31, open_=(500, 1100)):
    """Ghoul: lage, raspende kreun (bandbegrensde zaag + suboctaaf), ringgemoduleerd en vervormd; geen stem."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.02 * np.sin(2 * np.pi * 5 * t))
    x = bl_saw(phase(f), f) + 0.7 * np.sin(phase(f * 0.5))
    x = x * (0.55 + 0.45 * np.sin(2 * np.pi * rasp * t))                      # raspen
    x = x * (0.7 + 0.3 * np.sin(2 * np.pi * f * 1.33 * t / 4))                # holle ringmodulatie
    x = reso_stabiel(x, curve([(0, open_[0]), (0.4, open_[1]), (1, open_[0] * 0.8)], n), q=2.2) + 0.6 * lowpass(x, 500)
    return norm(lowpass(np.tanh(2.5 * norm(x)), 4000)) * env([(0, 0), (0.2, 1), (0.7, 0.9), (1, 0)], n)

def ghoulgil(L, pts):
    """Ghoul die gilt: hoge raspende ringgemoduleerde jank die omlaag valt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = bl_saw(phase(f), f) * np.sin(2 * np.pi * 173 * t) + 0.3 * rng.normal(0, 1, n) * (0.5 + 0.5 * np.sin(2 * np.pi * 40 * t))
    x = reso_stabiel(x, f * 1.8, q=3.0)
    return norm(lowpass(np.tanh(2 * norm(x)), 4200)) * env([(0, 0), (0.08, 1), (0.6, 0.7), (1, 0)], n)

def crash(L=0.7):
    """Het gaat fout: metalen klap (veel ijzertonen tegelijk) + diepe dreun + losvliegend schroot."""
    out = leeg(L)
    for fr in (180, 233, 311, 397, 520):
        place(out, 0.5 * ijzer(fr, 0.6, roest=0.8), rng.uniform(0, 0.02))
    place(out, 1.2 * stoot(42, 0.5), 0.0)
    place(out, 0.6 * burst(0.25, 500, 5000, 0.06), 0.0)
    place(out, 0.4 * rammel(0.6, 40), 0.08)
    return norm(out)

def hexpress():
    # razende spookstoomtrein die veel te hard gaat: stoomstoten jagen op (5 -> 18 per seconde), wielen dreunen,
    # een valse helse stoomfluit gilt en zakt weg, de remmen snerpen zonder te houden, ghouls kreunen en gillen mee,
    # klap (het gaat fout) en de ghouls kreunen na
    L = 2.75
    out = leeg(L)
    for t0 in tijden(1.9, 5, 18):
        place(out, (0.4 + 0.35 * t0 / 1.9) * stoomstoot(0.11, 1 + 0.3 * t0 / 1.9), t0)
        place(out, 0.25 * ijzer(150, 0.09, roest=0.6), t0 + 0.03)
    place(out, 0.95 * helfluit(1.25, [(0, 620), (0.25, 680), (0.6, 600), (1, 410)]), 0.25)
    place(out, 0.3 * remgil(0.8, [(0, 2300), (0.5, 2700), (1, 2100)]), 1.25)
    gh = leeg(L)
    place(gh, 0.8 * ghoul(1.1, [(0, 85), (0.4, 120), (1, 70)]), 0.05)
    place(gh, 0.7 * ghoulgil(0.5, [(0, 900), (0.3, 1100), (1, 500)]), 1.0)
    place(gh, 0.9 * ghoul(0.95, [(0, 140), (0.3, 105), (1, 55)], rasp=24, open_=(400, 900)), 1.75)
    place(out, 0.9 * crash(), 1.95)
    laag = leeg(L); place(laag, rammel(1.9, 35, 700, 3500), 0.0); place(laag, spookgloed(2.5, 110), 0.1)
    return eind(norm(out) + 0.95 * norm(gh) + 0.12 * norm(laag), echo_d=0.1, g=0.3)

# ---------- Pitahaya-draak: Pitaling -> Pitaleap -> Pitarex (Grass/Dragon) ----------
def grom(L, pts, rate=34, helder=1200, drive=1.8):
    """Draken-grom: rollende bandbegrensde zaag (AM = de rrr), resonantie gaat open; klein en rond of groot en ruw."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.015 * norm(lowpass(rng.normal(0, 1, n), 30)))
    x = bl_saw(phase(f), f) + 0.5 * bl_sq(phase(f * 0.5), f * 0.5, kmax=15)
    x = x * (0.45 + 0.55 * np.abs(np.sin(np.pi * rate * t)))
    x = reso_stabiel(x, curve([(0, helder * 0.6), (1, helder)], n), q=2.5) + 0.5 * lowpass(x, helder * 0.7)
    return norm(lowpass(np.tanh(drive * norm(x)), 4500)) * env([(0, 0), (0.15, 1), (0.85, 0.9), (1, 0)], n)

def snauw(L, pts, wah=(1400, 2400), q=3.5):
    """Brutale 'IP!'/'IIAH!': korte felle zaag die omhoog springt, filter gaat open; niet als fluit."""
    n = int(L * SR)
    f = curve(pts, n)
    x = bl_saw(phase(f), f) + 0.4 * bl_saw(phase(f * 1.007), f * 1.007)
    x = reso_stabiel(x, curve([(0, wah[0]), (0.4, wah[1]), (1, wah[0])], n), q=q) + 0.4 * x
    return norm(lowpass(np.tanh(1.6 * norm(x)), 4500)) * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], n)

def hagedissis(L, band=(2200, 3200), luid=1.0):
    """Teju/komodo: blazend gesis met een raspje (hagedissen sissen hard als ze dreigen)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, band[0]), (1, band[1])], n), q=1.2) + 0.4 * hp(rng.normal(0, 1, n), 3500)
    x = x * (0.8 + 0.2 * np.sin(2 * np.pi * 27 * t))
    return luid * norm(lowpass(x, 5000)) * env([(0, 0), (0.25, 1), (0.8, 0.7), (1, 0)], n)

def kaakklap(L=0.08):
    """Kaken die dichtklappen: harde houtachtige klak."""
    n = int(L * SR); t = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * 900 * t) * np.exp(-t / 0.012) + 0.7 * burst(L, 1500, 5000, 0.006))

def ritsel(L, dichtheid=35):
    """Grass: korte droge ritselstootjes (cactusrank, bladeren)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * burst(0.03, 2500, 6000, 0.008), rng.uniform(0, L - 0.035))
    return norm(out)

def pitaling():
    # kleine brutale draak (Gible/Axew-maat): kort rollend "grrr" en dan een ondeugend "IP!" omhoog
    out = leeg(0.75)
    place(out, 0.7 * grom(0.26, [(0, 230), (1, 260)], rate=38, helder=1300, drive=1.4), 0.0)
    place(out, 1.0 * snauw(0.22, [(0, 520), (0.35, 900), (1, 820)]), 0.24)
    laag = leeg(0.75); place(laag, ritsel(0.5, 20), 0.05)
    return eind(norm(out) + 0.08 * norm(laag), echo_d=0.06, g=0.2)

def pitaleap():
    # teju, gemener: eerst een blazende sis, dan hetzelfde grom-motief maar lager en langer, de snauw omhoog
    # met de bek wijd open, en de kaken klappen dicht
    out = leeg(1.3)
    place(out, 0.55 * hagedissis(0.3, (2000, 2800)), 0.0)
    place(out, 0.9 * grom(0.42, [(0, 160), (0.6, 185), (1, 200)], rate=30, helder=1100, drive=2.0), 0.26)
    place(out, 1.0 * snauw(0.34, [(0, 360), (0.3, 640), (1, 520)], wah=(1100, 2100)), 0.64)
    place(out, 0.8 * kaakklap(), 1.0)
    laag = leeg(1.3); place(laag, ritsel(1.1, 25), 0.1)
    return eind(norm(out) + 0.1 * norm(laag), echo_d=0.07, g=0.22)

def pitarex():
    # komodo-eindvorm: zware, diepe sis; lange lage grom die aanzwelt (motief van Pitaling, groot) en openbreekt
    # in een brede drakenbrul die omlaag zakt; de staartknots dreunt op de grond
    out = leeg(2.25)
    place(out, 0.6 * hagedissis(0.45, (1500, 2300)), 0.0)
    place(out, 0.9 * grom(0.6, [(0, 85), (0.7, 105), (1, 120)], rate=26, helder=900, drive=2.6), 0.35)
    place(out, 1.0 * snauw(0.85, [(0, 150), (0.2, 270), (0.55, 240), (1, 150)], wah=(700, 1500), q=2.5), 0.9)
    place(out, 0.9 * grom(0.85, [(0, 150), (1, 110)], rate=24, helder=1000, drive=2.6), 0.92)
    place(out, 1.0 * stoot(45, 0.4), 1.85)
    laag = leeg(2.25); place(laag, ritsel(2.0, 30), 0.1)
    return eind(norm(out) + 0.1 * norm(laag), echo_d=0.1, g=0.26)

# ---------- Vuurwerk-lijn: Axolaunch -> Pyrowyrm (Fire/Fairy) ----------
def lont(L):
    """Brandende lont: knetterend gesis."""
    n = int(L * SR)
    s = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 3000), (1, 3400)], n), q=1.5)) * 0.5
    return norm(s + knetter(L, 90, 2000, 5000)) * env([(0, 0), (0.1, 1), (1, 0.8)], n)

def vuurpijl(L, pts, wieb=0.0):
    """Fluitende vuurpijl: smalle ruisresonantie + sinus die omhoog gilt (het 'fwieee' van een pijl)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + wieb * np.sin(2 * np.pi * 6 * t))
    x = norm(reso_stabiel(rng.normal(0, 1, n), np.minimum(f, 4500), q=14.0)) + 0.6 * np.sin(phase(f))
    return norm(lowpass(x, 5000)) * env([(0, 0), (0.08, 1), (0.85, 0.9), (1, 0)], n)

def piepje(L, pts):
    """Schattig axolotl-piepje: kleine, ronde FM-toon die omhoog krult."""
    n = int(L * SR)
    f = curve(pts, n); ph = phase(f)
    x = np.sin(ph + 0.6 * np.sin(ph))
    return norm(x) * env([(0, 0), (0.15, 1), (0.6, 0.8), (1, 0)], n)

def knal(L=0.4, groot=1.0):
    """Vuurwerkknal: plof + ruisklap; groot = ook een diepe dreun."""
    n = int(L * SR); t = np.arange(n) / SR
    x = burst(L, 300, 5500, 0.03 * groot) + 0.8 * groot * np.sin(2 * np.pi * np.cumsum(55 * (1 + 3 * np.exp(-t / 0.01))) / SR) * np.exp(-t / (0.08 * groot))
    return norm(x)

def sterregen(L, dichtheid, lo, hi):
    """Fairy: glinsterende belletjes die omlaag regenen (toonhoogte daalt over de tijd)."""
    out = leeg(L + 0.35)
    for i in range(int(L * dichtheid)):
        t0 = rng.uniform(0, L)
        fr = hi - (hi - lo) * t0 / L + rng.uniform(-120, 120)
        place(out, rng.uniform(0.4, 1) * bel(fr, 0.3), t0)
    return norm(out[:int(L * SR)]) * env([(0, 1), (0.8, 0.8), (1, 0)], int(L * SR))

def axolaunch():
    # klein en schattig: lont knettert, een klein vuurpijltje fluit omhoog, "pop!" en een paar sterretjes,
    # en dan een piepje van het axolotlje zelf
    out = leeg(1.0)
    place(out, 0.4 * lont(0.25), 0.0)
    place(out, 0.8 * vuurpijl(0.3, [(0, 900), (1, 2100)]), 0.18)
    place(out, 0.45 * knal(0.15, 0.3), 0.48)
    place(out, 0.9 * piepje(0.18, [(0, 1100), (0.5, 1450), (1, 1350)]), 0.62)
    laag = leeg(1.0); place(laag, sterregen(0.4, 25, 1600, 2300), 0.5); place(laag, 0.5 * knetter(0.9, 25, 1500, 4000), 0.0)
    return eind(norm(out) + 0.22 * norm(laag), echo_d=0.06, g=0.2)

def pyrowyrm():
    # vuurwerkslang: zelfde motief groot: lange lont, een gillende pijl die kronkelend omhoog schiet (slangenwiebel),
    # BOEM, knetterende kroon, glitter die omlaag regent; de slang sist en piept na
    out = leeg(2.6)
    place(out, 0.4 * lont(0.4), 0.0)
    place(out, 1.0 * vuurpijl(0.8, [(0, 700), (0.7, 2600), (1, 3200)], wieb=0.05), 0.3)
    place(out, 1.0 * knal(0.8, 1.0), 1.1)
    place(out, 0.35 * hagedissis(0.4, (3000, 2400)), 1.85)
    place(out, 0.7 * piepje(0.35, [(0, 1300), (0.4, 1700), (1, 1100)]), 2.15)
    laag = leeg(2.6); place(laag, knetter(1.2, 140, 1500, 5000), 1.15); place(laag, sterregen(1.2, 45, 900, 2300), 1.2)
    return eind(norm(out) + 0.35 * norm(laag), echo_d=0.11, g=0.28)

# ---------- Mate-lijn: Sipmate -> Rowmate (Grass/Water) ----------
def kalebas(fr=380, L=0.12):
    """Tik op de holle mate-kalebas: houtachtige, holle klop (lage resonantie, korte rammel van droge yerba)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * fr * t) * np.exp(-t / 0.03) + 0.4 * np.sin(2 * np.pi * fr * 2.3 * t) * np.exp(-t / 0.012)
    return norm(x + 0.2 * burst(L, 2000, 5000, 0.01)) * np.minimum(1, t / 0.001)

def slurp(L, pts, gorgel=1.0):
    """Leeg slurpen door de bombilla: lucht en water door een smal rietje (ruis door bewegende resonantie) die gorgelt."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = curve(pts, n)
    x = norm(reso_stabiel(rng.normal(0, 1, n), fr, q=6.0))
    x = x * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * (18 + 10 * norm(lowpass(rng.normal(0, 1, n), 8))) * t)) ** 2)
    g = bubbels(L, dichtheid=30 * gorgel, lo=300, hi=900)
    return norm(lowpass(x + 0.5 * g, 5000)) * env([(0, 0), (0.15, 1), (0.85, 0.9), (1, 0)], n)

def plons(L=0.3, groot=1.0):
    """Peddel in het water: zwiep + plons (ruisstoot die dichtgaat) + een paar bellen."""
    n = int(L * SR); t = np.arange(n) / SR
    zw = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 800), (0.3, 2500), (1, 1200)], n), q=1.5)) * np.exp(-t / (0.035 * groot))
    return norm(zw + 0.3 * bubbels(L, 15, 250, 700))

def sipmate():
    # verlegen kalebasje: twee zachte tikjes op de kalebas, een slurp door de bombilla omhoog, en een klein "bloep"
    out = leeg(0.85)
    place(out, 0.7 * kalebas(400), 0.0)
    place(out, 0.6 * kalebas(440), 0.12)
    place(out, 1.0 * slurp(0.36, [(0, 700), (0.7, 1500), (1, 1700)], 0.8), 0.26)
    place(out, 0.6 * bubbels(0.12, 12, 500, 700), 0.66)
    laag = leeg(0.85); place(laag, ritsel(0.6, 15), 0.1)
    return eind(norm(out) + 0.08 * norm(laag), echo_d=0.06, g=0.2)

def rowmate():
    # zelfde motief op het water: twee peddelslagen (plons-plons) in plaats van de tikjes, holle tik op de kano,
    # dan een lange, vastberaden slurp die omlaag gorgelt; warm water klotst achterin over de rand
    out = leeg(1.6)
    place(out, 0.8 * plons(0.3), 0.0)
    place(out, 0.9 * plons(0.3), 0.26)
    place(out, 0.6 * kalebas(260, 0.15), 0.55)
    place(out, 1.0 * slurp(0.75, [(0, 1500), (0.3, 1700), (1, 650)], 1.4), 0.62)
    laag = leeg(1.6); place(laag, bubbels(1.4, 12, 200, 500), 0.1); place(laag, 0.5 * ritsel(1.2, 15), 0.2)
    return eind(norm(out) + 0.12 * norm(laag), echo_d=0.08, g=0.24)

SOORTEN = [('wagogogon', wagogogon), ('hexpress', hexpress), ('pitaling', pitaling), ('pitaleap', pitaleap),
           ('pitarex', pitarex), ('axolaunch', axolaunch), ('pyrowyrm', pyrowyrm), ('sipmate', sipmate), ('rowmate', rowmate)]

# ======================= ronde 2 =======================
# Jordi over r1: "wagogogon hoor ik geen roest, geen snelheid, geen blije juichende ghost, verschrikkelijk, hexpress is al
# wat beter, maar ik hoor geen roest, geen snelheid, het moet gevaarlijk snel klinken. De pitahaya lijn mag wat meer
# dragon en wat meer plant/fruit achtig klinken. Axolaunch mag wat meer sizzling vuurwerk klinken en pyrowyrm is veel te
# lief en te zwak. Mag veel meer een gillende keukenmeid met harde explosie, zonder hoge cry erna. Sipmate prima,
# Rowmate goede basis, maar die moet echt klinken alsof die door zware stromen water roeit"

def knars(L, rate_pts, reso=(650, 1500, 2700), luid=1.0):
    """Roest: knarsend scharnier/as = stick-slip-klikjestrein (onregelmatig) door drie metalen resonanties."""
    n = int(L * SR)
    rate = curve(rate_pts, n) * (1 + 0.35 * norm(lowpass(rng.normal(0, 1, n), 18)))
    ph = np.cumsum(rate) / SR
    klik = (np.diff(np.floor(ph), prepend=0) > 0) * rng.uniform(0.4, 1.0, n)
    klik = np.convolve(klik, np.exp(-np.arange(30) / 4.0))[:n]
    x = sum(a * reso_stabiel(klik, np.full(n, f), q=q) for f, a, q in zip(reso, (1, 0.7, 0.5), (9, 12, 14)))
    return luid * norm(lowpass(np.tanh(2 * norm(x)), 4800)) * env([(0, 0), (0.05, 1), (0.9, 0.9), (1, 0)], n)

def schraap(L, pts, q=5.0):
    """Roest: ijzer dat over ijzer schraapt (ruis door een bewegende smalle band, schokkerig)."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve(pts, n), q=q))
    x = x * (0.35 + 0.65 * (norm(lowpass(rng.normal(0, 1, n), 45)) > -0.2))
    return norm(lowpass(x, 4800)) * env([(0, 0), (0.1, 1), (0.85, 0.9), (1, 0)], n)

def roestklonk(fr=300, L=0.07):
    """Doffe, roestige klonk (geen heldere bel): kort gedempt ijzer + schurend ruisje."""
    n = int(L * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * fr * m * t) for m, a in ((1, 1), (1.73, 0.6), (2.9, 0.4))) * np.exp(-t / 0.012)
    return norm(x + 0.9 * burst(L, 600, 3500, 0.01)) * np.minimum(1, t / 0.0008)

def gier(L, pts, f_pts_mul=None):
    """Snelheid: gierende as/wielen; zaagtoon die meestijgt (overtoeren), metalig gefilterd."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 13 * t))
    x = bl_saw(phase(f), f) + 0.5 * bl_saw(phase(f * 2.01), f * 2.01)
    x = reso_stabiel(x, f * 3, q=3) + 0.3 * x
    return norm(lowpass(np.tanh(1.5 * norm(x)), 4800)) * env([(0, 0), (0.2, 1), (0.9, 1), (1, 0)], n)

def wind(L, pts, amp_pts):
    """Snelheid: rijwind / voorbijrazen: ruisband die meeschuift (doppler: omhoog bij nadering, omlaag erna)."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve(pts, n), q=1.3)) + 0.3 * norm(lowpass(rng.normal(0, 1, n), 500))
    return norm(x) * env(amp_pts, n)

def joel(L, pts, duty=0.18, vib=0.04):
    """Blije geest: cartoon-pulsgolf (nasaal, Gen 3-achtig) met groot vibrato en dubbele, iets ontstemde laag."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + vib * np.sin(2 * np.pi * 8 * t) * np.minimum(1, t / 0.08))
    x = sum(np.where((phase(f * d) / (2 * np.pi)) % 1 < duty, 1.0, -1.0) for d in (1, 1.008))
    x = lowpass(x, min(4500, 6000)) + 0.4 * np.sin(phase(f * 0.5))
    return norm(x) * env([(0, 0), (0.05, 1), (0.8, 0.9), (1, 0)], n)

def wagogogon2():
    # roest + snelheid + blije geest: de kar komt aangeraasd (wind en gierende as stijgen), roestige wielen knarsen
    # en klonken razendsnel (28 -> 40 per seconde), ijzer schraapt; de geest lacht "hi-hi-hi" en juicht "jiee-HAAA!"
    # vol en vooraan; aan het eind raast hij voorbij (alles zakt in toon)
    L = 2.1
    m = leeg(L)
    for t0 in tijden(1.9, 28, 40):
        place(m, rng.uniform(0.5, 1) * roestklonk(rng.uniform(260, 340) * (1.15 if t0 < 1.5 else 0.85)), t0)
    place(m, 0.9 * knars(1.9, [(0, 70), (0.8, 110), (1, 60)]), 0.0)
    place(m, 0.6 * schraap(1.9, [(0, 1600), (0.78, 2300), (0.82, 1500), (1, 1300)]), 0.05)
    place(m, 0.55 * gier(1.9, [(0, 300), (0.78, 520), (0.83, 380), (1, 350)]), 0.0)
    place(m, 0.7 * wind(2.0, [(0, 700), (0.75, 2200), (0.82, 900), (1, 700)], [(0, 0.2), (0.75, 1), (0.85, 0.7), (1, 0)]), 0.0)
    g = leeg(L)
    for k in range(5):                                   # "hi-hi-hi-hi-hi": kort, hoog, huppelend
        f0 = 900 + 70 * k
        place(g, 0.8 * joel(0.07, [(0, f0), (0.3, f0 * 1.3), (1, f0 * 1.1)], vib=0.0), 0.18 + 0.075 * k)
    place(g, 1.0 * joel(0.22, [(0, 700), (1, 1100)], vib=0.03), 0.62)          # "jiee"
    place(g, 1.0 * joel(0.75, [(0, 900), (0.15, 1500), (0.7, 1650), (1, 1250)], vib=0.05), 0.84)   # "HAAA!"
    return eind(0.7 * norm(m) + 1.0 * norm(g), echo_d=0.07, g=0.2)

def hexpress2():
    # gevaarlijk snel: alles versnelt door (stoomstoten 8 -> 30 per seconde, gierende as stijgt naar overtoeren),
    # roestige wielen knarsen en schrapen, rijwind raast aan; de helse fluit gilt, remmen houden niet, ghouls
    # kreunen en gillen; klap (het gaat fout), de laatste ghoul kreunt weg
    L = 2.8
    out = leeg(L)
    for t0 in tijden(1.9, 8, 30):
        place(out, (0.45 + 0.4 * t0 / 1.9) * stoomstoot(0.08, 1 + 0.4 * t0 / 1.9), t0)
        place(out, 0.35 * roestklonk(rng.uniform(160, 210)), t0 + 0.02)
    place(out, 0.7 * knars(1.9, [(0, 50), (1, 120)], reso=(450, 1100, 2300)), 0.0)
    place(out, 0.5 * schraap(1.9, [(0, 1200), (1, 2600)], q=4), 0.0)
    place(out, 0.6 * gier(1.95, [(0, 140), (0.7, 330), (1, 520)]), 0.0)
    place(out, 0.6 * wind(1.95, [(0, 500), (1, 2400)], [(0, 0.2), (0.9, 1), (1, 0.6)]), 0.0)
    place(out, 0.85 * helfluit(1.2, [(0, 620), (0.3, 700), (0.6, 640), (1, 420)]), 0.3)
    place(out, 0.4 * remgil(0.6, [(0, 2300), (0.5, 2800), (1, 2200)]), 1.35)
    gh = leeg(L)
    place(gh, 0.8 * ghoul(1.0, [(0, 85), (0.4, 120), (1, 75)]), 0.05)
    place(gh, 0.8 * ghoulgil(0.5, [(0, 900), (0.3, 1150), (1, 500)]), 1.05)
    place(gh, 0.9 * ghoul(0.85, [(0, 140), (0.3, 105), (1, 55)], rasp=24, open_=(400, 900)), 1.95)
    place(out, 1.0 * crash(), 1.95)
    return eind(norm(out) + 0.9 * norm(gh), echo_d=0.1, g=0.28)

# --- Pitahaya-lijn r2: meer draak (ruwe, raspende reptielenbrul met suboctaaf) en meer plant/fruit
#     (sappige knijp/squish, knapperige pitjes, krakende cactusrank, ritselend blad) ---
def drakengrom(L, pts, rate=30, helder=1100, drive=3.0, rasp=0.5):
    """Draak: grom met suboctaaf, harde vervorming en reptielenrasp (ruis die meeklopt)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.02 * norm(lowpass(rng.normal(0, 1, n), 30)))
    am = 0.4 + 0.6 * np.abs(np.sin(np.pi * rate * t))
    x = (bl_saw(phase(f), f) + 0.8 * bl_sq(phase(f * 0.5), f * 0.5, kmax=21)) * am
    x = x + rasp * lowpass(rng.normal(0, 1, n), 2500) * am
    x = reso_stabiel(x, curve([(0, helder * 0.6), (0.5, helder), (1, helder * 0.7)], n), q=2.2) + 0.7 * lowpass(x, 700)
    return norm(lowpass(np.tanh(drive * norm(x)), 4500)) * env([(0, 0), (0.12, 1), (0.85, 0.9), (1, 0)], n)

def drakensnauw(L, pts, wah=(900, 2000), drive=2.5):
    """Draak: felle brul/snauw omhoog, twee ontstemde zagen + suboctaaf + rasp."""
    n = int(L * SR)
    f = curve(pts, n)
    x = bl_saw(phase(f), f) + 0.6 * bl_saw(phase(f * 1.012), f * 1.012) + 0.6 * bl_sq(phase(f * 0.5), f * 0.5, kmax=21)
    x = x * (0.8 + 0.2 * np.sin(2 * np.pi * 35 * np.arange(n) / SR)) + 0.3 * lowpass(rng.normal(0, 1, n), 3000)
    x = reso_stabiel(x, curve([(0, wah[0]), (0.35, wah[1]), (1, wah[0])], n), q=2.5) + 0.4 * x
    return norm(lowpass(np.tanh(drive * norm(x)), 4500)) * env([(0, 0), (0.06, 1), (0.6, 0.85), (1, 0)], n)

def squish(L=0.18, f0=500, f1=1500):
    """Fruit: sappige knijp, natte ruis door een snel stijgende resonantie + een paar sapbelletjes."""
    n = int(L * SR)
    x = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, f0), (0.6, f1), (1, f1 * 0.8)], n), q=5))
    x = x * env([(0, 0), (0.1, 1), (0.6, 0.6), (1, 0)], n)
    return norm(x + 0.35 * bubbels(L, 30, 500, 1100))

def pitjes(L, dichtheid=120):
    """Fruit: knapperige pitjes van de pitahaya (fijne korte tikjes)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * burst(0.006, 2500, 5500, 0.0012), rng.uniform(0, L - 0.008))
    return norm(out) * env([(0, 1), (1, 0.2)], len(out))

def rank(L, pts):
    """Plant: krakende, buigende cactusrank (houtachtige knarsklikjes, laag)."""
    return knars(L, pts, reso=(380, 900, 1900))

def pitaling2():
    # sappig "squish" (de vrucht), dan een kleine maar echte draak: raspend "grrah" en een brutale snauw omhoog,
    # pitjes knisperen na
    out = leeg(0.85)
    place(out, 0.6 * squish(0.15, 600, 1600), 0.0)
    place(out, 0.75 * drakengrom(0.24, [(0, 190), (1, 220)], rate=36, helder=1200, drive=2.2, rasp=0.35), 0.1)
    place(out, 1.0 * drakensnauw(0.26, [(0, 420), (0.35, 760), (1, 640)], wah=(1100, 2200), drive=2.0), 0.32)
    laag = leeg(0.85); place(laag, pitjes(0.35, 90), 0.5); place(laag, 0.6 * ritsel(0.6, 25), 0.1)
    return eind(norm(out) + 0.3 * norm(laag), echo_d=0.06, g=0.2)

def pitaleap2():
    # teju: sis, krakende cactusrank, lage raspende drakengrom, snauw met de bek open, kaken klappen dicht in de
    # vrucht (sappige knak + pitjes)
    out = leeg(1.4)
    place(out, 0.45 * hagedissis(0.28, (2000, 2800)), 0.0)
    place(out, 0.5 * rank(0.35, [(0, 40), (1, 70)]), 0.15)
    place(out, 0.9 * drakengrom(0.42, [(0, 135), (0.6, 160), (1, 175)], rate=30, helder=1000, drive=3.0), 0.28)
    place(out, 1.0 * drakensnauw(0.36, [(0, 280), (0.3, 520), (1, 420)], wah=(900, 1900)), 0.66)
    place(out, 0.8 * kaakklap(), 1.02)
    place(out, 0.6 * squish(0.16, 400, 1200), 1.04)
    laag = leeg(1.4); place(laag, pitjes(0.3, 100), 1.05); place(laag, 0.6 * ritsel(1.2, 30), 0.1)
    return eind(norm(out) + 0.2 * norm(laag), echo_d=0.07, g=0.22)

def pitarex2():
    # komodo-draak: zware sis, krakende ranken, lange diepe drakengrom die openbreekt in een enorme raspende brul
    # omlaag; staartknots dreunt neer en spat sappig open (squish + pitjes), blad ritselt
    out = leeg(2.4)
    place(out, 0.4 * hagedissis(0.45, (1500, 2300)), 0.0)
    place(out, 0.55 * rank(0.6, [(0, 30), (1, 55)]), 0.2)
    place(out, 0.95 * drakengrom(0.62, [(0, 70), (0.7, 88), (1, 100)], rate=24, helder=850, drive=3.5, rasp=0.35), 0.35)
    place(out, 1.0 * drakensnauw(0.9, [(0, 125), (0.2, 230), (0.55, 205), (1, 120)], wah=(600, 1400), drive=3.2), 0.92)
    place(out, 1.1 * stoot(42, 0.45), 1.9)
    place(out, 0.7 * squish(0.25, 300, 900), 1.92)
    laag = leeg(2.4); place(laag, pitjes(0.4, 110), 1.95); place(laag, 0.6 * ritsel(2.2, 30), 0.1)
    return eind(norm(out) + 0.18 * norm(laag), echo_d=0.1, g=0.26)

# --- Vuurwerk r2 ---
def sputter(L, dichtheid=500, luid_pts=((0, 0), (0.1, 1), (0.9, 1), (1, 0))):
    """Sterretje/lont: dicht sissend, sprankelend gesputter (heel veel korte vonkjes + fijn gesis dat fladdert)."""
    n = int(L * SR); t = np.arange(n) / SR
    out = norm(knetter(L, dichtheid, 1800, 5500))
    sis = norm(hp(lowpass(rng.normal(0, 1, n), 5500), 2500)) * (0.5 + 0.5 * norm(lowpass(rng.normal(0, 1, n), 30)) ** 2)
    return norm(out + 0.6 * sis) * env(list(luid_pts), n)

def axolaunch2():
    # meer sissend vuurwerk: het axolotlje sputtert als een sterretje, een klein pijltje fluit door het gesis omhoog,
    # pop met een knetterkroontje, het blijft nasputteren; klein piepje van het diertje
    out = leeg(1.15)
    place(out, 1.0 * sputter(1.1, 450), 0.0)
    place(out, 0.75 * vuurpijl(0.3, [(0, 900), (1, 2100)]), 0.2)
    place(out, 0.5 * knal(0.15, 0.3), 0.5)
    place(out, 0.6 * knetter(0.3, 120, 1500, 4500), 0.52)
    place(out, 0.55 * piepje(0.16, [(0, 1100), (0.5, 1450), (1, 1350)]), 0.82)
    return eind(out, echo_d=0.06, g=0.2)

def keukenmeid(L, pts):
    """Gillende keukenmeid: snoeihard, schel gillende fluit die tolt (snelle onregelmatige wiebel), ruw en vervormd."""
    n = int(L * SR); t = np.arange(n) / SR
    tol = 0.06 * np.sin(2 * np.pi * 11 * t) + 0.03 * norm(lowpass(rng.normal(0, 1, n), 20))
    f = curve(pts, n) * (1 + tol)
    x = norm(reso_stabiel(rng.normal(0, 1, n), np.minimum(f, 4500), q=18.0)) + 0.8 * np.sin(phase(f)) + 0.3 * np.sin(phase(f * 1.5)) * (f * 1.5 < 6000)
    return norm(lowpass(np.tanh(3.0 * norm(x)), 5200)) * env([(0, 0), (0.04, 1), (0.95, 1), (1, 0)], n)

def explosie(L=1.0):
    """Harde explosie: zware dreun, brede klap, vervormd, met een rommelende nagalm (geen hoge toon erna)."""
    n = int(L * SR); t = np.arange(n) / SR
    boem = np.sin(2 * np.pi * np.cumsum(38 * (1 + 4 * np.exp(-t / 0.015))) / SR) * np.exp(-t / 0.25)
    klap = burst(L, 150, 5500, 0.05)
    romm = norm(lowpass(rng.normal(0, 1, n), 300)) * np.exp(-t / 0.35)
    return norm(np.tanh(2.5 * norm(1.2 * boem + klap + 0.8 * romm)))

def pyrowyrm2():
    # korte sissende lont, dan een gillende keukenmeid die tollend en steeds schriller gilt, en een snoeiharde
    # explosie met knetterend puin dat neerkomt; geen hoge cry erna
    out = leeg(2.6)
    place(out, 0.5 * sputter(0.3, 400), 0.0)
    place(out, 1.0 * keukenmeid(1.25, [(0, 1700), (0.15, 2300), (0.7, 2900), (1, 3400)]), 0.22)
    place(out, 1.3 * explosie(1.1), 1.47)
    laag = leeg(2.6); place(laag, knetter(0.9, 100, 1200, 4500), 1.55)
    return eind(norm(out) + 0.25 * norm(laag), echo_d=0.12, g=0.26)

# --- Rowmate r2: zware stroming ---
def stroming(L, luid=1.0):
    """Woeste rivier: laag bulderend ruiswater met golvende stroomstoten en schuim."""
    n = int(L * SR); t = np.arange(n) / SR
    laag = norm(lowpass(rng.normal(0, 1, n), 450))
    mid = norm(reso_stabiel(rng.normal(0, 1, n), 900 + 300 * np.sin(2 * np.pi * 0.7 * t), q=0.8))
    golf = 0.55 + 0.45 * norm(lowpass(rng.normal(0, 1, n), 3)) ** 2
    return luid * norm((laag + 0.5 * mid) * golf + 0.3 * bubbels(L, 25, 150, 450)) * env([(0, 0), (0.05, 1), (0.95, 1), (1, 0)], n)

def zware_slag(L=0.45):
    """Peddel die zich door zwaar water trekt: diepe plons, zuigende sleep (laag ruisglijder) en een kreun van het hout."""
    n = int(L * SR); t = np.arange(n) / SR
    plof = norm(burst(L, 150, 2500, 0.05)) + 0.6 * np.sin(2 * np.pi * np.cumsum(60 * (1 + 1.5 * np.exp(-t / 0.02))) / SR) * np.exp(-t / 0.08)
    sleep = norm(reso_stabiel(rng.normal(0, 1, n), curve([(0, 400), (0.5, 900), (1, 300)], n), q=2)) * env([(0, 0), (0.25, 1), (1, 0)], n)
    return norm(plof + 0.8 * sleep + 0.4 * bubbels(L, 20, 200, 500))

def golfklap(L=0.3):
    """Golf die tegen de kano slaat: holle dreun + spat."""
    n = int(L * SR); t = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.05) + burst(L, 600, 4500, 0.04))

def rowmate2():
    # r1 als basis, nu tegen een woeste stroming in: de rivier buldert de hele cry, twee zware peddelslagen met
    # sleep en krakend hout, een golf slaat tegen de kano, dan de lange slurp die omlaag gorgelt
    out = leeg(1.9)
    place(out, 0.9 * zware_slag(), 0.0)
    place(out, 0.45 * rank(0.3, [(0, 35), (1, 55)]), 0.12)
    place(out, 1.0 * zware_slag(), 0.38)
    place(out, 0.45 * rank(0.3, [(0, 35), (1, 55)]), 0.5)
    place(out, 0.7 * golfklap(), 0.75)
    place(out, 0.9 * slurp(0.75, [(0, 1500), (0.3, 1700), (1, 650)], 1.4), 0.88)
    laag = leeg(1.9); place(laag, stroming(1.9), 0.0)
    return eind(norm(out) + 0.55 * norm(laag), echo_d=0.08, g=0.22)

SOORTEN2 = [('wagogogon', wagogogon2), ('hexpress', hexpress2), ('pitaling', pitaling2), ('pitaleap', pitaleap2),
            ('pitarex', pitarex2), ('axolaunch', axolaunch2), ('pyrowyrm', pyrowyrm2), ('rowmate', rowmate2)]

# ======================= ronde 3 =======================
# Jordi over r2: "Pyrowyrm mag wat harder, rowmate iets minder hard. De pitahaya's zijn goed, axolaunch lijkt te vroeg
# afgekapt. Wagogogon lijkt nergens op, hoe maak je roestig drifting geluid? want dit is het niet. Hexpress is nu ook een
# bende met allerlei willekeurige dingen door elkaar heen"
# Driften op rails = het piepen/gillen van een wielflens die door een bocht glijdt (tram in een krappe bocht): een paar
# vaste tonen (trillingsmodi van het wiel) waartussen het geluid springt (stick-slip), fladderend van luidheid; roest =
# schurend grind eronder en onregelmatige hapering. Eén duidelijk verloop, weinig lagen tegelijk.

def drift(L, modi=(1900, 2850, 3700), schuif=1.0, roest=0.6, luid_pts=((0, 0), (0.06, 1), (0.85, 0.9), (1, 0))):
    """Roestig driften: wielflens-gil. Vaste modi die om de beurt aanslaan (sprongen), toon zakt mee met de glijbeweging
    (schuif), fladderende luidheid, roestgrind eronder."""
    n = int(L * SR); t = np.arange(n) / SR
    glij = curve([(0, 1.0), (0.5, 1 - 0.04 * schuif), (1, 1 - 0.09 * schuif)], n) * (1 + 0.006 * norm(lowpass(rng.normal(0, 1, n), 12)))
    x = np.zeros(n)
    for k, f in enumerate(modi):
        # elke modus springt aan en uit (stick-slip): blokvormige keuze, iets afgerond
        keuze = lowpass((norm(lowpass(rng.normal(0, 1, n), 5 + 2 * k)) > (0.1 * k - 0.1)).astype(float), 60)
        f_t = f * glij
        x += (1.0 - 0.25 * k) * keuze * (np.sin(phase(f_t)) + 0.15 * np.sin(phase(f_t * 1.5)) * (f_t * 1.5 < 6000))
    flad = 0.65 + 0.35 * np.abs(np.sin(2 * np.pi * (17 + 6 * np.sin(2 * np.pi * 1.3 * t)) * t))
    x = norm(x) * flad
    grind = norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 1300.0), q=2.0)) * (0.4 + 0.6 * (norm(lowpass(rng.normal(0, 1, n), 70)) > 0))
    x = x + roest * 0.45 * grind
    return norm(lowpass(np.tanh(1.6 * norm(x)), 5500)) * env(list(luid_pts), n)

def rolrommel(L, f=55):
    """Wagon die over het spoor dendert: lage rommel met snelle railtikjes erin."""
    n = int(L * SR); t = np.arange(n) / SR
    r = norm(lowpass(rng.normal(0, 1, n), 250)) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    return norm(r + 0.4 * np.sin(2 * np.pi * f * t))

def wagogogon3():
    # 1) aanrazen: roestige klonken razendsnel, de geest giechelt "hi-hi-hi";
    # 2) de bocht in: een lange, roestige drift-gil, de geest juicht er "jiee-HAAA!" bovenuit (lager dan de gil);
    # 3) uit de bocht: klonken weer, rammelend weg
    L = 2.1
    m = leeg(L)
    for t0 in tijden(0.5, 22, 34):
        place(m, rng.uniform(0.6, 1) * roestklonk(rng.uniform(260, 330)), t0)
    place(m, 0.35 * rolrommel(2.0), 0.0)
    place(m, 1.0 * drift(1.05, (1900, 2850, 3700), schuif=1.0), 0.48)
    for t0 in tijden(0.5, 30, 18):
        place(m, rng.uniform(0.5, 0.9) * (1 - t0 / 0.6) * roestklonk(rng.uniform(240, 300)), 1.5 + t0)
    g = leeg(L)
    for k in range(4):
        f0 = 820 + 60 * k
        place(g, 0.8 * joel(0.07, [(0, f0), (0.3, f0 * 1.3), (1, f0 * 1.1)], vib=0.0), 0.08 + 0.08 * k)
    place(g, 1.0 * joel(0.2, [(0, 600), (1, 900)], vib=0.03), 0.62)
    place(g, 1.0 * joel(0.7, [(0, 750), (0.15, 1250), (0.7, 1350), (1, 1050)], vib=0.05), 0.82)
    return eind(0.8 * norm(m) + 0.75 * norm(g), echo_d=0.07, g=0.2)

def hexpress3():
    # één verloop, na elkaar in plaats van door elkaar:
    # 1) stoomstoten jagen op (6 -> 26 per seconde), een ghoul kreunt eronder, de helse fluit gilt erboven;
    # 2) veel te hard de bocht in: een zware, roestige drift-gil (lager en ruwer dan Wagogogon) en een ghoul die gilt;
    # 3) klap; de ghoul kreunt weg
    L = 2.8
    out = leeg(L)
    for t0 in tijden(1.25, 6, 26):
        place(out, (0.5 + 0.4 * t0 / 1.25) * stoomstoot(0.09, 1 + 0.4 * t0 / 1.25), t0)
    place(out, 0.75 * helfluit(0.95, [(0, 620), (0.3, 690), (0.7, 650), (1, 560)]), 0.25)
    place(out, 1.0 * drift(0.7, (1250, 1900, 2600), schuif=2.0, roest=1.0), 1.2)
    place(out, 1.0 * crash(), 1.9)
    gh = leeg(L)
    place(gh, 0.6 * ghoul(1.1, [(0, 80), (0.5, 110), (1, 90)]), 0.05)
    place(gh, 0.8 * ghoulgil(0.55, [(0, 950), (0.3, 1150), (1, 600)]), 1.3)
    place(gh, 0.9 * ghoul(0.85, [(0, 140), (0.3, 105), (1, 55)], rasp=24, open_=(400, 900)), 1.95)
    return eind(norm(out) + 0.8 * norm(gh), echo_d=0.1, g=0.26)

def axolaunch3():
    # r2, maar niet afgekapt: het sputteren loopt door en dooft langzaam uit (sterretje dat opbrandt)
    out = leeg(1.75)
    place(out, 1.0 * sputter(1.7, 450, ((0, 0), (0.06, 1), (0.55, 0.9), (1, 0))), 0.0)
    place(out, 0.75 * vuurpijl(0.3, [(0, 900), (1, 2100)]), 0.2)
    place(out, 0.5 * knal(0.15, 0.3), 0.5)
    place(out, 0.6 * knetter(0.3, 120, 1500, 4500), 0.52)
    place(out, 0.55 * piepje(0.16, [(0, 1100), (0.5, 1450), (1, 1350)]), 0.82)
    return eind(out, echo_d=0.06, g=0.2)

def harder(x, drive=2.2):
    """Luider klinken zonder hogere piek: zachte compressie (tanh), opnieuw genormaliseerd."""
    return norm(np.tanh(drive * norm(x))) * 0.97

def pyrowyrm3():
    return harder(pyrowyrm2())

def rowmate3():
    return 0.7 * rowmate2()

SOORTEN3 = [('wagogogon', wagogogon3), ('hexpress', hexpress3), ('axolaunch', axolaunch3), ('pyrowyrm', pyrowyrm3), ('rowmate', rowmate3)]

# ======================= ronde 4 =======================
# Jordi over r3: "Vuurwerk duo is af. Rowmate hoor je nu de eerste poging niet meer in, die was goed, maar moest
# gecombineerd worden met roeien door een stroom heen. Wagogogon en Hexpress wil ik dat je even stopt en mij eerst gaat
# laten horen wat je denkt dat roestige wielen die driften over een roestig spoor heen klinken"

def rowmate4():
    # r1 blijft zoals hij was en staat voorop; eronder de stroming (zachter dan r2) en de zuigende sleep van de peddel
    # door het zware water bij elke slag
    x = rowmate()
    n = len(x)
    onder = np.zeros(n)
    place(onder, stroming(n / SR), 0.0)
    for t0 in (0.0, 0.26):
        m = int(0.4 * SR)
        sl = norm(reso_stabiel(rng.normal(0, 1, m), curve([(0, 350), (0.5, 800), (1, 280)], m), q=2)) * env([(0, 0), (0.3, 1), (1, 0)], m)
        place(onder, 0.8 * sl, t0 + 0.05)
    return 0.8 * eind(x + 0.25 * norm(onder), echo_d=0.08, g=0.2)

# --- Geluidsproef (geen cry): roestige wielen die driften over een roestig spoor ---
def proef_a():
    """A: de wielflens-gil (tram in een krappe bocht): een paar vaste hoge tonen die verspringen, fladderen, met
    roestgrind eronder. Even rollen, dan 1,2 s driften, dan weer rollen."""
    out = leeg(1.9)
    for t0 in tijden(0.35, 14, 16):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), t0)
    place(out, 0.3 * rolrommel(1.9), 0.0)
    place(out, 1.0 * drift(1.2, (1900, 2850, 3700), schuif=1.0, roest=0.8), 0.35)
    for t0 in tijden(0.35, 16, 14):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), 1.55 + t0)
    return eind(out, echo_d=0.06, g=0.15)

def schuur(L, pts, korrel=0.7):
    """IJzer dat dwars over ijzer schuift: schurende ruis door twee meebewegende banden, ruw en schokkerig, met vonken."""
    n = int(L * SR)
    f = curve(pts, n)
    x = norm(reso_stabiel(rng.normal(0, 1, n), f, q=3.0)) + 0.6 * norm(reso_stabiel(rng.normal(0, 1, n), f * 1.9, q=4.0))
    x = x * (0.45 + 0.55 * np.abs(norm(lowpass(rng.normal(0, 1, n), 90))))
    x = norm(x) + korrel * 0.5 * knetter(L, 160, 2500, 5500)
    return norm(lowpass(x, 5500)) * env([(0, 0), (0.05, 1), (0.85, 0.9), (1, 0)], n)

def proef_b():
    """B: schuren/slippen: geen toon, maar roestig ijzer dat dwars over het spoor schraapt (zoals een slippend blok),
    met vonkjes; de schuurtoon zakt terwijl de wagon vaart verliest."""
    out = leeg(1.9)
    for t0 in tijden(0.35, 14, 16):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), t0)
    place(out, 0.3 * rolrommel(1.9), 0.0)
    place(out, 1.0 * schuur(1.2, [(0, 1900), (0.3, 2200), (1, 1300)]), 0.35)
    for t0 in tijden(0.35, 16, 14):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), 1.55 + t0)
    return eind(out, echo_d=0.06, g=0.15)

def proef_c():
    """C: piepende, krakende roestige assen tijdens het driften: lage stick-slip-knars (piepende deur) die versnelt,
    met een lichte flens-gil erboven."""
    out = leeg(1.9)
    for t0 in tijden(0.35, 14, 16):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), t0)
    place(out, 0.3 * rolrommel(1.9), 0.0)
    place(out, 1.0 * knars(1.2, [(0, 45), (0.5, 120), (1, 70)], reso=(500, 1200, 2400)), 0.35)
    place(out, 0.35 * drift(1.2, (2300, 3300), schuif=0.6, roest=0.3), 0.35)
    for t0 in tijden(0.35, 16, 14):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), 1.55 + t0)
    return eind(out, echo_d=0.06, g=0.15)

def proef_d():
    """D: alles samen: schuren (B) met de flens-gil (A) erbovenuit en de krakende assen (C) eronder."""
    out = leeg(1.9)
    for t0 in tijden(0.35, 14, 16):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), t0)
    place(out, 0.3 * rolrommel(1.9), 0.0)
    place(out, 0.7 * schuur(1.2, [(0, 1900), (0.3, 2200), (1, 1300)], korrel=0.5), 0.35)
    place(out, 0.8 * drift(1.2, (1900, 2850, 3700), schuif=1.0, roest=0.4), 0.35)
    place(out, 0.5 * knars(1.2, [(0, 45), (0.5, 120), (1, 70)], reso=(500, 1200, 2400)), 0.35)
    for t0 in tijden(0.35, 16, 14):
        place(out, 0.6 * roestklonk(rng.uniform(260, 320)), 1.55 + t0)
    return eind(out, echo_d=0.06, g=0.15)

# Jordi over de proef: "rowmate ok, b is het meeste driften maar nog niet genoeg, en die percussie klopt niet"
def slinger(L, f0=1900, q=3.0, zwaai=0.28, vonk=0.7):
    """B verder: dwars schurend ijzer dat slingert (de wagon stuurt bij): de schuurband zwaait traag op en neer,
    de luidheid golft mee in uithalen, vonken spatten bij elke uithaal."""
    n = int(L * SR); t = np.arange(n) / SR
    zw = np.sin(2 * np.pi * 2.2 * t + 0.6 * np.sin(2 * np.pi * 0.9 * t))
    f = f0 * (1 + zwaai * zw) * curve([(0, 1.0), (0.2, 1.12), (1, 0.75)], n)
    x = norm(reso_stabiel(rng.normal(0, 1, n), f, q=q)) + 0.6 * norm(reso_stabiel(rng.normal(0, 1, n), f * 1.85, q=q + 1))
    x = x * (0.5 + 0.5 * np.abs(norm(lowpass(rng.normal(0, 1, n), 90))))
    golf = 0.55 + 0.45 * (0.5 + 0.5 * zw)
    v = knetter(L, 220, 2500, 5500) * (0.3 + 0.7 * (0.5 + 0.5 * zw))
    x = norm(x) * golf + vonk * 0.5 * v
    return norm(lowpass(np.tanh(1.4 * norm(x)), 5500)) * env([(0, 0), (0.04, 1), (0.85, 0.95), (1, 0)], n)

def kedeng(L, rate):
    """Railnaden zonder getik: per naad een doffe, lage dubbele bonk (ke-deng) onder een doorlopende rolrommel."""
    out = leeg(L)
    for t0 in np.arange(0, L - 0.15, 1 / rate):
        for d, a in ((0.0, 0.8), (0.07, 1.0)):
            place(out, a * stoot(48, 0.12), t0 + d)
    return norm(out + 0.5 * rolrommel(L))

def proef2_b2():
    """B2: B langer en meer driften (slingerende schuurband, golvende uithalen, meer vonken);
    geen klonken meer, alleen een doorlopende lage rolrommel ervoor en erna."""
    out = leeg(2.2)
    place(out, 0.5 * rolrommel(2.2), 0.0)
    place(out, 1.0 * slinger(1.7), 0.25)
    return eind(out, echo_d=0.06, g=0.15)

def proef2_b3():
    """B3: als B2, maar scherper en gierender (smallere schuurband): tussen A en B in."""
    out = leeg(2.2)
    place(out, 0.5 * rolrommel(2.2), 0.0)
    place(out, 1.0 * slinger(1.7, f0=2100, q=7.0, zwaai=0.22), 0.25)
    return eind(out, echo_d=0.06, g=0.15)

def proef2_b4():
    """B4: B2 met andere percussie: doffe lage 'ke-deng' over de railnaden i.p.v. de tikkende klonken."""
    out = leeg(2.2)
    place(out, 0.6 * kedeng(2.2, 5), 0.0)
    place(out, 1.0 * slinger(1.7), 0.25)
    return eind(out, echo_d=0.06, g=0.15)

# Jordi daarna: "het driften moet scherper klinken als metaal dat met metaal schuurt"
def metaalschuur(L, modi=(2150, 3050, 3900, 4700, 5400), korrel=(250, 600), q=26.0, zwaai=0.12, ruw=0.5):
    """Metaal over metaal: snelle stick-slip-korrels (schuren) die harde metalen trillingsmodi aanslaan (hoog, scherp,
    rinkelend), schurende ruisband erbij; slingert mee (zwaai), golvende uithalen, vonken. Hard vervormd."""
    n = int(L * SR); t = np.arange(n) / SR
    zw = np.sin(2 * np.pi * 2.2 * t + 0.6 * np.sin(2 * np.pi * 0.9 * t))
    rate = curve([(0, korrel[0]), (0.3, korrel[1]), (1, korrel[0])], n) * (1 + 0.5 * norm(lowpass(rng.normal(0, 1, n), 40)))
    ph = np.cumsum(np.maximum(rate, 50)) / SR
    k = (np.diff(np.floor(ph), prepend=0) > 0) * rng.uniform(0.3, 1, n)
    mult = (1 + zwaai * zw) * curve([(0, 1.0), (0.2, 1.06), (1, 0.9)], n)
    x = sum((1 - 0.12 * j) * reso_stabiel(k, np.minimum(f * mult, 6000), q=q) for j, f in enumerate(modi))
    band = norm(reso_stabiel(rng.normal(0, 1, n), 3000 * mult, q=4.0))
    x = norm(x) + ruw * band
    golf = 0.6 + 0.4 * (0.5 + 0.5 * zw) if zwaai > 0 else 1.0
    x = norm(x) * golf + 0.3 * knetter(L, 220, 2500, 5500)
    return norm(lowpass(np.tanh(2.4 * norm(x)), 5800)) * env([(0, 0), (0.03, 1), (0.85, 0.95), (1, 0)], n)

def proef2_b5():
    """B5: metaal dat over metaal schuurt: B2's slingeren, maar de schuurkorrels laten harde metalen tonen rinkelen."""
    out = leeg(2.2)
    place(out, 0.4 * rolrommel(2.2), 0.0)
    place(out, 1.0 * metaalschuur(1.7), 0.25)
    return eind(out, echo_d=0.05, g=0.12)

def proef2_b6():
    """B6: als B5, nog scherper en ruwer: hogere metaaltonen, sneller schuren, meer ruisband."""
    out = leeg(2.2)
    place(out, 0.4 * rolrommel(2.2), 0.0)
    place(out, 1.0 * metaalschuur(1.7, modi=(2700, 3600, 4500, 5300, 5900), korrel=(400, 900), q=30.0, ruw=0.7), 0.25)
    return eind(out, echo_d=0.05, g=0.12)

# Jordi over proef 2: "het is meer wind dan echt metaal op metaal". Ruis door een filter = wind. Proef 3 gebruikt
# (bijna) geen ruis: metaal op metaal is een getoonde, ruwe krijs (stick-slip: een toon vol boventonen die schokt,
# overslaat en een halve toon eronder krijgt) en/of een zoemende rasp van harde tikjes die metalen tonen laten rinkelen.

def krijs(L, pts, jit=0.06, chat=55, ondertoon=0.6):
    """Metaal krijst over metaal (vork over een bord): bandbegrensde zaag vol boventonen, toon schokt en springt,
    tikt aan/uit (chatter), krijgt af en toe een ondertoon (periodeverdubbeling); door metalen resonanties, hard."""
    n = int(L * SR); t = np.arange(n) / SR
    spr = 1 + 0.25 * np.round(norm(lowpass(rng.normal(0, 1, n), 4)) * 1.5) / 1.5          # sprongen tussen standen
    f = curve(pts, n) * spr * (1 + jit * norm(lowpass(rng.normal(0, 1, n), 35)))
    ph = phase(f)
    x = bl_saw(ph, f) + 0.6 * bl_sq(ph * 2.0, f * 2.0, kmax=7)
    x = x + ondertoon * (norm(lowpass(rng.normal(0, 1, n), 6)) > 0.2) * bl_saw(ph * 0.5, f * 0.5)
    x = x * (0.45 + 0.55 * (np.sin(2 * np.pi * chat * t + 3 * norm(lowpass(rng.normal(0, 1, n), 10))) > -0.3))
    x = sum(a * reso_stabiel(x, np.full(n, fm), q=10) for fm, a in ((1800, 1), (2900, 0.8), (4100, 0.6))) + 0.6 * x
    return norm(lowpass(np.tanh(2.8 * norm(x)), 5800)) * env([(0, 0), (0.03, 1), (0.85, 0.95), (1, 0)], n)

def rasp(L, rate_pts, modi=(1500, 2350, 3300, 4400), q=35.0):
    """Metaal schraapt over metaal (vijl/slijpen): onregelmatige harde tikjes, zo snel dat ze zoemen, die metalen
    tonen laten rinkelen; geen ruis."""
    n = int(L * SR)
    rate = curve(rate_pts, n) * (1 + 0.3 * norm(lowpass(rng.normal(0, 1, n), 50)))
    ph = np.cumsum(rate) / SR
    k = (np.diff(np.floor(ph), prepend=0) > 0) * rng.uniform(0.5, 1, n)
    k = np.convolve(k, [1, -0.6])[:n]
    x = sum((1 - 0.15 * j) * reso_stabiel(k, np.full(n, f), q=q) for j, f in enumerate(modi)) + 0.5 * lowpass(k, 3000)
    return norm(lowpass(np.tanh(2.5 * norm(x)), 5800)) * env([(0, 0), (0.03, 1), (0.85, 0.95), (1, 0)], n)

def proef3(bron):
    out = leeg(2.2)
    place(out, 0.3 * rolrommel(2.2), 0.0)
    place(out, 1.0 * bron, 0.25)
    return eind(out, echo_d=0.05, g=0.12)

def proef3_m1():
    """M1: krijs: getoonde, ruwe metaalkrijs die schokt en overslaat (vork over een bord), zakt naar het eind."""
    return proef3(krijs(1.7, [(0, 1050), (0.3, 1200), (1, 850)]))

def proef3_m2():
    """M2: rasp: zoemend schrapen van harde metaaltikjes (vijl, slijpen) dat sneller en trager gaat met de drift."""
    return proef3(rasp(1.7, [(0, 160), (0.3, 340), (0.7, 260), (1, 120)]))

def proef3_m3():
    """M3: M1 en M2 samen: krijs boven, rasp eronder."""
    return proef3(norm(krijs(1.7, [(0, 1050), (0.3, 1200), (1, 850)]) + 0.8 * rasp(1.7, [(0, 160), (0.3, 340), (0.7, 260), (1, 120)])))

def proef3_m4():
    """M4: lagere, zwaardere krijs (groot ijzer, trein) met rasp: richting Hexpress."""
    return proef3(norm(krijs(1.7, [(0, 620), (0.3, 720), (1, 480)], chat=40) + 0.8 * rasp(1.7, [(0, 110), (0.3, 230), (1, 90)], modi=(900, 1450, 2200, 3100))))

def proef3_m5():
    """M5: B5 zonder het op-en-neer zwaaien en zonder schuurruis (Jordi: "door dat op en neer gaan"): vaste harde
    metaaltonen die schokkerig schuren, plus de rasp eronder."""
    a = metaalschuur(1.7, zwaai=0.0, ruw=0.0)
    return proef3(norm(a + 0.6 * rasp(1.7, [(0, 160), (0.3, 340), (0.7, 260), (1, 120)])))

PROEF3 = [('drift_m1_krijs', proef3_m1), ('drift_m2_rasp', proef3_m2), ('drift_m3_krijs_rasp', proef3_m3), ('drift_m4_zwaar', proef3_m4), ('drift_m5_b5_zonder_zwaaien', proef3_m5)]

PROEF2 = [('drift_b2_slinger', proef2_b2), ('drift_b3_scherper', proef2_b3), ('drift_b4_kedeng', proef2_b4),
          ('drift_b5_metaal_op_metaal', proef2_b5), ('drift_b6_nog_scherper', proef2_b6)]

SOORTEN4 = [('rowmate', rowmate4)]
PROEF = [('drift_a_flensgil', proef_a), ('drift_b_schuren', proef_b), ('drift_c_krakende_assen', proef_c), ('drift_d_alles', proef_d)]

# ======================= ronde 5: Wagogogon en Hexpress met de gekozen drift =======================
# Jordi over proef 3: "2 het beste, werk daar maar mee, de rest klinken als vogels" -> drift = rasp() (M2).
# Geen tikkende klonken meer ("die percussie klopt niet"); rollen = dezelfde rasp, traag (roestige wielen die grinden).

def wagogogon5():
    # roestige wielen rollen grindend aan en versnellen (rasp 50 -> 150), de geest giechelt "hi-hi-hi";
    # de bocht in: drift-rasp (M2) giert op, de geest juicht "jiee-HAAA!"; uit de bocht: rollend weg
    L = 2.2
    m = leeg(L)
    place(m, 0.75 * rasp(0.5, [(0, 50), (1, 150)]), 0.0)
    place(m, 1.0 * rasp(1.15, [(0, 160), (0.3, 340), (0.7, 260), (1, 120)]), 0.42)
    place(m, 0.6 * rasp(0.55, [(0, 120), (1, 60)]) * env([(0, 1), (1, 0)], int(0.55 * SR)), 1.55)
    place(m, 0.3 * rolrommel(L), 0.0)
    g = leeg(L)
    for k in range(4):
        f0 = 820 + 60 * k
        place(g, 0.8 * joel(0.07, [(0, f0), (0.3, f0 * 1.3), (1, f0 * 1.1)], vib=0.0), 0.06 + 0.08 * k)
    place(g, 1.0 * joel(0.2, [(0, 600), (1, 900)], vib=0.03), 0.62)
    place(g, 1.0 * joel(0.7, [(0, 750), (0.15, 1250), (0.7, 1350), (1, 1050)], vib=0.05), 0.82)
    return eind(0.85 * norm(m) + 0.7 * norm(g), echo_d=0.07, g=0.2)

def hexpress5():
    # r3-opbouw met de gekozen drift, zwaar: stoomstoten jagen op (6 -> 26/s) boven zwaar grindende wielen, helse
    # fluit erboven, ghoul-kreun eronder; veel te hard de bocht in: zware drift-rasp + gillende ghoul; klap; ghoul kreunt weg
    L = 2.8
    zwaar = (900, 1450, 2200, 3100)
    out = leeg(L)
    for t0 in tijden(1.25, 6, 26):
        place(out, (0.5 + 0.4 * t0 / 1.25) * stoomstoot(0.09, 1 + 0.4 * t0 / 1.25), t0)
    place(out, 0.45 * rasp(1.25, [(0, 50), (1, 120)], modi=zwaar), 0.0)
    place(out, 0.7 * helfluit(0.95, [(0, 620), (0.3, 690), (0.7, 650), (1, 560)]), 0.25)
    place(out, 1.0 * rasp(0.75, [(0, 130), (0.3, 260), (1, 110)], modi=zwaar), 1.2)
    place(out, 1.0 * crash(), 1.9)
    gh = leeg(L)
    place(gh, 0.6 * ghoul(1.1, [(0, 80), (0.5, 110), (1, 90)]), 0.05)
    place(gh, 0.8 * ghoulgil(0.55, [(0, 950), (0.3, 1150), (1, 600)]), 1.3)
    place(gh, 0.9 * ghoul(0.85, [(0, 140), (0.3, 105), (1, 55)], rasp=24, open_=(400, 900)), 1.95)
    return eind(norm(out) + 0.8 * norm(gh), echo_d=0.1, g=0.26)

SOORTEN5 = [('wagogogon', wagogogon5), ('hexpress', hexpress5)]

# ======================= ronde 6 =======================
# Jordi over r5: "wagogogon moet meer snelheid in zitten, hij gaat echt veel sneller dan zon kart zou moeten en dan een
# hele blije ghost erin, het is te mild, hexpress zelfde probleem, is allemaal random shit, het moet gewoon een grote
# dodemansrit zijn qua cry"
# Snelheid = het voorbijrazen zelf (doppler: "NIEEEE-OOOOW"): alles zit op één voertuig dat langs je heen raast; toon en
# luidheid stijgen bij nadering en vallen in één keer weg. Eén samenhangend geluid i.p.v. losse lagen.

def doppler(x, t_pass, v=95.0, d=4.0, c=343.0):
    """Laat geluid x langs de luisteraar razen: bron op snelheid v (m/s), passeert op afstand d op tijd t_pass.
    Echte vertraging per moment (toon hoog -> laag); luidheid zwelt aan en valt weg (afgezwakte 1/afstand)."""
    n = len(x); tau = np.arange(n) / SR
    r = np.sqrt(d ** 2 + (v * (tau - t_pass)) ** 2)
    aankomst = tau + r / c
    t_uit = np.arange(n) / SR + aankomst[0]
    y = np.interp(t_uit, aankomst, x, left=0.0, right=0.0)
    r_uit = np.interp(t_uit, aankomst, r)
    return y * ((d + 12.0) / (r_uit + 12.0)) ** 0.8          # afgezwakt: van ver al hoorbaar, zwelt aan, valt weg

def lachketting(L, f0=900, tempo=9.0, stijg=1.25):
    """Blije geest die het uitschatert: aaneengesloten 'ha-ha-ha-ha' (cartoon-pulsgolf), elke ha een sprongetje,
    de ketting klimt steeds hoger en sneller van plezier."""
    out = leeg(L)
    t, k = 0.0, 0
    while t < L - 0.08:
        fr = f0 * (1 + (stijg - 1) * t / L) * (1.06 if k % 2 else 1.0)
        place(out, joel(0.085, [(0, fr * 0.85), (0.3, fr * 1.2), (1, fr)], vib=0.0), t)
        t += 1.0 / (tempo * (1 + 0.5 * t / L)); k += 1
    return norm(out)

def wagogogon6():
    # roestige kar die véél te snel langs je heen raast: grindende wielen op hoge toeren (rasp), de geest schatert
    # "hahahaha" en gilt "wiiiie!", alles op het voertuig: NIEEEE-OOOW, en weg
    L = 2.2
    kar = leeg(L)
    place(kar, 1.0 * rasp(L, [(0, 380), (1, 460)]), 0.0)
    place(kar, 0.5 * rolrommel(L, 70), 0.0)
    place(kar, 0.9 * lachketting(0.75, 900, 10), 0.05)
    place(kar, 1.0 * joel(0.9, [(0, 900), (0.2, 1500), (0.7, 1600), (1, 1300)], vib=0.06), 0.8)
    y = doppler(norm(kar), t_pass=1.05, v=95.0, d=3.0)
    return harder(eind(y, echo_d=0.06, g=0.15), 1.8)

def hexpress6():
    # dodemansrit: een op hol geslagen spooktrein komt op je af en versnelt maar door (stoomstoten 8 -> 30/s, wielen
    # grinden steeds hoger, de helse fluit gilt aan één stuk, ghouls huilen mee), raast langs: alles valt in toon weg
    L = 2.9
    trein = leeg(L)
    for t0 in tijden(2.6, 8, 30):
        place(trein, (0.6 + 0.4 * t0 / 2.6) * stoomstoot(0.08, 1 + 0.3 * t0 / 2.6), t0)
    place(trein, 0.7 * rasp(2.8, [(0, 120), (1, 300)], modi=(900, 1450, 2200, 3100)), 0.0)
    place(trein, 0.9 * helfluit(2.3, [(0, 600), (0.5, 660), (1, 700)]), 0.3)
    place(trein, 0.8 * ghoul(2.4, [(0, 90), (0.5, 130), (1, 150)]), 0.2)
    place(trein, 0.8 * ghoulgil(0.9, [(0, 800), (0.4, 1150), (1, 950)]), 1.2)
    y = doppler(norm(trein), t_pass=1.95, v=85.0, d=8.0)
    return harder(eind(y, echo_d=0.1, g=0.22), 2.0)

def bijsnijden(x, drempel=0.01):
    """Stilte aan het eind weg (de doppler schuift het geluid op), met een korte uitfade."""
    e = np.convolve(np.abs(x), np.ones(200) / 200, 'same')
    eind_i = int(np.nonzero(e > drempel)[0][-1]) + 1
    y = x[:eind_i].copy(); f = int(0.03 * SR); y[-f:] *= np.linspace(1, 0, f)
    return y

SOORTEN6 = [('wagogogon', lambda: bijsnijden(wagogogon6())), ('hexpress', lambda: bijsnijden(hexpress6()))]

# ======================= ronde 7 =======================
# Jordi over r6: "wagogogon komt in de buurt, nog net wat chaotischer en de ghost hahaha mag iets duidelijker, hexpress
# prima idee, maar mag iets langer met een iets hardere climax, alsof die dus voorbij komt scheuren"

def bonken(L, dichtheid=14):
    """Chaos: losse planken en bouten die willekeurig bonken en rammelen (roestige klonk, wisselende toon en kracht)."""
    out = leeg(L)
    for _ in range(int(L * dichtheid)):
        place(out, rng.uniform(0.3, 1) * roestklonk(rng.uniform(180, 420), rng.uniform(0.04, 0.09)), rng.uniform(0, L - 0.1))
    return norm(out)

def lachketting2(L, f0=760, tempo=7.0):
    """Duidelijker 'ha-ha-ha': elke ha langer (0,1 s) met een korte stilte ertussen, zelfde cartoon-pulsgolf, klimt mee."""
    out = leeg(L)
    t, k = 0.0, 0
    while t < L - 0.11:
        fr = f0 * (1 + 0.3 * t / L) * (1.07 if k % 2 else 1.0)
        place(out, joel(0.1, [(0, fr * 0.8), (0.25, fr * 1.25), (1, fr * 1.05)], vib=0.0), t)
        t += 1.0 / (tempo * (1 + 0.4 * t / L)); k += 1
    return norm(out)

def wagogogon7():
    L = 2.4
    kar = leeg(L)
    n = int(L * SR)
    r = rasp(L, [(0, 380), (0.2, 520), (0.35, 300), (0.55, 560), (0.7, 350), (1, 480)])
    r = r * (0.55 + 0.45 * (norm(lowpass(rng.normal(0, 1, n), 9)) > -0.3))          # hapert
    place(kar, 0.9 * r, 0.0)
    place(kar, 0.55 * bonken(L, 16), 0.0)
    place(kar, 0.4 * rolrommel(L, 70), 0.0)
    g = leeg(L)
    place(g, 1.0 * lachketting2(1.0, 760, 7.0), 0.05)
    place(g, 1.0 * joel(0.85, [(0, 850), (0.2, 1450), (0.7, 1550), (1, 1250)], vib=0.06), 1.1)
    kar = norm(kar) * (1 + 0.0) + 1.1 * norm(g)
    # slingeren: kleine willekeurige toonwiebel over het geheel (via een tweede, trage 'doppler'-wiebel)
    tau = np.arange(n) / SR
    wiebel = tau + 0.0025 * norm(lowpass(rng.normal(0, 1, n), 3))
    kar = np.interp(tau, wiebel, kar, left=0.0, right=0.0)
    y = doppler(norm(kar), t_pass=1.15, v=100.0, d=3.0)
    return bijsnijden(harder(eind(y, echo_d=0.06, g=0.15), 2.0))

def luchtstoot(L=0.5):
    """Het voorbijscheuren: harde luchtstoot (ruis die opzwelt en dichtklapt) met een lage dreun."""
    n = int(L * SR); t = np.arange(n) / SR
    w = norm(lowpass(rng.normal(0, 1, n), 2500)) * env([(0, 0), (0.45, 1), (0.55, 0.9), (1, 0)], n)
    return norm(w + 0.6 * np.sin(2 * np.pi * 45 * t) * env([(0, 0), (0.5, 1), (1, 0)], n))

def hexpress7():
    L = 3.6
    trein = leeg(L)
    for t0 in tijden(3.3, 6, 32):
        place(trein, (0.55 + 0.45 * t0 / 3.3) * stoomstoot(0.08, 1 + 0.3 * t0 / 3.3), t0)
    place(trein, 0.7 * rasp(3.5, [(0, 100), (1, 320)], modi=(900, 1450, 2200, 3100)), 0.0)
    place(trein, 0.9 * helfluit(3.0, [(0, 580), (0.5, 650), (1, 710)]), 0.3)
    place(trein, 0.8 * ghoul(3.1, [(0, 85), (0.5, 125), (1, 155)]), 0.2)
    place(trein, 0.8 * ghoulgil(1.0, [(0, 800), (0.4, 1200), (1, 950)]), 1.6)
    y = doppler(norm(trein), t_pass=2.45, v=110.0, d=4.0)
    out = np.zeros(len(y)); out += y / (np.abs(y).max() + 1e-9)
    tp = 2.45 + 4.0 / 343 - 0.25 + (np.sqrt(4.0 ** 2 + (110 * 2.45) ** 2) / 343 - 2.45 * 0) * 0  # passeermoment bij de luisteraar
    t_hoor = 2.45 + 4.0 / 343 - (np.sqrt(4.0 ** 2 + (110 * 2.45) ** 2) / 343)          # in de tijd van de uitvoer
    place(out, 0.8 * luchtstoot(0.5), max(0.0, t_hoor - 0.25))
    return bijsnijden(harder(eind(out, echo_d=0.1, g=0.22), 2.6))

SOORTEN7 = [('wagogogon', wagogogon7), ('hexpress', hexpress7)]

# ======================= ronde 8 =======================
# Jordi over r7: "ik hoor het gegrind van het metaal niet goed genoeg bij wagogogon, hexpress mag 3,5 sec duren"

def wagogogon8():
    L = 2.4
    n = int(L * SR)
    kar = leeg(L)
    r = rasp(L, [(0, 380), (0.2, 520), (0.35, 300), (0.55, 560), (0.7, 350), (1, 480)])
    r = r * (0.7 + 0.3 * (norm(lowpass(rng.normal(0, 1, n), 9)) > -0.3))          # hapert, maar blijft hoorbaar
    r2 = rasp(L, [(0, 300), (0.4, 450), (1, 380)], modi=(1200, 1900, 2700, 3600), q=30.0)  # tweede wiel: dichter gegrind
    place(kar, 1.0 * norm(r + 0.7 * r2), 0.0)
    place(kar, 0.3 * bonken(L, 12), 0.0)
    place(kar, 0.25 * rolrommel(L, 70), 0.0)
    g = leeg(L)
    place(g, 1.0 * lachketting2(1.0, 760, 7.0), 0.05)
    place(g, 1.0 * joel(0.85, [(0, 850), (0.2, 1450), (0.7, 1550), (1, 1250)], vib=0.06), 1.1)
    kar = 1.2 * norm(kar) + 0.85 * norm(g)
    tau = np.arange(n) / SR
    kar = np.interp(tau, tau + 0.0025 * norm(lowpass(rng.normal(0, 1, n), 3)), kar, left=0.0, right=0.0)
    y = doppler(norm(kar), t_pass=1.15, v=100.0, d=3.0)
    return bijsnijden(harder(eind(y, echo_d=0.06, g=0.15), 2.0))

def hexpress8():
    L = 4.3
    trein = leeg(L)
    for t0 in tijden(4.0, 6, 32):
        place(trein, (0.55 + 0.45 * t0 / 4.0) * stoomstoot(0.08, 1 + 0.3 * t0 / 4.0), t0)
    place(trein, 0.7 * rasp(4.2, [(0, 100), (1, 320)], modi=(900, 1450, 2200, 3100)), 0.0)
    place(trein, 0.9 * helfluit(3.7, [(0, 580), (0.5, 650), (1, 710)]), 0.3)
    place(trein, 0.8 * ghoul(3.8, [(0, 85), (0.5, 125), (1, 155)]), 0.2)
    place(trein, 0.8 * ghoulgil(1.0, [(0, 800), (0.4, 1200), (1, 950)]), 2.0)
    tp = 2.75
    y = doppler(norm(trein), t_pass=tp, v=110.0, d=4.0)
    out = y / (np.abs(y).max() + 1e-9)
    t_hoor = tp + 4.0 / 343 - np.sqrt(4.0 ** 2 + (110 * tp) ** 2) / 343
    out = out * curve([(0, 3.0), (t_hoor / (len(out) / SR), 1.0), (1, 1.0)], len(out))   # aanloop niet te zacht
    place(out, 0.8 * luchtstoot(0.5), max(0.0, t_hoor - 0.25))
    x = bijsnijden(harder(eind(out, echo_d=0.1, g=0.22), 2.6))
    x = x[max(0, len(x) - int(3.5 * SR)):].copy()                                         # precies 3,5 s
    f = int(0.03 * SR); x[:f] *= np.linspace(0, 1, f)
    return x

SOORTEN8 = [('wagogogon', wagogogon8), ('hexpress', hexpress8)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6, 'r7': SOORTEN7, 'r8': SOORTEN8}.get(outdir.rstrip('/')[-2:], ({'proef2': PROEF2, 'proef3': PROEF3}.get(outdir.rstrip('/')[-6:], PROEF)) if 'proef' in outdir else SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch6/r4')
