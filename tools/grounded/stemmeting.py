"""stemmeting.py <midi> <maat_van-maat_tot,...> <melodiesporen> <uit.mid>: knipt maten uit een midi en zet ze twee keer achter elkaar: eerst
alleen de melodiesporen, dan alles behalve die sporen. Opnemen in de emulator, daarna `stemmeting.py meet <wav> <midi> <maten> <sporen>`:
per maat hoeveel dB de melodie boven de begeleiding uitkomt op haar eigen tonen (grondtoon en boventonen) en in totaal. Zo zie je of een
melodie echt voorop ligt (Jordi, 22 dec: "komt de melodie nu weer niet meer naar voren"). Sporen = nummers zoals mido ze telt."""
import sys
import mido
import numpy as np
BPM = 172


def bereik(t):
    return [tuple(map(int, x.split('-'))) for x in t.split(',')]


def knip(pad, maten, mel, uit):
    m = mido.MidiFile(pad)
    B = m.ticks_per_beat * 4
    out = mido.MidiFile(type=1, ticks_per_beat=m.ticks_per_beat)
    L = sum(b - a for a, b in maten)
    for i, t in enumerate(m.tracks):
        nieuw = []
        if i == 0:
            nieuw = [(0, 0, mido.MetaMessage('set_tempo', tempo=int(60e6 / BPM)))]
        else:
            k, ev = 0, []
            for x in t:
                k += x.time
                ev.append((k, x))
            off = 0
            for ronde in (0, 1):
                for a, b in maten:
                    staat = {}
                    for k, x in ev:
                        if x.is_meta or x.type in ('note_on', 'note_off'):
                            continue
                        if k <= a * B:
                            staat[(x.type, getattr(x, 'control', 0))] = x
                        elif k < b * B:
                            nieuw.append((off + k - a * B, 1, x))
                    nieuw += [(off, 0, x) for x in staat.values()]
                    if (i in mel) == (ronde == 0):
                        aan = {}
                        for k, x in ev:
                            if x.type == 'note_on' and x.velocity and a * B <= k < b * B:
                                aan[x.note] = 1
                                nieuw.append((off + k - a * B, 3, x))
                            elif x.type in ('note_on', 'note_off') and aan.pop(x.note, 0):
                                nieuw.append((off + min(k, b * B) - a * B, 2, x))
                    off += (b - a) * B
        tr, last = mido.MidiTrack(), 0
        for k, _, x in sorted(nieuw, key=lambda e: e[:2]):
            tr.append(x.copy(time=k - last))
            last = k
        tr.append(mido.MetaMessage('end_of_track', time=2 * L * B - last))
        out.tracks.append(tr)
    out.save(uit)
    print('duur %.1f s' % (2 * L * 240 / BPM))


def meet(wav, pad, maten, mel):
    import subprocess
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '32000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    m = mido.MidiFile(pad)
    B, maat = m.ticks_per_beat * 4, 240 / BPM
    noten = []
    for i in mel:
        k, aan = 0, {}
        for e in m.tracks[i]:
            k += e.time
            if e.type == 'note_on' and e.velocity:
                aan[e.note] = k
            elif e.type in ('note_on', 'note_off') and e.note in aan:
                noten.append((aan.pop(e.note) / B, k / B, e.note))
    L, pos = sum(b - a for a, b in maten), 0
    for a, b in maten:
        for q in range(a, b):
            t0 = pos + q - a
            d = []
            for s, e, n in noten:
                if q <= s < q + 1 and e - s > 0.05:
                    dur = int(min(e - s, 0.5) * maat * 32000)
                    paar = []
                    for off in (0, L):
                        i0 = int((t0 + s - q + off) * maat * 32000)
                        X = np.abs(np.fft.rfft(x[i0:i0 + dur] * np.hanning(dur), 65536)) ** 2
                        f = np.arange(len(X)) * 32000 / 65536
                        f0, E = 440 * 2 ** ((n - 69) / 12), 0
                        for h in range(1, 7):
                            E += X[(f > f0 * h * 0.965) & (f < f0 * h * 1.035)].sum()
                        paar.append((E, X[(f > 250) & (f < 5000)].sum()))
                    d.append((10 * np.log10(paar[0][0] / (paar[1][0] + 1e-9)), 10 * np.log10(paar[0][1] / (paar[1][1] + 1e-9))))
            if d:
                print('maat %d: eigen tonen %+5.1f dB (slechtste noot %+5.1f), totaal 250-5000 Hz %+5.1f dB' % (
                    q, np.median([v[0] for v in d]), min(v[0] for v in d), np.median([v[1] for v in d])))
        pos += b - a


if sys.argv[1] == 'meet':
    meet(sys.argv[2], sys.argv[3], bereik(sys.argv[4]), [int(v) for v in sys.argv[5].split(',')])
else:
    knip(sys.argv[1], bereik(sys.argv[2]), [int(v) for v in sys.argv[3].split(',')], sys.argv[4])
