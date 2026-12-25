"""ritme_vouw.py naam=bestand.wav:bpm:van-tot[,van-tot] ...: legt een nummer op een raster van 16 zestienden en toont per klankgebied waar de slagen vallen (0-100).
Wav: mono, 22050 Hz (ffmpeg -i x.mp3 -ac 1 -ar 22050 x.wav). Bpm op 4% nauwkeurig opgeven. De eerste kolom is een tel, niet per se de eerste tel van de maat."""
import sys
import numpy as np, wave
from numpy.lib.stride_tricks import sliding_window_view as sw
bd=dict(diep=(30,110),bas=(110,250),trom=(250,700),mid=(700,2000),tik=(2500,5000),hoog=(6000,11000)); SR=22050; h=128
arg=[a.split('=',1) for a in sys.argv[1:]]
for n,b0,segs,wav in [(n,float(r.rsplit(':',2)[1]),[tuple(map(float,x.split('-'))) for x in r.rsplit(':',2)[2].split(',')],r.rsplit(':',2)[0]) for n,r in arg]:
    w=wave.open(wav); Y=np.frombuffer(w.readframes(-1),'<i2')/32768
    for A,B in segs:
        y=Y[int(A*SR):int(B*SR)]; S=abs(np.fft.rfft(sw(y,1024)[::h]*np.hanning(1024),axis=1)); f=np.fft.rfftfreq(1024,1/SR)
        F={k:np.maximum(0,np.diff(np.log1p(20*S[:,(f>=a)&(f<b)]),axis=0)).mean(1) for k,(a,b) in bd.items()}; F={k:v/v.mean() for k,v in F.items()}
        o=sum(F.values()); dt=h/SR; N=len(o); G=np.convolve(o,np.hanning(7),'same')
        W=8.; res={k:np.zeros(16) for k in F}; tot=0; bp=[]; ref=None; f2=np.zeros(24)
        for s in np.arange(0,(B-A)-W,W):            # per 8 s: beste tempo en fase (16e-raster, tel zwaarder)
            best=(-1,)
            for per in 60/np.linspace(b0*.96,b0*1.04,81):
                nb=int((W-per)/per)
                for ph in np.arange(0,per,.008):
                    i=((s+ph+np.arange(nb*4)*per/4)/dt).astype(int); i=i[i<N]; v=G[i]; sc=v.mean()+.5*v[::4].mean()
                    if sc>best[0]: best=(sc,per,ph,nb)
            _,per,ph,nb=best; bp.append(60/per); q={}
            for k,v in F.items():
                p=s+ph+np.arange(nb//4*4*4)*per/4; i=(p/dt).astype(int); q[k]=np.array([v[max(0,j-3):j+4].max() if j<N else 0 for j in i]).reshape(-1,16).mean(0)
            # maat van 8 zestienden: kies de draai die het best op de vorige past
            if ref is None: ref={k:v.copy() for k,v in q.items()}
            c=[sum((np.roll(v,r)*ref[k]).sum() for k,v in q.items()) for r in (0,4,8,12)]; r=(0,4,8,12)[int(np.argmax(c))]
            for k,v in q.items(): res[k]+=np.roll(v,r)
        print(f'{n} {A}-{B}s bpm {np.round(bp,1)}')
        for k,v in res.items(): m=v; m=(m-m.min())/(np.ptp(m)+1e-9); print(f'  {k:5}',' '.join('%3d'%(100*x)+('|' if i%4==3 else '') for i,x in enumerate(m)))
