#!/usr/bin/env python3
"""Zoektocht naar de gitaarklank voor Bleb Florp (Jordi, 25 dec: "we moeten naar een gitaarsound op zoek"; vermoeden: "hoe lang de
snaren aangeslagen worden per toon"). Speelt dezelfde riff (fu_bleb.py) steeds met een ding anders: eerst de nootlengte, dan de aanslag (down- en upstrokes; Jordi: "strakke palm mutes en veel downstrokes
blijkbaar is wat doom kenmerkend maakt"), dan de klank.
Elk proefje: vier maten gitaar alleen, dan vier maten met bas en drums. Buiten de game gerekend, wel met samples van GBA-kwaliteit
(8 bits, een grondsample per klank, lineair verschoven). Niet in de ROM.
Vereist: apt install fluid-soundfont-gm musescore-general-soundfont. Gebruik: python3.11 tools/grounded/gitaar_proef.py [nr ...]"""
import glob, os, subprocess, sys, warnings
warnings.filterwarnings('ignore')
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_samples as fs
import dada_samples as ds
from fu_bleb import riff, D
from sample_utils import resample

UIT, SR, BPM = 'docs/concept/muziek/gitaarproef/', 44100, 172
MS = next(iter(glob.glob('/usr/share/sounds/sf3/MuseScore_General*.sf3')), None)
ACHT = 30 / BPM                                                     # een achtste in seconden
GEWOON = fs.SF2


def bron(prog, note, dur=1.25, sf=None, vel=112):
    fs.SF2 = sf or GEWOON
    x = fs.fit(fs.render(prog, note, dur, vel), int(SR * dur))
    fs.SF2 = GEWOON
    return x / np.abs(x).max()


def gba(x, rate):
    x = resample(x / np.abs(x).max(), SR, rate)
    return np.round(x * 127) / 127, rate


def strat(note, laag=170):
    """Dun en helder: andere gitaaropname, onderkant eruit, harde tik."""
    x = bron(27, note, sf=MS) + .35 * bron(25, note)
    x = ds.filt(x, 'highpass', laag, 2)
    x = ds.piek(ds.piek(x, 2600, 7, .7), 400, -5, .8)
    x = ds.tik(ds.verval(x, 34), 8, .02)
    return x / np.abs(x).max() + .2 * ds.plectrum(len(x))


def funk(note):
    """Hand op de snaren: gedempte aanslag met een klein beetje toon."""
    x = bron(28, note) + .5 * bron(27, note, sf=MS)
    x = ds.piek(ds.filt(x, 'highpass', 150, 2), 1800, 6, .7)
    return ds.verval(x, 60) / np.abs(x).max() + .25 * ds.plectrum(len(x))


def octaver(note):
    a, b = strat(note), strat(note + 12, 250)
    return a / np.abs(a).max() + .9 * b / np.abs(b).max()


def randje(note):
    """Klein versterkertje: alleen de middentonen vervormen, onderkant eruit."""
    x = ds.filt(strat(note, 220), 'bandpass', [260, 3800], 1)
    y = np.tanh(3.5 * x / np.abs(x).max() + .3) - np.tanh(.3)
    y = ds.verval(ds.filt(y, 'highpass', 230, 2), 34)
    return y / np.abs(y).max()


def lengtes(tonen, soort):
    """[(achtste, toon, lengte in achtsten)]; kort = ±0,4, lang = tot de volgende toon."""
    out, lang = [], {1, 10, 16, 22, 31}                             # welke tonen mogen doorklinken bij 'mix'
    for i, x in enumerate(tonen):
        if x is None:
            continue
        j = i + 1
        while j < len(tonen) and tonen[j] is None:
            j += 1
        vol = j - i
        out.append((i, x, {'kort': .42, 'lang': vol}.get(soort, vol if i in lang else .42)))
    return out


def leg(mix, t, smp, wortel, noot, dur, vol, los=.012):
    a, rate = smp
    r = 2 ** ((noot - wortel) / 12) * rate / SR
    n = min(int((dur + los * 4) * SR), int((len(a) - 2) / r))
    x = np.interp(np.arange(n) * r, np.arange(len(a)), a)
    k = int(dur * SR)
    if k < n:
        x[k:] *= np.exp(-np.arange(n - k) / SR / los)
    s = int(t * SR)
    x = x[:max(0, len(mix) - s)]
    mix[s:s + len(x)] += vol * x


def op(smp):
    """Upstroke: het plectrum pakt de dunne kant eerst; dunner, helderder en zachter ingezet dan een downstroke."""
    a, r = smp
    b, c = butter(1, min(700, r * .4), 'highpass', fs=r)
    x = lfilter(b, c, a) * 1.0 + .25 * a
    k = int(r * .004); x[:k] *= np.linspace(.2, 1, k)
    return x / np.sqrt((x[:r // 5] ** 2).mean()) * np.sqrt((a[:r // 5] ** 2).mean()) * .85, r


def uit_rom(naam):
    r, a = wavfile.read(fs.OUT + naam + '.wav')
    return (a.astype(float) - 128) / 127, r


def proef(nr, titel, klank, soort, omhoog=0, rate=21024, echo=0, wissel=False):
    wortel = 56 + omhoog
    g = uit_rom('fu_dada_gtr_50' if not omhoog else 'fu_dada_gtr_62') if klank is None else gba(klank(wortel), rate)
    if klank is None:
        wortel = 50 + omhoog
    u = op(g) if wissel else g
    m = np.zeros(int(SR * (64 * ACHT + 1.2)))
    gm = np.zeros_like(m)
    for k in range(2):
        for i, x, ln in lengtes(riff(k), soort):
            v = 1.0 if i % 3 == 0 and i < 24 else .8
            leg(gm, (32 * k + i) * ACHT, u if i % 2 else g,      # hand gaat door: tel = down, ertussen = up
                wortel, D + omhoog + x, ln * ACHT, v)
    if echo:                                                       # korte echo op een halve achtste
        s = int(SR * ACHT * 1.5); gm[s:] += echo * gm[:-s].copy()
    gm *= .115 / np.sqrt((gm[:int(SR * 32 * ACHT)] ** 2).mean())
    b, kick, snare, hat = uit_rom('fu_dada_bas_38'), uit_rom('fu_dada_kick'), uit_rom('fu_dada_snare'), uit_rom('fu_dembow_hat') \
        if os.path.exists(fs.OUT + 'fu_dembow_hat.wav') else None
    for i, x, ln in lengtes(riff(1), soort):
        leg(m, (32 + i) * ACHT, b, 38, D - 12 + x, ln * ACHT, .42)
    for q in range(32, 64):
        t = q * ACHT
        if q % 8 in (0, 3, 4):
            leg(m, t, kick, 60, 60, .3, .55)
        if q % 8 in (2, 6):
            leg(m, t, snare, 60, 60, .3, .5)
        if hat:
            leg(m, t, hat, 60, 60, .1, .14)
    y = m + gm
    y = np.tanh(y / np.abs(y).max() * 1.1)
    f = UIT + '%d_%s' % (nr, titel)
    wavfile.write(f + '.wav', SR, (y / np.abs(y).max() * 30000).astype(np.int16))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f + '.wav', '-b:a', '160k', f + '.mp3'], check=True)
    os.remove(f + '.wav')
    x = gm[:int(SR * 32 * ACHT)]
    P = np.abs(np.fft.rfft(x)) ** 2; fr = np.fft.rfftfreq(len(x), 1 / SR)
    print('%d %-26s zwaartepunt %4.0f Hz, onder 300 Hz %2.0f%%' % (nr, titel, (fr * P).sum() / P.sum(), 100 * P[fr < 300].sum() / P.sum()))


W = dict(wissel=True)
PROEVEN = [('nu_alles_lang', None, 'lang', {}), ('alles_kort', None, 'kort', {}), ('kort_en_lang', None, 'mix', {}),
           ('kort_en_lang_down_en_up', None, 'mix', W), ('zelfde_maar_octaaf_hoger', None, 'mix', dict(W, omhoog=12)),
           ('dun_en_helder', strat, 'mix', W), ('octaver_en_echo', octaver, 'mix', dict(W, echo=.3)),
           ('klein_versterkertje', randje, 'mix', W), ('palm_mute_alleen_down', funk, 'kort', {})]
if __name__ == '__main__':
    for nr, p in enumerate(PROEVEN, 1):
        if len(sys.argv) < 2 or str(nr) in sys.argv[1:]:
            proef(nr, *p[:3], **p[3])
