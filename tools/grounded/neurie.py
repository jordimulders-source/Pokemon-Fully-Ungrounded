"""neurie.py <opname (m4a/mp3/wav/mp4)> [bpm=172] [start_s] [--fluit]: zet geneurie of getududu van Jordi om naar noten.
Toonhoogte per 10 ms (YIN), gesplitst op stiltes, nieuwe aanzetten ('tu', 'du') en toonsprongen. Print per noot: tijd, duur, toon,
afwijking in cent en plek op het raster van het nummer. Corrigeert voor vals of hoger/lager zingen (gemiddelde stemming).
De uitkomst is een schatting: altijd naast de bedoelde plek in het nummer leggen."""
import subprocess, sys
import numpy as np
SR, HOP, W = 16000, 160, 800
LO, HI = (400, 3000) if '--fluit' in sys.argv else (70, 900)       # --fluit: gefloten in plaats van geneuried
sys.argv = [a for a in sys.argv if a != '--fluit']
NM = 'C C# D D# E F F# G G# A A# B'.split()


def lees(f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).astype(float)


def yin(x, lo=LO, hi=HI):
    a, b = SR // hi, SR // lo
    f0, rms = [], []
    for s in range(0, len(x) - W - b, HOP):
        fr = x[s:s + W + b]
        rms.append(np.sqrt((fr[:W] ** 2).mean()))
        n = 2048
        c = np.fft.irfft(np.conj(np.fft.rfft(fr[:W], n)) * np.fft.rfft(fr, n), n)[:b + 1]
        e = np.concatenate([[0], np.cumsum(fr ** 2)])
        d = e[W] + (e[W:W + b + 1] - e[:b + 1]) - 2 * c
        cm = np.ones(b + 1)
        cm[1:] = d[1:] * np.arange(1, b + 1) / np.maximum(np.cumsum(d[1:]), 1e-12)
        k = next((i for i in range(a, b) if cm[i] < 0.15 and cm[i] <= cm[i + 1]), None)
        if k is None:
            f0.append(np.nan); continue
        y0, y1, y2 = cm[k - 1:k + 2]
        q = y0 - 2 * y1 + y2
        f0.append(SR / (k + (0.5 * (y0 - y2) / q if q else 0)))
    return np.array(f0), np.array(rms)


def noten(f0, rms):
    m = 69 + 12 * np.log2(f0 / 440)
    m[rms < max(rms.max() * 0.06, 1e-4)] = np.nan
    ms = np.array([np.nanmedian(m[max(0, i - 2):i + 3]) if np.isfinite(m[max(0, i - 2):i + 3]).sum() > 2 else np.nan for i in range(len(m))])
    r = np.convolve(rms, np.ones(3) / 3, 'same')
    out, cur = [], []
    def sluit():
        if len(cur) >= 6:
            v = ms[cur]; kern = v[len(v) // 5:max(len(v) - len(v) // 6, len(v) // 5 + 1)]
            out.append((cur[0] * HOP / SR, len(cur) * HOP / SR, float(np.median(kern))))
        cur.clear()
    for i in range(len(ms)):
        if np.isnan(ms[i]): sluit(); continue
        if len(cur) >= 5:
            sprong = abs(ms[i] - np.median(ms[cur[-15:]])) > 0.7 and i + 3 < len(ms) and np.nanstd(ms[i:i + 4]) < 0.35
            dal = r[max(cur[0], i - 8):i + 1].min(); aanzet = dal < 0.55 * r[i] and dal < 0.6 * r[max(cur[0], i - 14):i - 3].max(initial=0)
            if sprong or aanzet: sluit()
        cur.append(i)
    sluit()
    uit = []                # een kort stukje dat zonder stilte naar de volgende toon glijdt hoort bij die toon
    for t, d, p in out:
        if uit and uit[-1][1] < 0.1 and abs(uit[-1][0] + uit[-1][1] - t) < 0.015 and abs(uit[-1][2] - p) < 1.6:
            t0, d0, _ = uit.pop(); t, d = t0, d + d0
        uit.append((t, d, p))
    return uit


def main():
    bpm = float(sys.argv[2]) if len(sys.argv) > 2 else 172
    ns = noten(*yin(lees(sys.argv[1])))
    if not ns: sys.exit('geen toon gevonden')
    h = np.array([n[2] for n in ns]); a = np.angle(np.exp(2j * np.pi * h).mean()) / (2 * np.pi)
    t0 = float(sys.argv[3]) if len(sys.argv) > 3 else ns[0][0]
    print('stemming %+d cent, bereik %d halve tonen, %d noten' % (a * 100, round(h.max() - h.min()), len(ns)))
    z = 15 / bpm
    for t, d, p in ns:
        q = round(p - a)
        print('%6.2f s  %.2f s  %-3s %+3d cent   maat %d, zestiende %4.1f, duur %4.1f' % (
            t, d, NM[q % 12] + str(q // 12 - 1), round((p - a - q) * 100), (t - t0) / z // 16, (t - t0) / z % 16, d / z))


if __name__ == '__main__':
    main()
