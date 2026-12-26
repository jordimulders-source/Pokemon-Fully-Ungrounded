"""Meet de intro van BLEB FLORP in een opname van introvideo.py: hoeveel beelden echt vernieuwen (60 of 30 per seconde), en per slag het
beeld waarop het geluid inzet naast het beeld waarop er iets verandert.  python3 tools/grounded/bleb_introsync.py <mp4> [vormen]"""
import subprocess, sys, numpy as np
from bleb_intro import KICK, ACC, SLOT, BLEH, SNARE, RIFF, FPS
f = sys.argv[1]
v = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=240:160:flags=neighbor,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,160,240).astype(int)
a = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','32768','-f','s16le','-'],capture_output=True).stdout,'<i2').astype(float)
d = np.array([0] + [(np.abs(v[i] - v[i-1]) > 12).mean() * 100 for i in range(1, len(v))]); H = 32768 / FPS
s = d[160:400]; print('beelden 160-400 zonder verandering: %d van %d' % ((s < .05).sum(), len(s)))
stil = []; i = 0
while i < 459:
    j = i
    while j < 459 and d[j] < .3: j += 1
    if j - i > 6: stil.append((i, j))
    i = j + 1
print('stil langer dan 6 beelden:', stil)
e = np.array([np.sqrt((a[int(k*H/4):int((k+1)*H/4)]**2).mean()) for k in range(int(len(a)/H*4) - 1)])
for naam, ts in (('kick', KICK), ('accent', ACC + [SLOT]), ('BLEH', [BLEH]), ('snare', SNARE), ('riff', [RIFF])):
    for t in ts:
        x = t * FPS; g = np.diff(e[max(int((x-6)*4), 0):int((x+6)*4)], prepend=e[max(int((x-6)*4), 0)])
        snd = max(int((x-6)*4), 0) / 4 + g.argmax() / 4; r = range(max(int(x) - 6, 1), int(x) + 7); img = max(r, key=lambda q: d[q] - d[q-1])
        print('%-7s tabel %5.1f  geluid %5.1f  beeld %3d (%.0f%% nieuw)' % (naam, x, snd, img, d[img]))
