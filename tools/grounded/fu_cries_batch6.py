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

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch6/r1')
