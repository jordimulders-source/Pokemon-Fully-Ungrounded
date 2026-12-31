#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Realm Trio, gesampelde hoofdmelodie (proef v5, 18 dec).

Jordi over v4: "Het blijft wel nog steeds 1 toon die de hoofdmoot voert [...] het is geen rock, het is geen metal, het is
gewoon 1 toon met wat instrumentatie erachter, dus nog keihard chiptune. Kijk het kan ook zo zijn dat we de conclusie
moeten trekken dat het vetter wordt als we gaan samplen, zoals we eerder deden met area zero [...] Het tempo was niet per
se het issue, vind ik nu iets aan de lage kant."

Dit script speelt het deel na de intro (12 maten, 172 bpm) buiten de GBA als band in (FluidR3 + pedalboard:
versterker/cab/compressie/galm) en knipt de mix in stukken van 4 maten, links en rechts apart (stereo), 11025 Hz.
De intro (maat 0-7) blijft noten op de GBA (fu_themes.py trio). Uitvoer: sound/direct_sound_samples/fu/fu_trio_mix_*.wav
+ labels in direct_sound_data.inc; de programma's 100-105 in de voicegroup `fu` staan in fu_samples.py.
Gebruik: python3 tools/grounded/trio_mix.py [--preview uit.wav]"""
import os, sys, subprocess, tempfile, wave
import numpy as np
import mido
from pedalboard import (Pedalboard, Distortion, HighpassFilter, LowpassFilter, Compressor, Reverb, Delay, Gain,
                        PeakFilter, NoiseGate)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sample_utils import resample, write_wav

SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
SR = 44100
OUT_RATE = 21024   # mixersnelheid, geen DPCM (v5b: 11 kHz + DPCM klonk te dof)
BPM = 172
BARS = 12
CHUNK = 4                                   # maten per sample
TPB = 480
S = TPB // 4
BAR = TPB * 4
OUT = 'sound/direct_sound_samples/fu/'
DATA = 'sound/direct_sound_data.inc'
RNG = np.random.default_rng(20261218)

NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(nm):
    n = NOTE[nm[0]]
    rest = nm[1:]
    while rest and rest[0] in '#b':
        n += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + n


CHORD = {'Em': 4, 'G': 7, 'D': 2, 'C': 0, 'Am': 9}
# melodie (traag, lange tonen) en akkoorden: gelijk aan schets 4 (fu_themes.py trio), 8 maten + de eerste 4 nog eens
MEL = ['E5:8 G5:4 A5:4', 'B5:12 A5:2 G5:2', 'A5:8 G5:4 D5:4', 'E5:16',
       'G5:8 B5:4 D6:4', 'E6:12 D6:2 B5:2', 'C6:8 B5:4 A5:4', 'B5:6 G5:2 E5:8']
MEL_CH = ['Em', 'G', 'D', 'Em', 'G', 'C', ('Am', 'D'), 'Em']
ORDER = list(range(8)) + list(range(4))
THIRD_BELOW = {'E': 'C', 'F#': 'D', 'G': 'E', 'A': 'F#', 'B': 'G', 'C': 'A', 'D': 'B'}


def parse(text, bar):
    pos, out = 0, []
    for tok in text.split():
        nm, d = tok.split(':')
        d = int(d)
        if nm != 'r':
            out.append((bar * BAR + pos * S, d * S, p(nm)))
        pos += d
    return out


def third_below(n):
    names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    pc = names[n % 12]
    lo = THIRD_BELOW[pc]
    d = (NOTE[pc[0]] + (1 if '#' in pc else 0) - NOTE[lo[0]] - (1 if '#' in lo else 0)) % 12
    return n - d


def chords(spec):
    return [(spec, 0, 16)] if isinstance(spec, str) else [(spec[0], 0, 8), (spec[1], 8, 8)]


# ---- partijen (ticks) ------------------------------------------------------------------------------------------------
def parts():
    P = {k: [] for k in ('rhythm', 'lead', 'lead2', 'flute', 'zamp', 'bass', 'drums', 'taiko')}
    for b, i in enumerate(ORDER):
        for s, d, n in parse(MEL[i], b):
            P['lead'].append((s, d, n - 12, 112))
            P['lead2'].append((s, d, third_below(n) - 12, 100))
            P['flute'].append((s, d, n, 96))
        for ch, s0, ln in chords(MEL_CH[i]):
            root = 40 + (CHORD[ch] - 40) % 12                       # E2..D#3
            if root > 47:
                root -= 12
            for beat in range(s0, s0 + ln, 4):                       # riff: open op de tel, 2 palm-mutes (huayno/galop)
                t = b * BAR + beat * S
                for x, l, v, pm in ((0, 2, 118, False), (2, 1, 92, True), (3, 1, 98, True)):
                    for iv in ((0, 7, 12) if not pm else (0, 7)):
                        P['rhythm'].append((t + x * S, int(l * S * (0.55 if pm else 0.95)), root + iv, v))
                for k in range(2):
                    P['bass'].append((t + k * 2 * S, int(1.8 * S), root - 12 + (12 if k and beat % 8 == 4 else 0), 110))
            # zampoña-ostinato (arpeggio op het akkoord), zacht onder alles
            tones = sorted(72 + (t_ - 72) % 12 for t_ in ({'Em': (4, 7, 11), 'G': (7, 11, 2), 'D': (2, 6, 9),
                                                           'C': (0, 4, 7), 'Am': (9, 0, 4)}[ch]))
            tones.append(tones[0] + 12)
            for k in range(ln):
                P['zamp'].append((b * BAR + (s0 + k) * S, int(0.8 * S), tones[[0, 1, 2, 3, 2, 1, 2, 1][k % 8]], 70))
        # drums: dubbele kick in galop, snare 2 en 4, ride in 8en, crash om de 4 maten, taiko (bombo) op 1 en 3
        t0 = b * BAR
        for x in range(16):
            if x % 4 != 1:
                P['drums'].append((t0 + x * S, S, 36, 104 + (12 if x % 4 == 0 else 0)))
            if x % 2 == 0:
                P['drums'].append((t0 + x * S, S, 51, 78 + (14 if x % 4 == 0 else 0)))
        for x in (4, 12):
            P['drums'].append((t0 + x * S, S, 38, 122))
        if b % 4 == 0:
            P['drums'].append((t0, 4 * S, 49, 118))
            P['drums'].append((t0, 4 * S, 57, 96))
        if b in (3, 7):                                              # tom-fill naar de volgende frase
            for k, n in enumerate((50, 50, 48, 48, 45, 45, 41, 41)):
                P['drums'].append((t0 + (8 + k) * S, S, n, 100 + k * 3))
        P['taiko'] += [(t0, 2 * S, 40, 120), (t0 + 8 * S, 2 * S, 40, 112)]
    return P


# ---- renderen -------------------------------------------------------------------------------------------------------
def render(notes, prog, drum=False, jitter=0.0, length=None):
    m = mido.MidiFile(ticks_per_beat=TPB)
    t = mido.MidiTrack()
    m.tracks.append(t)
    t.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM), time=0))
    ch = 9 if drum else 0
    if not drum:
        t.append(mido.Message('program_change', program=prog, channel=0, time=0))
    ev = []
    for s, d, n, v in notes:
        js = int(RNG.normal(0, jitter)) if jitter else 0
        s = max(0, s + js)
        vv = int(max(1, min(127, v + (RNG.integers(-6, 7) if jitter else 0))))
        ev.append((s, 1, n, vv))
        ev.append((s + max(1, d), 0, n, 0))
    ev.sort(key=lambda e: (e[0], e[1]))
    last = 0
    for tick, on, n, v in ev:
        t.append(mido.Message('note_on' if on else 'note_off', note=n, velocity=v, channel=ch, time=tick - last))
        last = tick
    with tempfile.TemporaryDirectory() as d:
        mid, wav = os.path.join(d, 'n.mid'), os.path.join(d, 'n.wav')
        m.save(mid)
        subprocess.run(['fluidsynth', '-ni', '-g', '0.6', '-R', '0', '-C', '0', '-r', str(SR), '-F', wav, SF2, mid],
                       check=True, capture_output=True)
        w = wave.open(wav)
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32).mean(1) / 32768
    n = length or len(a)
    out = np.zeros(n, np.float32)
    out[:min(n, len(a))] = a[:n]
    return out


def fx(a, board):
    return board(a[None, :], SR)[0]


def mix():
    P = parts()
    length = int(round(BARS * 4 * 60 / BPM * SR))
    tail = int(SR * 1.5)
    L = length + tail
    amp = Pedalboard([HighpassFilter(100), Distortion(drive_db=18), PeakFilter(700, -4, 1.0), PeakFilter(2500, 3, 1.2),
                      LowpassFilter(5500), Compressor(threshold_db=-18, ratio=4)])
    lead_amp = Pedalboard([HighpassFilter(150), Distortion(drive_db=14), LowpassFilter(5000),
                           Delay(delay_seconds=60 / BPM * 0.75, feedback=0.25, mix=0.18), Reverb(room_size=0.35, wet_level=0.18)])
    gtrL = fx(render(P['rhythm'], 29, jitter=8, length=L), amp)          # dubbel ingespeeld: twee takes, links/rechts
    gtrR = fx(render(P['rhythm'], 29, jitter=8, length=L), amp)
    lead = fx(render(P['lead'], 30, length=L), lead_amp)
    lead2 = fx(render(P['lead2'], 30, length=L), lead_amp)
    flute = fx(render(P['flute'], 75, length=L), Pedalboard([Reverb(room_size=0.5, wet_level=0.25)]))
    zamp = fx(render(P['zamp'], 75, length=L), Pedalboard([Reverb(room_size=0.4, wet_level=0.2)]))
    bass = fx(render(P['bass'], 34, length=L), Pedalboard([Distortion(drive_db=4), LowpassFilter(2500),
                                                             Compressor(threshold_db=-20, ratio=4)]))
    drums = fx(render(P['drums'], 0, drum=True, length=L), Pedalboard([Compressor(threshold_db=-16, ratio=3),
                                                                        Reverb(room_size=0.25, wet_level=0.12)]))
    taiko = fx(render(P['taiko'], 116, length=L), Pedalboard([LowpassFilter(1500)]))

    def nrm(x, db):
        return x / max(1e-9, np.sqrt(np.mean(x ** 2))) * 10 ** (db / 20)
    gL, gR = nrm(gtrL, -16), nrm(gtrR, -16)
    ld, ld2 = nrm(lead, -17), nrm(lead2, -21)
    fl, zp = nrm(flute, -20), nrm(zamp, -27)
    bs, dr, tk = nrm(bass, -17), nrm(drums, -15), nrm(taiko, -22)
    left = gL + 0.25 * gR + 0.75 * ld + 0.45 * ld2 + 0.6 * fl + 0.75 * zp + bs + dr + tk
    right = gR + 0.25 * gL + 0.45 * ld + 0.75 * ld2 + 0.6 * fl + 0.45 * zp + bs + dr + tk
    # de staart (galm) van de laatste maat over het begin vouwen, zodat de loop naadloos is
    for ch in (left, right):
        ch[:tail] += ch[length:length + tail]
    left, right = left[:length], right[:length]
    bus = Pedalboard([Compressor(threshold_db=-12, ratio=3, attack_ms=10, release_ms=120)])
    st = bus(np.stack([left, right]), SR)
    st = st / np.abs(st).max() * 0.97
    return st


def main():
    st = mix()
    if '--preview' in sys.argv:
        path = sys.argv[sys.argv.index('--preview') + 1]
        w = wave.open(path, 'w')
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st.T * 32767).astype(np.int16).tobytes())
        w.close()
    inc = open(DATA).read()
    per = BARS // CHUNK
    for side, x in (('l', st[0]), ('r', st[1])):
        y = resample(x.astype(np.float64), SR, OUT_RATE)
        n = len(y)
        for k in range(per):
            a, b = round(k * n / per), round((k + 1) * n / per)
            name = 'fu_trio_mix_%s%d' % (side, k)
            write_wav(OUT + name + '.wav', y[a:b], OUT_RATE, 60, None)
            label = 'DirectSoundWaveData_' + name
            if label + '::' not in inc:
                inc = inc.rstrip('\n') + '\n\n\tsample_sectie %s\n\t.align 2\n%s::\n\t.incbin "sound/direct_sound_samples/fu/%s.bin"\n' % (label, label, name)
            print(name, b - a, 'samples')
    open(DATA, 'w').write(inc)


if __name__ == '__main__':
    main()
