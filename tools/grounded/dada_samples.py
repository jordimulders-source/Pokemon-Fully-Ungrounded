#!/usr/bin/env python3
"""Klanken voor de battle themes van Bleb Florp (stijl: Angine de Poitrine; meetwaarden in docs/concept/muziek/ANGINE_STUDIE.md).
Gitaar = echte opnames van FreePats; bas en drums uit FluidR3 door een eigen versterker; de kreet is gesynthetiseerd; niets uit opnames van de band.
  fu_dada_fender_*       schone Fender, 18 losse aanslagen op 7 hoogtes (h = hard, z = zacht), van FreePats (CC0)
  fu_dada_bas_38         bas met plectrum en overdrive
  fu_dada_kick/snare/tom gedempte, droge drums        fu_dada_bleh   de kreet
De programma's (88-97) en drumtoetsen (76-79) staan in fu_samples.py.
Gebruik: python3.11 tools/grounded/dada_samples.py"""
import os, sys
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_samples as fs
from sample_utils import resample, write_wav

SR = 44100
RNG = np.random.default_rng(1225)


def filt(x, kind, hz, order=2):
    return sosfilt(butter(order, hz, kind, fs=SR, output='sos'), x)


def piek(x, hz, db, q=1.0):
    """Peaking-EQ."""
    A, w = 10 ** (db / 40), 2 * np.pi * hz / SR
    al, c = np.sin(w) / (2 * q), np.cos(w)
    b, a = np.array([1 + al * A, -2 * c, 1 - al * A]), np.array([1 + al / A, -2 * c, 1 - al / A])
    return lfilter(b / a[0], a / a[0], x)


DUUR = 1.25


def echt(prog, note, dur=DUUR):
    """Opname van een echte gitaar/bas uit FluidR3, op volle sterkte aan het begin."""
    x = fs.fit(fs.render(prog, note, dur, 118), int(SR * dur))
    return x / np.abs(x).max()


def buizen(x, gain, laag=110, top=3400):
    """Lichte buizenversterker + kast: dikke onderkant, wat asymmetrie, geen nasale piek (v1 klonk als een synth)."""
    y = np.tanh(gain * filt(x, 'highpass', laag * .6, 1) + .15) - np.tanh(.15)
    y = filt(filt(y, 'highpass', laag * .7), 'lowpass', top, 3)
    return piek(y, 1400, 4, .9)


def verval(y, db):
    """Laat een noot met `db` dB per seconde uitsterven (gemeten in Yor Zarad en Sherpa: ±20-30): geen orgeltoon, geen getik."""
    e = lambda t: 20 * np.log10(np.sqrt((y[int(t * SR):int((t + .05) * SR)] ** 2).mean()) + 1e-6)
    nu = (e(.05) - e(.45)) / .4
    return y * 10 ** (-max(0, db - nu) * np.arange(len(y)) / SR / 20)


def plectrum(n):
    k = np.zeros(n); m = int(SR * .008)
    k[:m] = RNG.uniform(-1, 1, m) * np.linspace(1, 0, m) ** 2
    return filt(k, 'bandpass', [1800, 4500])


GRUIS = float(os.environ.get('DADA_GRUIS', 0.6))   # 0.6 = vrijwel schoon, 1.6 = randje; v2 (2.4 + middenpiek) klonk "echt net doom" (Jordi)


def schoon(x, note):
    """Enkelspoels-elektrisch, vrijwel zonder vervorming: de grondtoon blijft de sterkste, boventonen lopen af (gemeten:
    ongeveer 0, -9, -11, -14, -16 dB), en de aanslag springt boven de naklank uit."""
    f0 = 440 * 2 ** ((note - 69) / 12)
    y = np.tanh(GRUIS * x + .06) - np.tanh(.06)
    y = filt(filt(y, 'highpass', 70, 1), 'lowpass', 5000, 2)
    F = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / SR)            # boventonen naar het gemeten verloop trekken
    doel = np.array([0, -9, -11, -14, -16, -19, -21, -23, -25, -26]) + np.arange(10) * (GRUIS - .6) * .8
    P = np.abs(np.fft.rfft(y[:SR // 3] * np.hanning(SR // 3), len(y)))
    piekh = np.array([P[(f > f0 * (k - .3)) & (f < f0 * (k + .3))].max() for k in range(1, 11)])
    g = np.clip(doel - 20 * np.log10(piekh / piekh[0]), -18, 14)
    F *= 10 ** (np.interp(f, f0 * np.arange(1, 11), g) / 20)
    y = np.fft.irfft(F, len(y))
    return piek(y, 2200, 6 + 5 * (GRUIS - .6), .6)                       # glans van een enkelspoels: anders is de mix dof (gemeten)


def tik(y, db=7, tau=.035):
    return y * (1 + (10 ** (db / 20) - 1) * np.exp(-np.arange(len(y)) / SR / tau))


FREEPATS = os.environ.get('FREEPATS', '/home/user/freepats')         # git clone github.com/freepats/electric-guitar-FSBS-clean (CC0)
ZONES = {59: ('B3_s5', 4, 4), 61: ('C#4_s5', 4, 0), 64: ('E4_s6', 2, 0), 67: ('G4_s6', 2, 0), 71: ('B4_s6', 2, 0), 74: ('D5_s6', 2, 0),
         77: ('F5_s6', 2, 0)}                                        # grondtoets: (bestand, harde aanslagen, zachte aanslagen)


def fender(note, hard, keer):
    """Gitaar van proefclip 76 (Jordi, 25 dec: "ga maar met 76 bouwen"): schone Fender, elke aanslag een eigen opname; alleen de
    scherpe band rond 1850 Hz zachter. Geen vervorming."""
    import subprocess
    f = os.path.join(FREEPATS, 'electric-guitar-fsbs-clean/samples/bridge', ZONES[note][0] + ('_%02d' if hard else '_soft_%02d') % (keer + 1) + '.flac')
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    i = np.argmax(np.abs(x) > .04 * np.abs(x).max())
    x = filt(x[max(0, i - int(.002 * SR)):][:int((1.3 if note < 64 else .9) * SR)], 'highpass', 40, 1)
    x = piek(piek(x, 1850, -10, 1.0), 1000, 3, .8)
    x = x / np.sqrt((x[:int(.17 * SR)] ** 2).mean())
    return x if hard else .8 * x


PLUK = {67: 'G4_s6', 71: 'B4_s6', 74: 'D5_s6', 77: 'F5_s6', 80: 'G#5_s6', 82: 'A#5_s6'}
PLUK_KEER = {67: (1, 3), 71: (0, 1), 74: (1, 2), 77: (1, 3), 80: (0, 3), 82: (1, 3)}   # per toon de twee aanslagen met de sterkste grondtoon


def pluk(note, keer):
    """Dezelfde Fender voor de hoge lijn, maar geplukt: de aanslag steekt uit en de noot sterft snel uit. Echte opnames tot A#5. Jordi (25 dec) over
    de gewone aanslagen op die hoogte: "een doorlopende toon [...] wat niet als een gitaar klinkt"."""
    import subprocess
    f = os.path.join(FREEPATS, 'electric-guitar-fsbs-clean/samples/bridge', PLUK[note] + '_%02d.flac' % (keer + 1))
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    i = np.argmax(np.abs(x) > .04 * np.abs(x).max())
    x = filt(x[max(0, i - int(.002 * SR)):][:int(.7 * SR)], 'highpass', 40, 1)
    x = piek(x, 1850, -5, 1.0)
    x = x / np.sqrt((x[:int(.17 * SR)] ** 2).mean())
    return tik(verval(x, 34), 7, .03) + .25 * plectrum(len(x))


def bas(note):
    x = echt(34, note)                                                 # basgitaar met plectrum
    y = filt(x, 'lowpass', 300)
    y = piek(y, 440 * 2 ** ((note - 69) / 12), 9, 1.2)                     # stevige grondtoon, geen grom
    return tik(verval(1.2 * y / np.abs(y).max() + .6 * buizen(x, 1.2, 90, 2600), 16), 4) + .15 * plectrum(len(x))


def bleh():
    """Kreet: b (dichte lippen, plof), l, lange e die openvalt, h met tong. Bronklank = schorre zaagtand."""
    dur = 0.62
    n = int(SR * dur)
    t = np.arange(n) / SR
    f0 = np.interp(t, [0, .06, .16, .45, .62], [120, 165, 190, 120, 85]) * (1 + .02 * np.sin(2 * np.pi * 31 * t))
    ph = np.cumsum(f0) / SR
    bron = 2 * (ph % 1) - 1 + 0.35 * np.sign(np.sin(np.pi * ph))    # halve toonhoogte erbij = grom
    ruis = RNG.uniform(-1, 1, n)
    stem = np.interp(t, [0, .05, .07, .40, .52, .62], [.12, .12, 1, 1, .15, 0])
    adem = np.interp(t, [0, .05, .055, .08, .38, .47, .62], [0, 0, .8, .05, .08, .55, 0])
    F = [np.interp(t, [0, .06, .12, .19, .45, .62], v) for v in
         ([230, 330, 380, 680, 760, 700], [900, 1100, 1300, 1900, 1750, 1500], [2300, 2400, 2650, 2750, 2700, 2500])]
    x = bron * stem + ruis * adem
    y = np.zeros(n)
    for Fk, bw, g in zip(F, (90, 130, 200), (1, .8, .45)):
        r = np.exp(-np.pi * bw / SR)
        y1 = y2 = 0.0
        c = 2 * r * np.cos(2 * np.pi * Fk / SR)
        o = np.empty(n)
        for i in range(n):
            v = (1 - r) * x[i] + c[i] * y1 - r * r * y2
            o[i] = v
            y2, y1 = y1, v
        y += g * o / np.abs(o).max()
    return filt(np.tanh(2.2 * y / np.abs(y).max()), 'highpass', 150)


def droog(lagen, dur, tau):
    a = fs.drum_mix(lagen, dur)
    return a * np.exp(-np.arange(len(a)) / SR / tau)


def kick():
    a = droog(((36, 1., 0),), .26, .12)
    k = np.zeros(len(a)); m = int(SR * .012)
    k[:m] = RNG.uniform(-1, 1, m) * np.linspace(1, 0, m) ** 2             # tik van de klopper: hoorbaar op een klein speakertje
    return a / np.abs(a).max() + 0.8 * filt(k, 'bandpass', [1500, 5000])


def snare():
    a = droog(((40, 1., 0), (38, .7, 0)), .2, .07)
    n = len(a); r = filt(RNG.uniform(-1, 1, n), 'highpass', 1800) * np.exp(-np.arange(n) / SR / .055)
    a = filt(a, 'highpass', 170)
    return a / np.abs(a).max() + 0.7 * r / np.abs(r).max()


def bekken(noot, dur, tau, slag):
    """Bekken dat echt uitklinkt (het crashbekken op toets 53 duurt maar 0,2 s). slag = hoe hard de klap boven het geruis uitsteekt."""
    a = filt(fs.render('drum', noot, dur + .3, 124)[:int(SR * dur)], 'highpass', 500)
    t = np.arange(len(a)) / SR
    e = np.sqrt(np.convolve(a * a, np.ones(882) / 882, 'same')) + 1e-4
    a = a / e ** .6 * np.exp(-t / tau) * (1 + slag * np.exp(-t / .03))      # vlak de klank, zodat het geruis blijft staan
    return a


BANK = {   # naam: (samplefrequentie, grondtoets, functie)
    'fu_dada_bas_38': (11025, 38, lambda: bas(38)),
    'fu_dada_kick': (16000, 60, lambda: kick()),
    'fu_dada_snare': (fs.HELDER, 60, lambda: snare()),
    'fu_dada_tom': (16000, 60, lambda: droog(((45, 1., 0),), .28, .12)),
    'fu_dada_bleh': (16000, 60, bleh),
    'fu_dada_crash': (fs.HELDER, 60, lambda: bekken(49, 1.6, .7, 1.2)),
    'fu_dada_ruis': (fs.HELDER, 60, lambda: bekken(59, 1.0, .6, .8)),       # crash-ride: elke tel aangeslagen blijft hij ruisen
}

for _n, (_f, _h, _z) in ZONES.items():
    for _i in range(_h + _z):
        BANK['fu_dada_fender_%d_%s%d' % (_n, 'h' if _i < _h else 'z', _i % _h)] = (fs.HELDER if _n < 64 else 16000, _n, lambda n=_n, i=_i, h=_h: fender(n, i < h, i % h))

for _n in PLUK:
    for _i in range(2):
        BANK['fu_dada_pluk_%d_%d' % (_n, _i)] = (fs.HELDER, _n, lambda n=_n, i=_i: pluk(n, PLUK_KEER[n][i]))

GOED = ('fu_dada_bas_38', 'fu_dada_kick', 'fu_dada_snare', 'fu_dada_tom', 'fu_dada_bleh', 'fu_dada_crash', 'fu_dada_ruis', *(n for n in BANK if 'fender' in n))   # goed volgens Jordi (25 dec): alleen op naam opnieuw maken


def main():
    inc = open(fs.DATA).read()
    top = {n: max(np.abs(resample(fn(), SR, rate)).max() for m, (rate, k, fn) in BANK.items() if m[:17] == n[:17])
           for n, (rate, _, fn) in BANK.items() if 'fender' in n}      # binnen een zone houden de aanslagen hun onderlinge volume
    for name, (rate, key, fn) in BANK.items():
        if name in GOED and name not in sys.argv[1:]:
            continue
        a = resample(fn(), SR, rate)
        a = a / top[name] * .97 if name in top else fs.norm(a)
        fade = int(rate * .02)
        a[-fade:] *= np.linspace(1, 0, fade)
        write_wav(fs.OUT + name + '.wav', a, rate, key, None)
        if 'DirectSoundWaveData_%s::' % name not in inc:
            inc = inc.rstrip('\n') + '\n\n\t.align 2\nDirectSoundWaveData_%s::\n\t.incbin "sound/direct_sound_samples/fu/%s.bin"\n' % (name, name)
        e = np.sqrt(np.convolve(a * a, np.ones(rate // 100) / (rate // 100), 'same'))
        k = e.argmax()
        z = np.where(e[k:] < e[k] / 4)[0]
        S = np.abs(np.fft.rfft(a[:rate // 5] * np.hanning(rate // 5))) ** 2
        f = np.fft.rfftfreq(rate // 5, 1 / rate)
        extra = ''
        if key != 60:
            hz = fs.pitch_of(a, rate)
            extra = '  %+.0f cent' % (1200 * np.log2(hz / (440 * 2 ** ((key - 69) / 12))))
        print('%-16s %5d samples, -12 dB na %3d ms, energie 0/250/1k/2k/3.5k+: %s%s' % (
            name, len(a), (z[0] if len(z) else len(a)) * 1000 // rate,
            [int(100 * S[(f >= u) & (f < v)].sum() / S.sum()) for u, v in ((0, 250), (250, 1000), (1000, 2000), (2000, 3500), (3500, 11000))], extra))
    open(fs.DATA, 'w').write(inc)
    fs.write_voicegroup()


if __name__ == '__main__':
    main()
