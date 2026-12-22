"""Logo's La Banda, ronde 1: het hoofd van Coathief (uit het Gemini-model r1_slank.png), op GBA-maat (128x128)."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); SRC=H+'/../../../sprites/coathief/icoon/gemini/r1_slank.png'
INK,DARK,MID,LIGHT,CREAM,RED=range(1,7)
def kop():
    im=Image.open(SRC).convert('RGB').crop((80,440,500,840)).resize((1050,1000),Image.BICUBIC).filter(ImageFilter.MedianFilter(5))
    a=np.asarray(im).astype(int); l=a.mean(2); c=np.where(l<46,INK,np.where(l<74,DARK,np.where(l<114,MID,LIGHT)))
    c[(a[...,0]-a[...,2])>22]=INK
    poly=[(75,790),(85,750),(130,710),(200,640),(262,570),(280,525),(280,385),(325,312),(362,255),(362,145),(440,60),(510,60),(552,102),(620,97),(718,102),(755,135),(820,90),(895,88),(940,130),(960,185),(955,260),(918,300),(918,460),(880,525),(830,595),(750,682),(680,737),(590,752),(430,820),(255,898),(135,898),(82,845)]
    m=Image.new('L',(1050,1000));ImageDraw.Draw(m).polygon(poly,fill=255)
    e=np.asarray(m.filter(ImageFilter.MinFilter(23)))<128
    c=np.where(e&(l<200),INK,c); c[e]=INK           # gesloten omtrek
    yy,xx=np.mgrid[:1000,:1050]
    c[(yy>408)&(yy<632)&(xx>520)&(xx<690)]=MID; c[(yy>450)&(yy<510)&(xx>470)&(xx<530)]=MID; c[(yy>490)&(yy<590)&(xx>708)&(xx<770)]=MID
    im=Image.fromarray(c.astype('uint8')); d=ImageDraw.Draw(im); P=d.polygon
    P([(470,512),(505,440),(560,412),(668,436),(662,468),(560,456),(520,472),(492,520)],CREAM)
    P([(500,528),(530,470),(570,462),(690,484),(700,520),(640,590),(560,592),(518,562)],INK)
    P([(560,490),(648,496),(650,530),(616,572),(566,570),(548,530)],RED); P([(596,492),(620,494),(616,570),(592,570)],INK); P([(566,500),(592,500),(590,526),(564,526)],CREAM)
    P([(556,604),(642,602),(626,630),(572,632)],CREAM); P([(722,498),(764,488),(764,584),(730,590)],CREAM)
    a=np.asarray(im).copy(); a[np.asarray(m)<128]=0
    return a[50:910,65:970]
K=kop(); S=4
def zet(cv,cx,cy,w,kl,flip=False,rand=None,draai=0):
    """kop met breedte w (native) op canvas cv (S x groter); kl: klasse -> kleur"""
    W=int(w*S); k=Image.fromarray(K); k=k.resize((W,W*K.shape[0]//K.shape[1]),0)
    if draai: k=k.rotate(draai,0,True)
    if flip: k=k.transpose(0)
    a=np.asarray(k); rgba=np.zeros(a.shape+(4,),'uint8')
    for i,v in kl.items():
        if v: rgba[a==i]=tuple(int(v[j:j+2],16) for j in(1,3,5))+(255,)
    p=(int(cx*S-a.shape[1]/2),int(cy*S-a.shape[0]/2))
    if rand:
        m=Image.new('L',cv.size); m.paste(Image.fromarray(((a>0)*255).astype('uint8')),p)
        m=m.filter(ImageFilter.MaxFilter(int(rand[1]*S)*2+1)); cv.paste(Image.new('RGBA',cv.size,rand[0]),(0,0),m)
    q=Image.fromarray(rgba); cv.paste(q,p,q)
# eigen blokletters (sjabloon), vak 10 x 14
G={'L':[[(0,0),(4,0),(4,14),(0,14)],[(5,10),(10,10),(9,14),(5,14)]],
'A':[[(3,0),(4.5,0),(4.5,14),(0,14),(0,4)],[(5.5,0),(7,0),(10,4),(10,14),(6,14),(6,11),(5.5,11)]],
'B':[[(0,0),(4,0),(4,14),(0,14)],[(5,0),(8.5,0),(10,2),(10,5),(8.5,6.6),(5,6.6)],[(5,7.6),(8.5,7.6),(10,9),(10,12),(8.5,14),(5,14)]],
'N':[[(0,0),(4,0),(4,14),(0,14)],[(4.6,0),(6,4),(6,0),(10,0),(10,14),(7,14),(4.6,7)]],
'D':[[(0,0),(4,0),(4,14),(0,14)],[(5,0),(7.5,0),(10,3),(10,11),(7.5,14),(5,14)]]}
GAT={'A':[(4,4),(6,4),(6,7),(4,7)],'B':None,'D':None}
def tekst(cv,s,x,y,h,kl,hoek=0,rand=None,sp=1.6,br=1):
    u=h/14*S; L=Image.new('L',cv.size); d=ImageDraw.Draw(L); X=x*S
    for ch in s:
        if ch==' ': X+=5*u;continue
        for p in G[ch]: d.polygon([(X+a*u*br+hoek*(14-b)*u,y*S+b*u) for a,b in p],fill=255)
        for g in ({'A':[[(3.4,4),(6.6,4),(6.6,6.6),(3.4,6.6)],[(3.4,10.5),(6.6,10.5),(6.6,14.3),(3.4,14.3)]],'B':[[(4.5,2.6),(7,2.6),(7,4.4),(4.5,4.4)],[(4.5,9.8),(7,9.8),(7,11.6),(4.5,11.6)]],'D':[[(4.5,3.6),(6.8,3.6),(6.8,10.4),(4.5,10.4)]]}.get(ch,[])):
            d.polygon([(X+a*u*br+hoek*(14-b)*u,y*S+b*u) for a,b in g],fill=0)
        X+=(10*br+sp)*u
    if rand: cv.paste(Image.new('RGBA',cv.size,rand[0]),(0,0),L.filter(ImageFilter.MaxFilter(int(rand[1]*S)*2+1)))
    cv.paste(Image.new('RGBA',cv.size,kl),(0,0),L); return X/S-sp*u/S
def breed(s,h,br=1,sp=1.6):
    u=h/14; return sum(5*u if c==' ' else (10*br+sp)*u for c in s)-sp*u
def nieuw(bg=None): return Image.new('RGBA',(128*S,128*S),bg or (0,0,0,0))
def klaar(cv,n,kleuren):
    """verklein naar 128x128: per pixel de kleur die het grootste deel beslaat; doorzichtig = 0"""
    a=np.asarray(cv).astype(int); pal=np.array([[int(k[j:j+2],16) for j in(1,3,5)] for k in kleuren])
    idx=((a[...,None,:3]-pal)**2).sum(-1).argmin(-1)+1; idx[a[...,3]<128]=0
    cnt=np.stack([(idx==i).reshape(128,S,128,S).sum((1,3)) for i in range(len(kleuren)+1)],-1); o=cnt.argmax(-1).astype('uint8')
    im=Image.fromarray(o,'P'); im.putpalette([152,208,160]+[int(v) for v in pal.flatten()]+[0]*(765-3*len(pal))); im.info['transparency']=0
    im.save(f'{H}/{n}.png',transparency=0); return im.convert('RGBA')
Z,N1,N2,N3,CR,OR,RO,BR='#100f12','#2a2b33','#4a4c56','#777a86','#f0e2c0','#d0782c','#d8301c','#7c3a1c'
VOL={INK:Z,DARK:N1,MID:N2,LIGHT:N3,CREAM:CR,RED:RO}
uit={}
# A sjabloon: 1 kleur verf, spuitnevel en druipers
cv=nieuw(); st={DARK:None,INK:None,MID:OR,LIGHT:OR,CREAM:CR,RED:CR}
zet(cv,64,50,100,{**st,INK:None}); d=ImageDraw.Draw(cv)
for x,y,l in((38,74,17),(57,64,24),(83,52,31)): d.rectangle([x*S,y*S,(x+2)*S-1,(y+l)*S],OR); d.ellipse([(x-.6)*S,(y+l-2)*S,(x+2.6)*S,(y+l+2)*S],OR)
tekst(cv,'LA BANDA',(128-breed('LA BANDA',17))/2,106,17,CR)
im=klaar(cv,'A_sjabloon',[OR,CR]); rng=np.random.default_rng(4); a=np.asarray(im).copy()
m=np.asarray(im.split()[3].filter(ImageFilter.GaussianBlur(3)))/255.; sp=(rng.random(m.shape)<m*.22)&(a[...,3]==0)&(np.arange(128)[:,None]<100); a[sp]=(208,120,44,255); im=Image.fromarray(a); q=Image.open(f'{H}/A_sjabloon.png'); qa=np.asarray(q).copy(); qa[sp]=1; q2=Image.fromarray(qa,'P'); q2.putpalette(q.getpalette()); q2.save(f'{H}/A_sjabloon.png',transparency=0); uit['A  Sjabloon']=im
# B ring van de staart
cv=nieuw(); d=ImageDraw.Draw(cv); q=lambda r:[(64-r)*S,(64-r)*S,(64+r)*S,(64+r)*S]
d.ellipse(q(63),Z)
for i in range(16): d.pieslice(q(60),i*22.5-5,i*22.5+(6.5),CR if i%2 else CR); d.pieslice(q(60),i*22.5+6.5,i*22.5+17.5,N1)
d.ellipse(q(50),Z); d.ellipse(q(47),OR); d.pieslice(q(47),20,200,BR); zet(cv,61,64,92,VOL,rand=(Z,1.5))
uit['B  Staartring']=klaar(cv,'B_staartring',[Z,N1,N2,N3,CR,OR,RO,BR])
# C de groep: drie koppen
cv=nieuw(); D1={INK:Z,DARK:Z,MID:BR,LIGHT:BR,CREAM:OR,RED:OR}; D2={INK:Z,DARK:N1,MID:BR,LIGHT:OR,CREAM:CR,RED:CR}
zet(cv,80,31,68,D1,rand=(Z,1)); zet(cv,72,48,78,D2,rand=(Z,1)); zet(cv,58,69,92,VOL,rand=(CR,1.6))
w=breed('LA BANDA',18); tekst(cv,'LA BANDA',(128-w)/2,109,16,OR,rand=(Z,1.6))
uit['C  De groep']=klaar(cv,'C_groep',[Z,N1,N2,N3,CR,OR,RO,BR])
# D woordmerk met kop
cv=nieuw(); w=breed('BANDA',36,br=.9)
tekst(cv,'LA',84,43,22,CR,rand=(Z,2.4),hoek=.15)
tekst(cv,'BANDA',(122-w)/2-1,86,36,OR,rand=(Z,3),br=.9,hoek=.15); zet(cv,45,46,84,VOL,rand=(CR,1.6))
uit['D  Woordmerk']=klaar(cv,'D_woordmerk',[Z,N1,N2,N3,CR,OR,RO])
# E nacht: alleen oog, vlekken en randlicht in een ruit
cv=nieuw(); d=ImageDraw.Draw(cv); r=lambda k,c:d.polygon([(64*S,(64-k)*S),((64+k)*S,64*S),(64*S,(64+k)*S),((64-k)*S,64*S)],c)
r(63.5,Z); r(60,RO); r(56,Z); r(54,'#4c1016'); zet(cv,61,63,80,{INK:Z,DARK:Z,MID:Z,LIGHT:N1,CREAM:CR,RED:RO},rand=(RO,1.3))
uit['E  Nacht']=klaar(cv,'E_nacht',[Z,N1,CR,RO,'#4c1016'])
# F bandana over de snuit
cv=nieuw(); B=Image.fromarray(K); K0=K; zet(cv,64,56,112,VOL,rand=(CR,1.6))
sx=112*S/K.shape[1]; ox=64*S-112*S/2; oy=56*S-112*S*K.shape[0]/K.shape[1]/2; T=lambda p:[(ox+(x-65)*sx,oy+(y-50)*sx) for x,y in p]
d=ImageDraw.Draw(cv); doek=[(58,770),(88,742),(200,632),(262,568),(330,560),(470,640),(640,660),(800,560),(905,470),(926,505),(850,610),(700,745),(560,800),(470,985),(330,900),(120,912),(66,850)]
d.polygon(T([(870,500),(985,560),(1010,640),(930,610),(960,700),(860,600)]),RO); d.line(T([(870,500),(985,560),(1010,640),(930,610),(960,700),(860,600),(870,500)]),Z,S+2)
d.polygon(T(doek),RO); d.line(T(doek+doek[:1]),Z,2*S,joint='curve')
d.polygon(T([(120,905),(330,893),(470,975),(555,795),(690,740),(840,610),(700,700),(520,760),(330,840),(80,830)]),'#8c1a18')
for x,y in((200,700),(285,640),(270,770),(380,690),(370,800),(500,710),(620,710),(740,650),(470,860)): d.polygon(T([(x,y-17),(x+17,y),(x,y+17),(x-17,y)]),CR)
tekst(cv,'LA BANDA',(128-breed('LA BANDA',15))/2,111,15,CR,rand=(Z,1.4))
uit['F  Bandana']=klaar(cv,'F_bandana',[Z,N1,N2,N3,CR,RO,'#8c1a18'])
# vel
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',30); W=Image.new('RGB',(3*440+40,2*490+40+350),'#9aa39a'); d=ImageDraw.Draw(W)
for i,(n,im) in enumerate(uit.items()):
    x,y=40+i%3*440,30+i//3*490; d.rectangle([x,y,x+400,y+400+45],fill='#3b4a5c' if n[0]=='A' else '#c9c4b4'); b=im.resize((384,384),0); W.paste(b,(x+8,y+8),b); d.text((x+8,y+402),n,'white' if n[0]=='A' else 'black',font=f)
for i,im in enumerate(uit.values()):
    s=Image.new('RGBA',(240,160),'#20242e'); s.paste(im,(56,16),im); W.paste(s.convert('RGB').resize((210,140),0) if 0 else s.convert('RGB'),(40+i%6*0+(i%5)*262,1010+ (i//5)*0)) if i<5 else None
W=W.crop((0,0,W.width,1010)); W.save(H+'/vel.png')
