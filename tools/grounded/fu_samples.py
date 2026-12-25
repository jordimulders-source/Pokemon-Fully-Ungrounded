#!/usr/bin/env python3
"""Fully Ungrounded: de gedeelde instrumentenset (fu_*) voor alle nieuwe Latijns-Amerikaanse muziek.

Eén set eigen samples die elk nummer hergebruikt (zuinig met ROM, Jordi 22 okt): Andes (charango, quena, zampoña,
bombo), Afro-Peruaans/Caribisch (cajón, bongó, conga's, güiro, shaker, claves, cowbell), cumbia/tango (accordeon),
fanfare/salsa (trombone; trompet en tuba zijn de vanilla-samples), nylongitaar, reggaeton (808-bas, dembow-kick en
-snare, supersaw-stab) en samba (surdo, tamborim, caixa, agogô, cuíca, apito; cavaquinho = de charango).

Bronnen: FluidR3 (GM-soundfont, via fluidsynth) en een paar gesynthetiseerde klanken (808, kick, cajón, surdo,
tamborim, supersaw) met exacte loops. Melodische samples op 11.025 Hz,
slagwerk op 16.000 Hz; alles ongecomprimeerd (geen DPCM, 22 dec). Alles in sound/direct_sound_samples/fu/.
De voicegroup (sound/voicegroups/fu.inc + drumsets/fu.inc + keysplits/fu_*.inc) schrijft dit script ook.

Vereist: apt-get install fluidsynth fluid-soundfont-gm; pip install mido numpy.
Gebruik: python3 tools/grounded/fu_samples.py [naam ...]   (zonder namen: alles)"""
import os, subprocess, sys, tempfile, wave
import numpy as np
import mido

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sample_utils import resample, write_wav

SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
OUT = 'sound/direct_sound_samples/fu/'
DATA = 'sound/direct_sound_data.inc'
MEL, DRUM = 11025, 16000
HELDER = 21024               # samplefrequentie van de mixer: heldere drums (dembow)
SR = 44100
RNG = np.random.default_rng(20261022)


# ---- bronnen ------------------------------------------------------------------------------------------------------
def render(prog, note, dur, vel=110):
    """Eén noot uit FluidR3 (mono, 44,1 kHz, -1..1). prog 'drum' = GM-drumkit (kanaal 10)."""
    m = mido.MidiFile(ticks_per_beat=480)
    t = mido.MidiTrack(); m.tracks.append(t)
    ch = 9 if prog == 'drum' else 0
    if ch == 0:
        t.append(mido.Message('program_change', program=prog, time=0))
    t.append(mido.Message('note_on', channel=ch, note=note, velocity=vel, time=0))
    t.append(mido.Message('note_off', channel=ch, note=note, velocity=0, time=int(dur * 960)))
    with tempfile.TemporaryDirectory() as d:
        mid, wav = os.path.join(d, 'n.mid'), os.path.join(d, 'n.wav')
        m.save(mid)
        subprocess.run(['fluidsynth', '-ni', '-g', '1.0', '-R', '0', '-C', '0', '-r', str(SR), '-F', wav, SF2, mid],
                       check=True, capture_output=True)
        w = wave.open(wav)
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1)
    a = a / 32768.0
    s = int(np.argmax(np.abs(a) > 0.002))
    return a[s:]


def fit(a, n):
    out = np.zeros(n)
    out[:min(n, len(a))] = a[:n]
    return out


def shift(a, cents):
    """Toonhoogte verschuiven door te herbemonsteren (korter/langer), voor dubbele snaren en musette."""
    r = 2 ** (cents / 1200)
    n = int(len(a) / r)
    return np.interp(np.arange(n) * r, np.arange(len(a)), a)


def lowpass(a, hz, rate=SR):
    k = np.exp(-2 * np.pi * hz / rate)
    out, y = np.empty_like(a), 0.0
    for i, x in enumerate(a):
        y = (1 - k) * x + k * y
        out[i] = y
    return out


def highpass(a, hz, rate=SR):
    return a - lowpass(a, hz, rate)


def env(n, attack, decay, rate=SR):
    t = np.arange(n) / rate
    e = np.exp(-t / decay)
    if attack:
        e *= np.minimum(1, t / attack)
    return e


def norm(a, peak=0.97):
    return a / max(1e-9, np.abs(a).max()) * peak


# ---- melodische instrumenten (FluidR3) --------------------------------------------------------------------------------
def charango(note):
    """Charango: kleine tokkelluit met dubbele snaren (paren, deels in octaven), helder en kort. Staalsnarige gitaar
    (GM 25) + een vleugje banjo (GM 105) voor de tik, de snaarparen als een tweede stem 7 cent hoger, en de octaafsnaar."""
    n = int(SR * 0.9)
    a = fit(render(25, note, 0.9, 112), n) + 0.30 * fit(render(105, note, 0.9, 100), n)
    a = a + 0.85 * fit(shift(a, 7), n) + 0.22 * fit(render(25, note + 12, 0.9, 96), n)
    a = highpass(a, 180)
    return a * env(n, 0, 0.45) ** 0.6


def charango_strum(root=64):
    """Rasgueo: een neerwaartse slag over vijf snaarparen in kwinten/octaven (grondtoon, kwint, octaaf, octaaf+kwint,
    twee octaven) zonder terts, dus bruikbaar onder mineur én majeur; 1 kanaal voor een heel akkoord."""
    n = int(SR * 1.0)
    out = np.zeros(n)
    for i, (iv, g) in enumerate(((0, 1.0), (7, 0.9), (12, 0.95), (19, 0.7), (24, 0.55))):
        s = int(SR * 0.011 * i)                                       # 11 ms tussen de snaren
        x = fit(render(25, root + iv, 0.9, 108), n)
        x = x + 0.8 * fit(shift(x, 6), n)
        out[s:] += g * fit(x, n - s)
    out = highpass(out, 160)
    return out * env(n, 0, 0.5) ** 0.5


def windy(note, progs, dur, breath=0.0, vib=None, rest=0.25):
    """Blaasinstrument: mix van GM-programma's [(prog, gain)], optioneel ademruis in de aanzet (quena: houtig, veel lucht)."""
    n = int(SR * dur)
    a = sum(g * fit(render(p, note, dur, 112), n) for p, g in progs)
    if breath:
        f = 440 * 2 ** ((note - 69) / 12)
        noise = RNG.standard_normal(n)
        noise = lowpass(highpass(noise, f * 1.5), f * 4)
        e = rest + (1 - rest) * np.exp(-np.arange(n) / (SR * 0.08))       # lucht vooral in de aanzet, daarna wat blijft
        a = a / max(1e-9, np.abs(a).max()) + breath * noise / np.abs(noise).max() * e
    return a


def accordion(note):
    """Accordeon met musette (twee rietjes, één ±12 cent hoger): GM 21 + een verschoven kopie."""
    n = int(SR * 1.4)
    a = fit(render(21, note, 1.4, 110), n)
    return a + 0.75 * fit(shift(a, 12), n)


def loop_best(a, rate, want, at=0.45, xf=0.4):
    """Loop van ±want s in het aanhoudende deel, op het punt waar het signaal het best op zichzelf lijkt, met de
    laatste xf van de loop gecrossfade met wat vóór het loopbegin staat (geen klik)."""
    s = int(len(a) * at)
    W, n = int(rate * want), int(rate * 0.04)
    best = max(range(int(W * 0.85), int(W * 1.15)),
               key=lambda L: np.dot(a[s:s + n], a[s + L:s + L + n]) / (np.linalg.norm(a[s + L:s + L + n]) + 1e-9))
    e = s + best
    f = int(best * xf)
    w = np.linspace(0, 1, f)
    a = a[:e].copy()
    a[e - f:e] = a[e - f:e] * (1 - w) + a[s - f:s] * w
    return a, (s, e)


# ---- gesynthetiseerd (exacte loops) ---------------------------------------------------------------------------------
def bass808():
    """808-bas op C2: een aanzet met een korte toonval (van +7 halve tonen) en een tik, daarna een licht verzadigde
    sinus. Loop = precies 7 perioden (1180 samples op 11.025 Hz = 65,40 Hz)."""
    rate, L, k = MEL, 1180, 7
    f = k * rate / L
    head = int(rate * 0.12)
    t = np.arange(head + 3 * L) / rate
    glide = f * (1 + (2 ** (7 / 12) - 1) * np.exp(-t / 0.018))
    ph = 2 * np.pi * np.cumsum(glide) / rate
    a = np.tanh(1.8 * np.sin(ph)) / np.tanh(1.8)
    a[:int(rate * 0.004)] += np.linspace(0.6, 0, int(rate * 0.004)) * RNG.standard_normal(int(rate * 0.004)) * 0.3
    # het loopdeel moet exact periodiek zijn: neem een schone periode-reeks met dezelfde fase als het einde
    tail = np.tanh(1.8 * np.sin(2 * np.pi * f * np.arange(L) / rate + ph[head])) / np.tanh(1.8)
    a = np.concatenate([a[:head], tail])
    return norm(a), rate, 36, (head, head + L)


def supersaw():
    """Supersaw voor stabs en leads (reggaeton): drie zaagtanden op C4 die exact 131/130/132 perioden in de loop doen
    (±13 cent), bandbegrensd. Loop = 5520 samples (0,5 s); de zweving loopt naadloos door."""
    rate, L = MEL, 5520
    t = np.arange(L) / rate
    a = np.zeros(L)
    for k, g in ((131, 1.0), (130, 0.8), (132, 0.8)):
        f = k * rate / L
        for h in range(1, int(rate / 2 / f)):
            roll = 1.0 if h * f < 3000 else max(0.0, 1 - (h * f - 3000) / 2000)
            a += g * roll * np.sin(2 * np.pi * h * f * t + 0.37 * k * h) / h
    a = norm(a, 0.9)
    head = np.tile(a, 1)[:int(rate * 0.02)] * np.linspace(0, 1, int(rate * 0.02))  # zachte aanzet (geen klik)
    full = np.concatenate([head, a])
    return full, rate, 60, (len(head), len(full))


def aanslag(a, drive):
    """De tik van de aanslag afronden: anders vult die de 8 bits en blijft voor de toon zelf maar 3-4 bit over (ruis)."""
    return np.tanh(drive * a / np.abs(a).max())


def staaf(prog, note, dur, attack_s=0.0, lp=None):
    """Vibrafoon/rhodes: FluidR3-toon met het uitsterven eruit gerekend, zodat er een vlakke loop in kan; het uitsterven
    doet de envelope van de voicegroup (decay). Zo klinkt een lange noot door zonder een sample van 3 s."""
    n = int(SR * dur)
    a = fit(render(prog, note, dur + 0.3, 104), n)
    if lp:
        a = lowpass(a, lp)
    t = np.arange(n) / SR
    w = int(SR * 0.05)
    e = np.sqrt(np.convolve(a * a, np.ones(w) / w, 'same')) + 1e-9
    m = (t > 0.35) & (t < dur - 0.1)
    k = np.polyfit(t[m], np.log(e[m]), 1)[0]                      # uitsterven in het aanhoudende deel
    return aanslag(a * np.where(t < 0.25, 1, np.exp(-k * (t - 0.25))), 2.5)


def reese():
    """Donkere synthbas (dembow-gang): twee zaagtanden op C2 die zweven (63 en 64 perioden per loop, 27 cent), boventonen tot
    ±1,4 kHz zodat de lijn ook op de GBA-speaker te volgen is, licht verzadigd."""
    rate, k = MEL, 64
    L = int(round(rate * k / 65.406))
    t = np.arange(L) / rate
    a = np.zeros(L)
    for kk, g in ((64, 1.0), (63, 0.5)):
        f = kk * rate / L
        for h in range(1, 24):
            a += g * np.sin(2 * np.pi * h * f * t + 0.5 * h * (kk == 63)) / h / (1 + (h * f / 900) ** 3)
    a = norm(np.tanh(1.3 * a / np.abs(a).max() * 1.4))
    head = a[-int(rate * 0.01):] * np.linspace(0, 1, int(rate * 0.01))
    full = np.concatenate([head, a])
    return full, rate, 36, (len(head), len(full))


def synthpluck(note):
    """Synthpluck (reggaeton): zaagtand + blok waarvan de boventonen snel uitsterven, 0,45 s."""
    n = int(SR * 0.45)
    t = np.arange(n) / SR
    f = 440 * 2 ** ((note - 69) / 12)
    a = np.zeros(n)
    for h in range(1, 12):
        if h * f > 5000:
            break
        g = 1.0 if h % 2 else 0.6
        a += g / h * np.sin(2 * np.pi * h * f * t) * np.exp(-t * (4.5 + 5.0 * (h - 1)))
    return a * np.minimum(1, t / 0.002)


def kick():
    """Dembow-kick: sinus 170 -> 50 Hz in ±50 ms, korte tik, licht verzadigd, 0,35 s."""
    n = int(DRUM * 0.35)
    t = np.arange(n) / DRUM
    f = 50 + 120 * np.exp(-t / 0.025)
    a = np.sin(2 * np.pi * np.cumsum(f) / DRUM) * np.exp(-t / 0.14)
    a += 0.35 * RNG.standard_normal(n) * np.exp(-t / 0.003)
    return norm(np.tanh(2.2 * a))


def kamer(a, g, duur=0.11, seed=5):
    """Korte kamergalm in de sample zelf (Jordi, 22 dec, over de eerste dembow: "steriel, kaal, dof"): een droge synthslag zonder
    ruimte klinkt steriel. Uitstervende ruis als galm, 8 ms na de slag."""
    n = int(SR * duur)
    ir = highpass(np.random.default_rng(seed).standard_normal(n), 500) * np.exp(-np.arange(n) / (SR * duur * 0.33))
    nat = np.convolve(a, ir)[:len(a)]
    nat = np.concatenate([np.zeros(int(SR * 0.008)), nat])[:len(a)]
    return a + g * np.abs(a).max() * nat / np.abs(nat).max()


def pers(a, drive):
    return np.tanh(drive * a / np.abs(a).max())


def dembow_kick():
    """De 'tum' (v5, Jordi over v4: "het klinkt wat blikkerig en wat plat, het beukt nog niet goed genoeg"): eerst een harde stoot
    (550 -> 52 Hz in ±20 ms), dan een lange diepe dreun die niet platgedrukt is; boventonen alleen in de stoot."""
    n = int(SR * 0.36)
    t = np.arange(n) / SR
    f = 52 + 90 * np.exp(-t / 0.035) + 420 * np.exp(-t / 0.007)
    ph = 2 * np.pi * np.cumsum(f) / SR
    a = np.tanh(1.7 * np.sin(ph)) * np.where(t < 0.08, 1, np.exp(-(t - 0.08) / 0.13))
    a += 0.55 * np.tanh(5 * np.sin(ph)) * np.exp(-t / 0.030)         # stoot: hoorbaar op een kleine speaker
    echt = render('drum', 36, 0.4, 124)
    echt = fit(echt / np.abs(echt).max(), n)
    return pers(a + 0.35 * highpass(echt, 900) * np.exp(-t / 0.012), 1.25)


def dembow_klap(lagen, toon, lijf, duur, galm, seed, hoog=14000):
    """De 'pa' (v5): lijf van een gestemde trom (`toon` Hz, zakt iets) onder echte opnames; hoog afgerond in plaats van opgedreven,
    want dat klonk blikkerig. Galm donker, zodat hij diepte geeft en geen sis."""
    n = int(SR * duur)
    t = np.arange(n) / SR
    a = np.zeros(n)
    for noot, g, cent in lagen:
        x = render('drum', noot, duur + 0.2, 122)
        x = fit(shift(x, cent) if cent else x, n)
        a += g * x / np.abs(x).max()
    a = lowpass(highpass(a, 120), hoog)
    a = a + 1.0 * highpass(a, 2800)
    ph = 2 * np.pi * np.cumsum(toon * (1 + 0.7 * np.exp(-t / 0.010))) / SR
    trom = (np.sin(ph) + 0.45 * np.sin(1.59 * ph)) * np.exp(-t / 0.055)
    a = pers(a / np.abs(a).max() + lijf * trom, 2.0)
    r = kamer(a, 1.0, duur=0.16, seed=seed) - a
    return pers(a + galm * lowpass(lowpass(r, 3500), 3500), 1.2)


def dembow_pa(lagen, duur, galm, seed):
    """De 'pa': lagen van echte opnames (GM-snare, rand, timbale, klap), geperst, met een korte kamer erachter."""
    n = int(SR * duur)
    a = np.zeros(n)
    for noot, g, cent in lagen:
        x = render('drum', noot, duur + 0.2, 122)
        x = fit(shift(x, cent) if cent else x, n)
        a += g * x / np.abs(x).max()
    a = highpass(a, 160)
    a = pers(a / np.abs(a).max() + 2.6 * highpass(highpass(a, 4000), 4000) / np.abs(a).max(), 2.2)   # veel glans: "dof" (Jordi)
    a = kamer(a, galm, seed=seed)
    return pers(a + 0.8 * highpass(a, 4500), 1.3)


def hoog(noot, duur):
    """Hihat/shaker helder: alles onder 3 kHz weg."""
    a = highpass(highpass(fit(render('drum', noot, duur + 0.2, 120), int(SR * duur)), 3000), 3000)
    return pers(a, 1.5)


def cajon(kind):
    """Cajón: 'bass' = doffe houten dreun (±85 Hz) met een tik; 'slap' = rand van het slagvlak: houtige 300 Hz-body
    plus ratelende snaren (ruis 1,5-6 kHz)."""
    if kind == 'bass':
        n = int(DRUM * 0.4)
        t = np.arange(n) / DRUM
        f = 85 + 40 * np.exp(-t / 0.012)
        a = np.sin(2 * np.pi * np.cumsum(f) / DRUM) * np.exp(-t / 0.09)
        a += 0.25 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.03)
        nz = lowpass(RNG.standard_normal(n), 1800, DRUM) * np.exp(-t / 0.006)
        return norm(a + 0.6 * nz)
    n = int(DRUM * 0.3)
    t = np.arange(n) / DRUM
    body = (np.sin(2 * np.pi * 310 * t) + 0.5 * np.sin(2 * np.pi * 520 * t)) * np.exp(-t / 0.035)
    nz = RNG.standard_normal(n)
    snares = lowpass(highpass(nz, 1500, DRUM), 6000, DRUM) * np.exp(-t / 0.07)
    click = highpass(nz, 2500, DRUM) * np.exp(-t / 0.004)
    return norm(0.8 * body + 1.1 * snares / np.abs(snares).max() + 0.7 * click / np.abs(click).max())


def surdo():
    """Surdo: grote samba-trom, diep (±62 Hz) met lange nagalm, een vilten klop en een beetje vel (GM 41 eronder)."""
    n = int(DRUM * 0.9)
    t = np.arange(n) / DRUM
    f = 62 + 22 * np.exp(-t / 0.02)
    a = np.sin(2 * np.pi * np.cumsum(f) / DRUM) * np.exp(-t / 0.33)
    tom = resample(fit(shift(render('drum', 41, 0.9, 120), -700), int(SR * 0.9)), SR, DRUM)
    nz = lowpass(RNG.standard_normal(n), 900, DRUM) * np.exp(-t / 0.01)
    return norm(a + 0.45 * fit(tom, n) / max(1e-9, np.abs(tom).max()) + 0.5 * nz / np.abs(nz).max())


def tamborim():
    """Tamborim: klein trommeltje met een stokje, hoog en droog (±560 Hz + boventoon) met een tik."""
    n = int(DRUM * 0.12)
    t = np.arange(n) / DRUM
    a = (np.sin(2 * np.pi * 560 * t) + 0.6 * np.sin(2 * np.pi * 1210 * t)) * np.exp(-t / 0.028)
    nz = highpass(RNG.standard_normal(n), 2000, DRUM) * np.exp(-t / 0.004)
    return norm(a + 0.9 * nz / np.abs(nz).max())


def drum_mix(parts, dur):
    """[(GM-drumnoot, gain, cent-verschuiving)] gemengd, 44,1 kHz."""
    n = int(SR * dur)
    return sum(g * fit(shift(render('drum', k, dur + 0.2, 118), c) if c else render('drum', k, dur + 0.2, 118), n)
               for k, g, c in parts)


def zonder_waas(a, hz, tau):
    """Trom schoonmaken: onder `hz` blijft alles, daarboven sterft de klank uit met tijdconstante `tau` (s). De FluidR3-
    trommen houden daar anders een ruiswaas over die onder een heel nummer hoorbaar blijft (Altiplano, 22 dec)."""
    laag = a
    for _ in range(3):
        laag = lowpass(laag, hz)
        laag = lowpass(laag[::-1], hz)[::-1]          # heen en terug: geen faseverschuiving, dus aanslag blijft heel
    return laag + (a - laag) * np.exp(-np.arange(len(a)) / (SR * tau))


# ---- de lijst ------------------------------------------------------------------------------------------------------
# naam: (functie, soort) ; soort 'mel' = 11.025 Hz, grondtoon = noot; 'loop' = met loop; 'drum' = 16 kHz, toets 60
def bank():
    B = {}
    B['fu_charango_64'] = ('pluck', 64, lambda: charango(64))
    B['fu_charango_76'] = ('pluck', 76, lambda: charango(76))
    B['fu_charango_strum'] = ('pluck', 64, lambda: charango_strum(64))
    # quena v2 (18 dec): FluidR3-dwarsfluit (73) heeft ingebouwde vibrato (±10-14 cent, gemeten) en 73+77 samen zweefden:
    # Jordi hoorde 'valse fluiten' (Altiplano-intro, La Paz, Realm Trio). Nu de stabiele panfluit (75, ±2 cent) als kern,
    # een octaafboventoon voor de scherpere quena-klank en meer lucht; vibrato alleen nog via CC1 in het nummer (klein).
    B['fu_quena_69'] = ('wind', 69, lambda: windy(69, ((75, 1.0),), 1.3, breath=0.26))
    B['fu_quena_81'] = ('wind', 81, lambda: windy(81, ((75, 1.0),), 1.3, breath=0.22))
    B['fu_zampona_67'] = ('wind', 67, lambda: windy(67, ((75, 1.0),), 1.3, breath=0.28))
    B['fu_zampona_79'] = ('wind', 79, lambda: windy(79, ((75, 1.0),), 1.3, breath=0.22))
    B['fu_accordion_60'] = ('reed', 60, lambda: accordion(60))
    B['fu_accordion_72'] = ('reed', 72, lambda: accordion(72))
    B['fu_trombone_55'] = ('brass', 55, lambda: fit(render(57, 55, 1.1, 127), int(SR * 1.1)))
    B['fu_trombone_67'] = ('brass', 67, lambda: fit(render(57, 67, 1.1, 127), int(SR * 1.1)))
    B['fu_nylon_52'] = ('pluck', 52, lambda: fit(render(24, 52, 1.2, 112), int(SR * 1.2)) * env(int(SR * 1.2), 0, 0.6) ** 0.4)
    B['fu_nylon_64'] = ('pluck', 64, lambda: fit(render(24, 64, 1.0, 112), int(SR * 1.0)) * env(int(SR * 1.0), 0, 0.5) ** 0.4)
    B['fu_cuica'] = ('pluck', 72, lambda: fit(render('drum', 79, 0.45, 118), int(SR * 0.45)))
    # schone set (22 dec, Jordi over Altiplano: 'Beide wel veel ruis op de achtergrond'): zelfde klanken, maar zonder DPCM
    # (die kostte 5-12 dB toon/ruis bij nylon, charango en quena_81) en met ademruis alleen in de aanzet van de fluiten
    for nt, br in ((69, 0.26), (81, 0.22)):
        B['fu_schoon_quena_%d' % nt] = ('wind', nt, lambda nt=nt, br=br: windy(nt, ((75, 1.0),), 1.3, breath=br, rest=0.02))
    for nt, br in ((67, 0.28), (79, 0.22)):
        B['fu_schoon_zampona_%d' % nt] = ('wind', nt, lambda nt=nt, br=br: windy(nt, ((75, 1.0),), 1.3, breath=br, rest=0.02))
    B['fu_schoon_bombo'] = ('drum', None, lambda: zonder_waas(drum_mix(((41, 1.0, -450), (35, 0.7, 0)), 0.7), 400, 0.018))
    B['fu_schoon_bombo_aro'] = ('drum', None, lambda: zonder_waas(drum_mix(((37, 1.0, -200), (77, 0.5, -300)), 0.18), 40, 0.03))
    # 22 dec: bossa nova, dembow-gang en regenwoud (fu_sfeer.py); schoon (geen DPCM), want het zijn zachte partijen
    for nt in (65, 77):
        B['fu_vibes_%d' % nt] = ('staaf', nt, lambda nt=nt: staaf(11, nt, 1.6))
    for nt in (53, 65):
        B['fu_rhodes_%d' % nt] = ('staaf', nt, lambda nt=nt: staaf(4, nt, 1.6, lp=3200))
    B['fu_marimba'] = ('pluck', 69, lambda: fit(render(12, 69, 0.6, 104), int(SR * 0.6)))
    B['fu_kalimba'] = ('pluck', 76, lambda: aanslag(fit(render(108, 76, 0.8, 104), int(SR * 0.8)), 3))
    B['fu_nylonsolo'] = ('pluck', 69, lambda: aanslag(fit(render(24, 69, 1.1, 112), int(SR * 1.1)), 3))   # solo: zingt boven de begeleiding uit
    B['fu_synthpluck'] = ('pluck', 72, lambda: synthpluck(72))
    # slagwerk
    B['fu_kick'] = ('synth_drum', None, kick)
    # dembow v2: 21 kHz (= mixer), dus hoog tot 10 kHz
    B['fu_dembow_kick'] = ('helder', None, dembow_kick)
    B['fu_dembow_pa'] = ('helder', None, lambda: dembow_klap(((38, 1.0, 0), (40, 0.6, 0), (39, 0.4, -200)), 185, 0.15, 0.30, 0.7, 5))
    B['fu_dembow_tak'] = ('helder', None, lambda: dembow_klap(((65, 0.9, -100), (40, 0.8, 0), (39, 0.4, -200)), 215, 0.34, 0.30, 0.7, 7))
    B['fu_dembow_pa2'] = ('helder', None, lambda: dembow_klap(((39, 1.0, -150), (38, 0.5, 100)), 190, 0.12, 0.32, 1.0, 6))    # rechts
    B['fu_dembow_oud'] = ('helder', None, lambda: dembow_klap(((39, 1.0, -300), (40, 0.5, -100)), 190, 0.12, 0.32, 1.0, 10))  # links
    B['fu_dembow_hat'] = ('helder', None, lambda: hoog(42, 0.07))
    B['fu_dembow_hat_open'] = ('helder', None, lambda: hoog(46, 0.22))
    B['fu_dembow_timb_hi'] = ('helder', None, lambda: dembow_pa(((65, 1.0, 0),), 0.3, 0.3, 8))
    B['fu_dembow_timb_lo'] = ('helder', None, lambda: dembow_pa(((66, 1.0, 0),), 0.3, 0.3, 9))
    B['fu_snare_rg'] = ('drum', None, lambda: drum_mix(((40, 1.0, 300), (37, 0.7, 0)), 0.25))
    B['fu_bombo'] = ('drum', None, lambda: drum_mix(((41, 1.0, -450), (35, 0.7, 0)), 0.7))
    B['fu_bombo_aro'] = ('drum', None, lambda: drum_mix(((37, 1.0, -200), (77, 0.5, -300)), 0.18))
    B['fu_cajon_bass'] = ('synth_drum', None, lambda: cajon('bass'))
    B['fu_cajon_slap'] = ('synth_drum', None, lambda: cajon('slap'))
    B['fu_bongo_hi'] = ('drum', None, lambda: drum_mix(((60, 1.0, 0),), 0.25))
    B['fu_bongo_lo'] = ('drum', None, lambda: drum_mix(((61, 1.0, 0),), 0.3))
    B['fu_conga_slap'] = ('drum', None, lambda: drum_mix(((62, 1.0, 0),), 0.2))
    B['fu_conga_open'] = ('drum', None, lambda: drum_mix(((63, 1.0, 0),), 0.35))
    B['fu_tumba'] = ('drum', None, lambda: drum_mix(((64, 1.0, 0),), 0.45))
    B['fu_guiro_long'] = ('drum', None, lambda: drum_mix(((74, 1.0, 0),), 0.4))
    B['fu_guiro_short'] = ('drum', None, lambda: drum_mix(((73, 1.0, 0),), 0.15))
    B['fu_shaker'] = ('drum', None, lambda: drum_mix(((82, 1.0, 0),), 0.15))
    B['fu_claves'] = ('drum', None, lambda: drum_mix(((75, 1.0, 0),), 0.15))
    B['fu_cowbell'] = ('drum', None, lambda: drum_mix(((56, 1.0, 0),), 0.3))
    B['fu_caixa'] = ('drum', None, lambda: drum_mix(((38, 1.0, 150), (40, 0.4, 300)), 0.25))
    B['fu_surdo'] = ('synth_drum', None, surdo)
    B['fu_tamborim'] = ('synth_drum', None, tamborim)
    B['fu_agogo_hi'] = ('drum', None, lambda: drum_mix(((67, 1.0, 0),), 0.35))
    B['fu_agogo_lo'] = ('drum', None, lambda: drum_mix(((68, 1.0, 0),), 0.35))
    B['fu_apito'] = ('drum', None, lambda: drum_mix(((71, 1.0, 0),), 0.2))
    return B


SYNTH_MEL = {'fu_808': bass808, 'fu_supersaw': supersaw, 'fu_reese': reese}
LOOP_LEN = {'wind': 0.3, 'reed': 0.5, 'brass': 0.25, 'staaf': 0.4}


def make(name, kind, note, fn):
    if kind == 'helder':
        a = norm(resample(fn(), SR, HELDER))
        fade = int(HELDER * 0.03)
        a[-fade:] *= np.linspace(1, 0, fade)
        return a, HELDER, 60, None
    if kind in ('drum', 'synth_drum'):
        a = fn()
        if kind == 'drum':
            a = resample(a, SR, DRUM)
        fade = int(DRUM * 0.015)
        a = norm(a)
        a[-fade:] *= np.linspace(1, 0, fade)
        return a, DRUM, 60, None
    a = resample(fn(), SR, MEL)
    a = norm(a)
    if kind in LOOP_LEN:
        a, loop = loop_best(a, MEL, LOOP_LEN[kind])
        return a, MEL, note, loop
    fade = int(MEL * 0.05)
    a[-fade:] *= np.linspace(1, 0, fade)
    return a, MEL, note, None


def pitch_of(a, rate, lo=40, hi=2000):
    """Grondtoon (Hz) via autocorrelatie over het middendeel (4x opgewaardeerd, parabolisch geïnterpoleerd): controle
    van het gelabelde basisnummer. Zoekt pas na de eerste nuldoorgang, en neemt de eerste piek die bijna zo hoog is
    als de hoogste (geen subharmonische door octaafsnaren of zweving)."""
    s = a[int(len(a) * 0.3):int(len(a) * 0.3) + int(rate * 0.2)]
    s = np.interp(np.arange(len(s) * 4) / 4, np.arange(len(s)), s - s.mean())
    r = rate * 4
    c = np.correlate(s, s, 'full')[len(s) - 1:]
    z = int(np.argmax(c < 0))
    mn, mx = max(z, int(r / hi)), int(r / lo)
    seg = c[mn:mx]
    k = mn + int(np.argmax(seg > 0.85 * seg.max()))
    while k + 1 < mx and c[k + 1] > c[k]:
        k += 1
    d = (c[k - 1] - c[k + 1]) / (2 * (c[k - 1] - 2 * c[k] + c[k + 1]))
    return r / (k + d)


def main(only=()):
    os.makedirs(OUT, exist_ok=True)
    inc = open(DATA).read()
    items = [(n, k, nt, f) for n, (k, nt, f) in bank().items()] + [(n, 'synth', None, f) for n, f in SYNTH_MEL.items()]
    for name, kind, note, fn in items:
        if only and name not in only:
            continue
        if kind == 'synth':
            a, rate, key, loop = fn()
        else:
            a, rate, key, loop = make(name, kind, note, fn)
        write_wav(OUT + name + '.wav', a, rate, key, loop)
        label = 'DirectSoundWaveData_' + name
        if label + '::' not in inc:
            inc = inc.rstrip('\n') + '\n\n\t.align 2\n%s::\n\t.incbin "sound/direct_sound_samples/fu/%s.bin"\n' % (label, name)
        msg = ''
        if rate == MEL and kind not in ('pluck',) or name.startswith(('fu_nylon', 'fu_charango_6', 'fu_charango_7')):
            hz = pitch_of(a, rate)
            want = 440 * 2 ** ((key - 69) / 12)
            msg = '  grondtoon %.1f Hz (label %d = %.1f Hz, %+.0f cent)' % (hz, key, want, 1200 * np.log2(hz / want))
        print('%-18s %-10s %6d samples @ %5d Hz%s%s' % (name, kind, len(a), rate, ' loop' if loop else '', msg))
    open(DATA, 'w').write(inc)
    write_voicegroup()


# ---- voicegroup ----------------------------------------------------------------------------------------------------
# Eén voicegroup `fu` voor alle nummers. Programma's (GM-nummering waar het kan):
PROGRAMS = {
    0: '\tvoice_keysplit voicegroup_piano_keysplit, keysplit_piano',
    4: '\tvoice_square_2 60, 0, 0, 0, 2, 4, 1',                     # PSG-lead uit Emerald-gevechten (blokgolf 12,5%)
    6: '\tvoice_square_2 60, 0, 3, 0, 1, 7, 1',                     # PSG-tegenstem uit Emerald-gevechten (75%)
    117: '\tvoice_directsound 60, 0, DirectSoundWaveData_unused_sc55_tom, 255, 210, 77, 204',   # tom (vanilla, melodisch: fills)
    17: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_organ2, 255, 0, 255, 127',   # vanilla orgel (Emerald-gevecht)
    # vanilla-klanken voor Battle! Trainer ronde 5 (geen extra ROM): xylofoon, pizzicato
    13: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_xylophone, 255, 235, 0, 120',
    45: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_pizzicato_strings, 255, 226, 0, 100',
    21: '\tvoice_keysplit voicegroup_fu_accordion_keysplit, keysplit_fu_s66',
    24: '\tvoice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58',
    25: '\tvoice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70',
    26: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_charango_strum, 255, 0, 255, 170',
    # elektrische gitaren (vanilla Emerald-samples, geen extra ROM): 29 overdrive-lead, 30 distortion hoog (C4 op 60),
    # 31 distortion laag (klinkt C3 op toets 60, dus een octaaf lager dan genoteerd); korte release = strak (MUZIEK.md)
    29: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_overdrive_guitar, 255, 0, 255, 200',
    30: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_high, 255, 0, 255, 165',
    31: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 0, 255, 165',
    # 74/76 quena en zampoña met ademruis alleen in de aanzet; 22/23/27 = 24/26/25 (sinds 22 dec comprimeert niets meer)
    22: '\tvoice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58',
    23: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_charango_strum, 255, 0, 255, 170',
    27: '\tvoice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70',
    74: '\tvoice_keysplit voicegroup_fu_schoon_quena_keysplit, keysplit_fu_s75',
    76: '\tvoice_keysplit voicegroup_fu_schoon_zampona_keysplit, keysplit_fu_s73',
    # 22 dec (fu_sfeer.py): vibrafoon, marimba, rhodes, synthbas, kalimba, synthpluck
    11: '\tvoice_keysplit voicegroup_fu_vibes_keysplit, keysplit_fu_s71',
    12: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_marimba, 255, 0, 255, 150',
    5: '\tvoice_keysplit voicegroup_fu_rhodes_keysplit, keysplit_fu_s59',
    28: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_nylonsolo, 255, 0, 255, 200',
    39: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_reese, 255, 0, 255, 120',
    108: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_kalimba, 255, 0, 255, 200',
    87: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_synthpluck, 255, 0, 255, 150',
    33: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 253, 0, 149',
    38: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_808, 255, 0, 255, 200',
    47: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 246, 0, 226',   # vanilla
    48: '\tvoice_keysplit voicegroup_strings_keysplit, keysplit_strings',                   # vanilla
    49: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_string_ensemble_84, 255, 0, 255, 60',   # strijkers kort (snelle figuren, 1 stem)
    56: '\tvoice_keysplit voicegroup_trumpet_keysplit, keysplit_trumpet',
    57: '\tvoice_keysplit voicegroup_fu_trombone_keysplit, keysplit_fu_s61',
    58: '\tvoice_keysplit voicegroup_tuba_keysplit, keysplit_tuba',
    52: '\tvoice_directsound 60, 0, DirectSoundWaveData_classical_choir_voice_ahhs, 255, 0, 255, 165',  # koor (vanilla)
    60: '\tvoice_keysplit voicegroup_french_horn_keysplit, keysplit_french_horn',           # vanilla
    73: '\tvoice_keysplit voicegroup_fu_quena_keysplit, keysplit_fu_s75',
    75: '\tvoice_keysplit voicegroup_fu_zampona_keysplit, keysplit_fu_s73',
    78: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_cuica, 255, 0, 255, 150',
    80: '\tvoice_square_1 60, 0, 0, 2, 0, 0, 15, 0',                 # PSG-lead (blokgolf 50%)
    81: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_supersaw, 255, 0, 255, 165',
    82: '\tvoice_square_2 60, 0, 2, 0, 1, 7, 1',                     # PSG-blokgolf 25%, kort
    83: '\tvoice_square_2 60, 0, 1, 0, 2, 9, 3',                     # PSG-blokgolf 12,5%, aanhoudend (zachte lead)
    # Realm Trio v5: de gesampelde hoofdmelodie (trio_mix.py), 3 stukken van 4 maten, links (100-102) en rechts (103-105)
    **{100 + k: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_l%d, 255, 0, 255, 0' % k for k in range(3)},
    **{103 + k: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_r%d, 255, 0, 255, 0' % k for k in range(3)},
    121: '\tvoice_noise_alt 60, 0, 0, 0, 2, 6, 0',                    # ruis, wit: güiro/hihat
    122: '\tvoice_noise_alt 60, 0, 0, 0, 1, 0, 0',                    # ruis, kort: maracas/shaker
    123: '\tvoice_noise_alt 60, 0, 0, 5, 0, 12, 5',                   # ruis, zwellend: wind/riser
    127: '\tvoice_keysplit_all voicegroup_fu_drumset',
}
FILLER = '\tvoice_square_2 60, 0, 2, 0, 1, 7, 1'
KEYSPLITS = {   # naam: (tabel, [(sample, release)])
    'accordion': ('fu_s66', [('fu_accordion_60', 180), ('fu_accordion_72', 180)]),
    'nylon': ('fu_s58', [('fu_nylon_52', 200), ('fu_nylon_64', 200)]),
    'charango': ('fu_s70', [('fu_charango_64', 175), ('fu_charango_76', 175)]),
    'trombone': ('fu_s61', [('fu_trombone_55', 150), ('fu_trombone_67', 150)]),
    'quena': ('fu_s75', [('fu_quena_69', 190), ('fu_quena_81', 190)]),
    'zampona': ('fu_s73', [('fu_zampona_67', 185), ('fu_zampona_79', 185)]),
    'vibes': ('fu_s71', [('fu_vibes_65', 190, 252), ('fu_vibes_77', 190, 251)]),       # derde veld = decay (naar 0)
    'rhodes': ('fu_s59', [('fu_rhodes_53', 190, 254), ('fu_rhodes_65', 190, 254)]),
    'schoon_quena': ('fu_s75', [('fu_schoon_quena_69', 190), ('fu_schoon_quena_81', 190)]),
    'schoon_zampona': ('fu_s73', [('fu_schoon_zampona_67', 185), ('fu_schoon_zampona_79', 185)]),
}
# drumkit vanaf noot 36: (sample, toets, pan, release); 'stock:' = vanilla-sample (speelt zoals in vanilla, no_resample)
DRUMKIT = [
    ('fu_kick', 60, 64, 0), ('fu_snare_rg', 60, 64, 60), ('stock:sc88pro_tr909_hand_clap', 60, 64, 60),      # 36-38
    ('fu_bombo', 60, 64, 120), ('fu_bombo_aro', 60, 64, 40),                                               # 39-40
    ('fu_cajon_bass', 60, 64, 60), ('fu_cajon_slap', 60, 64, 60),                                          # 41-42
    ('fu_bongo_hi', 60, 88, 80), ('fu_bongo_lo', 60, 84, 80),                                              # 43-44
    ('fu_conga_slap', 60, 50, 60), ('fu_conga_open', 60, 50, 60), ('fu_tumba', 60, 44, 60),                # 45-47
    ('fu_guiro_long', 60, 76, 160), ('fu_guiro_short', 60, 76, 60), ('fu_shaker', 60, 80, 40),            # 48-50
    ('fu_claves', 60, 58, 100), ('fu_cowbell', 60, 72, 120),                                               # 51-52
    ('stock:trinity_cymbal_crash', 60, 64, 165), ('fu_caixa', 60, 70, 60),                                 # 53-54
    ('stock:unknown_close_hihat', 60, 76, 40), ('stock:unknown_open_hihat', 60, 76, 120),                  # 55-56
    ('fu_surdo', 60, 60, 140), ('fu_surdo', 64, 68, 140),                                                  # 57-58
    ('fu_tamborim', 60, 86, 40), ('fu_agogo_hi', 60, 44, 100), ('fu_agogo_lo', 60, 44, 100),               # 59-61
    ('fu_apito', 60, 64, 60),                                                                              # 62
    ('stock:sc88pro_taiko', 60, 64, 0), ('stock:sd90_solo_snare', 64, 64, 120),
    ('fu_schoon_bombo', 60, 64, 120), ('fu_schoon_bombo_aro', 60, 64, 40),                                 # 65-66 schone set
    ('fu_dembow_kick', 60, 64, 0), ('fu_dembow_pa', 60, 64, 0), ('fu_dembow_tak', 60, 64, 0),               # 67-69 dembow
    ('fu_dembow_pa2', 60, 104, 0), ('fu_dembow_hat', 60, 78, 0), ('fu_dembow_hat_open', 60, 78, 0),         # 70-72
    ('fu_dembow_timb_hi', 60, 40, 0), ('fu_dembow_timb_lo', 60, 48, 0), ('fu_dembow_oud', 60, 24, 0),                                   # 73-74
                               # 63-64 rock
]
DRUM_NAMES = ('36 dembow-kick, 37 dembow-snare, 38 clap, 39 bombo, 40 bombo-aro (rand), 41 cajón-bas, 42 cajón-slap,\n'
              '@ 43/44 bongó hoog/laag, 45 conga slap, 46 conga open, 47 tumba, 48/49 güiro lang/kort, 50 shaker,\n'
              '@ 51 claves, 52 cowbell, 53 crash, 54 caixa (snare), 55/56 hihat dicht/open, 57/58 surdo laag/hoog,\n'
              '@ 59 tamborim, 60/61 agogô hoog/laag, 62 apito, 63 rock-kick (Emerald), 64 rock-snare (Emerald), 65/66 schone bombo/aro,\n'
              '@ 67 dembow-tum, 68 dembow-pa (snare), 69 dembow-tak (timbale),\n'
              '@ 70 klaplaag rechts, 71/72 heldere hihat dicht/open, 73/74 timbales hoog/laag, 75 klaplaag links')


# gitaar als gitaar (22 dec): 32 gedempte aanslag (palm-mute), 34/36 open powerchord dat uitsterft, 35 sologitaar die uitsterft
PROGRAMS.update({
    32: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 224, 0, 90',
    34: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 253, 110, 165',
    35: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_overdrive_guitar, 255, 254, 130, 200',
    36: '\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_high, 255, 253, 110, 165',
    46: '\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 240, 0, 150',   # droge pauk voor doorlopende ritmes (47 klinkt lang na en kost 2-3 stemmen)
})

# Bleb Florp (25 dec, klanken uit dada_samples.py): 88-91 gitaar, vier harde aanslagen; 94-97 vier zachte (het nummer wisselt per noot van
# programma, zodat geen twee aanslagen na elkaar gelijk zijn); 92 bas met plectrum, 93 kreet "bleh"
PROGRAMS.update({
    92: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_dada_bas_38, 255, 0, 255, 25',
    93: '\tvoice_directsound 60, 0, DirectSoundWaveData_fu_dada_bleh, 255, 0, 255, 120',
})
DADA_ZONES = ((59, 60), (61, 62), (64, 65), (67, 69), (71, 72), (74, 75), (77, 127))      # (grondtoets, t/m toets)
TABELLEN = {'fu_dada7': [t for _, t in DADA_ZONES]}                   # keysplittabellen met meer dan twee delen
for _k in range(4):
    for _p, _s in ((88, 'h'), (94, 'z')):
        PROGRAMS[_p + _k] = '\tvoice_keysplit voicegroup_fu_dada_%s%d_keysplit, keysplit_fu_dada7' % (_s, _k)
        KEYSPLITS['dada_%s%d' % (_s, _k)] = ('fu_dada7', [('fu_dada_fender_%d_%s%d' % (
            z, _s if z == 59 else 'h', _k if z < 64 else _k % 2), 50) for z, _ in DADA_ZONES])
TABELLEN['fu_dada6'] = [68, 72, 75, 78, 81, 127]                     # 98-99: geplukte Fender voor de hoge lijn (dada_samples.pluk)
for _k in range(2):
    PROGRAMS[98 + _k] = '\tvoice_keysplit voicegroup_fu_dada_p%d_keysplit, keysplit_fu_dada6' % _k
    KEYSPLITS['dada_p%d' % _k] = ('fu_dada6', [('fu_dada_pluk_%d_%d' % (_n, _k), 60) for _n in (67, 71, 74, 77, 80, 82)])
DRUMKIT += [('fu_dada_kick', 60, 64, 0), ('fu_dada_snare', 60, 64, 0), ('fu_dada_tom', 64, 80, 0), ('fu_dada_tom', 57, 48, 0),   # 76-79
            ('fu_dada_crash', 60, 40, 200), ('fu_dada_ruis', 60, 92, 200)]                                                              # 80-81
DRUM_NAMES += '\n@ 76 droge kick, 77 droge snare, 78/79 droge tom hoog/laag, 80 lange crash, 81 crash-ride (ruis)'


def write_voicegroup():
    lines = ['@ Fully Ungrounded: de gedeelde instrumentenset (gegenereerd door tools/grounded/fu_samples.py).',
             '@ 4/6 PSG (Emerald-gevecht), 17 orgel, 47 pauken, 117 tom, 48 strijkers, 52 koor, 60 hoorn (vanilla), 21 accordeon, 24 nylongitaar, 25 charango, 26 charango-rasgueo (kwintakkoord), 29-31 elektrische gitaar, 33 bas, 38 808,',
             '@ 56 trompet, 57 trombone, 58 tuba, 73 quena, 75 zampona, 78 cuica, 80/82/83 PSG-blokgolven, 81 supersaw,',
             '@ 5 rhodes, 11 vibrafoon, 12 marimba, 28 nylongitaar solo, 39 synthbas, 87 synthpluck, 108 kalimba, 121/122 PSG-ruis, 127 drumkit (drumsets/fu.inc).',
             'voice_group fu']
    for k in range(128):
        lines.append('%s  @ %d' % (PROGRAMS.get(k, FILLER), k))
    open('sound/voicegroups/fu.inc', 'w').write('\n'.join(lines) + '\n')
    ks = ['@ Fully Ungrounded: keysplits van de gedeelde instrumentenset (fu_samples.py); tabellen keysplit_fu_sNN',
          '@ in sound/keysplit_tables.inc (t/m noot NN = de lage sample, daarboven de hoge).']
    for name, (table, smp) in KEYSPLITS.items():
        ks.append('voice_group fu_%s_keysplit' % name)
        ks += ['\tvoice_directsound 60, 0, DirectSoundWaveData_%s, 255, %s, %d'
               % (x[0], '%d, 0' % x[2] if len(x) > 2 else '0, 255', x[1]) for x in smp]
        ks.append('')
    open('sound/voicegroups/keysplits/fu.inc', 'w').write('\n'.join(ks) + '\n')
    kit = ['@ Fully Ungrounded: drumkit van de gedeelde instrumentenset (fu_samples.py):',
           '@ ' + DRUM_NAMES, 'voice_group fu_drumset, 36']
    for smp, key, pan, rel in DRUMKIT:
        if smp.startswith('stock:'):
            kit.append('\tvoice_directsound_no_resample %d, %d, DirectSoundWaveData_%s, 255, 0, 255, %d'
                       % (key, pan, smp[6:], rel))
        else:
            kit.append('\tvoice_directsound %d, %d, DirectSoundWaveData_%s, 255, 0, 255, %d' % (key, pan, smp, rel))
    open('sound/voicegroups/drumsets/fu.inc', 'w').write('\n'.join(kit) + '\n\n')
    tables = open('sound/keysplit_tables.inc').read()
    for table, _ in KEYSPLITS.values():
        if 'keysplit %s,' % table not in tables:
            grens = TABELLEN.get(table) or [int(table[-2:]), 127]
            tables = tables.rstrip('\n') + '\n\nkeysplit %s, 0\n' % table + ''.join('\tsplit %d, %d\n' % g for g in enumerate(grens))
    open('sound/keysplit_tables.inc', 'w').write(tables)
    # Geen DPCM: compressie gaf ruis bij gitaar en fluit en scheelde maar 71 KB (Jordi, 22 dec).
    vgi = open('sound/voice_groups.inc').read()
    for after, inc in (('drumsets/keccles.inc"\n', 'drumsets/fu.inc'), ('keysplits/keccles_guitar.inc"\n', 'keysplits/fu.inc')):
        if inc not in vgi:
            vgi = vgi.replace(after, after + '.include "sound/voicegroups/%s"\n' % inc)
    if 'voicegroups/fu.inc' not in vgi:
        vgi = vgi.rstrip('\n') + '\n.include "sound/voicegroups/fu.inc"\n'
    open('sound/voice_groups.inc', 'w').write(vgi)


if __name__ == '__main__':
    main(sys.argv[1:])
