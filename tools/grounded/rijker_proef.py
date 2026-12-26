#!/usr/bin/env python3
"""Proef (26 dec, op verzoek van Jordi: "Maak de proefclip"): 8 maten van Zygarde (algemeen legendary-thema uit Ungrounded) met lijnen erbij.
Alle bestaande partijen blijven gelijk, behalve de bas in versie 2 en 3. Nagespeeld zoals de GBA (dominant_check.py), niet in de ROM.
Gebruik: python3.11 tools/grounded/rijker_proef.py <map>"""
import io, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dominant_check as d
import mido
import numpy as np
SONG, C, VAN, BPM = 'grounded_vs_legendary', d.UG, 8, 176
# noot@plek:lengte in zestienden, een regel per maat; akkoorden Em Em C D Em Em F B
BAS = '''E2@0:3 E2@3:1 G2@4:2 A2@6:2 B2@8:4 D3@12:2 B2@14:2
E2@0:2 E3@2:3 D3@5:1 E3@6:2 B2@8:3 G2@11:1 A2@12:2 B2@14:2
C3@0:3 C3@3:1 G2@4:2 E2@6:2 C2@8:4 E2@12:2 G2@14:2
D3@0:2 A2@2:3 D3@5:1 F#2@6:2 D2@8:3 F#2@11:1 A2@12:2 D3@14:2
E3@0:3 B2@3:1 G2@4:2 E2@6:4 E2@10:2 F#2@12:2 G2@14:2
B2@0:3 B2@3:1 G2@4:2 E2@6:2 E2@8:2 G2@10:2 F#2@12:2 E2@14:2
F2@0:3 F2@3:1 A2@4:2 C3@6:2 F3@8:3 C3@11:1 A2@12:2 C3@14:2
B2@0:2 F#2@2:2 B1@4:4 D#3@8:2 B2@10:2 F#2@12:2 D#2@14:2'''
TWEEDE = '''B3@2:8 E4@10:6
E4@0:6 G4@6:2 F#4@8:2 E4@10:2 D4@12:2 B3@14:2
C4@2:8 E4@10:6
F#4@2:8 A4@10:6
E4@0:2 G4@2:2 A4@4:2 B4@6:6 G4@12:4
E4@0:3 G4@3:3 F#4@6:2 E4@8:8
F4@2:8 C4@10:6
B3@0:2 D#4@2:2 F#4@4:2 A4@6:4 F#4@10:3 D#4@13:3'''
N = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}


def noten(tekst, tb, vel):
    for m, regel in enumerate(tekst.split('\n')):
        for t in regel.split():
            n, r = t.split('@')
            p, l = map(int, r.split(':'))
            yield (VAN + m) * 4 * tb + p * tb // 4, l * tb // 4 - tb // 24, N[n[:-1]] + 12 * (int(n[-1]) + 1), vel + (6 if p % 8 == 0 else 0)


def spoor(ev):
    t, k = mido.MidiTrack(), 0
    for a, _, m in sorted(ev, key=lambda e: e[:2]):
        t.append(m.copy(time=a - k))
        k = a
    return t


def deuntje(spoor_in, ch, tb, lager, minder):
    """Het deuntje (trompet, hoorn, blokgolf) in de 8 maten: een octaaf lager en/of alleen de noten op tel 1 en 3 (of de noot die daar al klinkt), aangehouden."""
    a, b = VAN * 4 * tb, (VAN + 8) * 4 * tb
    rest, los, aan, k = [], [], {}, 0
    for m in spoor_in:
        k += m.time
        op = m.type == 'note_on' and m.velocity
        if op and a <= k < b:
            aan[m.note] = (k, m.velocity)
        elif m.type in ('note_on', 'note_off') and not op and m.note in aan:
            st, v = aan.pop(m.note)
            los.append([st, k, m.note, v])
        else:
            rest.append((k, 1, m))
    los.sort()
    if minder:
        begin = [n[0] for n in los]
        houd = {max(x for x in begin if x <= t) for t in range(a, b, 2 * tb)}
        los = [n for n in los if n[0] in houd]
        for n, v in zip(los, los[1:] + [[b]]):
            n[1] = v[0] - tb // 12
    for st, e, n, v in los:
        n -= 12 if lager else 0
        rest += [(st, 2, mido.Message('note_on', channel=ch, note=n, velocity=v)), (e, 0, mido.Message('note_off', channel=ch, note=n))]
    return spoor(rest)


def maak(bas, tweede, lager=0, minder=0):
    mid = mido.MidiFile(file=io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (C, d.z.M % SONG)], capture_output=True, check=True).stdout))
    tb = mid.ticks_per_beat
    a, b = VAN * 4 * tb, (VAN + 8) * 4 * tb
    if lager or minder:
        for i in (1, 2, 10):
            ch = next(m.channel for m in mid.tracks[i] if not m.is_meta)
            mid.tracks[i] = deuntje(mid.tracks[i], ch, tb, lager, minder)
    if bas:
        ev, k, weg = [], 0, set()
        for m in mid.tracks[5]:
            k += m.time
            aan = m.type == 'note_on' and m.velocity
            if aan and a <= k < b:
                weg.add(m.note)
                continue
            if m.type in ('note_on', 'note_off') and not aan and m.note in weg:
                weg.discard(m.note)
                continue
            if m.type == 'control_change' and m.control == 7:
                m = m.copy(value=120)
            ev.append((k, 1, m))
        for s, l, n, v in noten(BAS, tb, 112):
            ev += [(s, 2, mido.Message('note_on', channel=4, note=n, velocity=v)), (s + l, 0, mido.Message('note_off', channel=4, note=n))]
        mid.tracks[5] = spoor(ev)
    if tweede:
        ev = [(0, 0, mido.Message('program_change', channel=8, program=48)), (0, 1, mido.Message('control_change', channel=8, control=7, value=80))]
        for s, l, n, v in noten(TWEEDE, tb, 112):
            ev += [(s, 2, mido.Message('note_on', channel=8, note=n, velocity=v)), (s + l, 0, mido.Message('note_off', channel=8, note=n))]
        mid.tracks.append(spoor(ev))
    o = io.BytesIO()
    mid.save(file=o)
    return o.getvalue()


if __name__ == '__main__':
    uit = os.path.abspath(sys.argv[1])
    os.makedirs(uit, exist_ok=True)
    M = 240 / BPM
    ref = None
    for naam, bas, tw, lager, minder in (('1_origineel', 0, 0, 0, 0), ('2_eigen_bas', 1, 0, 0, 0), ('3_eigen_bas_en_tweede_melodie', 1, 1, 0, 0),
                                         ('4_als_3_deuntje_octaaf_lager', 1, 1, 1, 0), ('5_als_3_deuntje_minder_noten', 1, 1, 0, 1), ('6_als_3_lager_en_minder_noten', 1, 1, 1, 1)):
        data = maak(bas, tw, lager, minder)
        o, inf, D, ls = d.speel(SONG, data, C, tot=16 * M)
        vast = {p: v for p, v in inf.items() if p[0] in ((3, 6, 7, 11, 12) if lager or minder else (1, 2, 3, 6, 7, 10, 11, 12))}
        ref = ref or vast
        assert all(ref[p] == v for p, v in vast.items()) and len(vast) >= 4, 'een bestaande partij is veranderd'
        y = sum(o.values())[int((ls - M) * d.SR):int(16 * M * d.SR)]
        y = np.tanh(y * .11 / np.sqrt(np.mean(y ** 2)) * 1.1) / 1.1
        n = int(.4 * d.SR)
        y[-n:] *= np.linspace(1, 0, n)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(d.SR), '-ac', '1', '-i', '-', '-ar', '32000', '-b:a', '128k', uit + '/%s.mp3' % naam], stdin=subprocess.PIPE)
        p.communicate(y.astype(np.float32).tobytes())
        assert p.returncode == 0
        # stemmen: gesamplede noten die tegelijk aangehouden worden (uitklinkende noten mag de speler afbreken)
        ds = [(x[0], x[1]) for q, v in inf.items() if q[0] not in (9, 10, 11) for x in v]
        t = np.arange(ls, 16 * M, .01)
        st = [sum(a <= u < b for a, b in ds) for u in t]
        # halve toon (of 13) langer dan een achtste tegen een andere aangehouden partij
        bots = set()
        for q in inf:
            if (q[0] == 5 and bas) or q[0] > 12:
                for x in inf[q]:
                    for r, v in inf.items():
                        if r != q and r[1] != 'SLAGWERK' and x[0] >= ls - .01:
                            for w in v:
                                if (x[2] - w[2]) % 12 in (1, 11) and min(x[1], w[1]) - max(x[0], w[0]) > M / 8 + .01:
                                    bots.add('maat %.1f %s-%s %s/%s' % ((max(x[0], w[0]) - ls) / M + 1, d.z.NOOT[x[2] % 12], d.z.NOOT[w[2] % 12], q[1], r[1]))
        m = d.meet(o, inf, ls, 16 * M)
        q = {k: 10 * np.log10(d.frames(v, D)[int(ls * 2):].mean() + 1e-9) for k, v in o.items()}
        print('%-32s dominant en druk %.0f%%, sterkste lijn %.0f%% | stemmen max %d | botsingen: %s' % (naam, m[0], m[1], max(st), sorted(bots) or 'geen'))
        print('    trompet:', ' '.join(d.z.NOOT[x[2] % 12] + str(x[2] // 12 - 1) for x in inf[(1, 'trumpet')] if x[0] >= ls - .01))
        print('    dB:', ', '.join('%s %.0f' % (k[1], v) for k, v in sorted(q.items())))
