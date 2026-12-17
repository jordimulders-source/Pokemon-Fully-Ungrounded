"""Kreten-proef (17 dec): Zapacha, Sputnot, Kunturay, elk 3 varianten, puur synthese.
python3 docs/concept/kreten/proef/maak_proef.py  -> wav's in deze map + alles_achter_elkaar.wav"""
import sys, os, numpy as np
sys.path.insert(0, 'tools/grounded/kreten')
from synth import *
import naar_gba
UIT = os.path.dirname(os.path.abspath(__file__))

def env_seg(dur, a=0.01, r=0.08, s=1.0):
    return adsr(dur, a, 0.03, s, r)

# ---------- Zapacha: elektrische knager (viscacha), single stage, ±0,6-0,9 s ----------
def zapacha_a():   # "pi-tsjuu": korte piep + lange piep die opklimt en wegzakt, met vonkjes
    s1d, s2d = 0.12, 0.50
    f1 = lijn([(0, 1300), (1, 1700)], s1d)
    f2 = vibrato(lijn([(0, 1200), (0.3, 1750), (1, 1050)], s2d), 9, 0.025)
    a = osc(f1, 'square', 0.25) * env_seg(s1d, 0.005, 0.03)
    b = osc(f2, 'square', 0.25) * env_seg(s2d, 0.01, 0.15, 0.85)
    toon = plak(a, b, stil=0.04)
    vonk = ruis_gb(len(toon), 9000, kort=True) * np.where(ruis(len(toon), 3) > 0.93, 1, 0) * 0.5
    return mix(lowpass(toon, 5000) * 0.8, bandpass(vonk, 3500, 2) * 1.5)

def zapacha_b():   # snelle triller (fluitende knager) die eindigt in een zap
    d = 0.55
    trill = 1 + 0.12 * np.sign(np.sin(2 * np.pi * 22 * t(d)))
    f = lijn([(0, 1000), (0.6, 1500), (1, 1350)], d) * trill
    toon = osc(f, 'tri') * 0.7 + osc(f, 'square', 0.125) * 0.35
    toon *= env_seg(d, 0.01, 0.05, 0.9)
    zd = 0.22
    zap = ruis_gb(int(zd * SR), lijn([(0, 12000), (1, 1500)], zd), kort=True)
    zap = bandpass(zap, lijn([(0, 4000), (1, 900)], zd), 3) * 2.5 * adsr(zd, 0.002, 0.02, 0.8, 0.12)
    return plak(lowpass(toon, 5500), zap)

def zapacha_c():   # "tsjie-tsjie!": twee scherpe fluitjes met knetter erin (alarmroep)
    def roep(f0, f1, d):
        f = vibrato(lijn([(0, f0), (0.4, f1), (1, f0 * 0.9)], d), 14, 0.02)
        x = formanten(osc(f, 'saw'), lijn([(0, 1800), (1, 2600)], d), 3200, q=4) * 0.5 + osc(f, 'sine') * 0.5
        k = ruis_gb(len(x), 7000) * (ruis(len(x), 7) > 0.85) * 0.35
        return (x + k) * env_seg(d, 0.004, 0.06)
    return plak(roep(1400, 1900, 0.2), roep(1500, 2100, 0.34), stil=0.06)

# ---------- Sputnot: machine met 1 oog (Spoetnik), fase 1, ±0,4-0,7 s ----------
def sputnot_a():   # bliep-bliep-bliep zoals het echte Spoetnik-signaal, laatste hoger
    d = 0.09
    b = lambda f: osc(np.full(int(d * SR), f), 'square', 0.5) * env_seg(d, 0.002, 0.01)
    x = plak(b(980), b(980), b(1470), stil=0.07)
    ruisvloer = ruis_gb(len(x), 6000) * 0.08
    return lowpass(x + ruisvloer, 4500)

def sputnot_b():   # metalige FM-ping die oprijst, met radiokraak
    d = 0.5
    f = lijn([(0, 500), (0.25, 900), (1, 820)], d)
    x = fm(f, ratio=1.41, index=lijn([(0, 4), (1, 0.8)], d)) * adsr(d, 0.003, 0.08, 0.6, 0.2)
    kraak = bandpass(ruis(len(x), 5), 2200, 1.5) * lijn([(0, 0.6), (0.3, 0.1), (1, 0.25)], d)
    return x + kraak * 0.6

def sputnot_c():   # "boe-diep": telemetrie-glijder, twee tonen in ringmodulatie
    d1, d2 = 0.16, 0.34
    a = osc(lijn([(0, 400), (1, 450)], d1), 'tri') * np.sin(fase(np.full(int(d1 * SR), 170.0))) * env_seg(d1, 0.005, 0.03)
    fb = lijn([(0, 700), (0.5, 1250), (1, 1250)], d2)
    b = osc(fb, 'square', 0.3) * (0.6 + 0.4 * np.sin(fase(fb * 0.5))) * env_seg(d2, 0.005, 0.1)
    return lowpass(plak(a * 1.4, b, stil=0.03), 4800)

# ---------- Kunturay: condor-legendary (Fire/Flying), ±1,5-2,4 s ----------
def kunturay_a():  # grote roofvogelkrijs: 'krie-aaah' met formanten, octaaf eronder, vuurgeknetter
    d = 1.9
    f = vibrato(lijn([(0, 520), (0.12, 900), (0.45, 820), (1, 430)], d), 5.5, 0.035)
    bron = osc(f, 'saw') + 0.6 * osc(f * 0.5, 'saw')
    stem = formanten(bron, lijn([(0, 900), (0.3, 800), (1, 650)], d), lijn([(0, 2300), (1, 1200)], d), 2900, q=5)
    adem = bandpass(ruis(len(stem), 2), lijn([(0, 3000), (1, 1500)], d), 2) * 0.35
    vuur = ruis_gb(len(stem), 2500) * (ruis(len(stem), 9) > 0.97) * 0.4
    env = adsr(d, 0.03, 0.2, 0.75, 0.6)
    return (stem + adem + vuur * lijn([(0, 0), (0.3, 1), (1, 0.5)], d)) * env

def kunturay_b():  # korte schreeuw + lange dalende roep (tweedelig, zoals veel legendaries)
    d1, d2 = 0.32, 1.5
    f1 = lijn([(0, 1100), (0.5, 1350), (1, 1000)], d1)
    a = formanten(osc(f1, 'saw'), 1100, 2600, q=5) * env_seg(d1, 0.01, 0.1)
    f2 = vibrato(lijn([(0, 950), (0.2, 1000), (1, 380)], d2), 6, 0.04)
    b = formanten(osc(f2, 'saw') + 0.5 * osc(f2 * 0.5, 'square', 0.3), lijn([(0, 1000), (1, 600)], d2), lijn([(0, 2400), (1, 1100)], d2), q=5)
    b = b * adsr(d2, 0.02, 0.25, 0.7, 0.7)
    vuur = bandpass(ruis(len(b), 4), 1800, 1.2) * lijn([(0, 0.1), (0.5, 0.35), (1, 0.05)], d2)
    return plak(a, b + vuur, stil=0.05)

def kunturay_c():  # plechtig: drie licht ontstemde lagen (koorachtig), langzaam vibrato, zwelt aan
    d = 2.2
    f = lijn([(0, 600), (0.25, 760), (0.7, 700), (1, 470)], d)
    lagen = sum(formanten(osc(vibrato(f * k, 4.5, 0.03), 'saw'), lijn([(0, 800), (1, 650)], d), 2100, q=6) for k in (1.0, 1.007, 0.5))
    hoog = osc(vibrato(f * 2, 4.5, 0.03), 'tri') * lijn([(0, 0), (0.2, 0.25), (1, 0)], d)
    return (lagen + hoog) * adsr(d, 0.15, 0.3, 0.8, 0.8)


# ---------- Kunturay ronde 2 (Jordi 17 dec: "Kunturay is veel te spookachtig") ----------
# Weg: langzaam vibrato, klinker-/koorklank, lang wegzakken. Erbij: scherpe aanzet, rauwe raspklank
# (snelle amplitudemodulatie + vervorming), sis en geknetter, kort afgebroken einde.
def rasp(x, hz=48, diepte=0.6):
    return x * (1 - diepte * 0.5 * (1 + np.sign(np.sin(2 * np.pi * hz * np.arange(len(x)) / SR))))

def krijs(f, d, drive=3.0, hz=48, sis=0.5, seed=1):
    bron = osc(f, 'saw') + 0.5 * osc(f * 1.5, 'square', 0.3)
    x = np.tanh(drive * rasp(bron, hz)) / np.tanh(drive)
    x = lowpass(x, 5200)
    h = bandpass(ruis(len(x), seed), lijn([(0, 4500), (1, 3000)], d), 1.5) * sis
    return (x + h) * adsr(d, 0.004, 0.06, 0.85, 0.12)

def kunturay_d():  # roofvogelkrijs "krii-èh": korte uithaal + langere rauwe krijs, hard afgebroken
    a = krijs(lijn([(0, 1250), (1, 1500)], 0.18), 0.18, hz=55, seed=2)
    d = 1.0
    b = krijs(lijn([(0, 1350), (0.15, 1650), (0.8, 1500), (1, 1150)], d), d, drive=4, hz=45, seed=3)
    vuur = ruis_gb(len(b), 2500) * (ruis(len(b), 9) > 0.96) * 0.35
    return plak(a, b + vuur, stil=0.06)

def kunturay_e():  # krachtige, korrelige brul-krijs (lager, veel ruis, zoals Moltres/Ho-Oh)
    d = 1.5
    f = lijn([(0, 380), (0.1, 620), (0.7, 580), (1, 480)], d)
    x = krijs(f, d, drive=6, hz=36, sis=0.9, seed=4)
    vuur = bandpass(ruis_gb(len(x), 3000), 1800, 1.0) * lijn([(0, 0.2), (0.5, 0.5), (1, 0.2)], d)
    return x + vuur * 0.6

def kunturay_f():  # "kie-kie-KIEEE": drie roepen die oplopen, de laatste lang en rauw
    r1 = krijs(lijn([(0, 1100), (1, 1250)], 0.13), 0.13, hz=60, seed=5)
    r2 = krijs(lijn([(0, 1200), (1, 1350)], 0.13), 0.13, hz=60, seed=6)
    d = 0.85
    r3 = krijs(lijn([(0, 1300), (0.2, 1750), (1, 1400)], d), d, drive=5, hz=42, seed=7)
    return plak(r1, r2, r3, stil=0.07)

SOORTEN = {'zapacha': [zapacha_a, zapacha_b, zapacha_c],
           'sputnot': [sputnot_a, sputnot_b, sputnot_c],
           'kunturay': [kunturay_a, kunturay_b, kunturay_c, kunturay_d, kunturay_e, kunturay_f]}

if __name__ == '__main__':
    alles = []
    stilte = np.zeros(int(0.7 * 13379))
    for soort, fns in SOORTEN.items():
        for fn in fns:
            naam = f'{soort}_{fn.__name__[-1]}'
            y = naar_gba.maak(norm(fn()), SR, 13379)
            naar_gba.schrijf(f'{UIT}/{naam}.wav', 13379, y)
            n = int(13379 * 20 / 60); z = y[:n + 2000].copy(); z[n:] *= np.linspace(1, 0, len(z) - n)
            naar_gba.schrijf(f'{UIT}/{naam}_dubbel.wav', 13379, z)
            alles += [y, stilte]
            print(naam, f'{len(y)/13379:.2f} s')
        alles.append(stilte)
    naar_gba.schrijf(f'{UIT}/alles_achter_elkaar.wav', 13379, np.concatenate(alles))
    k2 = [naar_gba.maak(norm(fn()), SR, 13379) for fn in (kunturay_d, kunturay_e, kunturay_f)]
    naar_gba.schrijf(f'{UIT}/kunturay_ronde2_achter_elkaar.wav', 13379, np.concatenate([v for y in k2 for v in (y, stilte)]))
