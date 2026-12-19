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


# =====================================================================================================================
# Ronde 2 (19 dec). Jordi over r1: "stellet lijn veel te generiek, dezelfde soort cry die je elke keer probeert te
# doen, moet veel meer een soort van creepy outerspace dragon zijn, super saaie cries, capybarrel moet eigenlijk klinken
# als een hulpeloze capybara die alleen maar kan rollen. Capykart is geluid van wat vallende toyblocks en dan moet die
# eigenlijk heel snel wegrijden alsof die in een mario kart oid zit en snel een mushroom krijgt. Huacasa moet lange cry,
# dikke 3 sec van een soort feestig deuntje met andes instrumenten. Impalar en Kudoro klinken totaal niet als hun
# diersoorten". Hornlet = r1.
# =====================================================================================================================
from fu_cries_batch6 import doppler, bijsnijden
import struct

def pulstrein(L, rate_pts, jitter=0.15, breed=0.0012):
    """Losse stembandklikjes (vocal fry / doodsrochel): rate in Hz per moment, onregelmatig, elk klikje een korte puls."""
    n = int(L * SR); out = np.zeros(n)
    rate = curve(rate_pts, n); t = 0.0
    k = max(1, int(breed * SR)); vorm = np.hanning(2 * k + 1)
    while t < L:
        i = int(t * SR)
        if i >= n: break
        j = min(n, i + len(vorm)); out[i:j] += vorm[:j - i] * rng.uniform(0.6, 1.0)
        t += (1 / rate[i]) * (1 + jitter * rng.uniform(-1, 1))
    return out

def rochel(L, rate_pts, formanten=((500, 4), (1300, 5), (2600, 6)), drive=2.0):
    """Creepy: krakende keelrochel 'kkkkrrrr' (de klikjes door een paar vaste resonanties van een vreemde keel)."""
    p = pulstrein(L, rate_pts)
    x = sum(reso_stabiel(p, np.full(len(p), float(f)), q=q) * (1 / (1 + 0.5 * j)) for j, (f, q) in enumerate(formanten))
    return vervorm(norm(x) + 0.3 * norm(p), drive, 5000)

def kras(L, pts, index=3.0, ratio=1.414, drive=3.0):
    """Buitenaardse krijs: FM op een scheve verhouding (vals, metalig), trillende toon, hard vervormd zonder terugvouwen."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.03 * norm(lowpass(rng.normal(0, 1, n), 40)))
    x = np.sin(phase(f) + index * np.sin(phase(f * ratio)))
    return vervorm(x, drive, 4800)

def vals_cluster(L, f, pts_buig=((0, 1.0), (1, 0.9)), stemmen=(1, 1.06, 1.414, 1.5)):
    """Glazen dissonant akkoord (kleine secunde + tritonus) dat langzaam omlaag zakt: onbehaaglijk."""
    n = int(L * SR); t = np.arange(n) / SR
    b = curve(list(pts_buig), n); x = 0
    for r in stemmen:
        ph = phase(f * r * b) + rng.uniform(0, 6)
        x = x + np.sin(ph) + 0.25 * np.sin(2 * ph)
    return norm(x) * (1 + 0.25 * np.sin(2 * np.pi * 5.3 * t))

def stotter(x, grein=0.035, kans=0.5):
    """Signaal uit de diepe ruimte: stukjes worden herhaald of overgeslagen (glitch), op vaste korrels."""
    g = int(grein * SR); out = []; i = 0
    while i < len(x):
        stuk = x[i:i + g]
        r = rng.random()
        if r < kans * 0.6: out += [stuk, stuk]
        elif r < kans: out += [stuk[::-1]]
        else: out += [stuk]
        i += g
    y = np.concatenate(out); f = 40
    return y

def shepard(L, richting=-1, snelheid=0.5, f_lo=40, oct=6):
    """Shepard-toon: een eindeloos vallende toon (steeds lager, maar komt nooit aan) = vallen in het zwarte gat."""
    n = int(L * SR); t = np.arange(n) / SR; x = 0
    for k in range(oct):
        pos = (k + richting * snelheid * t) % oct
        f = f_lo * 2 ** pos
        a = np.sin(np.pi * pos / oct) ** 2
        x = x + a * np.sin(phase(f))
    return norm(x)

def stellet2():
    # klein maar griezelig: een vals glazen akkoord zwelt aan en zakt, dan een hoog krakend gekwetter "kkkrrriik"
    # dat vragend omhoog krast, het signaal hapert (glitch) en een vals fonkeltje valt weg
    L = 1.3; out = leeg(L)
    place(out, 0.35 * vals_cluster(1.1, 1500, ((0, 1.0), (1, 0.86))) * env([(0, 0), (0.25, 1), (0.7, 0.6), (1, 0)], int(1.1 * SR)), 0.0)
    r = rochel(0.4, [(0, 25), (0.6, 70), (1, 110)], formanten=((900, 4), (2100, 6), (3300, 7)))
    place(out, 0.8 * r * env([(0, 0), (0.1, 1), (1, 0.8)], len(r)), 0.15)
    k = kras(0.3, [(0, 900), (0.6, 1500), (1, 1700)], index=2.0, drive=2.2)
    place(out, 0.75 * stotter(k * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], len(k)), 0.03, 0.5), 0.52)
    place(out, 0.3 * fonkel(2900, 0.35) * np.linspace(1, 0.6, int(0.35 * SR)), 0.88)
    return eind(ruimtegalm(norm(out), d=0.11, g=0.35, k=4), echo_d=0.05, g=0.1)

def supernyx2():
    # de rochel begint traag (losse klikjes) en versnelt tot een gillende buitenaardse krijs die hapert en uiteenspat;
    # na de klap zakt een vals akkoord eindeloos weg
    L = 2.7; out = leeg(L)
    r = rochel(0.7, [(0, 8), (0.6, 30), (1, 90)], formanten=((450, 4), (1100, 5), (2400, 6)), drive=2.5)
    place(out, 0.9 * r * env([(0, 0.4), (0.8, 1), (1, 1)], len(r)), 0.0)
    k = kras(0.85, [(0, 500), (0.3, 1150), (0.7, 950), (1, 1250)], index=3.5, drive=3.2)
    k = k * env([(0, 0), (0.08, 1), (0.85, 0.9), (1, 0.5)], len(k))
    place(out, 1.0 * stotter(k, 0.04, 0.45), 0.65)
    place(out, 0.55 * explosie(0.8), 1.55)
    v = vals_cluster(1.15, 700, ((0, 1.0), (1, 0.6)))
    place(out, 0.45 * v * env([(0, 0), (0.05, 1), (0.6, 0.5), (1, 0)], len(v)), 1.55)
    return eind(ruimtegalm(norm(out), d=0.13, g=0.4, k=4), echo_d=0.06, g=0.1)

def singulord2():
    # inademing (alles achterstevoren naar hem toe gezogen), dan een diepe, trage doodsrochel van een reus, met een
    # eindeloos vallende shepard-toon eronder en Supernyx' krijs ver weg, uitgerekt en omlaag getrokken;
    # de rochel valt uiteen in losse klikjes en is weg
    L = 3.6; out = leeg(L)
    k_ver = kras(0.9, [(0, 900), (1, 700)], index=3.0, drive=2.5)
    place(out, 0.5 * zuig(k_ver), 0.0)
    place(out, 0.4 * shepard(3.2, -1, 0.45, 35) * env([(0, 0), (0.15, 1), (0.85, 0.8), (1, 0)], int(3.2 * SR)), 0.3)
    r = rochel(2.3, [(0, 45), (0.3, 30), (0.7, 14), (1, 4)], formanten=((220, 5), (520, 5), (1100, 6)), drive=3.0)
    place(out, 1.0 * r * env([(0, 0), (0.05, 1), (0.75, 0.85), (1, 0.4)], len(r)), 0.85)
    kv = kras(1.3, [(0, 420), (1, 90)], index=2.5, drive=2.0)
    place(out, 0.35 * lowpass(kv, 2000) * env([(0, 0), (0.2, 1), (1, 0)], len(kv)), 1.2)
    return eind(out, echo_d=0.09, g=0.18)

# ---- Capybarrel / Capykart ----
def capypiep(L, pts):
    """Capibara: dun, hulpeloos piepje/fluitje (zaag met nasale resonantie, licht trillend)."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.02 * np.sin(2 * np.pi * 11 * t))
    x = bl_saw(phase(f), f, kmax=10)
    x = reso_stabiel(x, np.full(n, 1900.0), q=3) + 0.4 * lowpass(x, 1200)
    return norm(lowpass(x, 4500)) * env([(0, 0), (0.12, 1), (0.7, 0.8), (1, 0)], n)

def tonrol(L, rate_pts):
    """Een ton die rolt: rommel van hout over de grond en een doffe bonk telkens als de hoepel de grond raakt."""
    n = int(L * SR); out = np.zeros(n)
    out += 0.35 * norm(reso_stabiel(rng.normal(0, 1, n), np.full(n, 160.0), q=2))
    rate = curve(rate_pts, n); t = 0.0
    while t < L - 0.05:
        place(out, holhout(rng.uniform(150, 190), 0.12) * rng.uniform(0.7, 1.0), t)
        t += 1 / rate[int(t * SR)]
    return norm(out)

def capybarrel2():
    # hulpeloos: de ton rolt weg (bonk-bonk-bonk, steeds sneller de helling af) en de capibara piept zielig mee op elke
    # hobbel ("iep? iep! ieeep!"); dan klapt de ton ergens tegenaan en klinkt een klein zuchtpiepje
    L = 1.55; out = leeg(L)
    place(out, 1.0 * tonrol(1.15, [(0, 4), (1, 9)]) * env([(0, 0), (0.1, 1), (1, 1)], int(1.15 * SR)), 0.0)
    for tt, a, b in ((0.08, 900, 1150), (0.36, 1000, 1350), (0.62, 1100, 1500), (0.83, 1200, 1700)):
        place(out, 0.55 * capypiep(0.13, [(0, a), (0.4, b), (1, b * 0.9)]), tt)
    place(out, 0.6 * holhout(120, 0.3), 1.14)
    place(out, 0.6 * dreun(0.3, 60), 1.14)
    place(out, 0.6 * capypiep(0.28, [(0, 1100), (1, 780)]), 1.25)
    return eind(out, echo_d=0.05, g=0.12)

def tuimel():
    """De toy blocks vallen van de achterbak: klakken, stuiteren, het driehoekje als laatste, hoog en klein."""
    out = leeg(0.75)
    for tt, f, a in ((0.0, 420, 1), (0.09, 560, 0.9), (0.14, 470, 0.8), (0.24, 600, 0.8), (0.3, 520, 0.6),
                     (0.38, 640, 0.55), (0.43, 560, 0.4), (0.5, 900, 0.6), (0.56, 880, 0.35), (0.6, 900, 0.2)):
        place(out, a * holhout(f, 0.12), tt)
    return out

def boost(L=0.35):
    """Mushroom-boost: cartoonachtige 'vwoep' die razendsnel omhoog schiet (pulsgolf + blaas)."""
    n = int(L * SR)
    f = curve([(0, 200), (1, 1400)], n)
    x = bl_sq(phase(f), f) + 0.5 * bl_sq(phase(f * 1.5), f * 1.5)
    x = norm(lowpass(x, 4500)) + 0.4 * burst(L, 800, 4500, L / 2)
    return norm(x) * env([(0, 0), (0.1, 1), (0.8, 1), (1, 0)], n)

def kartmotor(L, pts):
    """Speelgoedkart op volle toeren: zoemend motortje (puls + zaag) met toeren die razendsnel stijgen."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(pts, n) * (1 + 0.01 * np.sin(2 * np.pi * 30 * t))
    x = bl_sq(phase(f), f) + 0.7 * bl_saw(phase(f * 2.01), f * 2.01)
    x = reso_stabiel(x, f * 4, q=2) + 0.5 * x
    return norm(lowpass(np.tanh(1.5 * norm(x)), 4500))

def capykart2():
    # blokjes vallen kletterend van de achterbak; dan pakt hij een mushroom: VWOEP, motortje gilt omhoog, een blije piep,
    # en hij scheurt rakelings langs je heen en is weg
    L = 2.4; out = leeg(L)
    place(out, 0.9 * tuimel(), 0.0)
    kart = leeg(1.6)
    place(kart, 0.9 * boost(), 0.0)
    place(kart, 0.8 * kartmotor(1.6, [(0, 160), (0.25, 420), (1, 520)]) * env([(0, 0), (0.15, 1), (1, 1)], int(1.6 * SR)), 0.12)
    place(kart, 0.6 * capypiep(0.22, [(0, 1100), (0.5, 1700), (1, 1600)]), 0.3)
    place(out, doppler(norm(kart), t_pass=0.75, v=60.0, d=2.5), 0.72)
    return eind(bijsnijden(out), echo_d=0.05, g=0.1)

# ---- Huacasa: feestelijk Andes-deuntje met onze eigen instrumenten (sound/direct_sound_samples/fu/) ----
def fu_sample(naam):
    b = open(os.path.join(os.path.dirname(__file__), '../../sound/direct_sound_samples/fu', naam + '.wav'), 'rb').read()
    i = 12; sr = None; data = None; loop = None
    while i < len(b) - 8:
        cid = b[i:i + 4]; sz = struct.unpack('<I', b[i + 4:i + 8])[0]; d = b[i + 8:i + 8 + sz]
        if cid == b'fmt ': sr = struct.unpack('<I', d[4:8])[0]; bits = struct.unpack('<H', d[14:16])[0]
        if cid == b'data':
            data = (np.frombuffer(d, np.uint8).astype(float) - 128) / 128 if bits == 8 else np.frombuffer(d, '<i2') / 32768
        if cid == b'smpl' and struct.unpack('<I', d[28:32])[0]:
            loop = struct.unpack('<II', d[44:52])
        i += 8 + sz + (sz & 1)
    return data, sr, loop

def instr(naam, key, f, dur, a=0.005, r=0.08, vol=1.0):
    """Eén noot: sample met grondtoon 'key' (MIDI) op toon f, met loop; lengte dur + r."""
    data, sr, loop = fu_sample(naam)
    n = int((dur + r) * SR)
    stap = sr / SR * f / (440 * 2 ** ((key - 69) / 12)) if key is not None else sr / SR
    pos = np.arange(n) * stap
    if loop:
        ls, le = loop; pos = np.where(pos >= le, ls + (pos - ls) % (le - ls), pos)
    geldig = pos < len(data) - 2
    pos = np.minimum(pos, len(data) - 2); i = pos.astype(int); fr = pos - i
    x = (data[i] * (1 - fr) + data[i + 1] * fr) * geldig
    t = np.arange(n) / SR
    return vol * x * np.clip(t / a, 0, 1) * np.where(t < dur, 1.0, np.clip(1 - (t - dur) / r, 0, 1))

def hz(m):
    return 440 * 2 ** ((m - 69) / 12)

def huacasa2():
    # dikke 3 s feest: huayno (2/4, lang-kort-kort) in E-mineur. De zampoña's spelen de melodie, de charango
    # rasgueert op elke tel, de bombo slaat de puls; aan het eind een bombo-roffel en een lange slotnoot
    bpm = 150; tel = 60 / bpm; z = tel / 2                     # z = achtste
    L = 3.3; out = leeg(L)
    E4, Fs4, G4, A4, B4, D5, E5 = 64, 66, 67, 69, 71, 74, 76
    mel = [(B4, 1), (A4, .5), (G4, .5), (E4, 1), (D5 - 12 + 0, .5), (E4, .5),          # maat 1-2 (achtsten)
           (G4, 1), (A4, .5), (B4, .5), (D5, 1), (B4, .5), (A4, .5),
           (B4, 1), (G4, .5), (E4, .5), (G4, .5), (Fs4, .5), (E4, 2.5)]
    t = 0.0
    for m, d in mel:
        naam, key = ('fu_zampona_79', 79) if m >= 72 else ('fu_zampona_67', 67)
        place(out, 0.9 * instr(naam, key, hz(m), d * z * 0.92, a=0.02, r=0.1), t)
        place(out, 0.35 * instr(naam, key, hz(m - 12 if m >= 67 else m + 12), d * z * 0.9, a=0.02, r=0.1), t)  # toyo/chuli
        t += d * z
    eind_t = t
    akk = {0: (52, 59, 64), 1: (55, 62, 67), 2: (52, 59, 64), 3: (50, 57, 62), 4: (52, 59, 64), 5: (52, 59, 64)}
    for b in range(int(eind_t / tel)):
        tb = b * tel
        place(out, 0.9 * instr('fu_bombo', None, 0, 0.35, r=0.05), tb if b % 2 == 0 else tb + z)
        place(out, 0.35 * instr('fu_bombo_aro', None, 0, 0.12, r=0.03), tb + z * 1.5)
        for k, off in enumerate((0, z, z * 1.5)):                                           # rasgueo lang-kort-kort
            place(out, (0.55 if k == 0 else 0.35) * instr('fu_charango_strum', 64, hz(akk[(b // 2) % 6][0] + 12), z * 0.5, r=0.06), tb + off)
    for k in range(6):                                                                     # roffel naar het slot
        place(out, (0.4 + 0.1 * k) * instr('fu_bombo', None, 0, 0.12, r=0.03), eind_t - 6 * z / 3 + k * z / 3)
    place(out, 1.0 * instr('fu_bombo', None, 0, 0.5, r=0.1), eind_t - 2.5 * z)
    place(out, 0.6 * instr('fu_charango_strum', 64, hz(64), 0.6, r=0.3), eind_t - 2.5 * z)
    return eind(out, echo_d=0.07, g=0.12)

# ---- Impalar / Kudoro: echte diergeluiden ----
def keelgrunt(L, f0, ruis=0.6, formanten=((550, 3), (1150, 4), (2400, 5)), drive=2.5):
    """Hoefdier: keelgeluid uit losse stembandstoten (ruw, onregelmatig) + adem, door de resonanties van een lange snuit."""
    n = int(L * SR)
    p = pulstrein(L, [(0, f0), (0.5, f0 * 1.08), (1, f0 * 0.85)], jitter=0.04, breed=0.002)
    a = lowpass(rng.normal(0, 1, n), 3500)
    x = norm(p) + ruis * norm(a)
    y = sum(reso_stabiel(x, np.full(n, float(f)), q=q) / (1 + 0.4 * j) for j, (f, q) in enumerate(formanten)) + 0.3 * lowpass(x, 300)
    return vervorm(norm(y), drive, 4500)

def snuif(L=0.22, luid=1.0):
    """Harde snuif door de neus (ademstoot, nasale resonantie), alarmgeluid van antilopen."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(rng.normal(0, 1, n), curve([(0, 1400), (1, 900)], n), q=2.5) + 0.4 * lowpass(rng.normal(0, 1, n), 600)
    return luid * norm(lowpass(x, 4500)) * np.minimum(1, t / 0.008) * np.exp(-t / (L / 3))

def impalar2():
    # impalabok in de bronst: een harde snuif, dan een reeks brullende keelgrommen die versnellen
    # ("HROH ... HROH .. HROH-HROH-HROH"), afgesloten met een lange, ratelende uitblaas-snuif
    L = 1.9; out = leeg(L)
    place(out, 0.9 * snuif(0.25), 0.0)
    for tt, d in ((0.28, 0.2), (0.58, 0.18), (0.82, 0.15), (1.0, 0.14), (1.16, 0.14)):
        g = keelgrunt(d, 85, ruis=0.18, drive=2.0)
        place(out, g * env([(0, 0), (0.1, 1), (0.6, 0.8), (1, 0)], len(g)), tt)
    r = keelgrunt(0.45, 35, ruis=0.5, formanten=((800, 3), (1500, 4), (2600, 5)), drive=1.8)
    place(out, 0.8 * r * env([(0, 0), (0.1, 1), (1, 0)], len(r)), 1.33)
    return eind(out, echo_d=0.06, g=0.12)

def kudoro2():
    # koedoe: twee keiharde, schorre blaffen ("BWAH!" ... "BWAH!") die over de savanne galmen, de tweede dieper;
    # dan blaast hij kalm en zwaar uit door de neus
    L = 2.1; out = leeg(L)
    for tt, f0, vol in ((0.0, 150, 1.0), (0.72, 125, 1.0)):
        b = keelgrunt(0.26, f0, ruis=0.3, formanten=((450, 2.5), (950, 3.5), (2300, 4)), drive=2.6)
        b = b * env([(0, 0), (0.03, 1), (0.25, 0.75), (1, 0)], len(b))
        place(out, vol * b, tt)
    place(out, 0.5 * snuif(0.5, 1.0), 1.45)
    return eind(ruimtegalm(norm(out), d=0.16, g=0.2, k=3), echo_d=0.08, g=0.12)

SOORTEN2 = [('stellet', stellet2), ('supernyx', supernyx2), ('singulord', singulord2),
            ('capybarrel', capybarrel2), ('capykart', capykart2), ('huacasa', huacasa2),
            ('impalar', impalar2), ('kudoro', kudoro2)]


# =====================================================================================================================
# Ronde 3 (19 dec). Jordi over r2: "stellet lijn beter, maar het is nog iets te zwakjes, net niet episch genoeg. Dit
# zijn draken die op extreme snelheden door de kosmos vliegen. Capykart klinkt nergens naar, totaal nog niet wat ik
# vroeg, je hoort totaal niet dat die als een kart wegrijdt. Huacasa iets meer andesfluitjes nog. Klinkt een impala
# echt zo zwaar?" Kudoro en Hornlet blijven (r2/r1).
# =====================================================================================================================
def sub(L, f_pts, drive=2.0):
    """Episch fundament: een zware, vervormde lage toon (grondtoon + octaaf) onder de draak."""
    n = int(L * SR)
    f = curve(f_pts, n); ph = phase(f)
    x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
    return norm(lowpass(np.tanh(drive * x), 900))

def raas(x, t_pass, v, d=2.0):
    """Op extreme snelheid langs de luisteraar: echte doppler (toon duikt) + bijsnijden."""
    return doppler(norm(x), t_pass=t_pass, v=v, d=d)

def warpstreep(L, f0, f1):
    """Ruimtedraak schiet voorbij: een vals cluster dat in één ruk van hoog naar laag duikt (lichtstreep als geluid)."""
    n = int(L * SR)
    return vals_cluster(L, f0, ((0, 1.0), (1, f1 / f0))) * env([(0, 0), (0.15, 1), (0.6, 0.7), (1, 0)], n)

def stellet3():
    # klein maar razendsnel: de krakende kwetter + krijs van r2 schiet als een komeet rakelings langs (doppler), met een
    # zware laag eronder; het valse akkoord trekt een lichtstreep achter hem aan
    L = 1.6; draak = leeg(L)
    r = rochel(0.45, [(0, 30), (0.6, 80), (1, 120)], formanten=((900, 4), (2100, 6), (3300, 7)))
    place(draak, 0.8 * r * env([(0, 0), (0.1, 1), (1, 0.8)], len(r)), 0.1)
    k = kras(0.5, [(0, 800), (0.5, 1500), (1, 1700)], index=2.5, drive=2.8)
    place(draak, 1.0 * stotter(k * env([(0, 0), (0.08, 1), (0.85, 0.9), (1, 0)], len(k)), 0.03, 0.4), 0.5)
    place(draak, 0.7 * sub(0.9, [(0, 110), (1, 150)]) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], int(0.9 * SR)), 0.15)
    out = leeg(2.0)
    place(out, raas(draak, t_pass=0.85, v=150.0, d=2.0), 0.0)
    place(out, 0.4 * warpstreep(0.9, 1800, 500), 0.7)
    return eind(bijsnijden(ruimtegalm(norm(out), d=0.11, g=0.35, k=4)), echo_d=0.05, g=0.1)

def supernyx3():
    # komt van ver aangeraasd: de rochel versnelt en zwelt aan terwijl hij nadert, de gillende krijs valt precies samen
    # met het passeren (toon duikt), achter hem barst hij uiteen; dikke laag eronder, het valse akkoord zakt weg
    L = 2.0; draak = leeg(L)
    r = rochel(0.9, [(0, 10), (0.6, 40), (1, 110)], formanten=((450, 4), (1100, 5), (2400, 6)), drive=2.8)
    place(draak, 0.9 * r * env([(0, 0.3), (0.8, 1), (1, 1)], len(r)), 0.0)
    k = kras(1.0, [(0, 550), (0.3, 1250), (0.7, 1050), (1, 1350)], index=3.5, drive=3.5)
    place(draak, 1.0 * stotter(k * env([(0, 0), (0.06, 1), (0.85, 0.95), (1, 0.4)], len(k)), 0.04, 0.4), 0.8)
    place(draak, 0.8 * sub(1.8, [(0, 55), (0.5, 75), (1, 90)]) * env([(0, 0), (0.3, 1), (1, 1)], int(1.8 * SR)), 0.0)
    out = leeg(3.3)
    place(out, raas(draak, t_pass=1.1, v=170.0, d=2.5), 0.0)
    place(out, 0.8 * explosie(1.0), 1.45)
    place(out, 0.5 * warpstreep(1.4, 900, 180), 1.45)
    return eind(bijsnijden(ruimtegalm(norm(out), d=0.13, g=0.4, k=4)), echo_d=0.06, g=0.1)

def singulord3():
    # een kolos die met enorme snelheid voorbijtrekt: de krijs wordt achterstevoren ingezogen, dan zwelt de diepe
    # doodsrochel aan op een zware laag en de vallende shepard-toon, en het hele zwarte gat dendert langs (doppler,
    # alles duikt omlaag); de rochel valt uiteen in losse klikjes in de verte
    L = 3.4; gat = leeg(L)
    r = rochel(2.6, [(0, 50), (0.3, 35), (0.7, 16), (1, 5)], formanten=((220, 5), (520, 5), (1100, 6)), drive=3.2)
    place(gat, 1.0 * r * env([(0, 0), (0.05, 1), (0.75, 0.9), (1, 0.4)], len(r)), 0.3)
    place(gat, 0.9 * sub(3.0, [(0, 45), (0.4, 60), (1, 38)], drive=2.5) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], int(3.0 * SR)), 0.2)
    place(gat, 0.35 * shepard(3.0, -1, 0.6, 35), 0.2)
    kv = kras(1.2, [(0, 600), (0.4, 900), (1, 300)], index=3.0, drive=3.0)
    place(gat, 0.6 * kv * env([(0, 0), (0.1, 1), (1, 0)], len(kv)), 0.9)
    out = leeg(4.0)
    place(out, 0.5 * zuig(kras(0.8, [(0, 900), (1, 700)], index=3.0, drive=2.5)), 0.0)
    place(out, raas(gat, t_pass=1.5, v=110.0, d=4.0), 0.45)
    return eind(bijsnijden(out), echo_d=0.09, g=0.18)

def kartmotor3(L, rpm_pts, drive=3.5):
    """Tweetakt-kartmotortje: elke ontsteking een knal door de uitlaat; toerental in Hz per moment (zoemend 'BRAAAP')."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve(rpm_pts, n)
    ph = phase(f)
    x = np.zeros(n)
    for k in range(1, 40):
        m = (k * f) < 5000
        if not m.any(): break
        x += np.where(m, np.sin(k * ph) / k ** 0.7, 0.0)
    x = x * (0.75 + 0.25 * np.sin(ph / 2))                         # tweetakt: om en om een iets zwakkere ontsteking
    x = reso_stabiel(x, np.full(n, 750.0), q=2.5) + reso_stabiel(x, f * 3, q=3) * 0.6 + 0.4 * x
    return vervorm(norm(x), drive, 5000)

def capykart3():
    # 1) blokjes kletteren van de achterbak; 2) het motortje slaat aan en blipt twee keer (brap! brap!);
    # 3) mushroom: VWOEP + vlamstoot, de toeren schieten omhoog, hij schakelt op (toeren zakken even, gieren weer op)
    # 4) en rijdt weg: toon en luidheid zakken weg in de verte (doppler van je af)
    L = 3.0; out = leeg(L)
    place(out, 0.8 * tuimel(), 0.0)
    for tt in (0.62, 0.86):
        b = kartmotor3(0.22, [(0, 45), (0.35, 110), (1, 55)])
        place(out, 0.75 * b * env([(0, 0), (0.05, 1), (0.7, 0.7), (1, 0)], len(b)), tt)
    rit = kartmotor3(1.9, [(0, 60), (0.12, 150), (0.4, 205), (0.48, 140), (0.8, 215), (1, 225)])
    rit = rit * env([(0, 0), (0.03, 1), (1, 1)], len(rit))
    weg = doppler(rit, t_pass=0.05, v=45.0, d=1.0)                  # van je af: zakt en dooft
    place(out, 1.0 * weg, 1.12)
    place(out, 0.8 * boost(0.3), 1.1)
    place(out, 0.5 * burst(0.35, 300, 3000, 0.12), 1.12)            # vlamstoot uit de uitlaat
    return eind(bijsnijden(out), echo_d=0.05, g=0.1)

def huacasa3():
    # huacasa2 met meer fluitjes: een quena-loopje als aanloop, een tweede zampoña-stem in tertsen boven de melodie,
    # zampoña-hoquetus (achtsten, ira/arca om en om) eronder, charango iets zachter, quena-triller aan het slot
    bpm = 150; tel = 60 / bpm; z = tel / 2
    voor = 0.28
    L = 3.6; out = leeg(L)
    E4, Fs4, G4, A4, B4, D5, E5 = 64, 66, 67, 69, 71, 74, 76
    for k, m in enumerate((76, 79, 81, 83)):                                                  # quena-aanloop omhoog
        place(out, 0.6 * instr('fu_quena_81', 81, hz(m), 0.06, a=0.01, r=0.04), k * 0.065)
    mel = [(B4, 1), (A4, .5), (G4, .5), (E4, 1), (D5 - 12, .5), (E4, .5),
           (G4, 1), (A4, .5), (B4, .5), (D5, 1), (B4, .5), (A4, .5),
           (B4, 1), (G4, .5), (E4, .5), (G4, .5), (Fs4, .5), (E4, 2.5)]
    terts = {64: 67, 62: 66, 66: 69, 67: 71, 69: 72, 71: 74, 74: 78, 76: 79}
    t = voor
    for m, d in mel:
        naam, key = ('fu_zampona_79', 79) if m >= 72 else ('fu_zampona_67', 67)
        place(out, 0.85 * instr(naam, key, hz(m), d * z * 0.92, a=0.02, r=0.1), t)
        place(out, 0.3 * instr(naam, key, hz(m - 12 if m >= 67 else m + 12), d * z * 0.9, a=0.02, r=0.1), t)
        m2 = terts.get(m, m + 3) + 12
        place(out, 0.4 * instr('fu_quena_81', 81, hz(m2), d * z * 0.9, a=0.02, r=0.08), t)   # tweede fluit in tertsen
        t += d * z
    eind_t = t
    akk = {0: (52, 59, 64), 1: (55, 62, 67), 2: (52, 59, 64), 3: (50, 57, 62), 4: (52, 59, 64), 5: (52, 59, 64)}
    for b in range(int((eind_t - voor) / tel)):
        tb = voor + b * tel; ak = akk[(b // 2) % 6]
        place(out, 0.9 * instr('fu_bombo', None, 0, 0.35, r=0.05), tb if b % 2 == 0 else tb + z)
        place(out, 0.3 * instr('fu_bombo_aro', None, 0, 0.12, r=0.03), tb + z * 1.5)
        for k, off in enumerate((0, z, z * 1.5)):
            place(out, (0.35 if k == 0 else 0.22) * instr('fu_charango_strum', 64, hz(ak[0] + 12), z * 0.5, r=0.06), tb + off)
        for k in range(4):                                                                     # hoquetus: 16en
            nt = (ak[1] + 12, ak[2] + 12, ak[0] + 24, ak[2] + 12)[k]
            place(out, 0.22 * instr('fu_zampona_79', 79, hz(nt), z / 2 * 0.8, a=0.01, r=0.04), tb + k * z / 2)
    for k in range(10):                                                                        # quena-triller op het slot
        place(out, 0.45 * instr('fu_quena_81', 81, hz(88 if k % 2 == 0 else 86), 0.045, a=0.005, r=0.02), eind_t - 2.5 * z + k * 0.05)
    for k in range(6):
        place(out, (0.4 + 0.1 * k) * instr('fu_bombo', None, 0, 0.12, r=0.03), eind_t - 6 * z / 3 + k * z / 3)
    place(out, 1.0 * instr('fu_bombo', None, 0, 0.5, r=0.1), eind_t - 2.5 * z)
    place(out, 0.45 * instr('fu_charango_strum', 64, hz(64), 0.6, r=0.3), eind_t - 2.5 * z)
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

def impalar3():
    # lichter: een impala weegt ±50 kg, geen stier. Zelfde verloop als r2 (snuif, versnellende grommen, uitblaas-snuif),
    # maar de grommen ruim een octaaf hoger, korter en met hogere snuitresonanties: een raspend, blaffend 'rho'
    L = 1.7; out = leeg(L)
    place(out, 0.9 * snuif(0.2), 0.0)
    for tt, d in ((0.24, 0.15), (0.48, 0.13), (0.68, 0.11), (0.83, 0.1), (0.96, 0.1)):
        g = keelgrunt(d, 190, ruis=0.25, formanten=((750, 3), (1600, 4), (2900, 5)), drive=2.2)
        place(out, g * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], len(g)), tt)
    r = keelgrunt(0.35, 60, ruis=0.5, formanten=((900, 3), (1800, 4), (3000, 5)), drive=1.8)
    place(out, 0.75 * r * env([(0, 0), (0.1, 1), (1, 0)], len(r)), 1.1)
    return eind(out, echo_d=0.06, g=0.12)

SOORTEN3 = [('stellet', stellet3), ('supernyx', supernyx3), ('singulord', singulord3),
            ('capykart', capykart3), ('huacasa', huacasa3), ('impalar', impalar3)]


# =====================================================================================================================
# Ronde 4 (19 dec). Jordi over r3: "stellet lijn klinkt nog steeds te lief en niet buitenaards genoeg. Capykart bijna,
# maar mag nog iets meer als een echte kart klinken ipv een synth die een kart nadoet, huacasa nog iets meer van steen
# klinkend, impalar goed".
# =====================================================================================================================
def kam(x, d, fb):
    """Kamfilter met terugkoppeling (vertraging d in s): laat het geluid metalig, onaards naklinken."""
    k = max(1, int(d * SR)); y = x.astype(float).copy()
    for i in range(k, len(y)):
        y[i] += fb * y[i - k]
    return y

def buitenaards(x, delays=(0.0031, 0.0047, 0.0073), fb=0.72, ring=263.0, mix=0.55):
    """Niet van hier: drie kamfilters op scheve vertragingen (metalige, onharmonische resonantie) + ringmodulatie op
    een vaste toon die niets met de stem te maken heeft. Geen zoete sinussen of fonkels."""
    y = sum(kam(x, d, fb) for d in delays)
    y = norm(lowpass(y, 5000))
    t = np.arange(len(y)) / SR
    return norm((1 - mix) * y + mix * y * np.sin(2 * np.pi * ring * t))

def stellet4():
    L = 1.6; draak = leeg(L)
    r = rochel(0.5, [(0, 25), (0.6, 70), (1, 100)], formanten=((700, 4), (1700, 6), (2900, 7)))
    place(draak, 0.9 * r * env([(0, 0), (0.1, 1), (1, 0.8)], len(r)), 0.05)
    k = kras(0.55, [(0, 600), (0.5, 1000), (1, 820)], index=4.0, ratio=1.73, drive=3.5)
    place(draak, 1.0 * stotter(k * env([(0, 0), (0.08, 1), (0.85, 0.9), (1, 0)], len(k)), 0.03, 0.45), 0.5)
    draak = buitenaards(draak, ring=311.0)
    place(draak, 0.8 * sub(1.0, [(0, 95), (1, 130)], drive=3.0) * env([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], int(1.0 * SR)), 0.1)
    out = leeg(2.0)
    place(out, raas(draak, t_pass=0.85, v=150.0, d=2.0), 0.0)
    na = kras(0.7, [(0, 520), (1, 260)], index=4.0, ratio=1.73, drive=3.0)       # de krijs sterft metalig weg in de verte
    place(out, 0.35 * buitenaards(na * env([(0, 0), (0.1, 1), (1, 0)], len(na)), ring=311.0), 0.62)
    return eind(bijsnijden(ruimtegalm(norm(out), d=0.1, g=0.3, k=3)), echo_d=0.05, g=0.12)

def supernyx4():
    L = 2.0; draak = leeg(L)
    r = rochel(0.9, [(0, 10), (0.6, 40), (1, 100)], formanten=((400, 4), (1000, 5), (2200, 6)), drive=3.0)
    place(draak, 0.9 * r * env([(0, 0.3), (0.8, 1), (1, 1)], len(r)), 0.0)
    k = kras(1.0, [(0, 420), (0.3, 900), (0.7, 760), (1, 980)], index=5.0, ratio=1.73, drive=4.0)
    place(draak, 1.0 * stotter(k * env([(0, 0), (0.06, 1), (0.85, 0.95), (1, 0.4)], len(k)), 0.04, 0.45), 0.8)
    draak = buitenaards(draak, ring=197.0)
    place(draak, 0.9 * sub(1.8, [(0, 50), (0.5, 70), (1, 85)], drive=3.0) * env([(0, 0), (0.3, 1), (1, 1)], int(1.8 * SR)), 0.0)
    out = leeg(3.2)
    place(out, raas(draak, t_pass=1.1, v=170.0, d=2.5), 0.0)
    place(out, 0.8 * explosie(1.0), 1.45)
    na = kras(1.2, [(0, 500), (1, 120)], index=4.0, ratio=1.73, drive=3.0)       # na de klap: de krijs zakt weg, door het metaal
    place(out, 0.45 * buitenaards(na * env([(0, 0), (0.1, 1), (1, 0)], len(na)), ring=151.0), 1.5)
    return eind(bijsnijden(out), echo_d=0.06, g=0.12)

def singulord4():
    L = 3.4; gat = leeg(L)
    r = rochel(2.6, [(0, 45), (0.3, 30), (0.7, 14), (1, 5)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(gat, 1.0 * r * env([(0, 0), (0.05, 1), (0.75, 0.9), (1, 0.4)], len(r)), 0.3)
    kv = kras(1.3, [(0, 480), (0.4, 700), (1, 220)], index=5.0, ratio=1.73, drive=3.5)
    place(gat, 0.7 * kv * env([(0, 0), (0.1, 1), (1, 0)], len(kv)), 0.9)
    gat = buitenaards(gat, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    place(gat, 0.9 * sub(3.0, [(0, 40), (0.4, 55), (1, 34)], drive=3.0) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], int(3.0 * SR)), 0.2)
    place(gat, 0.3 * shepard(3.0, -1, 0.6, 35), 0.2)
    out = leeg(4.0)
    place(out, 0.5 * zuig(buitenaards(kras(0.8, [(0, 700), (1, 500)], index=4.0, ratio=1.73, drive=3.0), ring=89.0)), 0.0)
    place(out, raas(gat, t_pass=1.5, v=110.0, d=4.0), 0.45)
    return eind(bijsnijden(out), echo_d=0.09, g=0.18)

# ---- Capykart: een echt motortje, fysiek opgebouwd ----
def motor_echt(L, rpm_pts, uitlaat=0.0032, ruw=0.25):
    """Verbrandingsmotor: elke ontsteking een knalletje (ruisstoot + doffe plof), net niet regelmatig in tijd en
    kracht; door een uitlaatpijp (kamfilter) en het blik van het karretje (resonanties); plus mechanisch geratel."""
    n = int(L * SR)
    p = np.zeros(n); rate = curve(rpm_pts, n); t = 0.0
    while t < L:
        i = int(t * SR)
        if i >= n: break
        p[i] += rng.uniform(0.6, 1.0) * (0.3 if rng.random() < 0.04 else 1.0)   # af en toe een mislukte ontsteking
        t += (1 / rate[i]) * (1 + 0.04 * rng.uniform(-1, 1))
    m = int(0.012 * SR); s = np.arange(m) / SR
    plof = (rng.normal(0, 1, m) * np.exp(-s / 0.0025) + 1.5 * np.sin(2 * np.pi * 120 * s) * np.exp(-s / 0.005))
    x = np.convolve(p, plof)[:n]
    x = kam(x, uitlaat, 0.55)
    x = reso_stabiel(x, np.full(n, 420.0), q=2) + 0.6 * reso_stabiel(x, np.full(n, 1300.0), q=3) + 0.5 * x
    rammel = lowpass(rng.normal(0, 1, n), 4500) * (0.5 + 0.5 * np.sin(phase(rate * 2)) > 0.9)
    x = norm(x) + ruw * norm(rammel + 1e-9)
    return vervorm(norm(x), 2.2, 5000)

def terugslag(L=0.08):
    """Backfire: harde knal uit de uitlaat."""
    n = int(L * SR); s = np.arange(n) / SR
    return norm(rng.normal(0, 1, n) * np.exp(-s / 0.008) + 2 * np.sin(2 * np.pi * 80 * s) * np.exp(-s / 0.02))

def capykart4():
    # blokjes; motor slaat aan en blipt twee keer (met een backfire); boost (vwoep + twee knallen uit de uitlaat), toeren
    # omhoog, schakelen, wegrijden (doppler van je af)
    L = 3.1; out = leeg(L)
    place(out, 0.8 * tuimel(), 0.0)
    for tt in (0.62, 0.88):
        b = motor_echt(0.24, [(0, 30), (0.35, 95), (1, 40)])
        place(out, 0.8 * b * env([(0, 0), (0.05, 1), (0.7, 0.7), (1, 0)], len(b)), tt)
    place(out, 0.6 * terugslag(), 1.1)
    rit = motor_echt(1.9, [(0, 45), (0.12, 130), (0.4, 180), (0.47, 115), (0.8, 190), (1, 200)])
    rit = rit * env([(0, 0), (0.03, 1), (1, 1)], len(rit))
    place(out, 1.0 * doppler(rit, t_pass=0.05, v=45.0, d=1.0), 1.15)
    place(out, 0.55 * boost(0.3), 1.12)
    for tt in (1.16, 1.24):
        place(out, 0.7 * terugslag(), tt)
    return eind(bijsnijden(out), echo_d=0.05, g=0.1)

# ---- Huacasa: feest, maar van steen ----
def steenklak(f=1100, L=0.07):
    """Twee stenen tegen elkaar: hard, droog, kort (geen hout)."""
    n = int(L * SR); s = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * s) * np.exp(-s / d) for r, a, d in ((1, 1, 0.012), (1.71, 0.7, 0.008), (2.63, 0.5, 0.005)) if f * r < 6000)
    return norm(x + 0.8 * burst(L, 1500, 5000, 0.004))

def grind(L, dichtheid=60):
    """Gruis: steentjes die rollen en ritselen."""
    out = leeg(L)
    for _ in range(int(dichtheid * L)):
        place(out, rng.uniform(0.1, 0.4) * steenklak(rng.uniform(1500, 3500), 0.03), rng.uniform(0, L - 0.03))
    return out

def huacasa4():
    # de stenen deur schuurt open onder het quena-loopje, en het feest wordt in steen gespeeld: zware steendreun op de
    # bombo-tel, stenen klakken in plaats van de rand van de bombo, gruis ritselt bij elke slag; alles galmt hol
    # in de stenen kamers; aan het slot zakt de tempel met een diepe dreun neer
    x = huacasa3()
    bpm = 150; tel = 60 / bpm; z = tel / 2; voor = 0.28
    L = len(x) / SR + 0.3; out = leeg(L)
    place(out, 0.85 * x, 0.0)
    place(out, 0.55 * steenschuur(0.6, pts=((0, 0), (0.3, 1), (0.8, 0.7), (1, 0))), 0.0)
    for b in range(int((len(x) / SR - voor - 0.6) / tel)):
        tb = voor + b * tel
        place(out, 0.6 * dreun(0.3, 55), tb if b % 2 == 0 else tb + z)
        place(out, 0.4 * steenklak(rng.uniform(900, 1200)), tb + z * 1.5)
        place(out, 0.25 * steenklak(rng.uniform(1300, 1600)), tb + z)
        place(out, 0.15 * grind(0.15, 80), tb)
    place(out, 1.0 * dreun(0.6, 38), len(x) / SR - 0.55)
    place(out, 0.3 * grind(0.5, 60), len(x) / SR - 0.5)
    y = ruimtegalm(norm(out), d=0.07, g=0.3, k=3)
    return eind(bijsnijden(y), echo_d=0.05, g=0.1)

SOORTEN4 = [('stellet', stellet4), ('supernyx', supernyx4), ('singulord', singulord4),
            ('capykart', capykart4), ('huacasa', huacasa4)]


# Ronde 5 (19 dec). Jordi over r4: "stellet lijn goed, singulord mag nog terugkomen aan het eind, alsof die door zwarte
# gaten heen reist zelf, de rest goed". Moet korter blijven dan Cosmodome (5,19 s).
def singulord5():
    # r4: ingezogen krijs, de kolos dendert langs en verdwijnt; dan klapt de ruimte dicht (alles achterstevoren
    # ingezogen door zijn eigen zwarte gat) en schiet hij er aan de andere kant weer uit: rochel en krijs razen
    # opnieuw langs, sneller en dichterbij, en slaan dicht met een zware dreun
    a = singulord4()
    a = a[:int(2.7 * SR)] * env([(0, 1), (0.8, 1), (1, 0.3)], int(2.7 * SR))
    terug = leeg(1.4)
    r = rochel(1.0, [(0, 30), (0.5, 60), (1, 25)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.1, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.7, [(0, 600), (0.5, 850), (1, 400)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.8 * k * env([(0, 0), (0.1, 1), (1, 0)], len(k)), 0.25)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    place(terug, 0.9 * sub(1.2, [(0, 70), (1, 40)], drive=3.0) * env([(0, 0), (0.2, 1), (1, 0)], int(1.2 * SR)), 0.1)
    out = leeg(4.9)
    place(out, a, 0.0)
    place(out, 0.9 * zuig(norm(a[int(1.5 * SR):int(2.4 * SR)])), 2.2)           # wormgat: het einde achterstevoren ingezogen
    place(out, 1.0 * raas(terug, t_pass=0.75, v=140.0, d=1.5), 2.95)
    place(out, 0.7 * dreun(0.45, 40), 4.1)
    return eind(bijsnijden(out[:int(4.9 * SR)]), echo_d=0.08, g=0.15)

SOORTEN5 = [('singulord', singulord5)]


# Ronde 6 (19 dec). Jordi over Singulord r5: "het mag nog iets meer klinken als het king crimson geluidseffect uit
# jojos bizarre adventure als je die kent". Uit het geheugen (niet gemeten): galm die achterstevoren aanzwelt, zwiepend
# faserend metaal, de toon vervormt alsof een band vertraagt, en dan een harde knip naar stilte (de tijdsprong).
def flanger(x, d_pts, fb=0.6):
    """Zwiepend metaal: het geluid plus een kopie met een korte, bewegende vertraging (1-9 ms)."""
    n = len(x); d = curve(d_pts, n) * SR
    idx = np.arange(n) - d
    y = x + fb * np.interp(idx, np.arange(n), x, left=0.0)
    return norm(y + 0.5 * fb * np.interp(idx - d, np.arange(n), y, left=0.0))

def bandrem(x, snel_pts):
    """Bandvertraging: afspeelsnelheid per moment (1 = normaal, < 1 = lager en trager, zoals een band die afremt)."""
    n = len(x); sp = curve(snel_pts, n * 2)
    pos = np.cumsum(sp); pos = pos[pos < n - 1]
    return np.interp(pos, np.arange(n), x)

def omgekeerde_galm(x, d=0.05, g=0.75, k=12):
    """Galm achterstevoren: zwelt aan in plaats van uit te sterven."""
    return norm(ruimtegalm(norm(x)[::-1], d=d, g=g, k=k)[::-1])

def tijdsprong(bron, L=1.1):
    """King Crimson-achtig: aanzwellende omgekeerde galm + diepe omgekeerde dreun, gezwiept door een flanger,
    de band remt af (toon zakt en vervormt), en dan een harde knip."""
    n = int(L * SR)
    x = omgekeerde_galm(bron)[-n:]
    x = np.concatenate([np.zeros(max(0, n - len(x))), x])
    dl = min(0.6, 0.8 * L); dr = dreun(dl, 45)[::-1]
    x = x + 0.8 * np.concatenate([np.zeros(n - len(dr)), dr])
    x = flanger(norm(x), [(0, 0.009), (0.5, 0.002), (0.8, 0.007), (1, 0.001)], fb=0.7)
    y = bandrem(x, [(0, 1.0), (0.6, 0.85), (1, 0.45)])
    y = vervorm(norm(y), 2.0, 4500) * env([(0, 0), (0.25, 0.5), (0.6, 0.75), (0.93, 1), (1, 1)], len(y))
    f = int(0.004 * SR); y[-f:] *= np.linspace(1, 0, f)          # harde knip
    return y

def singulord6():
    # r5, maar het wormgat wordt een tijdsprong: hij dendert weg, alles zwelt achterstevoren aan, zwiept, remt af als een
    # band en wordt in één klap afgeknipt; een tel stilte; dan staat hij er ineens weer (rochel en krijs razen langs) en
    # slaat dicht met een zware dreun
    a = singulord4()
    a = a[:int(2.4 * SR)] * env([(0, 1), (0.8, 1), (1, 0.4)], int(2.4 * SR))
    terug = leeg(1.4)
    r = rochel(1.0, [(0, 30), (0.5, 60), (1, 25)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.1, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.7, [(0, 600), (0.5, 850), (1, 400)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.8 * k * env([(0, 0), (0.1, 1), (1, 0)], len(k)), 0.25)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    place(terug, 0.9 * sub(1.2, [(0, 70), (1, 40)], drive=3.0) * env([(0, 0), (0.2, 1), (1, 0)], int(1.2 * SR)), 0.1)
    a = a[:int(2.2 * SR)] * env([(0, 1), (0.85, 1), (1, 0.3)], int(2.2 * SR))
    sprong = tijdsprong(a[int(0.8 * SR):int(2.2 * SR)], 1.3)
    wg = zuig(norm(a[int(1.3 * SR):int(2.2 * SR)]))                  # het wormgat uit r5 eronder
    wg = wg[-int(1.25 * SR):] if len(wg) > int(1.25 * SR) else wg
    f = int(0.004 * SR); wg[-f:] *= np.linspace(1, 0, f)
    out = leeg(5.0)
    place(out, a, 0.0)
    place(out, 0.6 * wg, 1.85 + 1.3 - len(wg) / SR)
    place(out, 0.8 * sprong, 1.85)
    t0 = 1.85 + len(sprong) / SR + 0.25                              # een tel stilte na de knip
    place(out, 1.0 * raas(terug, t_pass=0.45, v=140.0, d=1.5), t0 - 0.28)
    place(out, 0.7 * dreun(0.45, 40), t0 + 0.95)
    return eind(bijsnijden(out), echo_d=0.08, g=0.15)

SOORTEN6 = [('singulord', singulord6)]


# Ronde 7 (19 dec). Jordi over r6: "hij mag korter, maar het zijn vooral meer poefjes nu, maar ze mogen korter en meer
# impact hebben". Elke aanzwelling kort en eindigend in een harde inslag in plaats van een zachte poef.
def inslag(L=0.35):
    """Impact: zware lage klap die in één ruk omlaag duikt, met een harde ruisklap erop, vervormd."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 35 + 110 * np.exp(-t / 0.03)
    x = 1.6 * np.sin(phase(f)) * np.exp(-t / 0.12) + burst(L, 200, 5000, 0.015) + 0.5 * lowpass(rng.normal(0, 1, n), 400) * np.exp(-t / 0.08)
    return vervorm(norm(x), 3.0, 5000) * np.minimum(1, t / 0.001)

def singulord7():
    # kolos raast langs (r4, ingekort) -> wormgat: kort achterstevoren ingezogen, KLAP -> tijdsprong: korte omgekeerde
    # galm met zwiep en bandrem, KLAP + harde knip naar stilte -> hij staat er ineens weer, raast langs, KLAP
    a = singulord4()
    a = a[:int(2.0 * SR)] * env([(0, 1), (0.85, 1), (1, 0.3)], int(2.0 * SR))
    wg = zuig(norm(a[int(1.2 * SR):int(2.0 * SR)]))[-int(0.45 * SR):]
    wg = wg * env([(0, 0), (0.6, 0.6), (1, 1)], len(wg))
    sprong = tijdsprong(a[int(0.6 * SR):int(2.0 * SR)], 0.55)
    terug = leeg(1.0)
    r = rochel(0.7, [(0, 35), (0.5, 60), (1, 30)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.08, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.5, [(0, 650), (0.5, 900), (1, 450)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.8 * k * env([(0, 0), (0.1, 1), (1, 0)], len(k)), 0.15)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    place(terug, 0.9 * sub(0.9, [(0, 70), (1, 40)], drive=3.0) * env([(0, 0), (0.2, 1), (1, 0)], int(0.9 * SR)), 0.05)
    out = leeg(4.2)
    place(out, a, 0.0)
    t1 = 1.75; place(out, 1.6 * norm(wg) * env([(0, 0), (0.6, 0.6), (1, 1)], len(wg)), t1); t1 += len(wg) / SR
    place(out, 1.0 * inslag(0.3), t1)
    t2 = t1 + 0.12; place(out, 1.4 * norm(sprong), t2); t2 += len(sprong) / SR
    place(out, 1.0 * inslag(0.2)[:int(0.12 * SR)], t2 - 0.01)          # klap op de knip, ook afgeknipt
    t3 = t2 + 0.2
    place(out, 1.0 * raas(terug, t_pass=0.35, v=150.0, d=1.2), t3 - 0.15)
    place(out, 1.0 * inslag(0.45), t3 + 0.6)
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN7 = [('singulord', singulord7)]


# Ronde 8 (19 dec). Jordi over r7: "je doet steeds meer dreunen, maar het moeten er niet meer worden, de impact moet
# groter". Geen extra klappen: alleen de ene slotdreun (zoals r5/r6); de impact zit in de stoten zelf.
def stoot(x, L, drive=3.5):
    """Maak een aanzwelling tot een stoot: kort en steil, met een omgekeerde zware lage toon erin, hard vervormd,
    eindigt op vol volume en wordt in één keer afgeknipt."""
    n = int(L * SR)
    x = norm(x)[-n:]
    x = np.concatenate([np.zeros(max(0, n - len(x))), x])
    tt = np.arange(n) / SR
    zwaar = np.sin(phase(35 + 90 * np.exp(-tt / 0.06)))[::-1]        # de duik van een inslag, achterstevoren: zuigt omhoog
    y = norm(x) + 0.9 * zwaar * env([(0, 0), (0.5, 0.3), (1, 1)], n)
    y = vervorm(norm(y), drive, 5000) * env([(0, 0), (0.45, 0.25), (0.8, 0.7), (1, 1)], n)
    f = int(0.003 * SR); y[-f:] *= np.linspace(1, 0, f)
    return y

def singulord8():
    a = singulord4()
    a = a[:int(2.0 * SR)] * env([(0, 1), (0.85, 1), (1, 0.3)], int(2.0 * SR))
    wg = stoot(zuig(norm(a[int(1.2 * SR):int(2.0 * SR)])), 0.4)
    sprong = stoot(tijdsprong(a[int(0.6 * SR):int(2.0 * SR)], 0.6), 0.5, drive=4.0)
    terug = leeg(1.0)
    r = rochel(0.7, [(0, 35), (0.5, 60), (1, 30)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.08, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.5, [(0, 650), (0.5, 900), (1, 450)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.8 * k * env([(0, 0), (0.1, 1), (1, 0)], len(k)), 0.15)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    place(terug, 0.9 * sub(0.9, [(0, 70), (1, 40)], drive=3.0) * env([(0, 0), (0.2, 1), (1, 0)], int(0.9 * SR)), 0.05)
    out = leeg(4.2)
    place(out, 0.75 * a, 0.0)
    t1 = 1.8; place(out, 1.0 * wg, t1); t1 += len(wg) / SR
    t2 = t1 + 0.1; place(out, 1.0 * sprong, t2); t2 += len(sprong) / SR
    t3 = t2 + 0.22
    place(out, 0.85 * raas(terug, t_pass=0.35, v=150.0, d=1.2), t3 - 0.15)
    place(out, 1.0 * inslag(0.5), t3 + 0.6)                         # de enige dreun, aan het slot
    # Jordi: "ja en meer bas ertussen": een doorlopende zware baslaag van het wormgat tot de slotdreun, ook in de gaten
    Lb = t3 + 0.7 - 1.5; nb = int(Lb * SR); tb = np.arange(nb) / SR
    bas = sub(Lb, [(0, 42), (0.4, 36), (0.7, 48), (1, 38)], drive=3.5) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.0 * tb))
    place(out, 0.7 * bas * env([(0, 0), (0.15, 1), (0.9, 1), (1, 0)], nb), 1.5)
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN8 = [('singulord', singulord8)]


# Ronde 8, versie 2 (tijdens r8, Jordi): "ja en meer bas ertussen", "alsof je een zwart gat in vliegt en dan weer uit".
# Het tweede deel is nu één beweging: erin (alles vertraagt en duikt omlaag, bas zwelt aan, omgekeerde galm, harde
# knip in de kern) en eruit (toon schiet van laag terug omhoog, hij raast weg); één klap, op het moment van eruit.
def bandversnel(x, snel_pts):
    """Omgekeerde bandrem: afspeelsnelheid loopt op (laag en traag -> normaal)."""
    return bandrem(x, snel_pts)

def singulord8b():
    a = singulord4()
    a = a[:int(2.0 * SR)] * env([(0, 1), (0.85, 1), (1, 0.4)], int(2.0 * SR))
    # erin: het staartstuk van de passage + rochel, steeds trager en lager, flanger zwiept steeds sneller
    bron = leeg(1.6)
    place(bron, norm(a[int(0.4 * SR):int(2.0 * SR)]), 0.0)
    place(bron, 0.7 * rochel(1.6, [(0, 40), (1, 15)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.0), 0.0)
    erin = bandrem(norm(bron), [(0, 1.0), (0.5, 0.7), (1, 0.28)])
    erin = flanger(norm(erin), [(0, 0.009), (0.4, 0.002), (0.6, 0.008), (0.75, 0.002), (0.85, 0.007), (0.92, 0.002), (1, 0.006)], fb=0.7)
    erin = norm(erin + 0.6 * omgekeerde_galm(erin)[-len(erin):])
    erin = erin[-int(1.3 * SR):]
    ne = len(erin); te = np.arange(ne) / SR
    erin = vervorm(erin, 2.5, 4500) * env([(0, 0.5), (0.5, 0.7), (1, 1)], ne)
    f = int(0.003 * SR); erin[-f:] *= np.linspace(1, 0, f)                 # harde knip in de kern
    # eruit: de terugkeer begint laag en traag en schiet omhoog naar normaal, dan raast hij weg
    terug = leeg(1.2)
    r = rochel(0.9, [(0, 35), (0.5, 60), (1, 30)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.05, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.7, [(0, 650), (0.5, 900), (1, 450)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.9 * k * env([(0, 0), (0.05, 1), (1, 0)], len(k)), 0.05)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    uit = bandversnel(terug, [(0, 0.3), (0.35, 1.0), (1, 1.0)])
    uit = raas(uit, t_pass=0.35, v=150.0, d=1.2)
    out = leeg(4.6)
    place(out, 0.8 * a, 0.0)
    t1 = 1.6; place(out, 1.0 * erin, t1); t2 = t1 + ne / SR + 0.12
    place(out, 1.0 * inslag(0.5), t2)                                       # de enige klap: hij schiet eruit
    place(out, 1.0 * uit, t2)
    # bas: zwelt aan tijdens erin (en zakt mee), blijft in het gat, en ontlaadt bij eruit
    Lb = t2 + 1.0 - 1.4; nb = int(Lb * SR); fb_ = (t2 - 1.4) / Lb
    bas = sub(Lb, [(0, 55), (fb_ - 0.05, 30), (fb_, 30), (fb_ + 0.05, 60), (1, 40)], drive=3.5)
    place(out, 0.8 * bas * env([(0, 0), (fb_ - 0.05, 1), (fb_, 0.6), (fb_ + 0.05, 1), (1, 0)], nb), 1.4)
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN8 = [('singulord', singulord8b)]


# Ronde 9 (19 dec). Jordi over r8: "nee weer fout, de impact moet in en uit met diepe bas ertussen, nu doe je alleen in
# aan het einde". Twee klappen: bij het erin vliegen en bij het eruit schieten; ertussen een diepe bas in het gat.
def gatbas(L):
    """Binnen in het gat: diepe, zware, traag golvende bas (30-40 Hz + octaaf), vervormd, geen stilte."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 34 * (1 + 0.08 * np.sin(2 * np.pi * 1.7 * t))
    ph = phase(f)
    x = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    x = x * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t))                   # golft: zware puls
    return norm(lowpass(vervorm(x, 3.5, 2000), 700))

def singulord9():
    a = singulord4()
    a = a[:int(2.0 * SR)] * env([(0, 1), (0.85, 1), (1, 0.4)], int(2.0 * SR))
    bron = leeg(1.6)
    place(bron, norm(a[int(0.4 * SR):int(2.0 * SR)]), 0.0)
    place(bron, 0.7 * rochel(1.6, [(0, 40), (1, 15)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.0), 0.0)
    erin = bandrem(norm(bron), [(0, 1.0), (0.5, 0.7), (1, 0.28)])
    erin = flanger(norm(erin), [(0, 0.009), (0.4, 0.002), (0.6, 0.008), (0.75, 0.002), (0.85, 0.007), (0.92, 0.002), (1, 0.006)], fb=0.7)
    erin = norm(erin + 0.6 * omgekeerde_galm(erin)[-len(erin):])
    erin = erin[-int(1.0 * SR):]
    ne = len(erin)
    erin = vervorm(erin, 2.5, 4500) * env([(0, 0.5), (0.5, 0.7), (1, 1)], ne)
    f = int(0.003 * SR); erin[-f:] *= np.linspace(1, 0, f)
    terug = leeg(1.2)
    r = rochel(0.9, [(0, 35), (0.5, 60), (1, 30)], formanten=((200, 5), (480, 5), (1000, 6)), drive=3.5)
    place(terug, r * env([(0, 0), (0.05, 1), (0.8, 0.9), (1, 0)], len(r)), 0.0)
    k = kras(0.7, [(0, 650), (0.5, 900), (1, 450)], index=5.0, ratio=1.73, drive=3.5)
    place(terug, 0.9 * k * env([(0, 0), (0.05, 1), (1, 0)], len(k)), 0.05)
    terug = buitenaards(terug, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    uit = raas(bandversnel(terug, [(0, 0.3), (0.35, 1.0), (1, 1.0)]), t_pass=0.45, v=90.0, d=2.0)
    out = leeg(4.8)
    place(out, 0.8 * a, 0.0)
    t_in = 1.5 + ne / SR                                                # klap 1: erin
    place(out, 0.9 * erin, 1.5)
    place(out, 1.3 * inslag(0.6), t_in)
    gat = 0.6                                                          # diepe bas in het gat
    gb = gatbas(gat + 0.4)
    place(out, 1.0 * gb * env([(0, 0), (0.08, 1), (0.85, 1), (1, 0)], len(gb)), t_in + 0.05)
    t_uit = t_in + gat                                                 # klap 2: eruit
    place(out, 1.3 * inslag(0.6), t_uit)
    place(out, 1.0 * norm(uit), t_uit)
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN9 = [('singulord', singulord9)]


# Ronde 10 (19 dec). Jordi over r9: "nee weer fout, jezus man / KLAP IN / BASSSSS / KLAP UIT". Na de passage alleen nog
# die drie, niets ertussen. De bas moet hoorbaar zijn: 34 Hz (r8/r9) valt op kleine speakers weg, dus 50 Hz met sterke
# boventonen (tot ±1 kHz), vervormd en luid.
def klap(L=0.45):
    """Grote klap: harde krak + zware body (150-60 Hz die omlaag duikt) die je ook op een klein speakertje hoort."""
    n = int(L * SR); t = np.arange(n) / SR
    body = np.sin(phase(55 + 160 * np.exp(-t / 0.04))) * np.exp(-t / 0.15)
    krak = burst(L, 300, 5500, 0.02)
    x = 1.4 * body + 1.0 * krak + 0.4 * lowpass(rng.normal(0, 1, n), 800) * np.exp(-t / 0.1)
    return vervorm(norm(x), 3.5, 5200) * np.minimum(1, t / 0.0008)

def basss(L):
    """BASSSS: aanhoudende, zware, grommende bas op 50 Hz met boventonen, traag golvend, luid."""
    n = int(L * SR); t = np.arange(n) / SR
    f = 50 * (1 + 0.04 * np.sin(2 * np.pi * 0.8 * t))
    ph = phase(f)
    x = bl_saw(ph, f, kmax=20) + 0.8 * np.sin(ph) + 0.5 * bl_saw(phase(f * 1.005), f * 1.005, kmax=20)
    x = x * (0.8 + 0.2 * np.sin(2 * np.pi * 5 * t))
    x = vervorm(norm(lowpass(x, 1200)), 3.0, 1500)
    return norm(x) * env([(0, 0.6), (0.1, 1), (0.9, 1), (1, 0.8)], n)

def singulord10():
    a = singulord4()
    a = a[:int(1.9 * SR)] * env([(0, 1), (0.85, 1), (1, 0.5)], int(1.9 * SR))
    out = leeg(4.0)
    place(out, 0.7 * a, 0.0)
    t_in = 1.85
    place(out, 1.0 * klap(), t_in)                                    # KLAP IN
    Lb = 1.1
    place(out, 0.85 * basss(Lb), t_in + 0.06)                         # BASSSSS
    place(out, 1.0 * klap(0.6), t_in + 0.06 + Lb)                     # KLAP UIT
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN10 = [('singulord', singulord10)]


# Ronde 10, versie 2 (Jordi tijdens r10: "nu doe je dreun, dreun klap in, dreun dreun"): geen enkele dreun meer behalve
# de BASSSS. De passage zonder zware laag en zonder shepard-toon; de klappen droog en hard (krak, geen lage body).
def passage_zonder_dreun():
    L = 3.4; gat = leeg(L)
    r = rochel(2.6, [(0, 45), (0.3, 30), (0.7, 14), (1, 5)], formanten=((300, 5), (650, 5), (1300, 6)), drive=3.5)
    place(gat, 1.0 * r * env([(0, 0), (0.05, 1), (0.75, 0.9), (1, 0.4)], len(r)), 0.3)
    kv = kras(1.3, [(0, 480), (0.4, 700), (1, 220)], index=5.0, ratio=1.73, drive=3.5)
    place(gat, 0.7 * kv * env([(0, 0), (0.1, 1), (1, 0)], len(kv)), 0.9)
    gat = buitenaards(gat, delays=(0.0043, 0.0067, 0.0109), fb=0.78, ring=89.0, mix=0.5)
    gat = hp(gat, 150)
    out = leeg(4.0)
    place(out, 0.5 * zuig(buitenaards(kras(0.8, [(0, 700), (1, 500)], index=4.0, ratio=1.73, drive=3.0), ring=89.0)), 0.0)
    place(out, raas(gat, t_pass=1.5, v=110.0, d=4.0), 0.45)
    return norm(out)

def klap_droog(L=0.25):
    """KLAP: kort, droog en hard, zoals twee handen of een zweep (ruisstoot met een harde midden-tik), geen boem."""
    n = int(L * SR); t = np.arange(n) / SR
    x = hp(rng.normal(0, 1, n), 700) * np.exp(-t / 0.018)
    x += 0.8 * reso_stabiel(rng.normal(0, 1, n), np.full(n, 1400.0), q=3) * np.exp(-t / 0.012)
    return vervorm(norm(x), 4.0, 5500) * np.minimum(1, t / 0.0005)

def singulord10b():
    a = passage_zonder_dreun()
    a = a[:int(1.9 * SR)] * env([(0, 1), (0.85, 1), (1, 0.5)], int(1.9 * SR))
    out = leeg(3.8)
    place(out, 0.7 * a, 0.0)
    t_in = 1.85
    place(out, 1.0 * klap_droog(), t_in)                               # KLAP IN
    Lb = 1.1
    place(out, 0.8 * basss(Lb), t_in + 0.03)                          # BASSSSS
    place(out, 1.0 * klap_droog(0.3), t_in + 0.03 + Lb)               # KLAP UIT
    return eind(bijsnijden(out), echo_d=0.07, g=0.12)

SOORTEN10 = [('singulord', singulord10b)]


# Ronde 11 (19 dec). Jordi tijdens r10: "en klap 1 komt op 2 seconden, dan bas en klap uit is het einde" / "ja niet
# precies op 2,0, maar zodra dat intro stuk klaar is" / "want die is goed". Intro = r10 ongewijzigd (passage tot 1,9 s);
# klap in precies daar, bas tot klap uit, klap uit = einde (alleen zijn eigen naklank, geen echo erna).
def singulord11():
    intro_eind = 1.9
    a = passage_zonder_dreun()
    a = a[:int(intro_eind * SR)] * env([(0, 1), (0.85, 1), (1, 0.5)], int(intro_eind * SR))
    Lb = 1.1; kl = klap_droog(0.3)
    out = leeg(intro_eind + 0.03 + Lb + len(kl) / SR)
    place(out, 0.7 * a, 0.0)
    place(out, 1.0 * klap_droog(), intro_eind)                        # KLAP IN
    place(out, 0.8 * basss(Lb), intro_eind + 0.03)                    # BASSSSS
    place(out, 1.0 * kl, intro_eind + 0.03 + Lb)                      # KLAP UIT = einde
    x = norm(lowpass(out, 6000))
    f = int(0.01 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x * 0.97

SOORTEN11 = [('singulord', singulord11)]


# Ronde 12 (19 dec). Jordi over r11: "nee nu is de klap in en klap uit helemaal weg". klap_droog() was een tik van een
# paar ms naast een luide bas. Nu: grote klap met vol middengebied (geen sub), langer, duidelijk luider dan de bas.
def klap_groot(L=0.4):
    """Grote KLAP: harde krak + vol middengebied (250-120 Hz die snel zakt, plus 600-1500 Hz), korte ruisstaart."""
    n = int(L * SR); t = np.arange(n) / SR
    krak = hp(rng.normal(0, 1, n), 500) * np.exp(-t / 0.03)
    body = np.sin(phase(120 + 200 * np.exp(-t / 0.025))) * np.exp(-t / 0.07)
    mid = reso_stabiel(rng.normal(0, 1, n), np.full(n, 900.0), q=1.5) * np.exp(-t / 0.05)
    staart = lowpass(rng.normal(0, 1, n), 2500) * np.exp(-t / 0.12)
    x = 1.0 * norm(krak) + 1.1 * norm(body) + 0.8 * norm(mid) + 0.4 * norm(staart)
    return vervorm(norm(x), 4.0, 5500) * np.minimum(1, t / 0.0005)

def singulord12():
    intro_eind = 1.9
    a = passage_zonder_dreun()
    a = a[:int(intro_eind * SR)] * env([(0, 1), (0.85, 1), (1, 0.5)], int(intro_eind * SR))
    Lb = 1.1; kl = klap_groot(0.45)
    out = leeg(intro_eind + 0.05 + Lb + len(kl) / SR)
    place(out, 0.6 * a, 0.0)
    bs = basss(Lb); nb = len(bs)
    bs = bs * env([(0, 0.15), (0.12, 0.15), (0.25, 1), (0.85, 1), (1, 0.3)], nb)   # houdt in op de klappen
    place(out, 0.45 * bs, intro_eind + 0.05)                          # BASSSSS
    place(out, 1.0 * klap_groot(), intro_eind)                        # KLAP IN
    place(out, 1.0 * kl, intro_eind + 0.05 + Lb)                      # KLAP UIT = einde
    x = norm(lowpass(out, 6000))
    f = int(0.01 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x * 0.97

SOORTEN12 = [('singulord', singulord12)]


# Ronde 13 (19 dec). Jordi: "pak ronde 5 erbij, daar heb je een dreun waar je in gaat, maar dan een paar kleine
# dreuntjes tussendoor, daar moet je met bas in blijven en dan dezelfde dreun eruit, en dan allebei iets harder".
# Bron = de r5-wav zelf (goed bevonden materiaal): tot en met de wormgat-dreun (±2,75 s); dan bas in plaats van de
# terugkeer-dreuntjes; dan precies dezelfde dreun eruit.
def lees_wav(pad):
    import wave as _w
    w = _w.open(pad); return (np.frombuffer(w.readframes(w.getnframes()), np.uint8).astype(float) - 128) / 128

def singulord13():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, m1 = 2.5, 2.75, 3.0, 3.55        # dreun-in 2,5-3,0 (piek 2,75); kleine dreuntjes 3,0-3,55
    harder = 1.35
    deel1 = r5[:int(d1 * SR)].copy()
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1[a_:b_] *= curve([(0, 1.0), (0.4, harder), (1, harder)], b_ - a_)
    midden = r5[int(d1 * SR):int(m1 * SR)].copy()                      # de kleine dreuntjes van r5, ongewijzigd
    dreun_ = r5[a_:b_].copy() * harder                                  # dezelfde dreun, eruit
    f = int(0.1 * SR); dreun_[-f:] *= np.linspace(1, 0, f)
    t_uit = m1                                                          # dreun-eruit begint na de dreuntjes
    out = leeg(t_uit + len(dreun_) / SR + 0.2)
    place(out, deel1, 0.0)
    place(out, midden, d1)
    place(out, dreun_, t_uit)
    Lb = t_uit + 0.1 - piek                                             # bas: van piek in tot de dreun eruit
    bs = basss(Lb)
    place(out, 0.3 * bs * env([(0, 0), (0.15, 1), (0.8, 1), (1, 0)], len(bs)), piek)
    x = out[:int((t_uit + len(dreun_) / SR) * SR)]
    k = 0.8; ax = np.abs(x)                                             # schaal van r5 houden; alleen pieken boven 0,8 zacht
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x

SOORTEN13 = [('singulord', singulord13)]

# Ronde 14 (19 dec). Jordi over r13: "de dreun zit tussen 1 en 2 seconden in, daarna komen er nog allemaal kleine
# dreunen". Dus: r5-dreun erin = 1,15-1,9 s (piek 1,45); de kleine dreunen = r5 1,9-3,6 s (met bas eronder);
# dan dezelfde dreun eruit; beide harder. De losse einddreun van r5 (4,1 s) en de stilte ervoor vallen weg.
def singulord14():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, m1 = 1.15, 1.45, 1.9, 3.6
    harder = 1.35
    deel1 = r5[:int(m1 * SR)].copy()                                    # intro, dreun erin, kleine dreunen
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (0.85, harder), (1, 1.0)], b_ - a_)
    f = int(0.1 * SR); deel1[-f:] *= np.linspace(1, 0.3, f)
    dreun_ = r5[a_:b_].copy() * harder                                  # dezelfde dreun, eruit
    f = int(0.15 * SR); dreun_[-f:] *= np.linspace(1, 0, f)
    t_uit = m1 - 0.1
    out = leeg(t_uit + len(dreun_) / SR + 0.2)
    place(out, deel1, 0.0)
    place(out, dreun_, t_uit)
    Lb = (t_uit + (piek - d0)) - piek                                   # bas: van piek erin tot piek eruit
    bs = basss(Lb)
    place(out, 0.3 * bs * env([(0, 0), (0.08, 1), (0.92, 1), (1, 0)], len(bs)), piek)
    x = out[:int((t_uit + len(dreun_) / SR) * SR)]
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x

SOORTEN14 = [('singulord', singulord14)]

# Ronde 15 (19 dec). Jordi: "nee geen kleine dreunen godverdomme", "in en uit". Alleen: r5 tot en met de dreun
# erin (piek 1,45 s), daarna alleen bas, dan dezelfde dreun eruit; beide x1,35. Niets van r5 na 1,9 s.
def singulord15():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1 = 1.15, 1.45, 1.9
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    dreun_ = r5[a_:b_].copy() * harder
    f = int(0.15 * SR); dreun_[-f:] *= np.linspace(1, 0, f)
    t_uit = 2.7                                                         # dreun eruit start; piek op 3,0 s
    out = leeg(t_uit + len(dreun_) / SR + 0.2)
    place(out, deel1, 0.0)
    place(out, dreun_, t_uit)
    Lb = t_uit + (piek - d0) - piek                                     # alleen bas tussen piek in en piek uit
    bs = basss(Lb)
    place(out, 0.3 * bs * env([(0, 0), (0.1, 1), (0.9, 1), (1, 0)], len(bs)), piek)
    x = out[:int((t_uit + len(dreun_) / SR) * SR)]
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x

SOORTEN15 = [('singulord', singulord15)]

# Ronde 16 (19 dec). Jordi over r15: "prima, maar je kapt hem nu te vroeg af en die eind dreun is raar". De dreun
# eruit was op 1,9 s afgeknipt (midden in zijn uitklinken). Nu: dreun eruit = r5 1,15-2,6 s (de hele dreun met
# zijn natuurlijke uitklink), lange fade, de bas klinkt mee uit. Begin tot en met de bas = r15.
def singulord16():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    dreun_ = r5[a_:int(d2 * SR)].copy() * harder                        # hele dreun incl. uitklink
    f = int(0.6 * SR); dreun_[-f:] *= np.linspace(1, 0, f) ** 1.5
    t_uit = 2.7
    out = leeg(t_uit + len(dreun_) / SR + 0.1)
    place(out, deel1, 0.0)
    place(out, dreun_, t_uit)
    Lb = t_uit + len(dreun_) / SR - piek                                # bas loopt door en klinkt met de dreun uit
    bs = basss(Lb)
    e_uit = (t_uit + (piek - d0) - piek) / Lb                           # tot de piek eruit vol, daarna uitklinken
    place(out, 0.3 * bs * env([(0, 0), (0.06, 1), (e_uit, 1), (1, 0)], len(bs)), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    return x

SOORTEN16 = [('singulord', singulord16)]

# Ronde 17 (19 dec). Jordi over r16: "die moet juist gespiegeld klinken, niet precies hetzelfde zijn", "want je gaat
# dus uit het zwarte gat en niet nogmaals erin". Dreun eruit = de dreun erin (r5 1,15-2,6 s, met uitklink)
# achterstevoren: zwelt aan naar de klap. Bas loopt mee en stopt met de klap. Begin tot en met de bas = r15/r16.
def singulord17():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    vooruit = r5[a_:int(d2 * SR)].copy() * harder
    f = int(0.6 * SR); vooruit[-f:] *= np.linspace(1, 0, f) ** 1.5    # zelfde uitklink als r16
    uit = vooruit[::-1].copy()                                          # gespiegeld: aanzwellen naar de klap
    f = int(0.2 * SR); uit[-f:] *= np.linspace(1, 0, f)                 # na de klap kort wegsterven
    t_uit = 2.4
    t_klap = t_uit + (d2 - piek)                                        # waar de gespiegelde piek valt
    out = leeg(t_uit + len(uit) / SR + 0.1)
    place(out, deel1, 0.0)
    place(out, uit, t_uit)
    Lb = t_klap + 0.05 - piek
    bs = basss(Lb)
    place(out, 0.3 * bs * env([(0, 0), (0.08, 1), (0.85, 1.2), (0.97, 1.2), (1, 0)], len(bs)), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    return x

SOORTEN17 = [('singulord', singulord17)]

# Ronde 18 (19 dec). Jordi over r17: "ja maar je kapt hem nu net te vroeg af". Gelijk aan r17, maar na de klap geen
# fade van 0,2 s: de rest van de gespiegelde dreun klinkt uit en de klap krijgt een uitklink van ±0,6 s (bas
# klinkt na de klap uit in plaats van te stoppen).
def singulord18():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    vooruit = r5[a_:int(d2 * SR)].copy() * harder
    f = int(0.6 * SR); vooruit[-f:] *= np.linspace(1, 0, f) ** 1.5
    uit = vooruit[::-1].copy()                                          # gespiegeld, ongeknipt (geen 0,2 s-fade)
    t_uit = 2.4
    t_klap = t_uit + (d2 - piek)
    # uitklink na de klap: het lage deel van de dreun na zijn piek (r5 1,55-2,6 s), zacht ingemengd
    na = lowpass(r5[int((piek + 0.1) * SR):int(d2 * SR)].copy(), 400) * harder * 0.45
    na *= curve([(0, 1), (0.4, 0.55), (1, 0)], len(na))
    out = leeg(t_klap + 0.05 + len(na) / SR + 0.05)
    place(out, deel1, 0.0)
    place(out, uit, t_uit)
    place(out, na, t_klap + 0.05)
    Lb = t_klap + 0.6 - piek
    bs = basss(Lb)
    e_k = (t_klap - piek) / Lb
    place(out, 0.3 * bs * env([(0, 0), (0.04, 1), (e_k * 0.85, 1.2), (e_k, 1.2), (e_k + (1 - e_k) * 0.3, 0.6), (1, 0)], len(bs)), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.1 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x

SOORTEN18 = [('singulord', singulord18)]

# Ronde 19 (19 dec). Jordi over r18: "ok bijna perfect, de bas die is nu nog net te consistent, die vertraagt en komt
# heel kort stil te staan, voordat die weer versnelt en je het zwart gat uit gaat". Alles = r18, behalve de bas:
# toonhoogte en golving remmen af, staan heel kort stil (stilte), versnellen dan tot de klap eruit.
def bas_varispeed(L, snel, luid):
    """basss() met een snelheidscurve: snel = [(fractie, factor)] op toon (50 Hz x factor) en golving."""
    n = int(L * SR); t = np.arange(n) / SR
    sp = curve(snel, n)
    f = 50 * sp * (1 + 0.04 * np.sin(2 * np.pi * 0.8 * t))
    ph = phase(f)
    x = bl_saw(ph, np.maximum(f, 1), kmax=20) + 0.8 * np.sin(ph) + 0.5 * bl_saw(phase(f * 1.005), np.maximum(f, 1), kmax=20)
    x = x * (0.8 + 0.2 * np.sin(phase(5 * sp)))
    x = vervorm(norm(lowpass(x, 1200)), 3.0, 1500)
    return norm(x) * curve(luid, n)

def singulord19():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    vooruit = r5[a_:int(d2 * SR)].copy() * harder
    f = int(0.6 * SR); vooruit[-f:] *= np.linspace(1, 0, f) ** 1.5
    uit = vooruit[::-1].copy()
    t_uit = 2.4
    t_klap = t_uit + (d2 - piek)
    na = lowpass(r5[int((piek + 0.1) * SR):int(d2 * SR)].copy(), 400) * harder * 0.45
    na *= curve([(0, 1), (0.4, 0.55), (1, 0)], len(na))
    out = leeg(t_klap + 0.05 + len(na) / SR + 0.05)
    place(out, deel1, 0.0)
    place(out, uit, t_uit)
    place(out, na, t_klap + 0.05)
    Lb = t_klap + 0.6 - piek
    k_ = (t_klap - piek) / Lb                                           # fractie waar de klap valt
    s0, s1 = 0.40 * k_, 0.50 * k_                                       # heel kort stil: ±0,1 s
    snel = [(0, 1.0), (s0 * 0.5, 0.75), (s0, 0.3), (s0 + 0.001, 0.3), (s1, 0.3),
            (s1 + (k_ - s1) * 0.4, 0.8), (k_, 1.7), (1, 1.4)]
    luid = [(0, 0), (0.04, 1), (s0 * 0.7, 0.8), (s0, 0.0), (s1, 0.0), (s1 + 0.04, 0.5),
            (k_ * 0.9, 1.2), (k_, 1.2), (k_ + (1 - k_) * 0.3, 0.6), (1, 0)]
    place(out, 0.3 * bas_varispeed(Lb, snel, luid), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.1 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x

SOORTEN19 = [('singulord', singulord19)]
# Ronde 20 (19 dec). Jordi over r19: "nu zwakt de bas te snel af, vrijwel meteen". Bas blijft vol tot vlak voor de
# stilstand, remt geleidelijk (50 -> 22 Hz, niet onder het hoorbare), staat later en kort stil, versnelt dan.
def singulord20():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    vooruit = r5[a_:int(d2 * SR)].copy() * harder
    f = int(0.6 * SR); vooruit[-f:] *= np.linspace(1, 0, f) ** 1.5
    uit = vooruit[::-1].copy()
    t_uit = 2.4
    t_klap = t_uit + (d2 - piek)
    na = lowpass(r5[int((piek + 0.1) * SR):int(d2 * SR)].copy(), 400) * harder * 0.45
    na *= curve([(0, 1), (0.4, 0.55), (1, 0)], len(na))
    out = leeg(t_klap + 0.05 + len(na) / SR + 0.05)
    place(out, deel1, 0.0)
    place(out, uit, t_uit)
    place(out, na, t_klap + 0.05)
    Lb = t_klap + 0.6 - piek
    k_ = (t_klap - piek) / Lb                                           # fractie waar de klap valt
    s0, s1 = 0.62 * k_, 0.68 * k_                                       # stilstand later en heel kort (±0,1 s)
    dip = 0.03                                                          # snelle dip naar stil (±0,07 s)
    snel = [(0, 1.0), (s0 * 0.5, 0.85), (s0, 0.45), (s1, 0.45),
            (s1 + (k_ - s1) * 0.4, 0.9), (k_, 1.7), (1, 1.4)]
    luid = [(0, 0), (0.04, 1), (s0 - dip, 1.0), (s0, 0.0), (s1, 0.0), (s1 + dip, 0.7),
            (k_ * 0.9, 1.2), (k_, 1.2), (k_ + (1 - k_) * 0.3, 0.6), (1, 0)]
    place(out, 0.3 * bas_varispeed(Lb, snel, luid), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.1 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x


SOORTEN20 = [('singulord', singulord20)]
# Ronde 21 (19 dec). Jordi over r20: "nu klopt het einde weer niet meer". In r19/r20 versnelde de bas door tot 85 Hz
# bij de klap en bleef daarna hoger (70 Hz); in r18 (einde goed) was hij 50 Hz. Nu: afremmen en stilstand als r20,
# versnellen terug naar 50 Hz vóór de klap, klap en uitklink precies als r18.
def singulord21():
    r5 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r5/singulord.wav'))
    d0, piek, d1, d2 = 1.15, 1.45, 1.9, 2.6
    harder = 1.35
    a_, b_ = int(d0 * SR), int(d1 * SR)
    deel1 = r5[:b_].copy()
    deel1[a_:b_] *= curve([(0, 1.0), (0.25, harder), (1, harder)], b_ - a_)
    f = int(0.15 * SR); deel1[-f:] *= np.linspace(1, 0, f)
    vooruit = r5[a_:int(d2 * SR)].copy() * harder
    f = int(0.6 * SR); vooruit[-f:] *= np.linspace(1, 0, f) ** 1.5
    uit = vooruit[::-1].copy()
    t_uit = 2.4
    t_klap = t_uit + (d2 - piek)
    na = lowpass(r5[int((piek + 0.1) * SR):int(d2 * SR)].copy(), 400) * harder * 0.45
    na *= curve([(0, 1), (0.4, 0.55), (1, 0)], len(na))
    out = leeg(t_klap + 0.05 + len(na) / SR + 0.05)
    place(out, deel1, 0.0)
    place(out, uit, t_uit)
    place(out, na, t_klap + 0.05)
    Lb = t_klap + 0.6 - piek
    k_ = (t_klap - piek) / Lb                                           # fractie waar de klap valt
    s0, s1 = 0.62 * k_, 0.68 * k_                                       # stilstand later en heel kort (±0,1 s)
    dip = 0.03                                                          # snelle dip naar stil (±0,07 s)
    snel = [(0, 1.0), (s0 * 0.5, 0.85), (s0, 0.45), (s1, 0.45),
            (s1 + (k_ - s1) * 0.7, 1.0), (1, 1.0)]                     # versnelt terug naar 50 Hz; einde = r18
    luid = [(0, 0), (0.04, 1), (s0 - dip, 1.0), (s0, 0.0), (s1, 0.0), (s1 + dip, 0.7),
            (k_ * 0.9, 1.2), (k_, 1.2), (k_ + (1 - k_) * 0.3, 0.6), (1, 0)]
    place(out, 0.3 * bas_varispeed(Lb, snel, luid), piek)
    x = out
    k = 0.8; ax = np.abs(x)
    x = np.where(ax > k, np.sign(x) * (k + (1 - k) * np.tanh((ax - k) / (1 - k))), x)
    f = int(0.1 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x


def singulord21b():
    """Versie 2: tot 3,25 s singulord21(), daarna (overvloeier 0,1 s) letterlijk de r18-wav, zodat het einde gelijk is."""
    x = singulord21()
    r18 = lees_wav(os.path.join(os.path.dirname(__file__), '../../docs/concept/cries/batch8/r18/singulord.wav'))
    n = min(len(x), len(r18)); x = x[:n].copy(); r18 = r18[:n]
    a_, b_ = int(3.25 * SR), int(3.35 * SR)
    w = np.zeros(n); w[a_:b_] = np.linspace(0, 1, b_ - a_); w[b_:] = 1
    return x * (1 - w) + r18 * w

SOORTEN21 = [('singulord', singulord21b)]

SOORTEN = [('stellet', stellet), ('supernyx', supernyx), ('singulord', singulord),
           ('capybarrel', capybarrel), ('capykart', capykart), ('huacasa', huacasa),
           ('hornlet', hornlet), ('impalar', impalar), ('kudoro', kudoro)]

def main(outdir, soorten=None):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in (soorten or SOORTEN):
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        e = np.convolve(x ** 2, np.ones(int(0.02 * SR)), 'valid')
        X = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{naam}: {len(x) / SR:.2f} s, piek/gem {e.max() / e.mean():.1f}, zwaartepunt {int((X * fr).sum() / X.sum())} Hz')

if __name__ == '__main__':
    uit = sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/batch8/r21'
    main(uit, {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6, 'r7': SOORTEN7, 'r8': SOORTEN8, 'r9': SOORTEN9, 'r10': SOORTEN10, 'r11': SOORTEN11, 'r12': SOORTEN12, 'r13': SOORTEN13, 'r14': SOORTEN14, 'r15': SOORTEN15, 'r16': SOORTEN16, 'r17': SOORTEN17, 'r18': SOORTEN18, 'r19': SOORTEN19, 'r20': SOORTEN20, 'r21': SOORTEN21}.get(uit.rstrip('/').split('/')[-1], SOORTEN))
