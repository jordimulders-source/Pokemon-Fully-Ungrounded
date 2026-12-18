"""Meet 'volheid' (KRETEN.md, 18 dec): energie per band, % tijd binnen 10 dB van de piek, gelijktijdige spectrumpieken.
python3 tools/grounded/kreten/volheid.py pad.wav ..."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naar_gba
def meet(p):
    r,x=naar_gba.lees(p); X=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/r); T=X.sum()
    b=[X[(f>=a)&(f<c)].sum()/T*100 for a,c in [(0,300),(300,1000),(1000,3000),(3000,7000)]]
    hop=int(r*0.02); e=np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0,len(x)-hop,hop)])+1e-6
    loud=(20*np.log10(e/e.max())>-10).mean()*100; n=1024; cnt=[]
    for i in range(0,len(x)-n,n):
        s=np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))
        if s.max()<1: continue
        cnt.append(((s[1:-1]>s[:-2])&(s[1:-1]>s[2:])&(s[1:-1]>0.1*s.max())).sum())
    return b,loud,float(np.median(cnt))
if __name__=='__main__':
    for p in sys.argv[1:]:
        b,l,c=meet(p); print(os.path.basename(p).ljust(18),'banden %:'+' '.join(f'{v:5.1f}' for v in b),f' >-10dB {l:4.0f}%  pieken {c:.0f}')
