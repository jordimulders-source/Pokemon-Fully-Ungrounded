"""stemcheck.py rom state k seconds midi [offset]: meet in de emulator of elke DirectSound-noot echt blijft klinken (stemdiefstal).
Leest per frame de kanalen van gSoundInfo en telt per spoor hoeveel noten starten en hoeveel midden in de noot van kanaal
verdwijnen. Vult de berekende stemverdeler aan: die rekent met uitklinktijden, dit is wat er echt gebeurt."""
import re, sys, collections
from emu import *
rom, st, k, sec = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
M = open('pokeemerald.map').read()
SI, TR = (int(re.search(r'(0x[0-9a-f]+)\s+%s\n' % n, M).group(1), 16) for n in ('gSoundInfo', 'gMPlayTrack_BGM'))
e = Emu(rom); load(e, st); mem = e.core.memory
e.press('START', after=30); e.press('SELECT', after=30)
for _ in range(5): e.press('DOWN', after=6)
e.press('A', after=30)
for _ in range(k - 1): e.press('DOWN', after=6)
e.core.set_keys(KEYS['A'])
start, dief, maxi, prev = collections.Counter(), collections.defaultdict(list), 0, {}
for f in range(int(60 * sec)):
    if f == 4: e.core.set_keys()
    e.core.run_frame()
    b = bytes(mem.u8[SI + 80:SI + 80 + 12 * 64]); cur = {}
    for c in range(12):
        x = b[c * 64:c * 64 + 64]; tr = int.from_bytes(x[44:48], 'little'); d = (tr - TR) // 80
        if x[0] & 0xC7 and 0 <= d < 16: cur[c] = (d, x[17], x[0], x[16], x[9])   # spoor, toets, status, resterende gate, envelope
    maxi = max(maxi, len(cur))
    for c, v in cur.items():
        p = prev.get(c)
        if p is None or p[:2] != v[:2] or v[3] > p[3] + 1:
            start[v[0]] += 1
            if p and not p[2] & 0x40 and p[3] > 2 and p[:2] != v[:2]: dief[p[0]].append((round(f / 60, 1), p[1], p[3]))
    prev = cur
print('hoogste aantal stemmen tegelijk', maxi)
for t in sorted(start): print('  spoor %2d: %4d noten gestart, %d afgekapt %s' % (t + 1, start[t], len(dief[t]), dief[t][:6]))
