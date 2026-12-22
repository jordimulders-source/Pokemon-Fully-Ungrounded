#!/usr/bin/env python3
"""Ontleed een nummer in lagen: welke stemmen klinken tegelijk, en is elke stem een eigen partij?
Gebruik: python3 tools/grounded/lagen_studie.py [--score maat0 maat1 | --tweede] <songnaam zonder mus_> ...
Per venster van 2 maten worden sporen met (bijna) hetzelfde ritme samengevoegd tot één stem. Per nummer:
  stemmen      gemiddeld aantal verschillende niet-slagwerkstemmen tegelijk (ander ritme)
  eigen lijn   daarvan stemmen met een eigen toonverloop (>= 4 verschillende tonen, hooguit half toonherhaling)
  lead/rest    kracht (volume x velocity) van de sterkste hoge stem t.o.v. de op één na sterkste stem
  gat gevuld   deel van de 16en waarop de lead niet aanslaat maar een andere niet-basstem wél
  zonder lead  deel van de vensters zonder dragende (hoogste, sterkste) stem met >= 4 aanslagen boven C4"""
import sys, re, collections
import mido
from melodie_check import vg_names
N = 'C C# D D# E F F# G G# A A# B'.split()
nn = lambda n: N[n % 12] + str(n // 12 - 1)


def load(song):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % song)
    nm, tpb, out = vg_names(song), m.ticks_per_beat, []
    for i, t in enumerate(m.tracks):
        tk = prog = 0; vol = 100; on = {}
        for x in t:
            tk += x.time
            if x.type == 'program_change': prog = x.program
            elif x.type == 'control_change' and x.control == 7: vol = x.value
            elif x.type == 'note_on' and x.velocity: on[x.note] = (tk, prog, vol, x.velocity)
            elif x.type in ('note_on', 'note_off') and x.note in on:
                s, p, v, ve = on.pop(x.note)
                name = nm(p)
                drum = 'drum' in name or 'noise' in name or p in (0, 127) and 'piano' not in name
                out.append(dict(tr=i, s=s / tpb * 4, e=tk / tpb * 4, n=x.note, w=v * ve / 127, ins=name[:22], drum=drum))
    return out


def voices(notes, b0, b1):
    """[(sporen, noten)] in dit venster; sporen met > 70% gelijke aanslagen zijn één stem."""
    tr = collections.defaultdict(list)
    for x in notes:
        if not x['drum'] and b0 * 16 <= x['s'] < b1 * 16: tr[x['tr']].append(x)
    vs = []
    for t, xs in sorted(tr.items(), key=lambda kv: -sum(y['w'] for y in kv[1]) / len(kv[1])):
        on = {round(x['s']) for x in xs}
        for v in vs:
            if len(on & v['on']) / len(on | v['on']) > 0.7:
                v['tr'].append(t); v['ex'] += xs; break
        else:
            vs.append(dict(tr=[t], on=on, xs=sorted(xs, key=lambda x: x['s']), ex=[]))
    return vs


def tuneful(v):
    p = [x['n'] for x in v['xs']]
    rep = sum(a == b for a, b in zip(p, p[1:])) / max(1, len(p) - 1)
    return len(set(p)) >= 4 and rep <= 0.5


def ana(song):
    ns = load(song); end = int(max(x['e'] for x in ns) // 16)
    S = collections.defaultdict(list); nolead = win = 0
    for b in range(0, end - 1, 2):
        vs = voices(ns, b, b + 2)
        if not vs: continue
        win += 1
        S['st'].append(len(vs)); S['eig'].append(sum(map(tuneful, vs)))
        S['spr'].append(sum(len(v['tr']) for v in vs))
        hi = [v for v in vs if sum(x['n'] for x in v['xs']) / len(v['xs']) >= 60 and len(v['on']) >= 3 and tuneful(v)]
        if not hi: nolead += 1; continue
        L = max(hi, key=lambda v: sum(x['w'] for x in v['xs']) / len(v['xs']))
        lw = sum(x['w'] for x in L['xs']) / len(L['xs'])
        oth = [v for v in vs if v is not L]
        if oth: S['rat'].append(lw / max(sum(x['w'] for x in v['xs']) / len(v['xs']) for v in oth))
        S['dub'].append(len(L['tr']))
        fill = set().union(*[v['on'] for v in oth if sum(x['n'] for x in v['xs']) / len(v['xs']) >= 52] or [set()])
        S['gat'].append(len(fill - L['on']) / (32 - len(L['on']) or 1))
        S['ld'].append(len(L['on']) / 2)
    a = lambda k: sum(S[k]) / max(1, len(S[k]))
    print('%-20s stemmen %.1f | eigen lijn %.1f | sporen %.1f | lead: %d%% v/d vensters, %.1f aanslagen/maat, %.1f sporen, kracht %.2fx | gat gevuld %d%%'
          % (song, a('st'), a('eig'), a('spr'), 100 - 100 * nolead / win, a('ld'), a('dub'), a('rat'), 100 * a('gat')))


def tweede(song):
    """Tweede melodie: naast de lead nog een stem (gemiddeld >= F3, geen bas) met eigen ritme en eigen toonverloop die geen
    snel akkoordpatroon is (<= 8 aanslagen per maat, geen figuur dat zich per maat herhaalt). Plus de bas als eigen partij."""
    ns = load(song); end = int(max(x['e'] for x in ns) // 16); win = two = bw = bd = 0; r = []; bt = []; bl = []
    for b in range(0, end - 1, 2):
        vs = voices(ns, b, b + 2)
        if not vs: continue
        win += 1
        w = lambda v: sum(x['w'] for x in v['xs']) / len(v['xs'])
        av = lambda v: sum(x['n'] for x in v['xs']) / len(v['xs'])
        def cyc(v):
            h = [[(round(x['s']) % 16, x['n']) for x in v['xs'] if (x['s'] // 16) % 2 == k] for k in (0, 1)]
            return h[0] == h[1]
        mel = sorted((v for v in vs if av(v) >= 53 and tuneful(v) and len(v['on']) <= 16 and not cyc(v)), key=lambda v: -w(v))
        if len(mel) >= 2: two += 1; r.append(w(mel[1]) / w(mel[0]))
        bs = [v for v in vs if min(av(v), 99) < 48 and any('bass' in x['ins'] for x in v['xs'] + v['ex'])]
        if bs:
            bw += 1; ba = [x for x in bs[0]['xs'] + bs[0]['ex'] if 'bass' in x['ins']]
            bt.append(len({x['n'] for x in ba}))
            bd += any(x['ins'] != ba[0]['ins'] and 'timpani' not in x['ins'] for x in bs[0]['xs'] + bs[0]['ex'])
            if mel: bl.append(sum(x['w'] for x in ba) / len(ba) / w(mel[0]))
    q = lambda l: sum(l) / max(1, len(l))
    print('%-24s 2e melodie in %3d%% van de tijd, sterkte %.2f v/d 1e | bas: %.1f tonen per 2 maten, kopie van ander spoor %3d%%, sterkte %.2f'
          % (song, 100 * two / win, q(r), q(bt), 100 * bd / max(1, bw), q(bl)))


def score(song, b0, b1):
    ns = load(song); print('==', song, 'maat', b0, '-', b1 - 1)
    for b in range(b0, b1, 2):
        print(' maat', b, b + 1)
        tr = collections.defaultdict(list)
        for x in ns:
            if not x['drum'] and b * 16 <= x['s'] < b * 16 + 32: tr[x['tr']].append(x)
        for t, xs in sorted(tr.items(), key=lambda kv: -sum(y['n'] for y in kv[1]) / len(kv[1])):
            print('  %2d %-18s w%3d  %s' % (t, xs[0]['ins'][:18], sum(x['w'] for x in xs) / len(xs),
                  ' '.join('%s:%g' % (nn(x['n']), round(x['e'] - x['s'], 0) or .5) + '@%g' % round(x['s'] - b * 16) for x in xs[:20])))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--score': [score(s, int(a[1]), int(a[2])) for s in a[3:]]
    elif a[0] == '--tweede': [tweede(s) for s in a[1:]]
    else: [ana(s) for s in a]
