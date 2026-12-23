#!/usr/bin/env python3
"""Titelthema van Sielo: mus_title (Emerald) blijft noot voor noot staan, met het hele nummer door een Zuid-Amerikaanse laag ernaast.
Jordi (23 dec): "het moet echt duidelijk de pokemon theme blijven"; v1 (piano/harp/fluit vervangen): "Ik hoor bijna geen verschil";
daarna: "wat zuid amerikaanse elementen naast de melodie de hele tijd wat zou passen, ipv alleen secties anders maken".
Het thema loopt in triolen (12/8): de laag is een tinku/bombo-legüero in datzelfde ritme, op de akkoorden van het thema:
  strum   charango-rasgueo (kwintakkoord: past onder majeur en mineur), in het rustige deel nylongitaar
  perc    bombo, rand van de bombo, chajchas (shaker)
  zamp    twee zampona's om en om (hoquetus), korte stoten op grondtoon en kwint, onder de melodie
Maakt sound/songs/midi/mus_fu_title.mid en sound/voicegroups/fu_title.inc. Gebruik: python3 tools/grounded/fu_title.py"""
import os
import re
import mido
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
START, BAR, T = 24, 96, 8                 # opmaat van een tel, ticks per maat, ticks per triool-achtste
VOICES = {23: 'voice_directsound 60, 0, DirectSoundWaveData_fu_charango_strum, 255, 0, 255, 120',
          24: 'voice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58',
          40: 'voice_keysplit_all voicegroup_fu_drumset',
          76: 'voice_keysplit voicegroup_fu_schoon_zampona_keysplit, keysplit_fu_s73',
          25: 'voice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70',
          28: 'voice_directsound 60, 0, DirectSoundWaveData_fu_nylonsolo, 255, 0, 255, 200',
          12: 'voice_directsound 60, 0, DirectSoundWaveData_fu_marimba, 255, 0, 255, 150',
          11: 'voice_keysplit voicegroup_fu_vibes_keysplit, keysplit_fu_s71',
          21: 'voice_keysplit voicegroup_fu_accordion_keysplit, keysplit_fu_s66',
          33: 'voice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 253, 0, 149',
          52: 'voice_directsound 60, 0, DirectSoundWaveData_classical_choir_voice_ahhs, 255, 0, 255, 165',
          57: 'voice_keysplit voicegroup_fu_trombone_keysplit, keysplit_fu_s61',
          74: 'voice_keysplit voicegroup_fu_schoon_quena_keysplit, keysplit_fu_s75'}
VOL = {'strum': 120, 'perc': 122, 'zamp': 92}
THEMA = 90 / 112                          # het nummer speelt op -V112 i.p.v. -V090: het thema blijft zo even hard, de laag krijgt ruimte
PAN = {'strum': 44, 'perc': 64, 'zamp': 88}
NOTE = {n: i for i, n in enumerate('C Cs D Ds E F Fs G Gs A As B'.split())}
# akkoord (grondtoon) per tel, per maat; '-' = geen akkoord (doorgangsklank in het thema)
CH = {}


def ch(a, b, s):
    for bar in range(a, b + 1):
        CH[bar] = s.split()


ch(1, 3, 'F F F F'); ch(4, 4, 'Ds Ds Ds Ds')
for x in (5, 7, 9, 11, 13, 15, 17):
    ch(x, x, 'F F F C')            # bas op E: C-majeur, de trompet houdt een C aan
for x in (6, 8, 10, 14, 16):
    ch(x, x, 'Ds Ds Ds E')
ch(12, 12, 'Ds Cs Ds Ds'); ch(18, 18, 'Ds Ds As C'); ch(19, 19, 'As As As -'); ch(20, 20, 'As As C C')
ch(21, 21, 'Gs Gs Gs Gs'); ch(22, 22, 'Gs Gs Gs F'); ch(23, 23, 'As As As As'); ch(24, 24, 'As As As G')
ch(25, 27, 'C C C C'); ch(28, 28, 'C C C -')
ch(29, 29, 'C C D -'); ch(30, 30, 'As F As F'); ch(31, 31, 'As As - -'); ch(32, 32, 'Gs Gs Gs Ds')
ch(33, 33, 'Gs Gs - Gs'); ch(34, 34, 'Gs Fs Fs Fs'); ch(35, 35, 'Gs Gs Gs Gs'); ch(36, 36, 'Cs Cs Cs Cs')
ch(37, 44, 'Fs Fs Fs Fs'); ch(44, 44, 'Fs Fs Gs -'); ch(45, 45, 'Fs Fs E E'); ch(46, 46, 'E E E E'); ch(47, 47, 'E E - Fs')
ch(48, 48, 'B B B B'); ch(49, 49, 'B B - B'); ch(50, 57, 'Fs Fs Fs Fs')
ch(50, 50, 'Fs Fs Fs D'); ch(52, 52, 'Fs Fs Fs D'); ch(53, 53, 'Fs Fs Fs F'); ch(54, 54, 'Fs Fs E Fs')

# ritmes per halve maat: 6 triool-achtsten. strum: (plek, sterkte); perc: B bombo, a rand, s chajchas
STRUM = {'vol': [(0, 108), (2, 80), (3, 98), (4, 72), (5, 84)], 'half': [(0, 100), (2, 74), (3, 90)], 'stoot': [(0, 110), (3, 88), (5, 84)]}
PERC = {'vol': [(0, 'B', 118), (0, 's', 62), (2, 'a', 84), (3, 'B', 84), (3, 's', 60), (5, 'B', 100)],
        'half': [(0, 'B', 104), (2, 'a', 70), (3, 's', 60), (5, 'B', 82)],
        'stil': [(0, 'B', 84), (2, 's', 48), (3, 's', 58), (5, 's', 48)]}
KIT = {'B': 65, 'a': 66, 's': 50}
# deel: (eerste maat, laatste maat, strum, perc, zampona's)
FORM = [(1, 4, 'half', 'half', True), (5, 20, 'vol', 'vol', True), (21, 24, 'half', 'half', True), (25, 28, 'stoot', 'vol', True),
        (29, 36, None, 'stil', True), (37, 45, 'vol', 'vol', True), (46, 47, 'half', 'half', False), (48, 49, 'half', 'half', True),
        (50, 56, 'vol', 'vol', True)]


def place(root, low):
    return low + (NOTE[root] - low) % 12


def layer():
    """{partij: [(tick, eind, noot, sterkte)]}"""
    P = {'strum': [], 'perc': [], 'zamp': []}
    for a, b, st, pc, za in FORM:
        for bar in range(a, b + 1):
            for half in range(2):
                t0 = START + (bar - 1) * BAR + half * 6 * T
                for k, h, v in PERC[pc]:
                    P['perc'].append((t0 + k * T, t0 + k * T + 6, KIT[h], v))
                beats = CH[bar][half * 2:half * 2 + 2]
                hits = STRUM[st] if st else []
                for j, (k, v) in enumerate(hits):
                    r = beats[k // 3]
                    if r != '-':
                        nxt = hits[j + 1][0] if j + 1 < len(hits) else 6
                        P['strum'].append((t0 + k * T, t0 + min(nxt, k + 2) * T - 1, place(r, 57), v))
                if st is None:                       # rustig deel: gebroken akkoord op nylongitaar
                    for k, iv, v in ((0, 0, 88), (1, 7, 66), (2, 12, 74), (3, 0, 78), (4, 7, 64), (5, 12, 72)):
                        r = beats[k // 3]
                        if r != '-':
                            P['strum'].append((t0 + k * T, t0 + k * T + 7, place(r, 52) + iv, v))
                if za:                               # hoquetus: grondtoon op de tel, kwint op de derde triool
                    for k, iv, v in ((0, 0, 104), (2, 7, 88), (3, 0, 98), (5, 7, 88)):
                        r = beats[k // 3]
                        if r != '-':
                            P['zamp'].append((t0 + k * T, t0 + k * T + 6, place(r, 60) + iv, v))
    end = START + 56 * BAR                           # slotakkoord op de laatste maat
    P['strum'].append((end, end + 40, place('Fs', 57), 112)); P['perc'].append((end, end + 6, KIT['B'], 122))
    P['zamp'].append((end, end + 40, place('Fs', 60) + 7, 100))
    return P


def track(name, notes, ch_, prog):
    ev = [(0, 0, mido.Message('program_change', channel=ch_, program=p, time=0)) for p in prog[:1]]
    ev += [(0, 1, mido.Message('control_change', channel=ch_, control=7, value=VOL[name])),
           (0, 1, mido.Message('control_change', channel=ch_, control=10, value=PAN[name]))]
    if len(prog) > 1:                                # nylongitaar in maat 29-36
        ev += [(START + 28 * BAR - 1, 0, mido.Message('program_change', channel=ch_, program=prog[1])),
               (START + 36 * BAR - 1, 0, mido.Message('program_change', channel=ch_, program=prog[0]))]
    for s, e, n, v in notes:
        ev += [(s, 3, mido.Message('note_on', channel=ch_, note=n, velocity=v)), (e, 2, mido.Message('note_off', channel=ch_, note=n, velocity=0))]
    t, now = mido.MidiTrack(), 0
    for tick, _, x in sorted(ev, key=lambda q: q[:2]):
        t.append(x.copy(time=tick - now)); now = tick
    t.append(mido.MetaMessage('end_of_track', time=0))
    return t


def main():
    m = mido.MidiFile(f'{REPO}/sound/songs/midi/mus_title.mid')
    for t in m.tracks:
        for k, x in enumerate(t):
            if x.type == 'control_change' and x.control == 7:
                t[k] = x.copy(value=round(x.value * THEMA))
    P = layer()
    used = {x.channel for t in m.tracks for x in t if hasattr(x, 'channel')}
    free = [c for c in range(16) if c not in used]
    for (name, prog), c in zip((('strum', (23, 24)), ('perc', (40,)), ('zamp', (76,))), free):
        m.tracks.append(track(name, P[name], c, prog))
    m.save(f'{REPO}/sound/songs/midi/mus_fu_title.mid')
    # mus_title gebruikt programma 127, voorbij het eind van zijn voicegroup (89 klanken): dat leest de volgende voicegroups in het geheugen
    inc = re.findall(r'\.include "(sound/voicegroups/[^"]+)"', open(f'{REPO}/sound/voice_groups.inc').read())
    v = []
    for f in inc[inc.index('sound/voicegroups/title.inc'):]:
        v += [r.strip() for r in open(f'{REPO}/{f}') if r.startswith('\tvoice')]
        if len(v) >= 128:
            break
    v = v[:128]
    for new, line in VOICES.items():
        v[new] = f'{line}  @ {new}'
    open(f'{REPO}/sound/voicegroups/fu_title.inc', 'w').write(
        '@ Gemaakt door tools/grounded/fu_title.py: de voicegroup van mus_title met charango, nylongitaar, slagwerk en zampona.\n'
        'voice_group fu_title\n' + ''.join(f'\t{x}\n' for x in v))


if __name__ == '__main__':
    main()
