#!/usr/bin/env python3
"""Fully Ungrounded: speelt een pianoclip van Battle! Wild na met de staande piano van het afrobeat battle theme (VSCO-2-CE, CC0), buiten de ROM.
8 bits op 21024 Hz, een opname per vier halve tonen, zoals `piano()` in fu_afrobeat_proef.py. Geen stemmenlimiet: dit toont de klank, niet de belasting.
Gebruik: python3.11 tools/grounded/fu_wild_piano.py <map vsco-2-ce> <in.mid> <uit.mp3> [helder in dB, bv. 9]"""
import sys, glob, subprocess
import numpy as np, mido
SR, REL = 21024, .07


def opnames(map_, helder=0):
    uit = []
    for f in sorted(glob.glob(map_ + '/Keys/Upright Piano/Player_dyn3_rr1_*.wav')):
        n = 21 + 4 * (int(f[-7:-4]) // 2)
        if not 45 <= n <= 94: continue
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
        k = max(0, int(np.argmax(abs(a) > .08 * abs(a).max())) - 20); a = a[k:k + int(2.2 * SR)]; a[:20] *= np.linspace(0, 1, 20)
        w = a[2000:12000]; P = abs(np.fft.rfft(w * np.hanning(len(w)), 1 << 18)); fr = SR / (1 << 18)
        af = max(range(-600, 601, 2), key=lambda c: sum(np.log(P[int(440 * 2 ** ((n + c / 100 - 69) / 12) * h / fr)] + 1e-3) for h in (1, 2, 3))) / 100
        if helder:                                                  # Jordi, 31 dec: "de piano klinkt dof": hoog erbij boven +-1,5 kHz, laag gebrom eraf; zit in het sample, kan zo de ROM in
            X = np.fft.rfft(a); q = np.fft.rfftfreq(len(a), 1 / SR); X *= 10 ** (helder / 20 / (1 + (1500 / np.maximum(q, 1)) ** 2)) / (1 + (110 / np.maximum(q, 1)) ** 4) ** .5; a = np.fft.irfft(X, len(a))
        a = np.tanh(1.3 * a / abs(a).max()); a /= abs(a).max(); uit.append((np.round(a * 127) / 127, n + af)); print(n, 'toon', round(n + af, 2))
    assert uit, 'geen opnames in ' + map_
    return uit


def main(map_, mid, uit, helder=0):
    O = opnames(map_, float(helder)); m = mido.MidiFile(mid); T = m.ticks_per_beat
    tempo = [e.tempo for t in m.tracks for e in t if e.type == 'set_tempo'][0]; s = tempo / 1e6 / T; N = []
    for t in m.tracks:
        x, vol, pan, on = 0, 127, 64, {}
        for e in t:
            x += e.time
            if e.type == 'control_change' and e.control == 7: vol = e.value
            if e.type == 'control_change' and e.control == 10: pan = e.value
            if e.type == 'note_on' and e.velocity: on[e.note] = (x, e.velocity)
            elif e.type in ('note_on', 'note_off') and e.note in on: a, v = on.pop(e.note); N.append((a * s, (x - a) * s, e.note, v / 127 * vol / 127, pan / 127))
    y = np.zeros((int((max(a + d for a, d, *_ in N) + 1.0) * SR), 2))
    for a, d, n, g, pan in N:
        q, u = min(O, key=lambda o: abs(o[1] - n)); i = np.arange(int((d + REL) * SR)) * 2 ** ((n - u) / 12); z = np.interp(i, np.arange(len(q)), q, right=0)
        k = int(REL * SR); z[-k:] *= np.linspace(1, 0, k); j = int(a * SR); z = z[:len(y) - j]
        y[j:j + len(z), 0] += z * g * np.cos(pan * np.pi / 2); y[j:j + len(z), 1] += z * g * np.sin(pan * np.pi / 2)
    y *= .6 / abs(y).max()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-ar', '44100', '-b:a', '160k', uit], input=y.astype(np.float32).tobytes(), check=True)
    print(uit, len(N), 'noten', round(len(y) / SR, 1), 's')


if __name__ == '__main__': main(*sys.argv[1:])
