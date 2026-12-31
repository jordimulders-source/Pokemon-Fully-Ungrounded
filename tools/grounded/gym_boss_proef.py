#!/usr/bin/env python3
"""Battle! Gym Leader: shredintro 3 bombastischer en zonder gepiep (Jordi, 31 dec: "net iets te piepend alsof het een leeglopende ballon is", "nog iets
bombastischer, het is de opening van een boss fight"). Drie clips met hetzelfde kale begin, steeds een laag erbij als de band invalt. Buiten de ROM. Gebruik: python3.11 tools/grounded/gym_boss_proef.py [4 t/m 7 = die ronde]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds
import fu_samples as fs
import gym_drum_proef as d
import gym_gitaar_proef as g
import gym_shred_proef as h
import gym_solo_proef as s

UIT, SR, BPM, ST = 'docs/concept/muziek/gymleader/boss/', 44100, 124, 240 / 124 / 48
P, tap, N = h.P, h.tap, int((9 * 48 * 240 / 124 / 48 + .6) * SR)
TOP = 83                                                                 # B5: binnen de echte opnames; geen gil en geen duik meer
lead = (h.Solo().h('E5', 24).n(h.loop('B5', 16, -1), 1.5).n(h.golf('E4', 6, 4), 1.5).h('D5', 12)
        .n(tap(['E5 B4 G4 B4', 'E5 C5 G4 C5', 'F#5 C5 A4 C5', 'F#5 D#5 B4 D#5'], keer=2), 1.5)
        .n(h.golf('G4', 6, 4, lad=h.HARM), 1.5).h('B5', 12).h('E5', 60)).ev
# akkoorden: (plek, lengte, grondtoon); een powerchord is op de GBA een sample
# maat 1 en 2: alleen de gitaar (Jordi, 31 dec: "kaal begin is prima, krijg je beetje eruption van halen idee"); op 96 klapt de band erin
AK = [(0, 34, 40), 
      (96, 11, 40), (108, 11, 48), (120, 11, 45), (132, 11, 47), (144, 23, 48), (168, 11, 50), (180, 5, 47), (186, 5, 47),
      (192, 9, 40), (201, 9, 40), (210, 5, 43), (216, 9, 40), (225, 9, 40), (234, 5, 45),
      (240, 9, 40), (249, 9, 40), (258, 5, 50), (264, 11, 48), (276, 11, 47)]


def noten(ev, klank, vol=1.0):
    """Losse tonen uit een soundfont-instrument: ev = (plek, lengte, toon)."""
    uit = np.zeros(N + SR)
    for t, l, p in ev:
        x = klank(p); m = int(l * ST * SR); y = x[:m].copy(); q = min(int(.03 * SR), len(y)); y[-q:] *= np.linspace(1, 0, q)
        b = int(t * ST * SR); uit[b:b + len(y)] += y * vol
    return uit[:N]


_k = {}
NIET_SCHRIJVEN = False
LAND, EIND, TUSSEN, KNIP = 192, 336, [], 0                                      # begin gevecht, einde clip, extra maten voor de landing
def gm(prog, dur=2.2, bewerk=lambda x: x):
    def f(p):
        if (prog, p) not in _k:
            x = bewerk(fs.fit(fs.render(prog, p, dur, 118), int(dur * SR))); _k[prog, p] = np.round(x / np.abs(x).max() * 127) / 127
        return _k[prog, p]
    return f


def gelijk(x): return x / np.sqrt((x[x != 0] ** 2).mean())


def basnoten():
    o = []
    for t, l, w in AK:
        w = w - 12 if w > 40 else 28                                     # E1 t/m D2
        if t == 0: continue
        if 96 <= t < 144 or t >= LAND: e = min([a for a, _, _ in AK if a > t] + [EIND]); o += [(q, 3, w) for q in range(t, min(e, EIND), 3)]     # loopt mee met de basdrum
        else: o.append((t, l, w))
    return o


def lagen():
    b = h.f
    leeg = {'k': '.' * 48}
    dr = [leeg, b({'s': '.... .... .... 6799', 'h': '.... .... .... ..cd', 'k': '.... .... .... 9.9.'}, 16), b({**d.motor, 'c': '9... 9... 9... 9...', 'h': 'd... .... d... ....'}, 16),
          b({'k': '9.9. 9.9. 9.9. 9999', 's': '9455 6677 .... ....', 'h': '.... .... aabb ccdd', 'c': '9... .... 9... ....'}, 16),
          b({**d.motor, **s.crash}, 16), b({**d.motor, 'c': '9...............', 's': '..9. ..93 ..9. .399'}, 16)]
    dr[4:4] = TUSSEN; dr += dr[-2:] * ((EIND - LAND) // 96)
    if KNIP:                                                             # tussenmaat korter: eerste KNIP stappen eruit, als een lange maat gespeeld
        heel = {n: ''.join(m.get(n, '.' * 48).ljust(48, '.') for m in dr) for n in {k for m in dr for k in m}}
        heel = {n: (p[:192] + p[192 + KNIP:])[:EIND] for n, p in heel.items()}; x, _ = d.speel([heel], EIND, BPM * 48 / EIND)
    else: x, _ = d.speel(dr[:EIND // 48], 48, BPM)
    drums = np.zeros(N); drums[:min(N, len(x))] = x[:N]
    ak = sum(np.pad(h.speel([[t, l, w + i, ''] for t, l, w in AK], BPM, EIND), (0, N))[:N] for i in (0, 7, 12))
    gt = np.pad(h.speel(lead, BPM, 336), (0, N))[:N]
    lad = h.HARM; onder = [[t, l, lad[lad.index(p) - 2] if p in lad else p - 3, q] for t, l, p, q in lead if t >= 144 and t < 192]
    onder += [[192, 60, P('B4'), '']]; onder.sort()
    gt2 = np.pad(h.speel(onder, BPM, 336), (0, N))[:N]
    bas = noten(basnoten(), gm(34, 1.2, lambda x: np.tanh(3 * ds.piek(x / np.abs(x).max(), 900, 6, .8))))
    pk = [(96, 12, 40), (120, 12, 45), (192, 24, 40), (240, 24, 40)] + [(q, 3, 47) for q in range(168, 192, 3)]
    pauk = noten(pk, gm(47, 1.6))
    kop = []
    for t, l, w in [(96, 11, 0), (108, 11, 2), (120, 11, 3), (132, 11, 4), (144, 23, 2), (168, 11, 1), (180, 11, 4), (192, 46, 0), (240, 46, 0)]:
        kop += [(t, l, P(n)) for n in (('E3', 'B3', 'E4', 'G4'), ('D3', 'A3', 'D4', 'F#4'), ('C3', 'G3', 'C4', 'E4'), ('A2', 'A3', 'C4', 'E4'), ('B2', 'F#3', 'B3', 'D#4'))[w]]
    koper = noten(kop, gm(61, 2.6), .5)
    return {k: gelijk(v) for k, v in dict(drums=drums, ak=ak, lead=gt, lead2=gt2, bas=bas, pauk=pauk, koper=koper).items()}


CLIPS = {'1_powerchords_en_bas': dict(drums=.75, ak=.5, bas=.45, lead=.8), '2_met_tweede_sologitaar': dict(drums=.75, ak=.5, bas=.45, lead=.72, lead2=.5),
         '3_met_pauken_en_koper': dict(drums=.75, ak=.45, bas=.42, lead=.75, lead2=.45, pauk=.3, koper=.34)}

def ronde4():
    """"wat heb je met de gitaar gedaan? klinkt zo dof" (Jordi, 31 dec): geen akkoord onder de solo, de losse gitaar weer op sterkte, begin weer op B5
    (zonder buiging). Daarna een stap per clip: 1 de klank van gitaar 2, 2 met meer glans, 3 met glans en galm."""
    global AK
    AK = AK[1:]; lead[0][2] = P('B5'); L = lagen(); t = np.arange(N) / SR / ST; basis = {}
    for kl in ('opname', 'helder'):
        basis[kl] = [gelijk(np.pad(h.speel(e, BPM, 336, kl), (0, N))[:N]) for e in (lead, tweede())]
    for naam, kl, galm in (('4_weer_de_klank_van_gitaar_2', 'opname', 0), ('5_met_meer_glans', 'helder', 0), ('6_met_glans_en_galm', 'helder', .22)):
        a, b = basis[kl]; sol = a * .85 + b * .5
        if galm:
            nat = np.zeros(N)
            for k, ms in enumerate((31, 47, 71, 103, 149, 211, 283)): q = int(ms * SR / 1000); nat[q:] += sol[:-q] * .82 ** k
            sol = sol + galm * nat
        rest = sum(L[k] * g for k, g in dict(drums=.75, ak=.5, bas=.45).items())
        uit(naam, sol * np.interp(t, [0, 95.8, 96, 191.8, 192, 336], [.95, .95, .95, 1.05, 1.3, 1.3]) + rest * np.interp(t, [0, 191.8, 192, 336], [.95, 1, 1.35, 1.35]))


def ronde5():
    """"beter maar nog steeds niet hoe die eerst was?" (Jordi, 31 dec): de gitaarpartij van shredclip 3 noot voor noot en even hard, met de openingsklap;
    alleen de buiging en de duik zijn eruit en de lange E6 is een B5. 7 = zo gespeeld als shredclip 3, 8 = elke toon aangeslagen, zoals gitaarclip 2."""
    global AK, lead
    oud = h.CLIPS['3_gitaar_begint_alleen'][0].ev; ref = h.speel(oud, BPM, 240)
    lead = [[t, l, P('B5') if (p == P('E6') and l >= 12) else p, ''] for t, l, p, q in oud]; lead[-1][1] = 60
    AK = AK[1:]; L = lagen(); t = np.arange(N) / SR / ST; hits, _ = d.speel(h.alleen_dr[:1], 48, BPM); klap = np.pad(hits, (0, N))[:N]
    for naam, hamer in (('7_gitaar_van_shredclip_3', True), ('8_elke_toon_aangeslagen', False)):
        ev = lead if hamer else [[a, b - (0 if b > 4 else .001 * (i % 2)), c, e] for i, (a, b, c, e) in enumerate(lead)]      # ongelijke lengte: geen hammer-on
        x = np.pad(h.speel(ev, BPM, 336), (0, N))[:N]
        if hamer:
            i, j = int(24.5 * ST * SR), int(179 * ST * SR); print('   gelijk aan shredclip 3 (1 = identiek): %.4f' % np.corrcoef(x[i:j], ref[i:j])[0, 1])
        sch = 1 / np.sqrt((x[:int(90 * ST * SR)] ** 2).mean()); solo = x * sch + gelijk(np.pad(h.speel(tweede(), BPM, 336), (0, N))[:N]) * .5 * (t >= 144)
        band = sum(L[k] * g for k, g in dict(drums=.75, ak=.5, bas=.45).items())
        mix = solo * np.interp(t, [0, 95.8, 96, 336], [.135, .135, .125, .125]) + band * np.interp(t, [0, 191.8, 192, 336], [.125, .13, .165, .165]) + klap / np.abs(klap).max() * .45
        uit(naam, mix, False)


def ronde6():
    """"tof maar de laatste noot van de gitaarsolo mag nog wat langer aangehouden worden" (Jordi, 31 dec). Basis = clip 7. 9 = de toon op de klap klinkt
    door over de band, 10 = de hoge toon voor de klap een maat langer boven de roffel, 11 = allebei."""
    global AK, lead, LAND, EIND, TUSSEN
    oud = [[t, l, P('B5') if (p == P('E6') and l >= 12) else p, ''] for t, l, p, q in h.CLIPS['3_gitaar_begint_alleen'][0].ev]
    ak0 = AK[1:]; staart = [(a + 96, b, c) for a, b, c in ak0 if a >= 192]; ak0 = ak0 + staart
    hits, _ = d.speel(h.alleen_dr[:1], 48, BPM); klap = np.pad(hits, (0, N))[:N]; t = np.arange(N) / SR / ST; ref = None
    for naam, slot, voor in (('9_toon_op_de_klap_langer', 120, 0), ('10_hoge_toon_ervoor_langer', 60, 48), ('11_allebei_langer', 120, 48)):
        LAND, EIND = 192 + voor, 384 + voor; lead = [list(e) for e in oud]; lead[-2][1] += voor; lead[-1][0] += voor; lead[-1][1] = slot
        AK = [e for e in ak0 if e[0] < 192] + [(q, w, 47) for q, w in ((192, 11), (204, 11), (216, 11), (228, 5), (234, 5)) if voor] + [(a + voor, b, c) for a, b, c in ak0 if a >= 192]
        TUSSEN = [h.f({'k': '9.9. 9.9. 9999 9999', 's': '6677 7788 8899 9999', 'c': '9... .... 9... ....', 'h': '.... .... .... ccdd'}, 16)] if voor else []
        kort = lead[:-2] + [[lead[-2][0], 12, lead[-2][2], '']]
        x = np.pad(h.speel(kort, BPM, EIND), (0, N))[:N]; sch = 1 / np.sqrt((x[:int(90 * ST * SR)] ** 2).mean())
        x = np.zeros(N) + np.pad(h.speel(kort[:-1], BPM, EIND), (0, N))[:N]
        for at, l, p in ((180, 12 + voor, P('B5')), (LAND, slot, P('E5'))): lang(x, at, l, p)
        if ref is None: ref = np.pad(h.speel(oud[:-2], BPM, 240), (0, N))[:N]
        i, j = int(25 * ST * SR), int(179 * ST * SR); print('   gelijk aan shredclip 3: %.4f' % np.corrcoef(x[i:j], ref[i:j])[0, 1])
        lad = h.HARM; twee = [[a, b, lad[lad.index(p) - 2] if p in lad else p - 3, ''] for a, b, p, q in lead if 144 <= a < 180]
        y = np.pad(h.speel(twee, BPM, EIND), (0, N))[:N]; lang(y, 180, 12 + voor, P('G5') if not voor else P('F#5')); lang(y, LAND, slot, P('B4'))
        L = lagen(); band = sum(L[k] * g for k, g in dict(drums=.75, ak=.5, bas=.45).items())
        mix = (x * sch + gelijk(y) * .5) * np.interp(t, [0, 95.8, 96], [.135, .135, .125]) + band * np.interp(t, [0, LAND - .2, LAND], [.125, .13, .165]) + klap / np.abs(klap).max() * .45
        uit(naam, mix, False); r = lambda q: 20 * np.log10(np.sqrt((x[int(q * ST * SR):int((q + 6) * ST * SR)] ** 2).mean()) * sch)
        print('   gevecht op %.1f s; toon op de klap %.1f s, sterkte begin/eind %.1f/%.1f dB' % (LAND * ST, slot * ST, r(LAND + 3), r(LAND + slot - 12)))


def ronde7():
    """"10 is prima, maar ze mogen allebei net korter en de laatste mag wat geleidelijker uit faden, die laatste blijft ook aanhouden terwijl het gevecht
    dus al begint" (Jordi, 31 dec). Hoge toon 48 stappen (was 60), toon op de klap 52 (was 60) en vanaf 0,3 s geleidelijk weg."""
    global AK, lead, LAND, EIND, TUSSEN, KNIP
    voor, slot, KNIP = 36, 52, 12; LAND, EIND = 192 + voor, 384 + voor; t = np.arange(N) / SR / ST
    lead = [[a, l, P('B5') if (p == P('E6') and l >= 12) else p, ''] for a, l, p, q in h.CLIPS['3_gitaar_begint_alleen'][0].ev]
    ak0 = AK[1:]; na = [e for e in ak0 if e[0] >= 192]
    AK = [e for e in ak0 if e[0] < 192] + [(192, 11, 47), (204, 11, 47), (216, 5, 47), (222, 5, 47)] + [(a + voor + q, b, c) for q in (0, 96) for a, b, c in na]
    TUSSEN = [h.f({'k': '9.9. 9.9. 9999 9999', 's': '6677 7788 8899 9999', 'c': '9... 9... 9... ....', 'h': '.... .... .... ccdd'}, 16)]
    hits, _ = d.speel(h.alleen_dr[:1], 48, BPM); klap = np.pad(hits, (0, N))[:N]
    x = np.pad(h.speel(lead[:-2], BPM, EIND), (0, N))[:N]; sch = 1 / np.sqrt((x[:int(90 * ST * SR)] ** 2).mean()); lad = h.HARM
    y = np.pad(h.speel([[a, b, lad[lad.index(p) - 2] if p in lad else p - 3, ''] for a, b, p, q in lead if 144 <= a < 180], BPM, EIND), (0, N))[:N]
    s1, s2 = np.zeros(N), np.zeros(N); lang(s1, LAND, slot, P('E5')); lang(s2, LAND, slot, P('B4'))
    q = np.clip((t - LAND) * ST - .3, 0, None); weg = 10 ** (-q * 14 / 20)                                   # 14 dB per seconde: hoorbaar weglopen, geen knip
    lang(x, 180, 12 + voor, P('B5')); lang(y, 180, 12 + voor, P('F#5')); y = gelijk(y)
    x += s1 * weg; y += s2 * weg * .8
    L = lagen(); band = sum(L[k] * g for k, g in dict(drums=.75, ak=.5, bas=.45).items())
    mix = (x * sch + y * .5) * np.interp(t, [0, 95.8, 96], [.135, .135, .125]) + band * np.interp(t, [0, LAND - .2, LAND], [.125, .13, .165]) + klap / np.abs(klap).max() * .45
    globals()['DEEL'] = mix, (x * sch + y * .5) * .125, LAND * ST                       # voor gym_nummer.py: intro, solo die doorklinkt, begin gevecht
    if NIET_SCHRIJVEN: return
    uit('12_beide_korter_en_wegvloeiend', mix, False)
    r = lambda u: 20 * np.log10(np.sqrt((x[int(u * SR):int((u + .1) * SR)] ** 2).mean()) * sch)
    print('   hoge toon %.2f s, gevecht op %.2f s, laatste toon %.2f s; verloop per 0,3 s' % ((12 + voor) * ST, LAND * ST, slot * ST), [round(float(r(LAND * ST + .3 * i + .05))) for i in range(int(slot * ST / .3))])


def lang(uit_, at, l, p):
    """Lange toon uit de hele opname (niet na 2,4 s afgekapt); op de GBA een geluste sample. Vibrato zoals de rest."""
    z = min(g.ZONES, key=lambda q: abs(q - p)); f = f'{g.FP}/electric-guitar-fsbs-dist1/samples/bridge/{g.ZONES[z]}_01.flac'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(float); i = np.argmax(np.abs(a) > .06 * np.abs(a).max()); a = ds.filt(ds.filt(a[max(0, i - 80):], 'highpass', 60, 1), 'lowpass', 6500, 2)
    st = g.stemming(a, z); a = np.interp(np.arange(0, len(a), SR / 21006), np.arange(len(a)), a); a = np.round(a / np.abs(a).max() * 127) / 127; a /= np.sqrt((a[:int(.3 * 21006)] ** 2).mean())
    m = int(l * ST * SR); x = np.arange(m) / SR; toon = p + .35 * np.sin(2 * np.pi * 6.2 * x) * np.clip((x - .15) / .2, 0, 1)
    y = np.interp(np.cumsum(2 ** ((toon - z - st) / 12) * 21006 / SR), np.arange(len(a)), a, right=0); q = min(int(.25 * SR), m // 3); y[-q:] *= np.linspace(1, 0, q)
    b = int(at * ST * SR); e = min(len(uit_), b + m); uit_[b:e] += y[:e - b]


def tweede():
    lad = h.HARM
    return [[t, l, lad[lad.index(p) - 2] if p in lad else p - 3, q] for t, l, p, q in lead if 144 <= t < 192] + [[192, 60, P('B4'), '']]


def uit(naam, mix, schaal=True):
    if schaal: mix = mix * .13 / np.sqrt((mix ** 2).mean())
    piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
    r = [round(float(20 * np.log10(np.sqrt((mix[int(i * 48 * ST * SR):int((i + 1) * 48 * ST * SR)] ** 2).mean()))), 1) for i in range(EIND // 48)]
    print(naam, 'piek %.2f' % piek, 'sterkte per maat', r)


if __name__ == '__main__':
    if sys.argv[1:] == ['4']: ronde4(); sys.exit()
    if sys.argv[1:] == ['5']: ronde5(); sys.exit()
    if sys.argv[1:] == ['6']: ronde6(); sys.exit()
    if sys.argv[1:] == ['7']: ronde7(); sys.exit()
    os.makedirs(UIT, exist_ok=True); L = lagen(); assert lead[-1][0] == 192 and max(e[2] for e in lead) <= TOP, (lead[-1], max(e[2] for e in lead))
    for naam, v in CLIPS.items():
        mix = sum(L[k] * g for k, g in v.items())
        t = np.arange(N) / SR / ST; mix *= np.interp(t, [0, 95.8, 96, 191.8, 192, 336], [.62, .62, .9, .95, 1.35, 1.35]); mix *= .13 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        S = np.abs(np.fft.rfft(mix)) ** 2; f = np.fft.rfftfreq(N, 1 / SR); r = lambda a, b: 20 * np.log10(np.sqrt((mix[int(a * ST * 48 * SR):int(b * ST * 48 * SR)] ** 2).mean()))
        print(naam, 'gevecht op %.1f s, piek %.2f, <150/150-1k/1k-4k/4k+' % (192 * ST, piek), [int(100 * S[(f >= a) & (f < b)].sum() / S.sum()) for a, b in ((0, 150), (150, 1000), (1000, 4000), (4000, 22050))], 'sterkte per maat', [round(r(i, i + 1), 1) for i in range(6)])
