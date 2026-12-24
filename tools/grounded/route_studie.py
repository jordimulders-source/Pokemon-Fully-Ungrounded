"""route_studie.py: wat maakt routemuziek anders dan dorpsmuziek? Leest de Gen 3-midi's (sound/songs/midi) en telt drums, bas en melodie per tel.
Drums = programma 0 (drumstel) in de voicegroups van Gen 3. Meet alleen verhoudingen; niets overnemen."""
import sys, os, re, collections
import mido
M = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/sound/songs/midi/'
ROUTE = 'route101 route104 route110 route111 route113 route119 route120 route122 rg_route1 rg_route3 rg_route11 rg_route24'.split()
STAD = 'littleroot oldale petalburg fallarbor fortree verdanturf rustboro rg_pallet rg_pewter rg_vermillion rg_celadon rg_cinnabar'.split()
SN, KI, HI = {37, 38, 39, 40}, {35, 36}, {42, 44, 46}


def lees(naam):
    m = mido.MidiFile(M + 'mus_' + naam + '.mid')
    T = m.ticks_per_beat
    st = []
    bpm = [6e7 / e.tempo for tr in m.tracks for e in tr if e.type == 'set_tempo']
    for tr in m.tracks:
        t = 0; aan = {}; pr = None; n = []
        for e in tr:
            t += e.time
            if e.type == 'program_change': pr = e.program
            if e.type == 'note_on' and e.velocity: aan[e.note] = (t, e.velocity, pr)
            elif e.type in ('note_off', 'note_on') and e.note in aan:
                a, v, q = aan.pop(e.note); n.append((a / T, (t - a) / T, e.note, v, q))
        if n: st.append(n)
    return max(bpm[:1] or [120]), st


def meet(naam, data=None):
    bpm, st = data or lees(naam)
    dr = [x for s in st for x in s if x[4] == 0]
    rest = [[x for x in s if x[4] != 0] for s in st]
    rest = [s for s in rest if len(s) > 12]
    eind = max(x[0] + x[1] for s in st for x in s)
    s = bpm / 60
    bas = min(rest, key=lambda q: sum(x[2] for x in q) / len(q))
    beat = lambda x: round((x[0] % 1) * 12) % 12
    sn = [x for x in dr if x[2] in SN]
    kw = collections.Counter(beat(x) for x in sn)
    los = 1 - kw[0] / max(1, len(sn))
    al = sum(len(q) for q in rest) + len(dr)
    start = min((x[0] for x in dr), default=99) / s
    return dict(naam=naam, bpm=round(bpm), slag_s=round(len(dr) / eind * s, 1), snare_tel=round(len(sn) / eind, 2), kick_tel=round(sum(x[2] in KI for x in dr) / eind, 2),
                hihat_tel=round(sum(x[2] in HI for x in dr) / eind, 2), deel=round(100 * len(dr) / al), snare_naast_tel=round(100 * los), bas_tel=round(len(bas) / eind, 2),
                bas_len=round(sorted(x[1] for x in bas)[len(bas) // 2], 2), start=round(start, 1), and_=dict(collections.Counter(x[2] for x in dr).most_common(5)))


if __name__ == '__main__':
    for kop, L in (('ROUTES', ROUTE), ('STEDEN', STAD)):
        print(kop); R = []
        for n in L:
            r = meet(n); R.append(r); print('  ', ' '.join(f'{k}={v}' for k, v in r.items()))
        md = lambda k: sorted(x[k] for x in R)[len(R) // 2]
        print('   mediaan', {k: md(k) for k in R[0] if k not in ('naam', 'and_')})
