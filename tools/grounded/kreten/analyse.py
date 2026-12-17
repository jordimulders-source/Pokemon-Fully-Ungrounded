"""Kreten-studie: meet alle kreten in sound/direct_sound_samples/cries.
Gebruik: python3 tools/grounded/kreten/analyse.py [naam ...]
Per kreet: rate, duur, aantal 'lettergrepen' (energiepieken), toonhoogte (autocorrelatie),
spectrale helderheid (centroid) en ruisigheid (flatness)."""
import wave, glob, os, sys, numpy as np
D='sound/direct_sound_samples/cries'
def load(f):
    w=wave.open(f); r=w.getframerate(); sw=w.getsampwidth(); b=w.readframes(w.getnframes())
    x=np.frombuffer(b,np.uint8).astype(float)-128 if sw==1 else np.frombuffer(b,'<i2').astype(float)/256
    return r,x/128
def feats(f):
    r,x=load(f); dur=len(x)/r; hop=int(r*0.01); win=hop*4
    fr=[x[i:i+win] for i in range(0,len(x)-win,hop)]
    if not fr: return None
    rms=np.array([np.sqrt(np.mean(a*a)) for a in fr]); thr=0.25*rms.max()
    on=rms>thr; syl=int(np.sum(on[1:]&~on[:-1])+on[0])
    W=np.hanning(win); C=[];F=[];P=[]
    for a,e in zip(fr,rms):
        if e<thr: continue
        s=np.abs(np.fft.rfft(a*W))+1e-9; fq=np.fft.rfftfreq(win,1/r)
        C.append((s*fq).sum()/s.sum()); F.append(np.exp(np.mean(np.log(s)))/s.mean())
        ac=np.correlate(a,a,'full')[win-1:]; lo,hi=int(r/1000),int(r/60)
        k=lo+np.argmax(ac[lo:hi]); 
        if ac[k]>0.4*ac[0]: P.append(r/k)
    return dict(rate=r,dur=dur,syl=syl,centroid=np.median(C),flat=np.median(F),
                pitch=np.median(P) if P else 0,voiced=len(P)/max(1,len(C)),peak=np.abs(x).max(),
                rms=np.sqrt(np.mean(x[np.abs(x)>0.02]**2)))
if __name__=='__main__':
    names=sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(D+'/*.wav'))]
    for n in names:
        f=feats(f'{D}/{n}.wav'); 
        if f: print(n, ' '.join(f'{k}={v:.2f}' if isinstance(v,float) else f'{k}={v}' for k,v in f.items()))
