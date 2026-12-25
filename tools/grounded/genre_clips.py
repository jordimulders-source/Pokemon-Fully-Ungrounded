"""genre_clips.py [naam ...]: korte genreclips (eigen melodieën) direct uit de samples van de repo, zonder ROM. Uitvoer: genre_clips/<naam>.mp3.
Maten staan in stappen (S per maat, Q per kwart). Drums: X hard, x middel, - zacht. Controleert maatlengte, lange noten buiten het akkoord en de
verhouding melodie/rest. Nodig: numpy, librosa (stemming van vanilla-samples), ffmpeg."""
import os, struct, subprocess, sys
import numpy as np
import librosa

D = 'sound/direct_sound_samples/'; SR = 32000; NT = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def load(f):
    b = open(D + f + '.wav', 'rb').read(); i = 12; key = 60; lp = None
    while i < len(b) - 8:
        k, l = b[i:i + 4], struct.unpack('<I', b[i + 4:i + 8])[0]
        if k == b'fmt ': sr = struct.unpack('<I', b[i + 12:i + 16])[0]
        if k == b'data': d = (np.frombuffer(b[i + 8:i + 8 + l], np.uint8).astype(float) - 128) / 128
        if k == b'smpl':
            v = struct.unpack('<9I', b[i + 8:i + 44]); key = v[3]
            if v[7]: lp = struct.unpack('<6I', b[i + 44:i + 68])[2:4]
        i += 8 + l + l % 2
    return d, sr, key, lp


V, FU = 'sc88pro_', 'fu/fu_'
TON = dict(acc=([FU + 'accordion_60', FU + 'accordion_72'], 66), nylon=([FU + 'nylon_52', FU + 'nylon_64'], 58), solo=([FU + 'nylonsolo'], 0),
           charango=([FU + 'charango_64', FU + 'charango_76'], 70), tromb=([FU + 'trombone_55', FU + 'trombone_67'], 61), marimba=([FU + 'marimba'], 0),
           trumpet=([V + 'trumpet_60', V + 'trumpet_72'], 70), strings=([V + 'string_ensemble_60', V + 'string_ensemble_72'], 68),
           piano=([V + 'piano1_48', V + 'piano1_60', V + 'piano1_72'], 56), harp=([V + 'harp'], 0), bass=([V + 'fingered_bass'], 0), tuba=([V + 'tuba_39', V + 'tuba_51'], 45),
           bell=([V + 'tubular_bell'], 0), accv=([V + 'accordion'], 0), ver=([V + 'trumpet_60', V + 'trumpet_72'], 70), sbas=([V + 'synth_bass'], 0), organ=([V + 'organ2'], 0), whistle=(['sd90_classical_whistle'], 0), drive=(['sd90_classical_overdrive_guitar'], 0))
PLUK = 'nylon solo charango marimba piano harp bass bell'.split()
SL = dict(kick=(V + 'rnd_kick', .8), snare=(V + 'rnd_snare', .5), osnare=(V + 'orchestra_snare', .5), caixa=(FU + 'caixa', .45), hat=(FU + 'dembow_hat', .3), crash=(V + 'orchestra_cymbal_crash', .35),
          cow=('sd90_cowbell', .25), tri=('sd90_open_triangle', .28), shk=(FU + 'shaker', .4), guiL=(FU + 'guiro_long', .35), gui=(FU + 'guiro_short', .32), claves=(FU + 'claves', .28),
          cong=(FU + 'conga_open', .45), slap=(FU + 'conga_slap', .4), tumba=(FU + 'tumba', .5), boH=(FU + 'bongo_hi', .4), boL=(FU + 'bongo_lo', .45), bombo=(FU + 'schoon_bombo', .65), aro=(FU + 'schoon_bombo_aro', .4),
          cajB=(FU + 'cajon_bass', .7), cajS=(FU + 'cajon_slap', .45), surdo=(FU + 'surdo', .7), tamb=(FU + 'tamborim', .35), ago=(FU + 'agogo_hi', .25), agoL=(FU + 'agogo_lo', .28), taiko=(V + 'taiko', .7), timp=(V + 'timpani', .6),
          tambourine=(V + 'tambourine', .3), clap=(V + 'tr909_hand_clap', .4), cuica=(FU + 'cuica', .3))
C = {}; K = {}


def p(s): return 12 * (int(s[-1]) + 1) + NT[s[0]] + ('#' in s) - ('b' in s[1:])


def smp(f):
    if f not in C:
        d, sr, key, lp = load(f)
        x = d
        if lp:
            a, b = lp; x = np.concatenate([d[:b]] + [d[a:b]] * int(1 + sr * .6 / max(1, b - a)))
        x = x[:int(sr * .7)]; x = np.pad(x, 2048)
        y = librosa.yin(x, fmin=45, fmax=min(1500, sr / 2.2), sr=sr, frame_length=2048)
        u = librosa.hz_to_midi(y[6:max(8, len(y) // 2)]); true = float(np.median(u))
        n0 = d[int(.02 * sr):int(.27 * sr)].std()
        C[f] = (d, sr, true, lp, .16 / max(n0, .02)); K[f] = (key, round(true, 2))
    return C[f]


def snaar(m, sec, hel=.5, trem=0):
    """Karplus-Strong: stalen snaar; hel < .5 = feller, trem = tremolo (surf)."""
    f = 440 * 2 ** ((m - 69) / 12); per = SR / f; n = int((sec + .2) * SR); P = int(per - hel); fr = per - hel - P
    b = np.random.default_rng(int(m * 100)).uniform(-1, 1, P + 2); b = b - np.roll(b, P // 5); y = np.zeros(n + P + 2); y[:P + 2] = b
    c0, c1, c2 = (1 - hel) * (1 - fr), (1 - hel) * fr + hel * (1 - fr), hel * fr
    i = P + 2
    while i < len(y):                                   # per periode in een keer
        j = min(len(y), i + P); a = np.arange(i, j)
        y[i:j] = .997 * (c0 * y[a - P] + c1 * y[a - P - 1] + c2 * y[a - P - 2]); i = j
    y = y[P + 2:][:n]; t = np.arange(n) / SR; e = np.ones(n); k = int(sec * SR); e[k:] = np.exp(-np.arange(n - k) / (.05 * SR))
    if trem: e *= 1 - trem * (.5 + .5 * np.sin(2 * np.pi * 8 * t))
    return y * e * .16 / max(y[:SR // 4].std(), 1e-6)


CA = {}


def note(ins, m, sec, vol):
    if ins in SL:
        f, g = SL[ins]
        if ('d', f) not in CA: d, sr, _, _ = load(f); CA['d', f] = np.interp(np.arange(int(len(d) * SR / sr)) * sr / SR, np.arange(len(d)), d)
        return CA['d', f] * vol * g
    q = (ins, m, round(sec, 3))
    if q not in CA:
        if ins == 'req':                                # requinto met chorus: drie licht ontstemde snaren
            CA[q] = (snaar(m, sec, .33) + .6 * snaar(m + .07, sec, .33) + .6 * snaar(m - .07, sec, .33)) * .6
        elif ins in ('steel', 'surf', 'twang'):
            CA[q] = snaar(m, sec, .5 if ins == 'steel' else .4, dict(steel=0, surf=.35, twang=.12)[ins])
        else:
            fs, sp = TON[ins]; f = fs[0] if len(fs) == 1 or m < sp else (fs[2] if len(fs) > 2 and m >= sp + 12 else fs[1])
            d, sr, key, lp, g = smp(f); r = 2 ** ((m - key) / 12) * sr / SR; rel = .15 if ins in PLUK else .07
            n = int((sec + rel) * SR); x = np.arange(n) * r
            if lp: a, b = lp; x = np.where(x > b, a + (x - a) % (b - a), x)
            y = np.interp(x, np.arange(len(d)), d, right=0); e = np.ones(n); k = int(sec * SR); e[k:] = np.exp(-np.arange(n - k) / (rel * SR / 4))
            u = 48 if ins != 'strings' else 900; e[:u] *= np.linspace(0, 1, u)
            if lp and ins in PLUK: e *= np.exp(-np.arange(n) / SR * 1.6)
            y = y * e * g
            if ins == 'ver':                            # trompet in de verte: zachte inzet, hoog eraf
                u = min(n, 2600); y[:u] *= np.linspace(0, 1, u); w = np.hanning(33); y = np.convolve(y, w / w.sum(), 'same')
            CA[q] = y
    return CA[q] * vol


def chord(c):
    r = NT[c[0]] + ('#' in c) - ('b' in c[1:]); q = c[1:].replace('#', '').replace('b', '')
    return r % 12, dict([('', (0, 4, 7)), ('m', (0, 3, 7)), ('7', (0, 4, 10)), ('m7', (0, 3, 10))])[q], {(r + i) % 12 for i in dict([('', (0, 4, 7)), ('m', (0, 3, 7)), ('7', (0, 4, 7, 10)), ('m7', (0, 3, 7, 10))])[q]}


def voi(c, lo): r, _, pc = chord(c); return [m for m in range(lo, lo + 12) if m % 12 in pc]


def mel(s, S, naam):
    o = []; bars = [b for b in s.split('|') if b.strip()]
    for i, b in enumerate(bars):
        t = 0
        for w in b.split():
            n, d = w.split(':'); d = float(d)
            if n != 'r': o.append((i * S + t, d, p(n)))
            t += d
        assert abs(t - S) < 1e-6, (naam, 'maat', i + 1, t, S)
    return o, len(bars)


def bouw(naam, x):
    S, Q = x['S'], x['Q']; q = 60 / x['bpm'] / Q; ch = x['ch'].split(); intro = x.get('intro', 1); n = len(ch); ev = []; ld = []; off = []
    delen = x['delen']; tot = intro + n * len(delen)
    for b in range(tot):
        c = ch[(b - intro) % n] if b >= intro else ch[0]; t0 = b * S; r = chord(c)[0]; deel = (b - intro) // n if b >= intro else -1
        dr = x['dr'] if not (b == tot - 1 and x.get('fill')) else x['fill']
        for k, pat in dr.items():
            pats = pat if isinstance(pat, list) else [pat]; pa = pats[b % len(pats)]; assert len(pa) == S, (naam, k, len(pa))
            for i, z in enumerate(pa):
                if z != '.': ev.append((t0 + i, 1, k, 60, dict(X=1, x=.7)[z] if z != '-' else .4, {'hat': .3, 'shk': .35, 'cow': -.4, 'gui': .35, 'guiL': .35, 'tri': .4}.get(k, -.1)))
        ins, lo, pb, v = x['bas']; rt = next(m for m in range(lo, lo + 12) if m % 12 == r); pbs = pb if isinstance(pb[0], list) else [pb]
        tr = chord(c)[1][1]
        for s, i, d in pbs[b % len(pbs)]: ev.append((t0 + s, d, ins, rt + (tr if i == 3 else i), v, 0))
        for ins, lo, pat, d, v in x.get('comp', []):
            pats = pat if isinstance(pat, list) else [pat]; pa = pats[b % len(pats)]; assert len(pa) == S, (naam, ins, len(pa))
            for i, z in enumerate(pa):
                if z != '.':
                    for j, m in enumerate(voi(c, lo)): ev.append((t0 + i + j * .012 * 1 / q * (ins in PLUK + ['steel']), d, ins, m, v * dict(X=1, x=.7)[z] if z != '-' else v * .4, .35))
        for ins, lo, pat, d, v in x.get('arp', []):
            assert len(pat) == S, (naam, 'arp', len(pat)); u = voi(c, lo); u = u + [m + 12 for m in u]
            for i, z in enumerate(pat):
                if z != '.': ev.append((t0 + i, d, ins, u[int(z)], v, -.35))
    for k, lagen in enumerate(delen):
        for ins, s, v, stem, okt in lagen:
            m, nb = mel(s, S, naam); assert nb <= n and n % nb == 0, (naam, nb, n)
            for h in range(n // nb):
                for t, d, z in m:
                    t2 = (intro + k * n + h * nb) * S + t; c = ch[int(t2 / S - intro) % n]; pc = chord(c)[2]
                    if stem == 'mel' or stem == 'duo':
                        if d * q > .55 and z % 12 not in pc: off.append((k, round(t2 / S, 1), z, c))
                        ld.append((t2, d * .93, ins, z + okt, v, -.08))
                    else: ev.append((t2, d * .93, ins, z + okt, v, .3))
                    if stem == 'duo':
                        w = next((i for i in (3, 4, 5, 6, 7, 8, 9) if (z - i) % 12 in pc), 12); ld.append((t2, d * .93, ins, z - w + okt, v * .6, .2))
    e = tot * S; r = voi(ch[-1] if x.get('slot') is None else x['slot'], x['bas'][1])[0]; sl = x.get('slot') or ch[0]
    ev.append((e, S / 2, x['bas'][0], next(m for m in range(x['bas'][1], x['bas'][1] + 12) if m % 12 == chord(sl)[0]), x['bas'][3], 0))
    for ins, lo, *_ in (x.get('comp', []) + x.get('arp', []))[:1]:
        for m in voi(sl, lo): ev.append((e, S / 2, ins, m, .5, .2))
    N = int(((e + S) * q + 1.2) * SR)

    def mix(E, L=None):
        L = np.zeros((2, N))
        for t, d, i, m, v, pan in E:
            y = note(i, m, d * q, v); k = int(t * q * SR); y = y[:N - k]; L[0, k:k + len(y)] += y * (1 - pan) ** .5; L[1, k:k + len(y)] += y * (1 + pan) ** .5
        return L
    A, B = mix(ld), mix(ev); db = 20 * np.log10(A[:, int(intro * S * q * SR):].std() / B[:, int(intro * S * q * SR):].std())
    doel = x.get('db', -1); g = 10 ** ((doel - db) / 20); L = A * g + B; W = L.copy(); gl = x.get('galm', 1)
    for dl, gn in ((.029, .15), (.047, .12), (.083, .1), (.127, .08), (.191, .05), (.287, .03)):
        k = int(dl * SR); W[0, k:] += L[1, :-k] * gn * gl; W[1, k:] += L[0, :-k] * gn * gl
    f = int(.9 * SR); W[:, -f:] *= np.linspace(1, 0, f); W *= .89 / abs(W).max(); os.makedirs('genre_clips', exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '128k', f'genre_clips/{naam}.mp3'],
                   input=(W.T * 32767).astype('<i2').tobytes(), check=True)
    print(f'{naam:18} {N / SR:5.1f}s  melodie was {db:5.1f} dB, nu {doel}; buiten akkoord: {off}')


from genre_clips_data import G  # noqa: E402

if __name__ == '__main__':
    kies = sys.argv[1:] or list(G)
    for n in kies: bouw(n, G[n])
    print('stemming (sleutel, gemeten):', K)
