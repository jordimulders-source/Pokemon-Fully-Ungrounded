"""Huacasa overworld recht van voren: elk muurvlak van het goedgekeurde model perspectivisch rechtgetrokken en gestapeld,
daarna dezelfde verkleining als huacasa_ow.py. Bovenvlakken (kijkhoek van Emerald) zijn stroken uit het model."""
import huacasa_ow as H
from huacasa_ow import *
from PIL import ImageFilter, ImageEnhance
UIT2=D+'overworld/r3/'; LIJN=(28,26,22)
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
def gevel(src,x0,x1,yt,yb,licht=1.,raam=True):
    l0,t0,t1,r0=src; c=(x0+x1)/2; k=(x1-x0)*.11
    dak=[(c-k,yt),(c+k,yt),(c+k,yt-12),(c-k,yt-12)]
    # dikte van de muur: achterrand die net boven de voorkant uitsteekt
    v=[(x0+8,yb-12),(c-k,yt-12),(c+k,yt-12),(x1-8,yb-12),(x1,yb),(x0,yb)]
    vlak([(385,300),(420,295),(465,410),(430,420)],[(x0,yt-12),(x1,yt-12),(x1,yb),(x0,yb)],1.0,True,v)
    vlak([t0,t1,r0,l0],[(c-k,yt),(c+k,yt),(x1,yb),(x0,yb)],licht)
    # recht van voren: linkerhelft gespiegeld, eigen raam in het midden
    ci=int(c); b=int(ci-x0)+4; h=K.crop((ci-b,int(yt)-16,ci,int(yb)+4)).transpose(0); m=Image.new('L',h.size,0)
    ImageDraw.Draw(m).polygon([(0,0),(k+3,0),(b,h.height-20),(b,h.height),(0,h.height)],fill=255); K.paste(h,(ci,int(yt)-16),m)
    if raam:
        y=int(yt+(yb-yt)*.5); T.rectangle((ci-17,y-6,ci+16,y+44),fill=(176,170,152)); T.rectangle((ci-13,y,ci+12,y+38),fill=(34,32,30)); T.rectangle((ci-13,y,ci+12,y+6),fill=(84,79,68))
def bouw():
    # bergwand
    berg=[(318,140),(360,84),(664,84),(706,140),(730,240),(806,280),(836,430),(906,480),(936,720),(88,720),(118,480),(188,430),(218,280),(294,240)]
    vlak(ROTS,[(80,70),(940,70),(940,720),(80,720)],1.05,True,berg)
    # top
    boven(340,684,142,168)
    gevel([(610,162),(636,104),(660,104),(684,164)],372,498,60,158,1.0,False); gevel([(686,164),(722,92),(742,90),(764,170)],526,652,60,158,1.0,False)
    vlak(T4,[(340,168),(684,168),(690,300),(334,300)],1.06); mos(560,164,96)
    # derde laag
    boven(268,772,282,310)
    vlak([(592,248),(674,254),(674,274),(592,266)],[(622,256),(748,256),(748,300),(622,300)]); 
    gevel([(456,252),(502,150),(520,146),(560,264)],272,412,172,300)
    vlak(spiegel(Z3),[(262,310),(440,310),(440,480),(252,480)],1.36,False); vlak(VR2,[(440,310),(640,310),(640,480),(440,480)],1.0,False); vlak(Z3,[(640,310),(778,310),(788,480),(640,480)],1.36,False)
    T.line([(262,310),(778,310),(788,480),(252,480),(262,310)],fill=LIJN,width=5,joint='curve'); mos(480,306,130)
    # tweede laag
    boven(160,864,458,490)
    gevel([(300,424),(346,296),(370,292),(428,430)],214,392,326,478); gevel([(494,434),(548,312),(568,310),(606,448)],632,810,326,478)
    vlak(ZIJ2,[(154,490),(400,490),(400,710),(140,710)],1.36,False); vlak(BAND,[(400,490),(624,490),(624,560),(400,560)],1,False); vlak(spiegel(ZIJ2),[(624,490),(870,490),(884,710),(624,710)],1.36,False)
    T.line([(154,490),(870,490),(884,710),(140,710),(154,490)],fill=LIJN,width=5,joint='curve'); mos(700,486,160,sp=True); mos(166,486,90)
    # lage muren
    boven(66,958,694,728,18)
    vlak(spiegel(ZIJ1),[(60,728),(360,728),(360,948),(38,948)],1.36); vlak(ZIJ1,[(664,728),(964,728),(986,948),(664,948)],1.36)
    mos(74,724,130,40); mos(790,724,176,44,True)
    # voorgevel met gezicht en deur
    vlak([(206,560),(478,588),(528,950),(126,878)],[(356,566),(668,566),(720,964),(304,964)],1.04)
    vlak([(222,492),(478,520),(478,540),(222,508)],[(352,484),(672,484),(690,510),(334,510)],1.17)
    vlak([(200,512),(474,546),(474,574),(198,546)],[(334,510),(690,510),(690,566),(334,566)],1.08); mos(560,506,110)
    # deur recht van voren: rechterstijl van het model, gespiegeld; latei zonder zijkant
    ST=[(370,744),(406,750),(428,938),(384,932)]
    T.polygon([(440,700),(584,700),(596,964),(428,964)],fill=(34,32,30)); T.polygon([(440,700),(584,700),(586,726),(438,726)],fill=(66,60,54))
    vlak(ST,[(578,700),(626,700),(642,964),(588,964)],1.08); vlak(spiegel(ST),[(398,700),(446,700),(436,964),(382,964)],1.08)
    vlak([(236,692),(404,714),(404,742),(236,720)],[(378,664),(646,664),(646,712),(378,712)],1.12)

def reduceer():
    p=UIT2+'opbouw.png'; K.save(p); o=H.verklein.__globals__['Image'].open; 
    H.Image.open=lambda f,*a: o(p) if str(f).endswith('model.webp') else o(f,*a)
    try: return H.verklein()[0]
    finally: H.Image.open=o
if __name__=='__main__':
    bouw(); q=reduceer(); P=pal(); u=[]
    for w in (0,1):
        z=ogen(q,w,((62,87),(87,87)),True); ys,xs=np.nonzero(z); z=z[ys.min():ys.max()+1,xs.min():xs.max()+1]; u.append(z)
    H.UIT=UIT2; bewaar(u[0],P,'huacasa_ow_slaapt'); bewaar(u[1],P,'huacasa_ow_wakker'); print(u[0].shape,len(np.unique(u[1]))-1,'kleuren')
    ims=[Image.fromarray(scene(z,P,deur=True).a).convert('RGB').resize((960,640),0) for z in u]
    v=Image.new('RGB',(960*2+48,640+32),(32,30,48)); v.paste(ims[0],(16,16)); v.paste(ims[1],(992,16)); v.save(UIT2+'huacasa_scene.png')
    fr=[ims[0]]; du=[1400]
    for k,d in ((1,120),(0,180),(1,90),(0,240)): fr.append(ims[k]); du.append(d)
    for k in range(8): fr.append(Image.fromarray(np.roll(np.array(ims[1]),[4,-4][k%2],1))); du.append(60)
    fr.append(ims[1]); du.append(1600)
    fr[0].save(UIT2+'huacasa_wakker.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
