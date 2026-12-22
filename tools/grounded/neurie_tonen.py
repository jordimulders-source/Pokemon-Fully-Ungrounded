"""neurie_tonen.py <opname.ogg> [van tot]: per aangehouden toon begin, duur, toonhoogte (midi, laag = stem) en sterkte, en daarna alle aanzetten
(ook ongestemde slagen) met hun afstand. Voor geneuriede clips van Jordi."""
import sys
import numpy as np
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import neurie as N
NM = 'C C# D D# E F F# G G# A A# B'.split()


def toon(x, i, w):
    s = x[i:i + w]
    rms = np.sqrt((s ** 2).mean())
    h = np.hanning(len(s))
    s = (s - s.mean()) * h
    r = np.fft.irfft(abs(np.fft.rfft(s, 4096)) ** 2)[:260]
    q = np.fft.irfft(abs(np.fft.rfft(h, 4096)) ** 2)[:260]
    r = r / q / (r[0] / q[0] + 1e-12)
    c = r[32:]
    pk = [k for k in range(1, len(c) - 1) if c[k] > c[k - 1] and c[k] >= c[k + 1] and c[k] > .88 * c.max()]
    if not pk or c.max() < .5 or rms < .012:
        return None, rms
    return 69 + 12 * np.log2(16000 / (pk[0] + 32) / 440), rms


def main(f, a=0, b=1e9):
    x = N.lees(f)
    b = min(b, len(x) / 16000)
    cur, S = [], []
    for i in range(int(a * 16000), int(b * 16000) - 960, 320):
        p, r = toon(x, i, 960)
        if p is not None and cur and abs(p - np.median([c[1] for c in cur[-5:]])) < .8:
            cur.append((i / 16000, p, r))
            continue
        if len(cur) >= 3:
            S.append(cur)
        cur = [(i / 16000, p, r)] if p is not None else []
    if len(cur) >= 3:
        S.append(cur)
    print(f, 'lengte %.2f' % (len(x) / 16000))
    for s in S:
        m = np.median([c[1] for c in s])
        print('%.2f +%.2f %.1f %s r%.0f' % (s[0][0], s[-1][0] - s[0][0] + .04, m, NM[round(m) % 12], 100 * max(c[2] for c in s)), end=' | ')
    h, n = 80, 320
    X = np.array([np.log1p(50 * abs(np.fft.rfft(x[i:i + n] * np.hanning(n), 512))) for i in range(0, len(x) - n, h)])
    fl = np.maximum(0, X[2:] - X[:-2])[:, 6:].sum(1)
    t = np.arange(len(fl)) * h / 16000 + .015
    print('\naanzetten:', end=' ')
    pr = None
    for i in range(6, len(fl) - 6):
        if a < t[i] < b and fl[i] == fl[i - 6:i + 7].max() and fl[i] > 1.6 * fl[max(0, i - 60):i + 60].mean() and np.sqrt((x[i * h:i * h + 960] ** 2).mean()) > .02:
            p, r = toon(x, int((t[i] + .03) * 16000), 960)
            print('%.2f%s %s r%.0f' % (t[i], '' if pr is None else '(+%d)' % (1000 * (t[i] - pr)), '--' if p is None else '%.1f' % p, 100 * r), end=' | ')
            pr = t[i]
    print('\n')


main(sys.argv[1], *map(float, sys.argv[2:4]))
