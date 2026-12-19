#!/usr/bin/env python3
"""Cries batch 8 (19 dec): Stellet, Supernyx, Singulord, Capybarrel, Capykart, Huacasa, Hornlet, Impalar, Kudoro.

De soorten na Cosmodome in NAMEN.md; negen, zodat de impala-lijn heel blijft. Aanpak van de goedgekeurde batches
(docs/lessen/CRIES.md): het geluid van de inspiratie overdreven, per soort een eigen klankbron en een eigen ritme,
altijd een doorlopende stem met een toonlijn, evoluties volgen het motief van de voorganger (groter, lager),
vroege soorten kort en klein, hemellichamen klinken als de ruimte. Cosmodome blijft de langste cry.
Gebruik: python3 tools/grounded/fu_cries_batch8.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries import SR, place, lowpass, write
from fu_cries_starters import curve, phase, hp, env, norm, burst, eind, reso_stabiel
from fu_cries_batch3 import bl_saw, bl_sq
from fu_cries_batch5 import klik
from fu_cries_batch6 import explosie
from fu_cries_regionaal import vervorm, ruimtegalm, nevel, fluiter

rng = np.random.default_rng(108)

def leeg(L):
    return np.zeros(int(L * SR))

def fonkel(f, L=0.18):
    """Sterrenlicht: een kort helder belletje (boventoon 2x/3x, blijft onder 6 kHz)."""
    n = int(L * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t / (L / 4)) * np.minimum(1, t / 0.002)

# ---------- Stellet -> Supernyx -> Singulord (Dragon/Cosmic): ster, supernova, zwart gat ----------
# Lijnmotief: een buitenaardse drakenroep in één boog (omhoog, dan omlaag: "kri-aaah"). Buitenaards = ringmodulatie
# (de klassieke 'alien'-klank: metalig, zonder mond); de ster zelf zoemt eronder (sterren trillen echt: asteroseismologie).
def sterroep(L, pts, ring=0.35, rasp=0.0, drive=1.6, wah=(1300, 2600)):
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    x = bl_saw(phase(f), f) + 0.5 * bl_sq(phase(f * 1.005), f * 1.005, kmax=15)
    if rasp:
        x = x * (1 - rasp + rasp * np.abs(np.sin(np.pi * 31 * t))) + 0.4 * rasp * lowpass(rng.normal(0, 1, n), 2500)
    x = reso_stabiel(x, curve([(0, wah[0]), (0.4, wah[1]), (1, wah[0])], n), q=2.4) + 0.35 * x
    x = norm(x)
    x = (1 - ring) * x + ring * x * np.sin(phase(f * 1.41))      # ringmodulatie op een vaste verhouding: metalig, vreemd
    return norm(lowpass(np.tanh(drive * norm(x)), 4800))

def stellet():
    # klein en helder: één korte boog omhoog-omlaag, de ster fonkelt mee en zoemt zacht na
    L = 1.05; out = leeg(L)
    v = sterroep(0.55, [(0, 560), (0.35, 980), (1, 700)])
    v *= env([(0, 0), (0.08, 1), (0.7, 0.8), (1, 0)], len(v))
    place(out, v, 0.03)
    place(out, 0.3 * nevel(0.9, [700, 1050], pts=((0, 0), (0.2, 1), (0.7, 0.6), (1, 0))), 0.12)
    for i, (tt, f) in enumerate(((0.1, 2100), (0.24, 2700), (0.42, 2400), (0.62, 3000))):
        place(out, 0.35 * fonkel(f), tt)
    return eind(ruimtegalm(norm(out), d=0.09, g=0.3, k=3), echo_d=0.05, g=0.1)

def supernova_zwel(L):
    """De ster zwelt op: de zoem stijgt en klopt steeds sneller (druk die opbouwt)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, 180), (1, 420)], n)
    klop = 0.5 + 0.5 * np.sin(phase(curve([(0, 5), (1, 26)], n)))
    x = bl_saw(phase(f), f) + 0.7 * bl_saw(phase(f * 1.5), f * 1.5)
    x = reso_stabiel(x, curve([(0, 600), (1, 2200)], n), q=2) + 0.3 * x
    return norm(lowpass(np.tanh(1.8 * norm(x)), 4500)) * klop * env([(0, 0.2), (0.9, 1), (1, 1)], n)

def schokgolf(L):
    """De schil vliegt weg: een brede klankwolk die omlaag glijdt en uitdijt, lang en wijd."""
    return nevel(L, [[(0, 900), (1, 260)], [(0, 1350), (1, 390)], [(0, 600), (1, 170)]],
                 pts=((0, 0), (0.05, 1), (0.5, 0.6), (1, 0)), zweef=0.008)

def supernyx():
    # de roep van Stellet, lager en raspender; dan zwelt hij op en ontploft, de schil dijt uit door de ruimte
    L = 2.6; out = leeg(L)
    v = sterroep(0.6, [(0, 330), (0.35, 640), (1, 430)], ring=0.4, rasp=0.4, drive=2.2, wah=(1000, 2200))
    v *= env([(0, 0), (0.07, 1), (0.75, 0.85), (1, 0)], len(v))
    place(out, v, 0.02)
    place(out, 0.75 * supernova_zwel(0.55), 0.6)
    place(out, 0.7 * explosie(1.0), 1.15)
    place(out, 0.55 * schokgolf(1.35), 1.18)
    for tt, f in ((1.3, 2600), (1.45, 1900), (1.62, 2300), (1.85, 1600)):
        place(out, 0.25 * fonkel(f, 0.3), tt)
    return eind(ruimtegalm(norm(out), d=0.12, g=0.4, k=4), echo_d=0.06, g=0.1)

def zwart_gat_hum(L, f=48):
    """Het echte 'geluid' van het zwarte gat in Perseus (NASA-sonificatie): een diepe, kreunende brom die traag golft."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = f * (1 + 0.06 * np.sin(2 * np.pi * 0.7 * t) + 0.03 * np.sin(2 * np.pi * 1.9 * t))
    x = bl_saw(phase(fr), fr) + 0.8 * bl_saw(phase(fr * 1.498), fr * 1.498) + 0.5 * bl_saw(phase(fr * 2.01), fr * 2.01)
    x = reso_stabiel(x, curve([(0, 250), (0.5, 520), (1, 300)], n), q=3) + 0.4 * lowpass(x, 400)
    return norm(x)

def spiraal(L, n_tjirps=9):
    """Materie spiraalt erin: korte tjirps die steeds sneller komen en steeds lager zakken (roodverschuiving)."""
    out = leeg(L)
    tt = 0.0
    for i in range(n_tjirps):
        f0 = 2600 - 1900 * i / n_tjirps
        m = int(0.09 * SR); s = np.arange(m) / SR
        x = np.sin(phase(curve([(0, f0), (1, f0 * 0.55)], m))) * np.exp(-s / 0.03)
        place(out, (0.4 + 0.6 * i / n_tjirps) * x, tt)
        tt += 0.16 * (1 - i / (n_tjirps + 1.5))
    return out

def zuig(x):
    """Ingezogen: galm achterstevoren (zwelt aan in plaats van uit te sterven)."""
    return norm(ruimtegalm(norm(x)[::-1], d=0.1, g=0.5, k=5)[::-1])

def singulord():
    # alles wordt eerst ingezogen (achterstevoren-galm + spiraal), dan Stellets boog als diepe, vervormde roep,
    # die aan het eind in de horizon verdwijnt: toon duikt omlaag en het licht wordt opgeslokt; de brom blijft na
    L = 3.6; out = leeg(L)
    place(out, 0.5 * zwart_gat_hum(3.5) * env([(0, 0), (0.15, 0.7), (0.6, 1), (0.85, 0.8), (1, 0)], int(3.5 * SR)), 0.05)
    place(out, 0.45 * spiraal(1.0), 0.05)
    n = int(1.7 * SR)
    v = sterroep(1.7, [(0, 160), (0.25, 300), (0.6, 220), (0.85, 120), (1, 40)], ring=0.4, rasp=0.25, drive=1.8,
                 wah=(700, 1700))
    v *= env([(0, 0), (0.05, 1), (0.7, 0.9), (0.9, 0.4), (1, 0)], n)
    place(out, 0.4 * zuig(v[:int(0.6 * SR)]), 0.4)
    place(out, 1.0 * v, 0.95)
    place(out, vervorm(lowpass(zwart_gat_hum(1.2, 36), 900), 2.5) * 0.5 * env([(0, 0), (0.2, 1), (1, 0)], int(1.2 * SR)), 2.2)
    return eind(out, echo_d=0.08, g=0.15)

# ---------- Capybarrel -> Capykart (Normal): capibara in een ton, dan een houten speelgoedautootje ----------
# Lijnmotief: het tevreden klik-spinnen van een capibara ("tuk-tuk-tuk", ±12 klikjes per seconde op een neuzige brom),
# hol nagalmend in het hout.
def capyspin(L, f_pts, klik_pts, nasaal=850, hout=260):
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(f_pts, n)
    x = bl_saw(phase(f), f, kmax=20)
    x = reso_stabiel(x, np.full(n, float(nasaal)), q=3) + 0.6 * lowpass(x, 500)
    tikken = np.sin(phase(curve(klik_pts, n)))
    x = norm(x) * (0.25 + 0.75 * np.maximum(0, tikken) ** 3)        # de brom hapert in klikjes
    x += 0.5 * reso_stabiel(x, np.full(n, float(hout)), q=6)          # hol hout (ton / kart) resoneert mee
    return norm(lowpass(x, 3500))

def holhout(f=240, L=0.16):
    """Klop op hol hout (ton, kist, blokje)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.05) + 0.5 * np.sin(2 * np.pi * f * 2.6 * t) * np.exp(-t / 0.015)
    return norm(x + 0.15 * burst(L, 1500, 4000, 0.006)) * np.minimum(1, t / 0.001)

def capybarrel():
    # loom en klein: een kort klik-spinnetje, dan een luie zucht-hum omlaag; de ton bonkt één keer zacht
    L = 1.0; out = leeg(L)
    a = capyspin(0.45, [(0, 150), (1, 165)], [(0, 12), (1, 12)])
    place(out, a * env([(0, 0), (0.1, 1), (0.85, 0.8), (1, 0)], len(a)), 0.0)
    b = capyspin(0.45, [(0, 175), (0.25, 160), (1, 120)], [(0, 40), (1, 40)], nasaal=700)
    place(out, 0.9 * b * env([(0, 0), (0.15, 1), (0.6, 0.7), (1, 0)], len(b)), 0.45)
    place(out, 0.45 * holhout(200), 0.47)
    return eind(out, echo_d=0.05, g=0.12)

def blokjes():
    """De toy blocks op de achterbak wiebelen: drie houten klakjes, het driehoekje bovenop het hoogst."""
    out = leeg(0.4)
    for tt, f in ((0.0, 520), (0.08, 640), (0.17, 820)):
        place(out, holhout(f, 0.12), tt)
    return out

def capykart():
    # het klik-spinnen wordt de motor: een kinder-"brrrrum" dat optrekt (klikjes versnellen tot een ratel, toon omhoog),
    # schakelt (korte dip) en nog eens optrekt; remt af, de blokjes wiebelen, en dan dezelfde luie zucht als Capybarrel
    L = 1.9; out = leeg(L)
    n = 1.2
    m = capyspin(n, [(0, 120), (0.4, 190), (0.45, 140), (0.85, 210), (1, 170)],
                 [(0, 10), (0.4, 34), (0.45, 18), (0.85, 40), (1, 22)], nasaal=950, hout=230)
    place(out, m * env([(0, 0), (0.06, 1), (0.9, 1), (1, 0)], len(m)), 0.0)
    place(out, 0.7 * blokjes(), 1.12)
    z = capyspin(0.55, [(0, 150), (0.25, 140), (1, 100)], [(0, 40), (1, 40)], nasaal=650)
    place(out, 0.85 * z * env([(0, 0), (0.15, 1), (0.6, 0.7), (1, 0)], len(z)), 1.3)
    return eind(out, echo_d=0.05, g=0.12)

# ---------- Huacasa (Ghost/Rock): levende Inca-tempel ----------
# De deur gaat open (steen schuurt over steen), dan blaast de tempel door zijn deur als een pututu (schelphoorn die in
# Inca-tempels geblazen werd): een diepe, holle hoorntoon die door de stenen kamer galmt; stenen zakken terug.
def steenschuur(L, pts=((0, 0), (0.2, 1), (0.8, 0.8), (1, 0))):
    n = int(L * SR); t = np.arange(n) / SR
    rate = curve([(0, 20), (1, 13)], n)
    stick = np.maximum(0, np.sin(phase(rate))) ** 6                  # haperen: blok schiet telkens een stukje door
    x = lowpass(rng.normal(0, 1, n), 700) * (0.3 + stick) + 0.6 * np.sin(phase(np.full(n, 55.0))) * stick
    x = reso_stabiel(x, np.full(n, 180.0), q=3) + 0.5 * x
    return norm(x) * env(list(pts), n)

def pututu(L, pts, adem=0.12):
    """Schelphoorn: getoond en hol (oneven boventonen sterk, holle kamerresonantie), lichte blaasrand, geen stem."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.004 * np.sin(2 * np.pi * 4.5 * t))
    ph = phase(f)
    x = np.sin(ph) + 0.55 * np.sin(3 * ph) + 0.3 * np.sin(5 * ph) + 0.25 * np.sin(2 * ph) + 0.12 * np.sin(7 * ph)
    x = reso_stabiel(x, np.full(n, 330.0), q=2) + reso_stabiel(x, np.full(n, 780.0), q=3) * 0.6 + 0.5 * x
    x = norm(x) + adem * norm(reso_stabiel(rng.normal(0, 1, n), f * 3, q=6))
    return norm(vervorm(x, 1.6, 4000))

def dreun(L=0.5, f=45):
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(phase(f * (1 + 1.5 * np.exp(-t / 0.02)))) * np.exp(-t / 0.15)
    return norm(x + 0.4 * burst(L, 80, 1200, 0.03))

def huacasa():
    # groot zoals Snorlax: lang en laag. Deur schuurt open, de hoorn zwelt aan (omhoog, houden, langzaam zakken),
    # galmt door de kamers; twee zware stenen zakken terug
    L = 3.1; out = leeg(L)
    place(out, 0.8 * steenschuur(0.75), 0.0)
    place(out, 0.9 * dreun(0.5, 50), 0.7)
    h = pututu(1.7, [(0, 82), (0.12, 110), (0.6, 104), (1, 74)])
    place(out, h * env([(0, 0), (0.12, 1), (0.7, 0.9), (1, 0)], len(h)), 0.62)
    place(out, 0.9 * dreun(0.5, 42), 2.35)
    place(out, 0.75 * dreun(0.45, 38), 2.6)
    y = ruimtegalm(norm(out), d=0.09, g=0.35, k=3)                   # stenen kamer: een paar korte echo's
    return eind(y[:int(3.4 * SR)], echo_d=0.06, g=0.1)

# ---------- Hornlet -> Impalar -> Kudoro (Normal -> Normal/Steel): dikdik, impala, kudu ----------
# Hornlet: de dikdik heet naar zijn alarmroep "zik-zik", een scherpe fluit door de neus. Impala: de bok in de bronst
# snuift en grommend 'brult' in reeksen. Kudu: een van de luidste blaffen van alle antilopen; van kudu-hoorns wordt
# een blaashoorn gemaakt. Lijnmotief: twee korte roepjes en een derde die anders is.
def neusfluit(L, f0, f1, nasaal=0.5):
    """Zik: scherpe fluit door de neus (bijna sinus met een zoemend neuzig randje), schiet omhoog."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.3, f1), (1, f1 * 0.94)], n)
    ph = phase(f)
    x = np.sin(ph) + 0.25 * np.sin(2 * ph) + nasaal * np.sin(ph) * np.sin(2 * np.pi * 95 * t)
    x += 0.25 * lowpass(rng.normal(0, 1, n), 4000) * np.exp(-t / 0.012)   # de 'z/k' van de aanzet
    return norm(lowpass(x, 5000)) * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], n)

def tink(f=2300, L=0.15):
    n = int(L * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 1.51 * t)) * np.exp(-t / 0.04)

def hornlet():
    # nieuwsgierig: "zik-zik... zii?" twee korte neusfluitjes, dan een vragend langer, en een tikje van de speerpunt
    L = 0.85; out = leeg(L)
    place(out, 0.9 * neusfluit(0.08, 1300, 1900), 0.0)
    place(out, 0.9 * neusfluit(0.08, 1350, 2000), 0.13)
    n = int(0.3 * SR); f = curve([(0, 1250), (0.5, 1400), (1, 1900)], n)        # vragend omhoog aan het eind
    zv = np.sin(phase(f)) + 0.25 * np.sin(2 * phase(f)) + 0.45 * np.sin(phase(f)) * np.sin(2 * np.pi * 95 * np.arange(n) / SR)
    place(out, norm(lowpass(zv, 5000)) * env([(0, 0), (0.1, 1), (0.8, 0.9), (1, 0)], n), 0.36)
    place(out, 0.25 * tink(2400), 0.66)
    return eind(out, echo_d=0.05, g=0.12)

def snuifgrom(L, pts, snuif=0.35, drive=1.8):
    """Impalabok: een gesnoven grom (ruis door de neus + lage raspende toon die meeklopt)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n)
    am = 0.45 + 0.55 * np.abs(np.sin(np.pi * 26 * t))
    x = (bl_saw(phase(f), f) + 0.6 * bl_sq(phase(f * 0.5), f * 0.5, kmax=15)) * am
    x = reso_stabiel(x, np.full(n, 650.0), q=2.5) + 0.5 * lowpass(x, 500)
    s = lowpass(reso_stabiel(rng.normal(0, 1, n), curve([(0, 1800), (1, 1200)], n), q=4), 2600)
    x = norm(x) + snuif * norm(s) * env([(0, 1), (0.4, 0.5), (1, 0.2)], n)
    return norm(lowpass(np.tanh(drive * norm(x)), 4500)) * env([(0, 0), (0.07, 1), (0.75, 0.85), (1, 0)], n)

def shing(L=0.45, f=1500):
    """Gepolijst staal: een heldere, lange schraap-glans langs de hoorn (inharmonisch, glijdt iets omhoog)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = 0
    for r, a, d in ((1, 1, 0.25), (1.47, 0.6, 0.18), (2.09, 0.4, 0.12), (2.73, 0.25, 0.08)):
        fr = f * r * (1 + 0.02 * t / L)
        if f * r * 1.04 < 6000:
            x = x + a * np.sin(phase(np.full(n, fr))) * np.exp(-t / d)
    return norm(x + 0.3 * burst(L, 2500, 5500, 0.03)) * np.minimum(1, t / 0.01)

def impalar():
    # stoïcijns: Hornlets "zik-zik-zii" wordt drie gelijke, zware snuifgrommen op een vaste tel, de laatste lang en
    # dalend (geen vraag meer); de stalen hoorns glanzen erdoor
    L = 1.55; out = leeg(L)
    place(out, snuifgrom(0.18, [(0, 150), (1, 135)]), 0.0)
    place(out, snuifgrom(0.18, [(0, 155), (1, 138)]), 0.3)
    place(out, 0.45 * shing(0.5, 1500), 0.52)
    place(out, snuifgrom(0.75, [(0, 165), (0.3, 150), (1, 105)], snuif=0.25), 0.6)
    return eind(out, echo_d=0.06, g=0.15)

def blaf(L, f0, f1, drive=2.8):
    """Kudu: één harde, diepe blaf (korte explosieve aanzet, open klank die snel dichtgaat)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.25, f0 * 1.15), (1, f1)], n)
    x = bl_saw(phase(f), f) + 0.7 * bl_sq(phase(f * 0.5), f * 0.5, kmax=15)
    x = reso_stabiel(x, curve([(0, 700), (0.2, 1500), (1, 500)], n), q=2.2) + 0.4 * x
    x = norm(x) + 0.5 * burst(L, 300, 3500, 0.02)
    return vervorm(x, drive, 4500) * env([(0, 0), (0.04, 1), (0.4, 0.7), (1, 0)], n)

def kuduhoorn(L, pts):
    """Blaashoorn van kudu-hoorn: koperachtig (zaag), filter gaat open met de aanblaas, warm en rond, één glijdende lijn."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.005 * np.sin(2 * np.pi * 5 * t) * np.minimum(1, t / 0.4))
    x = bl_saw(phase(f), f) + 0.5 * bl_saw(phase(f * 1.004), f * 1.004)
    open_ = curve([(0, 400), (0.12, 2200), (0.7, 1800), (1, 700)], n)
    x = reso_stabiel(x, open_, q=1.4) + 0.3 * lowpass(x, 800)
    return norm(lowpass(np.tanh(1.5 * norm(x)), 4500))

def goudglans(L, aantal=5):
    out = leeg(L)
    for i in range(aantal):
        place(out, 0.5 * fonkel(rng.uniform(2200, 3200), 0.25), rng.uniform(0.1, L - 0.3))
    return out

def kudoro():
    # koninklijk en kalm: één diepe blaf (het lijnmotief in één klap), dan blaast hij zijn eigen hoorn: één lange,
    # glijdende hoorntoon omhoog, houden en waardig omlaag; de spiegelende hoorns glanzen goud
    L = 2.5; out = leeg(L)
    place(out, blaf(0.32, 130, 95), 0.0)
    h = kuduhoorn(1.85, [(0, 150), (0.15, 196), (0.65, 205), (1, 147)])
    place(out, 0.95 * h * env([(0, 0), (0.1, 1), (0.75, 0.9), (1, 0)], len(h)), 0.42)
    place(out, 0.3 * goudglans(1.6), 0.6)
    return eind(ruimtegalm(norm(out), d=0.11, g=0.25, k=2), echo_d=0.06, g=0.1)

SOORTEN = [('stellet', stellet), ('supernyx', supernyx), ('singulord', singulord),
           ('capybarrel', capybarrel), ('capykart', capykart), ('huacasa', huacasa),
           ('hornlet', hornlet), ('impalar', impalar), ('kudoro', kudoro)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch8/r1')
