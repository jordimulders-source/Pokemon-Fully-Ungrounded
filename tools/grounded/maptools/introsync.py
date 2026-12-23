"""Meet of beeld en geluid in een intro samenvallen: per slag (zestienden bij 112 bpm) het beeld van de geluidsklap en van de beeldwissel.
Gebruik: python3 introsync.py <mp4 van introvideo.py> 6,12,16,22,28   (de eerste drie = helderste beeld, de rest = beeldsprong)"""
import subprocess,sys,numpy as np
f=sys.argv[1]; ST=[int(x) for x in sys.argv[2].split(',')]
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=240:160:flags=neighbor,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,160,240).astype(int)
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','32768','-f','s16le','-'],capture_output=True).stdout,'<i2').astype(float)
X=np.fft.rfft(a);fr=np.fft.rfftfreq(len(a),1/32768);b=np.fft.irfft(X*((fr>30)&(fr<2000)),len(a)); e=np.sqrt(np.convolve(b*b,np.ones(200)/200,'same')); F=32768/59.7275
for i,s in enumerate(ST):
    x=s*8.036; g=e[int((x-1)*F):int((x+7)*F):64]; snd=x-1+(np.diff(g[::2]).argmax()*2+1)*64/F
    r=range(int(x)-3,int(x)+9)
    if i<3: L=[v[q].mean() for q in range(int(x)-3,int(x)+9)]; img=int(x)-3+int(np.argmax(L))      # helderst en grootst
    else: img=next(q for q in r if np.abs(v[q]-v[q-1]).mean()>.3 and q>x)
    print('stap',s,'geluid %.1f beeld %d verschil %.1f beelden'%(snd,img,img-snd))
