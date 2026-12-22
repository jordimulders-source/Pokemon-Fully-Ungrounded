"""Huacasa overworld recht van voren: elk muurvlak van het goedgekeurde model perspectivisch rechtgetrokken en gestapeld,
daarna dezelfde verkleining als huacasa_ow.py. Bovenvlakken (kijkhoek van Emerald) zijn stroken uit het model."""
import huacasa_ow as H
from huacasa_ow import *
from PIL import ImageFilter, ImageEnhance
UIT2=D+'overworld/r4/'; LIJN=(28,26,22)
M=Image.open(D+'referenties/model.webp').convert('RGB')
def coef(dst,src):
    A=[];b=[]
    for (x,y),(u,v) in zip(dst,src): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
K=Image.new('RGB',(1024,1024),(255,255,255)); T=ImageDraw.Draw(K)
def vlak(src,dst,licht=1.,rand=True,vorm=None):
    """src/dst: vier hoeken lb, rb, ro, lo; vorm: eigen omtrek in dst"""
    w=M.transform((1024,1024),Image.PERSPECTIVE,coef(dst,src),Image.BICUBIC)
    if licht!=1: w=ImageEnhance.Brightness(w).enhance(licht)
    m=Image.new('L',(1024,1024),0); p=vorm or dst; ImageDraw.Draw(m).polygon(p,fill=255); K.paste(w,(0,0),m)
    if rand: T.line(list(p)+[p[0],p[1]],fill=LIJN,width=5,joint='curve')
MOS=[(600,668),(775,640),(760,690),(612,700)]
def boven(x0,x1,y0,y1,i=14):
    """bovenvlak van een terras: licht, met mos op de rand"""
    vlak([(345,462),(480,478),(480,500),(345,488)],[(x0+i,y0),(x1-i,y0),(x1,y1),(x0,y1)],1.17)
def mos(x,y,w,h=34,sp=False):
    a=(np.array(M)[640:712,596:782]).astype(int); g=(a[...,1]>a[...,0]+6)&(a[...,1]>a[...,2]+18)
    i=Image.fromarray(a.astype(np.uint8)).resize((w,h)); m=Image.fromarray((g*255).astype(np.uint8)).resize((w,h))
    if sp: i=i.transpose(0); m=m.transpose(0)
    K.paste(i,(x,y),m)
ZIJ1=[(678,700),(902,588),(945,768),(694,940)]      # grote zijmuur
VR1=[(528,678),(662,700),(682,940),(572,925)]        # voorkant lage muur rechts
ZIJ2=[(652,492),(835,410),(856,545),(658,636)]
VR2=[(556,500),(640,492),(646,636),(578,622)]
BAND=[(250,452),(640,484),(640,515),(330,492)]
T3=[(560,275),(698,300),(702,420),(600,372)]; Z3=[(708,304),(775,286),(790,390),(712,424)]
T4=[(600,186),(748,192),(750,236),(604,218)]
ROTS=[(790,215),(868,200),(905,420),(800,360)]; 
def spiegel(q): return [q[1],q[0],q[3],q[2]]
def dek(x0,x1,y0,y1,src=None):
    """terrasvloer van boven gezien: plavuizen uit het model, lichte voorrand"""
    src=src or ZIJ2; i=12; m=(x0+x1)//2
    vlak(src,[(x0+i,y0),(m,y0),(m,y1),(x0,y1)],1.72,False); vlak(spiegel(src),[(m,y0),(x1-i,y0),(x1,y1),(m,y1)],1.72,False)
    T.rectangle((x0,y1-10,x1,y1),fill=(226,218,192)); T.line([(x0+i,y0),(x1-i,y0),(x1,y1),(x0,y1),(x0+i,y0)],fill=LIJN,width=5,joint='curve')
def donker(p,f=.72):
    m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).polygon(p,fill=255); K.paste(ImageEnhance.Brightness(K).enhance(f),(0,0),m)
def ruine(src,x0,x1,yt,yb,D=60,raam=True):
    """open huisje van bovenaf: achtergevel, donkere binnenkant, bovenkant van de zijmuren, voorgevel"""
    c=(x0+x1)//2; k=int((x1-x0)*.1); ye=yb-int((yb-yt)*.42); w=17
    donker([(x1,ye-D+20),(x1+34,ye-D+44),(x1+34,yb),(x1,yb)])
    G=lambda d:[(c-k,yt-d),(c+k,yt-d),(x1,ye-d),(x1,yb-d),(x0,yb-d),(x0,ye-d)]
    T.polygon([(x0,ye-D),(x1,ye-D),(x1,yb),(x0,yb)],fill=(50,46,42))
    vlak(VR1,[(x0,yt-D),(x1,yt-D),(x1,yb-D),(x0,yb-D)],.8,True,G(D))                          # binnenkant achtergevel
    T.polygon([(x0+w,ye-D+14),(x1-w,ye-D+14),(x1-w,yb),(x0+w,yb)],fill=(50,46,42))
    for a,b,f in ((x0,x0+w,(226,218,192)),(x1-w,x1,(180,174,156))): T.polygon([(a,ye-D),(b,ye-D),(b,ye),(a,ye)],fill=f); T.line([(a,ye-D),(b,ye-D),(b,ye),(a,ye),(a,ye-D)],fill=LIJN,width=5)
    q=[(a,b-13) for a,b in G(0)[:3]]+[G(0)[2],G(0)[1],G(0)[0],G(0)[5],(x0,ye-13)]
    T.polygon([(c-k,yt-13),(c+k,yt-13),(x1,ye-13),(x1,ye),(c+k,yt),(c-k,yt),(x0,ye),(x0,ye-13)],fill=(226,218,192),outline=LIJN)
    T.line([(x0,ye-13),(c-k,yt-13),(c+k,yt-13),(x1,ye-13)],fill=LIJN,width=5)
    vlak(src,[(x0,yt),(x1,yt),(x1,yb),(x0,yb)],1.02,True,G(0))
    if raam:
        y=int(yt+(yb-yt)*.42); T.rectangle((c-13,y,c+12,y+38),fill=(34,32,30)); T.rectangle((c-13,y,c+12,y+6),fill=(84,79,68))
def muur(x0,x1,y0,y1,s=8,L=ZIJ2,F=1.36):
    m=(x0+x1)//2; a=(x1-x0)//3
    vlak(L,[(x0,y0),(x0+a,y0),(x0+a,y1),(x0-s,y1)],F,False); vlak(VR2,[(x0+a,y0),(x1-a,y0),(x1-a,y1),(x0+a,y1)],1.,False); vlak(spiegel(L),[(x1-a,y0),(x1,y0),(x1+s,y1),(x1-a,y1)],F,False)
    donker([(x0,y0),(x1,y0),(x1,y0+13),(x0,y0+13)],.75)
    T.line([(x0,y0),(x1,y0),(x1+s,y1),(x0-s,y1),(x0,y0)],fill=LIJN,width=5,joint='curve')
GV=[(300,424),(346,330),(400,360),(412,428)]; GEV=[(500,372),(590,378),(596,440),(498,430)]
def bouw():
    berg=[(316,150),(350,62),(410,30),(614,30),(674,62),(708,150),(738,250),(800,290),(838,420),(902,490),(944,790),(80,790),(122,490),(186,420),(224,290),(286,250)]
    vlak(ROTS,[(80,20),(940,20),(940,790),(80,790)],1.05,True,berg)
    dek(344,680,118,212); ruine(VR1,366,484,84,190,46,False); ruine(VR1,540,658,84,190,46,False)
    muur(344,680,212,300); mos(560,206,96)
    dek(254,770,290,386); ruine(VR1,276,412,246,362,52)
    vlak(BAND,[(610,322),(734,322),(734,344),(610,344)],1.6); vlak(BAND,[(610,344),(734,344),(734,372),(610,372)],1.0)
    muur(254,770,386,486); mos(470,380,130)
    dek(154,870,474,582); ruine(VR1,190,352,424,556,62); ruine(VR1,672,834,424,556,62)
    muur(154,870,582,708); mos(166,576,100); mos(724,576,150,sp=True)
    dek(56,968,696,806,ZIJ1)
    donker([(690,700),(748,730),(748,806),(690,806)])
    muur(56,968,806,948,14,ZIJ1); mos(72,800,140,40); mos(790,800,176,44,True)
    # voorgevel met gezicht en deur
    vlak([(206,560),(478,588),(528,950),(126,878)],[(354,640),(670,640),(714,964),(310,964)],1.04)
    vlak(ZIJ2,[(346,528),(678,528),(690,592),(334,592)],1.72); mos(360,540,90); donker([(346,528),(678,528),(680,538),(344,538)],.8)
    vlak([(200,512),(474,546),(474,574),(198,546)],[(334,592),(690,592),(690,642),(334,642)],1.08); mos(560,588,110); donker([(354,645),(670,645),(671,656),(353,656)],.75)
    ST=[(370,744),(406,750),(428,938),(384,932)]
    T.polygon([(440,770),(584,770),(596,964),(428,964)],fill=(34,32,30))
    vlak(ST,[(580,770),(628,770),(640,964),(588,964)],1.08); vlak(spiegel(ST),[(396,770),(444,770),(436,964),(384,964)],1.08)
    vlak(BAND,[(384,730),(640,730),(650,746),(374,746)],1.6); vlak([(236,692),(404,714),(404,742),(236,720)],[(374,746),(650,746),(650,784),(374,784)],1.12)
    T.rectangle((444,787,580,800),fill=(66,60,54))
def reduceer():
    p=UIT2+'opbouw.png'; K.save(p); o=H.verklein.__globals__['Image'].open; 
    H.Image.open=lambda f,*a: o(p) if str(f).endswith('model.webp') else o(f,*a)
    try: return H.verklein()[0]
    finally: H.Image.open=o
if __name__=='__main__':
    bouw(); q=reduceer(); P=pal(); u=[]
    for w in (0,1):
        z=ogen(q,w,((62,100),(87,100)),True); ys,xs=np.nonzero(z); z=z[ys.min():ys.max()+1,xs.min():xs.max()+1]; u.append(z)
    H.UIT=UIT2; bewaar(u[0],P,'huacasa_ow_slaapt'); bewaar(u[1],P,'huacasa_ow_wakker'); print(u[0].shape,len(np.unique(u[1]))-1,'kleuren')
    ims=[Image.fromarray(scene(z,P,deur=True).a).convert('RGB').resize((960,640),0) for z in u]
    v=Image.new('RGB',(960*2+48,640+32),(32,30,48)); v.paste(ims[0],(16,16)); v.paste(ims[1],(992,16)); v.save(UIT2+'huacasa_scene.png')
    fr=[ims[0]]; du=[1400]
    for k,d in ((1,120),(0,180),(1,90),(0,240)): fr.append(ims[k]); du.append(d)
    for k in range(8): fr.append(Image.fromarray(np.roll(np.array(ims[1]),[4,-4][k%2],1))); du.append(60)
    fr.append(ims[1]); du.append(1600)
    fr[0].save(UIT2+'huacasa_wakker.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
