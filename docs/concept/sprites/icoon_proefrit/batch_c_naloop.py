"""Batch C naloop na route2.py: (0) optioneel "kop": deel apart schrappen en als geheel plaatsen; (1) omlijning dicht ook voor donkere tinten aan de buitenrand ("rand_donker": [icoonindexen]),
(2) gelogde pixelfixes na die stap ("fix_na": [[x,y,idx,reden]]), (3) frame 2 opnieuw uit frame 1 zoals route2 ("frame2"),
(4) _8x opnieuw. Gebruik: python3 naloop.py config.json naam  (leest/overschrijft <uit>/<naam>.png)"""
import sys,json,numpy as np; from PIL import Image
ROOT='/home/user/Pokemon-Fully-Ungrounded/'
cfg=json.load(open(sys.argv[1])); n=sys.argv[2]; U=ROOT+cfg['uit']+'/'
im=Image.open(U+n+'.png'); pal=im.getpalette(); f1=np.array(im)[:32].copy(); LOG=[]
KOP=cfg.get('kop')
if KOP:  # onderdelen-methode: een deel (kop) apart schrappen met een eigen factor (kop x1,25) en als geheel op zijn plek leggen
    fr0=Image.open(ROOT+cfg['front']); A0=np.array(fr0)[:64]; FP=np.array(fr0.getpalette()[:48]).reshape(16,3)
    IP=np.array(pal[:48]).reshape(16,3); NEAR={0:0}|{k:int(((IP[1:]-FP[k])**2).sum(1).argmin()+1) for k in range(1,16)}
    NEAR.update({int(k):v for k,v in cfg.get('near',{}).items()})
    y0,y1,x0,x1=KOP['box']; fk=KOP['factor']; ph=KOP.get('fase',[0.5,0.5])
    def kies(n,p,f): return [i for i in (int((k+p)/f) for k in range(int(round(n*f)))) if i<n]
    sub=A0[y0:y1,x0:x1]; R=kies(sub.shape[0],ph[0],fk); K=kies(sub.shape[1],ph[1],fk)
    kop=np.vectorize(NEAR.get)(sub[np.ix_(R,K)]).astype(np.uint8)
    ys,xs=np.nonzero(A0); iy,ix=np.nonzero(f1); fl=cfg.get('factor_lijf')
    sy=(iy.max()-iy.min())/(ys.max()-ys.min()); sx=sy
    cy=iy.min()+((y0+y1)/2-ys.min())*sy; cx=ix.min()+((x0+x1)/2-xs.min())*sx
    oy=int(round(cy-kop.shape[0]/2))+KOP.get('dy',0); ox=int(round(cx-kop.shape[1]/2))+KOP.get('dx',0)
    for y in range(kop.shape[0]):
        for x in range(kop.shape[1]):
            if kop[y,x] and 0<=oy+y<32 and 0<=ox+x<32: f1[oy+y,ox+x]=kop[y,x]
    LOG.append((ox,oy,'kop als geheel %.2f'%fk))
    for fy,fx,h,w in KOP.get('ogen',[]):  # oog 1-op-1 binnen de kop
        Y=oy+int(np.searchsorted(R,fy-y0)); X=ox+int(np.searchsorted(K,fx-x0))
        for dy in range(h):
            for dx in range(w):
                v=int(A0[fy+dy,fx+dx])
                if v: f1[Y+dy,X+dx]=NEAR[v]; LOG.append((X+dx,Y+dy,'oog 1-op-1'))
RD=cfg.get('rand_donker',[])
if RD:
    m=f1>0; p=np.pad(m,1); edge=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    for y,x in zip(*np.nonzero(edge)):
        if f1[y,x] in RD: f1[y,x]=15; LOG.append((x,y,'omlijning dicht (donker)'))
for x,y,v,r in cfg.get('fix_na',[]): f1[y,x]=v; LOG.append((x,y,'pixelfix: '+r))
yy,_=np.nonzero(f1); top,bot=yy.min(),yy.max(); f2=np.zeros_like(f1)
if cfg.get('frame2','omlaag')=='zweef': f2[top+1:bot+1]=f1[top:bot]
else: f2[top+1:bot]=f1[top:bot-1]; f2[bot]=f1[bot]
for x,y,v,r in cfg.get('fix_f2',[]): f2[y,x]=v; LOG.append((x,y+32,'frame2: '+r))
out=np.zeros((64,32),np.uint8); out[:32]=f1; out[32:]=f2
o=Image.fromarray(out,'P'); o.putpalette(pal); o.save(U+n+'.png',transparency=0)
fr=Image.open(ROOT+cfg['front']); A=np.array(fr)[:64]
G=(110,190,160,255); ic=o.convert('RGBA'); ic.putdata([(0,0,0,0) if i==0 else q for i,q in zip(out.flatten(),ic.getdata())])
frr=Image.fromarray(A,'P'); frr.putpalette(fr.getpalette()); frr=frr.convert('RGBA')
frr.putdata([(0,0,0,0) if i==0 else q for i,q in zip(A.flatten(),frr.getdata())])
vel=Image.new('RGBA',(256+20+2*270,272),G); vel.alpha_composite(frr.resize((256,256),0),(0,8))
for i in range(2): vel.alpha_composite(ic.crop((0,32*i,32,32*i+32)).resize((256,256),0),(276+i*270,8))
vel.save(U+n+'_8x.png'); print('naloop',len(LOG),'ingrepen')
for y in range(32):
    s=''.join('.' if v==0 else '%x'%v for v in f1[y])
    if s.strip('.'): print('%2d '%y+s)
