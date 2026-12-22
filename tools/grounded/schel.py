"""Fully Ungrounded: hoe schel is elk deel? Energie per band (2-5 kHz = schel) uit een opname van batchrec.py.
Delen en tempo staan nu op Battle! Trainer ronde 13. Gebruik: python3 tools/grounded/schel.py <opname.wav> [...]"""
import sys,subprocess,numpy as np
bar=240/188
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','32000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    print(f.split('/')[-1])
    for n,a,b in(('intro',2,6),('A',6,14),('B',14,22),('C',22,30),('D',30,38),('E',38,46),('F',46,54),('terug',54,60)):
        y=x[int((a*bar)*32000):int(b*bar*32000)];X=abs(np.fft.rfft(y))**2;fr=np.fft.rfftfreq(len(y),1/32000)
        e=lambda l,h:10*np.log10(X[(fr>=l)&(fr<h)].sum()/len(y)**2)
        print('  %-7s totaal %.1f  0,5-1k %.1f  1-2k %.1f  2-5k %.1f dB'%(n,e(60,16000),e(500,1000),e(1000,2000),e(2000,5000)))
