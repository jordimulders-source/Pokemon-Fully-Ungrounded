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


def midden(note, gain=3.0, prog=27, sf=MS, hoog=3300):
    """Middenrijke overdrive: eerst het laag eruit, dan pas vervormen, daarna een bult rond 1,2 kHz (Fabienk KEXP, gitaar alleen:
    helft van de energie zit tussen 1 en 2 kHz). Doom doet het omgekeerde: laag erin en het midden eruit."""
    x = bron(prog, note, sf=sf) + .3 * bron(25, note)
    x = ds.tik(ds.filt(x, 'highpass', 520, 1), 6, .025)
    y = np.tanh(gain * x / np.abs(x).max() + .2) - np.tanh(.2)
    y = ds.filt(ds.filt(y, 'highpass', 130, 2), 'lowpass', hoog, 2)
    y = ds.piek(ds.piek(y, 1200, 9, .7), 250, -3, 1)
    y = ds.tik(ds.verval(y, 32), 5, .02)
    return y / np.abs(y).max() + .1 * ds.plectrum(len(y))


def zang(note, gain=3.0, prog=27, sf=MS):
    """midden(), maar vloeiend: de overdrive drukt de aanslag plat en houdt de toon vast (18 dB/s), zodat er geen gat valt."""
    x = bron(prog, note, sf=sf) + .15 * bron(25, note)
    x = ds.verval(ds.filt(x, 'highpass', 420, 1), 18)
    y = np.tanh(gain * x / np.abs(x).max() + .2) - np.tanh(.2)
    y = ds.piek(ds.filt(ds.filt(y, 'highpass', 130, 2), 'lowpass', 3300, 2), 1200, 7, .7)
    y = ds.tik(ds.verval(y, 18), 2, .02)
    return y / np.abs(y).max() + .06 * ds.plectrum(len(y))


def lus(note, gain=3.0):
    """Gitaar die blijft klinken zolang de noot duurt (idee van Jordi): na de aanslag loopt een stuk van een hele reeks trillingen
    rond, zoals een geluste sample op de GBA (loop_start in de sampleheader). Het volume in de lus is vlak gemaakt."""
    x = ds.filt(bron(27, note, sf=MS) + .15 * bron(25, note), 'highpass', 420, 1)
    x = np.tanh(gain * x / np.abs(x).max() + .2) - np.tanh(.2)
    x = ds.piek(ds.filt(ds.filt(x, 'highpass', 130, 2), 'lowpass', 3300, 2), 1200, 7, .7)
    k = int(SR * .04); e = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, 'same')) + 1e-5
    vlak = np.minimum(e[int(.05 * SR)] / e, 12); vlak[:int(.05 * SR)] = 1
    x = x * vlak
    per = SR / (440 * 2 ** ((note - 69) / 12))
    a, L = int(.22 * SR), int(round(round(.45 * SR / per) * per))   # lus van ±0,45 s, hele trillingen
    # beste aansluiting zoeken binnen een halve trilling
    w = int(per * 3)
    L = max(range(L - int(per / 2), L + int(per / 2)), key=lambda q: np.dot(x[a:a + w], x[a + q:a + q + w]))
    f = int(.12 * SR); r = np.linspace(0, 1, f)
    x[a + L - f:a + L] = x[a + L - f:a + L] * np.sqrt(1 - r) + x[a - f:a] * np.sqrt(r)
    y = np.concatenate([x[:a + L]] + [x[a:a + L]] * 6)
    return y / np.abs(y).max() + .06 * ds.plectrum(len(y))


def sarniezz(note):
    """Geluste gitaar, afgesteld op Sarniezz (KEXP) 0:30-1:00: aanslag, dan 10-13 dB terug en doorklinken; veel 250-500 Hz en glans."""
    x = lus(note, 1.5)
    x = ds.piek(ds.piek(ds.piek(x, 330, 14, .6), 1350, -9, .9), 3200, 9, .7)
    t = np.arange(len(x)) / SR
    x = x * (.17 + .83 * np.exp(-t / .045)) * 10 ** (-6 * t / 20)
    return x / np.abs(x).max() + .05 * ds.plectrum(len(x))


def mond(note):
    """Als sarniezz(), maar gespeeld zoals Jordi het voorzong (25 dec): zachtere aanslag, de toon blijft voller staan."""
    x = ds.piek(ds.piek(ds.piek(lus(note, 1.5), 330, 14, .6), 1350, -9, .9), 3200, 9, .7)
    t = np.arange(len(x)) / SR
    x = x * (.42 + .58 * np.exp(-t / .06)) * 10 ** (-5 * t / 20)
    return x / np.abs(x).max() + .04 * ds.plectrum(len(x))


_ = None
# zelfde ritme en dezelfde melodietonen als CEL/STAART in fu_bleb.py, maar niet steeds terug naar de lage grondtoon:
ZONDER_LAAG = [0, 7, _, _, 6, _, _, 3, _, 1, 0, _, _, 7, _, _, 10, _, _, 6, _, 3, _, 1]        # vorige toon klinkt door
LOPEND = [6, 7, _, 5, 6, _, 2.5, 3, _, 1, 0, _, 6, 7, _, 7, 10, _, 7, 6, 5, 3, 2.5, 1]         # een buurtoon ervoor in de plaats


# ronde 7: op elke achtste een nieuwe toon, want een aangehouden toon klinkt in deze riff als een pauze (Jordi hoorde ze ook in
# clips zonder volumedal). VOL_RIFF = de riff zelf met een doorgangstoon op elke lege plek; VOL_LOPEND = ook de lage noot vervangen.
VOL_RIFF = [0, 7, 5, 0, 6, 5, 0, 3, 2.5, 1, 0, 1, 0, 7, 6, 0, 10, 7, 0, 6, 5, 3, 2.5, 1, 6, 5, 3, 2.5, 1, 2.5, 0, 0] + \
           [0, 7, 5, 0, 6, 5, 0, 3, 2.5, 1, 0, 1, 0, 7, 6, 0, 10, 7, 0, 6, 5, 3, 2.5, 1, 6, 7, 6, 3, 1, 3, 2.5, 1]
VOL_LOPEND = [6, 7, 6, 5, 6, 5, 2.5, 3, 2.5, 1, 0, 1, 5, 7, 6, 7, 10, 7, 5, 6, 5, 3, 2.5, 1, 6, 5, 3, 2.5, 1, 2.5, 1, 0] + \
             [6, 7, 6, 5, 6, 5, 2.5, 3, 2.5, 1, 0, 1, 5, 7, 6, 7, 10, 7, 5, 6, 5, 3, 2.5, 1, 6, 7, 6, 3, 1, 3, 2.5, 1]


# ronde 8 (Jordi: "misschien ook door de toonladder die eigenlijk een soort reset veroorzaakt"): lijn en ladder los van elkaar.
# GOLF keert onderaan om in plaats van opnieuw te beginnen, ook bij het rondgaan; ANDERS vervangt de ladder (kleine secunde en
# tritonus boven de grondtoon) door een met hele tonen en neutrale tertsen (kwarttonen).
GOLF = [5, 6, 7, 6, 5, 3, 5, 6, 7, 10, 7, 6, 5, 3, 2.5, 1, 2.5, 3, 5, 6, 5, 3, 5, 6, 7, 6, 5, 3, 2.5, 1, 0, 1] + \
       [2.5, 3, 5, 3, 5, 6, 7, 6, 7, 10, 12, 10, 7, 6, 5, 6, 7, 6, 5, 3, 2.5, 3, 5, 3, 2.5, 1, 0, 1, 2.5, 3, 2.5, 3]
ANDERS = {0: 0, 1: 2, 2.5: 3.5, 3: 5, 5: 7, 6: 8.5, 7: 10, 10: 12, 12: 14}


# ronde 9 (Jordi: A "toonladders, akkoordprogressie uit angine de poitrine nummers halen en kijken of er een patroon in zit",
# B "kijken wat voor instrument we gebruiken voor de gitaar"). Patroon (ANGINE_STUDIE.md, hoofdstuk 4b): een gewone, open ladder
# (1 2 b3/3 4 5 6 b7, zoals dorisch) met trapjes van kwarttonen van b3 naar 3 en van b7 naar 1; geen kleine secunde of tritonus.
# De lijn is eigen werk, geen riff van de band.
DORISCH = [7, 9, 10, 9, 7, 5, 4, 3.5, 3, 3.5, 4, 5, 7, 5, 4, _, 7, 9, 10, 10.5, 11, 11.5, 12, 10, 9, 7, 5, 4, 3.5, 3, 0, _] + \
          [7, 9, 10, 9, 7, 5, 4, 3.5, 3, 3.5, 4, 5, 7, 9, 10, _, 12, 11.5, 11, 10.5, 10, 9, 7, 9, 10, 9, 7, 5, 4, 3.5, 3, 4]
BAS_1_3_4 = [0, _, 0, 0, _, 0, 10, 12, 0, _, 0, 0, _, 0, -2, _, 3, _, 3, 3, _, 3, 5, 3, 5, _, 5, 5, _, 3, -2, -1]     # i - III - IV
# ronde 10 (Jordi: "ja het doom gevoel is weg, maar het ritmische nu ook", "daar komt de melodie telkens thuis"): korte figuren die op
# de grondtoon landen en daar blijven hangen. Aankomen, niet vertrekken: Doom begint op de lage noot en springt weg.
THUIS_OUD_RITME = [7, 5, _, 4, 3.5, _, 3, 0, _, 3, 0, _, 7, 9, _, 10, 9, _, 7, 5, _, 4, _, 0, 7, 5, 4, 3.5, 3, _, 0, _] + \
                  [7, 5, _, 4, 3.5, _, 3, 0, _, 3, 0, _, 7, 9, _, 10, 9, _, 7, 5, _, 4, _, 0, 10, 9, 7, 5, 4, 3, 0, _]
THUIS_KORT = ([7, 9, 7, 5, 4, 3, 0, _] * 3 + [7, 9, 10, 11, 12, _, 12, _]) * 2
THUIS_TRAP = ([0, _, 3, 3.5, 4, _, 0, _] * 3 + [7, 5, 4, 3, 0, _, 0, _]) + ([0, _, 3, 3.5, 4, _, 0, _] * 3 + [7, 9, 10, 11, 12, _, 0, _])
THUIS_ZEVEN = ([7, 5, 4, 3.5, 3, 0, _] * 4 + [7, 9, 10, 11]) + ([7, 5, 4, 3.5, 3, 0, _] * 4 + [3, 4, 0, _])   # 7 over de 4/4
# ronde 11 (Jordi: "alle gitaren een beetje gek [...] door de melodie die je hebt gekozen die heel dissonant is"): een terts tegelijk,
# geen halve tonen of kwarttonen achter elkaar; alleen ZUIVER_TRAP heeft een keer per vier maten een trapje, op weg naar huis.
ZUIVER_OUD_RITME = [7, 5, _, 3, 5, _, 3, 0, _, -2, 0, _, 7, 10, _, 12, 10, _, 7, 5, _, 3, _, 0, 7, 5, 3, 5, 3, _, 0, _] + \
                   [7, 5, _, 3, 5, _, 3, 0, _, -2, 0, _, 7, 10, _, 12, 10, _, 7, 5, _, 3, _, 0, 7, 10, 7, 5, 3, _, 0, _]
_z = [7, 10, 7, 5, 3, 5, 0, _]
ZUIVER_KORT = (_z * 3 + [7, 10, 12, 10, 7, 10, 12, _]) * 2
ZUIVER_TRAP = (_z * 3 + [7, 10, 12, 10, 7, 10, 12, _]) + (_z * 3 + [10, 10.5, 11, 11.5, 12, _, 12, _])
ZUIVER_LICHT = ([7, 9, 7, 5, 4, 2, 0, _] * 3 + [7, 9, 12, 9, 7, 9, 12, _]) * 2                      # grote terts
# ronde 12: twee manieren om thuis te komen, uit tabulatuur via Jordi (eigen riffs, geen noten van de band).
# DICHTBIJ (idee uit Mata Zyklek): geen rust, klein bereik, meer dan de helft is thuis, elke vierde keer een trapje.
# LANDING (idee uit Utzp): wisselend ritme in zestienden, loopje naar huis, landen, even lucht (R = rust).
R = 'R'
DICHTBIJ = ([0, -2, 0, 0, 3, 2, 0, 0] * 3 + [0, -2, 0, 0, 2, 2.5, 3, 3.5]) * 2
_l = [0, _, _, R, 7, _, _, 5, _, _, 7, _, 10, _, 7, _, 5, _, 3, _, _, _, 5, _, 3, _, 0, _, _, _, -2, _,
      0, _, _, R, 7, _, _, 5, _, _, 7, _, 12, _, 10, _, 7, _, _, 5, 3, _, 0, _, R, _, _, _, 7, 5, 3, 2]
LANDING = _l * 2
# echte elektrische gitaar: npm pack tonejs-instrument-guitar-electric-wav (samples CC-BY 3.0, tonejs-instruments), uitgepakt in:
GITAAR_WAV = os.environ.get('GITAAR_WAV', '')


def echte(note, gain=1.6, mid=1500, amp=False):
    """Opgenomen elektrische gitaar door een klein versterkertje: laag eruit, licht vervormen, bult in het midden (Fabienk KEXP,
    gitaar alleen: helft van de energie tussen 1 en 2 kHz)."""
    zones = {54: 'Fs3', 57: 'A3', 60: 'C4', 63: 'Ds4', 66: 'Fs4', 69: 'A4', 72: 'C5'}
    k = min(zones, key=lambda q: abs(q - note))
    rate, x = wavfile.read(os.path.join(GITAAR_WAV, zones[k] + '.wav'))
    x = x.astype(float); x = x.mean(1) if x.ndim > 1 else x
    x = x[np.argmax(np.abs(x) > .03 * np.abs(x).max()):]           # begint precies op de aanslag
    x = resample(x, rate, SR); n = int(1.6 * SR); st = 2 ** ((note - k) / 12)
    x = np.interp(np.arange(n) * st, np.arange(len(x)), x, right=0)
    if amp:                                                        # stand via Jordi: gain 3.5, bas 5, midden 5, hoog 6, presence 4.5
        x = ds.filt(x, 'highpass', 90, 1); x /= np.abs(x).max()
        y = np.tanh(1.2 * x + .1) - np.tanh(.1)                    # lichte overdrive, alles vlak, alleen iets meer hoog
        y = ds.piek(ds.filt(y, 'lowpass', 5000, 2), 2800, 4, .8)   # luidspreker: niets boven 5 kHz, klein bultje
        return y / np.abs(y).max()
    x = ds.filt(x, 'highpass', 260, 1); x /= np.abs(x).max()
    y = np.tanh(gain * x + .15) - np.tanh(.15)
    y = ds.piek(ds.piek(ds.filt(ds.filt(y, 'highpass', 150, 2), 'lowpass', 5200, 2), mid, 13, .8), 2800, 5, .8)
    return y / np.abs(y).max()


FREEPATS = os.environ.get('FREEPATS', '/home/user/freepats')         # git clone github.com/freepats/electric-guitar-FSBS-clean en -dist1 (CC0)
_opname = {}


def opname(soort, note, hard, keer):
    """Ronde 14 (Jordi: "teveel als een synth en niet als een gitaar"): Fender, elke toon vier keer hard en vier keer zacht echt
    ingespeeld. Geen vervorming of klankfilter erbij; alleen GBA-kwaliteit (8 bits, 21024 Hz). Geeft (sample, rate, grondtoon)."""
    import glob, re
    m = os.path.join(FREEPATS, 'electric-guitar-fsbs-' + soort, 'samples', 'bridge')
    zones = {}
    for f in glob.glob(m + '/*_01.flac'):
        t = re.match(r'([A-G])(#|b|s)?(\d)_(s\d)_01', os.path.basename(f))
        if t:
            zones['C D EF G A B'.index(t[1]) + {'#': 1, 's': 1, 'b': -1}.get(t[2], 0) + 12 * (int(t[3]) + 1)] = os.path.basename(f)[:-8]
    k = min(zones, key=lambda q: (abs(q - note), q)); key = (soort, k, hard, keer)
    if key not in _opname:
        f = os.path.join(m, zones[k] + ('_' if hard else '_soft_') + '%02d.flac' % (keer + 1))
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float)
        i = np.argmax(np.abs(x) > .04 * np.abs(x).max()); x = x[max(0, i - int(.002 * SR)):][:int(1.6 * SR)]
        x = ds.filt(x, 'highpass', 40, 1)                          # alleen de onhoorbare trilling eruit (tikt bij het afkappen)
        a, rate = gba(x, 21024)
        _opname[key] = (.25 / np.sqrt((a[:int(.17 * rate)] ** 2).mean()) * a, rate)   # elke opname even luid
    return _opname[key] + (k,)


def ingespeeld(gm, tonen, start, soort, basis, hamer=False, los=.012):
    """Echte aanslagen om de beurt, hard op de tel en zacht ertussen; geen kunstmatig glijden. hamer = het trapje wordt op een snaar
    gegrepen: om de andere toon geen nieuwe aanslag, de opname loopt door op de nieuwe hoogte."""
    ev = lengtes(tonen, 'lang'); k = n = 0
    while k < len(ev):
        i, x, ln = ev[k]; groep = [(i, x, ln)]
        if hamer and k + 1 < len(ev) and 0 < ev[k + 1][1] - x <= 1 and x >= 2:
            groep.append(ev[k + 1])
        k += len(groep); hard = i % 4 == 0 or x >= 2
        a, rate, wortel = opname(soort, basis + groep[0][1], hard, n % 4); n += 1
        duur = sum(g[2] for g in groep) * ACHT; m = int((duur + 4 * los) * SR)
        toon = np.full(m, float(basis + x))
        if len(groep) > 1:
            q = int(ln * ACHT * SR); toon[q:] = basis + groep[1][1]
        y = np.interp(np.cumsum(2 ** ((toon - wortel) / 12) * rate / SR), np.arange(len(a)), a, right=0)
        d = int(duur * SR); y[d:] *= np.exp(-np.arange(m - d) / SR / los)
        s0 = int((start + i * ACHT) * SR); y = y[:len(gm) - s0]
        gm[s0:s0 + len(y)] += y * (1 if hard else .8)


def effecten(x, welke, grond):
    """Ronde 16, naar gear-tekst via Jordi. chorus = tweede, licht zwevende kopie (Jazz Chorus; GBA: tweede stem met detune);
    rand = heel lichte overdrive; ring = maal een sinus op de grondtoon (GBA: in de sample gebakken); ring_trap = alleen in het trapje."""
    n = np.arange(len(x)); t = n / SR
    if 'fabienk' in welke:                                         # boventonen naar Fabienk (studio) vanaf 1:31: sterk midden, zacht hoog
        x = ds.piek(ds.filt(ds.filt(x, 'lowpass', 1600, 2), 'lowpass', 1650, 4), 1000, 5, 1.0)
    if 'tussen' in welke:                                          # ronde 18: half zo ver als 'fabienk'
        x = ds.piek(ds.filt(ds.filt(x, 'lowpass', 2600, 1), 'lowpass', 3000, 2), 1000, 3, 1.0)
    if 'randjes' in welke:                                         # alleen de scherpe band 1300-2600 Hz zachter, de lucht erboven blijft
        x = ds.piek(ds.piek(x, 1850, -10, 1.0), 1000, 3, .8)
    if 'plectrum' in welke:                                        # alleen de eerste 40 ms van elke aanslag zachter in het hoog
        d = ds.filt(x, 'lowpass', 1300, 2); t8 = t % ACHT; w = np.clip(1 - t8 / .04, 0, 1) * .75
        x = x * (1 - w) + d * w
    if 'rand' in welke:
        v = np.abs(x).max(); y = np.tanh(2.2 * x / v + .1) - np.tanh(.1); x = y / np.abs(y).max() * v
    if 'ring' in welke or 'ring_trap' in welke:
        y = x * np.sin(2 * np.pi * 440 * 2 ** ((grond - 69) / 12) * t) * 1.4
        mix = np.full(len(x), .4)
        if 'ring_trap' in welke:
            a = (t / ACHT) % 32; mix = np.convolve(np.where((a >= 28) & (t < 64 * ACHT), .6, 0), np.ones(200) / 200, 'same')
        x = (1 - mix) * x + mix * y
    if 'chorus' in welke:
        w = (.009 + .0022 * np.sin(2 * np.pi * .8 * t)) * SR
        x = .62 * x + .62 * np.interp(n - w, n, x, left=0)
    return x


def hals(note):
    """Ronder: jazzgitaar (halselement) uit de soundfont, licht vervormd."""
    x = ds.filt(bron(26, note, 1.6, MS), 'highpass', 220, 1); y = np.tanh(2 * x / np.abs(x).max() + .15) - np.tanh(.15)
    y = ds.piek(ds.filt(y, 'lowpass', 4000, 2), 1400, 10, .7)
    return ds.tik(y, 5, .02) / np.abs(y).max()


def zang_oct(note):
    a, b = zang(note), zang(note + 12, 2)
    return a / np.abs(a).max() + .7 * b / np.abs(b).max()


def vloei(gm, tonen, start, g, u, wortel, basis, glij, over=.03, vol=1.0, schuif=0, landen=False, stap=1):
    """Aaneengesloten lijn: elke toon duurt tot de volgende (+ `over` s uitklinken). glij = de tweede toon van een paar wordt niet
    opnieuw aangeslagen maar op dezelfde snaar gegrepen (hammer-on/slide): toonhoogte verandert, klank loopt door. Op de GBA kan
    dat met een pitch bend op een aangehouden noot."""
    ev = [(i * stap, x, ln * stap) for i, x, ln in lengtes(tonen, 'lang') if x != 'R']
    k = 0
    while k < len(ev):
        groep = [ev[k]]
        if glij and k + 1 < len(ev) and ev[k][2] == 1 and abs(ev[k + 1][1] - ev[k][1]) <= 12 and ev[k][0] % 3 == 0:
            groep.append(ev[k + 1])
        k += len(groep)
        i0 = groep[0][0]
        duur = (groep[-1][0] + groep[-1][2] - i0) * ACHT
        a, rate = u if i0 % 2 else g
        n = int((duur + over * 3) * SR)
        toon = np.full(n, float(basis + groep[0][1]))
        if len(groep) > 1:
            q = int(ACHT * SR); m = int(.018 * SR)                 # 18 ms schuiven
            toon[q:] = basis + groep[1][1]; toon[q - m:q] = np.linspace(basis + groep[0][1], basis + groep[1][1], m)
        if schuif and k > len(groep):                              # schuift in 25 ms vanaf de vorige toon, hooguit een hele toon
            q0 = int(.025 * SR); van = np.clip(ev[k - len(groep) - 1][1] - groep[0][1], -2, 2) * schuif
            toon[:q0] += np.linspace(van, 0, q0)
        pos = np.cumsum(2 ** ((toon - wortel) / 12) * rate / SR)
        x = np.interp(pos, np.arange(len(a)), a, right=0)
        if len(groep) > 1:                                         # de vinger geeft een klein zetje
            t = np.arange(n - q) / SR; x[q:] *= 1 + .35 * np.exp(-t / .06)
        d = int(duur * SR); x[d:] *= np.exp(-np.arange(n - d) / SR / over)
        s = int((start + i0 * ACHT) * SR); x = x[:max(0, len(gm) - s)]
        gm[s:s + len(x)] += vol * x * ((1 if groep[-1][2] > 1 else .72) if landen else (1 if i0 % 3 == 0 else .9))


# --- de vier geluidskanalen van de GBA zelf (kosten geen samplestem): twee blokgolven, wave, noise ---
def blok(note, duty=.25):
    """Blokgolf, aangehouden, met de 16 volumestappen van de chip."""
    n = int(SR * 1.3); f = 440 * 2 ** ((note - 69) / 12)
    x = np.where((np.arange(n) * f / SR) % 1 < duty, 1.0, -1.0)
    x -= x.mean()                                                  # zonder dit ploft elke noot
    return ds.filt(x * np.round(np.linspace(15, 9, n)) / 15, 'lowpass', 12000, 2)


WAVE = np.array([8, 11, 13, 15, 14, 15, 12, 13, 10, 12, 9, 11, 8, 10, 6, 8, 7, 9, 5, 6, 3, 5, 2, 3, 0, 2, 1, 4, 3, 6, 5, 7]) / 7.5 - 1; WAVE -= WAVE.mean()   # 32 x 4 bits, expres rafelig


def drone(note, dur, vib=.18):
    """Wavekanaal: een lange toon die nooit stopt, met traag zweven (0,7 Hz)."""
    t = np.arange(int(SR * dur)) / SR
    f = 440 * 2 ** ((note - 69 + vib * np.sin(2 * np.pi * .7 * t)) / 12)
    x = WAVE[(np.cumsum(f) / SR * 32).astype(int) % 32]
    return x * np.minimum(1, t / .15) * np.minimum(1, (dur - t) / .1)


def ruis(dur, klok, kort=False):
    """Noisekanaal: echte LFSR (kort = 7 bits, metalig)."""
    r, uit = 0x7FFF, []
    for _ in range(int(dur * klok) + 1):
        b = (r ^ (r >> 1)) & 1; r = (r >> 1) | (b << 14)
        if kort:
            r = (r & ~0x40) | (b << 6)
        uit.append(1.0 if r & 1 else -1.0)
    n = int(SR * dur); x = np.array(uit)[(np.arange(n) * klok / SR).astype(int)]
    return x * np.round(15 * (1 - np.arange(n) / n)) / 15


RUIS = [(1.5, .5, 9000), (5, .25, 16000), (6.25, .9, 6000), (11.5, .25, 16000), (14, 1.4, 8000), (19.5, .5, 12000), (21, .25, 16000), (26.25, .7, 7000), (29.5, .3, 16000)]


def chip(lagen, g, u, wortel, omhoog, laat):
    """Stereo laag met alleen chipkanalen onder of naast de gitaar."""
    N = int(SR * (64 * ACHT + 1.2)); uit = np.zeros((N, 2))
    if 'drone' in lagen:
        d = drone(D, 64 * ACHT); uit[:len(d)] += .085 * d[:, None]
    if 'ruis' in lagen:
        for k in range(2):
            for i, (q, ln, klok) in enumerate(RUIS):
                x = ruis(ln * ACHT, klok, i % 3 == 2); a = int((32 * k + q) * ACHT * SR); uit[a:a + len(x)] += .075 * x[:, None]
    if 'detune' in lagen or 'echo' in lagen or 'lead' in lagen:
        b = gba(blok(62), 21024)
        def lijn(cent, wacht):
            m = np.zeros(N)
            for k in range(2):
                vloei(m, riff(k), 32 * k * ACHT + wacht + laat, b, b, 62, D + 12 + cent / 100, True)
            return m
        if 'detune' in lagen:                                      # twee kanalen een paar cent uit elkaar, links en rechts
            uit[:, 0] += .055 * lijn(-9, 0); uit[:, 1] += .055 * lijn(9, 0)
        if 'echo' in lagen:                                        # valse echo: links, dan rechts, steeds zachter
            uit[:, 0] += .055 * lijn(0, ACHT * .75); uit[:, 1] += .035 * lijn(0, ACHT * 1.5)
        if 'lead' in lagen:
            uit[:, 0] += .13 * lijn(-6, 0) + .05 * lijn(0, ACHT * .75); uit[:, 1] += .13 * lijn(6, 0) + .035 * lijn(0, ACHT * 1.5)
    return uit


TEGEN = [24, None, None, 22, None, 21.5, 24, None, None, 27, None, 25, 24, None, None, 22,
         None, 21.5, 24, None, None, 27, None, 25, 30, None, 27, None, 25, None, 24, None]


def midden_oct(note):
    a, b = midden(note), midden(note + 12, 2)
    return a / np.abs(a).max() + .8 * b / np.abs(b).max()


HAAK = [24, 24, 22, 21.5, 24, 24, 27, 25]                           # de tweede gitaar uit het nummer (deel "gaten")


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


def proef(nr, titel, klank, soort, omhoog=0, rate=21024, echo=0, wissel=False, tweede=None, vloeiend=None, over=.03, lagen=(), laat=0, gitaar=True, lijn=None, schuif=0, basvolgt=False, bas=None, landen=False, stap=1, spel=None, toets=0, warm=False, effect=()):
    wortel = 56 + omhoog
    if klank is None and not spel:
        raise SystemExit('clip %s gebruikte een oude gitaarsample die uit de ROM is; de mp3 staat nog in de map' % nr)
    g = np.zeros(8) if klank is None else gba(klank(wortel), rate)
    if klank is None:
        wortel = 50 + omhoog
    u = op(g) if wissel else g
    m = np.zeros(int(SR * (64 * ACHT + 1.2)))
    gm = np.zeros_like(m)
    if spel:                                                       # {soort opname: volume}
        for soort_, vol in spel.items():
            if soort_ != 'hamer':
                z = np.zeros_like(m); ingespeeld(z, lijn, 0, soort_, D + omhoog + toets, spel.get('hamer', False)); gm += vol * z
        if warm:                                                   # toonknop iets dicht
            gm = ds.filt(gm, 'lowpass', 1500, 1)
        gm = effecten(gm, effect, D + omhoog + toets)
    elif vloeiend:
        for k in range(2):
            vloei(gm, lijn[int(32 / stap) * k:int(32 / stap) * (k + 1)] if lijn and len(lijn) == 64 / stap else (lijn or riff(k)[:24]) + riff(k)[24:], 32 * k * ACHT + laat, g, u, wortel, D + omhoog, vloeiend == 'glij', over, schuif=schuif, landen=landen, stap=stap)
    for k in range(0 if vloeiend else 2):
        for i, x, ln in lengtes(riff(k), soort):
            v = 1.0 if i % 3 == 0 and i < 24 else .8
            leg(gm, (32 * k + i) * ACHT, u if i % 2 else g,      # hand gaat door: tel = down, ertussen = up
                wortel, D + omhoog + x, ln * ACHT, v)
    if echo:                                                       # korte echo op een halve achtste
        s = int(SR * ACHT * 1.5); gm[s:] += echo * gm[:-s].copy()
    g2 = np.zeros_like(gm)
    if tweede:                                                     # vult precies de gaten van de riff: twee korte tikken per groepje
        h = gba(tweede(74), rate); hu = op(h)
        if vloeiend:
            for k in range(2):
                vloei(g2, TEGEN, 32 * k * ACHT, h, hu, 74, D, True, over)
        for k in range(0 if vloeiend else 2):
            for q, x in enumerate(HAAK):
                t = (32 * k + q * 3 + 2) * ACHT
                leg(g2, t, h, 74, D + x, .42 * ACHT, 1); leg(g2, t + ACHT / 2, hu, 74, D + x - (5 if q % 2 else 3), .42 * ACHT, .8)
        g2 *= .075 / np.sqrt((g2[:int(SR * 32 * ACHT)] ** 2).mean())
    gm *= .115 / np.sqrt((gm[:int(SR * 32 * ACHT)] ** 2).mean())
    b, kick, snare, hat = uit_rom('fu_dada_bas_38'), uit_rom('fu_dada_kick'), uit_rom('fu_dada_snare'), uit_rom('fu_dembow_hat') \
        if os.path.exists(fs.OUT + 'fu_dembow_hat.wav') else None
    for i, x, ln in lengtes(bas or lijn[int(32 / stap):] if bas or basvolgt else riff(1), soort):
        if x != 'R':
            leg(m, (32 + i * stap) * ACHT, b, 38, D - 12 + toets + x, ln * stap * ACHT, .42)
    for q in range(32, 64):
        t = q * ACHT
        if q % 8 in (0, 3, 4):
            leg(m, t, kick, 60, 60, .3, .55)
        if q % 8 in (2, 6):
            leg(m, t, snare, 60, 60, .3, .5)
        if hat:
            leg(m, t, hat, 60, 60, .1, .14)
    y = np.stack([m + gm * 1.15 + g2 * .55, m + gm * .85 + g2 * 1.3], 1) if tweede else m + gm
    if lagen:
        y = (m + gm * gitaar)[:, None] + chip(lagen, g, u, wortel, omhoog, laat)
    y = np.tanh(y / np.abs(y).max() * 1.1)
    f = UIT + '%d_%s' % (nr, titel)
    wavfile.write(f + '.wav', SR, (y / np.abs(y).max() * 30000).astype(np.int16))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f + '.wav', '-b:a', '160k', f + '.mp3'], check=True)
    os.remove(f + '.wav')
    x = gm[:int(SR * 32 * ACHT)]
    x = x + g2[:len(x)]
    P = np.abs(np.fft.rfft(x)) ** 2; fr = np.fft.rfftfreq(len(x), 1 / SR)
    print('%d %-26s energie %% 60/250/500/1k/2k/3.5k:' % (nr, titel), [int(100 * P[(fr >= a) & (fr < b)].sum() / P.sum())
                                                                    for a, b in ((60, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 3500), (3500, 9000))])


W = dict(wissel=True)
G = dict(wissel=True, vloeiend='glij')
M = dict(wissel=True, vloeiend='los', schuif=1)
T = dict(M, omhoog=12, basvolgt=True, landen=True)                  # bas speelt de riff mee, zoals bij de band
A9 = dict(lijn=DORISCH, bas=BAS_1_3_4)
PROEVEN = [('nu_alles_lang', None, 'lang', {}), ('alles_kort', None, 'kort', {}), ('kort_en_lang', None, 'mix', {}),
           ('kort_en_lang_down_en_up', None, 'mix', W), ('zelfde_maar_octaaf_hoger', None, 'mix', dict(W, omhoog=12)),
           ('dun_en_helder', strat, 'mix', W), ('octaver_en_echo', octaver, 'mix', dict(W, echo=.3)),
           ('klein_versterkertje', randje, 'mix', W), ('palm_mute_alleen_down', funk, 'kort', {}),
           # ronde 2 (tabel van Jordi: "mid-forward overdrive; interlocking single-note lines instead of power chords")
           ('midden_licht', lambda n: midden(n, 1.5), 'mix', W), ('midden_meer_overdrive', lambda n: midden(n, 6), 'mix', W),
           ('midden_warme_gitaar', lambda n: midden(n, 3, 26, None, 2600), 'mix', W),
           ('midden_octaaf_hoger', midden, 'mix', dict(W, omhoog=12)),
           ('midden_twee_gitaren', midden, 'mix', dict(W, tweede=midden)),
           ('midden_twee_gitaren_octaver', midden_oct, 'mix', dict(W, tweede=midden_oct)),
           # ronde 3 (Jordi: "er zitten telkens pauzes tussen de tonen en dat is bij angine de poitrine echt nooit")
           ('aaneen', zang, 'lang', dict(W, vloeiend='los')), ('aaneen_glijdend', zang, 'lang', dict(W, vloeiend='glij')),
           ('aaneen_in_elkaar_klinkend', zang, 'lang', dict(W, vloeiend='glij', over=.12)),
           ('aaneen_schoner', lambda n: zang(n, 1.0), 'lang', dict(W, vloeiend='glij')),
           ('aaneen_twee_gitaren', zang, 'lang', dict(W, vloeiend='glij', tweede=zang)),
           ('aaneen_twee_gitaren_octaver', zang_oct, 'lang', dict(W, vloeiend='glij', tweede=zang_oct)),
           # ronde 4 (tips van Jordi: chiptune-achtig; wave als drone, noise-stoten, detune, valse echo, slepende lead)
           ('chip_drone', zang, 'lang', dict(G, lagen=('drone',))), ('chip_drone_en_ruis', zang, 'lang', dict(G, lagen=('drone', 'ruis'))),
           ('chip_detune', zang, 'lang', dict(G, lagen=('detune',))), ('chip_valse_echo', zang, 'lang', dict(G, lagen=('echo',))),
           ('chip_alles_samen', zang, 'lang', dict(G, lagen=('drone', 'ruis', 'detune', 'echo'))),
           ('chip_alles_slepend', zang, 'lang', dict(G, lagen=('drone', 'ruis', 'detune', 'echo'), laat=.045)),
           ('chip_zonder_gitaar', zang, 'lang', dict(G, lagen=('drone', 'ruis', 'lead'), gitaar=False)),
           # ronde 5 (Jordi: "samples gebruiken die de gitaren toestaan om door te blijven klinken")
           ('lus_blijft_klinken', lus, 'lang', G), ('lus_schoner', lambda n: lus(n, 1.0), 'lang', G),
           ('lus_met_drone_en_detune', lus, 'lang', dict(G, lagen=('drone', 'detune'))),
           # afgesteld op de plek die Jordi noemde ("sarniezz bijv vanaf 30 sec")
           ('lus_naar_sarniezz', sarniezz, 'lang', dict(wissel=True, vloeiend='los')),
           # ronde 6: voiceclip van Jordi ("dit is wat ik denk te horen"): speelwijze eruit gemeten, geen noten overgenomen
           ('mond_zelfde_riff', mond, 'lang', M), ('mond_zonder_lage_noot', mond, 'lang', dict(M, lijn=ZONDER_LAAG)),
           ('mond_lopende_lijn', mond, 'lang', dict(M, lijn=LOPEND)),
           # ronde 7 (Jordi: "op 32 na is het allemaal slecht", "overal zitten er pauzes in"): klank van 32, geen lege plekken meer
           ('vol_zelfde_riff_opgevuld', sarniezz, 'lang', dict(M, lijn=VOL_RIFF)), ('vol_lopende_lijn', sarniezz, 'lang', dict(M, lijn=VOL_LOPEND)),
           ('vol_lopende_lijn_vloeiend', mond, 'lang', dict(M, lijn=VOL_LOPEND, vloeiend='glij')),
           ('golf_zelfde_ladder', sarniezz, 'lang', dict(M, lijn=GOLF, basvolgt=True)),
           ('riff_andere_ladder', sarniezz, 'lang', dict(M, lijn=[ANDERS[x] for x in VOL_RIFF], basvolgt=True)),
           ('golf_andere_ladder', sarniezz, 'lang', dict(M, lijn=[ANDERS[x] for x in GOLF], basvolgt=True)),
           ('dorisch_klank_van_32', sarniezz, 'lang', dict(M, **A9)), ('dorisch_echte_gitaar_laag', echte, 'lang', dict(M, **A9)),
           ('dorisch_echte_gitaar', echte, 'lang', dict(M, omhoog=12, **A9)),
           ('dorisch_echte_gitaar_overdrive', lambda n: echte(n, 6, 1300), 'lang', dict(M, omhoog=12, **A9)),
           ('dorisch_ronde_gitaar', hals, 'lang', dict(M, omhoog=12, **A9)),
           ('thuis_oud_ritme', echte, 'lang', dict(T, lijn=THUIS_OUD_RITME)), ('thuis_korte_zin', echte, 'lang', dict(T, lijn=THUIS_KORT)),
           ('thuis_trapje', echte, 'lang', dict(T, lijn=THUIS_TRAP)), ('thuis_zeven_over_vier', echte, 'lang', dict(T, lijn=THUIS_ZEVEN)),
           ('zuiver_oud_ritme', echte, 'lang', dict(T, lijn=ZUIVER_OUD_RITME)), ('zuiver_korte_zin', echte, 'lang', dict(T, lijn=ZUIVER_KORT)),
           ('zuiver_met_een_trapje', echte, 'lang', dict(T, lijn=ZUIVER_TRAP)), ('zuiver_grote_terts', echte, 'lang', dict(T, lijn=ZUIVER_LICHT)),
           ('zuiver_korte_zin_ronde_gitaar', hals, 'lang', dict(T, lijn=ZUIVER_KORT)),
           ('dicht_bij_huis', echte, 'lang', dict(T, lijn=DICHTBIJ)), ('landing_met_lucht', echte, 'lang', dict(T, lijn=LANDING, stap=.5)),
           ('versterkerstand_riff_van_52', lambda n: echte(n, amp=True), 'lang', dict(T, lijn=ZUIVER_KORT)),
           ('versterkerstand_riff_van_57', lambda n: echte(n, amp=True), 'lang', dict(T, lijn=LANDING, stap=.5)),
           # ronde 14 (Jordi: "ja 56 klopt!", maar "het klinkt telkens teveel als een synth"): riff van 56, alleen de gitaar anders
           ('ingespeeld_schoon', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1))),
           ('ingespeeld_versterker', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(dist1=1))),
           ('ingespeeld_schoon_en_versterker', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1, dist1=.6))),
           ('ingespeeld_schoon_trapje_gegrepen', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1, hamer=True))),
           ('ingespeeld_schoon_octaaf_lager', None, 'lang', dict(T, omhoog=0, lijn=DICHTBIJ, spel=dict(clean=1))),
           # ronde 15 (Jordi: "60 is de beste", "maar ik vind deze net iets te hoog"): alles lager (bas mee), of alleen minder schel
           ('schoon_3_lager', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3)),
           ('schoon_5_lager', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-5)),
           ('schoon_7_lager', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-7)),
           ('schoon_zelfde_hoogte_warmer', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), warm=True)),
           # ronde 16 (gear-tekst via Jordi: Jazz Chorus, edge of breakup, ring modulator); hoogte van 66
           ('schoon_chorus', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-5, effect=('chorus',))),
           ('schoon_klein_randje', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-5, effect=('rand',))),
           ('schoon_ringmodulator', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-5, effect=('ring',))),
           ('chorus_ring_alleen_trapje', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-5, effect=('ring_trap', 'chorus'))),
           # ronde 17 (Jordi: "fabienk studio vanaf 1:31")
           ('klank_fabienk', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3, effect=('fabienk',))),
           ('klank_fabienk_chorus', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3, effect=('fabienk', 'chorus'))),
           # ronde 18 (Jordi: 73/74 "kloppen maar zijn te dof", 65 "is ok, maar heeft die scherpe randjes teveel")
           ('tussen_65_en_73', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3, effect=('tussen',))),
           ('randjes_eraf', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3, effect=('randjes',))),
           ('randjes_eraf_zachter_plectrum', None, 'lang', dict(T, lijn=DICHTBIJ, spel=dict(clean=1), toets=-3, effect=('randjes', 'plectrum')))]
if __name__ == '__main__':
    for nr, p in enumerate(PROEVEN, 1):
        if len(sys.argv) < 2 or str(nr) in sys.argv[1:]:
            proef(nr, *p[:3], **p[3])
