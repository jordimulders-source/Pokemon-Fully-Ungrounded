#!/usr/bin/env python3
"""Fully Ungrounded: de eerste originele schetsen op de gedeelde instrumentenset (fu_samples.py, voicegroup `fu`).

Jordi (22 okt): geen nummers namaken, alles origineel in Zuid-/Latijns-Amerikaanse stijlen, één gedeelde set
instrumenten. Dit script maakt MIDI's (elk loopbaar, met loopmarkers):
  611 MUS_FU_DEMO       instrumentendemo: elk instrument los (zie docs/concept/muziek/previews/README.md)
  612 MUS_FU_ALTIPLANO  route op de altiplano: huayno (zampoña's, quena, charango-rasgueo, bombo)
  617 MUS_FU_VS_TRIO    Battle! legendary trio (Kunturay, Pumakay, Yakuray): folk/power metal, gitaar voorop, fluiten steunen
Gebruik: python3 tools/grounded/fu_themes.py [naam ...]   (namen: demo altiplano trio)"""
import os, sys
import mido
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from musiclib import dedupe, detach, allocate, releases, release_ticks, Song

VG = 'fu'
TPB = 48
S = TPB // 4                   # een 16e
BAR = TPB * 4
MID = 'sound/songs/midi/'

NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    """'A4', 'C#5', 'Bb3' -> midi-noot (C4 = 60)."""
    n = NOTE[name[0]]
    rest = name[1:]
    while rest and rest[0] in '#b':
        n += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + n


# drumkit (sound/voicegroups/drumsets/fu.inc)
KICK, SNARE, CLAP, BOMBO, ARO, CAJ_B, CAJ_S, BONGO_H, BONGO_L, CONGA_S, CONGA_O, TUMBA, GUIRO_L, GUIRO_S, SHAKER, \
    CLAVES, COWBELL, CRASH, CAIXA, HH_C, HH_O, SURDO_L, SURDO_H, TAMBORIM, AGOGO_H, AGOGO_L, APITO = range(36, 63)

CHORD = {   # naam -> (grondtoon-pc, akkoordtonen-pc)
    'Am': (9, (9, 0, 4)), 'C': (0, (0, 4, 7)), 'G': (7, (7, 11, 2)), 'Em': (4, (4, 7, 11)), 'E': (4, (4, 8, 11)),
    'F': (5, (5, 9, 0)), 'D': (2, (2, 6, 9)), 'B7': (11, (11, 3, 6, 9)), 'Dm': (2, (2, 5, 9)), 'Bb': (10, (10, 2, 5)),
    'Gm': (7, (7, 10, 2)), 'A': (9, (9, 1, 4)), 'B': (11, (11, 3, 6)), 'E7': (4, (4, 8, 11, 2)), 'D7': (2, (2, 6, 9, 0)), 'A7': (9, (9, 1, 4, 7)),
}


def place(pc, lo):
    """Toonhoogteklasse pc op de eerste noot >= lo."""
    n = lo + (pc - lo) % 12
    return n


class Arr:
    """Een arrangement: partijen met noten [start, eind, noot, vel] in ticks, plus extra MIDI-events en CC's."""

    def __init__(self, name, bpm, tracks):
        self.name, self.bpm, self.tracks = name, bpm, tracks       # tracks: [(naam, programma, vol, pan, soort)]
        self.parts = {t[0]: [] for t in tracks}
        self.extra = {t[0]: [] for t in tracks}
        self.ccs = {t[0]: [] for t in tracks}
        self.kind = {t[0]: t[4] for t in tracks}
        self.prog = {t[0]: t[1] for t in tracks}

    @staticmethod
    def t(bar, pos):
        return int(round(bar * BAR + pos * S))

    def n(self, part, bar, pos, ln, note, vel):
        s, e = self.t(bar, pos), self.t(bar, pos + ln)
        ev = [s, max(s + 2, e), note, max(1, min(127, int(vel)))]
        self.parts[part].append(ev)
        return ev

    def line(self, part, bar, text, vel=100, shift=0, legato=0.88, accent=8):
        """'E5:2 D5:1 r:2 ...' (lengtes in 16en) vanaf maat `bar`; loopt door over maatgrenzen. Korte noten
        staccato, lange legato; accent op de tel."""
        pos, out = 0.0, []
        for tok in text.split():
            nm, d = tok.split(':')
            d = float(d)
            if nm != 'r':
                ln = d * legato if d >= 2 else min(d, 0.75)
                v = vel + (accent if pos % 4 == 0 else 0)
                out.append(self.n(part, bar, pos, ln, p(nm) + shift, v))
            pos += d
        return out

    def copy_to(self, part, notes, shift=0, vel=0):
        out = []
        for s, e, n, v in notes:
            ev = [s, e, n + shift, max(1, min(127, v + vel))]
            self.parts[part].append(ev)
            out.append(ev)
        return out

    def cc(self, part, tick, ctrl, val):
        self.ccs[part].append((tick, ctrl, val))

    def vibrato(self, part, depth=30, speed=44, min_len=5, delay=3):
        """Vibrato (CC1, MOD) op lange noten van een partij, na een korte aanzet; terug op 0 bij de volgende noot."""
        ev = [(0, mido.Message('control_change', control=21, value=speed)),
              (0, mido.Message('control_change', control=1, value=0))]
        notes = sorted(self.parts[part])
        for i, (s, e, n, v) in enumerate(notes):
            if e - s >= min_len * S:
                nxt = notes[i + 1][0] if i + 1 < len(notes) else e + TPB
                ev.append((s + delay * S, mido.Message('control_change', control=1, value=depth)))
                ev.append((nxt, mido.Message('control_change', control=1, value=0)))
        self.extra[part] += ev

    def bends(self, part, items, rng=12):
        """Pitch bends: items = [(start_tick, eind_tick, halve tonen, stappen)], terug naar 0 op `reset`."""
        ev = [(0, mido.Message('control_change', control=20, value=rng)), (0, mido.Message('pitchwheel', pitch=0))]
        for s, e, semis, steps, reset in items:
            for k in range(1, steps + 1):
                val = int(round(8191 * semis / rng * k / steps)) if semis > 0 else int(round(8192 * semis / rng * k / steps))
                ev.append((s + (e - s) * k // steps, mido.Message('pitchwheel', pitch=max(-8192, min(8191, val)))))
            ev.append((reset, mido.Message('pitchwheel', pitch=0)))
        self.extra[part] += ev

    def build(self, loop, end, order, mixvol=None):
        rel = releases(VG)
        tail = {}
        for name, prog, vol, pan, kind in self.tracks:
            if kind == 'ds':
                r = rel.get(prog)
                tail[name] = release_ticks(r if r is not None else 200, TPB, self.bpm)
            elif kind == 'drum':
                tail[name] = 3
        eind = dict(tail)
        for k, fn in getattr(self, 'tails', {}).items():       # {partij: f(tick, standaard)}: uitklinktijd na een klankwissel
            eind[k] = lambda s, fn=fn, d=tail[k]: fn(s, d)
        for k in self.parts:
            self.parts[k] = dedupe(self.parts[k])
        for name, prog, vol, pan, kind in self.tracks:
            if kind == 'ds' and name not in getattr(self, 'ring', ()):      # ring = noten mogen in elkaar doorklinken
                van, gap = getattr(self, 'breed', {}).get(name, (1 << 30, 0))   # breed = {partij: (tick, gat)}: vanaf daar langer aangehouden noten
                ev = detach(self.parts[name], tail[name])
                if 0 < van < 1 << 30:
                    ev = [e for e in ev if e[0] < van] + detach([e for e in self.parts[name] if e[0] >= van], gap)
                self.parts[name] = ev
        ds = {k: self.parts[k] for k in order}
        missing = [t[0] for t in self.tracks if t[4] in ('ds', 'drum') and t[0] not in order and self.parts[t[0]]]
        assert not missing, 'niet in de stemverdeler: %s' % missing
        kept = allocate(ds, order, eind)
        print('%s: %d sporen, %.1f s intro, %.1f s loop' % (self.name, len(self.tracks), loop * 240 / self.bpm,
                                                              (end - loop) * 240 / self.bpm))
        for k in order:
            n = len(ds[k])
            gone = sorted({e[0] // BAR for e in ds[k] if e not in kept[k]})
            if n:
                print('  %-8s %4d noten, %3d vallen weg (%.1f%%)%s' % (k, n, n - len(kept[k]), 100 * (n - len(kept[k])) / n,
                                                                     ' maten %s' % gone[:12] if gone else ''))
            self.parts[k] = kept[k]
        lost = sum(len(ds[k]) - len(kept[k]) for k in order)
        if getattr(self, 'strict', False) and lost:            # Jordi 22 dec: wat wegvalt niet toevoegen, we bouwen voor de GBA
            for k in order:
                gone = [(e[0] // BAR, e[0] % BAR / S, e[2]) for e in ds[k] if e not in kept[k]]
                if gone:
                    print('  WEG', k, gone)
            sys.exit('%s: %d noten passen niet op de GBA; schrap ze in de partij' % (self.name, lost))
        song = Song(TPB, 500000)
        song.tempo(0, getattr(self, 'start_bpm', self.bpm) / 120)   # start_bpm: intro in een ander tempo dan de loop
        for bar_, bpm_ in getattr(self, 'tempo_changes', []):
            song.tempo(bar_ * BAR, bpm_ / 120)
        song.loop = (int(loop * BAR), int(end * BAR))
        assert len(self.tracks) <= 16
        for ch, (name, prog, vol, pan, kind) in enumerate(self.tracks):
            ccs = sorted(self.ccs[name], key=lambda c: (c[0], str(c[1])))
            song.add(self.parts[name], prog, vol, ch, pan, extra=self.extra[name], ccs=ccs)
        path = MID + 'mus_fu_%s.mid' % self.name
        song.save(path, int(end * BAR))
        print('  ->', path)


def drums(a, part, bar, pattern, note, vel=100, ln=0.75):
    """pattern = posities (16en) of [(pos, vel)]."""
    for x in pattern:
        pos, v = (x, vel) if not isinstance(x, tuple) else x
        a.n(part, bar, pos, ln, note, v)


def strum(a, part, bar, chord, pattern, lo=57, shift=0):
    """Rasgueo met de kwintakkoord-sample: één noot per slag, grondtoon tussen lo en lo+11."""
    root = place(CHORD[chord][0], lo) + shift
    for pos, ln, v in pattern:
        a.n(part, bar, pos, ln, root, v)


# ======================================================================================================================
# 611: instrumentendemo
# ======================================================================================================================
def demo():
    """Elk instrument los, in een vaste volgorde; de tijdstempels staan in de README (print)."""
    bpm = 150
    a = Arr('demo', bpm, [('mel', 73, 127, 64, 'ds'), ('chd', 26, 120, 64, 'ds'), ('dr', 127, 127, 64, 'drum'),
                          ('psg', 121, 70, 64, 'psg')])
    segs, bar = [], 0

    def seg(title, bars):
        nonlocal bar
        segs.append((bar, title))
        b = bar
        bar += bars
        return b

    def prog(part, b, pr):
        a.cc(part, a.t(b, 0), 'prog', pr)

    b = seg('quena (73)', 2); prog('mel', b, 73)
    a.line('mel', b, 'E5:4 G5:2 A5:2 C6:6 A5:2 G5:4 E5:2 D5:2 E5:8')
    b = seg('zampoña (75), daarna in kwarten', 2); prog('mel', b, 75); prog('chd', b, 75)
    m = a.line('mel', b, 'A4:2 C5:1 D5:1 E5:2 G5:1 E5:1 D5:2 C5:1 A4:1 G4:4 A4:4 C5:2 D5:2 E5:8')
    a.copy_to('chd', [e for e in m if e[0] >= a.t(b + 1, 0)], -5, -14)
    b = seg('charango, tokkel (25)', 2); prog('mel', b, 25)
    for k, nm in enumerate('E5 A5 C6 E6 D6 C6 A5 E5 G5 B5 D6 G6 E6 D6 B5 G5'.split()):
        a.n('mel', b, k * 2, 1.6, p(nm), 104)
    b = seg('charango, rasgueo (26, huayno)', 2); prog('chd', b, 26)
    for bb, ch in ((b, 'Am'), (b + 1, 'G')):
        strum(a, 'chd', bb, ch, [(q * 4 + o, l, v) for q in range(4) for o, l, v in ((0, 2, 112), (2, 1, 80), (3, 1, 92))])
    b = seg('nylongitaar (24)', 2); prog('mel', b, 24)
    for k, nm in enumerate('A2 E3 A3 C4 E4 C4 A3 E3 G2 D3 G3 B3 D4 B3 G3 D3'.split()):
        a.n('mel', b, k * 2, 3, p(nm), 104)
    b = seg('accordeon (21, cumbia)', 2); prog('mel', b, 21)
    a.line('mel', b, 'E5:1 r:1 E5:1 r:1 F5:2 E5:2 D5:2 C5:2 D5:4 B4:1 r:1 B4:1 r:1 C5:2 D5:2 E5:4 A4:4', vel=100)
    b = seg('trompet (56, vanilla)', 2); prog('mel', b, 56)
    a.line('mel', b, 'D5:3 D5:1 G5:4 B5:3 A5:1 G5:4 A5:3 B5:1 A5:2 F#5:2 D6:8')
    b = seg('trombone (57)', 2); prog('mel', b, 57)
    a.line('mel', b, 'G3:3 G3:1 B3:4 D4:3 C4:1 B3:4 C4:2 D4:2 E4:2 F#4:2 G4:8', vel=110)
    b = seg('tuba (58, vanilla)', 2); prog('mel', b, 58)
    a.line('mel', b, 'G2:4 D2:4 G2:4 D2:4 C2:4 G2:4 D2:4 D3:4', vel=112)
    b = seg('808-bas (38), met slide', 2); prog('mel', b, 38)
    a.line('mel', b, 'D2:5 r:1 D2:2 D2:3 F2:3 D2:2 Bb1:5 r:1 Bb1:2 Bb1:3 C2:3 A1:2', vel=118)
    a.bends('mel', [(a.t(b + 1, 14), a.t(b + 1, 15.5), 5, 6, a.t(b + 2, 0))], rng=12)
    b = seg('supersaw (81): stabs en lead', 2); prog('chd', b, 81)
    for pos in (3, 6, 11, 14):
        for nm in ('D4', 'F4', 'A4'):
            a.n('chd', b, pos, 1, p(nm), 96)
    a.line('chd', b + 1, 'A4:4 F4:2 E4:2 D4:6 r:2', vel=96)
    b = seg('cuíca (78)', 2); prog('mel', b, 78)
    cu = []
    for k, (pos, nm) in enumerate(((0, 'C5'), (3, 'C5'), (6, 'D5'), (8, 'C5'), (12, 'E5'), (16, 'C5'), (19, 'C5'),
                                   (22, 'G5'), (24, 'E5'))):
        e = a.n('mel', b, pos, 2, p(nm), 110)
        cu.append((e[0], e[0] + 2 * S, 3 if k % 2 == 0 else -2, 4, e[0] + 2 * S + 2))
    a.bends('mel', cu, rng=4)
    for title, hits in (
            ('bombo + aro (39/40)', [(0, BOMBO, 118), (2, ARO, 80), (3, BOMBO, 90), (4, BOMBO, 110), (6, ARO, 80),
                                      (8, BOMBO, 118), (10, ARO, 80), (11, BOMBO, 90), (12, BOMBO, 110), (14, ARO, 80)]),
            ('cajón (41/42)', [(0, CAJ_B, 118), (3, CAJ_S, 100), (6, CAJ_B, 100), (8, CAJ_S, 116), (10, CAJ_B, 90),
                               (12, CAJ_S, 70), (13, CAJ_S, 110), (15, CAJ_B, 80)]),
            ('bongó (43/44)', [(k, BONGO_H if k % 4 != 3 else BONGO_L, 110 if k % 2 == 0 else 70) for k in range(16)]),
            ('conga slap / open / tumba (45-47)', [(0, CONGA_S, 80), (2, CONGA_S, 112), (4, CONGA_S, 80),
                                                    (6, CONGA_O, 108), (7, CONGA_O, 104), (8, CONGA_S, 80),
                                                    (10, CONGA_S, 112), (12, CONGA_S, 80), (14, TUMBA, 110),
                                                    (15, TUMBA, 104)]),
            ('güiro (48/49) + shaker (50)', [(q * 4, GUIRO_L, 104) for q in range(2)] + [(q * 4 + 2, GUIRO_S, 90) for q in range(2)]
             + [(q * 4 + 3, GUIRO_S, 80) for q in range(2)] + [(8 + k, SHAKER, 110 if k % 2 == 0 else 72) for k in range(8)]),
            ('claves (51) + cowbell (52)', [(0, CLAVES, 110), (3, CLAVES, 110), (6, CLAVES, 110), (10, CLAVES, 110),
                                             (12, CLAVES, 110)] + [(k * 2 + 1, COWBELL, 96) for k in range(8)]),
            ('dembow: kick, snare, clap, hihat (36/37/38/55)',
             [(k, KICK, 120) for k in (0, 4, 8, 12)] + [(k, SNARE, 108) for k in (3, 6, 11, 14)]
             + [(k, CLAP, 100) for k in (6, 14)] + [(k, HH_C, 80) for k in (2, 10)]),
            ('surdo laag/hoog (57/58)', [(0, SURDO_H, 104), (4, SURDO_L, 124), (8, SURDO_H, 104), (11, SURDO_H, 80),
                                         (12, SURDO_L, 124)]),
            ('tamborim (59) + caixa (54)', [(k, TAMBORIM, 112) for k in (0, 2, 3, 5, 7)]
             + [(8 + k, CAIXA, (112, 50, 80, 96)[k % 4]) for k in range(8)]),
            ('agogô (60/61) + apito (62) + crash (53)', [(0, AGOGO_H, 110), (2, AGOGO_H, 100), (3, AGOGO_L, 100),
                                                          (5, AGOGO_H, 100), (6, AGOGO_L, 100), (8, APITO, 110),
                                                          (11, APITO, 100), (12, CRASH, 112)])):
        b = seg(title, 1)
        for pos, nt, v in hits:
            a.n('dr', b, pos, 2 if nt not in (SURDO_L, SURDO_H, BOMBO, CRASH) else 6, nt, v)
    end = bar + 1                                                   # een maat stilte, dan opnieuw
    a.build(0, end, ['mel', 'chd', 'dr'])
    print('  tijdstempels (s):')
    for b, title in segs:
        print('   %5.1f  %s' % (b * 240 / bpm, title))


# ======================================================================================================================
# 612: route op de altiplano (huayno)
# ======================================================================================================================
ALT_A = ['E5:2 D5:1 C5:1 A4:2 C5:1 D5:1 E5:3 G5:1 E5:2 D5:2',
         'C5:2 D5:1 C5:1 A4:2 G4:1 A4:1 C5:4 A4:4',
         'G5:2 E5:1 G5:1 A5:2 G5:1 E5:1 D5:2 E5:1 D5:1 C5:4',
         'D5:2 C5:1 D5:1 E5:2 D5:1 B4:1 G4:6 r:2',
         'E5:2 D5:1 C5:1 A4:2 C5:1 D5:1 E5:2 A5:2 G5:2 E5:2',
         'D5:2 E5:1 D5:1 B4:2 G4:1 B4:1 D5:2 B4:2 E5:4',
         'C5:2 B4:1 A4:1 G4:2 A4:1 B4:1 C5:2 B4:1 G4:1 E4:4',
         'G4:2 E4:1 G4:1 A4:8 r:4']
ALT_A_CH = ['Am', 'Am', 'C', 'G', 'Am', 'Em', 'Am', 'Am']
ALT_B = ['C6:6 A5:2 G5:4 A5:4', 'G5:8 E5:4 G5:4', 'D6:6 C6:2 B5:4 G5:4', 'A5:12 r:4',
         'C6:6 A5:2 G5:4 A5:2 C6:2', 'E6:8 D6:4 C6:4', 'B5:6 D6:2 B5:4 G#5:4', 'A5:12 r:4']
ALT_B_CH = ['F', 'C', 'G', 'Am', 'F', 'C', 'E', 'Am']
# zampoña-antwoorden in B (in de rusten van de quena, huayno-ritme)
ALT_B_ECHO = {3: 'r:12 E5:2 G5:1 A5:1', 7: 'r:12 C5:2 D5:1 E5:1'}


# tweede zampoña (pentatonisch, dus altijd in de toonladder): twee treden lager. De oude vaste kwart eronder gaf F# bij
# elke B ('sommige noten worden soms vals', Jordi 22 dec). Botst de trede met het akkoord, dan de akkoordtoon eronder.
ALT_LOW = {4: 4, 2: 5, 0: 5, 9: 5, 7: 5, 11: 4}      # toonklasse -> halve tonen omlaag (E-C, D-A, C-G, A-E, G-D, B-G)


def alt_second(notes, chords, bar0):
    """Tweede stem onder `notes`: pentatonische terts/kwart, op lange noten altijd een akkoordtoon."""
    out = []
    for s, e, n, v in notes:
        tones = {t % 12 for t in CHORD[chords[s // BAR - bar0]][1]}
        low = n - ALT_LOW[n % 12]
        if e - s > S and low % 12 not in tones:
            low = next(n - k for k in range(3, 10) if (n - k) % 12 in tones)
        out.append([s, e, low, v])
    return out


# nylongitaar antwoordt in B waar de quena ligt
ALT_B_GTR = {1: 'r:2 E4:2 G4:2 C5:2 D5:2 C5:2 G4:4', 3: 'r:2 C4:2 E4:2 A4:2 G4:2 E4:2 r:4',
             5: 'r:2 G4:2 C5:2 E5:2 D5:2 C5:2 G4:4', 7: 'r:2 E4:2 A4:2 C5:4 r:6'}


def altiplano():
    """v4 (Jordi 22 dec): v2 'begint alleen wat te abrupt' -> intro van 4 maten (speelt één keer, de loop slaat hem over);
    'B goed' -> strijkers en antwoordende nylongitaar in B; 'hapert op 7 seconden' -> intro-noten klinken door (detach
    kapte ze af vlak voor elke tel); 'veel ruis op de achtergrond' -> schone samples (22/23/27/74/76), shaker zachter."""
    bpm = 112
    BOM, RAND = 65, 66                                 # schone bombo: de gewone laat een ruiswaas onder het hele nummer
    a = Arr('altiplano', bpm, [
        ('quena', 74, 100, 70, 'ds'), ('zamp', 76, 104, 50, 'ds'), ('zamp2', 76, 84, 84, 'ds'),
        ('strum', 23, 82, 90, 'ds'), ('pluck', 27, 76, 34, 'ds'), ('bass', 33, 92, 64, 'ds'),
        ('gtr', 22, 84, 42, 'ds'), ('arp', 22, 84, 42, 'ds'), ('bombo', 127, 104, 64, 'drum'),
        ('shk', 122, 32, 70, 'psg'), ('pad', 48, 58, 64, 'ds')])
    intro = 4
    A1, A2, B, A3, END = [intro + x for x in (0, 8, 16, 24, 32)]             # geen intro: Jordi (22 dec) "alleen altiplano na 9 sec"

    huayno = [(q * 4 + o, l, v) for q in range(4) for o, l, v in ((0, 2, 108), (2, 1, 70), (3, 1, 86))]

    def groove(b, ch, full=True, light=False):
        strum(a, 'strum', b, ch, [(x, l, v - (16 if light else 0)) for x, l, v in huayno])
        root = CHORD[ch][0]
        r, f = place(root, 33), place((root + 7) % 12, 33)
        for half in (0, 8):
            a.n('bass', b, half, 3, r, 108)
            a.n('bass', b, half + 4, 3, f if half == 0 else r + 12 if r + 12 <= 52 else r, 98)
        for half in (0, 8):                                         # bombo: |X . a X|X . a a|
            for pos, nt, v in ((0, BOM, 118), (2, RAND, 66), (3, BOM, 88), (4, BOM, 108), (6, RAND, 70),
                               (7, RAND, 56)):
                if light and nt == BOM and pos in (3,):
                    continue
                a.n('bombo', b, half + pos, (0.75 if pos == 3 else 2.5) if nt == BOM else 0.5, nt, v - (12 if light else 0))
        if full:
            for k in range(8):                                     # chajchas (shaker) in 8en, PSG
                a.n('shk', b, k * 2, 0.5, 86, 70 if k % 2 == 0 else 48)

    def bass_run(b, notes):
        """gitaar-bordoneo naar de volgende frase (laatste tel)."""
        for k, nm in enumerate(notes):
            a.n('gtr', b, 12 + k, 1, p(nm), 100)

    # A: zampoña solo (eenstemmig), A2: quena + zampoña in kwarten eronder, A3: zampoña tutti (kwarten) + quena octaaf
    for i in range(8):
        a.line('zamp', A1 + i, ALT_A[i], vel=108)
        groove(A1 + i, ALT_A_CH[i], full=i >= 4)
        groove(A2 + i, ALT_A_CH[i])
        q = a.line('quena', A2 + i, ALT_A[i], vel=104, shift=12)
        a.copy_to('zamp', q, -12, -2)
        a.copy_to('zamp2', alt_second(q, ALT_A_CH, A2), -12, -16)
        m = a.line('zamp', A3 + i, ALT_A[i], vel=110)
        a.copy_to('zamp2', alt_second(m, ALT_A_CH, A3), 0, -12)
        a.copy_to('quena', m, 12, -18)
        groove(A3 + i, ALT_A_CH[i])
    for b in (A1 + 3, A2 + 3, A3 + 3):
        bass_run(b, ['G2', 'A2', 'B2', 'C3'])
    for b in (A1 + 7, A2 + 7):
        bass_run(b, ['E2', 'G2', 'A2', 'B2'])
    bass_run(A3 + 7, ['E2', 'G2', 'A2', 'B2'])
    # B: weids, relatief majeur; quena lang met vibrato, charango-tremolo, lichte groove; zampoña antwoordt
    for i in range(8):
        a.line('quena', B + i, ALT_B[i], vel=104, legato=0.94)
        groove(B + i, ALT_B_CH[i], full=False, light=True)
        root, tones = CHORD[ALT_B_CH[i]]
        arp = [place(t, 64) for t in tones[:3]]
        arp = sorted(arp) + [sorted(arp)[0] + 12]
        for k in range(12 if i == 7 else 16):                      # tremolo-arpeggio (16en); maat 8: de gitaarloop neemt over
            a.n('pluck', B + i, k, 0.8, arp[[0, 1, 2, 3, 2, 1, 2, 1][k % 8]], 92 if k % 4 == 0 else 70)
        if i in ALT_B_ECHO:
            e = a.line('zamp', B + i, ALT_B_ECHO[i], vel=100)
            a.copy_to('zamp2', alt_second(e, ALT_B_CH, B), 0, -14)
    bass_run(B + 7, ['E2', 'G2', 'A2', 'B2'])           # geen G#: het akkoord is hier Am
    # intro: nylongitaar alleen -> charango en bombo erbij -> opmaat van de zampoña
    for b, ch in enumerate(('Am', 'F', 'C', 'G')):
        root, tones = CHORD[ch]
        lo = place(root, 40)
        up = sorted(place(t, lo + 5) for t in tones)
        arp = [lo, up[0], up[1], up[2], up[0] + 12, up[1] + 12, up[2] + 12 if b == 3 else up[2], up[1]]   # geen toon binnen 7/16 herhalen: dat kapt hem af
        for k in range(8):
            a.n('arp', b, k * 2, 6 if k else 12, arp[k], 62 + 7 * b + (10 if k % 4 == 0 else 0))
        if b >= 1:
            a.n('bass', b, 0, 14, place(root, 33), 62 + 10 * b)
        if b >= 2:
            for q in range(4):
                a.n('strum', b, q * 4, 3, place(root, 57), 42 + 12 * (b - 2) + 3 * q)
            for pos, v in ((0, 74), (8, 70)) if b == 2 else ((0, 86), (4, 72), (8, 88), (12, 92)):
                a.n('bombo', b, pos, 2.5, BOM, v)
    a.line('zamp', 3, 'r:12 A4:1 C5:1 D5:2', vel=84)
    for i, ch in enumerate(ALT_B_CH):
        for t in sorted(place(t, 57) for t in CHORD[ch][1])[:2]:
            a.n('pad', B + i, 2 if i == 4 else 0, 9.5 if i in (3, 7) else 12.5 if i == 4 else 14.5, t, 74)   # kort waar de zampoña antwoordt
        if i in ALT_B_GTR:
            a.line('gtr', B + i, ALT_B_GTR[i], vel=74)
    # geen wind meer onder B: PSG-ruis op toets 50-52 is laag gerommel op half de sterkte van de quena (gemeten,
    # 63% onder 300 Hz); dat was de 'gekke distortion' die er soms in kwam (Jordi, 22 dec)
    # vibrato: MOD-diepte d = ±d/16 halve toon (m4a: 16 * modM op 1/256 halve toon). Was 26 en 14 = ±160 en ±88 cent (vals)
    a.vibrato('quena', depth=2, speed=30, min_len=5)
    a.vibrato('zamp', depth=1, speed=28, min_len=6)
    # dynamiek
    for part, vol in (('zamp', 104), ('zamp2', 84), ('strum', 82), ('bass', 92), ('bombo', 104)):
        a.cc(part, 0, 7, vol)
    for part, g in (('strum', .8), ('bombo', .82), ('bass', .9)):
        vol = dict((t[0], t[2]) for t in a.tracks)[part]
        a.cc(part, a.t(B, 0), 7, round(vol * g))
        a.cc(part, a.t(A3, 0), 7, vol)
    a.ring = ('arp',)
    a.strict = True                                    # geen wegvallende noten (Jordi, 22 dec)
    a.build(A1, END, ['quena', 'zamp', 'bass', 'bombo', 'strum', 'zamp2', 'arp', 'gtr', 'pluck', 'pad'])


# ======================================================================================================================
# 617: Battle! legendary trio (Kunturay, Pumakay, Yakuray)
# Jordi (18 dec): "epische battle theme met elektrische gitaren en andes fluiten"; Tierra Mystica als richting (folk
# metal / power metal met Andes-fluiten en percussie, "mag iets minder power metal"); gitaar is de hoofdmoot, fluiten
# ondersteunen; snel, episch, krachtig, past bij alle drie; laatste refrein een octaaf hoger; intro in sync met een
# pre-battle-cutscene (omgeving, Pokémon komt langzaam in beeld, vliegt erin), dezelfde muziek voor alle drie.
# Schets 1 (30 s): intro (maat 0-7) + hoofdmelodie (8-19). Kreet ±2,3-3 s = maat 1,6-2,1: daar geen nieuwe klap.
# ======================================================================================================================
# v1 (18 dec, in git): harmonisch mineur + B-groot, quena op het octaaf boven de gitaar. Jordi: "Het is niet mooi. Ik
# hoor er geen andes in. De fluiten zijn vals en het deuntje klinkt best wel vergelijkbaar met alles uit ungrounded".
# v2: E-mineur-pentatonisch (E G A B D) met huayno-frasering (lang-kort-kort, zinnen in paren, slot D -> Em met
# herhaalde grondtoon), akkoorden alleen uit natuurlijk mineur (Em, D, G, C, Am: bVII-i, geen dominant B), sikuri-
# zampoña's in kwarten, charango-rasgueo en bombo legüero in huayno-ritme, chajchas. Fluiten verdubbelen de gitaar
# nooit (zweving); quena-sample v2 zonder ingebouwde vibrato; geen vibrato op de fluiten.
TR_HOOK = ['E5:2 G5:1 A5:1 B5:2 B5:2 A5:1 B5:1 A5:1 G5:1 E5:4', 'D5:2 E5:1 G5:1 A5:2 G5:2 E5:2 D5:2 E5:4',
           'G5:2 A5:1 B5:1 D6:2 D6:2 B5:1 D6:1 B5:1 A5:1 G5:4', 'A5:2 B5:1 A5:1 G5:2 E5:2 D5:2 E5:1 D5:1 E5:4',
           'D6:3 B5:1 D6:2 E6:2 D6:2 B5:2 A5:4', 'G5:3 A5:1 B5:2 A5:2 G5:2 E5:2 G5:4',
           'A5:2 B5:1 D6:1 E6:2 D6:2 B5:2 A5:2 G5:2 A5:2', 'B5:2 A5:1 G5:1 E5:4 E5:8']
TR_HOOK_CH = ['Em', ('D', 'Em'), 'G', ('D', 'Em'), 'G', 'C', ('Am', 'D'), 'Em']
TR_CALL = ['E5:4 G5:2 A5:2 B5:4 A5:2 G5:2', 'E5:12 r:4', 'D5:4 E5:2 G5:2 A5:4 G5:2 E5:2', 'E5:12 r:4']
FOURTH_BELOW = {'E': 'B', 'G': 'D', 'A': 'E', 'B': 'F#', 'D': 'A', 'F#': 'C#', 'C': 'G'}
ROCK_KICK, ROCK_SNARE = 63, 64


def fourth_below(text):
    """Sikuri-tweede stem: elke noot een diatonische kwart lager (E-mineur)."""
    out = []
    for tok in text.split():
        nm, d = tok.split(':')
        if nm == 'r':
            out.append(tok)
            continue
        pc, octv = nm[:-1], int(nm[-1])
        lo = FOURTH_BELOW[pc]
        o = octv if NOTE[lo[0]] < NOTE[pc[0]] else octv - 1
        out.append('%s%d:%s' % (lo, o, d))
    return ' '.join(out)


def trio():
    bpm = 160
    a = Arr('vs_trio', bpm, [
        ('horn', 60, 100, 52, 'ds'), ('str', 48, 90, 80, 'ds'), ('koor', 52, 88, 64, 'ds'), ('lead2', 30, 90, 84, 'ds'),
        ('lead', 29, 104, 50, 'ds'), ('zamp', 75, 100, 34, 'ds'),
        ('zamp2', 75, 96, 94, 'ds'), ('strum', 26, 84, 52, 'ds'), ('rl', 31, 90, 40, 'ds'), ('bass', 33, 108, 64, 'ds'),
        ('kick', 127, 100, 64, 'drum'), ('snare', 127, 96, 64, 'drum'), ('bombo', 127, 110, 58, 'drum'),
        ('crash', 127, 80, 64, 'drum'), ('chaj', 122, 46, 80, 'psg'), ('wind', 123, 44, 64, 'psg')])
    I, H = 0, 8

    def chords_of(spec):
        return [(spec, 0, 16)] if isinstance(spec, str) else [(spec[0], 0, 8), (spec[1], 8, 8)]

    def huayno(b, spec, full=True):
        """Huayno-groove: per tel lang-kort-kort (charango, ritmegitaar), bombo legüero met rand, chajchas."""
        for ch, s0, ln in chords_of(spec):
            root = CHORD[ch][0]
            for beat in range(s0, s0 + ln, 4):
                for x, l, v in ((0, 1.6, 112), (2, 0.9, 84), (3, 0.9, 94)):
                    a.n('strum', b, beat + x, l, place(root, 57), v)
                    if full and x != 3:
                        a.n('rl', b, beat + x, 0.8 if x else 1.6, place(root, 52), v - 4)
            for k in range(ln // 2):
                a.n('bass', b, s0 + k * 2, 1.6, place(root, 28) + (12 if k % 4 == 3 else 0), 112 if k % 2 == 0 else 96)
        drums(a, 'bombo', b, [(0, 120), (8, 112)], BOMBO, ln=2.5)
        drums(a, 'bombo', b, [(3, 70), (6, 84), (11, 70), (14, 84)], ARO)
        if full:
            drums(a, 'kick', b, [(0, 112), (3, 96), (8, 108), (11, 96)], ROCK_KICK)
            drums(a, 'snare', b, [(4, 112), (12, 112)], ROCK_SNARE)
        for k in range(8):
            a.n('chaj', b, k * 2 + 1, 0.5, 88, 60)

    # ---- intro 0-3: sikuri-roep (twee zampoña's in kwarten), wind, bombo; de kreet valt op maat 1,5-2,0 (lang E5) ----
    a.n('wind', I, 0, 64, 60, 80)
    for i, t in enumerate(TR_CALL):
        a.line('zamp', I + i, t, vel=104)
        a.line('zamp2', I + i, fourth_below(t), vel=92)
    drums(a, 'bombo', I, [(0, 96)], BOMBO, ln=4)
    drums(a, 'bombo', I + 2, [(4, 96)], BOMBO, ln=4)                    # na de kreet
    drums(a, 'bombo', I + 3, [(0, 100), (8, 104)], BOMBO, ln=4)
    a.n('rl', I + 2, 8, 24, p('E3'), 74)                                # de gitaar nadert van ver
    a.n('bass', I + 2, 8, 24, p('E1'), 88)
    # ---- 4-5: de Pokémon komt in beeld: charango + bombo in huayno, zampoña-antwoord; 6-7: band erbij, D -> Em ----
    huayno(I + 4, 'Em', full=False)
    huayno(I + 5, ('D', 'Em'), full=False)
    a.line('zamp', I + 5, 'r:8 G5:2 A5:1 B5:1 D6:2 E6:2', vel=100)
    a.line('zamp2', I + 5, 'r:8 D5:2 E5:1 F#5:1 A5:2 B5:2', vel=90)
    for k in range(8):
        a.n('rl', I + 4 + k // 4, (k % 4) * 4, 0.7, p('E3'), 74 + k * 3)  # palm-mute op de tel
    huayno(I + 6, 'C')
    huayno(I + 7, ('D', 'D'))
    a.parts['bombo'] = [e for e in a.parts['bombo'] if not (e[0] >= a.t(I + 7, 8) and e[0] < a.t(I + 8, 0))]
    drums(a, 'snare', I + 7, [(k, 64 + k * 6) for k in range(8, 16)], ROCK_SNARE)
    drums(a, 'bombo', I + 7, [(8, 110), (10, 112), (12, 116), (14, 120)], BOMBO, ln=2)
    a.line('lead', I + 7, 'r:8 D5:1 B4:1 A4:1 G4:1 E4:1 D4:1 E4:1 G4:1', vel=110)
    # ---- v6 (19 dec), Jordi: "Pas deze aanpak ook toe op het Realm Trio-thema" (docs/lessen/MUZIEK_MELODIE.md, de
    #      aanpak van Mamallpa v4). Intro (maat 0-7) ongewijzigd. Daarna geen gesampelde band meer (v5 staat in git:
    #      kwaliteit "zakt compleet weg", muziek "super generiek") maar noten, met per deel een andere melodiedrager.
    #      De gitaren zijn de hoofdmoot als motor (palm-mute-ostinato) en dragen de melodie in B; laatste refrein een
    #      octaaf hoger (Jordi). Vorm (172 bpm): A hoorn + strijkers | B twin-gitaar in tertsen | C zampoña's (sikuri),
    #      koor | A' refrein octaaf hoger: koor + strijkers + hoorn, gitaren in harmonie eronder | loop naar A. ----
    a.tempo_changes = [(H, 172)]
    A, B, C, A2 = H, H + 8, H + 16, H + 24
    END = A2 + 8

    def slow(text):
        """De hook vertraagd: per tel de eerste noot, gelijke opeenvolgende noten samengevoegd (melodie traag)."""
        ev, pos = [], 0
        for tok in text.split():
            nm, d = tok.split(':')
            if pos % 4 == 0 and nm != 'r':
                ev.append([nm, 4])
            elif ev and pos % 4 == 0:
                ev[-1][1] += 4
            pos += float(d)
        out = []
        for nm, d in ev:
            if out and out[-1][0] == nm:
                out[-1][1] += d
            else:
                out.append([nm, d])
        tot = sum(d for _, d in out)
        if tot < 16:
            out[-1][1] += 16 - tot
        return ' '.join('%s:%d' % (nm, d) for nm, d in out)

    TR_B = ['B5:6 A5:2 G5:8', 'A5:4 B5:4 D6:8', 'E6:6 D6:2 B5:4 A5:4', 'B5:12 r:4',
            'G5:6 A5:2 B5:8', 'C6:4 B5:4 A5:8', 'G5:4 A5:4 B5:4 D6:4', 'E6:12 r:4']
    TR_B_CH = ['G', 'D', 'C', 'Em', 'C', 'Am', ('G', 'D'), 'Em']
    TR_C = ['E5:4 G5:2 A5:2 B5:8', 'A5:4 G5:2 E5:2 D5:8', 'E5:4 G5:2 A5:2 B5:4 D6:4', 'E6:12 r:4',
            'D6:4 B5:2 A5:2 G5:8', 'A5:4 G5:2 E5:2 D5:8', 'E5:4 D5:2 B4:2 D5:4 G5:4', 'E5:12 r:4']
    TR_C_CH = ['Em', 'D', 'G', 'Em', 'G', 'D', 'C', ('D', 'D')]

    def lead_line(part, b, text, vel, shift=0):
        for pos, d, n in [(x[0], x[1], x[2]) for x in parse_line(text)]:
            a.n(part, b, pos, d * 0.95 if d >= 2 else 0.85, n + shift, vel + (6 if pos % 4 == 0 else 0))

    def parse_line(text):
        pos, out = 0.0, []
        for tok in text.split():
            nm, d = tok.split(':')
            d = float(d)
            if nm != 'r':
                out.append((pos, d, p(nm)))
            pos += d
        return out

    def third_below(n):
        """Diatonische terts onder (E-mineur): voor de twin-gitaar."""
        scale = [4, 6, 7, 9, 11, 0, 2]
        pc = n % 12
        k = scale.index(pc) if pc in scale else 0
        low = scale[(k - 2) % 7]
        return n - ((pc - low) % 12)

    def ostinato(b, spec, vel=76, lo=57):
        """Zampoña-hoquetus als begeleiding in 16en (zamp/zamp2 om en om), onder de melodie."""
        for ch, s0, ln in chords_of(spec):
            t = sorted(place(x, lo) for x in CHORD[ch][1][:3])
            t += [t[0] + 12]
            for k in range(ln):
                a.n('zamp' if k % 2 == 0 else 'zamp2', b, s0 + k, 0.8, t[[0, 2, 1, 2, 3, 2, 1, 2][k % 8]],
                    vel + (10 if k % 4 in (0, 3) else 0))

    def metal(b, spec, half=False):
        """Motor: ritmegitaar palm-mute in 8en (16en op tel 4), bas mee, rock-drums + bombo legüero."""
        for ch, s0, ln in chords_of(spec):
            root = place(CHORD[ch][0], 40)
            for k in range(0, ln, 2):
                v = 108 if k % 4 == 0 else 92
                a.n('rl', b, s0 + k, 0.7, root, v)
                if (s0 + k) % 16 in (12, 14):
                    a.n('rl', b, s0 + k + 1, 0.6, root, 86)
                a.n('bass', b, s0 + k, 1.6, place(CHORD[ch][0], 28), 110 if k % 4 == 0 else 96)
        if half:
            drums(a, 'kick', b, [(0, 112), (8, 104)], ROCK_KICK)
            drums(a, 'snare', b, [(8, 108)], ROCK_SNARE)
        else:
            drums(a, 'kick', b, [(0, 112), (3, 96), (6, 100), (8, 108), (11, 96), (14, 100)], ROCK_KICK)
            drums(a, 'snare', b, [(4, 112), (12, 112)], ROCK_SNARE)
        drums(a, 'bombo', b, [(0, 110), (8, 104)], BOMBO, ln=2.5)
        for k in range(8):
            a.n('chaj', b, k * 2 + 1, 0.5, 88, 56)

    for i in range(8):
        # A: melodie hoorn + strijkers (unisono, traag); zampoña-hoquetus eronder; gitaren als motor
        m = slow(TR_HOOK[i])
        lead_line('horn', A + i, m, 100, -12)
        lead_line('str', A + i, m, 80)
        ostinato(A + i, TR_HOOK_CH[i])
        metal(A + i, TR_HOOK_CH[i])
        # B: de gitaren nemen de melodie over (twin lead in tertsen); strijkers houden akkoorden aan, charango-puls
        for pos, d, n in parse_line(TR_B[i]):
            a.n('lead', B + i, pos, d * 0.95, n - 12, 108)
            a.n('lead2', B + i, pos, d * 0.95, third_below(n) - 12, 94)
        for ch, s0, ln in chords_of(TR_B_CH[i]):
            a.n('str', B + i, s0, ln - 0.3, place(CHORD[ch][1][1], 60), 78)
            root = CHORD[ch][0]
            for beat in range(s0, s0 + ln, 4):
                for x, l, v in ((0, 1.6, 104), (2, 0.9, 78), (3, 0.9, 88)):
                    a.n('strum', B + i, beat + x, l, place(root, 57), v)
        metal(B + i, TR_B_CH[i])
        # C: Andes-deel: zampoña's (sikuri, om en om) dragen de melodie, koor eronder, halve puls
        for k, (pos, d, n) in enumerate(parse_line(TR_C[i])):
            a.n('zamp' if k % 2 == 0 else 'zamp2', C + i, pos, d * 0.9 if d >= 2 else 0.85, n, 104 + (8 if pos % 4 == 0 else 0))
        for ch, s0, ln in chords_of(TR_C_CH[i]):
            for t in (CHORD[ch][0], CHORD[ch][1][1]):
                a.n('koor', C + i, s0, ln - 0.3, place(t, 55), 86 + i * 3)
        metal(C + i, TR_C_CH[i], half=i < 4)
        # A': laatste refrein een octaaf hoger: koor + strijkers + hoorn; gitaren spelen de hook in harmonie eronder
        lead_line('str', A2 + i, m, 90, 12)
        lead_line('koor', A2 + i, m, 96)
        lead_line('horn', A2 + i, m, 96)
        for pos, d, n in parse_line(m):
            a.n('lead', A2 + i, pos, d * 0.95, n - 12, 96)
            a.n('lead2', A2 + i, pos, d * 0.95, third_below(n) - 12, 86)
        metal(A2 + i, TR_HOOK_CH[i])
    for b0 in (B, A2):                                   # roffel naar B en naar het laatste refrein
        drums(a, 'snare', b0 - 1, [(k, 64 + k * 6) for k in range(8, 16)], ROCK_SNARE)
    a.build(H, END, ['horn', 'str', 'lead', 'koor', 'kick', 'snare', 'bombo', 'bass', 'rl', 'zamp', 'zamp2', 'lead2',
                     'strum', 'crash'])


SONGS = {'demo': demo, 'altiplano': altiplano, 'trio': trio}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SONGS):
        SONGS[name]()
