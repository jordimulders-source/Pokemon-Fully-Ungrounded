#!/usr/bin/env python3
"""Fully Ungrounded: hoe zijn de route-, stads- en gevechtsnummers van Emerald en FR/LG gebouwd? Meet per groep in de MIDI's van de repo (30 dec):
tempo, luslengte, melodie (noten per maat, stapgrootte, rust, bereik), bas (noten per maat, soorten tonen), akkoordwissels, hoeveel partijen, en wie er leidt.
Melodie = per halve maat de hoogste partij die beweegt. Grove maten, bedoeld om groepen te vergelijken. Uitslag: docs/concept/muziek/THEMA_ONDERZOEK.md.
Gebruik: python3.11 tools/grounded/thema_studie.py [song zonder mus_ ...]"""
import sys, collections, statistics as st, mido
G = {'route': 'route101 route104 route110 route111 route113 route119 route120 route122 rg_route1 rg_route3 rg_route11 rg_route24',
     'stad': 'littleroot oldale petalburg rustboro slateport verdanturf fallarbor fortree lilycove sootopolis dewford ever_grande rg_pallet rg_pewter rg_vermillion rg_celadon rg_fuchsia rg_cinnabar',
     'gevecht': 'vs_wild vs_trainer vs_gym_leader vs_champion vs_elite_four vs_rival vs_aqua_magma vs_aqua_magma_leader vs_kyogre_groudon vs_regi vs_frontier_brain rg_vs_wild rg_vs_trainer rg_vs_gym_leader rg_vs_champion'}
DR = {0, 47, *range(112, 128)}


def lees(s):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % s); q = m.ticks_per_beat; P = []; bpm = []; maat = 4; loop, eind = 0, 0
    for t in m.tracks:
        k, pg, on, N = 0, None, {}, []
        for x in t:
            k += x.time
            if x.type == 'set_tempo': bpm.append((k, mido.tempo2bpm(x.tempo)))
            if x.type == 'time_signature' and k == 0: maat = x.numerator * 4 / x.denominator
            if x.type in ('marker', 'text') and x.text.strip() in '[]' and x.text.strip():
                if x.text.strip() == '[': loop = k / q
                else: eind = k / q
            if x.type == 'program_change': pg = x.program
            if x.type in ('note_on', 'note_off'):
                if x.type == 'note_on' and x.velocity: on[x.note] = (k, pg)
                elif x.note in on:
                    a, g = on.pop(x.note); N.append((a / q, k / q, x.note, g))
        N = [n for n in N if n[3] not in DR]
        if N: P.append(sorted(N))
    return P, max((b for _, b in bpm), default=120), maat, loop, eind or max(n[1] for p in P for n in p)


def meet(s):
    P, bpm, maat, loop, eind = lees(s); L = (eind - loop) / maat
    P = [[n for n in p if loop - .01 <= n[0] < eind] for p in P]; P = [p for p in P if len(p) > 4]
    gem = lambda p: sum(n[2] for n in p) / len(p)
    bas = min(P, key=gem); rest = [p for p in P if p is not bas]; mel, wie = [], []
    for b in range(int(2 * L)):
        a, z = loop + b * maat / 2, loop + (b + 1) * maat / 2; c = [(i, [n for n in p if a - .01 <= n[0] < z - .01]) for i, p in enumerate(rest)]
        c = [(i, v) for i, v in c if len({n[2] for n in v}) >= 2]
        if c: i, v = max(c, key=lambda x: gem(x[1])); mel += v; wie.append(v[0][3])
    iv = [abs(b[2] - a[2]) for a, b in zip(mel, mel[1:])]; k = len(wie) / 2 or 1
    akk = 0; vorig = None                                               # akkoordwissel = andere laagste bastoon op tel 1 van een halve maat
    for b in range(int(2 * L)):
        a = loop + b * maat / 2; t = [n[2] % 12 for n in bas if abs(n[0] - a) < .1]
        if t and t[0] != vorig: akk += 1; vorig = t[0]
    akt = [sum(any(n[0] < a + .5 and n[1] > a for n in p) for p in P) for a in [loop + i * maat for i in range(int(L))]]
    return dict(bpm=bpm, maat=maat, maten=L, sec=L * maat * 60 / bpm, noten=len(mel) / k, stap=100 * sum(1 <= i <= 2 for i in iv) / max(1, len(iv)), sprong=100 * sum(i >= 5 for i in iv) / max(1, len(iv)),
                hoogst=max(n[2] for n in mel), bas=len(bas) / L, wissel=akk / L, partijen=st.mean(akt), klank=len(set(wie)), langste=max(collections.Counter(wie).values()) * 100 / len(wie), nps=len(mel) / k / (maat * 60 / bpm))


if __name__ == '__main__':
    a = sys.argv[1:]; H = 'bpm maat maten sec noten nps stap sprong hoogst bas wissel partijen klank langste'.split()
    print('%-22s' % '' + ''.join('%9s' % h for h in H))
    for g, l in ({'keuze': ' '.join(a)} if a else G).items():
        R = []
        for s in l.split():
            try: r = meet(s)
            except Exception as e: print('%-22s overgeslagen: %r' % (s, e)); continue
            R.append(r); print('%-22s' % s + ''.join('%9.1f' % r[h] for h in H))
        if R: print('%-22s' % ('== mediaan ' + g) + ''.join('%9.1f' % st.median(r[h] for r in R) for h in H))
