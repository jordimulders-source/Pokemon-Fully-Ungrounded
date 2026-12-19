#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon', ronde 3 (19 dec): remixen van de cry van de voorganger.

Jordi over r2 (letterlijk, per soort in docs/concept/cries/README.md), o.a.: "Hitmongroove zou een remix mogen zijn van
de hitmontop cry maar dan beetje samba achtig en een stuk langer" · "Krickestro is geen goede remix van de delelewhoop.
Pak het geluid erbij van Kricketune en remix die echt orchestraal, of lukt dat niet?"
Daarom hier (anders dan bij nieuwe soorten, zie docs/lessen/CRIES.md) de echte cry van de voorganger als basis:
time-stretch (phase vocoder), toonhoogte, lagen eronder die de gemeten melodie en het volumeverloop van het origineel
volgen (orkest, samba, koper), plus de typelagen uit r1/r2.
Sunova (r2) en Lunacrim (r1) zijn goedgekeurd en zitten hier niet in.
Gebruik: python3 tools/grounded/fu_cries_evos3.py [uitmap]
"""
import sys, os, wave
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import fu_cries_evos as E
from fu_cries_evos import (SR, place, lowpass, write, knock, curve, phase, hp, env, norm, burst, eind, reso_stabiel,
                           stoot, bel, saw, pulse, sq, drv, leeg, ruis, fonkel, strijkers, koper, pauk, bekken,
                           metaalklank, kanon, spat, zondreun, schuur, corona, raketzoem, fanfare, staartklap, tok, zeur,
                           heh, touwkraak, miniblip, windruk, dopplergil, vonk, colugokwiek, honk, vleugelflap, whoop)

rng = np.random.default_rng(91)
ROOT = os.path.join(os.path.dirname(__file__), '..', '..')

# ---------- origineel inlezen en bewerken ----------
def laad(naam):
    w = wave.open(os.path.join(ROOT, 'sound/direct_sound_samples/cries', naam + '.wav'))
    sr = w.getframerate(); b = w.readframes(w.getnframes())
    x = (np.frombuffer(b, np.uint8).astype(float) - 128) / 128 if w.getsampwidth() == 1 else np.frombuffer(b, np.int16) / 32768
    n = int(len(x) * SR / sr)
    x = np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x)       # naar 13379 Hz, zelfde toonhoogte
    x = x - lowpass(x, 40)
    return norm(x)

def band(x, lo=60, hi=5000):
    return hp(lowpass(x, hi), lo)

def tape(x, factor):
    """Bandje langzamer (factor < 1): lager én langer, zoals een groter dier."""
    n = int(len(x) / factor)
    return np.interp(np.arange(n) * factor, np.arange(len(x)), x)

def rek(x, factor, N=512, H=128):
    """Phase vocoder: factor x zo lang, zelfde toonhoogte. De synthese-hop (H x factor) moet ruim kleiner zijn dan
    het venster, anders vallen er gaatjes tussen de frames (= geratel); daarom wordt H zo nodig verkleind."""
    H = min(H, max(16, int(N / (4 * factor))))
    win = np.hanning(N)
    x = np.concatenate([np.zeros(N), x, np.zeros(N)])
    frames = [np.fft.rfft(win * x[i:i + N]) for i in range(0, len(x) - N, H)]
    Hs = int(round(H * factor))
    k = np.arange(N // 2 + 1); omega = 2 * np.pi * k * H / N
    out = np.zeros(len(frames) * Hs + N); wsum = np.zeros_like(out)
    acc = np.angle(frames[0]); vorige = np.angle(frames[0])
    for t, X in enumerate(frames):
        if t:
            d = np.angle(X) - vorige - omega
            d = (d + np.pi) % (2 * np.pi) - np.pi
            acc = acc + (omega + d) * Hs / H
            vorige = np.angle(X)
        y = np.fft.irfft(np.abs(X) * np.exp(1j * acc), N) * win
        out[t * Hs:t * Hs + N] += y; wsum[t * Hs:t * Hs + N] += win ** 2
    out = out / np.maximum(wsum, 1e-3)
    return out[int(N * factor):]

def toon(x, semi):
    """Toonhoogte verschuiven, lengte gelijk."""
    r = 2 ** (semi / 12)
    return tape(rek(x, r), r)

def volume(x, ms=8):
    e = np.sqrt(np.clip(lowpass(x ** 2, 1000 / ms), 0, None))
    return np.clip(e, 0, None) / (e.max() + 1e-9)

def melodie(x, lo, hi, stap=0.01):
    """Gemeten melodielijn: sterkste piek tussen lo en hi per 10 ms (stille stukken houden de vorige toon)."""
    N = int(0.04 * SR); h = int(stap * SR); fr = np.fft.rfftfreq(4096, 1 / SR); m = (fr > lo) & (fr < hi)
    e = volume(x); f = []; last = (lo + hi) / 2
    for i in range(0, len(x), h):
        seg = x[i:i + N]
        if len(seg) < N // 2 or e[min(i, len(e) - 1)] < 0.08:
            f.append(last); continue
        X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 4096))
        last = fr[m][np.argmax(X[m])]; f.append(last)
    f = np.array(f)
    f = np.array([np.median(f[max(0, i - 2):i + 3]) for i in range(len(f))])
    return np.interp(np.arange(len(x)), np.arange(len(f)) * h, f)

def galm(x, d=0.11, g=0.3, k=3):
    out = np.concatenate([x, np.zeros(int(d * k * SR))])
    for i in range(1, k + 1):
        o = int(d * i * SR); out[o:o + len(x)] += (g ** i) * lowpass(x, 3000 - 400 * i)
    return out

# =================== Krickestro: Kricketune orkestraal ===================
def krickestro3():
    # Origineel Kricketune (de-le-le-le… whoop) blijft de stem, iets langzamer (x1,25, zelfde toon). Eronder het
    # orkest dat precies zijn melodie en zijn volumeverloop volgt: strijkers een octaaf lager, koper twee octaven lager,
    # celli/contrabassen op de grondtoon; de whoop krijgt de hele sectie, paukenroffel ervoor, bekken + slotakkoord.
    k = rek(laad('kricketune'), 1.25)
    f = melodie(k, 450, 1400)
    e = volume(k, 6)
    n = len(k); L = n / SR + 0.7; out = leeg(L)
    s1 = strijkers(n / SR, [(i / 200, f[int(i / 200 * (n - 1))] / 2) for i in range(201)], stemmen=6, wah=(1400, 2600))
    s2 = strijkers(n / SR, [(i / 200, f[int(i / 200 * (n - 1))] / 3) for i in range(201)], stemmen=4, wah=(800, 1600))
    k1 = koper(n / SR, [(i / 200, f[int(i / 200 * (n - 1))] / 4) for i in range(201)], helder=1.4)
    bas = strijkers(n / SR, [(0, 73), (1, 73)], stemmen=3, wah=(300, 400))
    place(out, 0.9 * k, 0.0)
    place(out, 0.8 * s1 * e, 0.0); place(out, 0.45 * s2 * e, 0.0); place(out, 0.5 * k1 * e, 0.0)
    place(out, 0.35 * bas * env([(0, 0), (0.1, 1), (0.95, 1), (1, 0)], n), 0.0)
    w0 = 1.3 * 1.25 * 0.79                                         # de whoop begint op ±79 % van Kricketune
    for i in range(8):
        place(out, (0.04 + 0.015 * i) * pauk(65, 0.3), w0 - 0.35 + i * 0.045)
    place(out, 0.22 * bekken(0.8), w0 + 0.1)
    m = int(0.9 * SR); t = np.arange(m) / SR
    slot = sum(np.sin(2 * np.pi * g * t) + 0.3 * saw(2 * np.pi * g * t) for g in (196, 294, 392, 494, 587))
    place(out, 0.35 * norm(lowpass(slot, 3000)) * np.exp(-t / 0.3), n / SR - 0.05)
    place(out, 0.25 * pauk(49, 0.8), n / SR - 0.05)
    place(out, 0.25 * fonkel(L, 8, 1800, 2400, n / SR - 0.1, L - 0.3), 0)
    return eind(galm(out, 0.12, 0.28), echo_d=0.09, g=0.2)

# =================== Hitmongroove: Hitmontop als samba ===================
def surdo(L=0.35):
    n = int(L * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(60 * (1 + 0.5 * np.exp(-t / 0.015))) / SR) * np.exp(-t / 0.12)

def tamborim():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (knock(900, 0.05, 0.01) + 0.4 * burst(0.05, 2000, 5000, 0.006)) * 0.8

def agogo(f):
    n = int(0.18 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.4 * t)) * np.exp(-t / 0.06)

def shaker(L=0.06):
    return burst(L, 3500, 6000, 0.015)

def apito(L, f=2300, triller=0.0):
    """Sambafluitje: hoge fluittoon, optioneel triller (de 'prrrt')."""
    n = int(L * SR); t = np.arange(n) / SR
    am = 1 - triller * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * t)))
    x = np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 28 * t)) + 0.15 * burst(L, 2000, 4000, 10)
    return norm(lowpass(x * am, 3500)) * env([(0, 0), (0.05, 1), (0.9, 1), (1, 0)], n)

def hitmongroove3():
    # Hitmontop = drie hoge tikken + lage brom. Remix in samba (±100 bpm, 16e = 0,15 s), 2 maten:
    # apito-fluitje telt af, dan het 'tik-tik-tik'-deel van Hitmontop drie keer gechopt op de groove (laatste keer
    # een toon hoger), surdo op de tel, tamborim, agogô, shaker, berimbau-DONG uit r1/r2; eind: de hele Hitmontop-cry
    # langzaam (x1,4, lager) als draaiende tol, landing + fluittriller.
    h = laad('hitmontop'); n_tik = int(0.24 * SR)
    tik = h[:n_tik] * env([(0, 1), (0.9, 1), (1, 0)], n_tik)
    s16 = 0.15; L = 2.9; out = leeg(L)
    place(out, 0.35 * apito(0.12), 0.0); place(out, 0.35 * apito(0.12), 0.18)
    t0 = 0.4
    for i in range(16):                                       # 2 maten groove
        tt = t0 + i * s16
        if i % 4 == 2: place(out, 0.8 * surdo(), tt)
        if i % 4 == 0: place(out, 0.35 * surdo(), tt)
        if i in (0, 3, 6, 8, 10, 13): place(out, 0.35 * tamborim(), tt)
        if i in (0, 2, 5, 8, 11, 13): place(out, 0.25 * agogo(990 if i % 3 else 740), tt)
        place(out, 0.12 * shaker(), tt)
    for i, (tt, semi) in enumerate(((t0, 0), (t0 + 4 * s16, 0), (t0 + 8 * s16, 2))):
        place(out, 0.9 * (toon(tik, semi) if semi else tik), tt + s16)
    place(out, 0.7 * E.berimbau(0.5, 98), t0 + 12 * s16)
    lang = tape(h, 0.72)
    place(out, 0.85 * lang, t0 + 13 * s16)
    place(out, 0.5 * E.zwiep_laag(0.3), t0 + 13 * s16 + 0.25)
    place(out, 0.5 * E.aarde(0.35), L - 0.5)
    place(out, 0.3 * apito(0.35, triller=1.0), L - 0.45)
    return eind(out, echo_d=0.07, g=0.18)

# =================== Krassault: Octillery groter en epischer, rupsband erdoor ===================
def rupsband(L, tempo_pts):
    out = leeg(L); t = 0.0
    while t < L - 0.1:
        place(out, rng.uniform(0.5, 1) * metaalklank(rng.choice([520, 610, 700])), t)
        place(out, 0.4 * knock(140, 0.06, 0.02), t)
        tempo = np.interp(t / L, [p[0] for p in tempo_pts], [p[1] for p in tempo_pts])
        t += 1 / tempo
    return out

def krassault3():
    # Octillery (ruis-inzet, lange toon, sprong omhoog) x1,5 trager én 4 halve tonen lager (groter), een octaaf lager
    # verdubbeld met staal (zaag door metaalresonantie die de gemeten melodie volgt), rupsband die de hele cry door
    # rammelt (versnelt), de sprong omhoog = twee kanonschoten, lange galm.
    o = band(laad('octillery'))
    o = toon(rek(o, 1.5), -4)
    f = melodie(o, 150, 900)
    n = len(o); L = n / SR + 0.5; out = leeg(L)
    t = np.arange(n) / SR
    staal = saw(phase(f / 2)) + 0.6 * saw(phase(f / 2 * 1.007))
    staal = reso_stabiel(staal, f * 1.5, q=3) + 0.4 * lowpass(staal, 500)
    staal = norm(drv(1.4 * norm(staal))) * volume(o, 15)
    place(out, 1.0 * o, 0.0); place(out, 0.55 * staal, 0.0)
    place(out, 0.35 * rupsband(n / SR, [(0, 7), (0.6, 14), (1, 18)]), 0.0)
    sprong = 0.80 * n / SR
    place(out, 0.55 * kanon(), sprong); place(out, 0.25 * spat(), sprong + 0.05)
    place(out, 0.55 * kanon(), sprong + 0.3); place(out, 0.35 * spat(), sprong + 0.35)
    return eind(galm(out, 0.14, 0.32), echo_d=0.1, g=0.2)

# =================== Shuppetto: r2, lager en langer ===================
def shuppetto3():
    L = 2.6; out = leeg(L)
    place(out, 0.7 * knock(620, L=0.06, decay=0.012), 0.00); place(out, 0.7 * knock(500, L=0.06, decay=0.012), 0.12)
    place(out, 0.35 * touwkraak(0.45), 0.15)
    for i, f in enumerate((168, 210, 165, 210, 168, 205)):
        place(out, 0.9 * heh(0.15, f, f * 0.95), 0.45 + i * 0.15)
    place(out, 1.0 * heh(1.25, 185, 85), 1.35)
    place(out, 0.3 * miniblip(1300), 0.75); place(out, 0.3 * miniblip(1500), 1.05)
    n = len(out)
    schaduw = lowpass(saw(phase(np.full(n, 45))), 260) * env([(0, 0), (0.4, 0.3), (0.85, 1), (1, 0)], n)
    return eind(norm(out) + 0.22 * norm(schaduw), echo_d=0.12, g=0.32)

# =================== Skinguin: snel een piste af ===================
def carve(L, f0, f1):
    """Ski die in de sneeuw snijdt: ruis door een bandfilter dat meebeweegt met de bocht ('sjjjwww')."""
    n = int(L * SR)
    x = reso_stabiel(ruis(n), curve([(0, f0), (0.5, f1), (1, f0 * 0.9)], n), q=1.6)
    korrel = hp(ruis(n), 3000) * (rng.random(n) < 0.08)              # sneeuwkorrels
    return norm(norm(x) + 0.4 * korrel) * env([(0, 0), (0.25, 1), (0.7, 0.8), (1, 0)], n)

def skinguin3():
    # afzetten (twee stokprikken), dan bochten links-rechts die steeds sneller en hoger gaan (snelheid), fluitende
    # wind die meestijgt, korte sprong (even stil, landing), afremmen met een harde sneeuwspray; klein
    # Delibird-trompetje (r2) als 'jippie' op het eind.
    L = 2.4; out = leeg(L)
    place(out, 0.5 * knock(1500, 0.04, 0.006), 0.0); place(out, 0.5 * knock(1400, 0.04, 0.006), 0.12)
    t, d, f = 0.2, 0.32, 900
    while t < 1.35:
        place(out, 0.9 * carve(d * 1.1, f, f * 1.9), t)
        t += d; d = max(0.17, d * 0.85); f *= 1.12
    n = int(1.45 * SR)
    wind = reso_stabiel(ruis(n), curve([(0, 500), (1, 1800)], n), q=4)
    place(out, 0.35 * norm(wind) * env([(0, 0), (0.8, 1), (1, 0)], n), 0.15)
    place(out, 0.6 * stoot(70, 0.2), 1.5)
    n = int(0.45 * SR)
    stop = reso_stabiel(ruis(n), curve([(0, 2500), (1, 1200)], n), q=1.0)
    place(out, 1.0 * norm(stop) * env([(0, 0), (0.05, 1), (0.5, 0.7), (1, 0)], n), 1.55)
    place(out, 0.45 * E.trompetroep(0.35, [(0, 350), (0.4, 560), (1, 500)]), 1.95)
    return eind(out, echo_d=0.08, g=0.2)

# =================== Dundragoon: Dunsparce trager, luier, groter, sterker ===================
def dundragoon3():
    # Dunsparce x2 trager (bandje: lager en luier) + x1,3 extra gerekt; een octaaf lager verdubbeld met een ruwe
    # drakengrom die zijn melodie volgt; trage wiebel; gaap aan het eind uit r2.
    d = band(laad('dunsparce'))
    d = rek(tape(d, 0.62), 1.3)
    f = melodie(d, 100, 700)
    n = len(d); L = n / SR + 0.6; out = leeg(L)
    t = np.arange(n) / SR
    grom = saw(phase(f / 2 * (1 + 0.02 * np.sin(2 * np.pi * 3 * t)))) + 0.6 * sq(phase(f / 4))
    grom = grom * (0.75 + 0.25 * np.sin(2 * np.pi * 29 * t))
    grom = norm(drv(1.5 * norm(lowpass(grom, 1400)))) * volume(d, 20)
    place(out, 1.0 * d, 0.0); place(out, 0.6 * grom, 0.0)
    place(out, 0.4 * E.boortje(0.22), n / SR - 0.1)
    return eind(galm(out, 0.1, 0.25), echo_d=0.08, g=0.2)

# =================== Alphyena: Mightyena-gegrom, machtiger, met hyenagegiechel ===================
def hyenagiechel(L, f):
    """Hyena-'giggle': hoge nasale noot die kort omhoog en weer omlaag schiet (hi-hi), ruw."""
    n = int(L * SR); t = np.arange(n) / SR
    ph = phase(curve([(0, f * 0.85), (0.35, f * 1.15), (1, f * 0.8)], n))
    x = saw(ph) + 0.5 * pulse(ph, 0.25)
    x = reso_stabiel(x, np.full(n, f * 2.5), q=3) + 0.4 * reso_stabiel(x, np.full(n, 2600), q=2) + 0.2 * x
    return norm(drv(1.6 * norm(x))) * env([(0, 0), (0.12, 1), (0.5, 0.7), (1, 0)], n)

def alphyena3():
    # Mightyena's knorrige snauw, 3 halve tonen lager en x1,3 trager, met een lage grom-laag die zijn volume volgt
    # (machtiger); dan het typische hyenagegiechel (hi-hi-hi-hi, steeds sneller, kort omhoog-omlaag per noot) over
    # de grom heen; slot: het staartje van Mightyena nog eens, laag.
    m = band(laad('mightyena'))
    m2 = toon(rek(m, 1.3), -3)
    n = len(m2); L = n / SR + 1.4; out = leeg(L)
    t = np.arange(n) / SR
    grom = lowpass(saw(phase(np.full(n, 70))) * (0.5 + 0.5 * np.sin(2 * np.pi * 26 * t)), 500) * volume(m2, 20)
    place(out, 1.0 * m2, 0.0); place(out, 0.5 * norm(grom), 0.0)
    t0, stap, f = n / SR * 0.72, 0.12, 900
    while t0 < L - 0.45:
        place(out, 0.75 * hyenagiechel(stap * 0.8, f), t0)
        t0 += stap; stap = max(0.07, stap * 0.93); f *= 0.985
    m_l = len(out); tt = np.arange(m_l) / SR
    grom2 = lowpass(saw(phase(np.full(m_l, 62))) * (0.5 + 0.5 * np.sin(2 * np.pi * 22 * tt)), 450)
    grom2 *= env([(0, 0), (0.45, 0), (0.55, 1), (0.9, 1), (1, 0)], m_l)
    staart = toon(m[int(0.62 * len(m)):], -5)
    place(out, 0.8 * staart, L - 0.45)
    return eind(norm(out) + 0.3 * norm(grom2), echo_d=0.09, g=0.24)

# =================== Bibuilder: tikken + Bidoof/Bibarel-motief ===================
def bibuilder3():
    # tikken blijven (Jordi: "super vet"), dan het Bidoof-motief (toon stijgt 260 -> 390, springt op naar ±1000 en
    # zakt iets) en het Bibarel-slot (lange golvende toon die van ±720 omlaag zakt naar ±300), beide als bever-zeur,
    # een kwint lager (groter); laatste tik.
    L = 2.4; out = leeg(L)
    place(out, 1.0 * staartklap(), 0.0)
    t = 0.28
    while t < 0.72:
        place(out, 1.0 * tok(rng.choice([520, 600, 690])), t)
        t += rng.choice([0.05, 0.06, 0.08])
    place(out, 0.8 * zeur(0.5, [(0, 175), (0.7, 260), (1, 255)]), 0.78)
    place(out, 0.8 * zeur(0.3, [(0, 560), (0.5, 680), (1, 640)]), 1.26)
    n = int(0.75 * SR)
    pts = [(i / 40, (480 - 280 * i / 40) * (1 + 0.06 * np.sin(i / 40 * 2 * np.pi * 4))) for i in range(41)]
    place(out, 0.85 * zeur(0.75, pts), 1.52)
    place(out, 0.8 * tok(480), 2.2); place(out, 0.5 * stoot(70, 0.15), 2.2)
    return eind(out, echo_d=0.07, g=0.2)

# =================== Solclipse: Solrock langer, epischer, eclips ===================
def solclipse3():
    # Solrock x2,2 trager (zelfde toon) en 3 halve tonen lager, verdubbeld met de zon-dreun die zijn melodie
    # een octaaf lager volgt; halverwege schuift de maan ervoor: filter sluit, alles wordt donker en dun (de eclips),
    # dan breekt het licht door: diamantring + coronavlam, dreun komt vol terug.
    s = band(laad('solrock'))
    s = toon(rek(s, 2.2), -3)
    n = len(s); L = n / SR + 0.6; out = leeg(L)
    f = melodie(s, 120, 700)
    dreun = zondreun(n / SR, [(i / 100, f[int(i / 100 * (n - 1))] / 2) for i in range(101)])
    mix = 1.0 * s + 0.6 * dreun
    donker = env([(0, 1), (0.4, 1), (0.6, 0.12), (0.7, 0.12), (0.74, 1), (1, 1)], n)
    mix = donker * mix + (1 - donker) * 0.5 * lowpass(mix, 250)
    place(out, mix, 0.0)
    place(out, 0.3 * schuur(n / SR), 0.0)
    m = int(0.8 * SR); t = np.arange(m) / SR
    ring = (np.sin(2 * np.pi * 1760 * t) + 0.5 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t / 0.2)
    place(out, 0.3 * ring, 0.72 * n / SR); place(out, 0.3 * corona(0.7), 0.7 * n / SR)
    place(out, 0.3 * pauk(45, 0.8), 0.72 * n / SR)
    return eind(galm(out, 0.15, 0.32), echo_d=0.1, g=0.2)

# =================== Volugo: r2 met langer gliden ===================
def volugo3():
    L = 2.3; out = leeg(L)
    for i, f in enumerate((560, 640, 840)):
        place(out, 0.8 * colugokwiek(0.08 if i < 2 else 0.14, [(0, f), (1, f * 1.08)]), i * 0.09)
    place(out, 0.9 * windruk(1.25), 0.3)
    place(out, 1.0 * dopplergil(0.75, 700), 1.25)
    for _ in range(9):
        place(out, rng.uniform(0.3, 0.6) * vonk(), rng.uniform(1.65, 2.15))
    return eind(out, echo_d=0.08, g=0.24)

# =================== Batango: meer fruitvampier ===================
def krijs(L, f):
    """Vleerhond-krijs: schel, raspend gekrakeel (zaag + snelle ruis-AM), schiet omhoog."""
    n = int(L * SR); t = np.arange(n) / SR
    ph = phase(curve([(0, f * 0.8), (0.3, f * 1.2), (1, f)], n))
    x = saw(ph) * (0.6 + 0.4 * norm(lowpass(ruis(n), 150)))
    x = reso_stabiel(x, np.full(n, 2400), q=2) + 0.3 * x
    return norm(drv(1.8 * norm(x))) * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], n)

def slurp(L=0.4):
    """Fruit leegzuigen: natte zuigklank (ruis door een filter dat omlaag glijdt, met bubbelende AM)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = reso_stabiel(ruis(n), curve([(0, 1800), (1, 500)], n), q=5) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t))
    return norm(x) * env([(0, 0), (0.1, 1), (0.8, 0.8), (1, 0)], n)

def hap():
    """Beet in een rijpe vrucht: knapje + sappig spatje."""
    n = int(0.12 * SR); t = np.arange(n) / SR
    return norm(burst(0.12, 800, 3000, 0.01) + 0.5 * reso_stabiel(ruis(n), np.full(n, 1200), q=6) * np.exp(-t / 0.04))

def batango3():
    # Fruitvampier: ondersteboven kwetter-trapjes (Emolga) zwellen aan en knappen af, dan een HAP in een vrucht,
    # leegzuigen (slurp), ruziënde vleerhond-krijsen (schel gekrakeel), één honk, vleugels slaan dicht, stroomzoem.
    L = 2.2; out = leeg(L); t = 0.0
    while t < 0.5:
        b = rng.uniform(1300, 1700)
        for j, m in enumerate((1.0, 1.12, 1.45)):
            place(out, 0.6 * E.kwetter_vleer(0.05, b * m), t + j * 0.045)
        t += 0.17
    out = 0.8 * norm(out)
    out *= env([(0, 0.25), (0.23, 1), (0.235, 0.0), (1, 0)], len(out))
    place(out, 0.9 * hap(), 0.55)
    place(out, 0.7 * slurp(0.45), 0.66)
    for i, tt in enumerate((1.12, 1.24, 1.33, 1.47)):
        place(out, 0.75 * krijs(rng.uniform(0.09, 0.14), rng.uniform(900, 1300)), tt)
    place(out, 0.6 * honk(0.3, 250), 1.62)
    place(out, 0.5 * vleugelflap(), 1.95); place(out, 0.4 * vleugelflap(), 2.05)
    n = len(out); tt = np.arange(n) / SR
    zoem = np.sign(np.sin(2 * np.pi * 60 * tt)) * sq(2 * np.pi * 1200 * tt) * env([(0, 0), (0.5, 0), (0.7, 1), (1, 0)], n)
    return eind(norm(out) + 0.07 * zoem, echo_d=0.07, g=0.22)

# =================== Ledinaut: Ledian-remix, ±3 s, heldhaftig en kosmisch ===================
def ledinaut3():
    # Ledian origineel als opening; dan zijn melodie (gemeten) x2,5 trager als heldenfanfare (koper + strijkers) met
    # het origineel gerekt eronder; slotnoot lang vast, raket stijgt op, kosmische glans (zwevend akkoord + sterren).
    led = band(laad('ledian'))
    L = 2.75; out = leeg(L)
    place(out, 0.9 * led, 0.0)
    g = rek(led, 2.5); n = len(g)
    f = melodie(g, 300, 1300)
    t0 = len(led) / SR + 0.08
    pts = [(i / 150, f[int(i / 150 * (n - 1))] / 2) for i in range(151)]
    e = volume(g, 10)
    place(out, 0.45 * g, t0)
    place(out, 0.8 * koper(n / SR, pts, helder=2.0) * e, t0)
    place(out, 0.5 * strijkers(n / SR, pts, stemmen=5, wah=(1500, 3000)) * e, t0)
    t1 = t0 + n / SR - 0.05
    slot = f[-int(0.1 * SR):].mean() / 2
    place(out, 0.9 * koper(1.0, [(0, slot), (1, slot)], helder=2.0), t1)
    place(out, 0.5 * koper(1.0, [(0, slot * 1.5), (1, slot * 1.5)], helder=1.6), t1)
    place(out, 0.4 * pauk(55, 0.6), t1)
    place(out, 0.55 * raketzoem(1.1), t1 + 0.3)
    m = int((L - t1) * SR); t = np.arange(m) / SR
    glans = sum(np.sin(2 * np.pi * h * t * (1 + 0.004 * np.sin(2 * np.pi * 0.8 * t + h))) for h in (784, 988, 1175))
    place(out, 0.25 * norm(glans) * env([(0, 0), (0.4, 1), (1, 0)], m), t1)
    place(out, 0.3 * fonkel(L, 16, 1700, 2400, t1, L - 0.25), 0)
    return eind(galm(out, 0.12, 0.28), echo_d=0.09, g=0.2)

SOORTEN3 = [('hitmongroove', hitmongroove3), ('krassault', krassault3), ('shuppetto', shuppetto3),
            ('skinguin', skinguin3), ('dundragoon', dundragoon3), ('alphyena', alphyena3), ('bibuilder', bibuilder3),
            ('krickestro', krickestro3), ('solclipse', solclipse3), ('volugo', volugo3), ('batango', batango3),
            ('ledinaut', ledinaut3)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN3:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r3')
