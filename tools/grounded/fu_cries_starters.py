#!/usr/bin/env python3
"""Cries starters (prototype-batch, 18 dec), zelfde aanpak als de goedgekeurde Gnome-lijn:
synth-motiefje (pulsgolf, helder), geen stem, typelaag erachter. Bouwstenen uit fu_cries.py.

Per lijn één motief; elke evolutie lager, zwaarder en met een extra stap.
  Fighting (Palpaca, Llamauler, Cholucha): stuiterend "meh-HEH!" met een stoot (kick) op de klemtoon.
  Dark (Bandolingo, Coathief, Vigiloot): snel gekwetter, dan een sluwe glijder omlaag.
  Psychic (Nocticue, Moonkey, Curiqui): hoe-oe met vibrato, glijdt omhoog; zweverige belletjes.
Gebruik: python3 tools/grounded/fu_cries_starters.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import fu_cries as fc
from fu_cries import SR, tone as _tone, tik, mixdown, place, lowpass, finish2, write, ENV

rng = np.random.default_rng(11)

def tone(*a, **k):
    return _tone(*a, helder=True, **k)

def vib(dur, f_lo, f_hi, depth=0.03, rate=7.0, pts=60):
    """Toonverloop f_lo -> f_hi (zachte glijder) met vibrato, als puntenlijst voor tone()."""
    out = []
    for i in range(pts + 1):
        x = i / pts
        base = f_lo + (f_hi - f_lo) * (1 - (1 - x) ** 2)
        out.append((x, base * (1 + depth * min(1, x * 3) * np.sin(2 * np.pi * rate * x * dur))))
    return out

# ---------- typelagen ----------
def stoot(f=70, L=0.16):
    """Fighting: korte vuiststoot = kick (toonval) + klapje."""
    n = int(L * SR); t = np.arange(n) / SR
    fr = f * (1 + 2.5 * np.exp(-t / 0.012))
    kick = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / 0.05)
    klap = lowpass(rng.normal(0, 1, n), 2500) * np.exp(-t / 0.008)
    return kick + 0.35 * klap

def bel(fr, L=0.5):
    """Psychic: zweverig belletje (sinus + inharmonische boventoon, langzame zweving)."""
    n = int(L * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * fr * t) * (1 + 0.3 * np.sin(2 * np.pi * 5 * t)) + 0.4 * np.sin(2 * np.pi * fr * 2.76 * t)
    return x * np.exp(-t / (L / 3)) * np.minimum(1, t / 0.01)

def glans(n, start, aantal, lo, hi):
    out = np.zeros(n)
    for i in range(aantal):
        place(out, rng.uniform(0.5, 1) * bel(rng.uniform(lo, hi), 0.35), start + i * 0.07 + rng.uniform(0, 0.03))
    return out

def sterren(n, dichtheid=30):
    """Cosmic (Curiqui): fijne, hoge fonkelingen verspreid over de cry."""
    out = np.zeros(n)
    for _ in range(int(n / SR * dichtheid)):
        place(out, rng.uniform(0.2, 0.6) * bel(rng.uniform(2200, 3400), 0.15), rng.uniform(0, n / SR - 0.15))
    return out

def schaduw(n, f=55):
    """Dark: lage, sluipende brom onder de glijder."""
    t = np.arange(n) / SR
    x = np.tanh(2 * np.sin(2 * np.pi * f * t * (1 - 0.15 * t)))
    return lowpass(x, 400) * fc.interp([(0, 0), (0.3, 1), (1, 0)], n)

# ---------- Fighting: llamalijn ----------
def palpaca():
    m = mixdown([(0.8, 0.00, tone(0.10, [(0, 330), (1, 310)], ENV, bend=-0.25, growl=0.2)),
                 (1.0, 0.12, tone(0.22, [(0, 440), (0.3, 470), (1, 400)], ENV, bend=0.4, growl=0.2))], 0.42)
    lg = np.zeros(len(m)); place(lg, stoot(85), 0.12)
    return finish2(m, lg, 0.45)

def llamauler():
    m = mixdown([(0.8, 0.00, tone(0.11, [(0, 250), (1, 235)], ENV, bend=-0.25, growl=0.3)),
                 (0.8, 0.13, tone(0.11, [(0, 265), (1, 250)], ENV, bend=-0.25, growl=0.3)),
                 (1.0, 0.27, tone(0.30, [(0, 340), (0.3, 365), (1, 290)], ENV, bend=0.4, growl=0.3))], 0.62)
    lg = np.zeros(len(m)); place(lg, stoot(75), 0.0); place(lg, stoot(70), 0.27)
    return finish2(m, lg, 0.5)

def cholucha():
    # trots "ha-ha-HA-haah!": twee aanloopjes, hoge klemtoon, zakkende uithaal
    m = mixdown([(0.8, 0.00, tone(0.10, [(0, 200), (1, 190)], ENV, bend=-0.25, growl=0.35)),
                 (0.8, 0.13, tone(0.10, [(0, 225), (1, 215)], ENV, bend=-0.25, growl=0.35)),
                 (1.0, 0.27, tone(0.26, [(0, 300), (0.3, 330), (1, 320)], ENV, bend=0.4, growl=0.35)),
                 (1.0, 0.56, tone(0.42, [(0, 290), (0.3, 270), (1, 180)], ENV, bend=0.2, growl=0.4)),
                 (0.4, 0.27, tik(600))], 1.05)
    lg = np.zeros(len(m))
    for t, f in ((0.0, 70), (0.13, 70), (0.27, 60), (0.56, 55)):
        place(lg, stoot(f), t)
    return finish2(m, lg, 0.55)

# ---------- Dark: olinguito -> coati -> wasbeer ----------
def kwetter(t0, f, aantal, stap=0.065, L=0.05):
    return [(0.7, t0 + i * stap, tone(L, [(0, f * (1.05 if i % 2 else 1)), (1, f * 0.95)], ENV, bend=0.3, growl=0.1, duty=((0, 0.2), (1, 0.3))))
            for i in range(aantal)]

def bandolingo():
    m = mixdown(kwetter(0.0, 620, 3) +
                [(1.0, 0.21, tone(0.30, [(0, 700), (0.2, 720), (1, 430)], ENV, bend=0.2, growl=0.15, duty=((0, 0.2), (1, 0.4))))], 0.55)
    return finish2(m)

def coathief():
    m = mixdown(kwetter(0.0, 480, 4, stap=0.07) +
                [(1.0, 0.30, tone(0.40, [(0, 560), (0.2, 590), (1, 300)], ENV, bend=0.2, growl=0.25, duty=((0, 0.2), (1, 0.45))))], 0.75)
    return finish2(m, schaduw(len(m), 70), 0.25)

def vigiloot():
    # kwetter, sluwe glijder omlaag, en een laag nagrommetje
    m = mixdown(kwetter(0.0, 380, 4, stap=0.075, L=0.06) +
                [(1.0, 0.32, tone(0.42, [(0, 450), (0.2, 480), (1, 230)], ENV, bend=0.2, growl=0.3, duty=((0, 0.2), (1, 0.45)))),
                 (0.8, 0.78, tone(0.30, [(0, 170), (1, 140)], ENV, bend=-0.2, growl=0.5, grate=28))], 1.12)
    return finish2(m, schaduw(len(m), 55), 0.35)

# ---------- Psychic: nachtaap -> nachtaap 2 -> muriqui ----------
def nocticue():
    m = mixdown([(1.0, 0.00, tone(0.45, vib(0.45, 520, 700, depth=0.025), ENV, growl=0.05, duty=((0, 0.45), (1, 0.3))))], 0.5)
    return finish2(m, glans(len(m), 0.05, 3, 1400, 2000), 0.3)

def moonkey():
    m = mixdown([(0.8, 0.00, tone(0.16, vib(0.16, 400, 430, depth=0.02), ENV, growl=0.1)),
                 (1.0, 0.18, tone(0.50, vib(0.50, 410, 560, depth=0.03), ENV, growl=0.1, duty=((0, 0.45), (1, 0.3))))], 0.72)
    return finish2(m, glans(len(m), 0.18, 4, 1100, 1700), 0.35)

def curiqui():
    # hoe - hoe - hoe-oeh (omhoog) met vibrato; belletjes en sterrenfonkeling (Cosmic)
    m = mixdown([(0.8, 0.00, tone(0.15, vib(0.15, 320, 340, depth=0.02), ENV, growl=0.15)),
                 (0.8, 0.17, tone(0.15, vib(0.15, 340, 360, depth=0.02), ENV, growl=0.15)),
                 (1.0, 0.34, tone(0.62, vib(0.62, 350, 520, depth=0.035, rate=6), ENV, growl=0.15, duty=((0, 0.45), (1, 0.3)))),
                 (0.35, 0.34, tone(0.62, vib(0.62, 700, 1040, depth=0.035, rate=6), ENV, growl=0.0))], 1.05)
    n = len(m)
    laag = glans(n, 0.34, 5, 900, 1500) + 0.6 * sterren(n)
    return finish2(m, laag, 0.4)

SOORTEN = [('palpaca', palpaca), ('llamauler', llamauler), ('cholucha', cholucha),
           ('bandolingo', bandolingo), ('coathief', coathief), ('vigiloot', vigiloot),
           ('nocticue', nocticue), ('moonkey', moonkey), ('curiqui', curiqui)]


# ======================= ronde 2: per soort een eigen klankbron =======================
# Jordi over r1: "allemaal slecht ... elke cry hetzelfde". Daarom geen gedeelde tone() meer:
# elke soort krijgt een eigen bron (zaag, FM, ringmodulatie, fluit, trilling, ruisstoot) en eigen filter.

def curve(pts, n):
    return fc.interp(pts, n)

def phase(f):
    return 2 * np.pi * np.cumsum(f) / SR

def saw(ph):
    return 2 * ((ph / (2 * np.pi)) % 1) - 1

def reso(x, fcur, q=6.0):
    """Eén resonant bandfilter (state variable) met bewegende middenfrequentie: 'wah', geen klinkers."""
    lp = bp = 0.0; out = np.empty_like(x)
    for i in range(len(x)):
        f = 2 * np.sin(np.pi * min(fcur[i], SR * 0.45) / SR)
        hp = x[i] - lp - bp / q
        bp += f * hp; lp += f * bp
        out[i] = bp
    return out

def hp(x, c):
    return x - lowpass(x, c)

def env(pts, n):
    return curve(pts, n)

def norm(x):
    return x / (np.abs(x).max() + 1e-9)

def burst(L, lo, hi, dec):
    n = int(L * SR); t = np.arange(n) / SR
    return norm(hp(lowpass(rng.normal(0, 1, n), hi), lo)) * np.exp(-t / dec)

def eind(x, echo_d=0.06, g=0.22):
    x = norm(x)
    x = fc.echo(x, d=echo_d, g=g, k=2)
    x = lowpass(x, 6000)
    f = int(0.02 * SR); x[-f:] *= np.linspace(1, 0, f)
    return norm(x) * 0.97

# --- Palpaca: nasale, piepende alpaca-'hmm' die omhoog schiet (zaag door smal wah-filter) ---
def palpaca2():
    n = int(0.55 * SR)
    f = curve([(0, 520), (0.35, 560), (0.7, 900), (1, 820)], n)
    x = saw(phase(f)) + 0.5 * saw(phase(f * 1.004))
    x = reso(x, curve([(0, 900), (0.6, 1400), (0.8, 2600), (1, 2200)], n), q=8)
    x *= env([(0, 0), (0.08, 0.7), (0.55, 0.8), (0.7, 1), (1, 0)], n)
    return eind(x)

# --- Llamauler: rauwe balk-schreeuw (blokgolf, snelle raspende AM, ringmodulatie), zakt ---
def llamauler2():
    n = int(0.8 * SR); t = np.arange(n) / SR
    f = curve([(0, 300), (0.15, 420), (0.5, 380), (1, 210)], n)
    x = np.sign(np.sin(phase(f))) * 0.6 + saw(phase(f * 2.01)) * 0.4
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * 62 * t)           # rasp
    x = 0.7 * x + 0.3 * x * np.sin(2 * np.pi * 173 * t)     # ringmod = ruw randje
    x = reso(x, curve([(0, 1200), (0.2, 2000), (1, 900)], n), q=3)
    x *= env([(0, 0), (0.04, 1), (0.6, 0.85), (1, 0)], n)
    out = np.zeros(n); place(out, 0.9 * stoot(60), 0.03)
    return eind(norm(x) + 0.5 * out)

# --- Cholucha: trompetterende, brede FM-brul met koperklank + twee stoten, eindigt hoog ---
def cholucha2():
    n = int(1.1 * SR); t = np.arange(n) / SR
    f = curve([(0, 180), (0.1, 260), (0.45, 250), (0.6, 330), (0.85, 340), (1, 300)], n)
    idx = curve([(0, 1), (0.1, 5), (0.5, 3), (0.62, 6), (1, 2)], n)
    ph = phase(f)
    x = np.sin(ph + idx * np.sin(ph))                         # koperachtig (ratio 1)
    x += 0.4 * np.sin(0.5 * ph + 1.5 * np.sin(0.5 * ph))      # zware onderlaag
    x = np.tanh(2.2 * x)
    x *= env([(0, 0), (0.05, 1), (0.45, 0.8), (0.52, 0.4), (0.6, 1), (0.9, 0.8), (1, 0)], n)
    out = np.zeros(n); place(out, stoot(55, 0.2), 0.0); place(out, stoot(50, 0.2), 0.6)
    return eind(norm(x) + 0.6 * out, echo_d=0.08)

# --- Bandolingo: hoge vogelachtige piepjes (sinus, snelle FM-sweep omhoog), speels ---
def piep(L, f0, f1, idx=2.0):
    n = int(L * SR); t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / L)
    ph = phase(f)
    return np.sin(ph + idx * np.exp(-t / 0.02) * np.sin(3 * ph)) * np.sin(np.pi * t / L) ** 0.6

def bandolingo2():
    out = np.zeros(int(0.6 * SR))
    for t0, a, b, L in ((0.0, 1500, 2300, 0.06), (0.08, 1600, 2500, 0.06), (0.2, 1300, 2800, 0.12), (0.36, 2600, 1700, 0.16)):
        place(out, piep(L, a, b), t0)
    return eind(out, echo_d=0.05, g=0.18)

# --- Coathief: neus-snuif (korte ruisstoot) + schelle squeal (ringgemoduleerde FM die omhoog krult) ---
def coathief2():
    n = int(0.75 * SR); out = np.zeros(n)
    place(out, 0.35 * burst(0.07, 500, 1600, 0.025), 0.0)
    place(out, 0.3 * burst(0.06, 500, 1600, 0.02), 0.09)
    m = int(0.42 * SR); t = np.arange(m) / SR
    f = curve([(0, 900), (0.3, 1250), (0.7, 1400), (1, 1050)], m)
    ph = phase(f)
    sq = np.sin(ph + 1.6 * np.sin(1.5 * ph)) * (0.8 + 0.2 * np.sin(2 * np.pi * 31 * t))
    sq *= env([(0, 0), (0.05, 1), (0.7, 0.8), (1, 0)], m)
    place(out, lowpass(sq, 3000), 0.2)
    return eind(out)

# --- Vigiloot: lage purr-triller die overgaat in een snauw (zaag + vervorming + korte sis) ---
def vigiloot2():
    n = int(1.0 * SR); t = np.arange(n) / SR
    f = curve([(0, 110), (0.45, 120), (0.55, 190), (0.75, 240), (1, 150)], n)
    x = saw(phase(f)) + 0.6 * saw(phase(f * 1.5))
    trill = np.where(t < 0.45, 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t)), 1.0)
    x = np.tanh(3 * x) * trill
    x = reso(x, curve([(0, 500), (0.45, 700), (0.6, 2200), (1, 1200)], n), q=2.5)
    x *= env([(0, 0), (0.04, 0.6), (0.45, 0.6), (0.55, 1), (0.85, 0.8), (1, 0)], n)
    out = norm(x); place(out, 0.35 * burst(0.25, 2000, 5500, 0.08), 0.55)
    return eind(out)

# --- Nocticue: heldere fluit-'hoot' (zuivere sinus + zachte boventoon), glijdt omhoog en terug ---
def nocticue2():
    n = int(0.55 * SR); t = np.arange(n) / SR
    f = curve([(0, 600), (0.4, 820), (0.7, 860), (1, 700)], n)
    ph = phase(f)
    x = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    x *= env([(0, 0), (0.15, 1), (0.6, 0.9), (1, 0)], n)
    x += 0.25 * np.sin(phase(f * 2.5)) * env([(0, 0), (0.4, 0), (0.6, 0.5), (1, 0)], n)   # psychic glans
    return eind(x, echo_d=0.09, g=0.3)

# --- Moonkey: wiebelende 'woo-oo' met ringmodulatie (buitenaards zwevend), twee bogen ---
def moonkey2():
    n = int(0.8 * SR); t = np.arange(n) / SR
    f = curve([(0, 380), (0.25, 520), (0.4, 430), (0.7, 600), (1, 480)], n)
    f = f * (1 + 0.04 * np.sin(2 * np.pi * 9 * t))
    x = np.sin(phase(f)) + 0.3 * np.sin(phase(2 * f))
    x = 0.6 * x + 0.4 * x * np.sin(2 * np.pi * curve([(0, 300), (1, 700)], n) * t)
    x *= env([(0, 0), (0.08, 1), (0.38, 0.5), (0.45, 1), (0.9, 0.8), (1, 0)], n)
    return eind(x, echo_d=0.1, g=0.3)

# --- Curiqui: hinnikende trilling (snelle toonsprongen omlaag, als een paard/muriqui), kosmische fonkel ---
def curiqui2():
    n = int(1.05 * SR); t = np.arange(n) / SR
    base = curve([(0, 900), (0.15, 1100), (1, 420)], n)
    hin = 1 + 0.12 * np.sign(np.sin(2 * np.pi * curve([(0, 14), (1, 8)], n) * t))
    f = base * hin
    ph = phase(f)
    x = np.sin(ph + 1.2 * np.sin(2 * ph)) + 0.3 * saw(ph)
    x = reso(x, curve([(0, 1800), (1, 900)], n), q=2)
    x *= env([(0, 0), (0.03, 1), (0.7, 0.8), (1, 0)], n)
    out = norm(x) + 0.35 * norm(sterren(n, 40))
    return eind(out, echo_d=0.09, g=0.28)

SOORTEN2 = [('palpaca', palpaca2), ('llamauler', llamauler2), ('cholucha', cholucha2),
            ('bandolingo', bandolingo2), ('coathief', coathief2), ('vigiloot', vigiloot2),
            ('nocticue', nocticue2), ('moonkey', moonkey2), ('curiqui', curiqui2)]

# ======================= ronde 3: het geluid van het echte dier, overdreven =======================
# Jordi: "wat pokemon doet is vaak een beetje geluiden namaken als de inspiratie" (Meowscarada = overdreven miauw).

def wah_saw(n, f, wah, q=8, det=1.004):
    x = saw(phase(f)) + 0.5 * saw(phase(f * det))
    return reso(x, wah, q=q)

# Palpaca: alpaca-hum ("mmm?") met een licht rare, wiebelende piep erachter; lager dan r2.
def palpaca3():
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = curve([(0, 380), (0.3, 410), (0.55, 400), (0.7, 640), (0.85, 600), (1, 540)], n)
    f = f * (1 + 0.035 * np.sin(2 * np.pi * 11 * t) * curve([(0, 0), (0.6, 0), (0.75, 1), (1, 1)], n))  # rare wiebel
    x = wah_saw(n, f, curve([(0, 700), (0.5, 900), (0.72, 2000), (1, 1600)], n))
    x *= env([(0, 0), (0.1, 0.6), (0.55, 0.65), (0.66, 0.3), (0.72, 1), (1, 0)], n)
    return eind(x)

# Llamauler: zelfde toonhoogte als r2, maar lama-'lach': herhaalde balkstootjes mwa-ha-ha-ha.
def balk(L, f0, f1):
    n = int(L * SR); t = np.arange(n) / SR
    f = curve([(0, f0), (0.2, f0 * 1.08), (1, f1)], n)
    x = np.sign(np.sin(phase(f))) * 0.6 + saw(phase(f * 2.01)) * 0.4
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * 62 * t)
    x = 0.7 * x + 0.3 * x * np.sin(2 * np.pi * 173 * t)
    x = reso(x, curve([(0, 1300), (0.3, 2000), (1, 1000)], n), q=3)
    return norm(x) * env([(0, 0), (0.08, 1), (0.6, 0.8), (1, 0)], n)

def llamauler3():
    out = np.zeros(int(1.05 * SR))
    place(out, balk(0.24, 330, 380), 0.0)                       # mwa
    for i, (a, b) in enumerate(((420, 360), (400, 340), (380, 320), (350, 260))):
        place(out, (0.95 - 0.1 * i) * balk(0.12 if i < 3 else 0.22, a, b), 0.26 + i * 0.15)   # ha-ha-ha-haa
    place(out, 0.7 * stoot(60), 0.0)
    return eind(out)

# Cholucha: lang lama-"uhuuuuuu" (hum/alarmroep), helderder dan r2: open wah-zaag, langzaam vibrato.
def cholucha3():
    n = int(1.3 * SR); t = np.arange(n) / SR
    f = curve([(0, 230), (0.12, 300), (0.25, 340), (0.85, 330), (1, 270)], n)
    f = f * (1 + 0.02 * np.sin(2 * np.pi * 5.5 * t) * curve([(0, 0), (0.3, 1), (1, 1)], n))
    x = wah_saw(n, f, curve([(0, 800), (0.15, 1100), (0.3, 2200), (0.85, 2000), (1, 1300)], n), q=5)
    x = np.tanh(1.5 * norm(x))
    x *= env([(0, 0), (0.06, 0.8), (0.2, 0.7), (0.3, 1), (0.85, 0.9), (1, 0)], n)
    out = norm(x); place(out, 0.55 * stoot(55, 0.2), 0.0)
    return eind(out, echo_d=0.08)

# Bandolingo: olingo/kinkajou-geluiden = piepen, schreeuwtjes en korte blafjes. Zoogdier-piep i.p.v. vogel:
# lager, met een neus-'huff' en een kort schorrig blafje.
def bandolingo3():
    out = np.zeros(int(0.7 * SR))
    place(out, 0.35 * burst(0.06, 400, 1400, 0.02), 0.0)       # huff
    m = int(0.09 * SR)
    for t0, a, b in ((0.07, 1000, 1500), (0.2, 1100, 1700)):
        f = curve([(0, a), (1, b)], m)
        sq = np.sin(phase(f) + 0.8 * np.sin(phase(2 * f))) * env([(0, 0), (0.2, 1), (1, 0)], m)
        place(out, sq, t0)
    k = int(0.2 * SR); t = np.arange(k) / SR                      # blafje
    f = curve([(0, 900), (0.3, 1100), (1, 600)], k)
    bl = (saw(phase(f)) * (0.6 + 0.4 * np.sin(2 * np.pi * 70 * t)))
    bl = reso(bl, curve([(0, 1500), (1, 900)], k), q=3) * env([(0, 0), (0.05, 1), (1, 0)], k)
    place(out, norm(bl), 0.36)
    return eind(out, echo_d=0.05, g=0.18)

# Coathief: sneaky: sluipende tipteentjes, dan een 'snatch' (snelle zwiep + grijptik), dan een brutaal snuif-piepje.
def zwiep(L=0.14):
    n = int(L * SR)
    x = rng.normal(0, 1, n)
    x = reso(x, curve([(0, 600), (1, 3000)], n), q=4)
    return norm(x) * env([(0, 0), (0.7, 1), (1, 0)], n)

def coathief3():
    out = np.zeros(int(0.95 * SR))
    for i, t0 in enumerate((0.0, 0.08, 0.16, 0.24)):            # tipteentjes
        place(out, 0.35 * tik(700 + 60 * i, 0.04), t0)
    place(out, 0.6 * zwiep(), 0.32)                             # snatch
    place(out, 0.8 * tik(1300, 0.05), 0.46)                     # grijp!
    m = int(0.3 * SR); t = np.arange(m) / SR                    # giechelende squeal, omhoog
    f = curve([(0, 900), (0.4, 1300), (0.6, 1150), (1, 1450)], m)
    sq = lowpass(np.sin(phase(f) + 1.4 * np.sin(1.5 * phase(f))), 3000) * (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 16 * t)))
    place(out, sq * env([(0, 0), (0.05, 1), (0.8, 0.8), (1, 0)], m), 0.55)
    place(out, 0.3 * burst(0.05, 500, 1600, 0.02), 0.52)
    return eind(out)

# Vigiloot: wasbeer: purr-triller, dan schel gekwetter (chitter), dan grom-sis; zelfde toonhoogte, langer.
def vigiloot3():
    n = int(1.45 * SR); t = np.arange(n) / SR
    f = curve([(0, 110), (0.3, 120), (0.42, 120), (0.62, 200), (0.8, 240), (1, 150)], n)
    x = saw(phase(f)) + 0.6 * saw(phase(f * 1.5))
    trill = np.where(t < 0.42, 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t)), 1.0)
    x = np.tanh(3 * x) * trill
    x = reso(x, curve([(0, 500), (0.3, 700), (0.62, 2200), (1, 1200)], n), q=2.5)
    x *= env([(0, 0), (0.03, 0.6), (0.3, 0.6), (0.33, 0.1), (0.58, 0.1), (0.64, 1), (0.88, 0.8), (1, 0)], n)
    out = norm(x)
    for i in range(7):                                          # chitter tussen purr en snauw
        k = int(0.035 * SR); fr = curve([(0, 950 - 40 * i), (1, 750 - 40 * i)], k)
        c = np.sign(np.sin(phase(fr))) * env([(0, 0), (0.15, 1), (1, 0)], k)
        place(out, 0.55 * lowpass(c, 3000), 0.47 + i * 0.05)
    place(out, 0.3 * burst(0.25, 2000, 5500, 0.08), 0.92)
    return eind(out)

# Nocticue: nachtaap = lage, ronde hoots ("hoo-HOOP"), niet de hoge fluit van r2 (te Sentret).
def hoot(L, f0, f1, f2):
    n = int(L * SR)
    f = curve([(0, f0), (0.35, f1), (1, f2)], n)
    ph = phase(f)
    x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph) + 0.1 * np.sin(4 * ph)
    x = reso(x, curve([(0, 600), (0.4, 1100), (1, 700)], n), q=1.5) + 0.6 * x
    return norm(x) * env([(0, 0), (0.15, 1), (0.6, 0.85), (1, 0)], n)

def nocticue3():
    out = np.zeros(int(0.75 * SR))
    place(out, 0.7 * hoot(0.2, 270, 300, 280), 0.0)
    place(out, hoot(0.42, 280, 380, 330), 0.24)
    place(out, 0.18 * glans(len(out), 0.3, 2, 1300, 1700), 0.0)
    return eind(out, echo_d=0.09, g=0.28)

# Curiqui: muriqui's hinniken echt als paarden: aardse paarden-hinnik (zaag + snelle trilling omlaag), geen ruimte-effecten.
def curiqui3():
    n = int(1.1 * SR); t = np.arange(n) / SR
    base = curve([(0, 700), (0.12, 950), (0.5, 760), (1, 380)], n)
    rate = curve([(0, 13), (1, 8)], n)
    f = base * (1 + 0.09 * np.sin(2 * np.pi * np.cumsum(rate) / SR))
    x = saw(phase(f)) + 0.4 * saw(phase(f * 1.003))
    x = reso(x, curve([(0, 1600), (0.15, 2200), (1, 900)], n), q=3)
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * np.cumsum(rate) / SR)
    x *= env([(0, 0), (0.04, 1), (0.6, 0.8), (1, 0)], n)
    out = norm(x); place(out, 0.3 * burst(0.12, 300, 1200, 0.05), 0.95)   # korte proest aan het eind
    return eind(out, echo_d=0.07, g=0.2)

SOORTEN3 = [('palpaca', palpaca3), ('llamauler', llamauler3), ('cholucha', cholucha3),
            ('bandolingo', bandolingo3), ('coathief', coathief3), ('vigiloot', vigiloot3),
            ('nocticue', nocticue3), ('moonkey', moonkey2), ('curiqui', curiqui3)]

# ======================= ronde 4: alleen Curiqui, Cholucha, Coathief =======================
# Curiqui: hinnik van r3 vooraan, space-geluiden erachter (zwevende ringmod-zweep + fonkeling).
def ruimte(n):
    t = np.arange(n) / SR
    f = curve([(0, 1400), (0.5, 900), (1, 1600)], n)
    pad = np.sin(phase(f)) * np.sin(2 * np.pi * curve([(0, 180), (1, 420)], n) * t)   # ringmod = 'buitenaards'
    pad += 0.5 * np.sin(phase(f * 1.5 * (1 + 0.01 * np.sin(2 * np.pi * 3 * t))))
    pad = norm(pad) * env([(0, 0), (0.2, 1), (0.8, 1), (1, 0)], n)
    return norm(pad + 0.8 * norm(sterren(n, 35)))

def curiqui4():
    h = curiqui3()
    n = len(h)
    return eind(norm(h) + 0.35 * ruimte(n), echo_d=0.09, g=0.25)

# Cholucha: r3 "uhuuuuuu", maar wordt in de loop van de cry zwaarder: toon zakt, wah sluit, onderoctaaf en drive groeien.
def cholucha4():
    n = int(1.3 * SR); t = np.arange(n) / SR
    f = curve([(0, 230), (0.12, 300), (0.25, 340), (0.6, 300), (0.85, 245), (1, 200)], n)
    f = f * (1 + 0.02 * np.sin(2 * np.pi * 5.5 * t) * curve([(0, 0), (0.3, 1), (1, 1)], n))
    x = wah_saw(n, f, curve([(0, 800), (0.15, 1100), (0.3, 2200), (0.65, 1700), (1, 1000)], n), q=5)
    sub = saw(phase(f * 0.5)) * curve([(0, 0), (0.3, 0.1), (1, 0.9)], n)       # zwaarte groeit
    x = norm(x) + 0.6 * lowpass(sub, 900)
    drive = curve([(0, 1.5), (1, 3.0)], n)
    x = np.tanh(drive * norm(x))
    x *= env([(0, 0), (0.06, 0.8), (0.2, 0.7), (0.3, 1), (0.85, 0.95), (1, 0)], n)
    out = norm(x); place(out, 0.55 * stoot(55, 0.2), 0.0)
    return eind(out, echo_d=0.08)

# Coathief: snatch duidelijk hoorbaar: luidere, langere zwiep + 'fwip'-glijder + harde grijp ("tsjak").
def coathief4():
    out = np.zeros(int(1.05 * SR))
    for i, t0 in enumerate((0.0, 0.08, 0.16, 0.24)):            # tipteentjes
        place(out, 0.35 * tik(700 + 60 * i, 0.04), t0)
    place(out, 1.0 * zwiep(0.2), 0.3)                           # zwiep
    m = int(0.16 * SR)
    fw = np.sin(phase(curve([(0, 400), (1, 2600)], m))) * env([(0, 0), (0.6, 1), (1, 0)], m)
    place(out, 0.7 * fw, 0.34)                                  # fwip
    tsj = np.zeros(int(0.12 * SR))                               # tsjak: twee klikken + doffe tik
    place(tsj, tik(1500, 0.05), 0.0); place(tsj, 0.8 * tik(1900, 0.04), 0.015)
    place(tsj, 0.8 * stoot(110, 0.1), 0.0)
    place(out, tsj, 0.5)
    m = int(0.3 * SR); t = np.arange(m) / SR                    # giechelende squeal (r3)
    f = curve([(0, 900), (0.4, 1300), (0.6, 1150), (1, 1450)], m)
    sq = lowpass(np.sin(phase(f) + 1.4 * np.sin(1.5 * phase(f))), 3000) * (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 16 * t)))
    place(out, 0.75 * sq * env([(0, 0), (0.05, 1), (0.8, 0.8), (1, 0)], m), 0.66)
    return eind(out)

SOORTEN4 = [('cholucha', cholucha4), ('coathief', coathief4), ('curiqui', curiqui4)]

# ======================= ronde 5: Cholucha, Coathief (A/B), Curiqui =======================
# Cholucha: zwaarder worden zoals r4, maar minder ver (eindtoon 250 i.p.v. 200, minder onderoctaaf/drive) en langer uitklinken.
def reso_stabiel(x, fcur, q=2.0):
    """Zelfde bandfilter als reso(), maar stabiel bij hoge frequenties (TPT/Simper). reso() ontplofte boven ±3 kHz bij lage q."""
    k = 1.0 / q; ic1 = ic2 = 0.0; out = np.empty_like(x)
    for i in range(len(x)):
        g = np.tan(np.pi * min(fcur[i], SR * 0.45) / SR)
        a1 = 1 / (1 + g * (g + k)); a2 = g * a1; a3 = g * a2
        v3 = x[i] - ic2; v1 = a1 * ic1 + a2 * v3; v2 = ic2 + a2 * ic1 + a3 * v3
        ic1 = 2 * v1 - ic1; ic2 = 2 * v2 - ic2
        out[i] = v1
    return out

def cholucha5():
    n = int(1.65 * SR); t = np.arange(n) / SR
    f = curve([(0, 230), (0.1, 300), (0.2, 340), (0.5, 320), (0.8, 280), (1, 255)], n)
    f = f * (1 + 0.02 * np.sin(2 * np.pi * 5.5 * t) * curve([(0, 0), (0.25, 1), (1, 1)], n))
    x = wah_saw(n, f, curve([(0, 800), (0.12, 1100), (0.25, 2200), (0.6, 1900), (1, 1400)], n), q=5)
    sub = saw(phase(f * 0.5)) * curve([(0, 0), (0.3, 0.05), (1, 0.45)], n)
    x = norm(x) + 0.5 * lowpass(sub, 900)
    x = np.tanh(curve([(0, 1.5), (1, 2.2)], n) * norm(x))
    x *= env([(0, 0), (0.05, 0.8), (0.16, 0.7), (0.24, 1), (0.7, 0.9), (0.88, 0.6), (1, 0)], n)   # rustig uitklinken
    out = norm(x); place(out, 0.55 * stoot(55, 0.2), 0.0)
    return eind(out, echo_d=0.08)

def yoink(L=0.16):
    """Tekenfilm-'yoink': snelle fluit omhoog (sinus, helder) die in een plop eindigt."""
    n = int(L * SR)
    f = curve([(0, 500), (0.8, 2400), (1, 2600)], n)
    ph = phase(f)
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * env([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], n)

def coathief5(variant):
    out = np.zeros(int(1.15 * SR))
    for i, t0 in enumerate((0.0, 0.08, 0.16, 0.24)):            # tipteentjes
        place(out, 0.35 * tik(700 + 60 * i, 0.04), t0)
    if variant == 'A':                                          # yoink + plop, los van al het andere
        place(out, 1.0 * yoink(), 0.34)
        place(out, 0.9 * tik(1100, 0.05), 0.5)
    else:                                                       # harde zwiep: breedbandig, snel omhoog, luid
        n = int(0.18 * SR)
        z = reso_stabiel(rng.normal(0, 1, n), curve([(0, 800), (1, 4500)], n), q=1.5)
        place(out, 1.3 * norm(z) * env([(0, 0), (0.75, 1), (1, 0)], n), 0.33)
        place(out, 0.9 * tik(1500, 0.05), 0.51); place(out, 0.7 * tik(1900, 0.04), 0.525)
    m = int(0.3 * SR); t = np.arange(m) / SR                    # giechelende squeal, pas na een stilte
    f = curve([(0, 900), (0.4, 1300), (0.6, 1150), (1, 1450)], m)
    sq = lowpass(np.sin(phase(f) + 1.4 * np.sin(1.5 * phase(f))), 3000) * (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 16 * t)))
    place(out, 0.7 * sq * env([(0, 0), (0.05, 1), (0.8, 0.8), (1, 0)], m), 0.7)
    return eind(out)

# Curiqui: space-laag en fonkeling vanaf het begin (r4: willekeurig verspreid en traag in).
def fonkel_vroeg(n, aantal=14):
    out = np.zeros(n)
    for i in range(aantal):
        place(out, rng.uniform(0.6, 1.0) * bel(rng.uniform(3200, 4600), 0.15), 0.01 + i * 0.045 + rng.uniform(0, 0.02))
    return out

def curiqui5():
    h = curiqui3()
    n = len(h); t = np.arange(n) / SR
    f = curve([(0, 1400), (0.5, 900), (1, 1600)], n)
    pad = np.sin(phase(f)) * np.sin(2 * np.pi * curve([(0, 180), (1, 420)], n) * t)
    pad += 0.5 * np.sin(phase(f * 1.5 * (1 + 0.01 * np.sin(2 * np.pi * 3 * t))))
    pad = norm(pad) * env([(0, 0), (0.03, 1), (0.7, 0.8), (1, 0)], n)
    laag = norm(pad + 0.9 * norm(fonkel_vroeg(n)))
    return eind(norm(h) + 0.5 * laag, echo_d=0.09, g=0.25)

SOORTEN5 = [('cholucha', cholucha5), ('coathief_A', lambda: coathief5('A')), ('coathief_B', lambda: coathief5('B')), ('curiqui', curiqui5)]

# ======================= ronde 6: alleen Curiqui, langer =======================
def hinnik(L):
    n = int(L * SR); t = np.arange(n) / SR
    base = curve([(0, 700), (0.08, 950), (0.45, 780), (1, 380)], n)
    rate = curve([(0, 13), (1, 7)], n)
    f = base * (1 + 0.09 * np.sin(2 * np.pi * np.cumsum(rate) / SR))
    x = saw(phase(f)) + 0.4 * saw(phase(f * 1.003))
    x = reso(x, curve([(0, 1600), (0.1, 2200), (1, 900)], n), q=3)
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * np.cumsum(rate) / SR)
    x *= env([(0, 0), (0.03, 1), (0.65, 0.8), (1, 0)], n)
    out = norm(x); place(out, 0.3 * burst(0.12, 300, 1200, 0.05), L - 0.15)   # proestje aan het eind
    return eind(out, echo_d=0.07, g=0.2)

def curiqui6():
    h = hinnik(1.7)
    n = len(h); t = np.arange(n) / SR
    f = curve([(0, 1400), (0.5, 900), (1, 1600)], n)
    pad = np.sin(phase(f)) * np.sin(2 * np.pi * curve([(0, 180), (1, 420)], n) * t)
    pad += 0.5 * np.sin(phase(f * 1.5 * (1 + 0.01 * np.sin(2 * np.pi * 3 * t))))
    pad = norm(pad) * env([(0, 0), (0.03, 1), (0.7, 0.8), (1, 0)], n)
    laag = norm(pad + 0.9 * norm(fonkel_vroeg(n)))
    return eind(norm(h) + 0.5 * laag, echo_d=0.09, g=0.25)

SOORTEN6 = [('curiqui', curiqui6)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in {'r2': SOORTEN2, 'r3': SOORTEN3, 'r4': SOORTEN4, 'r5': SOORTEN5, 'r6': SOORTEN6}.get(outdir.rstrip('/')[-2:], SOORTEN):
        write(f'{outdir}/{naam}.wav', f())
        print(naam)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/starters/r6')
