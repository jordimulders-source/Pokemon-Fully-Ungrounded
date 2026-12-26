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

# Ronde 3 (Jordi over ronde 2: "nog te hard"): ritme gemeten aan Lieve Hugo, Trafassi en Sabroso (kaseko/README.md). Halve maat van 8 stappen: lage trom op 1 en 5,
# accenten op 4 en 7 (3-3-2) of 4 en 6; de rest zacht of leeg. X accent, x zacht, - fluistering. mix = dB t.o.v. de bas.
VOL3 = dict(X=1., x=.45); VOL3['-'] = .2
R3 = {
 '9_als_hugo': dict(bpm=122, ch='Bb Eb F Bb', uitleg='tempo van Lieve Hugo; conga op 1, 4 en 7, bongo fluistert',
   hand=dict(cong='X..X..x.X..X..x.', tumba='X...X...X...X...', boH='..-..-....-..-.-', shk='x.-.x.-.x.-.x.-.'), git='..x...X...x...X.', mix={}),
 '10_als_trafassi': dict(bpm=131, ch='G C D G', uitleg='tempo van Wasmasjien; zelfde ritme, iets meer drive, gitaar op de accenten',
   hand=dict(cong='X..X..x.X..X..xx', tumba='X...X...X...X...', boL='......-.......-.', boH='..-.......-..-..', shk='x-x-x-x-x-x-x-x-'), git='...X..x....X..x.', mix={}),
 '11_als_sabroso': dict(bpm=138, ch='Bb Eb F Bb', uitleg='tempo van Sabroso; accenten op 4 en 6, snare als fluistering',
   hand=dict(cong='X..X.x..X..X.x..', tumba='X...X...X...X...', sn='---x-x---.-x-x--', shk='x.x.x.x.x.x.x.x.'), git='..X...X...X...X.', mix=dict(sn=-17)),
 '12_restaurant': dict(bpm=122, ch='Bb Eb F Bb', uitleg='zo min mogelijk: alleen een conga en maracas onder gitaar en bas',
   hand=dict(cong='x..X..-.x..X..-.', tumba='x...x...x...x...', shk='x.-.x.-.x.-.x.-.'), git='..x...X...x..xX.', mix=dict(cong=-10, tumba=-9)),
 '13_als_sabakoe': dict(bpm=121, ch='Bb Eb F Bb', uitleg='tempo van Moi Misie; patroon over een dubbele maat: eerst vraag (1, 4, 6), dan antwoord met een accent vlak na de laatste tel',
   hand=dict(cong='X..X.x..X....X..', tumba='X...x...X...x...', boH='..-...-...-..x-.', shk='x.-.x.-.x.-.x.-.'), git='..x...X...x...X.', mix={}),
}
# Highlife-gitaar (idee Jordi: "een gitaar die ik ook in west afrikaanse muziek tegenkom"): tok = getokkelde lijn per maat, cijfer = trede op de vijftoonsladder van het akkoord.
R3['14_highlife_een_gitaar'] = dict(R3['13_als_sabakoe'], uitleg='clip 13 met een getokkelde highlife-gitaar', tok=[['5..34.2.5..34.3.', '6..45.3.4.32.3..']])
R3['15_highlife_twee_gitaren'] = dict(R3['9_als_hugo'], uitleg='clip 9 met twee gitaren die in elkaar grijpen', tok=[['5..3.5..6..5.3..', '5..3.5..4..3.2..'], ['.2..3...2..3...2', '..3..2.3..2..3.2']])
# Ronde 4: hi = hoge gitaar in tertsen, lo = lage gitaar die het akkoord breekt; cijfer = trap van de toonladder geteld vanaf de grondtoon van het akkoord (0-9), snaren klinken door, helder.
# Zelfde noten, twee klanken: 'fen' (opname) of 'req' (berekende snaar met chorus).
HL_H = dict(hi=['4..45.4.2.4..2..', '4..45.7..5.4.2..', '7..75.4.5..4.2..', '4..42.0.2..2....'], lo=['0..2.4.20..2.4.2', '0..2.4.20.2.4.2.'])
HL_T = dict(hi=['4.42.4.45.4.2.4.', '4.42.4.57.5.4.2.', '7.75.4.57.5.4.5.', '4.42.0.24...2...'], lo=['..4.2.4...4.2.42', '..4.2.4..24.2.4.'])
for nm, basis, hl, kl in (('16_hugo_highlife_fender', '9_als_hugo', HL_H, 'fen'), ('17_hugo_highlife_snaar', '9_als_hugo', HL_H, 'req'), ('18_trafassi_highlife_fender', '10_als_trafassi', HL_T, 'fen'), ('19_trafassi_highlife_snaar', '10_als_trafassi', HL_T, 'req')):
    R3[nm] = dict(R3[basis], hl=hl, klank=kl, uitleg='highlife in tertsen met tweede gitaar, klank ' + kl, mix=dict(git=-12, org=-12, hi=1, lo=-4))
for nm, van in (('20_alleen_gitaren_fender', '16_hugo_highlife_fender'), ('21_alleen_gitaren_snaar', '17_hugo_highlife_snaar')): R3[nm] = dict(R3[van], solo=1, uitleg='alleen de twee gitaren van ' + van[:2])
# Ronde 5: zelfde noten als ronde 4, klank uit de volledige FreePats-sets.
for nm, van, kl in (('22_alleen_fender_echt', '20_alleen_gitaren_fender', 'fender'), ('23_alleen_jazzgitaar', '20_alleen_gitaren_fender', 'jazz'), ('24_alleen_spaanse_gitaar', '20_alleen_gitaren_fender', 'spaans'),
                    ('25_hugo_fender_echt', '16_hugo_highlife_fender', 'fender'), ('26_trafassi_fender_echt', '18_trafassi_highlife_fender', 'fender')):
    R3[nm] = dict(R3[van], klank=kl, uitleg='opnames van FreePats: ' + kl)
# Ronde 6, naar het highlife-voorbeeld van Jordi: warmere klank; 'los' = vooral enkele, herhaalde noten (cijfer), letter a-h = trap 0-7 met een tweede stem. Eigen lijntjes.
L6_H = dict(hi=['e.44e.5442.4.22.', 'e.44f.7754.4.42.', 'h.77f.5544.5.42.', 'e.44c.2210.0....'], lo=['..0.2...4.2.0...', '..0.2...4...2.0.'])
L6_T = dict(hi=['.44e.442.44e.54.', '.44e.577.54f.44.', '.77h.755.44f.54.', '.44e.422.10c.0..'], lo=['0...4.2.0...4.2.', '0...4.2.0..2..4.'])
R3['27_alleen_fender_warm'] = dict(R3['22_alleen_fender_echt'], warm=1, uitleg='noten van 22, klank naar het voorbeeld')
R3['28_alleen_fender_warm_los'] = dict(R3['27_alleen_fender_warm'], los=1, hl=L6_H, uitleg='klank en speelwijze naar het voorbeeld'); R3['28_alleen_fender_warm_los']['mix'] = dict(git=-12, org=-12, hi=1, lo=-8)
R3['29_hugo_warm_los'] = dict(R3['28_alleen_fender_warm_los'], solo=0, uitleg='28 op clip 9')
R3['30_trafassi_warm_los'] = dict(R3['26_trafassi_fender_echt'], warm=1, los=1, hl=L6_T, mix=dict(git=-12, org=-12, hi=1, lo=-8), uitleg='zelfde aanpak op clip 10')
AK.update({'Eb': (3, (0, 4, 7)), 'G': (7, (0, 4, 7)), 'D': (2, (0, 4, 7))})

def zacht(y, ms, hz):
    n = int(ms * SR / 1000); y = y.copy(); y[:n] *= np.linspace(0, 1, n) ** 1.5      # ronde inzet
    F = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / SR); return np.fft.irfft(F / np.sqrt(1 + (f / hz) ** 4), len(y))

# Volledige FreePats-gitaren (CC0, github.com/freepats/<map>, klonen naar $FREEPATS): elke toon uit de dichtstbijzijnde opname, elke aanslag een andere, geen filter.
FP = os.environ.get('FREEPATS', '/home/user/freepats'); LIJST = {}; RUW = {}
SETS = dict(fender='electric-guitar-fsbs-clean/samples/bridge', jazz='electric-guitar-fsbs-jazz/samples/bridge', spaans='spanish-classical-guitar/samples')
def opname(kl, m, sec, soft, rng):
    import re
    if kl not in LIJST:
        L = LIJST[kl] = {}
        for f in sorted(os.listdir(os.path.join(FP, SETS[kl]))):
            z = re.match(r'([A-G]#?)(\d)(_s\d)?(_soft)?(_\d+)?\.flac$', f)
            if z: L.setdefault(bool(z[4]), {}).setdefault(12 * int(z[2]) + 12 + 'C C# D D# E F F# G G# A A# B'.split().index(z[1]), []).append(f)
    L = LIJST[kl]; dicht = lambda t: min(t, key=lambda k: abs(k - m)); k = dicht(L[False]); fs = L[False][k]
    if soft and True in L and abs(dicht(L[True]) - m) <= 3: k = dicht(L[True]); fs = L[True][k]
    f = fs[rng.integers(len(fs))]
    if (kl, f) not in RUW:
        d = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-t', '4', '-i', os.path.join(FP, SETS[kl], f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
        i = np.argmax(abs(d) > .04 * abs(d).max()); d = d[max(0, i - int(.002 * SR)):]; RUW[kl, f] = d / np.sqrt((d[:int(.17 * SR)] ** 2).mean()) * .2
    d = RUW[kl, f]; n = int((sec + .15) * SR); y = np.interp(np.arange(n) * 2 ** ((m - k) / 12), np.arange(len(d)), d, right=0); e = int(sec * SR); y[e:] *= np.exp(-np.arange(n - e) / (.04 * SR)); return y

def warm(y, w):
    # klank gemeten aan het highlife-voorbeeld van Jordi (25 dec): rond 1-4 kHz zachter, korter uitklinkend
    if not w: return y
    F = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / SR) + 1; dB = np.interp(np.log2(f), np.log2([300, 700, 1200, 2000, 3200, 5000]), [1.5, 1, -5, -9, -6, -4]) * w
    return np.fft.irfft(F * 10 ** (dB / 20), len(y)) * 10 ** (-25 * np.arange(len(y)) / SR / 20)

def bouw3(naam):
    x = R3[naam]; q = 60 / x['bpm'] / 4; rng = np.random.default_rng(7); ch = x['ch'].split(); n = 13; N = int((n * 16 * q + 1.8) * SR); st = {}
    pan = dict(cong=-.2, tumba=0, boH=.4, boL=.35, shk=-.45, sn=.1); hz = dict(cong=2600, tumba=1200, boH=3000, boL=2200, shk=5000, sn=3200)
    def zet(s, y, t, v, p=0.):
        k = int(max(0, t) * SR); y = y[:N - k] * v; L = st.setdefault(s, np.zeros((2, N))); L[0, k:k + len(y)] += y * (1 - p) ** .5; L[1, k:k + len(y)] += y * (1 + p) ** .5
    for b in range(n):
        r, iv = AK[ch[(b - 1) % 4] if b else ch[0]]; t0 = b * 16 * q
        for k, pa in x['hand'].items():
            assert len(pa) == 16, (naam, k, len(pa)); basis = zacht(g.note(k, 60, .1, 1.), 5 if k != 'shk' else 8, hz[k])
            for i, z in enumerate(pa):
                if z != '.': zet(k, basis, t0 + i * q + rng.normal(0, .004), VOL3[z] * rng.uniform(.85, 1.08), pan[k])
        if not b: continue                              # een maat percussie, dan alles
        rt = next(m for m in range(31, 43) if m % 12 == r)
        for i, iv_, d, v in ((0, 0, 3, 1), (3, 7, 1.2, .6), (4, 7, 2, .85), (6, 4, 2, .6), (8, 0, 3, 1), (11, 7, 1.2, .6), (12, 9, 2, .85), (14, 7, 2, .6)): zet('bas', zacht(g.note('bass', rt + iv_, d * q, .9), 9, 1500), t0 + i * q, v)
        for m in [m for m in range(55, 67) if (m - r) % 12 in iv]: zet('org', zacht(g.note('organ', m + 12, 16.4 * q, .4), 60, 1800), t0, 1, -.3)   # zacht aangehouden: vult de stiltes
        for i, z in enumerate(x['git']):
            if z != '.':
                for j, m in enumerate([m for m in range(58, 70) if (m - r) % 12 in iv]): zet('git', zacht(g.note('fen', m, q * 2.2, .4), 8, 2800), t0 + i * q + j * .009, .6 + .4 * (z == 'X'), .25)
    for b in range(3, n):                               # tokkelgitaar vanaf maat 4
        r, iv = AK[ch[(b - 1) % 4]]
        for u, lijn in enumerate(x.get('tok', [])):
            lad = [m for m in range(64 - 5 * u, 96) if (m - r) % 12 in (0, 2, 4, 7, 9)]; pa = lijn[(b - 1) % len(lijn)]; assert len(pa) == 16
            for i, z in enumerate(pa):
                if z != '.':
                    duur = next((k for k in range(1, 5) if i + k >= 16 or pa[i + k] != '.'), 4)
                    zet('tok%d' % u, zacht(g.note('fen', lad[int(z)], duur * q * 1.15, .5), 2.5, 5000), (b * 16 + i) * q + rng.normal(0, .004), rng.uniform(.8, 1.05), (.35, -.4)[u])
    if 'hl' in x:
        top = AK[ch[0]][0]; lad = [m for m in range(36, 100) if (m - top) % 12 in (0, 2, 4, 5, 7, 9, 11)]
        for b in range(3, n):
            r = AK[ch[(b - 1) % 4]][0]
            for u, laag in (('hi', 57 if x.get('los') else 64), ('lo', 47 if x.get('los') else 52)):
                pa = x['hl'][u][(b - 1) % len(x['hl'][u])]; assert len(pa) == 16, pa; w = lad.index(next(m for m in range(laag, laag + 12) if m % 12 == r))
                for i, z in enumerate(pa):
                    if z == '.': continue
                    d = int(z) if z.isdigit() else ord(z) - 97; st_ = [d] if u == 'lo' or (x.get('los') and z.isdigit()) else [d, d - (3 if d in (0, 7) else 2)]
                    for j, dd in enumerate(st_): zet(u, warm(opname(x['klank'], lad[w + dd], q * (1.7 if x.get('los') else 3.2), u == 'lo' and i % 4 != 0, rng), x.get('warm')) if x['klank'] in SETS else (lambda y: zacht(y, 9, 4500) if x['klank'] == 'req' else y)(g.note(x['klank'], lad[w + dd], q * 3.2, .5)), (b * 16 + i) * q + j * .006 + rng.normal(0, .003), (1, .7)[j] * (1.05 if i in (0, 3, 6, 11) else .8), dict(hi=.35, lo=-.45)[u])
    e = n * 16 * q; r, iv = AK[ch[0]]
    zet('bas', g.note('bass', next(m for m in range(31, 43) if m % 12 == r), q * 6, .9), e, 1); zet('cong', zacht(g.note('cong', 60, .1, 1.), 5, 2600), e, .8, -.2)
    for j, m in enumerate([m for m in range(58, 70) if (m - r) % 12 in iv]): zet('git', zacht(g.note('fen', m, q * 6, .4), 3, 3500), e + j * .02, 1, .25)
    doel = dict(bas=0, git=-2 if 'tok' not in x else -7, tok0=1, tok1=-2, org=-8, cong=-7, tumba=-4, boH=-13, boL=-12, shk=-17, sn=-15); doel.update(x['mix'])
    W_ = np.zeros((2, N)); rms = lambda L: np.sqrt((L[:, np.abs(L).max(0) > 1e-4] ** 2).mean()); ref = rms(st['bas'])
    if x.get('solo'): k0 = int(3 * 16 * q * SR); st = {k: st[k][:, k0:] for k in ('hi', 'lo')}; N -= k0; W_ = np.zeros((2, N))
    for k, L in st.items(): W_ += L * ref / rms(L) * 10 ** (doel[k] / 20)
    for dl, gn in ((.023, .14), (.041, .11), (.067, .08), (.103, .05)):
        k = int(dl * SR); W_[0, k:] += W_[1, :-k] * gn; W_[1, k:] += W_[0, :-k] * gn
    W_ *= .89 / abs(W_).max()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-18:TP=-2', '-ar', '44100', '-b:a', '160k', f'docs/concept/muziek/kaseko/{naam}.mp3'], input=(W_.T * 32767).astype('<i2').tobytes(), check=True)
    print(naam, f"{N / SR:.1f}s |", x['uitleg'])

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
    for k in sys.argv[1:] or [*P, *R2, *R3]: (bouw if k in P else bouw2 if k in R2 else bouw3)(k)
