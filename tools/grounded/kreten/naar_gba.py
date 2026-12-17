"""Ruwe opname (wav, elke rate/bitdiepte/stereo) -> kreet in het formaat van de bestaande kreten.
Gebruik: python3 tools/grounded/kreten/naar_gba.py in.wav uit.wav [--rate 13379] [--dubbel]
- mono, stilte eraf, resample naar 13379 Hz (Gen 4+-kreten; 10512 = Gen 1-3-korrel),
- luidheid gelijk aan de mediaan van de bestaande kreten (rms ±0,27 in de klinkende delen; pieken boven 1 zacht begrensd),
- korte fade-out, 8-bit unsigned (wat wav2agb -c in de build verwacht).
--dubbel schrijft ook uit_dubbel.wav: alleen wat in dubbelgevechten klinkt (±0,33 s + uitsterven)."""
import sys, wave, numpy as np
def lees(f):
    w=wave.open(f); r=w.getframerate(); sw=w.getsampwidth(); ch=w.getnchannels(); b=w.readframes(w.getnframes())
    x={1:lambda:(np.frombuffer(b,np.uint8).astype(float)-128)/128,2:lambda:np.frombuffer(b,'<i2')/32768,
       4:lambda:np.frombuffer(b,'<i4')/2**31}[sw]()
    return r,x.reshape(-1,ch).mean(1)
def schrijf(f,r,x):
    w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(1); w.setframerate(r)
    w.writeframes(np.clip(np.round(x*127+128),0,255).astype(np.uint8).tobytes()); w.close()
def maak(x,r,doel):
    a=np.abs(x); k=np.where(a>0.02*a.max())[0]; x=x[k[0]:k[-1]+1]
    n=int(len(x)*doel/r); t=np.linspace(0,len(x)-1,n)
    # anti-aliasing: windowed-sinc laagdoorlaat op 0,45 x de doelrate, dan lineair resamplen
    if r>doel:
        fc=0.45*doel/r; k=np.arange(-64,65); h=np.sinc(2*fc*k)*2*fc*np.hamming(len(k)); x=np.convolve(x,h/h.sum(),'same')
    x=np.interp(t,np.arange(len(x)),x)
    act=x[np.abs(x)>0.05*np.abs(x).max()]; x=x*(0.27/np.sqrt(np.mean(act**2)))
    # alleen begrenzen, niet opblazen: blokgolven zijn bij dezelfde rms al even luid
    if np.abs(x).max()>1: x=np.tanh(x*1.2)/np.tanh(1.2)
    f=int(0.03*doel); x[-f:]*=np.linspace(1,0,f); return x
if __name__=='__main__':
    a=sys.argv[1:]; doel=int(a[a.index('--rate')+1]) if '--rate' in a else 13379
    r,x=lees(a[0]); y=maak(x,r,doel); schrijf(a[1],doel,y)
    if '--dubbel' in a:
        n=int(doel*20/60); z=y[:n+int(doel*0.15)].copy(); z[n:]*=np.linspace(1,0,len(z)-n); schrijf(a[1][:-4]+'_dubbel.wav',doel,z)
    print(f'{a[1]}: {len(y)/doel:.2f} s, {doel} Hz, ±{int(len(y)/doel*7000/1000)} KB in de ROM')
