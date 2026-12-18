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

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN:
        write(f'{outdir}/{naam}.wav', f())
        print(naam)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/starters/r1')
