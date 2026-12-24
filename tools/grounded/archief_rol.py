# overzicht + ruwe transcriptie (NNLS op halve tonen) per nummer
import sys,os,glob,numpy as np,librosa,warnings
from scipy.optimize import nnls
from multiprocessing import Pool
warnings.filterwarnings('ignore')
S=os.environ['S']; SR=22050; HOP=512; LO=28; N=72  # E1..
KK=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);KM=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
NM='C C# D D# E F F# G G# A A# B'.split()
T=np.zeros((N+12,N))
for p in range(N):
    for h in range(1,13):
        q=p+12*np.log2(h); i=int(round(q))
        if i<N+12: T[i,p]+=0.75**(h-1)
T/=np.linalg.norm(T,axis=0)
def run(f):
    y,_=librosa.load(f,sr=SR,mono=True,duration=170)
    C=np.abs(librosa.cqt(y,sr=SR,hop_length=HOP,fmin=librosa.midi_to_hz(LO-1/3),n_bins=(N+12)*3,bins_per_octave=36))
    C=C.reshape(N+12,3,-1).max(1)
    C=C/(np.percentile(C,99.5)+1e-9)
    C=np.sqrt(C)
    # per 2 frames
    C=C[:,:C.shape[1]//2*2].reshape(N+12,-1,2).mean(2)
    A=np.stack([nnls(T,c)[0] for c in C.T],1)
    on=librosa.onset.onset_strength(y=y,sr=SR,hop_length=HOP)
    tempo,beats=librosa.beat.beat_track(onset_envelope=on,sr=SR,hop_length=HOP)
    ch=np.array([A[[i for i in range(N) if (i+LO)%12==k]].sum() for k in range(12)])
    r=sorted([(np.corrcoef(np.roll(K,k),ch)[0,1],NM[k]+m) for k in range(12) for K,m in((KK,''),(KM,'m'))])[::-1][:3]
    dur=librosa.get_duration(path=f)
    d=f.split('/')[-2][:4]; b=os.path.basename(f)[:-4]
    np.savez_compressed(f'{S}/roll/{d}_{b.replace("/","_")}.npz',A=A.astype('f4'),on=on,beats=beats,tempo=tempo)
    return f"{d} {b:52s} {dur:5.0f}s bpm~{float(np.ravel(tempo)[0]):5.1f} "+' '.join(f'{n}({c:.2f})' for c,n in r)+f" aanslagen/s {len(librosa.onset.onset_detect(onset_envelope=on,sr=SR,hop_length=HOP))/(len(y)/SR):.1f}"
if __name__=='__main__':
    os.makedirs(S+'/roll',exist_ok=True)
    fs=sorted(glob.glob(S+'/mz/*/*.mp3'))
    with Pool(4) as p:
        for l in p.imap(run,fs): print(l,flush=True)
