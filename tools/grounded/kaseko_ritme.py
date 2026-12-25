"""kaseko_ritme.py [naam ...]: ritmeproefjes voor Switi Moksi City (kaseko), zonder melodie. Draaien vanuit de repo-root; uitvoer docs/concept/muziek/kaseko/<naam>.mp3.
Een maat = 16 stappen. Opbouw per clip: 4 maten slagwerk, 4 maten + bas, 4 maten + gitaar, slotklap.
Snare: X accent, x gewoon, - zacht, r = roffeltje (twee snelle zachte slagen binnen de stap), . stil. Regels per 2 maten mogen als lijst."""
import os, subprocess, sys
sys.path.insert(0, 'tools/grounded')
import numpy as np
import genre_clips as g
SR = g.SR
g.TON['fen'] = (['fu/fu_dada_fender_59_h0', 'fu/fu_dada_fender_71_h0'], 65); g.PLUK.append('fen')
g.SL.update(sn=('fu/fu_caixa', .5), sk=('fu/fu_surdo', .85), skd=('fu/fu_tumba', .4), bek=('fu/fu_dembow_hat_open', .28), hh=('fu/fu_dembow_hat', .3), open=('fu/fu_dembow_hat_open', .28))
AK = {'F': (5, (0, 4, 7)), 'Bb': (10, (0, 4, 7)), 'C': (0, (0, 4, 7))}
W = dict(X=1., x=.62); W['-'] = .3
# bas: (stap, interval, duur in stappen); gitaar: stappen met korte akkoordslag
P = {
 '1_roffel': dict(bpm=138, ch='F F C F', uitleg='roffelende snare voorop, skratji houdt de tweekwartsmaat',
   sn=['X-rxX-rx-rX-xrX-', 'X-rxX-rx-rX-Xrxr'], sk=['X..x..X.X..x..X.', 'X..x..X.X.x.X.X.'], bek='..x...x...x...x.', shk='x-xxx-xxx-xxx-xx',
   bas=[[(0, 0, 3), (3, 7, 3), (6, 12, 2), (8, 7, 3), (11, 4, 3), (14, 7, 2)]], git='..X..x..X.X..x..', ins='bass'),
 '2_vrije_skratji': dict(bpm=138, ch='F F C F', uitleg='snare rolt gelijkmatig door, skratji praat ertussendoor (zoals bebop)',
   sn=['x-X--xr-X--X-r--', 'x-X--xr-X-rrX-X-'], sk=['X.....X...XX....', '...X..X.....X.X.', 'X.....X...XX....', '..XX..X.X..X.XX.'], bek='x...x.x.x...x.x.', shk='x-x-x-x-x-x-x-x-',
   bas=[[(0, 0, 4), (6, 7, 2), (8, 12, 3), (11, 9, 3), (14, 7, 2)], [(0, 0, 3), (3, 4, 3), (6, 7, 2), (10, 9, 2), (12, 7, 2), (14, 4, 2)]], git='...X..X....X..X.', ins='bass'),
 '3_bigi_poku': dict(bpm=116, ch='F Bb C F', uitleg='ouder en gemoedelijker: fanfare met tuba',
   sn=['X--xrrX-x--xX-r-', 'X--xrrX-xrrrX-X-'], sk=['X.....x.X...x...', 'X.....x.X.x.X...'], bek='....x.......x...', shk='................',
   bas=[[(0, 0, 3), (4, 7, 2), (6, 7, 2), (8, 0, 3), (12, 7, 3)]], git='....X.x.....X.x.', ins='tuba'),
 '4_feest': dict(bpm=150, ch='F Bb C F', uitleg='moderner en sneller: bas loopt door, gitaar tikt mee',
   sn=['--Xr-xX-r-X--X-r', '--Xr-xX-r-X-XrXr'], sk=['X..X..X.X..X..X.', 'X..X..X.X.XX.XX.'], bek='x.x.x.x.x.x.x.x.', shk='-xx--xx--xx--xx-',
   bas=[[(0, 0, 2), (3, 0, 2), (6, 7, 2), (8, 9, 2), (10, 12, 1), (11, 12, 2), (14, 7, 2)]], git='.xX..xX..xX..xX.', ins='bass'),
}
# Ronde 2 (Jordi over ronde 1: te veel drumstel en voettrom, te weinig handpercussie). hand = lagen met handtrommels; mix = dB t.o.v. de open conga.
KAW = dict(claves='X.xX.xX.X.xX.xX.', cong='..X...XX..X...XX', slap='....X..-....X..-', tumba='X.....x.X..x....', boH='x-x--x-xx-x--x-x', boL='...X......X..X..', shk='xx-xxx-xxx-xxx-x')  # kawina-clip 09, letterlijk (goedgekeurd: niet wijzigen)
_b4, _g4 = P['4_feest']['bas'], P['4_feest']['git']
R2 = {
 '5_kawina_kaseko': dict(bpm=138, uitleg='precies de percussie van de kawina-clip, met bas en gitaar van kaseko; geen voettrom, geen snare', hand=KAW, mix={}),
 '6_handen_en_roffel': dict(bpm=144, uitleg='clip 4 met handen: conga en bongo voorop, snare zacht erachter, geen voettrom',
   hand=dict(cong=['X..X..XX..X..XX.', 'X..X..XX..X.XXXX'], slap='..X..-..X...-..X', tumba=['......x.X.......', '......x.X..X....'], boH='x-xx-xx-x-xx-xx-', boL='.....X.....X....', shk='-xx--xx--xx--xx-', sn=P['4_feest']['sn']), mix=dict(sn=-9)),
 '7_vraag_antwoord': dict(bpm=134, uitleg='bongo roept, conga antwoordt; een enkele zachte skratji-slag per maat',
   hand=dict(boH=['XxX.XxX.........', 'XxX.XX.X........'], boL=['...X...X........', '...X..X.........'], cong=['........X.XX.XX.', '........XX.XX.XX'], slap='....-...-X..X..X', tumba='X.........X.....', claves='X..X..X...X.X...', shk='x-xxx-xxx-xxx-xx', sk='........X.......'), mix=dict(sk=-6, claves=-9)),
 '8_alles_met_handen': dict(bpm=150, uitleg='tempo van clip 4, volste versie: drie conga-tonen, bongo, claves, maracas en korte snareroffels aan het eind van een zin',
   hand=dict(cong=['X.xX..X.X.xX..XX', 'X.xX..X.XX.XX.XX'], slap=['..X...X...X..X..', '..X...X....X..X.'], tumba=['....X..X....X...', '....X..X..X..X..'], boH='xx-xx-xxxx-xx-xx', boL='..X..X....X..X..', claves='X..X..X...X.X...', shk='-xx--xx--xx--xx-', sn=['................', '............xrrX']), mix=dict(sn=-6, claves=-10)),
}

def bouw2(naam):
    x = R2[naam]; q = 60 / x['bpm'] / 4; rng = np.random.default_rng(5); ch = 'F Bb C F'.split(); n = 12; N = int((n * 16 * q + 1.6) * SR); st = {}
    pan = dict(cong=-.3, slap=-.3, tumba=-.15, boH=.4, boL=.4, claves=.2, shk=-.5, sn=.1, sk=0)
    def zet(s, ins, t, m, d, v, p=0.):
        y = g.note(ins, m, d, v); k = int(max(0, t) * SR); y = y[:N - k]; L = st.setdefault(s, np.zeros((2, N)))
        L[0, k:k + len(y)] += y * (1 - p) ** .5; L[1, k:k + len(y)] += y * (1 + p) ** .5
    for b in range(n):
        r, iv = AK[ch[b % 4]]; t0 = b * 16 * q
        for k, pt in x['hand'].items():
            pt = pt if isinstance(pt, list) else [pt]; pa = pt[b % len(pt)]; assert len(pa) == 16, (naam, k, len(pa))
            for i, z in enumerate(pa):
                if z == '.': continue
                t = t0 + i * q + rng.normal(0, .004)
                if z == 'r':
                    for j in (0, 1): zet(k, k, t + j * q / 2, 60, .1, .35 + .08 * j, pan[k])
                else: zet(k, k, t, 60, .1, W[z] * rng.uniform(.88, 1.06), pan[k])
        if b < 2: continue                              # 2 maten alleen handen, dan bas en gitaar
        rt = next(m for m in range(29, 41) if m % 12 == r)
        for s, i, d in _b4[0]: zet('bas', 'bass', t0 + s * q, rt + i, d * q * .85, .9)
        v = [m for m in range(60, 72) if (m - r) % 12 in iv]
        for i, z in enumerate(_g4):
            if z != '.':
                for j, m in enumerate(v): zet('git', 'fen', t0 + i * q + j * .006, m, q * .8, .42 * W[z], .25)
    e = n * 16 * q
    for k in ('cong', 'tumba', 'slap'): zet(k, k, e, 60, .1, 1., pan[k])
    zet('bas', 'bass', e, 29, q * 3, .9)
    for m in (60, 65, 69): zet('git', 'fen', e, m, q * 3, .4, .25)
    doel = dict(cong=0, slap=-3, tumba=0, boH=-4, boL=-2, claves=-8, shk=-11, sn=-8, sk=-6, bas=-1, git=-4); doel.update(x['mix'])
    W_ = np.zeros((2, N)); rms = lambda L: np.sqrt((L[:, np.abs(L).max(0) > 1e-4] ** 2).mean()); ref = rms(st['cong'])
    for k, L in st.items(): W_ += L * ref / rms(L) * 10 ** (doel[k] / 20)
    for dl, gn in ((.023, .12), (.041, .09), (.067, .06)):
        k = int(dl * SR); W_[0, k:] += W_[1, :-k] * gn; W_[1, k:] += W_[0, :-k] * gn
    W_ *= .89 / abs(W_).max()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '160k', f'docs/concept/muziek/kaseko/{naam}.mp3'], input=(W_.T * 32767).astype('<i2').tobytes(), check=True)
    print(naam, f"{N / SR:.1f}s, bas en gitaar vanaf {2 * 16 * q:.1f}s |", x['uitleg'])

PAN = dict(sn=-.12, sk=0, bek=.3, shk=-.4)

def bouw(naam):
    x = P[naam]; q = 60 / x['bpm'] / 4; rng = np.random.default_rng(3); ch = x['ch'].split(); n = 12
    N = int((n * 16 * q + 1.6) * SR); st = {}
    def zet(s, ins, t, m, d, v, pan=0.):
        y = g.note(ins, m, d, v); k = int(max(0, t) * SR); y = y[:N - k]; L = st.setdefault(s, np.zeros((2, N)))
        L[0, k:k + len(y)] += y * (1 - pan) ** .5; L[1, k:k + len(y)] += y * (1 + pan) ** .5
    for b in range(n):
        c = ch[b % len(ch)]; r, iv = AK[c]; t0 = b * 16 * q
        for k in ('sn', 'sk', 'bek', 'shk'):
            if k == 'shk' and b < 8: continue
            pt = x[k] if isinstance(x[k], list) else [x[k]]; pa = pt[b % len(pt)]; assert len(pa) == 16, (naam, k, len(pa))
            for i, z in enumerate(pa):
                if z == '.': continue
                t = t0 + i * q + (0 if k == 'sk' else rng.normal(0, .0025))
                if z == 'r':
                    for j in range(2): zet(k, k, t + j * q / 2, 60, .1, .32 + .08 * j, PAN[k])
                else: zet(k, k, t, 60, .1, W[z] * rng.uniform(.93, 1.05), PAN[k])
        if b >= 4:
            lo = 29 if x['ins'] == 'bass' else 34; rt = next(m for m in range(lo, lo + 12) if m % 12 == r)
            for s, i, d in x['bas'][b % len(x['bas'])]: zet('bas', x['ins'], t0 + s * q, rt + i, d * q * .85, .9)
        if b >= 8:
            v = [m for m in range(60, 72) if (m - r) % 12 in iv]
            for i, z in enumerate(x['git']):
                if z != '.':
                    for j, m in enumerate(v): zet('git', 'fen', t0 + i * q + j * .006, m, q * .8, .42 * W[z], .35)
    e = n * 16 * q
    for k in ('sn', 'sk'): zet(k, k, e, 60, .1, 1., PAN[k])
    zet('slot', 'crash', e, 60, .1, .7); zet('bas', x['ins'], e, 29 if x['ins'] == 'bass' else 41, q * 3, .9)
    for m in (60, 65, 69): zet('git', 'fen', e, m, q * 3, .4, .35)
    # balans: RMS per laag t.o.v. de skratji (dB), gemeten waar de laag speelt
    doel = dict(sk=0, sn=2, bek=-9, shk=-11, bas=0, git=-3, slot=-7); W_ = np.zeros((2, N)); ref = None
    for k in ('sk', 'sn', 'bek', 'shk', 'bas', 'git', 'slot'):
        L = st.get(k)
        if L is None: continue
        a = np.abs(L).max(0) > 1e-4; r_ = np.sqrt((L[:, a] ** 2).mean()); ref = ref or r_; W_ += L * ref / r_ * 10 ** (doel[k] / 20)
    for dl, gn in ((.023, .12), (.041, .09), (.067, .06)):
        k = int(dl * SR); W_[0, k:] += W_[1, :-k] * gn; W_[1, k:] += W_[0, :-k] * gn
    W_ *= .89 / abs(W_).max(); os.makedirs('docs/concept/muziek/kaseko', exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '160k', f'docs/concept/muziek/kaseko/{naam}.mp3'], input=(W_.T * 32767).astype('<i2').tobytes(), check=True)
    print(naam, f"{N / SR:.1f}s bas vanaf {4 * 16 * q:.1f}s, gitaar vanaf {8 * 16 * q:.1f}s |", x['uitleg'])
if __name__ == '__main__':
    for k in sys.argv[1:] or [*P, *R2]: (bouw if k in P else bouw2)(k)
