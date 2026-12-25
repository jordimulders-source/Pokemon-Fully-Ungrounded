#!/usr/bin/env python3
"""Klanken voor de battle themes van Bleb Florp (stijl: Angine de Poitrine; meetwaarden in docs/concept/muziek/ANGINE_STUDIE.md).
Gitaar, bas en drums uit FluidR3 door een eigen versterker; de kreet is gesynthetiseerd; niets uit opnames van de band.
  fu_dada_gtr_50/62/74   schone elektrische gitaar die doorklinkt (v1 kort snaarmodel: "meer een synth"; v2 vervormd: "echt net doom", Jordi)
  fu_dada_oct_62/74      dezelfde gitaar met een octaaf erboven (octaver)
  fu_dada_akk_50         open akkoord (grondtoon, kwint, octaaf) in een sample: een stem, dus als geheel een kwarttoon te schuiven
  fu_dada_bas_38         bas met plectrum en overdrive
  fu_dada_kick/snare/tom gedempte, droge drums        fu_dada_bleh   de kreet
De programma's (88-93) en drumtoetsen (76-79) staan in fu_samples.py.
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


def gitaar(note, octaaf=0.0):
    x = echt(27, note) + .6 * echt(25, note)                          # elektrisch schoon + staalsnaren voor de aanslag
    y = schoon(x / np.abs(x).max(), note)
    y = y / np.abs(y).max()
    if octaaf:
        h = echt(27, note + 12); h = schoon(h, note + 12)
        y = y + octaaf * h / np.abs(h).max()
    y = tik(verval(y, 26))
    return y / np.abs(y).max() + .22 * plectrum(len(y))


def akkoord(note):
    n = int(SR * DUUR)
    y = np.zeros(n)
    for i, (iv, g) in enumerate(((0, 1), (7, .8), (12, .8))):  # elke snaar los, een duidelijke haal
        s = int(SR * .012 * i)
        h = schoon(echt(27, note + iv) + .6 * echt(25, note + iv), note + iv)
        y[s:] += g * (h / np.abs(h).max())[:n - s]
    y = tik(verval(y, 22), 5)
    return y / np.abs(y).max() + .22 * plectrum(n)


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


BANK = {   # naam: (samplefrequentie, grondtoets, functie)
    'fu_dada_gtr_50': (11025, 50, lambda: gitaar(50)), 'fu_dada_gtr_62': (11025, 62, lambda: gitaar(62)),
    'fu_dada_gtr_74': (11025, 74, lambda: gitaar(74)),
    'fu_dada_oct_62': (11025, 62, lambda: gitaar(62, .9)), 'fu_dada_oct_74': (11025, 74, lambda: gitaar(74, .7)),
    'fu_dada_akk_50': (11025, 50, lambda: akkoord(50)),
    'fu_dada_bas_38': (11025, 38, lambda: bas(38)),
    'fu_dada_kick': (16000, 60, lambda: kick()),
    'fu_dada_snare': (fs.HELDER, 60, lambda: snare()),
    'fu_dada_tom': (16000, 60, lambda: droog(((45, 1., 0),), .28, .12)),
    'fu_dada_bleh': (16000, 60, bleh),
}

GOED = ('fu_dada_kick', 'fu_dada_snare', 'fu_dada_tom', 'fu_dada_bleh')   # goed volgens Jordi (25 dec): alleen op naam opnieuw maken


def main():
    inc = open(fs.DATA).read()
    for name, (rate, key, fn) in BANK.items():
        if name in GOED and name not in sys.argv[1:]:
            continue
        a = fs.norm(resample(fn(), SR, rate))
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
