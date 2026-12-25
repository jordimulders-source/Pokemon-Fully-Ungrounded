#!/usr/bin/env python3
"""Zit "het zinnetje van Claude" in een nummer? (docs/concept/muziek/MELODIE_PATROON.md, 25 dec)
Per 4 maten vanaf het lusbegin: wie leidt, welk deel van de kracht (volume x duur, zonder bas en slagwerk) hij heeft, en of
  thuis  de zin eindigt op de toon waarmee hij begon
  boog   de zin in stapjes omhoog gaat en binnen 8 tonen terug is op de begintoon
  alleen geen enkele andere partij een eigen melodie heeft (eigen ritme, 4+ tonen, niet elke 2 maten hetzelfde ritme)
Een zinnetje = alleen + (thuis of boog). Daarnaast telt hij de roep 1 b3 4 5 4 b3 (E G A B A G) in alle partijen.
Gebruik: python3.11 tools/grounded/zin_check.py fu_vs_trio_p [...]      (songnaam zonder mus_, of een pad naar een .mid)
         python3.11 tools/grounded/zin_check.py --toets                  (de twee groepen uit het onderzoek; oude versies uit git)
LET OP: geen keuring. Het herkent een gewoonte; hoe vaak het Jordi's oordeel mist staat in MELODIE_PATROON.md."""
import collections, functools, io, os, re, subprocess, sys, tempfile
from multiprocessing import Pool
from statistics import mean
import mido

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLAG = re.compile('drum|noise|timpani|tom$|taiko|cymbal|perc|rs_|kreet|snare|kick', re.I)
TOKKEL = (4, 6, 22, 23, 26, 32, 34, 36, 80, 82, 83)                 # fu-set: blokgolf, akkoordslagen; alleen melodie als er niets anders is
NOOT = 'C C# D Eb E F F# G Ab A Bb B'.split()
M = 'sound/songs/midi/mus_%s.mid'


def bestand(pad, boom=None):
    return subprocess.run(['git', 'show', '%s:%s' % (boom, pad)], capture_output=True, check=True, text=True).stdout if boom else open(pad).read()


@functools.lru_cache(None)
def klanken(groep, boom=None):
    uit = []
    for r in bestand('sound/voicegroups/%s.inc' % groep, boom).splitlines():
        r = r.strip()
        if r.startswith('voice_') and not r.startswith('voice_group'):
            m = re.search(r'(?:DirectSoundWaveData_|voicegroup_)(\w+)', r)
            n = m.group(1) if m else r.split()[0].replace('voice_', '')
            uit.append(re.sub('sc88pro_|sd90_classical_|_keysplit', '', n))
    return uit


def lees(song, data=None, boom=None):
    """noten: (begin, eind, toon, kracht, partij, klank) zonder slagwerk; een lijn die over twee sporen verdeeld is wordt een partij"""
    m = re.search(r'^mus_%s\.mid:.*?-G_?(\S+)' % re.escape(song), bestand('sound/songs/midi/midi.cfg', boom), re.M)
    nm, fu = klanken(m.group(1) if m else 'fu', boom), not m or m.group(1).startswith('fu')
    mid = mido.MidiFile(file=io.BytesIO(data)) if data else mido.MidiFile(song if song.endswith('.mid') else M % song)
    tb, tempo, a, b, per = mid.ticks_per_beat, [], 0, None, collections.defaultdict(list)
    for i, spoor in enumerate(mid.tracks):
        T, p, vol, aan = 0, None, 100, {}
        for e in spoor:
            T += e.time
            tekst = getattr(e, 'text', '') if e.is_meta else ''
            a, b = (T if tekst == '[' else a), (T if tekst == ']' else b)
            if e.type == 'set_tempo':
                tempo.append((T, e.tempo))
            elif e.type == 'program_change':
                p = e.program
            elif e.type == 'control_change' and e.control == 7:
                vol = e.value
            elif e.type == 'note_on' and e.velocity:
                aan[e.note] = (T, vol * e.velocity / 127, p)
            elif e.type in ('note_on', 'note_off') and e.note in aan:
                s, v, q = aan.pop(e.note)
                k = nm[q] if q is not None and q < len(nm) else '?'
                if q != 127 and not SLAG.search(k):
                    k = 'gitaar' if k.startswith('fu_dada_h') else k                      # Bleb: elke aanslag een andere opname
                    per[i, k].append((s, T, e.note, v, 88 if k == 'gitaar' else q))
    bezet = {k: {t for x in v for t in range(x[0] // 3, max(x[0] // 3 + 1, x[1] // 3))} for k, v in per.items()}
    naar, sleutels = {}, sorted(per)
    for k in sleutels:
        naar[k] = k
        for q in sleutels[:sleutels.index(k)]:
            if q[1] == k[1] != 'gitaar' and naar[q] == q and len(bezet[k] & bezet[q]) < .1 * min(len(bezet[k]), len(bezet[q])):
                naar[k] = q
                bezet[q] |= bezet[k]
                break
    N = sorted((x[0], x[1], x[2], x[3], (naar[k][0], x[4]), k[1]) for k, v in per.items() for x in v)
    b = b or max(x[1] for x in N)

    def sec(T):
        s, t0, q0 = 0, 0, 500000
        for t, q in sorted(tempo):
            if t >= T:
                break
            s, t0, q0 = s + (t - t0) * q0 / 1e6 / tb, t, q
        return s + (T - t0) * q0 / 1e6 / tb
    return [x for x in N if x[0] < b], tb, a, b, sec, fu


def lijn(v):
    o = {}
    for x in v:
        if x[0] not in o or x[2] > o[x[0]][2]:
            o[x[0]] = x
    return [o[k] for k in sorted(o)]


def zonder_dubbel(n):
    return [q for i, q in enumerate(n) if not i or q != n[i - 1]]


def boog(n):
    z, i = zonder_dubbel(n), 0
    while i + 1 < len(z) and 0 < z[i + 1] - z[i] <= 4:
        i += 1
    if i < 2 or z[i] - z[0] > 10:
        return False
    for q in z[i + 1:i + 7]:
        if q > z[i] or q <= z[0]:
            return q == z[0]
    return False


def adem(song, data=None, boom=None):
    """Jordi's omschrijving (25 dec): een instrument dat zonder pauze heel veel noten op en neer speelt. Hele nummer, met intro; pauze = de leider
    (per 2 maten) zwijgt 0,3 s of langer. Geeft pauzes per minuut, langste stuk (noten, seconden), % kleine stappen."""
    N, tb, _, b, sec, fu = lees(song, data, boom)
    P = []
    for t in range(0, b - 4 * tb, 8 * tb):
        d = collections.defaultdict(list)
        for x in N:
            if t <= x[0] < t + 8 * tb:
                d[x[4]].append(x)
        sc = {k: sum(x[3] * min(x[1] - x[0], tb) for x in v) * (.35 if fu and k[1] in TOKKEL else 1)
              for k, v in d.items() if len(v) >= 3 and mean(x[2] for x in v) >= 60}
        if sc:
            P += [(sec(x[0]), sec(x[1]), x[2]) for x in lijn(d[max(sc, key=sc.get)])]
    s = [[P[0]]]
    for x in P[1:]:
        if x[0] - max(y[1] for y in s[-1][-3:]) >= .3:
            s.append([x])
        else:
            s[-1].append(x)
    g = max(s, key=len)
    return 60 * (len(s) - 1) / sec(b), len(g), max(y[1] for y in g) - g[0][0], 100 * mean(0 < abs(y[2] - x[2]) <= 4 for x, y in zip(P, P[1:]))


def meet(song, data=None, stuk=None, boom=None):
    N, tb, a, b, sec, fu = lees(song, data, boom)
    W, uit = 16 * tb, []
    if stuk:
        maten = range(0, b + 1, tb * 2)
        a, b = (min(maten, key=lambda t: abs(sec(t) - s)) for s in (stuk[0], min(stuk[1], sec(b))))
    for t in range(a, b - W // 2, W):
        d = collections.defaultdict(list)
        for x in N:
            if t <= x[0] < t + W:
                d[x[4]].append(x)
        sc = {k: sum(x[3] * min(x[1] - x[0], tb) for x in v) * (.35 if fu and k[1] in TOKKEL else 1)
              for k, v in d.items() if len(v) >= 3 and mean(x[2] for x in v) >= 60}
        if not sc:
            uit.append(None)
            continue
        k = max(sc, key=sc.get)
        l = lijn(d[k])
        if len(l) < 3:
            uit.append(None)
            continue
        n, lo, eigen = [x[2] for x in l], {x[0] for x in l}, []
        kr = {p: sum(x[3] * (min(x[1], t + W) - x[0]) for x in v) for p, v in d.items() if p == k or mean(x[2] for x in v) >= 55}
        for p, v in d.items():
            w = lijn(v)
            if p == k or len(v) < 3 or len(w) < 5 or mean(x[2] for x in w) < 55:
                continue
            o = {x[0] for x in w}
            h = [{x - t - i * W // 2 for x in o if t + i * W // 2 <= x < t + (i + 1) * W // 2} for i in (0, 1)]
            if len(o & lo) < .7 * len(o) and len({x[2] % 12 for x in w}) >= 4 and len(h[0] & h[1]) < .8 * max(1, len(h[0] | h[1])):
                eigen.append(w[0][5])
        uit.append(dict(sec=sec(t), klank=l[0][5], deel=kr[k] / sum(kr.values()), thuis=n[0] % 12 == n[-1] % 12, boog=boog(n), eigen=eigen, noten=n))
    roep, per = 0, collections.defaultdict(list)
    for x in N:
        per[x[4]].append(x)
    for v in per.values():
        z = zonder_dubbel([x[2] for x in lijn(v)])
        iv = [y - x for x, y in zip(z, z[1:])]
        roep += sum(iv[i:i + 5] == [3, 2, 2, -2, -2] for i in range(len(iv)))
    ok = [x for x in uit if x]
    zin = [x for x in ok if not x['eigen'] and (x['thuis'] or x['boog'])]
    g = lambda f: mean(f(x) for x in ok) if ok else 0
    return dict(song=song, frases=uit, zinnetje=len(zin) / max(1, len(ok)), thuis=g(lambda x: x['thuis']), boog=g(lambda x: x['boog']),
                alleen=g(lambda x: not x['eigen']), deel=g(lambda x: x['deel']), roep=roep)


# de groepen uit het onderzoek: naam: (commit, bestand, stuk in seconden of None)
KLACHT = {'samba': ('0fe2617b0', 'fu_samba'), 'reggaeton (bende)': ('0fe2617b0', 'fu_bende'), 'wild gevecht': ('0fe2617b0', 'fu_vs_wild'),
          'trio v2': ('d5a247c76', 'fu_vs_trio'), 'trio v3': ('daa251496', 'fu_vs_trio'), 'trio v4': ('0553ce2e1', 'fu_vs_trio'),
          'trio A': ('2964a9407', 'fu_vs_trio_a'), 'trio B': ('2964a9407', 'fu_vs_trio_b'), 'trio C': ('2964a9407', 'fu_vs_trio_c'),
          'trio K': ('9248a1bf5', 'fu_vs_trio_k', (12, 999)), 'trio L 0:23-0:34': ('3e8a2bb55', 'fu_vs_trio_l', (23, 34.6)),
          'trainer r1 A': ('099804bd8', 'fu_vs_trainer_a'), 'trainer r1 B': ('099804bd8', 'fu_vs_trainer_b'), 'trainer r1 C': ('099804bd8', 'fu_vs_trainer_c'),
          'trainer r2': ('ab1bb330d', 'fu_vs_trainer_a'), 'trainer r3': ('42a4485db', 'fu_vs_trainer_a'), 'trainer r4': ('dcc693415', 'fu_vs_trainer_a'),
          'mamallpa v3': ('a706c415d', 'fu_vs_mamallpa_sikuri_b'), 'gang dembow v1': ('aebe7847b', 'fu_vs_gang_dembow'), 'gang v2': ('c46366d56', 'fu_vs_gang_club'),
          'bossa v1 0:36-0:51': ('58c7593ed', 'fu_bossa_village', (35.5, 50.5)), 'bleb 6 0:51-1:15': ('33f5c4cc4', 'gen:vrij:vormen', (51, 75.2))}
GOED = {'altiplano v4': ('a6ad8695d', 'fu_altiplano'), 'keccles': (None, 'grounded_vs_keccles'), 'mamallpa v4': ('7694eb702', 'fu_vs_mamallpa_sikuri_b'),
        'mamallpa v20': ('7efd76e2a', 'fu_vs_mamallpa_sikuri_b'), 'trio P': ('2dc9b0072', 'fu_vs_trio_p'), 'trainer r15': ('1c39e8396', 'fu_vs_trainer_a'),
        'gang v9': ('911489a5e', 'fu_vs_gang_finale'), 'bossa v2': ('08ef15b5d', 'fu_bossa_village'), 'dorp in de nacht': ('58c7593ed', 'fu_rainforest'),
        'bleb v4-1': ('33f5c4cc4', 'gen::basis'), 'bleb v4-2': ('33f5c4cc4', 'gen::funk'), 'bleb v4-3': ('33f5c4cc4', 'gen::extra')}
# eigen nummers uit Ungrounded waarvan vastligt dat Jordi ze goedkeurde (Mewtwo: "super vet", Zacian: "prima")
UG = '6da62e55c'
UNGROUNDED = {n: (UG, 'grounded_vs_' + n) for n in 'zarude shaymin magikarp jirachi sickblik tornadus thundurus landorus lugia legendary ultra_beast mewtwo zacian'.split()}
EMERALD = ('vs_wild vs_trainer vs_gym_leader vs_rival vs_champion vs_elite_four vs_aqua_magma vs_aqua_magma_leader vs_frontier_brain vs_kyogre_groudon vs_regi '
           'vs_mew rg_vs_trainer rg_vs_wild rg_vs_gym_leader rg_vs_champion rg_vs_deoxys rg_vs_legend route101 route104 route110 route111 route113 route119 '
           'route120 littleroot oldale petalburg rustboro dewford slateport verdanturf fallarbor lilycove fortree sootopolis ever_grande cycling surf').split()


def oud(naam, rij):
    commit, f, stuk = (*rij, None)[:3]
    if f.startswith('gen:'):                                                             # nooit als MIDI bewaard: de generator van toen draaien
        _, soort, versie = f.split(':')
        with tempfile.TemporaryDirectory() as w:
            tar = subprocess.run(['git', 'archive', commit, 'tools/grounded', 'sound/voicegroups', 'sound/songs/midi/midi.cfg', 'docs/concept/muziek/rondetafel'], capture_output=True, check=True).stdout
            subprocess.run(['tar', 'x', '-C', w], input=tar, check=True)
            subprocess.run([sys.executable, 'tools/grounded/fu_bleb%s.py' % ('_' + soort if soort else ''), versie], cwd=w, check=True, capture_output=True)
            data = open(os.path.join(w, M % ('fu_bleb_' + versie)), 'rb').read()
    else:
        data = subprocess.run(['git', 'show', '%s:%s' % (commit, M % f)], capture_output=True, check=True).stdout if commit else None
    return naam, meet(f if not data or not f.startswith('gen:') else 'fu_vs_bleb', data, stuk, commit if commit == UG else None)


def toets():
    werk = [(k, n, r) for k, d in (('klacht', KLACHT), ('goed', GOED), ('ungrounded', UNGROUNDED), ('emerald', {e: (None, e) for e in EMERALD})) for n, r in d.items()]
    with Pool() as p:
        R = p.starmap(oud, [(n, r) for _, n, r in werk])
    G = collections.defaultdict(list)
    for (k, _, _), (n, r) in zip(werk, R):
        G[k].append((n, r))
    for k, v in G.items():
        print('\n%s (%d)            zinnetje thuis boog alleen deel leider  roep' % (k, len(v)))
        for n, r in sorted(v, key=lambda x: -x[1]['zinnetje']):
            print('  %-22s %7d%% %4d%% %4d%% %5d%% %10d%% %5d' % (n, *(100 * r[q] for q in ('zinnetje', 'thuis', 'boog', 'alleen', 'deel')), r['roep']))
        print('  %-22s %7d%% %4d%% %4d%% %5d%% %10d%%   in %d nummers' % ('GEMIDDELD', *(100 * mean(r[q] for _, r in v) for q in ('zinnetje', 'thuis', 'boog', 'alleen', 'deel')), sum(r['roep'] > 0 for _, r in v)))
    print('\nals "zinnetje in minstens x% van de frases" een alarm zou zijn:')
    for d in (.15, .25, .4, .5):
        print('  %2d%%: ' % (100 * d) + ', '.join('%s %d van %d' % (k, sum(r['zinnetje'] >= d for _, r in v), len(v)) for k, v in G.items()))


if __name__ == '__main__':
    if sys.argv[1:] == ['--toets']:
        toets()
        sys.exit()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for s in sys.argv[1:]:
        r = meet(s)
        print('%s: zinnetje %d%% van de frases | thuis %d%%, boog %d%%, geen andere eigen lijn %d%% | leider %d%% van de kracht | roep 1 b3 4 5 4 b3: %d keer' % (
            s, *(100 * r[q] for q in ('zinnetje', 'thuis', 'boog', 'alleen', 'deel')), r['roep']))
        print('  leider: %.0f pauzes per minuut | langste stuk zonder pauze %d noten, %.0f s | %.0f%% kleine stappen' % adem(s))
        for x in r['frases']:
            if x:
                print('  %d:%04.1f %-22s %3d%% %s%s | %s | andere lijnen: %s' % (*divmod(x['sec'], 60), x['klank'][:22], 100 * x['deel'], 'thuis ' if x['thuis'] else '      ',
                      'boog' if x['boog'] else '    ', ' '.join(NOOT[q % 12] for q in x['noten'][:12]), ', '.join(x['eigen']) or '-'))
