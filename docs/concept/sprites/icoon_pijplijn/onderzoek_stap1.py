"""Stap 1 van ONDERZOEK_ICOON_UIT_MODEL.md: front tegen goedgekeurd icoon meten. python3 onderzoek_stap1.py (vanuit de repo-root)."""
import sys,os,numpy as np
from PIL import Image
R='/home/user/Pokemon-Fully-Ungrounded/'; S=R+'docs/concept/sprites/'
sys.path.insert(0,S+'rug_icoon_studie'); import hoekig_meet as hk
# soort, front, icoon-map, bron (model), route
A=[('Zapacha','zapacha/af/zapacha.png','viscacha','—','hand'),
('Cuyby','cuyby/af/cuyby.png','cuyby','cuyby/icoon/r3/natief.png','3: Gemini-driekwart, schrap 0,55'),
('Princadee','princadee/af/princadee.png','awki','princadee/icoon/h_ijk/natief.png','H: kijkhoekmodel, k 2,07 + 13 fixes'),
('Cholucha','llamauler_lijn/fase3/af/cholucha.png','llamauler_lijn/fase3','llamauler_lijn/fase3/icoon/a2/natief.png','G+: Gemini-icoonmodel, k 2,36'),
('Hexpress','hexpress/af/hexpress.png','spooktrein_fase3','hexpress/icoon/a2/natief.png','G+: Gemini-icoonmodel'),
('Shuppetto','shuppetto/af/shuppetto.png','banette_evo','—','hand (tekstraster, vóór het verbod)'),
('Pincurchin','pincurchin_regional/af/pincurchin_regional.png','pincurchin_regional','front','2: front 2x + schrap 0,9, gezicht uit orig.'),
('Gumfish','gumfish/af/gumfish.png','blobfish','front','2: front x0,54'),
('Staryu r.','staryu_regional/staryu/af/staryu_regional.png','staryu_regional/staryu','orig','1'),
('Starmie r.','staryu_regional/starmie/af/starmie_regional.png','staryu_regional/starmie','orig','1'),
('Oddish r.','oddish_regional/af/oddish_regional.png','oddish_regional','orig','1'),
('Grimer r.','grimer_regional/af/grimer_regional.png','grimer_hoenn','orig','1'),
('Muk r.','muk_regional/af/muk_regional.png','muk_hoenn','orig','1'),
('Abra r.','abra_regional/af/abra_regional.png','abra_regional','orig','1'),
('Mr. Mime r.','mr_mime_regional/bokser/af/mr_mime_regional.png','mr_mime_regional/bokser','orig','1'),
('Silicobra r.','silicobra_regional/af/silicobra_regional.png','silicobra_uyuni','orig','1'),
('Poliwag r.','poliwag_regional/af/poliwag_regional.png','poliwag_regional','orig','1')]
def fmask(p):
    im=Image.open(S+p).convert('RGBA'); a=np.array(im)
    if a.shape[0]>64 and a.shape[0]==2*a.shape[1]: a=a[:a.shape[1]]
    if (a[...,3]>0).all(): m=(np.abs(a[...,:3].astype(int)-a[0,0,:3]).sum(2)>0)
    else: m=a[...,3]>0
    return a,m
def crop(m):
    y,x=np.nonzero(m); return m[y.min():y.max()+1,x.min():x.max()+1]
def run(a):
    o=np.zeros_like(a,int)
    for i,row in enumerate(a):
        j=0
        while j<len(row):
            if row[j]:
                k=j
                while k<len(row) and row[k]: k+=1
                o[i,j:k]=k-j; j=k
            else: j+=1
    return o
def iou(fm,im_):
    h,w=im_.shape; s=np.array(Image.fromarray(fm.astype(np.uint8)*255).resize((w,h),Image.BOX))>110
    return max(((s&im_).sum()/(s|im_).sum()),((s[:,::-1]&im_).sum()/(s[:,::-1]|im_).sum()))
rows=[]
for n,f,d,b,r in A:
    ic=Image.open(S+d+'/icoon/af/icon.png'); ia=np.array(ic)[:32]; P=np.array(ic.getpalette()[:48]).reshape(16,3); lum=P.mean(1)
    im_=crop(ia>0); _,fm=fmask(f); fm=crop(fm)
    fh,fw=fm.shape; ih,iw=im_.shape; Sx=ih/fh
    vf=fm.mean(); vi=im_.mean()
    opp=im_.sum()/(fm.sum()*Sx*Sx); br=(iw/fw)/Sx
    m=ia>0; pad=np.pad(m,1); edge=m&~(pad[:-2,1:-1]&pad[2:,1:-1]&pad[1:-1,:-2]&pad[1:-1,2:])
    bl=((lum[ia]<110)&m&~edge).sum()/m.sum(); nc=len(np.unique(ia[m]))
    rr,tt=hk.maat(ia); smal=(m&((run(m)<=2)|(run(m.T).T<=2))).sum()/m.sum()
    bh='';
    if b not in ('—','front','orig'):
        _,bm=fmask(b); bm=crop(bm); bh=f'{bm.shape[0]}x{bm.shape[1]} vul {bm.mean():.2f} k {bm.shape[0]/ih:.2f}'
    rows.append((n,r,fh,ih,Sx,vf,vi,opp,br,iou(fm,im_),nc,bl,rr,tt,smal,bh))
print('soort|route|front h|icoon h|S|vul front|vul icoon|opp x|breed x|IoU|kleuren|binnenl|recht|trapjes|smal|bron')
for x in rows: print('|'.join(str(v) if isinstance(v,str) else (f'{v}' if isinstance(v,(int,np.integer)) else f'{v:.2f}') for v in x))
