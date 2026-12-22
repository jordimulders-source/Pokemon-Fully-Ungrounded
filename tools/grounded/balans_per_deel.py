#!/usr/bin/env python3
"""Fully Ungrounded: balans per partij en per deel, offline (geen test-ROM nodig): RMS tussen 300 en 6000 Hz (wat je op een
kleine speaker hoort) van elke partij in de `fu`-set, met dezelfde samples, keysplits en envelopes als de game. PSG telt niet mee.
Waarden zijn dB t.o.v. de sterkste partij van het hele nummer; de lead hoort bovenaan te staan.
Gebruik: python3.11 tools/grounded/balans_per_deel.py <song zonder mus_> <maatgrens> <maatgrens> ..."""
import os, re, sys
import mido, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gba_sim import sample
SR = 21024


def groep(pad, naam=None):
    t = open(pad).read()
    if naam:
        t = t.split('voice_group %s\n' % naam)[1].split('voice_group')[0]
    return [l.split('@')[0].strip() for l in t.split('\n') if l.strip().startswith('voice_') and not l.strip().startswith('voice_group')]


TAB = {m[1]: int(m[2]) for m in re.finditer(r'keysplit (fu_s\d+), 0\n\tsplit 0, (\d+)', open('sound/keysplit_tables.inc').read())}
VG, KIT = groep('sound/voicegroups/fu.inc'), groep('sound/voicegroups/drumsets/fu.inc')


def stem(prog, n):
    l = VG[prog]
    if 'keysplit_all' in l:
        l = KIT[n - 36]
        f = [x.strip() for x in l.split(' ', 1)[1].split(',')]
        return f[2][20:], [int(x) for x in f[3:7]], int(f[0]), 'no_resample' in l
    if 'keysplit' in l:
        g, t = re.search(r'voicegroup_(\w+), keysplit_(\w+)', l).groups()
        if t in TAB:
            l = groep('sound/voicegroups/keysplits/fu.inc', g)[n > TAB[t]]
        else:                                               # vanilla-keysplit: neem de sample met de dichtstbijzijnde grondtoon
            v = groep('sound/voicegroups/keysplits/%s.inc' % g.replace('_keysplit', ''))
            l = min((x for x in v if 'DirectSoundWaveData_' in x), key=lambda x: abs(sample(re.search(r'WaveData_(\w+)', x)[1])[2] - n))
    if 'directsound' not in l:
        return None
    f = [x.strip() for x in l.split(' ', 1)[1].split(',')]
    return f[2][20:], [int(x) for x in f[3:7]], n, False


def main():
    song, grens = sys.argv[1], [int(x) for x in sys.argv[2:]]
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % song)
    tempo = next(x.tempo for x in m.tracks[0] if x.type == 'set_tempo')
    sec = lambda t: t / m.ticks_per_beat * tempo / 1e6
    maat = 4 * tempo / 1e6
    sos = butter(2, [300, 6000], 'band', fs=SR, output='sos')
    rij = []
    for i, t in enumerate(m.tracks[1:]):
        k = prog = 0; vol = 127; on = {}; out = np.zeros(int(SR * (grens[-1] * maat + 2)))
        for x in t:
            k += x.time
            if x.type == 'program_change': prog = x.program
            elif x.type == 'control_change' and x.control == 7: vol = x.value
            elif x.type == 'note_on' and x.velocity: on[x.note] = (k, x.velocity)
            elif x.type in ('note_on', 'note_off') and x.note in on:
                s, v = on.pop(x.note); st = stem(prog, x.note)
                if not st: continue
                nm, (at, de, su, re_), toets, vast = st
                y, rate, key, loop = sample(nm)
                dur, r = sec(k) - sec(s), SR
                N = int((dur + 0.25) * SR)
                pos = np.arange(N) * (1.0 if vast else rate / SR * 2 ** ((toets - key) / 12))
                if loop: pos = np.where(pos >= loop[1], loop[0] + (pos - loop[0]) % (loop[1] - loop[0]), pos)
                y = np.interp(pos, np.arange(len(y)), y, right=0)
                fr = np.arange(N) / SR * 59.73; nf = dur * 59.73
                e = np.maximum(su / 255, (de / 256) ** fr) if su < 255 else np.ones(N)
                e = np.where(fr > nf, np.interp(nf, fr, e) * (re_ / 256) ** np.maximum(0, fr - nf), e)
                a = int(sec(s) * SR)
                if a >= len(out): continue
                y = (y * e)[:len(out) - a]
                out[a:a + len(y)] += y * v * vol / 127 / 127
        out = sosfilt(sos, out)
        rij.append(['%2d p%d' % (i, prog)] + [np.sqrt(np.mean(out[int(a * maat * SR):int(b * maat * SR)] ** 2)) for a, b in zip(grens, grens[1:])])
    top = max(max(r[1:]) for r in rij)
    print('%-9s' % 'spoor', *('%6s' % ('%d-%d' % g) for g in zip(grens, grens[1:])))
    for r in rij:
        print('%-9s' % r[0], *('%6s' % ('.' if v < top / 300 else '%.0f' % (20 * np.log10(v / top))) for v in r[1:]))


main()
