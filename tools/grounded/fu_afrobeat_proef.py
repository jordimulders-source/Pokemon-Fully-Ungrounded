"""fu_afrobeat_proef.py <map afrobeat_battle_theme uit pokemon-muziekbibliotheek>: proefclips van Jordi's afrobeat-idee (31 dec), buiten de ROM.
Speelt de samples van de game na (21024 Hz) met vaste noten van bas en blazers; schrijft mp3's van ronde 7 in de huidige map (RONDE=zaag of zaag2 ervoor = zaag-intro's; zaag2 vraagt apt-pakket musescore-general-soundfont-small; RONDE=r1 t/m r6 = eerdere rondes)."""
import sys,struct,random,subprocess,wave
import numpy as np
import os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
sys.path.insert(0,R+'tools/grounded')
D=sys.argv[1];sys.argv=sys.argv[:1]
import fu_samples as F
import mido
def lees(f):
    o=[]
    for t in mido.MidiFile(f'{D}/{f}.mid').tracks[1:]:
        k=0;a={};r=[]
        for x in t:
            k+=x.time
            if x.type=='note_on' and x.velocity:a[x.note]=(k,x.velocity)
            elif x.type in('note_off','note_on') and x.note in a:b,v=a.pop(x.note);r.append([b/120,(k-b)/120,x.note,v])
        o.append(sorted(r))
    return o
zin2=[68,72,70,65,66,61]                       # zoals gehumd, op de toonladder
def hum(h):
    i=0;o=[]
    for a,d,p,v in h:
        if 38<a<49:p=zin2[i];i+=1
        o.append([a,d,p,v])
    assert i==6;return o

SR=21024;Z=60/float(os.environ.get('BPM','122'))/4
def wav(n):
    b=open(R+'sound/direct_sound_samples/'+n+'.wav','rb').read();i=12;lp=None;u=60;fr=0
    while i+8<=len(b):
        k,l=b[i:i+4],struct.unpack('<I',b[i+4:i+8])[0];d=b[i+8:i+8+l]
        if k==b'fmt ':sr=struct.unpack('<HHIIHH',d[:16])[2]
        if k==b'smpl':
            q=struct.unpack('<%dI'%(l//4),d[:l//4*4]);u=q[3];fr=q[4]/2**32
            if q[7]:lp=(q[11],q[12]+1)
        if k==b'data':x=(np.frombuffer(d,np.uint8).astype(float)-128)/128
        i+=8+l+l%2
    return x,sr,u+fr,lp
C={}
def gm(p,n):                                   # nieuwe klank uit de soundfont, teruggebracht tot GBA-kwaliteit (8 bit)
    a=F.render(p,n,2.6,115);a=F.norm(F.resample(a,F.SR,SR));return np.round(a*127)/127,SR,n,None
SET={'gitaar':['fu/fu_dada_fender_%d_h0'%n for n in(59,61,64,67,71,74)],'vinger':['sc88pro_fingered_bass'],'plectrum':['fu/fu_dada_bas_38'],'fretless':['sc88pro_fretless_bass'],
 'trompet':['sc88pro_trumpet_60','sc88pro_trumpet_72'],'trombone':['fu/fu_trombone_55','fu/fu_trombone_67']}
def shekere():
    # kalebas met kralen: twee cabasa-lagen uit FluidR3 (GM 69) vlak na elkaar en een doffe kalebasklop eronder
    a=F.fit(F.render('drum',69,.3,110),int(F.SR*.22));k=int(.012*F.SR);y=a.copy();y[k:]+=.6*a[:-k]
    t=np.arange(len(y))/F.SR;y=F.norm(y)+.30*np.sin(2*np.pi*190*t)*np.exp(-t/.02)
    y=F.norm(F.resample(y,F.SR,SR));y[-400:]*=np.linspace(1,0,400);return np.round(y*127)/127,SR,60,None
OPN=os.environ.get('OPNAMES','')                 # map met uitgepakte npm-pakketten tonejs-instrument-{saxophone,trumpet}-wav (samples CC-BY 3.0)
def opname(soort,n,spelers=1):
    # echte opname van een lange toon; begint waar de toon 45% van zijn sterkte heeft; tweede speler = een andere opname, iets later
    y=np.zeros(int(SR*2.6))
    def een(n0,naar):
        nm='C Cs D Ds E F Fs G Gs A As B'.split();f='%s/%s/package/%s%d.wav'%(OPN,soort,nm[n0%12],n0//12-1)
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(F.SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
        e=np.convolve(abs(a),np.ones(300)/300,'same');i=max(0,int(np.argmax(e>.45*np.median(e[:F.SR*2])))-200);a=a[i:i+int(F.SR*3.5)];a[:150]*=np.linspace(0,1,150)
        a=F.shift(a,100*(naar-n0)) if naar!=n0 else a
        return F.resample(a,F.SR,SR)
    heb=[48,53,57,58,63,65,67,74] if soort=='trumpet' else [h for h in range(49,82) if h!=57]
    keus=sorted(heb,key=lambda h:abs(h-n))[:spelers]
    for j,h in enumerate(keus):
        a=een(h,n);i=int(.012*j*SR);a=a[:len(y)-i];y[i:i+len(a)]+=a*(1,.8)[j]/(np.sqrt((a[:SR]**2).mean())+1e-9)
    if spelers>1:                              # feller aangeblazen: tot +6 dB boven 1,5 kHz
        P=np.fft.rfft(y);h=np.fft.rfftfreq(len(y),1/SR);y=np.fft.irfft(P*10**(6/20*np.clip(np.log2(np.maximum(h,1)/1100),0,1)),len(y))
    y=F.norm(y);return np.round(y*127)/127,SR,n,None
OPNAME={'trompet_echt':('trumpet',(57,60,63,66)),'sax_echt':('saxophone',(50,54,58,62)),'bari_echt':('saxophone',(49,))}
# ronde 4: echte KORTE stoten (staccato, hard gespeeld) plus aangehouden tonen, elke noot zijn eigen opname; alles CC0:
# trompet = sgossner/VSCO-2-CE, tenorsax = sgossner/VCSL, baritonsax (Conn uit 1926) = sfzinstruments/karoryfer.bear-sax
STO=os.environ.get('STOTEN','')                # map waarin sgossner/ en sfzinstruments/ staan
STUK={'ho_solohard':('sgossner/vsco-2-ce/Brass/Trumpet/sus/*_v3_*.wav',57,84),'st_solotp':('sgossner/vsco-2-ce/Brass/Trumpet/stac/*_v3_*%s.wav',57,84),'ho_solotp':('sgossner/vsco-2-ce/Brass/Trumpet/susvib/*_v2_*.wav',57,84),
      'st_alt':('sfzinstruments/karoryfer.weresax/Samples/alto/*_f_%s_cnd.wav',49,70),'ho_alt':('sfzinstruments/karoryfer.weresax/Samples/alto/*_f_%s_cnd.wav',49,70),
      'st_trompet':('sgossner/vsco-2-ce/Brass/Trumpet/stac/*_v3_*%s.wav',56,68),'ho_trompet':('sgossner/vsco-2-ce/Brass/Trumpet/sus/*_v3_*.wav',56,68),
      'st_tenor':('sgossner/vcsl/Aerophones/Reed Aerophones/Tenor Saxophone/Staccato/*_vl2_*.wav',46,69),'ho_tenor':('sgossner/vcsl/Aerophones/Reed Aerophones/Tenor Saxophone/Non-Vibrato/*_vl3_*.wav',46,69),
      'st_bari':('sfzinstruments/karoryfer.bear-sax/Samples/*_vl4_%s.wav',38,54),'ho_bari':('sfzinstruments/karoryfer.bear-sax/Samples/*_looped_f.wav',38,54)}
def stoten(s):
    import glob,re
    s,rr=(s[:-1],s[-1]);pat,lo,hi=STUK[s];pat=pat.replace('%s','rr'+('2' if rr=='3' else rr));uit=[]
    for f in sorted(glob.glob(STO+'/'+pat)):
        m=re.search(r'(?:^|_)([A-Ga-g])([#b]?)(\d)_',f.split('/')[-1]);n={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}[m[1].lower()]+(m[2]=='#')-(m[2]=='b')+12*(int(m[3])+2)   # de sets schrijven alles een octaaf te laag
        if not lo-2<=n<=hi+2:continue
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
        e=np.convolve(abs(a),np.ones(100)/100,'same');i=max(0,int(np.argmax(e>.2*e[:SR].max()))-90);a=a[i:i+int(SR*2.7)];kop=int(SR*2.2);a[:60]*=np.linspace(0,1,60)
        ho=s[:3]=='ho_';w_=a[int(.3*SR):int(.9*SR)] if ho else a[400:2900]      # lange toon: stemmen op het stuk dat je hoort, niet op de aanzet
        P=np.fft.irfft(abs(np.fft.rfft(w_*np.hanning(len(w_)),65536))**2);T=SR/(440*2**((n-69)/12));k=np.arange(int(T*.96),int(T*1.04)+2);j=int(k[np.argmax(P[k])])
        d=P[j-1]-2*P[j]+P[j+1];j+=.5*(P[j-1]-P[j+1])/d;c=12*np.log2(T/j)
        if abs(c)>.5:continue
        if ho:                                 # alle spelers krijgen hetzelfde verloop: samen inzetten, samen aanhouden
            e=np.sqrt(np.convolve(a**2,np.ones(840)/840,'same'));a=a/np.maximum(e,.12*e[:kop].max());a*=np.interp(np.arange(len(a))/SR,(0,.02,.12,.3),(.2,1.15,1,1))
        a=np.tanh(1.1*a/abs(a[:kop]).max());a*=.22/np.sqrt((a[:int(.16*SR)]**2).mean());uit.append((np.round(np.clip(a,-1,1)*127)/127,SR,n+c,None))   # c = afwijking in halve tonen, wordt bij het spelen gecorrigeerd
    assert uit,s;return uit
def solotrompet():                             # krachtig (Jordi: 'de trompet klinkt nog niet krachtig genoeg'): aanzet van de harde stoot, dan de hardst geblazen lange toon
    st,ho=stoten('st_solotp1'),stoten('ho_solohard1');uit=[]
    for x,_,u,_ in st:
        y,_,v,_=min(ho,key=lambda q:abs(q[2]-u))
        if abs(v-u)>1:continue
        i=np.arange(int(len(y)/2**((u-v)/12))-2)*2**((u-v)/12);y=np.interp(i,np.arange(len(y)),y)     # lange toon op de stemming van de stoot
        n=len(y);z=np.zeros(n);z[:min(n,len(x))]=x[:n];t=np.arange(n)/SR;f=np.clip((t-.05)/.07,0,1);a=z*np.cos(f*np.pi/2)*1.15+y*np.sin(f*np.pi/2)
        P=np.fft.rfft(a);h=np.fft.rfftfreq(n,1/SR);a=np.fft.irfft(P*10**(4.5/20*np.clip(np.log2(np.maximum(h,1)/1000),0,1)),n)      # harder geblazen koper is feller: tot +4,5 dB boven 2 kHz (+9 was 'net iets too much')
        a*=.18/np.sqrt((a[:int(.4*SR)]**2).mean());a*=min(1,.98/abs(a).max())                      # geen vervorming en nergens tegen de grens (Jordi: 'beetje overload')
        uit.append((np.round(np.clip(a,-1,1)*127)/127,SR,u,None))
    return uit
def piano():                                   # staande piano, hard aangeslagen (VSCO-2-CE, CC0), om de vier halve tonen een opname
    import glob
    uit=[]
    for f in sorted(glob.glob(STO+'/sgossner/vsco-2-ce/Keys/Upright Piano/Player_dyn3_rr1_*.wav')):
        i=int(f[-7:-4])//2;n=21+4*i
        if not 45<=n<=94:continue
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
        k=max(0,int(np.argmax(abs(a)>.08*abs(a).max()))-20);a=a[k:k+int(2.2*SR)];a[:20]*=np.linspace(0,1,20);w_=a[2000:12000];P=abs(np.fft.rfft(w_*np.hanning(len(w_)),1<<18));fr=SR/(1<<18)
        beste=max(range(-600,601,2),key=lambda c:sum(np.log(P[int(440*2**((n+c/100-69)/12)*h/fr)]+1e-3) for h in(1,2,3)))/100     # afwijking van de verwachte toon
        a=np.tanh(1.3*a/abs(a).max());a/=abs(a).max();uit.append((np.round(a*127)/127,SR,n+beste,None))
    return uit
def groep(prog,n):
    # blazerssectie in een sample: drie spelers (ontstemd, net niet tegelijk), een schepje van onderaf en wat rauwheid; bron MuseScore General
    F.SF2='/usr/share/sounds/sf3/MuseScore_General.sf3'
    a=F.render(prog,n,2.6,122);F.SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2';a=F.norm(a);y=np.zeros(int(F.SR*2.6))
    for c,ms,g in((0,0,1),(9,13,.75),(-8,22,.7)):
        q=F.shift(a,c);i=int(ms*F.SR/1000);q=q[:len(y)-i];y[i:i+len(q)]+=g*q
    y=np.tanh(1.8*F.norm(y));y=F.norm(F.resample(y,F.SR,SR));return np.round(y*127)/127,SR,n,None
GROEP={'trompetten':(56,(56,62,68)),'tenoren':(66,(50,56,62)),'baritons':(67,(42,48,54))}
def klank(s,p):
    if s not in C:C[s]=solotrompet() if s=='solokracht' else stoten(s+'1') if s[3:]=='solotp' else piano() if s=='piano' else stoten(s) if s[:-1] in STUK else [gm(66,n) for n in(54,60,66)] if s=='sax' else [opname(OPNAME[s[:-1]][0],n,int(s[-1])) for n in OPNAME[s[:-1]][1]] if s[:-1] in OPNAME else [groep(GROEP[s][0],n) for n in GROEP[s][1]] if s in GROEP else [gm(67,n) for n in(42,48,54)] if s=='bari' else [shekere()] if s=='shekere' else [wav(n) for n in SET.get(s,['fu/'+s])]
    if s[:-1] in STUK and s[-1]=='3':p+=1 if s=='ho_trompet3' else 2.2             # tweede speler: pakt altijd een andere opname dan de eerste
    return min(C[s],key=lambda q:abs(q[2]-p))
def noot(s,p,dur,drum=False,glij=0):
    x,sr,u,lp=klank(s,60 if drum else p);st=sr*2**((p-60 if drum else p-u)/12)/SR
    n=int((dur+.07)*SR) if not drum else int(len(x)/st)-1
    i=np.arange(n)*st
    if glij:i=np.cumsum(st*2**(glij*np.clip(1-np.arange(n)/(.055*SR),0,1)/12))   # glijdt in 55 ms naar de toon
    if s=='solokracht' and dur>.33:              # vibrato pas nadat de toon staat
        t_=np.arange(n)/SR;i=np.cumsum(st*2**(.22*np.clip((t_-.22)/.25,0,1)*np.sin(2*np.pi*5.4*t_)/12))
    if lp:i=np.where(i>=lp[1],lp[0]+(i-lp[0])%(lp[1]-lp[0]),i)
    y=np.where(i<len(x)-1,np.interp(i,np.arange(len(x)),x,right=0),0)
    if not drum:
        k=int(.07*SR);y[-k:]*=np.linspace(1,0,k)
    return y
from scipy.signal import fftconvolve
def mix(partijen,naam,lang=132):
    if os.environ.get('DUMP'):                 # alleen de noten en klanken wegschrijven, voor de omzetting naar de GBA (fu_afro.py)
        import pickle
        for s,nt,g,pan,drum in partijen:
            if nt:noot(s,nt[0][2],.1,drum)
        pickle.dump((partijen,dict(C),lang),open(os.environ['DUMP'],'wb'));return
    n=int((lang*Z+1.2)*SR);o=np.zeros((n,2));bl=np.zeros((n,2));solo=np.zeros((n,2))
    for s,nt,g,pan,drum in partijen:
        for a,d,p,v,*gl in nt:
            y=noot(s,p,d*Z,drum,*gl)*g*(v/115)**1.3;i=int(a*Z*SR);y=y[:n-i]
            q=solo if s=='solokracht' else bl if s[3:]=='solotp' or naam[:5] in('zaag5','zaag6','opbou','piano','tromp') and s[:-1] in STUK else o
            q[i:i+len(y),0]+=y*np.cos((pan+1)*np.pi/4);q[i:i+len(y),1]+=y*np.sin((pan+1)*np.pi/4)
    if bl.any() and naam[:5] in('zaag6','opbou'):   # climax: vanaf het slotakkoord harder en feller (harder geblazen koper is ook scherper)
        extra=4 if 'tel_langer' in naam else 0;t=np.arange(n)/SR/Z+8;sterk=np.interp(t,(23.5,24,28,31+extra,32+extra,40,42),(.92,1.0,1.0,1.1,1.1,1.1,1.0))
        for c in(0,1):
            f=np.fft.rfft(bl[:,c]);h=np.fft.rfftfreq(n,1/SR);hoog=np.fft.irfft(f*np.clip(np.log2(np.maximum(h,1)/900),0,1),n)
            bl[:,c]=(bl[:,c]+hoog*np.interp(t,(23.5,24,32+extra,40,42),(0,.15,.4,.4,.15)))*sterk
        c_=2.0*np.sqrt((bl[int(16*Z*SR):int(24*Z*SR)]**2).mean());bl=c_*np.tanh(bl/c_)      # pieken rond maken, anders drukt de climax de groove weg
    bl+=solo                                   # solotrompet gaat niet door de begrenzer van de blazers
    if bl.any():                               # een kleine ruimte om de blazers: vroege weerkaatsingen en een korte staart
        rg=np.random.default_rng(3);L_=int(.45*SR);t=np.arange(L_)/SR;ir=rg.normal(size=(L_,2))*np.exp(-t/.09)[:,None]*(t>.012)[:,None]
        ir=np.apply_along_axis(lambda x:np.convolve(x,np.ones(3)/3,'same'),0,ir);ir/=np.sqrt((ir**2).sum(0))
        for c in(0,1):o[:,c]+=bl[:,c]+.42*fftconvolve(bl[:,c],ir[:,c])[:n]
    for ms,g in((61,.10),(97,.07)):k=int(ms*SR/1000);o[k:]+=g*o[:-k,::-1]
    o*=.8/abs(o).max();w=wave.open(naam+'.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',naam+'.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','192k',naam+'.mp3'],check=True)
H,B=lees('afrobeat_samen_loop');HEEL=hum(H);H=[x for x in hum(H) if x[0]<130];B=[x for x in B if x[0]<130]
def patroon(p,vol):                           # p: twee maten van 16, cijfer = sterkte 1-9
    random.seed(p);p=p.replace(' ','');assert len(p)==32,(len(p),p);o=[]
    for m in range(0,128,32):
        for i,c in enumerate(p):
            if c!='.':o.append([m+i+0.0,1,60,int(c)*12.5+random.uniform(-4,4)])
    return [x for x in o if x[0]<130]
ZACHT=.5   # Jordi: 'het is geen luide percussie'
L=lambda s,p,g,pan=0:(s,patroon(p,1),g*ZACHT,pan,True)
#            1   2   3   4    1   2   3   4
shek=L('fu_shaker',      '8364 8364 8364 8364 8364 8364 8364 8375',.95,.4)
stok=L('fu_claves',      '7..7 ..7. ..7. 7... 7..7 ..7. ..7. 7...',.50,-.45)
kit=[L('fu_dada_kick',   '9... ..6. ..8. .... 9... ..6. ..8. ..5.',.50),
     L('fu_dada_snare',  '.... 7..3 .3.. 8..4 .... 7..3 .3.6 ..4.',.55,.05),
     L('fu_dembow_hat',  '7.5. 7.5. 7.5. 7.5. 7.5. 7.5. 7.5. 7...',.65,.25),
     L('fu_dembow_hat_open','.... ..6. .... .... .... ..6. .... ..7.',.55,.25)]
conga=[L('fu_conga_open','.... ..88 .... ..8. .... ..88 .... .788',.45,-.3),
       L('fu_tumba',     '.... .... 8..7 .... .... .... 8..7 ....',.42,-.35),
       L('fu_conga_slap','4..4 8... ...4 8..4 4..4 8... ...4 8...',.50,-.25)]
bel=[L('fu_agogo_lo',    '7... ..7. .... ..6. 7... ..7. .... ..6.',.28,.5),L('fu_agogo_hi','...6 .... ..7. .... ...6 .... ..7. ....',.26,.5)]
kick=[kit[0]]
P1=kit+[shek,stok];P2=kick+conga+[shek,stok]+bel;P3=kit+conga+[shek,stok]
# ronde 2 (Jordi over ronde 1: 'net te latin'): geen clave, geen conga-tumbao, echte shekere, kick op 1 en 3 en zacht vlak na 2 en 4
laag=lambda s,p,g,pan,toon:(s,[[a,d,toon,v] for a,d,_,v in patroon(p,1)],g*ZACHT,pan,True)
SH=L('shekere',          '7354 7354 7354 7354 7354 7354 7354 7355',1.0,.35)
KIT2=[L('fu_dada_kick',  '9... .4.. 8... .4.. 9... .4.. 8... .54.',.50),
      L('fu_dada_snare', '...3 5..3 .3.. 3.6. ...3 5..3 .3.3 5..3',.50,.05),
      L('fu_dembow_hat', '6.4. 6.4. 6.4. 6... 6.4. 6.4. 6.4. 6...',.50,.25),
      L('fu_dembow_hat_open','.... .... .... ..5. .... .... .... ..5.',.45,.25)]
TIK=L('fu_claves',       '6... 6... 6... 6... 6... 6... 6... 6.4.',.35,-.45)
DIEP=[laag('fu_tumba',   '.... ...6 ..7. .... .... ...6 ..7. .5..',.55,-.3,55),laag('fu_conga_open','.... .... .... .5.. .... .... .... ...6',.40,-.35,55)]
R2=[KIT2+[SH,TIK],KIT2+[SH,TIK]+DIEP,[KIT2[0],KIT2[2],SH]+DIEP]
# ronde 3: rolverdeling uit bladmuziek die Jordi stuurde (Fela Kuti); alleen de werkwijze, eigen riffs en patronen
TIK3=L('fu_claves',      '..64 ..64 ..64 ..64 ..64 ..64 ..64 ..64',.42,-.45)     # stokjes: twee tikjes na elke tel
SHOP=L('shekere',        '8... 8... 8... 8... 8... 8... 8... 8.3.',1.0,.35)      # op de tel
SHTU=L('shekere',        '..8. ..8. ..8. ..8. ..8. ..8. ..8. ..8.',1.0,.35)      # ertussenin
KIT3=[L('fu_dada_kick',  '93.. .5.. 83.. .5.. 93.. .5.. 8... .56.',.50),
      L('fu_dada_snare', '...6 ...3 ..3. .6.. ...6 ..3. ...5 .6.3',.50,.05),
      L('fu_dembow_hat', '6.4. 6.4. 6.4. 6.4. 6.4. 6.4. 6.4. 6.4.',.45,.25)]
CON3=[laag('fu_conga_open','...6 7... ...6 .... ...6 7... ...6 5...',.38,-.35,58),
      laag('fu_tumba',     '.... ...6 7... ...6 .... ...6 7... ...6',.45,-.3,58)]
def lus(maten):                                # maten: per maat [(plek, lengte, tonen, kracht)]
    o=[]
    for m in range(8):
        for a,d,t,v in maten[m%len(maten)]:o+=[[16*m+a,d,p,v] for p in t]
    return o
GIT1=lus([[(2,.8,[61],100),(4,.8,[63],90),(6,.8,[61],95),(7,.8,[58],85),(8,1.6,[61],100),(11,.8,[58],90),(13,.8,[56],85)],
          [(2,.8,[61],100),(4,.8,[65],95),(6,.8,[63],90),(7,.8,[61],85),(8,1.6,[63],100),(11,.8,[61],90),(13,.8,[58],85)]])
GIT2=lus([[(4,.6,[65,70,73],95),(7,.6,[65,70,73],80),(12,.6,[65,70,73],90)],[(4,.6,[65,70,73],95),(7,.6,[65,68,73],85),(10,.6,[65,68,73],80),(15,.6,[65,70,73],85)]])
# ronde 4: Jordi over de bas: 'iets te mechanisch gespeeld, net te weinig funk erin'. Zelfde noten en plekken, andere speelwijze.
# plek in de maat: (kracht, lengte, glijden) voor maat 1 en maat 2
SPEEL=[{9:(74,.55,0),10:(106,1.7,-2),12:(84,.8,0),14:(112,1.8,0),0:(127,2.9,0),3:(82,.8,0),5:(108,3.2,0)},
       {9:(68,.5,0),10:(100,1.1,0),12:(94,1.7,0),14:(106,1.2,-2),0:(127,2.6,0),3:(92,1.6,-1),5:(98,2.2,0)}]
# ronde 5, Jordi: 'een paar noten wat langer gespeeld'. Lengte per plek in zestienden, hooguit tot de volgende noot
LANG1={0:3,5:3.9,14:2}; LANG2={**LANG1,9:.9,10:2,12:2,3:2}
def funk(n,laat=0,glij=False,dood=False,lang={}):
    o=[]
    for a,d,p,v in n:
        q=int(a)%16;m=int((a+7)//16)%2;k,l,g=SPEEL[m][q];l=lang.get(q,l)
        o.append([a+(laat if q else 0),l,p,k,g if glij else 0])
    if dood:                                   # dode noten: gedempte tikjes in de gaten, veel zachter
        for m in range(1,8):
            for q,k in(((8,48),(15,42)) if m%2 else ((7,40),(8,50))):o.append([16*m+q+laat,.3,34,k,0])
    return sorted(o)
# ronde 6: lengtes (zestienden) uit de voiceclip gemeten, per rondje, en de sterkte per noot (mediaan)
GEHUMD={9:[.7,.4,.6,.5,.4,.3,.7,.4],10:[.7,.7,.6,.6,.6,.5,.7,.6],12:[.7,.7,.8,.7,.7,.6,.7,.6],14:[.7,.9,.8,.8,.8,.7,.8,.7],
        0:[2.9,2.6,2.9,2.8,2.7,2.8,3,2.7],3:[2,1.9,1.2,1.7,1.6,1.1,1.3,2],5:[1.3,1,2.7,1.3,1.1,1.3,1.5,1.3]}
STERK={9:1,10:.99,12:.83,14:.6,0:.87,3:.57,5:.54}
# ronde 7: snappy aanloop uit de hum (mediane lengtes), slot langer en niet zachter wegzakkend, elk rondje gelijk: plek -> (kracht, lengte)
VAST={9:(114,.5),10:(116,.6),12:(104,.7),14:(98,.8),0:(124,2.8),3:(108,1.8),5:(110,3)}
vast=lambda n,laat=0:[[a+(laat if a%16 else 0),VAST[int(a)%16][1],p,VAST[int(a)%16][0]] for a,d,p,v in n]
def gehumd(n):
    return [[a,GEHUMD[int(a)%16][int((a+7)//16-1)%8],p,122*STERK[int(a)%16]**.45] for a,d,p,v in n]
# zaag-intro (31 dec): per tel 3 halve tonen omlaag en 1 omhoog, van Bb4 in zes tellen naar A3; S = saxen, T = trompetten, X = allemaal
def zaag(soort):
    g=lambda k,w,a:[(a+i,.85,70-2*k-i,w) for i in range(4)]               # groepje k van de zaag, begint op plek a
    klim=[(24,.85,63,'S'),(25,.85,64,'S'),(26,.85,65,'T'),(27,.85,66,'T'),(28,.85,67,'S'),(29,.85,68,'S'),(30,2,69,'X')]
    gat=[(0,2,70,'S'),(3,1.2,69,'S'),(5,2,67,'S'),(9,.85,68,'T'),(10,1.4,67,'T'),(12,1.4,66,'T'),(14,1.4,65,'T')]   # ritme van Jordi's bas
    if soort=='A':n=sum([g(k,'ST'[k%2],4*k) for k in range(6)],[])+[(24,.9,57,'X'),(27,.9,57,'X'),(28,4,57,'X')]
    if soort=='B':n=gat+[(16,2,64,'S'),(19,1.2,63,'S'),(21,2,61,'S'),(25,.85,62,'X'),(26,1.4,61,'X'),(28,1.4,59,'X'),(30,2,57,'X')]
    if soort=='C':n=g(0,'S',0)+g(1,'S',4)+g(2,'T',8)+g(3,'T',12)+g(4,'S',16)+g(5,'T',20)+klim
    if soort=='D':n=gat+g(3,'S',16)+g(4,'T',20)+klim
    # korter, op verzoek van Jordi: zo lang als FireRed (2,8 s; zes tellen = 2,95 s) en Emerald (2,4 s; vijf tellen = 2,46 s)
    if soort=='E':n=g(0,'S',8)+g(1,'T',12)+g(2,'S',16)+g(3,'T',20)+klim
    if soort=='F':n=g(0,'S',12)+g(1,'T',16)+g(2,'S',20)+g(3,'T',24)+[(28,.9,57,'X'),(29.5,2.3,57,'X')]
    n.append((32,.9,58 if soort in 'ABF' else 70,'X'))                      # landing op Bb, tegelijk met de percussie
    k=lambda a,l:112+8*(l>1.9) if a%4 in(0,3) or l>1.3 else 92
    sax_=[[a,l,p,k(a,l)] for a,l,p,w in n if w in 'SX'];tr=[[a,l,p,k(a,l)] for a,l,p,w in n if w in 'TX']
    return [b('sax',sax_,.52,-.35),b('bari',[[a,l,p-12,v] for a,l,p,v in sax_],.42,-.45),b('trompet',tr,.50,.35),b('trompet',[[a,l,p+12 if soort in 'ABF' and a>=24 and p<60 else p,v] for a,l,p,v in tr],.22,.5)]
def zaag_e(soort,kl=('trompetten','tenoren','baritons'),g=(.34,.44,.50)):
    # ronde 2: lengte E (zes tellen), serieuzer: laag, minder noten, eindigt op een dreigend F7-akkoord en landt laag. (plek, lengte, toon)
    TR,TE,BA=[],[],[]
    if soort=='1':                             # de zaag laag en met gaten: saxen vragen, trompetten antwoorden
        for k,top in enumerate((63,61,59,57)):
            for a,l,q in((0,1.6,0),(2,.8,-1),(3,.9,-3)):
                a+=8+4*k
                if k%2:TR.append((a,l,top+q));TE.append((a,l,top+q-3))
                else:TE.append((a,l,top+q));BA.append((a,l,top+q-12))
    if soort=='2':                             # truc van FireRed: trompetten houden een toon vast, de saxen zakken eronder
        for a,l,t in((8,2.6,58),(11,1.2,57),(13,2.4,56),(16,2.6,55),(19,1.2,54),(21,2.4,53)):TE.append((a,l,t));BA.append((a,l,t-12))
        TR+=[(a,l,t) for a,l in((10,.9),(15,.9),(18,.9),(22,.8),(23,.8)) for t in(61,65)]
    if soort=='3':                             # mineurakkoorden die per tel een hele toon zakken, om en om
        for k,w in enumerate((58,56,54,52)):
            for a,l in((0,1.3),(3,.8)) if k%2==0 else((2,.8),(3,.8)):
                a+=8+4*k
                if k%2:TR+=[(a,l,w+3),(a,l,w+7)];TE.append((a,l,w))
                else:TE+=[(a,l,w),(a,l,w+3)];BA.append((a,l,w-12))
    for a,l in((24,1.4),(27,.8),(28,3.7)):TR+=[(a,l,60),(a,l,63)];TE.append((a,l,57));BA.append((a,l,41))
    TR.append((32,1.5,58));TE.append((32,1.5,58));BA.append((32,1.5,46))
    v=lambda n:[[a,l,t,118 if l>1.2 else 104] for a,l,t in n]
    return [b(kl[0],v(TR),g[0],.35),b(kl[1],v(TE),g[1],-.2),b(kl[2],v(BA),g[2],-.4)]
vanaf=lambda partij,a:(partij[0],[x for x in partij[1] if a<=x[0]<112],*partij[2:])
bas=lambda s,g=.42:(s,B,g,0,False)
b=lambda s,n,g,pan:(s,n,g,pan,False)
vraag=[x for x in H if x[0]<37 or 66<x[0]<97];antw=[x for x in H if x not in vraag]
sectie=[b('trompet',H,.50,.2),b('trombone',H,.46,-.2)]
sax=[b('sax',H,.55,-.2),b('trompet',H,.42,.25)]
wissel=[b('sax',vraag,.80,-.3),b('trompet',antw,.50,.3),b('trombone',antw,.46,.15)]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as E
    for s in tuple(k+m for k in STUK if k[3:] not in('solotp','solohard') for m in '123')+('st_solotp','ho_solotp','solokracht') if STO else tuple(k+m for k in OPNAME for m in '12') if OPN else ('trompetten','tenoren','baritons','shekere','bari','gitaar','sax','vinger','plectrum','fretless','trompet','trombone'):klank(s,60)
    # stemcontrole per klank
    if 'piano' in os.environ.get('RONDE',''):klank('piano',60);print('piano opnames',[round(q[2],2) for q in C['piano']])
    if STO:
        for s in [k for k in STUK if k[3:] not in('solotp','solohard')]:
            uit=[]
            for p in range(41,52) if 'bari' in s else range(57,66):
                y=noot(s+'1',p,.3)[400:2900];f=np.fft.irfft(abs(np.fft.rfft(y*np.hanning(2500),65536))**2);T=SR/(440*2**((p-69)/12));k=np.arange(int(T*.9),int(T*1.12));uit.append(round(1200*np.log2(T/k[np.argmax(f[k])])))
            print(s,'opnames',sorted(round(q[2]) for q in C[s+'1']),'cent',uit)
    for s,p in(('vinger',34),('plectrum',34),('fretless',34),('trompet',61),('trombone',56),('sax',58),('bari',46),('trompetten',60),('tenoren',57),('baritons',46)) if not OPN and not STO else () if STO else (('trompet_echt1',60),('sax_echt1',57),('bari_echt1',46),('trompet_echt2',60),('sax_echt2',57)):
        y=noot(s,p,1.0)[4000:12000];f=np.fft.irfft(abs(np.fft.rfft(y*np.hanning(len(y)),32768))**2)
        q=440*2**((p-69)/12);T=SR/q;k=np.arange(int(T*.8),int(T*1.25));m=k[np.argmax(f[k])];print(s,'cent',round(1200*np.log2(T/m)))
    J=[([bas('vinger')]+P1,'percussie_1_drumstel'),([bas('vinger')]+P2,'percussie_2_congas'),([bas('vinger')]+P3,'percussie_3_alles'),
       ([bas('vinger')]+sectie+P3,'blazers_1_trompet_trombone'),([bas('vinger')]+sax+P3,'blazers_2_sax_trompet'),([bas('vinger')]+wissel+P3,'blazers_3_sax_vraagt_koper_antwoordt')]
    kort=[x for x in B if x[0]<72]
    J+=[([b(s,kort,.42,0)]+[(q[0],[x for x in q[1] if x[0]<72],*q[2:]) for q in P3],'bas_'+s,74) for s in('vinger','plectrum','fretless')]
    sax2=[b('sax',H,.72,-.25),b('trompet',antw,.38,.3)]          # sax vraagt, sax met trompet antwoordt; geen trombone
    J2=[([bas('vinger')]+R2[0],'r2_percussie_1_zonder_congas'),([bas('vinger')]+R2[1],'r2_percussie_2_diepe_trommels'),([bas('vinger')]+R2[2],'r2_percussie_3_shekere_voorop'),([bas('vinger')]+sax2+R2[1],'r2_samen_met_sax')]
    laagsax=[[a,d,p-12,v] for a,d,p,v in H]                      # baritonsax een octaaf onder de trompet, zelfde noten; tenorsax alleen bij de vraag
    G=[b('gitaar',GIT1,.34,-.55),b('gitaar',GIT2,.15,.55)];Q=KIT3+CON3+[TIK3]
    J3=[([bas('vinger')]+Q+[SHOP],'r3_percussie_1_shekere_op_de_tel'),([bas('vinger')]+Q+[SHTU],'r3_percussie_2_shekere_ertussen'),([bas('vinger')]+Q+[SHTU]+G,'r3_met_gitaren'),
        ([bas('vinger')]+Q+[SHTU]+G+[b('trompet',H,.40,.2),b('sax',vraag,.40,-.05),b('bari',laagsax,.60,-.25)],'r3_alles_samen')]
    M=[(1,funk(B)),(2,funk(B,.16,True)),(3,funk(B,.16,True,True))]   # .16 zestiende = 20 ms = 1 tik van de GBA-muziekspeler
    J4=[([b('vinger',n,.46,0)]+Q+[SHTU]+G,'r4_bas_%d_%s'%(i,x)) for (i,n),x in zip(M,('accenten','leunt_achterover','met_dode_noten'))]
    J5=[([b('vinger',funk(B,.16,True,lang=x),.46,0)]+Q+[SHTU]+G,'r5_bas_'+n) for n,x in(('1_drie_noten_langer',LANG1),('2_alles_klinkt_door',LANG2))]
    J6=[([b('vinger',n,.46,0)]+Q+[SHTU]+G,'r6_bas_'+x) for n,x in((gehumd(B),'1_precies_zoals_gehumd'),(funk(B,.16,True,lang={3:1.6,5:3.6}),'2_laatste_twee_langer'))]
    J7=[([b('vinger',vast(B,w),.46,0)]+Q+[SHTU]+G,'r7_bas_'+x) for w,x in((0,'1_strak'),(.16,'2_leunt_achterover'))]
    if 'zaag' in os.environ.get('RONDE',''):
        J6=[(zaag(z)+[vanaf(q,32) for q in CON3+[TIK3,SHTU]]+[vanaf(q,48) for q in G]+[vanaf(q,64) for q in KIT3]+[vanaf(b('vinger',funk(B,.16,True,lang={3:1.6,5:3.6}),.46,0),57)],'zaag_'+n,112)
            for z,n in zip('ABCDEF',('A_verdeeld','B_met_gaten','C_steeds_korter','D_gaten_dan_korter','E_kort_als_firered','F_kort_als_emerald'))]
        J6=[([(q[0],[[x[0]-w,*x[1:]] for x in q[1]],*q[2:]) for q in j[0]],j[1],112-w) for j,w in zip(J6,(0,0,0,0,8,12))]
    if 'zaag2' in os.environ.get('RONDE',''):
        J6=[(zaag_e(z)+[vanaf(q,32) for q in CON3+[TIK3,SHTU]]+[vanaf(q,48) for q in G]+[vanaf(q,64) for q in KIT3]+[vanaf(b('vinger',vast(B),.46,0),57)],'zaag2_'+n,112)
            for z,n in(('1','E1_laag_met_gaten'),('2','E2_saxen_zakken_onder_trompetten'),('3','E3_donkere_akkoorden'))]
        if OPN:                                    # ronde 3: E1 en E3 met echte opnames, een of twee spelers per partij
            J6=[(zaag_e(z,[k+str(m) for k in('trompet_echt','sax_echt','bari_echt')],(.34,.46,.50))+J6[0][0][3:],'zaag3_%s_%s'%(n,('een_speler','groep_feller')[m-1]),112) for z,n in(('1','E1'),('3','E3')) for m in(1,2)]
        if STO:                                    # ronde 4: E1 met korte stoten
            def st(rr,g,pn):
                u=[]
                for (i,(_,nt,_g,_p,_d)) in enumerate(zaag_e('1')):
                    k=('trompet','tenor','bari')[i]
                    for soort,sel in(('st_',[x for x in nt if x[1]<=2]),('ho_',[x for x in nt if x[1]>2])):
                        if sel:u.append(b(soort+k+rr,[[x[0]+(.09 if rr=='2' else 0),max(x[1],1.0),*x[2:]] for x in sel],g*(.55,.62,.66)[i],(.35,-.2,-.4)[i]*pn))
                return u
            rest=J6[0][0][3:]
            J6=[(st('1',1,1)+rest,'zaag4_E1_echte_stoten_drie_man',112),(st('1',.8,1)+st('2',.65,-1.3)+rest,'zaag4_E1_echte_stoten_zes_man',112)]
        if STO and 'band' in os.environ['RONDE']:  # ronde 5: zes echte muzikanten; ieder een noot tegelijk, eigen opname, eigen timing, stemming en plek
            def band(eigen,slot=((24,1.4),(27,.8),(28,3.7)),land=(32,1.5)):
                sp={k:[] for k in('trompet1','trompet3','alt1','tenor1','tenor3','bari1')}
                def z(k,a,l,t):sp[k].append((a,l,t))
                for k,top in enumerate((63,61,59,57)):
                    for a,l,q in((0,1.6,0),(2,.8,-1),(3,.9,-3)):
                        a+=8+4*k;t=top+q
                        if k%2:                    # antwoord: trompetten boven, saxen eronder
                            for w,d in(('trompet1',0),('trompet3',-3 if eigen else 0),('alt1',0 if eigen else -3),('tenor1',-3),('tenor3',-8 if eigen else -3)):z(w,a,l,t+d)
                        else:                      # vraag: alleen saxen
                            for w,d in(('alt1',0),('tenor1',-3 if eigen else 0),('tenor3',-8 if eigen else 0),('bari1',-12)):z(w,a,l,t+d)
                for a,l in slot:
                    for w,t in(('trompet1',63),('trompet3',60),('alt1',57),('tenor1',57),('tenor3',51 if eigen else 57),('bari1',41)):z(w,a,l,t)
                for w,t in() if land is None else (('trompet1',58),('trompet3',58),('alt1',58),('tenor1',58),('tenor3',46 if eigen else 58),('bari1',46)):z(w,*land,t)
                rg=random.Random(7);u=[]
                for (w,nt),(ms,ct,g,pn) in zip(sp.items(),((0,3,.40,.5),(11,-6,.34,.8),(5,5,.30,.05),(9,-4,.36,-.35),(17,7,.30,-.75),(-3,0,.52,-.15))):
                    for soort,sel in(('st_',[x for x in nt if x[1]<=2]),('ho_',[x for x in nt if x[1]>2])):
                        n=[[a+(ms+rg.gauss(0,6))/1000/Z,max(l,.95)*rg.uniform(.85,1.2),t+(ct+rg.gauss(0,4))/100,(118 if l>1.2 else 106)+rg.uniform(-8,5),-rg.uniform(.1,.6 if 'trompet' not in w else .25)] for a,l,t in sel]
                        if any(q in os.environ['RONDE'] for q in('climax','opbouw')):n=[[a,max(l,.95),t+ct/200,118 if l>1.2 else 106] for a,l,t in sel]      # precies gelijk (Jordi: 'klinkt niet goed om ze niet in sync te laten spelen')
                        if n:u.append(b(soort+w,n,g,pn))
                return u
            rest=[(q[0],q[1],q[2]*.7,*q[3:]) if q[0]=='vinger' else q for q in J6[0][0][3:]]     # bas 3 dB zachter (Jordi: 'iets te luid')
            if 'climax' in os.environ['RONDE']:        # bas 5a (gekozen door Jordi): om de maat stopt de lange C eerder
                for q in rest:
                    if q[0]=='vinger':
                        cs=[x for x in q[1] if x[1]==3];print('lange C op',[x[0] for x in cs])
                        for x in cs[1::2]:x[1]=2.0
            na=lambda pt,d:[(q[0],[[x[0]+d,*x[1:]] for x in q[1]],*q[2:]) for q in pt]
            oud=[(q[0],q[1],q[2]*1.0,*q[3:]) for q in st('1',.8,1)+st('2',.65,-1.3)]
            J6=[(band(0)+rest,'zaag5_E1_band_zelfde_noten',112),(band(1)+rest,'zaag5_E1_band_eigen_partijen',112),(oud+na(band(0),32)+na(band(1),64),'zaag5_alleen_blazers_oud_dan_1_dan_2',100)]
            if 'climax' in os.environ['RONDE']:
                w=lambda pt:{(round(x[0]),round(x[2])) for q in pt for x in q[1]}
                print('noten gelijk aan E1:',w(zaag_e('1'))==w([(q[0],[[a-0,l,t,v] for a,l,t,v,*_ in q[1]]) for q in band(0)]))
            if 'climax' in os.environ['RONDE']:J6=[       # E1 zoals het was; alleen het slot wordt langer aangehouden, de klap blijft kort
                (band(0,((24,1.4),(27,.8),(28,3.7)),(32,2.6))+rest,'zaag6h_E1_laatste_noot_net_iets_langer',112)]
            if 'opbouw' in os.environ['RONDE']:        # eerste deel van Jordi's opbouw, tot aan de pianosolo
                VERD=(('A_stil_na_zin_4_en_8',(0,1,2,3,5,6,7,8,10,11)),('B_stil_na_zin_8',(0,1,2,3,4,5,6,7,9,10)),('C_stil_na_zin_2_en_8',(0,1,3,4,5,6,7,8,10,11)));J6=[]       # vak van twee maten per zin; een leeg vak = twee maten zonder hoorns
                for vnaam,vak in VERD:
                    EIND=128+32*vak[-1]+16;plek=[112+32*(v-z) for z,v in enumerate(vak)]     # zin z landt op 16+32*z in het gehum
                    def door(q,vanaf_,tot=EIND):   # patroon van acht maten doorzetten
                        return (q[0],[[x[0]+128*k,*x[1:]] for k in range(5) for x in q[1] if x[0]<128 and vanaf_<=x[0]+128*k<tot],*q[2:])
                    bs=[[16*m+a,2.0 if a==5 and m%2 else VAST[a][1],{9:34,10:37,12:36,14:32,0:34,3:37,5:36}[a],VAST[a][0]] for m in range(3,EIND//16) for a in(0,3,5,9,10,12,14) if 57<=16*m+a<EIND]     # bas 5a
                    groove=[door(q,32) for q in CON3+[TIK3,SHTU]]+[door(q,48) for q in G]+[door(q,64) for q in KIT3]+[b('vinger',bs,.46*.7,0)]
                    zin=[x for x in HEEL if x[0]<310]       # tien zinnen van Jordi; oneven = vraag (saxen), even = antwoord (trompetten)
                    grens=(0,37,70,97,130,163,198,226,262,292,310);deel={k:[] for k in('trompet1','trompet3','alt1','tenor1','tenor3','bari1')}
                    for z in range(10):
                        for a,l,t,_ in [x for x in zin if grens[z]<=x[0]<grens[z+1]]:
                            for w,d in ((('alt1',0),('tenor1',0),('tenor3',0),('bari1',-12)) if z%2==0 else (('trompet1',0),('trompet3',0),('alt1',0),('tenor1',-12),('tenor3',-12))):
                                deel[w].append([a+plek[z],max(l,.95),t+d,118 if l>1.2 else 106])
                    hoorn=[]
                    for w,g,pn in(('trompet1',.40,.5),('trompet3',.34,.8),('alt1',.30,.05),('tenor1',.36,-.35),('tenor3',.30,-.75),('bari1',.52,-.15)):
                        for soort,sel in(('st_',[x for x in deel[w] if x[1]<=2]),('ho_',[x for x in deel[w] if x[1]>2])):hoorn.append(b(soort+w,sel,g*.72,pn))
                    onder=[q for q in rest if q[0][:3] in('st_','ho_')]      # LET OP: 'rest' bevat nog een tenor- en baritonsax uit ronde 4; ze horen bij de goedgekeurde intro, nooit verschuiven
                    J6+=[(band(0,((24,1.4),(27,.8),(28,3.7)),(32,2.6))+onder+groove+hoorn,'opbouw_1'+vnaam,EIND+4)]
            if 'heel' in os.environ['RONDE']:          # het hele nummer: deel 1 (B), pianosolo 1, hoorns terug, trompetsolo 1, climax, reset
                import fu_afrobeat_solos as FS
                deel1=J6[1][0];J6=[];PI,TR,CL,RE=464,736,864,992
                tegel=lambda q,a0,a1,g=1:(q[0],[[x[0]+128*k,*x[1:]] for k in range(9) for x in q[1] if x[0]<128 and a0<=x[0]+128*k<a1],q[2]*g,*q[3:])
                SAX=(('alt1',.30,.05,0),('tenor1',.36,-.35,0),('tenor3',.30,-.75,0),('bari1',.52,-.15,-12));KOPER=(('trompet1',.40,.5,0),('trompet3',.34,.8,0),('alt1',.30,.05,0),('tenor1',.36,-.35,-12),('tenor3',.30,-.75,-12))
                ALLEN_V=SAX+(('trompet1',.40,.5,12),('trompet3',.34,.8,12));ALLEN_A=KOPER+(('bari1',.52,-.15,-12),)
                def zinnen(z,land,wie,g):
                    gr=(0,37,70,97,130,163,198,226,262,292,310);nt=[x for x in HEEL if gr[z]<=x[0]<gr[z+1]];u=[]
                    for w,gg,pn,d in wie:
                        n_=[[a-16-32*z+land,max(l,.95),t+d,118 if l>1.2 else 106] for a,l,t,_ in nt]
                        for so,sel in(('st_',[x for x in n_ if x[1]<=2]),('ho_',[x for x in n_ if x[1]>2])):
                            if sel:u.append(b(so+w,sel,gg*.72*g,pn))
                    return u
                pt=[(q[0],[x for x in q[1] if x[0]<PI],*q[2:]) for q in deel1]
                pt+=[tegel(q,PI,RE) for q in CON3+[TIK3,SHTU]+KIT3]+[tegel(q,PI+128,RE) for q in G]
                pt.append(b('vinger',[[16*m+a,2.0 if a==5 and m%2 else VAST[a][1],{9:34,10:37,12:36,14:32,0:34,3:37,5:36}[a],VAST[a][0]] for m in range(PI//16,RE//16) for a in(0,3,5,9,10,12,14)],.46*.7,0))
                pt.append(b('piano',[[PI+a,l,t,v] for a,l,ts,v in FS.RITME for t in ts],.43,.1))
                for z in range(4):pt+=zinnen(z,608+32*z,KOPER if z%2 else SAX,1)                       # hoorns terug
                pt+=zinnen(0,TR+64,SAX,.62)+zinnen(2,TR+96,SAX,.75)                                     # saxen onder de trompetsolo
                lijn=sorted([(TR+a,l,t[0],v) for a,l,t,v in FS.ROEP if a<128]+[(CL,3.6,70,120)]+[(CL+a,l,t[0],v) for a,l,t,v in FS.CLIMAX_T]);uz=[]
                for i_,(a,l,t,v) in enumerate(lijn):
                    gat=(lijn[i_+1][0]-a) if i_+1<len(lijn) else l
                    uz.append([a,gat*.97 if gat-l<=1.15 else l*1.15,t,v,-.7 if l>1.5 and i_ and lijn[i_-1][0]+lijn[i_-1][1]<a-.5 else 0])
                pt.append(b('solokracht',uz,.80,.08))
                for z in(4,5,6,7):pt+=zinnen(z,CL+32*(z-4),ALLEN_A if z%2 else ALLEN_V,1.12)            # climax: alle blazers
                pt.append(b('piano',[[CL+a,l,t,v] for a,l,ts,v in FS.CLIMAX_P for t in ts],.40,.1))
                pt+=[tegel(SHOP,CL,RE),tegel(L('fu_dembow_hat_open','.... ..6. .... ..6. .... ..6. .... ..6.',.45,.25),CL,RE)]
                blaas=[q for q in deel1 if q[0][:3] in('st_','ho_')];slag=[q for q in deel1 if q[0][:3] not in('st_','ho_')]
                pt+=[(q[0],[[x[0]+RE-32,*x[1:]] for x in q[1] if 24<=x[0]<33],q[2]*1.12,*q[3:]) for q in blaas]                 # slotakkoord en klap van de intro
                pt+=[(q[0],[[x[0]+RE-32,*x[1:]] for x in q[1] if 32<=x[0]<112],*q[2:]) for q in slag]                           # de reset: alles vanaf de percussie opnieuw
                J6=[([q for q in pt if q[1]],'opbouw_heel_nummer',RE+84)]
            if 'trompet' in os.environ['RONDE']:       # hoorns terug (zin 4), dan de trompetsolo; vanaf maat 5 spelen de saxen zin 1 en 3 van Jordi zacht mee
                import fu_afrobeat_solos as FS
                op=48;J6=[];tot=op+160
                tegel=lambda q,a0,a1:(q[0],[[x[0]+128*k,*x[1:]] for k in range(8) for x in q[1] if x[0]<128 and a0<=x[0]+128*k<a1],*q[2:])
                basis=[tegel(q,0,tot) for q in CON3+[TIK3,SHTU]+KIT3+G]+[b('vinger',[[16*m+a,2.0 if a==5 and m%2 else VAST[a][1],{9:34,10:37,12:36,14:32,0:34,3:37,5:36}[a],VAST[a][0]] for m in range(tot//16) for a in(0,3,5,9,10,12,14)],.46*.7,0)]
                SAX=(('alt1',.30,.05,0),('tenor1',.36,-.35,0),('tenor3',.30,-.75,0),('bari1',.52,-.15,-12));KOPER=(('trompet1',.40,.5,0),('trompet3',.34,.8,0),('alt1',.30,.05,0),('tenor1',.36,-.35,-12),('tenor3',.30,-.75,-12))
                def zinnen(z,land,wie,g):              # zin z van Jordi, landt op plek land
                    gr=(0,37,70,97,130,163,198,226,262,292,310);nt=[x for x in HEEL if gr[z]<=x[0]<gr[z+1]];u=[]
                    for w,gg,pn,d in wie:
                        n_=[[a-16-32*z+land,max(l,.95),t+d,118 if l>1.2 else 106] for a,l,t,_ in nt]
                        for so,sel in(('st_',[x for x in n_ if x[1]<=2]),('ho_',[x for x in n_ if x[1]>2])):
                            if sel:u.append(b(so+w,sel,gg*.72*g,pn))
                    return u
                for nm,(sl,stoot) in FS.TROMPET.items():
                    pt=list(basis)+zinnen(3,op-32,KOPER,1)+zinnen(0,op+64,SAX,.62)+zinnen(2,op+96,SAX,.75)
                    lijn=sorted((op+a,l,t[0],v) for a,l,t,v in sl);uitgezongen=[]
                    for i_,(a,l,t,v) in enumerate(lijn):            # noten lopen bijna door tot de volgende, tenzij er een echte rust staat
                        gat=(lijn[i_+1][0]-a) if i_+1<len(lijn) else l
                        uitgezongen.append([a,gat*.97 if gat-l<=1.15 else l*1.15,t,v,-.7 if l>1.5 and i_ and lijn[i_-1][0]+lijn[i_-1][1]<a-.5 else 0])
                    pt.append(b('solokracht',uitgezongen,.80,.08))
                    if stoot:pt+=[b('st_'+w,[[op+a,.95,t,108] for a in stoot],g*.6,pn) for w,g,pn,t in(('trompet1',.34,.5,65),('alt1',.30,.05,61),('tenor1',.36,-.35,56),('bari1',.50,-.15,46))]
                    J6.append(([(q[0],[[x[0]+8,*x[1:]] for x in q[1] if x[0]>=0],*q[2:]) for q in pt if q[1]],nm.replace('trompet_','trompet3_'),tot+8))
            if 'piano' in os.environ['RONDE']:         # pianosolo na deel 1 (versie B); gitaren maken plaats, de groove blijft
                import fu_afrobeat_solos as FS
                van,op=432,464;deel1=J6[1][0];J6=[]
                blijft=[q for q in CON3+[TIK3,SHTU]+KIT3];git=G
                for nm,sl in FS.SOLO.items():
                    pt=[(q[0],[x for x in q[1] if x[0]>=van],*q[2:]) for q in deel1]
                    tegel=lambda q,a0,a1:(q[0],[[x[0]+128*k,*x[1:]] for k in range(8) for x in q[1] if x[0]<128 and a0<=x[0]+128*k<a1],*q[2:])
                    pt+=[tegel(q,op,op+160) for q in blijft]+[tegel(q,op+128,op+160) for q in git]
                    pt.append(b('vinger',[[16*m+a,2.0 if a==5 and m%2 else VAST[a][1],{9:34,10:37,12:36,14:32,0:34,3:37,5:36}[a],VAST[a][0]] for m in range(op//16,op//16+10) for a in(0,3,5,9,10,12,14)],.46*.7,0))
                    pt.append(b('piano',[[op+a,l,t,v] for a,l,ts,v in sl for t in ts],.43,.1))
                    J6.append(([(q[0],[[x[0]-van+8,*x[1:]] for x in q[1]],*q[2:]) for q in pt if q[1]],nm,op+160-van+8))
        J6=[([(q[0],[[x[0]-8,*x[1:]] for x in q[1]],*q[2:]) for q in j[0]],j[1],j[2]-4 if j[1][:5] in('opbou','piano','tromp') else 104) for j in J6]
    if 'adem' in os.environ.get('RONDE',''):       # bas 'loopt telkens heel snel' (Jordi): om het rondje zonder aanloop, of trager
        adem=lambda weg:[x for x in vast(B) if not(int(x[0])%16 in weg and int(x[0])//16%2==1)]   # om de maat vallen deze plekken weg
        kortC=[[a,2.0 if int(a)%32==21 else l,p,v] for a,l,p,v in vast(B)]       # alle noten blijven, de C stopt eerder: ook 0,25 s stil
        per4=[x for x in vast(B) if int(x[0])%64!=57]                             # eerste noot van de aanloop weg, eens per vier maten
        elke=[x for x in vast(B) if int(x[0])%16!=9]                              # idem, elke maat hetzelfde
        J6=[([b('vinger',n,.32,0)]+Q+[SHTU]+G,x) for n,x in ((kortC,'bas_5a_alle_noten_C_korter'),(per4,'bas_5b_adem_eens_per_vier_maten'),(elke,'bas_5c_adem_elke_maat'))]
        if 'adem5' not in os.environ['RONDE']:J6=[([b('vinger',n,.46,0)]+Q+[SHTU]+G,x) for n,x in (((vast(B),'bas_trager_%s'%os.environ['BPM']),) if 'BPM' in os.environ else ((adem((9,10,12,14)),'bas_ademt'),(adem((9,10,12)),'bas_adem_1_een_noot_terug'),(adem((9,10)),'bas_adem_2_twee_noten_terug'),
            (adem((9,)),'bas_adem_3_kwart_seconde'),([[a,6.9 if int(a)%32==21 else l,p,v] for a,l,p,v in adem((9,10))],'bas_adem_4_C_houdt_aan')))]
    if 'r1' not in os.environ.get('RONDE','r7'):J=J2 if 'r2' in os.environ.get('RONDE','') else J3 if 'r3' in os.environ.get('RONDE','') else J4 if 'r4' in os.environ.get('RONDE','') else J5 if 'r5' in os.environ.get('RONDE','') else J6 if any(q in os.environ.get('RONDE','') for q in('r6','zaag','adem')) else J7
    with E(4) as e:list(e.map(mix,*zip(*[(j+(132,))[:3] for j in J])))
