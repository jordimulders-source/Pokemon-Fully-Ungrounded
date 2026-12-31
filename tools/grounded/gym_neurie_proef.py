#!/usr/bin/env python3
"""Battle! Gym Leader: Jordi's geneuriede ideeen (31 dec) zo letterlijk mogelijk op de gitaar, boven de gekozen bas (dalende trap) en de drums. Gemeten met neurie.py;
lange tonen zijn zeker, de snelle loopjes zijn een schatting, op de toonladder getrokken. Gebruik: python3.11 tools/grounded/gym_neurie_proef.py"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gym_bas_proef as b
import gym_drum_proef as d
import gym_shred_proef as h

UIT, SR, BPM = 'docs/concept/muziek/gymleader/neurie/', 44100, 124
LIJN = {
    'A_uit_clip_4_en_5': 'G4/8 B4/1 A4/2 B4/1 G4/1 F#4/1 E4/2 | D4/6 D4/5 D4/1 C4/1 D4/2 E4/1 | C4/14 D4/2 | B3/8 -/5 F#4/1 A4/2 | '
                         'G4/5 -/2 A4/2 F#4/1 A4/2 G4/2 G4/1 A4/1 | B4/11 -/2 A4/1 B4/2 | A4/10 B4/2 B4/2 B4/1 C5/1 | D5/12 -/4',
    'B_uit_clip_3': 'E4/8 E4/3 E4/3 G4/1 F#4/1 | G4/11 -/2 F#4/2 E4/1 | D4/14 D4/2 | B3/11 -/3 E4/1 E4/1 | '
                    'E4/2 E4/3 E4/2 E4/2 E4/2 E4/1 D4/2 F#4/2 | G4/11 -/2 F#4/1 G4/1 F#4/1 | F#4/10 F#4/2 G4/1 E4/2 G4/1 | A4/12 -/4',
    'C_uit_clip_1': 'F#4/2 E4/6 B3/2 A3/2 B3/2 F#4/2 | F#4/2 E4/6 D4/1 G3/2 G3/1 A3/2 F#4/2 | F#4/2 E4/4 -/3 A3/1 B3/1 A3/5 | G3/3 G3/3 A3/2 B3/1 D4/2 B3/1 D4/4 | '
                    'F#4/2 E4/4 -/3 C4/1 B3/4 F#4/2 | F#4/3 E4/4 -/3 B3/1 A3/3 E4/2 | F#4/2 E4/5 -/2 A3/2 C4/1 B3/1 C4/1 -/2 | -/16'}

if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True); dr, _ = d.speel(b.DR, 16, BPM); n = len(dr) + SR // 2; dr = np.pad(dr, (0, n - len(dr))); dr /= np.sqrt((dr ** 2).mean())
    ba = b.speel_met(b.lees(b.RIFF['3_dalende_trap']) + [(128, 12, 40)], n, b.PLECTRUM['2c_met_stevig_plectrum']); ba /= np.sqrt((ba ** 2).mean())
    for naam, txt in LIJN.items():
        for i, m in enumerate(txt.split('|')): assert sum(int(w.split('/')[1]) for w in m.split()) == 16, (naam, i + 1)
        gt = h.speel([[t * 3, l * 3, p, ''] for t, l, p in b.lees(txt)], BPM, 384); gt = np.pad(gt, (0, n))[:n]; gt /= np.sqrt((gt[gt != 0] ** 2).mean())
        mix = dr * .42 + ba * .6 + gt * .72; mix *= .13 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        print(naam, '%.1f s, piek %.2f' % (n / SR, piek))
