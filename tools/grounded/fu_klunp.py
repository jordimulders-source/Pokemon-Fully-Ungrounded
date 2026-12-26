#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Klunp, de leider van Bleb Florp. Alles over dit nummer: docs/concept/muziek/klunp/README.md
De intro is letterlijk die van de grunts (Jordi, 26 dec: "belangrijkste is dat de intro hetzelfde blijft"): dezelfde code, grunt(..., na=...).
Ronde 2 (26 dec), richtingen die Jordi "prima opties" vond; een ronde is 24 achtsten (4,2 s), te tellen als 8 x 3 of 12 x 2:
  k  kantelaar: basriff voorop, noten blijven gelijk, alleen de drums gaan van drieen naar tweeen
  h  hypnose: een figuurtje van zes achtsten stopt nooit, elke ronde komt er een andere laag bij
  c  allebei: het figuurtje stopt nooit, de basriff eronder, de drums kantelen
ronde 3 (Jordi: "of is de kantelaar ook nog het overwegen waard als die wat minder rustig begint?"):
  k2 kantelaar die er meteen vol in vliegt, dan log wordt en terugklapt
  hk hypnose waarin het log worden de aanloop is en het terugkantelen de klap
ronde 4 (Jordi: "zet ze eens tegenover elkaar met het hypnose idee, wel aantekening daar dat de hoge tonen meer als piano/synth klinken dan als gitaar"):
  v5 hypnose in 5/4 (3+3+2+2 achtsten)     v7 hypnose in 7/8 (3+2+2); verder zo gelijk mogelijk, climax in 4/4, daarna terug
  gitaren nooit boven HOOGST (de opnames gaan tot 77; daarboven worden ze opgerekt), geen gebroken akkoorden, opgedrukte snaren
ronde 5 (Jordi: "probeer met 4/4, 5/4 en 7/8"): p4 p5 p7 = hypnose van ronde 2 een octaaf lager met doorklinkende snaren; de drums tellen 4/4, 5/4 of
  7/8, het figuurtje van zes achtsten schuift erover; aanloop = krimpende maten 8-7-6-5 ("piramide"). p47 = 4/4 met een figuurtje van zeven, p74 = 7/4
heel = het hele nummer (26 dec, Jordi over clip 1 onder een gevecht: "ja echt een prima basis"): deel 1 = p47, stil, funky bas, en het figuurtje komt noot voor noot terug
(ronde 1, vier riffs in 7/8, viel af: "teveel hetzelfde nummer"; staat in git, v0.0.2133)
Gebruik: python3.11 tools/grounded/fu_klunp.py [k|h|c|k2|hk|v5|v7|p4|p5|p7|p47|p74|heel ...]  -> sound/songs/midi/mus_fu_klunp_<x>.mid"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_bleb import grunt, D, KICK, SNARE, TOMH, TOML, HAT, OPEN, CRASH2, RUIS, VOLGORDE
from fu_themes import drums

V, R = None, 'R'
N = 24
# basriff: lang-kort; het trapje komt van onderen naar huis (bij de grunts ligt het erboven, in de gitaar)
BAS = [0, V, 0, 3, V, 0, 5, V, 3, 0, V, -2, 0, V, 0, 7, V, 5, 3, V, -2, -1.5, -1, -.5]
# gitaar bij de kantelaar: eigen lange tonen, geen riff
GIT = [12, V, V, 15, V, V, 14, V, 12, 10, V, V, 12, V, V, 15, V, V, 17, V, V, 14, V, V]
FIG = [12, 7, 10, 12, 15, 10]                                       # zes achtsten: 2 x 3 en 3 x 2
HAAK = [19, V, V, V, 17, V, V, V]                                   # acht achtsten: loopt uit de pas met de zes
LAAG = [0, V, V, 0, V, V, 3, V, 5, V, V, 3, 0, V, V, 0, V, 7, 5, V, 3, V, -2, V]  # hypnose: de bas wandelt in lang-kort onder het figuurtje


HOOGST = 71
# figuurtje: kleine stappen, een keer omhoog en via het kwarttoontrapje thuis (steeds terugspringen naar de lage noot klonk als doom, Jordi); 7/8 is hetzelfde figuurtje met een hap eruit
MAAT = {'v5': dict(n=10, fig=[0, 3, 5, 7, V, 5, 3, 2.5, 2, 0], kick=(0, 2, 4, 6, 8), snare=(3, 8), acc=(0, 3, 6, 8),
                   bas=[0, V, 0, V, V, -2, 0, V, 3, V, 0, V, 0, V, V, 5, 3, V, -2, V], deel=(2, 2, 2, 2, 5, 2)),
        'v7': dict(n=7, fig=[0, 3, 5, 3, 2.5, 2, 0], kick=(0, 2, 5), snare=(3, 6), acc=(0, 3, 5),
                   bas=[0, V, 0, V, V, -2, V, 0, V, 0, 3, V, -2, V], deel=(2, 4, 4, 2, 4, 4))}
FIG4 = [0, 3, 5, 7, 5, 3, 2.5, 2]                                    # climax: hetzelfde figuurtje recht in 4/4


# drums: 5/4 = de 4/4 met een stap erbij, 7/8 = de 4/4 met een hap eruit; bas per twee maten
PMAAT = {'p4': dict(n=8, kick=(0, 4), snare=(2, 6), bas=[0, V, V, 0, V, V, 3, V, 0, V, V, 0, V, 5, 3, -2], deel=(2, 2, 4, 4, 4, 8)),
         'p5': dict(n=10, kick=(0, 4, 8), snare=(2, 6, 9), bas=[0, V, V, 0, V, 5, V, 3, V, -2, 0, V, V, 0, V, V, V, 3, V, -2], deel=(2, 2, 2, 4, 4, 6)),
         'p7': dict(n=7, kick=(0, 4), snare=(2, 6), bas=[0, V, V, 0, V, 3, V, 0, V, V, 0, 5, 3, -2], deel=(2, 2, 4, 6, 6, 8))}
PMAAT['p74'] = dict(n=14, kick=(0, 4, 8), snare=(2, 6, 10, 12), deel=(1, 2, 2, 2, 2, 4),       # 7/4: een 4/4 en een 3/4 aan elkaar
                    bas=[0, V, V, 0, V, V, 3, V, 5, V, V, 3, V, -2, 0, V, V, 0, V, V, V, 5, 3, V, 0, V, -2, V])
PMAAT['p47'] = PMAAT['heel'] = dict(PMAAT['p4'], fig=[12, 7, 10, 12, 15, 10, 5])


# tweede deel, funky bas in zestienden: (plek, toon, lengte). Anders dan bij de grunts: geen octaafsprong vooraan, maar een lange eerste
# toon, een gat en dan een loopje ervoor of erna. Zelfde toonladder als het figuurtje, met gaten waar dat straks doorheen past.
FUNK_A = [(0, 0, 3), (5, 7, 1), (6, 10, 2), (9, 7, 1), (10, 12, 3), (14, 10, 1), (15, 7, 1)]
FUNK_B = [(0, 5, 2), (3, 5.5, 1), (4, 7, 2), (7, 3, 2), (10, 3, 1), (11, 0, 2), (14, -2, 2)]
FUNK_C = [(0, 5, 2), (3, 5.5, 1), (4, 7, 2), (6, 10, 1), (7, 12, 2), (10, 15, 1), (11, 12, 1), (12, 10, 1), (13, 7, 1), (14, 5, 1), (15, 3, 1)]
FUNK = (FUNK_A, FUNK_B, FUNK_A, FUNK_C, FUNK_A, FUNK_B, FUNK_C)     # zeven maten: komt samen uit met het figuurtje
KLINK = lambda pat: [q - p for (p, *_), q in zip(pat, [x[0] for x in pat[1:]] + [16])]   # Jordi over v3: "weer het doom probleem, dat de noten te kort zijn"
PRIK = [[(3, 22), (8, 24), (12, 19)], [(6, 22), (9, 24), (13, 26)]]  # gitaar prikt in de gaten, boven de hoogte van het figuurtje
ZANG = [24, V, V, 22, V, 24, V, V, 27, V, 24, V, 22, V, 19, V]


def heel(a, L, fig, klink, drum, speel, slag, bekken, loop):
    """Jordi, 26 dec: hypnose opbouwen tot de drums tekeergaan, even volhouden, stil, "een extreem funky baslijn", weer opbouwen tot alles
    losgaat, en "heel slim transitioneren" naar de hypnose: het figuurtje komt noot voor noot terug (eerst 1 van de 7, dan 2, 3, 5, 7)
    terwijl de bas maat voor maat zijn oude patroon weer oppakt. Alles in blokken van zeven maten, dan vallen ze samen."""
    n = 8
    HOOG, LAAG2 = [7, V, V, V, 5, V, V, V], [3, V, V, V, 0, V, V, V]
    lijn = lambda part, t, r, m, v, sh=12: speel(part, t, (r * m * n)[:m * n], sh, v, len(r))
    gt = lambda t, m, v: klink(('git', 'akk'), t, (fig * (m * n))[:m * n], 0, v, len(fig))
    STIL = [V] * n
    BAS = PMAAT['heel']['bas']
    a.beurt.update(kreet=1)
    a.GITAAR = {**a.GITAAR, 'kreet': 1}                              # na de intro is het kreetspoor vrij: een gitaar erbij (twee past niet op de GBA)
    a.cc('kreet', a.t(L, 0), 7, 84); a.cc('kreet', a.t(L, 0), 10, 24)
    bas = lambda t, v: a.cc('bas', a.t(L, 2 * t), 7, v)              # in de climaxen de bas naar voren
    d = {}

    def funk(t, maten, v=118):                                       # maten = welke van de zeven de funky bas speelt
        for b in maten:
            pat = FUNK[b % 7]
            for (p, y, _), ln in zip(pat, KLINK(pat)):                # v4: elke toon klinkt door tot de volgende
                a.q('bas', L, 2 * (t + b * n) + p, ln, D - 12 + y, min(127, v + (8 if p == 0 else 0)))

    def groef(t, m, k):                                              # drums van het funkstuk: 0 kick en hihat, 1 snare, 2 zachte tikjes en open hihat
        for b in range(m):
            u = t + b * n
            slag('kick', u, [(0, 120), (3, 104), (5, 112)] + ([(7.5, 88)] if b % 2 else []), KICK)
            slag('hat', u, [(p / 2, 92 if p % 4 == 2 else 58) for p in range(0, 16, 2 if k < 2 else 1) if k < 2 or p not in (6, 14)], HAT)
            if k:
                slag('snare', u, [(2, 118), (6, 120)] + ([(3.5, 46), (4.5, 50), (7.5, 60)] if k > 1 else []), SNARE)
            if k > 1:
                slag('hat', u, [(3, 88), (7, 94)], OPEN)

    def prik(t, m, v):
        for b in range(m):
            for (p, y), ln in zip(PRIK[b % 2], KLINK(PRIK[b % 2])):    # v4: was een zestiende, "net te kort"
                a.q('haak', L, 2 * (t + b * n) + p, min(3, ln), D + y, v)

    def terug(t, m, wie, v):                                         # alleen deze noten van het figuurtje, op hun eigen plek
        for i in range(m * n):
            if i % 7 in wie:
                a.q(('git', 'akk')[i % 2], L, 2 * (t + i), 4 if i < m * n - 1 else 2, D + fig[i % 7], v + (12 if i % 7 == 0 else 0))

    t = 0; d['figuurtje'] = t                                         # deel 1: hypnose
    gt(t, 21, 98); drum(2 * n, 2, 0); bekken(2 * n, 88)
    d['beat'] = t = 4 * n; drum(t, 6, 1); bekken(t, 96)
    d['open hihat'] = t = 10 * n; drum(t, 4, 2); bekken(t, 104); lijn('haak', t, HOOG, 4, 94)
    d['dubbel'] = t = 14 * n; drum(t, 7, 3); bekken(t, 110); lijn('haak', t, HOOG, 7, 96); lijn('oct', t, LAAG2, 7, 92)
    t = 21 * n; d['piramide'] = t; t = loop(t, (8, 7, 6, 5), True); d['climax 1'] = t
    gt(t, 14, 106); drum(t, 14, 4); lijn('haak', t, HOOG, 14, 100); lijn('oct', t, LAAG2, 14, 98)
    bas(t, 127); lijn('kreet', t, BAS, 14, 100, 0)   # gitaar speelt de bas een octaaf hoger mee
    for b in range(0, 14, 2):
        bekken(t + b * n, 116)
    t += 14 * n; d['stil'] = t                                        # een klap en dan niets
    slag('kick', t, [(0, 124)], KICK); slag('snare', t, [(0, 114)], SNARE); bekken(t, 112)
    bas(t, 108); a.q('bas', L, 2 * t, 3, D - 12, 120); a.q('git', L, 2 * t, 3, D + 12, 112)
    t += n; d['funky bas alleen'] = t                                 # deel 2
    funk(t, range(7), 122); groef(t + 4 * n, 3, 0)
    t += 7 * n; d['funk, beat'] = t; bekken(t, 100)
    funk(t, range(7)); groef(t, 7, 1); prik(t + 3 * n, 4, 92)
    t += 7 * n; d['funk, vol'] = t; bekken(t, 104)
    funk(t, range(7)); groef(t, 7, 2); prik(t, 7, 98); lijn('oct', t, ZANG, 7, 92, 0)
    t += 7 * n; d['funk los, 1 van 7'] = t; bekken(t, 114)
    funk(t, range(7)); drum(t, 7, 3, STIL); prik(t, 7, 100); lijn('oct', t, ZANG, 7, 96, 0); terug(t, 7, (0,), 84)
    t += 7 * n; d['overgang, 2 en 3 van 7'] = t                       # climax: figuurtje groeit, bas geeft zijn maten een voor een terug
    bas(t, 127)
    drum(t, 7, 4, STIL); funk(t, (0, 1, 2, 3, 4, 5, 6)); prik(t, 7, 100); terug(t, 3, (0, 3), 90)
    for i in range(24, 56):                                          # 24 achtsten verder: het figuurtje telt gewoon door
        if i % 7 in ((0, 3, 5) if i < 40 else (0, 2, 3, 5, 6)):
            a.q(('git', 'akk')[i % 2], L, 2 * (t + i), 4 if i < 55 else 2, D + fig[i % 7], 94 + (12 if i % 7 == 0 else 0))
    lijn('oct', t, ZANG, 4, 96, 0)
    t += 7 * n; d['overgang, hele figuurtje'] = t
    drum(t, 7, 4, STIL); gt(t, 7, 102); funk(t, (0, 2, 4), 112)
    for b in (1, 3, 5, 6):
        speel('bas', t + b * n, (PMAAT['heel']['bas'] * 7)[b * n:(b + 1) * n], -12, 120, n)
    lijn('oct', t + 2 * n, LAAG2, 5, 92); prik(t, 3, 92); lijn('haak', t + 4 * n, HOOG, 3, 94)
    lijn('kreet', t, LAAG2, 7, 90, 24)
    t += 7 * n; d['weer hypnose'] = t
    gt(t, 14, 110); drum(t, 14, 4); lijn('oct', t, BAS, 14, 104, 0)
    klink(('kreet', 'haak'), t, (fig * 16)[:14 * n], 12, 100, len(fig))   # grootste moment: het figuurtje ook een octaaf hoger, doorklinkend
    for b in range(-14, 14):
        if b < 0 or b % 2 == 0:                                      # elke maat past hier niet meer: een klank te veel op de GBA
            a.n('crash', L, 2 * (t + b * n), 10 if b < 0 else 5, CRASH2, 118 if b % 2 == 0 else 98)
        if b >= 0:
            slag('tom', t + b * n, [(3, 92), (3.5, 84), (6, 100)] if b % 2 else [(5, 92), (6, 100), (7, 106)], TOMH if b % 4 < 2 else TOML)
    t += 14 * n; d['landing'] = t; d['lus'] = t + n
    print('tijden:', ', '.join('%s %d:%04.1f' % (k, *divmod(7.674 + v * 30 / 172, 60)) for k, v in d.items()))
    return t


def piramide(a, L, M, speel, slag, bekken, x):
    n, fig = M['n'], M.get('fig', FIG)
    a.cc('akk', a.t(L, 0), 7, 84); a.cc('akk', a.t(L, 0), 10, 50)

    def klink(delen, t, tonen, sh, vel, acc=6):                      # om en om op twee sporen: elke snaar klinkt door over de volgende heen
        for i, y in enumerate(tonen):
            a.q(delen[i % 2], L, 2 * (t + i), 4 if i < len(tonen) - 1 else 2, D + sh + y, vel + (12 if i % acc == 0 else 0))

    def drum(t, m, k, bas=None):
        """De riff herhaalt, de drums klimmen (Jordi: "de drums en bekkens zoals angine doen wanneer een ritme established is, zijn ook heel
        belangrijk"; zelfde trappen als lang_drums): 0 kick, 1 gewone beat, 2 open hihat, 3 dubbel zo snel, 4 = 3 met vullingen en ruis."""
        g = (.86, .88, .94, 1, 1.05)[k]
        zet = lambda d, u, ps, nt: slag(d, u, [(p, min(127, int(v * g))) for p, v in ps], nt)
        half = range(0, n, 2)
        for b in range(m):
            u = t + b * n
            if k < 3:
                zet('kick', u, [(p, 120) for p in M['kick']] + ([(3, 92)] if k == 2 else []), KICK)
                if k:
                    zet('snare', u, [(p, 118) for p in M['snare']] + ([(4.5, 60), (n - .5, 64)] if k == 2 else []), SNARE)
            else:                                                    # snare op elke tel ertussen
                zet('kick', u, [(p, 122 if p % 4 == 0 else 114) for p in half], KICK)
                zet('snare', u, [(p, 120) for p in range(1, n, 2)] + ([(p + .5, 66) for p in range(2, n, 4)] + [(n - .5, 84)] if k == 4 else []), SNARE)
            if k == 2:
                zet('hat', u, [(p, 72) for p in half], HAT); zet('hat', u, [(p, 94) for p in range(1, n, 2)], OPEN)
            elif k == 1:
                zet('hat', u, [(p, 90 if p % 2 == 0 else 62) for p in range(n)], HAT)
            elif k == 3:                                             # het bekken gaat ruisen
                for p in half:
                    a.n('ruis', L, 2 * (u + p), 2 * min(2, n - p), RUIS, 114 if p == 0 else 94)
            elif k == 4:
                for p in range(n):
                    a.n('ruis', L, 2 * (u + p), 2, RUIS, 122 if p == 0 else 112 if p % 2 == 0 else 94)
        speel('bas', t, ((bas or M['bas']) * m)[:m * n], -12, 120, n)

    def loop(t, rijtje, vul=False):                                              # piramide: elke maat een hap korter; het figuurtje begint steeds opnieuw
        i = 0
        for m in rijtje:
            klink(('git', 'akk'), t, (fig * 2)[:m], 0, 104, len(fig))
            klink(('oct', 'haak') if i % 2 == 0 else ('haak', 'oct'), t, [(i + j) / 2 for j in range(m)], 12, 90, m)
            if m != rijtje[-1]:
                bekken(t, 104); slag('kick', t, [(p, 122 if p == 0 else 104) for p in range(0, m, 2)], KICK)
                slag('snare', t, [(p, 100 + 2 * p) for p in range(1, m, 2)], SNARE); speel('bas', t, [0] + [V] * (m - 3) + [-2, V], -12, 122, m)
            elif vul:                                                    # v4 (Jordi: "lichte stilte" net voor de climax): bas en trap klinken door
                speel('bas', t, [0] + [V] * (m - 3) + [-2, V], -12, 124, m); bekken(t, 104)
                slag('snare', t + m - 2, [(j / 2, 80 + 14 * j) for j in range(4)], SNARE); slag('kick', t, [(0, 122), (2, 110)], KICK)
            else:                                                        # het gat: alleen gitaren, dan een korte roffel
                for j in range(4):
                    a.n('snare', L, 2 * (t + m - 2) + j, .75, SNARE, 80 + 14 * j)
            t += m; i += m
        return t

    if x == 'heel':
        return heel(a, L, fig, klink, drum, speel, slag, bekken, loop)
    A, B, C, D2, E, K = M['deel']
    rij = lambda m: (fig * (m * n))[:m * n]
    haak = lambda part, t, r, m, v: speel(part, t, (r * m * n)[:m * n], 12, v, 8)
    HOOG, LAAG2 = [7, V, V, V, 5, V, V, V], [3, V, V, V, 0, V, V, V]
    totaal = (A + B + C + D2 + E) * n
    klink(('git', 'akk'), 0, rij(totaal // n), 0, 98, len(fig))        # elke stap een instrument erbij
    t = A * n; drum(t, B, 0); bekken(t, 88)                           # bas en kick
    t += B * n; drum(t, C, 1); bekken(t, 96)                          # gewone beat
    t += C * n; drum(t, D2, 2); bekken(t, 104); haak('haak', t, HOOG, D2, 94)   # open hihat, tweede gitaar
    t += D2 * n; drum(t, E, 3); bekken(t, 112); haak('haak', t, HOOG, E, 96); haak('oct', t, LAAG2, E, 92)   # dubbel zo snel, derde gitaar
    for b in range(E):
        slag('tom', t + b * n, [(p, 96) for p in (3, 6)], TOMH if b % 2 else TOML)
    t = totaal
    t = loop(t, (8, 7, 6, 5))
    klink(('git', 'akk'), t, rij(K), 0, 106, len(fig))
    drum(t, K, 4)
    for b in range(0, K, 2):
        bekken(t + b * n, 118)
    haak('haak', t, HOOG, K, 100); haak('oct', t, LAAG2, K, 98)
    return t + K * n


def oneven(a, L, M, speel, slag, bekken, hoogst):
    n, fig = M['n'], M['fig']
    t = 0
    acc = lambda i: 12 if i % n in M['acc'] else 0

    def druk(t, lengte, stap=4):                                    # tweede gitaar: snaar een hele toon opgedrukt, patroon van vier achtsten
        for p in range(0, lengte, stap):
            if p + 3 > lengte:
                break
            laag = (p // stap) % 2
            a.q('haak', L, 2 * (t + p + 1), 5, D + 12 + (10 if not laag else 5), 98)
            b = a.t(L, 2 * (t + p + 1))
            a.kw['haak'] += [(b + a.t(0, 1) // 2 * i, v) for i, v in ((1, .7), (2, 1.4), (3, 1.99))]

    def maten(t, m, k):
        for b in range(m):
            u = t + b * n
            for i, y in enumerate(fig):
                if y is not V:
                    a.q('git', L, 2 * (u + i), 4 if fig[(i + 1) % n] is V else 2, D + 12 + y, 96 + acc(i))
            if k:
                slag('kick', u, [(p, 122 if p == 0 else 108) for p in M['kick']], KICK)
            if k > 1:
                slag('snare', u, [(p, 120) for p in M['snare']] + ([(n - 1.5, 66), (n - .5, 74)] if k > 2 else []), SNARE)
                slag('hat', u, [(p, 92 if p in M['acc'] else 64) for p in range(n)], HAT)
            elif k:
                slag('tom', u, [(p, 92) for p in M['acc'][1:]], TOML)
        if k:
            for b in range(0, m, 2):
                speel('bas', t + b * n, M['bas'], -12, 120, n)

    A, B, C, T, K, F = M['deel']
    maten(t, A, 0); t += A * n
    maten(t, B, 1); bekken(t, 96); t += B * n
    maten(t, C, 2); bekken(t, 104); druk(t, C * n); t += C * n
    maten(t, T, 3); bekken(t, 104)                                  # trap in kwarttonen, dubbel aangeslagen, en dan het gat
    e, gat = T * n, 4
    for i in range(e - gat):
        y = round(24 * i / (e - gat - 1)) / 2
        for j in (0, 1):
            a.q('oct', L, 2 * (t + i) + j, 1, D + 12 + y, 96 - 12 * j)
    van, tot = a.t(L, 2 * (t + e - gat)), a.t(L, 2 * (t + e))
    for d in ('kick', 'snare', 'hat', 'tom', 'bas'):
        a.parts[d] = [z for z in a.parts[d] if not van <= z[0] < tot]
    a.kw['bas'] = [z for z in a.kw['bas'] if not van <= z[0] < tot]
    for z in a.parts['bas']:
        if z[0] < van < z[1]:
            z[1] = van
    for i in range(4):
        a.n('snare', L, 2 * (t + e - 2) + i, .75, SNARE, 80 + 14 * i)
    t += e
    for b in range(K):                                               # climax: recht en breed, de bas loopt eronder weg
        u = t + 8 * b
        for part, v in (('git', 104), ('oct', 92)):
            for i, y in enumerate(FIG4):
                a.q(part, L, 2 * (u + i), 2, D + 12 + y, v + (12 if i in (0, 3, 6) else 0))
        r = (0, 3, 5, -2, 0)[b]
        speel('bas', u, [r, V, r, r, V, r, r, r], -12, 120, 8)
        slag('kick', u, [(0, 124), (3, 100), (4, 118), (7, 96)], KICK); slag('snare', u, [(2, 120), (6, 126)] + ([(4.5, 60), (7.5, 70)] if b > 1 else []), SNARE)
        for p in range(0, 8, 2 if b < 2 else 1):
            a.n('ruis', L, 2 * (u + p), 4 if b < 2 else 2, RUIS, 118 if p % 4 == 0 else 98)
        if b % 2 == 0:
            bekken(u, 112)
    druk(t, 8 * K, 8); t += 8 * K
    maten(t, F, 3); bekken(t, 112); druk(t, F * n)
    for i in range(F * n):                                           # en terug in de oneven maat, iedereen op het figuurtje
        if fig[i % n] is not V:
            a.q('oct', L, 2 * (t + i), 4 if fig[(i + 1) % n] is V else 2, D + 12 + fig[i % n], 92 + acc(i))
        if i % n in M['acc']:
            a.n('ruis', L, 2 * (t + i), 4, RUIS, 112)
    t += F * n
    top = max(z[2] + (2 if p == 'haak' else 1) for p in ('git', 'haak', 'oct') for z in a.parts[p] if z[0] >= a.t(L, 0))
    assert top - 1 <= hoogst, top
    return t


def clip(x):
    def na(a, L):
        def speel(part, t, rij, sh, vel, acc=6):
            i = 0
            while i < len(rij):
                j = i + 1
                while j < len(rij) and rij[j] is V:
                    j += 1
                if rij[i] is not V and rij[i] != R:
                    a.q(part, L, 2 * (t + i), 2 * (j - i), D + sh + rij[i], vel + (12 if i % acc == 0 else 0))
                i = j

        # na de intro (die blijft gelijk): bas naar voren, het figuurtje eronder; zonder dit was de bas in de opname 0-19% van de tijd te horen
        for part, v in (('bas', 108), ('git', 92 if x[0] == 'k' else 84 if x in MAAT or x in PMAAT else 70), ('haak', 92), ('oct', 88)):
            a.cc(part, a.t(L, 0), 7, v)

        def slag(part, t, ps, noot):
            drums(a, part, L, [(2 * (t + p), v) for p, v in ps], noot)

        def bekken(t, v=104):
            a.n('crash', L, 2 * t, 10, CRASH2, v)

        def ruis(t, stap):
            for p in range(0, N, stap):
                a.n('ruis', L, 2 * (t + p), 2 * stap, RUIS, 116 if p % 6 == 0 else 98)

        def drie(t, vol=0):                                        # log: de tel is drie achtsten (115 per minuut), snare half zo vaak
            for b in (t, t + 12):
                slag('kick', b, [(0, 124), (5, 96)] + ([(8, 88), (9, 112)] if vol else [(9, 104)]), KICK)
                slag('snare', b, [(6, 122)] + ([(11, 64), (11.5, 76)] if vol else []), SNARE)
                slag('hat', b, [(p, 90 if p % 3 == 0 else 62) for p in range(12) if p % 3 != 1], HAT)
                if vol:
                    slag('tom', b, [(2, 88), (3, 104), (8, 92)], TOML)

        def twee(t, vol=0):                                        # gekanteld: de tel is twee achtsten (172), noten even snel
            for b in range(t, t + N, 8):
                slag('kick', b, [(0, 122), (4, 116)] + ([(3, 92), (7, 92)] if vol else [(3, 88)]), KICK)
                slag('snare', b, [(2, 118), (6, 122)] + ([(4.5, 60), (7.5, 66)] if vol else []), SNARE)
                if vol < 2:
                    slag('hat', b, [(p, 92) for p in (1, 3, 5, 7)], OPEN); slag('hat', b, [(p, 72) for p in (0, 2, 4, 6)], HAT)

        def omslag(t):                                             # laatste vier achtsten: de roffel telt al in de nieuwe maat
            for i in range(8):
                a.n('snare', L, 2 * (t + N - 4) + i, .75, SNARE, 60 + 8 * i)

        if x == 'k':
            speel('bas', 0, BAS, -12, 116, 3); slag('kick', 0, [(p, 118) for p in range(0, 24, 6)], KICK); slag('tom', 0, [(p, 84) for p in (15, 17, 18, 20, 21, 23)], TOML)
            speel('bas', N, BAS, -12, 116, 3); drie(N); bekken(N, 92)
            speel('bas', 2 * N, BAS, -12, 116, 3); speel('git', 2 * N, GIT, 12, 100); drie(2 * N, 1); bekken(2 * N); omslag(2 * N)
            for k in (3, 4):
                speel('bas', k * N, BAS, -12, 116, 2); speel('git', k * N, GIT, 12, 100, 4); twee(k * N, k - 3 and 2); bekken(k * N)
            speel('oct', 4 * N, [V if y is V else y + 7 if y != 14 else 19 for y in GIT], 12, 92); ruis(4 * N, 2)
            speel('bas', 5 * N, BAS, -12, 122, 3); speel('git', 5 * N, BAS, 12, 104, 3); speel('oct', 5 * N, GIT, 24, 92); drie(5 * N, 1); ruis(5 * N, 3); bekken(5 * N, 112)
        elif x == 'h':
            for k in range(6):
                t = k * N
                speel('git', t, FIG * 4, 12 if k < 5 else 12, 100 if k in (0, 5) else 90)
                if k:
                    speel('bas', t, LAAG, -12, 116, 24)
                    slag('kick', t, [(p, 120) for p in range(0, N, 4 if k < 4 else 2)], KICK)
                if k > 1:
                    speel('haak', t, HAAK * 3, 12, 88, 8)
                    slag('tom', t, [(p, 90 if p % 8 == 3 else 74) for p in range(N) if p % 8 in (3, 6)], TOMH)
                if k > 2:
                    slag('snare', t, [(p, 118) for p in range(2, N, 4)], SNARE)
                    slag('hat', t, [(p / 2, 82 if p % 2 == 0 else 52) for p in range(2 * N)] if k < 5 else [], HAT)
                if k == 4:                                          # een trap die de hele ronde klimt, een octaaf in kwarttonen
                    speel('oct', t, [12 + i / 2 for i in range(N)], 12, 88, 4)
                if k == 5:
                    speel('oct', t, FIG * 4, 24, 96); ruis(t, 2)
                if k:
                    bekken(t, 84 + 6 * k)
            omslag(4 * N)
        elif x in MAAT or x in PMAAT:
            pass
        elif x in ('k2', 'hk'):
            hyp = x == 'hk'
            for k in range(6):
                t = k * N
                log = k in ((3,) if hyp else (2, 3))
                gat = 4 if k == 3 else 0                            # vlak voor de klap valt alles weg behalve de gitaar
                kort = lambda rij: rij[:N - gat] + [R] * gat
                speel('git', t, FIG * 4 if hyp else GIT, 12, 104 if k == 0 or gat else 96, 3 if log else 2)
                if k or not hyp:
                    speel('bas', t, kort(BAS), -12, 120, 3 if log else 2)
                bekken(t, 112 if k in (0, 4) else 96)
                if log:
                    drie(t, 1)
                elif hyp and k == 0:
                    slag('kick', t, [(p, 120) for p in range(0, N, 2)], KICK)
                else:
                    twee(t, 2 if k > 3 else 1 if k or not hyp else 0)
                if k > 3:
                    ruis(t, 2)
                if gat:                                            # drums stil in het gat, dan een korte roffel
                    for d in ('kick', 'snare', 'hat', 'tom'):
                        a.parts[d] = [e for e in a.parts[d] if not a.t(L, 2 * (t + N - gat)) <= e[0] < a.t(L, 2 * (t + N))]
                    for i in range(4):
                        a.n('snare', L, 2 * (t + N - 2) + i, .75, SNARE, 80 + 14 * i)
                    speel('oct', t, [12 + i / 2 for i in range(N - gat)], 12, 92, 4)
                elif k > 3:
                    speel('oct', t, FIG * 4 if hyp else BAS, 24, 96, 2)
                if k in (1, 2, 4, 5):
                    speel('haak', t, HAAK * 3, 12, 92, 8)
        else:
            for k in range(6):
                t = k * N
                drieen = k in (1, 2, 5)
                speel('git', t, FIG * 4, 12, 100 if k == 0 else 90, 3 if k < 3 or k == 5 else 2)
                if k:
                    speel('bas', t, BAS, -12, 118, 3 if drieen else 2); bekken(t, 88 + 4 * k)
                if k in (2, 3, 4):
                    speel('haak', t, [19, V, V, V, V, V, 17, V, V, V, V, V] * 2, 12, 88, 12)
                if drieen:
                    drie(t, k > 1)
                elif k:
                    twee(t, (k - 3) * 2)
                if k == 4:
                    ruis(t, 2); speel('oct', t, FIG * 4, 24, 88, 2)
                if k == 5:
                    ruis(t, 3); speel('oct', t, BAS, 24, 96, 3)
            omslag(2 * N)
        t = 6 * N                                                  # thuis
        if x in MAAT:
            t = oneven(a, L, MAAT[x], speel, slag, bekken, HOOGST)
        if x in PMAAT:
            t = piramide(a, L, PMAAT[x], speel, slag, bekken, x)
        for part, sh in (('git', 12), ('bas', -12), ('oct', 0 if x in MAAT or x in PMAAT else 24)):
            a.q(part, L, 2 * t, 8, D + sh, 116)
        slag('kick', t, [(0, 122)], KICK); slag('snare', t, [(0, 114)], SNARE); bekken(t, 112)
        a.build(L, L + (t + 8) / 8, VOLGORDE)
    grunt('vs_klunp' if x == 'heel' else 'klunp_' + x, 'lang', 2, True, 'd1', na=na)


if __name__ == '__main__':
    for x in sys.argv[1:] or ('k', 'h', 'c', 'k2', 'hk', 'v5', 'v7', 'p4', 'p5', 'p7', 'p47', 'p74', 'heel'):
        clip(x)
