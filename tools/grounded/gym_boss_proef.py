#!/usr/bin/env python3
"""Battle! Gym Leader: shredintro 3 bombastischer en zonder gepiep (Jordi, 31 dec: "net iets te piepend alsof het een leeglopende ballon is", "nog iets
bombastischer, het is de opening van een boss fight"). Drie clips met hetzelfde kale begin, steeds een laag erbij als de band invalt. Buiten de ROM. Gebruik: python3.11 tools/grounded/gym_boss_proef.py [4 of 5 = die ronde]"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dada_samples as ds
import fu_samples as fs
import gym_drum_proef as d
import gym_shred_proef as h
import gym_solo_proef as s

UIT, SR, BPM, ST = 'docs/concept/muziek/gymleader/boss/', 44100, 124, 240 / 124 / 48
P, tap, N = h.P, h.tap, int((7 * 48 * 240 / 124 / 48 + .6) * SR)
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
        if 96 <= t < 144 or t >= 192: e = min([a for a, _, _ in AK if a > t] + [336]); o += [(q, 3, w) for q in range(t, min(e, 336), 3)]     # loopt mee met de basdrum
        else: o.append((t, l, w))
    return o


def lagen():
    b = h.f
    leeg = {'k': '.' * 48}
    dr = [leeg, b({'s': '.... .... .... 6799', 'h': '.... .... .... ..cd', 'k': '.... .... .... 9.9.'}, 16), b({**d.motor, 'c': '9... 9... 9... 9...', 'h': 'd... .... d... ....'}, 16),
          b({'k': '9.9. 9.9. 9.9. 9999', 's': '9455 6677 .... ....', 'h': '.... .... aabb ccdd', 'c': '9... .... 9... ....'}, 16),
          b({**d.motor, **s.crash}, 16), b({**d.motor, 'c': '9...............', 's': '..9. ..93 ..9. .399'}, 16)]
    x, _ = d.speel(dr, 48, BPM); drums = np.zeros(N); drums[:min(N, len(x))] = x[:N]
    ak = sum(np.pad(h.speel([[t, l, w + i, ''] for t, l, w in AK], BPM, 336), (0, N))[:N] for i in (0, 7, 12))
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


def tweede():
    lad = h.HARM
    return [[t, l, lad[lad.index(p) - 2] if p in lad else p - 3, q] for t, l, p, q in lead if 144 <= t < 192] + [[192, 60, P('B4'), '']]


def uit(naam, mix, schaal=True):
    if schaal: mix = mix * .13 / np.sqrt((mix ** 2).mean())
    piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
    r = [round(float(20 * np.log10(np.sqrt((mix[int(i * 48 * ST * SR):int((i + 1) * 48 * ST * SR)] ** 2).mean()))), 1) for i in range(6)]
    print(naam, 'piek %.2f' % piek, 'sterkte per maat', r)


if __name__ == '__main__':
    if sys.argv[1:] == ['4']: ronde4(); sys.exit()
    if sys.argv[1:] == ['5']: ronde5(); sys.exit()
    os.makedirs(UIT, exist_ok=True); L = lagen(); assert lead[-1][0] == 192 and max(e[2] for e in lead) <= TOP, (lead[-1], max(e[2] for e in lead))
    for naam, v in CLIPS.items():
        mix = sum(L[k] * g for k, g in v.items())
        t = np.arange(N) / SR / ST; mix *= np.interp(t, [0, 95.8, 96, 191.8, 192, 336], [.62, .62, .9, .95, 1.35, 1.35]); mix *= .13 / np.sqrt((mix ** 2).mean()); piek = np.abs(mix).max(); mix = np.tanh(mix / .95) * .95
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', UIT + naam + '.mp3'], input=mix.astype(np.float32).tobytes(), check=True)
        S = np.abs(np.fft.rfft(mix)) ** 2; f = np.fft.rfftfreq(N, 1 / SR); r = lambda a, b: 20 * np.log10(np.sqrt((mix[int(a * ST * 48 * SR):int(b * ST * 48 * SR)] ** 2).mean()))
        print(naam, 'gevecht op %.1f s, piek %.2f, <150/150-1k/1k-4k/4k+' % (192 * ST, piek), [int(100 * S[(f >= a) & (f < b)].sum() / S.sum()) for a, b in ((0, 150), (150, 1000), (1000, 4000), (4000, 22050))], 'sterkte per maat', [round(r(i, i + 1), 1) for i in range(6)])
