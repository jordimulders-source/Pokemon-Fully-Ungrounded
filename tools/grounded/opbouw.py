#!/usr/bin/env python3
"""Fully Ungrounded: hoe is een nummer opgebouwd? Per blok van 4 maten (vanaf het looppunt): welke sporen spelen, hoeveel noten
per maat, hoogte, ritme, baspatroon, en hoeveel van het blok al eerder klonk (per spoor en over alle sporen heen, ook getransponeerd).
Gemaakt na Jordi (22 dec): "dezelfde melodie de hele tijd door andere instrumenten".
Gebruik: python3 tools/grounded/opbouw.py [--noten] <song zonder mus_> [...]"""
import sys, mido
N = 'C C# D Eb E F F# G Ab A Bb B'.split()
nm = lambda n: N[n % 12] + str(n // 12 - 1)
DRUM = {47, *range(112, 128)}


def lees(song):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % song)
    s16, sp, loop, eind = m.ticks_per_beat / 4, {}, 0, 0
    for i, t in enumerate(m.tracks):
        k, pg, on = 0, None, {}
        for x in t:
            k += x.time
            if x.type in ('marker', 'text') and getattr(x, 'text', '').strip() in ('[', ']'):
                if x.text.strip() == '[': loop = k / s16
                else: eind = k / s16
            if x.type == 'program_change': pg = x.program
            if x.type in ('note_on', 'note_off') and pg is not None and pg not in DRUM:
                if x.type == 'note_on' and x.velocity: on.setdefault(x.note, (k, pg))
                elif x.note in on:
                    a, g = on.pop(x.note); sp.setdefault(i, []).append((round(a / s16, 2), round(k / s16, 2), x.note, g))
    return sp, loop, eind


def lijn(ns, a, b):
    """bovenste noot per aanzet: (plek in blok, noot, lengte)"""
    d = {}
    for s, e, n, g in ns:
        if a - .1 <= s < b - .1: 
            if s not in d or n > d[s][0]: d[s] = (n, e - s)
    return [(round(s - a), n, l) for s, (n, l) in sorted(d.items())]


def gelijk(x, y):
    """deel van x dat op dezelfde plek met dezelfde (evt. als geheel getransponeerde) noot in y zit"""
    if len(x) < 4 or len(y) < 4: return 0, 0
    dy = {p: n for p, n, _ in y}; best = (0, 0)
    for tr in range(-24, 25):
        v = sum(1 for p, n, _ in x if dy.get(p) == n + tr) / max(len(x), len(y))
        if v > best[0] + 1e-9 or (v == best[0] and abs(tr) < abs(best[1])): best = (v, tr)
    return best


def main():
    a = sys.argv[1:]; noten = '--noten' in a; a = [x for x in a if x[0] != '-']
    for song in a:
        sp, loop, eind = lees(song); eind = eind or max(n[1] for v in sp.values() for n in v)
        l0 = int(loop // 16); print('\n## %s: loop maat %.2f - %.2f' % (song, loop / 16, eind / 16)); blok = {}
        st = loop - 64 * int(loop // 64) if loop % 16 else (l0 % 4) * 16
        for B in range(int((eind - st) // 64) + 1):
            s = st + B * 64
            if s >= eind: break
            print('maat %5.1f%s' % (s / 16, '  << loop' if abs(s - loop) < 1 else ''))
            for i, ns in sorted(sp.items()):
                L = lijn(ns, s, s + 64)
                if not L: continue
                pg = [g for a_, _, _, g in ns if s <= a_ + .1 < s + 64]; best = (0, 0, None)
                for (b2, j), M in blok.items():
                    if b2 < B:
                        v, tr = gelijk(L, M)
                        if v > best[0]: best = (v, tr, (b2, j))
                blok[(B, i)] = L
                hg = [n for _, n, _ in L]; leg = sum(l for *_, l in L) / len(L)
                print('  sp%-2d p%-3d %4.1f n/m  %4s-%-4s len %.1f  %s' % (i, max(set(pg), key=pg.count), len(L) / 4, nm(min(hg)), nm(max(hg)), leg,
                      'NIEUW' if best[0] < .5 else '%3.0f%% = blok m%.0f sp%d%s' % (best[0] * 100, (st + best[2][0] * 64) / 16, best[2][1], ' tr%+d' % best[1] if best[1] else '')))
                if noten and leg > 0: print('        ' + ' '.join(('| ' if p % 16 == 0 and p else '') + nm(n) + ':%d' % p for p, n, _ in L if True))


if __name__ == '__main__':
    main()
