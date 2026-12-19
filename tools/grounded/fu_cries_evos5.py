#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon', ronde 5 (19 dec): Shuppetto, Bibuilder, Krickestro, Ledinaut.

Jordi over r4: "shuppetto moet nog meer eerier eindigen, het is nog te veilig, bibuilder goed, maar blijf dat bouwen
van aan het begin doorzetten tot het einde. Ledinaut gaat denk ik iets fout, dat is nu heel laag geratel. Krickestro
hoor ik nog steeds geen blazers en strijkers, of gaat dat niet lukken? Kan je niet de tonen van Kricketune nabouwen
met orkestrale instrumentatie en iets uitrekken?" · "de rest is goed".
Krickestro: Kricketune zelf eruit; zijn gemeten noten (snelle herhaalde D6 ±1150 Hz met af en toe C5 ±530 Hz, dan
de glijder 620 -> 1060 Hz) x1,3 uitgerekt nagespeeld door strijkers en blazers.
Gebruik: python3 tools/grounded/fu_cries_evos5.py [uitmap]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import fu_cries_evos as E
import fu_cries_evos3 as R
import fu_cries_evos4 as Q
from fu_cries_evos import (SR, place, lowpass, write, knock, curve, phase, hp, env, norm, burst, eind, reso_stabiel,
                           stoot, saw, pulse, sq, drv, leeg, ruis, fonkel, pauk, bekken, raketzoem, staartklap, tok,
                           heh, touwkraak, miniblip)
from fu_cries_evos3 import laad, band, tape, rek, toon, volume, melodie, galm
from fu_cries_evos4 import viool, fluit, klarinet

rng = np.random.default_rng(131)

def lijn(n, noten, glij=0.012):
    """Toonlijn uit noten [(start_s, freq)], korte glijder tussen de noten."""
    f = np.zeros(n); t = np.arange(n) / SR
    for i, (s, fr) in enumerate(noten):
        f[t >= s] = fr
    k = max(1, int(glij * SR))
    return np.convolve(f, np.ones(k) / k, mode='same')

def streek(n, starts, a=0.025, d=0.35, sustain=0.75):
    """Volume: elke noot een nieuwe streek/aanblaas (snelle aanzet, korte zak naar sustain)."""
    t = np.arange(n) / SR; out = np.zeros(n)
    for s in starts:
        m = t >= s; tt = t[m] - s
        a_env = np.clip(tt / a, 0, 1) * (sustain + (1 - sustain) * np.exp(-tt / (d * 0.3)))
        out[m] = a_env
    return out

def koperblaas(f, n, aan):
    """Koper (subtractief): bandbegrensde zaag, filter gaat open met de aanblaas (helder = luid), kleine aanzet-buiging."""
    t = np.arange(n) / SR
    x = saw(phase(f * (1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)))) + 0.5 * saw(phase(f * 1.004))
    donker = lowpass(x, 700); helder = lowpass(x, 3200)
    return norm(donker + np.clip(aan, 0, 1) ** 1.5 * (helder - donker)) * aan

def hobo(f, n):
    """Hobo: smalle puls met nasale formant (±1,1 kHz)."""
    x = pulse(phase(f), 0.18)
    return norm(reso_stabiel(x, np.full(n, 1100), q=2) + 0.3 * lowpass(x, 2500))

# =================== Krickestro ===================
ONSETS = [0.099, 0.143, 0.202, 0.232, 0.266, 0.311, 0.37, 0.439, 0.479, 0.538, 0.577, 0.622, 0.651, 0.71, 0.755,
          0.779, 0.824, 0.848, 0.883, 0.918, 0.952, 0.982]
LAAG = {0.311, 0.479, 0.651, 0.848}

def krickestro5():
    S = 1.3                                                    # uitrekken
    noten = [(o * S, 528 if o in LAAG else 1150) for o in ONSETS]
    w0 = 1.02 * S; W = 0.62 * S                                # whoop: 620 -> 1060 Hz
    T = w0 + W; L = T + 1.3; n = int(T * SR); out = leeg(L)
    f = lijn(n, noten)
    t = np.arange(n) / SR
    glij = np.clip((t - w0) / W, 0, 1)
    whoopf = 620 * (1060 / 620) ** (glij ** 1.3)
    f = np.where(t >= w0, whoopf, f)
    starts = [s for s, _ in noten] + [w0]
    aan = streek(n, starts) * env([(0, 0), (0.02, 1), (1, 1)], n)
    crescendo = env([(0, 0.6), (w0 / T, 0.9), (1, 1)], n)
    # strijkers: violen 1 een octaaf lager (D5/C5... C4), violen 2 nog een octaaf lager, staccato-streken
    v1 = viool(T, f / 2, stemmen=8) * aan * crescendo
    v2 = viool(T, f / 4, stemmen=6) * aan * crescendo
    # houtblazers op de eigen hoogte van Kricketune: fluiten (D6) en hobo's een octaaf lager
    fl = fluit(T, f) * aan
    hb = hobo(f / 2, n) * aan
    # akkoordbed onder de de-le-le: altviolen + celli (G3-C4-D4, 'sus'), zwelt aan
    bed = sum(viool(T, g, stemmen=4) for g in (196, 262, 294))
    bed = norm(bed) * env([(0, 0), (0.15, 0.6), (w0 / T, 1), (1, 0.8)], n)
    bas = viool(T, np.full(n, 98), stemmen=3, body=1.6) * env([(0, 0), (0.1, 1), (1, 1)], n)
    # koper: hoorns houden de grondtoon, trompetten nemen de whoop over (een octaaf lager meeglijdend)
    hoorn = koperblaas(np.full(n, 147.0), n, env([(0, 0), (0.3, 0.5), (w0 / T, 0.7), (1, 1)], n))
    whoop_aan = np.clip((t - w0) / 0.08, 0, 1) * env([(0, 1), (1, 1)], n)
    trompet = koperblaas(whoopf / 2, n, whoop_aan) + 0.6 * koperblaas(whoopf / 3, n, whoop_aan)
    place(out, 0.75 * v1 + 0.45 * v2 + 0.45 * fl + 0.35 * hb, 0.0)
    place(out, 0.35 * bed + 0.3 * bas + 0.35 * hoorn, 0.0)
    place(out, 0.8 * norm(trompet) * whoop_aan, 0.0)
    for i in range(10):
        place(out, (0.05 + 0.02 * i) * pauk(65, 0.3), w0 - 0.4 + i * 0.045)
    place(out, 0.3 * bekken(0.9), T - 0.25)
    # slotakkoord C groot (de whoop eindigt op C6): strijkers, koper, fluit; pauk
    m = int(1.2 * SR); tt = np.arange(m) / SR
    slot_env = np.clip(tt / 0.03, 0, 1) * np.exp(-tt / 0.45)
    akk = (131, 196, 262, 330, 392, 523)
    slot = norm(sum(viool(1.2, g, stemmen=5) for g in akk))
    slot += 0.8 * norm(sum(koperblaas(np.full(m, g), m, np.ones(m)) for g in (131, 196, 262, 330)))
    slot += 0.4 * fluit(1.2, 1047)
    place(out, 0.85 * norm(slot) * slot_env, T)
    place(out, 0.4 * pauk(65, 0.9), T)
    return eind(galm(out, 0.12, 0.3), echo_d=0.09, g=0.18)

# =================== Shuppetto: veel enger einde ===================
def cluster_val(L, f0):
    """Drie tonen in een valse samenklank (tritonus + kleine secunde) die traag-dan-snel omlaag glijden, met
    wiebelende ontstemming en ringmodulatie: het spookachtige 'wegzakken'."""
    n = int(L * SR); t = np.arange(n) / SR
    val = curve([(0, 1.0), (0.35, 0.85), (1, 0.12)], n)
    x = 0
    for r, w in ((1.0, 4.1), (1.414, 5.3), (1.06, 3.3)):
        f = f0 * r * val * (1 + 0.02 * np.sin(2 * np.pi * w * t))
        x = x + np.sin(phase(f)) + 0.4 * saw(phase(f))
    x = x * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t))          # ringmod-beving
    return norm(lowpass(x, 2500))

def achteruit_zwel(x, L):
    """Omgekeerde galm: de staart van een klank achterstevoren, zwelt aan naar het moment zelf (spookeffect)."""
    g = galm(x, 0.07, 0.6, k=6)
    g = g[::-1][:int(L * SR)]
    return norm(lowpass(g, 2500)) * env([(0, 0), (1, 1)], len(g))

def fluister_lach(f):
    """Verre fluisterlach: heh's door een smal filter, ruisig, gedempt, zakkend."""
    out = leeg(0.6)
    for i in range(3):
        h = heh(0.09, f * (1 - 0.06 * i), f * 0.9 * (1 - 0.06 * i))
        n = len(h)
        adem = reso_stabiel(ruis(n), np.full(n, 1300), q=4) * env([(0, 0), (0.2, 1), (1, 0)], n)
        place(out, 0.5 * lowpass(h, 900) + 0.5 * norm(adem), i * 0.15)
    return norm(out)

def shuppetto5():
    # klakjes, draden, lach (r3/r4); de uithaal breekt ineens AF (stilte); dan zwelt er iets achterstevoren aan
    # (omgekeerde galm van de lach), en de valse drieklank zakt traag en dan snel weg in de diepte met bevende
    # ringmodulatie en zuigende ruis; helemaal aan het eind, van ver weg, een fluisterende lach die wegsterft.
    L = 3.4; out = leeg(L)
    place(out, 0.7 * knock(620, L=0.06, decay=0.012), 0.00); place(out, 0.7 * knock(500, L=0.06, decay=0.012), 0.12)
    place(out, 0.35 * touwkraak(0.45), 0.15)
    lach = leeg(1.0)
    for i, f in enumerate((168, 210, 165, 210, 168, 205)):
        place(lach, 0.9 * heh(0.15, f, f * 0.95), i * 0.15)
    place(out, lach, 0.45)
    uithaal = heh(0.45, 185, 175)
    place(out, 1.0 * uithaal, 1.35)                           # ... en dan hard afgekapt (geen uitsterven)
    place(out, 0.6 * achteruit_zwel(lach[:int(0.5 * SR)], 0.45), 1.92)
    place(out, 1.2 * cluster_val(0.9, 180), 2.37)
    n = int(0.9 * SR)
    zuig = reso_stabiel(ruis(n), curve([(0, 2800), (1, 150)], n), q=2.5) * env([(0, 0), (0.3, 1), (1, 0)], n)
    place(out, 0.2 * norm(zuig), 2.37)
    place(out, 0.2 * fluister_lach(330), 2.85)
    place(out, 0.3 * miniblip(1300), 0.75); place(out, 0.3 * miniblip(1500), 1.05)
    n = len(out)
    schaduw = lowpass(saw(phase(np.full(n, 45))), 260) * env([(0, 0), (0.3, 0.3), (0.53, 1), (0.54, 0), (0.7, 0),
                                                                (0.8, 0.8), (1, 0)], n)
    return eind(norm(out) + 0.22 * norm(schaduw), echo_d=0.15, g=0.38)

# =================== Bibuilder: blijft doorbouwen ===================
def bibuilder5():
    # r4 (staartklap, tikken, echte Bidoof-stijging en Bibarel-val), maar het bouwen/knagen loopt door tot het
    # einde: tikken onder de cry door (zachter, zelfde onregelmatige werkritme) met af en toe een hamerklap.
    out = leeg(3.0)
    place(out, 1.0 * staartklap(), 0.0)
    bd = band(laad('bidoof')); bb = band(laad('bibarel'))
    stijg = toon(rek(bd[int(0.1 * SR):int(0.5 * SR)], 1.2), -4)
    stijg = norm(stijg * env([(0, 0), (0.05, 1), (0.9, 1), (1, 0)], len(stijg)))
    val = toon(rek(bb[int(0.6 * SR):], 1.3), -4)
    val = norm(val * env([(0, 0), (0.03, 1), (0.85, 1), (1, 0)], len(val)))
    place(out, 1.0 * stijg, 0.78)
    t2 = 0.78 + len(stijg) / SR - 0.02
    place(out, 1.0 * val, t2)
    t3 = t2 + len(val) / SR
    t = 0.28; k = 0
    while t < t3:
        vol = 1.0 if t < 0.75 else 0.45
        place(out, vol * tok(rng.choice([520, 600, 690])), t)
        if t > 0.75 and k % 7 == 6:
            place(out, 0.3 * stoot(80, 0.12), t)
        t += rng.choice([0.05, 0.06, 0.08]); k += 1
    place(out, 0.6 * tok(480), t3); place(out, 0.35 * stoot(70, 0.15), t3)
    out = out[:int((t3 + 0.2) * SR)]
    return eind(out, echo_d=0.07, g=0.2)

# =================== Ledinaut: zonder laag geratel ===================
def ledinaut5():
    # Ledian-cry als ruggengraat op zijn eigen hoogte (niet meer verlaagd: dat gaf het geratel), alleen boven
    # 250 Hz, x4,5 gerekt met een groter venster (gladder); koper en strijkers spelen zijn melodie mee, kosmische laag,
    # slotnoot vast met koper, raket stijgt op onder de slotnoot.
    led = hp(laad('ledian'), 250)
    g = rek(led, 4.5, N=1024, H=256)
    n = len(g); T = n / SR; L = T + 1.2; out = leeg(L)
    f = melodie(g, 300, 1300)
    e = np.maximum(volume(g, 25), 0.7 * volume(g, 200))
    t = np.arange(n) / SR
    place(out, 0.85 * g, 0.0)
    place(out, 0.6 * koperblaas(f / 2, n, e) + 0.35 * koperblaas(f / 4, n, e), 0.0)
    place(out, 0.4 * viool(T, f / 2, stemmen=6) * e, 0.0)
    slotf = float(np.median(f[-int(0.15 * SR):])) / 2
    m = int(1.2 * SR); tt = np.arange(m) / SR
    aan = np.clip(tt / 0.05, 0, 1) * env([(0, 1), (0.7, 0.9), (1, 0)], m)
    slot = koperblaas(np.full(m, slotf), m, aan) + 0.7 * koperblaas(np.full(m, slotf * 1.5), m, aan) \
        + 0.5 * koperblaas(np.full(m, slotf / 2), m, aan)
    place(out, 0.75 * norm(slot) * aan, T - 0.05)
    place(out, 0.35 * pauk(55, 0.6), T - 0.05)
    place(out, 0.45 * raketzoem(1.1), T + 0.05)
    tt2 = np.arange(len(out)) / SR
    glans = sum(np.sin(2 * np.pi * h * tt2 * (1 + 0.004 * np.sin(2 * np.pi * 0.8 * tt2 + h))) for h in (523, 659, 784, 988))
    place(out, 0.18 * norm(glans) * env([(0, 0), (0.5, 0.5), (0.8, 1), (1, 0)], len(out)), 0.0)
    place(out, 0.3 * fonkel(L, 18, 1700, 2400, 0.4, L - 0.25), 0)
    return eind(galm(out, 0.12, 0.28), echo_d=0.09, g=0.2)

SOORTEN5 = [('krickestro', krickestro5), ('shuppetto', shuppetto5), ('bibuilder', bibuilder5), ('ledinaut', ledinaut5)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN5:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r5')
