#!/usr/bin/env python3
"""Cries 'Evolutions of existing Pokémon', ronde 6 (19 dec): Krickestro en Ledinaut met het echte Gen 3-orkest.

Jordi over r5: "Krickestro hoor je nog steeds amper een orchestra erin, alsof er geluiden wegvallen? Ledinaut is echt
een teringbende, daar moet je opnieuw beginnen, andere 2 goed".
Nieuw: geen zelfgesynthetiseerde orkestklanken meer, maar een kleine sampler met de orkestsamples die de game zelf
gebruikt (sound/direct_sound_samples/sc88pro_*.wav: strijkers, pizzicato, trompet, hoorn, tuba, fluit, hobo, pauken,
bekken, klokkenspel, buisklok), met hun eigen loops en keysplits (_60/_72/_84).
Gebruik: python3 tools/grounded/fu_cries_evos6.py [uitmap]
"""
import sys, os, struct
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fu_cries_evos import SR, place, lowpass, write, env, norm, eind, leeg, fonkel, raketzoem, hp
from fu_cries_evos3 import laad, rek, toon, volume, galm

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
DSS = os.path.join(ROOT, 'sound/direct_sound_samples')

# ---------- sampler ----------
_cache = {}
def sample(naam):
    """(data -1..1, samplerate, loop_start of None, loop_end) uit een wav met smpl-chunk."""
    if naam in _cache:
        return _cache[naam]
    b = open(os.path.join(DSS, naam + '.wav'), 'rb').read(); i = 12; sr = None; data = None; loop = None
    while i < len(b) - 8:
        cid = b[i:i + 4]; sz = struct.unpack('<I', b[i + 4:i + 8])[0]; d = b[i + 8:i + 8 + sz]
        if cid == b'fmt ': sr = struct.unpack('<I', d[4:8])[0]
        if cid == b'data': data = (np.frombuffer(d, np.uint8).astype(float) - 128) / 128
        if cid == b'smpl' and struct.unpack('<I', d[28:32])[0]:
            loop = struct.unpack('<II', d[44:52])
        i += 8 + sz + (sz & 1)
    _cache[naam] = (data, sr, loop)
    return _cache[naam]

SPLITS = {
    'strijkers': [(66, 'sc88pro_string_ensemble_60'), (78, 'sc88pro_string_ensemble_72'), (999, 'sc88pro_string_ensemble_84')],
    'trompet': [(66, 'sc88pro_trumpet_60'), (78, 'sc88pro_trumpet_72'), (999, 'sc88pro_trumpet_84')],
    'hoorn': [(66, 'sc88pro_french_horn_60'), (999, 'sc88pro_french_horn_72')],
    'tuba': [(45, 'sc88pro_tuba_39'), (999, 'sc88pro_tuba_51')],
    'fluit': [(999, 'sc88pro_flute')], 'hobo': [(999, 'sd90_classical_oboe')],
    'pizz': [(999, 'sc88pro_pizzicato_strings')], 'harp': [(999, 'sc88pro_harp')],
    'klokkenspel': [(999, 'sc88pro_glockenspiel')], 'buisklok': [(999, 'sc88pro_tubular_bell')],
    'pauk': [(999, 'sc88pro_timpani')],
}

def midi(f):
    return 69 + 12 * np.log2(f / 440.0)

def speel(instr, f, dur, a=0.01, r=0.12, vol=1.0):
    """Eén noot (f = vaste Hz of een toonlijn per sample) met loop, aanzet en uitklinken. Lengte dur + r."""
    n = int((dur + r) * SR)
    fc = np.full(n, float(f)) if np.isscalar(f) else np.concatenate([f, np.full(max(0, n - len(f)), f[-1])])[:n]
    m0 = midi(float(np.median(fc[:max(1, int(dur * SR))])))
    naam = next(nm for grens, nm in SPLITS[instr] if m0 < grens)
    data, sr, loop = sample(naam)
    stap = sr * (fc / 261.6256) / SR                       # GBA: noot 60 speelt de sample op zijn eigen samplerate
    pos = np.cumsum(stap) - stap[0]
    if loop:
        ls, le = loop; lang = le - ls
        pos = np.where(pos >= le, ls + (pos - ls) % lang, pos)
    else:
        pos = np.minimum(pos, len(data) - 2)
    i = pos.astype(int); fr = pos - i
    x = data[i] * (1 - fr) + data[np.minimum(i + 1, len(data) - 1)] * fr
    if not loop:
        x[np.cumsum(stap) >= len(data) - 2] = 0
    t = np.arange(n) / SR
    e = np.clip(t / a, 0, 1) * np.where(t < dur, 1.0, np.clip(1 - (t - dur) / r, 0, 1))
    return vol * x * e

def akkoord(instr, fs, dur, **k):
    return sum(speel(instr, f, dur, **k) for f in fs)

def bekken(vol=1.0):
    data, sr, loop = sample('sc88pro_orchestra_cymbal_crash')
    return vol * data

def roffel(L, vol=1.0, f=98):
    out = leeg(L + 0.4); t = 0.0; i = 0
    while t < L:
        place(out, vol * (0.3 + 0.7 * t / L) * speel('pauk', f, 0.08, a=0.001, r=0.2), t)
        t += 0.05; i += 1
    return out

# =================== Krickestro ===================
ONSETS = [0.099, 0.143, 0.202, 0.232, 0.266, 0.311, 0.37, 0.439, 0.479, 0.538, 0.577, 0.622, 0.651, 0.71, 0.755,
          0.779, 0.824, 0.848, 0.883, 0.918, 0.952, 0.982]
LAAG = {0.311, 0.479, 0.651, 0.848}

def krickestro6():
    # Kricketunes gemeten noten (22 snelle aanslagen op D6 ±1150 Hz, vier op C5 ±528 Hz, dan de whoop 620 -> 1060 Hz),
    # x1,3 uitgerekt, gespeeld door het Gen 3-orkest:
    #   fluit + hobo spelen de de-le-le-noten staccato (fluit op Kricketunes hoogte, hobo een octaaf lager),
    #   pizzicato-strijkers tikken elke noot mee, strijkersensemble houdt de lijn legato een octaaf lager,
    #   hoorns + tuba leggen een akkoord eronder (G-C-D), paukenroffel naar de whoop,
    #   whoop: strijkers en trompetten glijden samen omhoog, bekken op de top,
    #   slot: C groot, tutti (strijkers, trompetten, hoorns, tuba, pauk, klokkenspel).
    S = 1.3
    noten = [(o * S, 528.0 if o in LAAG else 1150.0) for o in ONSETS]
    w0 = 1.02 * S; W = 0.62 * S; T = w0 + W; L = T + 1.6; out = leeg(L)
    for i, (s, f) in enumerate(noten):
        d = (noten[i + 1][0] - s if i + 1 < len(noten) else w0 - s) * 0.85
        place(out, speel('fluit', f, d, a=0.008, r=0.05, vol=0.55), s)
        place(out, speel('hobo', f / 2, d, a=0.01, r=0.05, vol=0.45), s)
        place(out, speel('pizz', f / 2, 0.15, a=0.002, r=0.1, vol=0.5), s)
    n = int(w0 * SR); t = np.arange(n) / SR
    lijn = np.zeros(n)
    for s, f in noten:
        lijn[t >= s] = f / 2
    place(out, speel('strijkers', lijn[int(noten[0][0] * SR):], w0 - noten[0][0], a=0.06, r=0.1, vol=0.7), noten[0][0])
    place(out, akkoord('hoorn', (196, 262, 294), w0 - 0.1, a=0.15, r=0.2, vol=0.35), 0.1)
    place(out, speel('tuba', 98, w0 - 0.1, a=0.1, r=0.2, vol=0.5), 0.1)
    place(out, roffel(0.55, vol=0.5), w0 - 0.55)
    nw = int(W * SR); tw = np.arange(nw) / nw
    glij = 620 * (1060 / 620) ** (tw ** 1.3)
    place(out, speel('strijkers', glij / 2, W, a=0.05, r=0.05, vol=0.8), w0)
    place(out, speel('strijkers', glij, W, a=0.05, r=0.05, vol=0.5), w0)
    place(out, speel('trompet', glij / 2, W, a=0.04, r=0.05, vol=0.7), w0)
    place(out, speel('trompet', glij / 3, W, a=0.04, r=0.05, vol=0.5), w0)
    place(out, speel('fluit', glij, W, a=0.03, r=0.05, vol=0.4), w0)
    place(out, bekken(0.45), T - 0.05)
    D = 1.1
    place(out, akkoord('strijkers', (262, 330, 392, 523), D, a=0.02, r=0.4, vol=0.4), T)
    place(out, akkoord('trompet', (392, 523), D * 0.7, a=0.02, r=0.3, vol=0.45), T)
    place(out, akkoord('hoorn', (196, 262, 330), D, a=0.03, r=0.4, vol=0.4), T)
    place(out, speel('tuba', 65.4, D, a=0.02, r=0.4, vol=0.6), T)
    place(out, speel('pauk', 65.4, 0.1, a=0.001, r=0.6, vol=0.8), T)
    for i, f in enumerate((1047, 1319, 1568, 2093)):
        place(out, speel('klokkenspel', f, 0.1, a=0.001, r=0.5, vol=0.35), T + 0.05 + i * 0.07)
    return eind(galm(out, 0.11, 0.25), echo_d=0.08, g=0.15)

# =================== Ledinaut (opnieuw) ===================
def ledinaut6():
    # De Ledian-cry is de basis, drie keer, steeds groter, en het orkest speelt telkens zijn gemeten noten mee:
    #   Ledian: lange toon ±500 Hz, korte pauze, dan omhoog ±693 -> ±757 Hz.
    # 1) de echte Ledian-cry (iets gerekt) met trompet + strijkers die zijn noten verdubbelen;
    # 2) hetzelfde motief een kwart hoger (Ledian zelf ook een kwart hoger), voller: hoorns, tuba, pauk (de held stijgt);
    # 3) de laatste noot wordt een lange heldenslot: majeurakkoord op die toon, trompetten + strijkers + hoorns,
    #    buisklok en klokkenspel-arpeggio (kosmisch), bekken, raket die wegschiet, sterren.
    led = laad('ledian')
    L = 3.2; out = leeg(L)
    def motief(t0, k, vol, vol_led, vol_vol):
        g = toon(rek(led, 1.3), 12 * np.log2(k)) if k != 1 else rek(led, 1.3)
        place(out, vol_led * norm(g), t0)
        a1 = 0.0; b1 = 0.19; a2 = 0.30; b2 = 0.50                    # tijden in de gerekte cry
        n2 = int((b2 - a2) * SR); tl = np.arange(n2) / n2
        op = (693 + (757 - 693) * np.clip(tl * 1.6, 0, 1)) * k
        place(out, speel('trompet', 500 * k, b1 - a1, a=0.02, r=0.06, vol=vol), t0 + a1)
        place(out, speel('strijkers', 500 * k / 2, b1 - a1, a=0.03, r=0.06, vol=vol * 0.8), t0 + a1)
        place(out, speel('trompet', op, b2 - a2, a=0.02, r=0.08, vol=vol), t0 + a2)
        place(out, speel('strijkers', op / 2, b2 - a2, a=0.03, r=0.08, vol=vol * 0.8), t0 + a2)
        if vol_vol:
            place(out, speel('hoorn', 500 * k / 2, b1 - a1, a=0.03, r=0.06, vol=vol_vol), t0 + a1)
            place(out, speel('hoorn', op / 3, b2 - a2, a=0.03, r=0.08, vol=vol_vol), t0 + a2)
            place(out, speel('tuba', 500 * k / 4, b2 - a1, a=0.03, r=0.1, vol=vol_vol), t0 + a1)
            place(out, speel('pauk', 500 * k / 8, 0.1, a=0.001, r=0.4, vol=0.7), t0 + a1)
            place(out, speel('pauk', 500 * k / 8, 0.1, a=0.001, r=0.4, vol=0.7), t0 + a2)
    motief(0.0, 1.0, 0.55, 0.9, 0.0)
    motief(0.62, 4 / 3, 0.65, 0.8, 0.45)
    t3 = 0.62 + 0.52
    root = 757 * 4 / 3 / 2                                             # slotnoot een octaaf lager als grondtoon
    D = 1.3
    place(out, akkoord('trompet', (root, root * 1.26, root * 1.5), D, a=0.03, r=0.4, vol=0.4), t3)
    place(out, akkoord('strijkers', (root / 2, root, root * 1.26, root * 1.5, root * 2), D, a=0.05, r=0.5, vol=0.35), t3)
    place(out, akkoord('hoorn', (root / 2, root * 0.75), D, a=0.05, r=0.5, vol=0.4), t3)
    place(out, speel('tuba', root / 4, D, a=0.03, r=0.5, vol=0.55), t3)
    place(out, roffel(0.6, vol=0.45, f=root / 4), t3)
    place(out, bekken(0.45), t3)
    place(out, speel('buisklok', root * 2, 0.2, a=0.001, r=1.0, vol=0.35), t3 + 0.05)
    for i, k in enumerate((1, 1.26, 1.5, 2, 2.52, 3, 4)):
        place(out, speel('klokkenspel', root * 2 * k / 2, 0.08, a=0.001, r=0.4, vol=0.3), t3 + 0.35 + i * 0.07)
    place(out, 0.35 * raketzoem(1.0), t3 + 0.55)
    place(out, 0.25 * fonkel(L, 14, 1700, 2400, t3 + 0.3, L - 0.25), 0)
    return eind(galm(out, 0.12, 0.27), echo_d=0.09, g=0.15)

SOORTEN6 = [('krickestro', krickestro6), ('ledinaut', ledinaut6)]

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for naam, f in SOORTEN6:
        x = f()
        write(f'{outdir}/{naam}.wav', x)
        print(f'{naam}: {len(x) / SR:.2f} s')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs/concept/cries/evos/r6')
