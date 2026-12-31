#!/usr/bin/env python3
"""Battle! Gym Leader: welke sologitaar? (Jordi, 31 dec: "vooral gitaar geluiden uitproberen wordt eerst"). Steeds dezelfde eigen testzin,
gitaar alleen, buiten de ROM maar met samples van GBA-kwaliteit (8 bits, 21024 Hz, een stem). Lijst en oordelen: docs/concept/muziek/gymleader/README.md.
Vereist: FreePats electric-guitar-FSBS-clean en -dist1 (CC0, GitHub freepats) in $FREEPATS. Gebruik: python3.11 tools/grounded/gym_gitaar_proef.py [nr ...]"""
import glob, os, subprocess, sys
import numpy as np
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds

SR, RATE, BPM = 44100, 21024, 196
UIT, FP = 'docs/concept/muziek/gymleader/gitaar/', os.environ.get('FREEPATS', '/home/user/freepats')
T = 60 / BPM
ZONES = {40: 'E2_s1', 45: 'A2_s2', 48: 'C3_s2', 52: 'E3_s3', 55: 'G3_s4', 59: 'B3_s5', 61: 'C#4_s5', 64: 'E4_s6', 67: 'G4_s6', 71: 'B4_s6', 72: 'C5_s6', 74: 'D5_s6', 77: 'F5_s6', 80: 'G#5_s6', 82: 'A#5_s6', 85: 'C#6_s6'}


def laad(set_, zone, keer):
    f = sorted(glob.glob(f'{FP}/electric-guitar-fsbs-{set_}/samples/bridge/' + ZONES[zone] + '_0*.flac'))
    f = f[keer % len(f)]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    i = np.argmax(np.abs(x) > .06 * np.abs(x).max())
    x = ds.filt(x[max(0, i - 80):][:int(2.6 * SR)], 'highpass', 60, 1)
    return x / np.abs(x).max()


def stemming(x, note):
    """Werkelijke toonhoogte in halve tonen naast `note` (autocorrelatie), zodat elke opname zuiver speelt."""
    s = x[int(.25 * SR):int(.6 * SR)]; f = 440 * 2 ** ((note - 69) / 12)
    n = 1 << 16; c = np.fft.irfft(np.abs(np.fft.rfft(s * np.hanning(len(s)), n)) ** 2)
    k = 8; a, b = int(k * SR / f / 1.03), int(k * SR / f * 1.03) + 1       # acht perioden: nauwkeurig genoeg
    p = a + int(np.argmax(c[a:b])); return 12 * np.log2(k * SR / p / f)


def buis(x, gain, laag, top, mid):
    """Buizenversterker met kast: vier keer zo fijn gerekend, anders komen er valse bijtonen in."""
    y = resample_poly(ds.filt(x, 'highpass', laag, 1), 4, 1)
    y = np.tanh(gain * y + .2) - np.tanh(.2)
    y = resample_poly(y, 1, 4)
    return ds.piek(ds.filt(ds.filt(y, 'highpass', 90), 'lowpass', top, 3), mid, 4, .8)


KLANK = {
    'opname': lambda x: ds.filt(x, 'lowpass', 6500, 2),
    'helder': lambda x: ds.piek(ds.piek(ds.filt(x, 'highpass', 110, 1), 320, -4, .8), 5200, 8, .7),       # opname met meer glans, geen hoog weggehaald
    'crunch': lambda x: buis(x, 4, 160, 5000, 2000),
    'zingend': lambda x: buis(buis(x, 7, 220, 6000, 900), 3, 120, 4600, 1500),
    'rond': lambda x: buis(ds.filt(x, 'lowpass', 1300, 2), 9, 120, 2600, 700),
}
_c = {}


def sample(klank, zone, keer):
    key = klank, zone, keer
    if key not in _c:
        x = laad('dist1' if klank in ('opname', 'helder') else 'clean', zone, keer)
        st = stemming(x, zone)
        y = KLANK[klank](x); y = resample_poly(y, 292, 613)[:int(2.4 * RATE)]        # 44100 -> 21006 Hz
        y *= np.linspace(1, 0, len(y)) ** .15
        y = np.round(y / np.abs(y).max() * 127) / 127
        _c[key] = y / np.sqrt((y[:int(.3 * RATE)] ** 2).mean()), SR * 292 / 613, zone + st
    return _c[key]


# testzin (alleen om klanken te vergelijken): (begin in tellen, lengte in tellen, noot, p = aanslag / h = gegrepen zonder aanslag)
def zin():
    o = []; t = 0
    def r(*n):
        nonlocal t
        for d, p, *k in n:
            if p: o.append((t, d, p, k[0] if k else 'p'))
            t += d
    r((2.5, 76), (.5, 74), (.5, 72), (.5, 69))
    r((1.5, 74), (.5, 72, 'h'), (1, 69), (.5, 67), (.5, 69))
    r((1, 57), (.5, 60), (.5, 62), (.5, 63, 'h'), (.5, 64), (.5, 67), (.5, 69))
    r((2.5, 69), (.5, 0), (.5, 64), (.5, 67))
    d = 1 / 3
    for g in ((69, 71, 72), (71, 72, 74), (72, 74, 76), (74, 76, 77), (76, 77, 80), (81, 80, 76), (77, 76, 74), (72, 71, 68)):
        r((d, g[0]), (d, g[1], 'h'), (d, g[2]))
    r((4.5, 81), (.5, 79), (.5, 76), (.5, 72), (3, 69))
    return o, t


def speel(klank, buig=False):
    ev, tot = zin(); n = int((tot * T + 1) * SR); uit = np.zeros(n); k = 0
    i = 0
    while i < len(ev):
        t0, d, p, _ = ev[i]; lijn = [(t0, p)]; eind = t0 + d; i += 1
        while i < len(ev) and ev[i][3] == 'h':
            lijn.append((ev[i][0], ev[i][2])); eind = ev[i][0] + ev[i][1]; i += 1
        if klank == 'rom': a, rate, wortel = ROM
        else:
            z = min(ZONES, key=lambda q: abs(q - p)); a, rate, wortel = sample(klank, z, k)
        k += 1
        m = int((eind - t0) * T * SR) + int(.03 * SR); s = np.arange(m) / SR; toon = np.full(m, float(p))
        for tt, q in lijn[1:]: toon[int((tt - t0) * T * SR):] = q
        lang = (eind - t0) * T
        if lang > .6: toon += .22 * np.sin(2 * np.pi * 5.6 * s) * np.clip((s - .3) / .3, 0, 1)        # vibrato pas als de toon staat
        if buig and d >= 1.5 and len(lijn) == 1: toon -= 2 * (1 - np.clip((s - .05) / .13, 0, 1)) ** 1.5   # snaar opdrukken, een hele toon
        pos = np.cumsum(2 ** ((toon - wortel) / 12) * rate / SR)
        if klank == 'rom' and LUS: b, e = LUS; pos = np.where(pos < e, pos, b + (pos - b) % (e - b))
        y = np.interp(pos, np.arange(len(a)), a, right=0)
        los = int(.03 * SR); y[-los:] *= np.linspace(1, 0, los); y[:40] *= np.linspace(0, 1, 40)
        s0 = int(t0 * T * SR); uit[s0:s0 + m] += y[:n - s0]
    return uit


def echo(x):
    d = int(T * .75 * SR); y = x.copy(); y[d:] += .3 * ds.filt(x, 'lowpass', 2500, 1)[:-d]; return y


def lees_rom(naam):
    import struct
    b = open('sound/direct_sound_samples/' + naam + '.wav', 'rb').read(); i = 12; lus = None; u = 60
    while i + 8 <= len(b):
        k, l = b[i:i + 4], struct.unpack('<I', b[i + 4:i + 8])[0]; d = b[i + 8:i + 8 + l]
        if k == b'fmt ': sr = struct.unpack('<HHI', d[:8])[2]
        if k == b'smpl':
            q = struct.unpack('<%dI' % (l // 4), d[:l // 4 * 4]); u = q[3] + q[4] / 2 ** 32
            if q[7]: lus = q[11], q[12] + 1
        if k == b'data': x = (np.frombuffer(d, np.uint8).astype(float) - 128) / 128
        i += 8 + l + l % 2
    return (x / np.sqrt((x ** 2).mean()), sr, u), lus


ROM, LUS = lees_rom('sd90_classical_overdrive_guitar')
CLIPS = {1: ('uit_de_game', lambda: speel('rom')), 2: ('echte_vervorming', lambda: speel('opname')), 3: ('crunch', lambda: speel('crunch')),
         4: ('zingend', lambda: speel('zingend')), 5: ('rond_donker', lambda: speel('rond')), 6: ('zingend_met_echo', lambda: echo(speel('zingend'))),
         7: ('zingend_opgedrukt', lambda: speel('zingend', True))}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for nr in [int(a) for a in sys.argv[1:]] or CLIPS:
        naam, f = CLIPS[nr]; x = f(); x *= .13 / np.sqrt((x ** 2).mean()); piek = np.abs(x).max(); x = np.clip(x, -.99, .99)
        p = f'{UIT}{nr}_{naam}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', p], input=x.astype(np.float32).tobytes(), check=True)
        S = np.abs(np.fft.rfft(x)) ** 2; h = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{p}  {len(x)/SR:.1f} s  piek {piek:.2f}  zwaartepunt {(S*h).sum()/S.sum():.0f} Hz  >3k {S[h>3000].sum()/S.sum():.1%}')
    for (k, z, _), (a, r, w) in sorted(_c.items()):
        if abs(w - z) > .08: print('stemming', k, z, f'{(w-z)*100:.0f} cent')
