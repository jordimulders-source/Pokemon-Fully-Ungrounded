"""Waar valt een schets stil? Meet per beeld hoeveel er verandert. python3 stilstand.py film.mp4"""
import sys, subprocess, numpy as np
r = subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE).stdout
a = np.frombuffer(r,'u1').reshape(-1,160,240).astype(int)
d = [(abs(a[i]-a[i-1])>12).mean()*100 for i in range(1,len(a))]
s = None
for i, v in enumerate(d + [99], 1):
    if v < .15 and s is None: s = i
    if v >= .15 and s is not None:
        if i - s >= 3: print(f'stil {s/60:.2f}-{i/60:.2f} s')
        s = None
print('sprongen (>35% van het beeld):', [round(i/60,2) for i, v in enumerate(d,1) if v > 35])
