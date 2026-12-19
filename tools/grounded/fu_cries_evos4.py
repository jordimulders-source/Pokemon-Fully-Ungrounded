#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon', ronde 4 (19 dec). Bouwt op fu_cries_evos3.py (remixen van de voorganger).

Jordi over r3 (letterlijk in docs/concept/cries/README.md), o.a.: "Hitmongroove goed idee, maar veel meer samba geluid
nog eroverheen" · "Ledinaut is nu teveel de cry van ledian en dingen erna, de cry moet de basis zijn, niet de voorkant" ·
"Krickestro aardig begin, maar het geluid moet rijker en meer orkestraal, strijkers, blazers".
Skinguin (r3) is goed; Dundragoon is goed op het hoge eindje na.
Gebruik: python3 tools/grounded/fu_cries_evos4.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import fu_cries_evos as E
import fu_cries_evos3 as R
from fu_cries_evos import (SR, place, lowpass, write, knock, curve, phase, hp, env, norm, burst, eind, reso_stabiel,
                           stoot, saw, pulse, sq, drv, leeg, ruis, fonkel, koper, pauk, bekken, kanon, spat, zondreun,
                           schuur, corona, raketzoem, staartklap, tok, heh, touwkraak, miniblip, honk, vleugelflap)
from fu_cries_evos3 import laad, band, tape, rek, toon, volume, melodie, galm

rng = np.random.default_rng(113)

# ---------- orkest, rijker dan r3 ----------
def viool(L, fcur, stemmen=8, spreid=0.008, body=1.0):
    """Strijkersectie: 8 ontstemde zagen met elk een eigen, laat inzettend vibrato, klankkast-resonanties
    (±300, 1000, 2500 Hz) en wat strijkruis."""
    n = int(L * SR); t = np.arange(n) / SR
    f = fcur if hasattr(fcur, '__len__') else np.full(n, fcur)
    f = f[:n] if len(f) >= n else np.interp(np.arange(n), np.arange(len(f)), f)
    x = np.zeros(n)
    vib_in = np.clip(t / 0.25, 0, 1)
    for i in range(stemmen):
        d = 1 + spreid * (2 * i / (stemmen - 1) - 1) + rng.normal(0, 0.001)
        vib = 1 + 0.006 * vib_in * np.sin(2 * np.pi * rng.uniform(5.0, 6.3) * t + rng.uniform(0, 6))
        x += saw(phase(f * d * vib))
    kast = (reso_stabiel(x, np.full(n, 300), q=1.2) + 0.8 * reso_stabiel(x, np.full(n, 1000), q=1.5)
            + 0.5 * reso_stabiel(x, np.full(n, 2500), q=1.5))
    strijk = reso_stabiel(ruis(n), f * 2, q=4) * 0.15
    return norm(lowpass(norm(kast) * body + 0.35 * norm(x) + strijk, 4200))

def klarinet(L, fcur):
    """Houtblazer: bandbegrensde blokgolf (oneven boventonen), zacht gefilterd, ademruis, licht vibrato."""
    n = int(L * SR); t = np.arange(n) / SR
    f = fcur if hasattr(fcur, '__len__') else np.full(n, fcur)
    f = f[:n] if len(f) >= n else np.interp(np.arange(n), np.arange(len(f)), f)
    x = sq(phase(f * (1 + 0.004 * np.sin(2 * np.pi * 5 * t))))
    x = lowpass(x, 2200) + 0.08 * reso_stabiel(ruis(n), f * 3, q=3)
    return norm(x)

def fluit(L, fcur):
    n = int(L * SR); t = np.arange(n) / SR
    f = fcur if hasattr(fcur, '__len__') else np.full(n, fcur)
    f = f[:n] if len(f) >= n else np.interp(np.arange(n), np.arange(len(f)), f)
    ph = phase(f * (1 + 0.005 * np.sin(2 * np.pi * 5.5 * t)))
    x = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph) + 0.12 * reso_stabiel(ruis(n), f, q=6)
    return norm(x)

def hoorn(L, fcur, helder=1.3):
    n = int(L * SR)
    f = fcur if hasattr(fcur, '__len__') else np.full(n, fcur)
    f = f[:n] if len(f) >= n else np.interp(np.arange(n), np.arange(len(f)), f)
    pts = list(zip(np.linspace(0, 1, 200), f[np.linspace(0, n - 1, 200).astype(int)]))
    return koper(L, pts, helder=helder)

def aanzet(n, a=0.04, r=0.1):
    return env([(0, 0), (min(0.3, a * SR / n), 1), (max(0.7, 1 - r * SR / n), 1), (1, 0)], n)

# =================== Krickestro ===================
def krickestro4():
    # Kricketune (x1,25) blijft de stem, maar het orkest staat nu vooraan en speelt in akkoorden:
    # violen 1 (octaaf onder Kricketune), violen 2 (terts eronder), altviolen (kwint eronder), celli + bassen;
    # fluiten en klarinetten verdubbelen de de-le-le op Kricketunes eigen hoogte; hoorns en trompetten nemen de whoop;
    # paukenroffel, bekken, groot slotakkoord (alle secties).
    k = rek(laad('kricketune'), 1.25)
    f = melodie(k, 450, 1400)
    e = volume(k, 6)
    n = len(k); T = n / SR; L = T + 0.9; out = leeg(L)
    w = int(0.79 * n)                                         # begin van de whoop
    ewhoop = np.clip((np.arange(n) - w) / (0.1 * SR), 0, 1)
    v1 = viool(T, f / 2); v2 = viool(T, f / 2 / 1.26, stemmen=6); va = viool(T, f / 3, stemmen=6)
    vc = viool(T, f / 4, stemmen=4, body=1.4); kb = viool(T, np.full(n, 73.4), stemmen=3, body=1.6)
    fl = fluit(T, f); kl = klarinet(T, f / 2)
    tr = hoorn(T, f / 2, helder=2.0); ho = hoorn(T, f / 4, helder=1.2)
    place(out, 0.55 * k, 0.0)
    place(out, 0.9 * v1 * e + 0.6 * v2 * e + 0.5 * va * e, 0.0)
    place(out, 0.45 * vc * np.maximum(e, 0.3 * aanzet(n)) + 0.3 * kb * aanzet(n, 0.2, 0.2), 0.0)
    place(out, 0.4 * fl * e * (1 - 0.5 * ewhoop) + 0.35 * kl * e, 0.0)
    place(out, (0.15 + 0.6 * ewhoop) * e * tr + (0.15 + 0.5 * ewhoop) * e * ho, 0.0)
    w0 = w / SR
    for i in range(10):
        place(out, (0.04 + 0.015 * i) * pauk(65, 0.3), w0 - 0.45 + i * 0.045)
    place(out, 0.25 * bekken(0.8), w0 + 0.1)
    akk = (196, 294, 392, 494, 587)
    S = 1.0; m = int(S * SR)
    slot = sum(viool(S, g, stemmen=5) for g in akk) + 0.8 * sum(hoorn(S, g / 2) for g in akk[:3]) + 0.5 * fluit(S, 784)
    slot = norm(slot) * np.exp(-np.arange(m) / SR / 0.35) * np.clip(np.arange(m) / (0.02 * SR), 0, 1)
    place(out, 0.7 * slot, T - 0.05)
    place(out, 0.3 * pauk(49, 0.8), T - 0.05)
    place(out, 0.2 * fonkel(L, 8, 1800, 2400, T - 0.1, L - 0.3), 0)
    return eind(galm(out, 0.12, 0.28), echo_d=0.09, g=0.2)

# =================== Hitmongroove: veel meer samba ===================
def caixa(acc=False):
    n = int(0.08 * SR); t = np.arange(n) / SR
    x = burst(0.08, 1500, 6000, 0.02 if acc else 0.012) + 0.4 * np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.02)
    return x * (1.0 if acc else 0.55)

def repinique():
    n = int(0.1 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(420 * (1 + 0.3 * np.exp(-t / 0.01))) / SR) * np.exp(-t / 0.05) + 0.3 * burst(0.1, 2000, 5000, 0.01)

def cuica(L, f0, f1):
    """Cuíca: wrijftrommel, 'oe-wie' dat glijdt."""
    n = int(L * SR)
    ph = phase(curve([(0, f0), (0.5, f1), (1, f0 * 1.1)], n))
    x = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    return norm(reso_stabiel(x, curve([(0, 600), (0.5, 1400), (1, 700)], n), q=2) + 0.3 * x) * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], n)

def hitmongroove4():
    # Volle batucada over de hele cry: surdo's (1e en 2e), caixa in 16en met accenten, repinique-roepjes,
    # tamborim, agogô, chocalho, cuíca 'oe-wie', apito-fluitjes; daarop Hitmontops tik-tik-tik (drie keer gechopt,
    # laatste een toon hoger) en zijn hele cry trager; de groove loopt door tot het einde, afsluiter + fluittriller.
    h = laad('hitmontop'); n_tik = int(0.24 * SR)
    tik = h[:n_tik] * env([(0, 1), (0.9, 1), (1, 0)], n_tik)
    s16 = 0.15; t0 = 0.45; stappen = 16; L = t0 + stappen * s16 + 0.5; out = leeg(L); perc = leeg(L)
    place(perc, 0.6 * R.apito(0.12), 0.0); place(perc, 0.6 * R.apito(0.12), 0.2)
    for i in range(4):
        place(perc, 0.7 * repinique(), 0.15 + i * 0.075)
    for i in range(stappen):
        tt = t0 + i * s16
        if i % 4 == 2: place(perc, 1.0 * R.surdo(), tt)
        if i % 4 == 0: place(perc, 0.55 * R.surdo(), tt)
        if i % 8 == 7: place(perc, 0.4 * R.surdo(0.2), tt)
        place(perc, 0.5 * caixa(acc=i % 4 in (1, 3)), tt)
        if i % 8 in (0, 3, 6): place(perc, 0.55 * R.tamborim(), tt)
        if i % 8 in (2, 5): place(perc, 0.55 * R.tamborim(), tt)
        if i % 8 in (0, 2, 5): place(perc, 0.45 * R.agogo(990 if i % 8 else 740), tt)
        place(perc, 0.28 * R.shaker(0.08), tt); place(perc, 0.18 * R.shaker(0.05), tt + s16 / 2)
    for tt in (t0 + 6 * s16, t0 + 14 * s16):
        place(perc, 0.45 * cuica(0.3, 300, 520), tt)
    place(perc, 0.4 * R.apito(0.1), t0 + 8 * s16); place(perc, 0.4 * R.apito(0.1), t0 + 8.7 * s16)
    for tt, semi in ((t0, 0), (t0 + 4 * s16, 0), (t0 + 8 * s16, 2)):
        place(out, 0.9 * (toon(tik, semi) if semi else tik), tt + s16)
    lang = tape(h, 0.72)
    place(out, 0.85 * lang, t0 + 12 * s16)
    place(out, 0.4 * E.zwiep_laag(0.3), t0 + 12 * s16 + 0.25)
    for i in range(4):
        place(perc, 0.7 * repinique(), t0 + stappen * s16 + i * 0.06)
    place(perc, 1.0 * R.surdo(0.4), t0 + stappen * s16 + 0.25)
    place(perc, 0.5 * R.apito(0.35, triller=1.0), t0 + stappen * s16 + 0.1)
    return eind(norm(out) + 0.85 * norm(perc), echo_d=0.06, g=0.15)

# =================== Krassault: meer rupsband ===================
def rol(L, tempo_pts):
    """Doorlopend rupsbandgerol: lage rommel die op het tempo van de schakels pulseert + klanken."""
    n = int(L * SR); t = np.arange(n) / SR
    tempo = curve(tempo_pts, n)
    puls = 0.5 + 0.5 * np.sin(phase(tempo))
    x = lowpass(ruis(n), 350) * (0.4 + 0.6 * puls ** 3)
    return norm(norm(x) + 0.8 * norm(R.rupsband(L, tempo_pts)))

def krassault4():
    o = band(laad('octillery'))
    o = toon(rek(o, 1.5), -4)
    f = melodie(o, 150, 900)
    n = len(o); L = n / SR + 0.5; out = leeg(L)
    staal = saw(phase(f / 2)) + 0.6 * saw(phase(f / 2 * 1.007))
    staal = reso_stabiel(staal, f * 1.5, q=3) + 0.4 * lowpass(staal, 500)
    staal = norm(drv(1.4 * norm(staal))) * volume(o, 15)
    place(out, 1.0 * o, 0.0); place(out, 0.55 * staal, 0.0)
    place(out, 0.6 * rol(n / SR + 0.3, [(0, 7), (0.6, 14), (1, 18)]), 0.0)
    sprong = 0.80 * n / SR
    place(out, 0.55 * kanon(), sprong); place(out, 0.25 * spat(), sprong + 0.05)
    place(out, 0.55 * kanon(), sprong + 0.3); place(out, 0.25 * spat(), sprong + 0.35)
    return eind(galm(out, 0.14, 0.32), echo_d=0.1, g=0.2)

# =================== Shuppetto: eind zakt ghostly weg ===================
def wegzak(L, f0):
    """Spookachtig wegzakken: toon stort snel omlaag, holle zwevende boventoon, ruis die mee omlaag zuigt."""
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.15, f0 * 0.9), (1, f0 * 0.18)], n)
    x = 0.8 * norm(lowpass(pulse(phase(f), 0.15), 1800))
    x += 0.6 * np.sin(phase(f * 4 * (1 + 0.015 * np.sin(2 * np.pi * 7 * t)))) + 0.4 * np.sin(phase(f * 6.02))
    zuig = reso_stabiel(ruis(n), curve([(0, 2500), (1, 200)], n), q=2)
    x = x + 0.5 * norm(zuig)
    return norm(x) * env([(0, 1), (0.5, 0.8), (1, 0)], n)

def shuppetto4():
    L = 2.4; out = leeg(L)
    place(out, 0.7 * knock(620, L=0.06, decay=0.012), 0.00); place(out, 0.7 * knock(500, L=0.06, decay=0.012), 0.12)
    place(out, 0.35 * touwkraak(0.45), 0.15)
    for i, f in enumerate((168, 210, 165, 210, 168, 205)):
        place(out, 0.9 * heh(0.15, f, f * 0.95), 0.45 + i * 0.15)
    place(out, 1.0 * heh(0.6, 185, 165), 1.35)
    place(out, 0.95 * wegzak(0.32, 165), 1.92)
    place(out, 0.3 * miniblip(1300), 0.75); place(out, 0.3 * miniblip(1500), 1.05)
    n = len(out)
    schaduw = lowpass(saw(phase(np.full(n, 45))), 260) * env([(0, 0), (0.4, 0.3), (0.78, 1), (0.88, 0), (1, 0)], n)
    return eind(norm(out) + 0.22 * norm(schaduw), echo_d=0.13, g=0.35)

# =================== Dundragoon: zonder het hoge eindje ===================
def dundragoon4():
    d = band(laad('dunsparce'))
    d = rek(tape(d, 0.62), 1.3)
    f = melodie(d, 100, 700)
    n = len(d); L = n / SR + 0.3; out = leeg(L)
    t = np.arange(n) / SR
    grom = saw(phase(f / 2 * (1 + 0.02 * np.sin(2 * np.pi * 3 * t)))) + 0.6 * sq(phase(f / 4))
    grom = grom * (0.75 + 0.25 * np.sin(2 * np.pi * 29 * t))
    grom = norm(drv(1.5 * norm(lowpass(grom, 1400)))) * volume(d, 20)
    place(out, 1.0 * d, 0.0); place(out, 0.6 * grom, 0.0)
    return eind(galm(out, 0.1, 0.25), echo_d=0.08, g=0.2)

# =================== Bibuilder: tikken + de echte Bidoof/Bibarel ===================
def bibuilder4():
    # staartklap + tikken (ongewijzigd), dan i.p.v. de zelfgemaakte zeur de echte lijn: Bidoofs stijgende toon
    # (stuk uit zijn cry) en dan Bibarels lange golvende val, beide lager (groter); laatste tik.
    out = leeg(3.0)
    place(out, 1.0 * staartklap(), 0.0)
    t = 0.28
    while t < 0.72:
        place(out, 1.0 * tok(rng.choice([520, 600, 690])), t)
        t += rng.choice([0.05, 0.06, 0.08])
    bd = band(laad('bidoof')); bb = band(laad('bibarel'))
    stijg = bd[int(0.1 * SR):int(0.5 * SR)]
    stijg = toon(rek(stijg, 1.2), -4)
    stijg = stijg * env([(0, 0), (0.05, 1), (0.9, 1), (1, 0)], len(stijg))
    val = bb[int(0.6 * SR):]
    val = toon(rek(val, 1.3), -4)
    val = val * env([(0, 0), (0.03, 1), (0.85, 1), (1, 0)], len(val))
    stijg = norm(stijg); val = norm(val)
    place(out, 1.0 * stijg, 0.78)
    t2 = 0.78 + len(stijg) / SR - 0.02
    place(out, 1.0 * val, t2)
    t3 = t2 + len(val) / SR
    place(out, 0.5 * tok(480), t3); place(out, 0.3 * stoot(70, 0.15), t3)
    out = out[:int((t3 + 0.2) * SR)]
    return eind(out, echo_d=0.07, g=0.2)

# =================== Solclipse: langer ===================
def solclipse4():
    s = band(laad('solrock'))
    s = toon(rek(s, 2.8), -3)
    n = len(s); L = n / SR + 0.7; out = leeg(L)
    f = melodie(s, 120, 700)
    dreun = zondreun(n / SR, [(i / 100, f[int(i / 100 * (n - 1))] / 2) for i in range(101)])
    mix = 1.0 * s + 0.6 * dreun
    donker = env([(0, 1), (0.4, 1), (0.6, 0.12), (0.7, 0.12), (0.74, 1), (1, 1)], n)
    mix = donker * mix + (1 - donker) * 0.5 * lowpass(mix, 250)
    place(out, mix, 0.0)
    place(out, 0.3 * schuur(n / SR), 0.0)
    m = int(0.9 * SR); t = np.arange(m) / SR
    ring = (np.sin(2 * np.pi * 1760 * t) + 0.5 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t / 0.22)
    place(out, 0.3 * ring, 0.72 * n / SR); place(out, 0.3 * corona(0.8), 0.7 * n / SR)
    place(out, 0.3 * pauk(45, 0.8), 0.72 * n / SR)
    return eind(galm(out, 0.16, 0.34), echo_d=0.1, g=0.2)

# =================== Batango: vleerhond, geen vogel ===================
def krakeel(L, f):
    """Vleerhond-gekrakeel: schor, raspend, veel ruis en weinig zuivere toon, zoemende AM; klein toonverloop."""
    n = int(L * SR); t = np.arange(n) / SR
    fc = curve([(0, f), (0.4, f * 1.1), (1, f * 0.9)], n)
    toon_ = saw(phase(fc)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 75 * t)))
    rasp = reso_stabiel(ruis(n), fc * 2.2, q=2.5)
    x = 0.5 * norm(toon_) + norm(rasp)
    x = reso_stabiel(x, np.full(n, 1800), q=1.5) + 0.4 * x
    return norm(drv(2.0 * norm(x))) * env([(0, 0), (0.06, 1), (0.6, 0.8), (1, 0)], n)

def tongklik():
    n = int(0.012 * SR); t = np.arange(n) / SR
    return hp(ruis(n), 2000) * np.exp(-t / 0.002)

def batango4():
    # Ondersteboven in de boom: tongklikjes (vleerhonden klikken met hun tong), schor gekrakeel dat aanzwelt en
    # afknapt, HAP in een vrucht, leegslurpen, ruzie: raspende krijsen door elkaar, één honk, vleugels slaan dicht,
    # stroomzoem. Geen toon-trapjes meer (die klonken als vogel).
    L = 2.3; out = leeg(L)
    for tt in (0.0, 0.03, 0.2, 0.23):
        place(out, 0.5 * tongklik(), tt)
    kr = leeg(0.65); t = 0.0
    while t < 0.55:
        place(kr, 0.7 * krakeel(rng.uniform(0.06, 0.12), rng.uniform(600, 950)), t)
        t += rng.uniform(0.05, 0.1)
    kr = norm(kr) * env([(0, 0.2), (0.85, 1), (0.86, 0), (1, 0)], len(kr))
    place(out, 0.85 * kr, 0.25)
    place(out, 0.9 * R.hap(), 0.95)
    place(out, 0.7 * R.slurp(0.45), 1.06)
    for tt in (1.5, 1.6, 1.66, 1.78, 1.86):
        place(out, 0.75 * krakeel(rng.uniform(0.08, 0.14), rng.uniform(550, 900)), tt)
    place(out, 0.55 * honk(0.28, 230), 1.95)
    place(out, 0.5 * vleugelflap(), 2.12); place(out, 0.4 * vleugelflap(), 2.2)
    n = len(out); tt_ = np.arange(n) / SR
    zoem = np.sign(np.sin(2 * np.pi * 60 * tt_)) * sq(2 * np.pi * 1200 * tt_) * env([(0, 0), (0.6, 0), (0.75, 1), (1, 0)], n)
    return eind(norm(out) + 0.06 * zoem, echo_d=0.07, g=0.22)

# =================== Ledinaut: de Ledian-cry als basis ===================
def ledinaut4():
    # De hele Ledian-cry is de ruggengraat: lager (bandje x0,65) en x3,5 uitgerekt tot ±2,1 s, en alles gebeurt
    # tegelijk met hem: koper en strijkers spelen zijn gemeten melodie mee (heldhaftig), pauk op zijn noten,
    # kosmische laag (zwevend akkoord, ringmodulatie-glans, sterren) zwelt mee, onder zijn laatste noot stijgt de raket.
    led = band(laad('ledian'))
    g = rek(tape(led, 0.65), 3.5)
    n = len(g); T = n / SR; L = T + 0.5; out = leeg(L)
    f = melodie(g, 250, 1100)
    e = np.maximum(volume(g, 25), 0.7 * volume(g, 200))
    t = np.arange(n) / SR
    place(out, 1.0 * g, 0.0)
    place(out, 0.75 * hoorn(T, f / 2, helder=2.0) * e + 0.45 * hoorn(T, f / 4, helder=1.2) * e, 0.0)
    place(out, 0.4 * viool(T, f / 2, stemmen=6) * e, 0.0)
    df = np.abs(np.diff(np.log(f + 1)))
    noten = [i for i in range(1, n - 1) if df[i - 1] > 0.08][::1]
    laatst = -1e9
    for i in noten:
        if i - laatst > 0.25 * SR:
            place(out, 0.15 * pauk(55, 0.4), i / SR); laatst = i
    glans = sum(np.sin(2 * np.pi * h * t * (1 + 0.004 * np.sin(2 * np.pi * 0.8 * t + h))) for h in (523, 659, 784, 988))
    ring = g * np.sin(2 * np.pi * 900 * t)
    kos = norm(glans) * env([(0, 0.1), (0.6, 0.6), (1, 1)], n) + 0.3 * norm(lowpass(ring, 3500))
    place(out, 0.22 * kos, 0.0)
    place(out, 0.45 * raketzoem(1.0), T - 0.7)
    place(out, 0.3 * fonkel(L, 18, 1700, 2400, 0.5, L - 0.25), 0)
    return eind(galm(out, 0.12, 0.28), echo_d=0.09, g=0.2)

SOORTEN4 = [('hitmongroove', hitmongroove4), ('krassault', krassault4), ('shuppetto', shuppetto4),
            ('dundragoon', dundragoon4), ('bibuilder', bibuilder4), ('krickestro', krickestro4),
            ('solclipse', solclipse4), ('batango', batango4), ('ledinaut', ledinaut4)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN4:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r4')
