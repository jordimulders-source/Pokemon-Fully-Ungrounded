"""Pokémon Center van de toekomst (ronde 3, 27 dec; Jordi: "liever dat de poke center opeens super geavanceerd wordt").
Eén ontworpen ruimte met schuine hoeken en hoge wanden; alles getekend in dezelfde regels: leiblauwe lijn, licht van links, groot bovenvlak.
python3 -B hightech.py <uitmap> [snel]"""
import sys,os,math
import numpy as np
from PIL import Image
from eigen import C
from gyms import hx
from interieur import W as RK,UIT,P
import echt
from spel import MBN
WT=hx('ffffff','e8ecf8','c8d0e8','98a0c8'); NV=hx('6878b8','485898','344078','283060'); CY=hx('e8fcff','90ecf8','38c0e0','2084b8'); RD=RK['rood']; FL=hx('f4f8ff','e0e8f8','c8d4ec','a8b4d8'); OK=RK['oker']; GR=RK['blad']; PC=RK['paars']; TK=RK['turk']
CX=168; X0,X1=16,319; WY=16; HO=48; SCH=32                      # midden, binnenkant links/rechts, bovenkant wand, wandhoogte, schuine hoek
def el(x,rx): return math.sqrt(max(0,1-(x/rx)**2))
def schijf(c,cx,cy,rx,ry,K):
    for x in range(math.ceil(cx-rx),math.floor(cx+rx)+1): e=ry*el(x-cx,rx+.2); c.r(x,round(cy-e),x,round(cy+e),K)
def scherm(c,x,y,w,h,K=None):
    """beeldscherm met witte rand en donker glas"""
    c.r(x,y,x+w-1,y+h-1,UIT); c.r(x+1,y+1,x+w-2,y+h-2,WT[2]); c.r(x+1,y+1,x+w-2,y+1,WT[0]); c.r(x+1,y+1,x+1,y+h-2,WT[0]); c.r(x+2,y+2,x+w-3,y+h-3,UIT); c.r(x+3,y+3,x+w-4,y+h-4,K or NV[3])
def rustig(R,n=10):
    """kaartje zonder spikkels: eerst de meerderheid van 3x3, daarna gaan eilandjes van een kleur onder n pixels op in hun omgeving"""
    a=[list(r) for r in R]; H_,W_=len(a),len(a[0]); buur=lambda y,x:[(y+j,x+i) for j in (-1,0,1) for i in (-1,0,1) if 0<=y+j<H_ and 0<=x+i<W_]
    for _ in range(2): a=[[max('zgb.',key=lambda k:sum(a[j][i]==k for j,i in buur(y,x))+(a[y][x]==k)) for x in range(W_)] for y in range(H_)]
    for _ in range(2):
        gezien=set()
        for y in range(H_):
            for x in range(W_):
                if (y,x) in gezien: continue
                k=a[y][x]; st=[(y,x)]; deel={(y,x)}; om=[]
                while st:
                    p=st.pop()
                    for q in ((p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)):
                        if 0<=q[0]<H_ and 0<=q[1]<W_:
                            if a[q[0]][q[1]]!=k: om.append(a[q[0]][q[1]])
                            elif q not in deel: deel.add(q); st.append(q)
                gezien|=deel
                if len(deel)<n and om:
                    for j,i in deel: a[j][i]=max(set(om),key=om.count)
    return a
SIELO=('.............................b............', '.............................gbb..........', '................zz..zzz...zzzb...bggbb....', '...............zzzzzzzzzzzzzzzzzzzzzzbbb..', '...........zzzzzzzzzzzzzzzzzzggggzzzzzbzb.', '........bzzzzzzzzzzzgggb.ggzzggggzgzzzzzz.', '........bzzzzzzzzzzzzg...ggzggzzzzzzgbbzb.', '.....bbggzzz.zzzzzzzz..zzzzzzzggggzzggbzb.', '....b..gggzzzzzzzzzz..zzgzzgggggbggzzzzzz.', '..b...ggggzzzzzzzzzzzzzzgzz.ggg.bggggzzzbb', '....bbzggggzzzzzzzzzzbzzggb.bbbbbbbgzzzgb.', '..bbbggbbbzzgzzzzzgggzzzggg.bbb.b.b.bzzbb.', '..bbbggggbzzbbgzzggggzzzzbb.bb.bb.bbbzzbb.', '..bbggzzgzzzbbgzbggggzzzzb...bbbb.bbbzzbb.', '.zzzzzzzbzzzzzzzzbbgbgbzz.....zzzbzz...bb.', '.zzzzzzbbbbbbbzzzzbbbgbzzzzb...bbzzbbb....', '..zzzzzzbbbbbbgbzzz...bzzzzgbbbggzbbbbbbb.', '......zzzzzzzzzbzbbbbbzbgggggggggzbbbbbb..', '.........z....bbzzzzzzzzzzzzggggbbgzbb....', '......................bbzzzbbgbbbbbbb.....')
class Center:
    def __init__(s):
        s.naam='center'; s.W,s.H=21,15; s.g=C(s.W*P,s.H*P); s.b=C(s.W*P,s.H*P); s.dicht=np.ones((s.H,s.W),bool); s.dicht[4:13,1:20]=False; s.dicht[13,9:12]=False; s.gedrag=np.zeros((s.H,s.W),int); s.gedrag[13,9:12]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(10,13); s.ob=[]; s.achter=[]; s.npc=[]
        for y,x in ((4,1),(4,2),(5,1),(4,19),(4,18),(5,19)): s.dicht[y,x]=True
    def zet(s,o,cx,yb,cel=None,sch=True):
        """cx = midden, yb = onderkant in px; cel = (x0,y0,x1,y1) dicht"""
        s.ob.append((yb,cx-o.w//2,yb-o.h,o,sch)); 
        if cel: s.dicht[cel[1]:cel[3]+1,cel[0]:cel[2]+1]=True
    def teken(s):
        H,Q=s.H*P,s.W*P; c=s.g; d=lambda x:max(0,X0+SCH-x,x-(X1-SCH))
        bin_=np.zeros((H,Q),bool); vl=np.zeros((H,Q),bool)
        for x in range(X0,X1+1): t=WY+d(x); bin_[t:208,x]=True; vl[t+HO:208,x]=True
        bin_[208:224,144:192]=True; vl[208:224,144:192]=True
        # vloer: gepolijste platen van 32 px, lichtlijnen, grote Poké Ball
        e=np.zeros((H,Q),int)
        for x in range(X0,X1+1): t=WY+d(x)+HO; e[t:t+7,x]=1
        for yb,X,Y,o,sch in s.ob:
            if sch: a=o.a[...,3]>0; q=np.flatnonzero(a[-7:].any(0)); n=min(12,o.h//3); e[yb-n:yb+2,X+q[0]+3:X+q[-1]+5]=1
        L=np.zeros((H,Q),int); bx,by=CX,166
        def pad(x0,y0,x1,y1): L[y0-2:y1+3,x0-2:x1+3]=np.maximum(L[y0-2:y1+3,x0-2:x1+3],1); L[y0:y1+1,x0:x1+1]=2
        pad(156,190,157,223); pad(178,190,179,223); pad(156,120,157,140); pad(178,120,179,140); pad(74,165,130,166); pad(206,165,262,166); pad(262,100,263,166); pad(72,92,73,166)
        for y,x in zip(*np.nonzero(vl)):
            t=1; i,j=x%32,(y-8)%32
            if i==0 or j==0: t=2
            elif i==1 or j==1: t=0
            elif (i+j)%32 in (12,13,14,18) and 4<i<28 and 4<j<28: t=0
            k=FL[min(3,t+e[y,x])]
            r=math.hypot(x-bx+.5,(y-by))
            if L[y,x] and r>40: k=(FL[2] if L[y,x]==1 else CY[2 if e[y,x] else 1])
            if r<=40:
                k=NV[1] if r>38.8 else CY[1] if r>36.6 else NV[1] if r>35.4 else None
                if k is None:
                    dy=y-by
                    if r<7.4: k=WT[0]
                    elif r<9: k=WT[2]
                    elif r<13.6 or abs(dy)<4: k=NV[3] if r>12.4 or abs(dy)>2.8 and r>13.6 else NV[2]
                    else: t=0 if (x+y)%32 in (0,1,2,3,9) else 1; k=(RD if dy<0 else WT)[t+(1 if dy<0 and r>33 or dy>0 and r>33 else 0)]
                if e[y,x]: k={**{WT[q]:WT[q+1] for q in range(3)},**{RD[q]:RD[q+1] for q in range(3)}}.get(k,k)
            c.p(x,y,k)
        # wand: witte panelen, donkere glasband met lopend licht, lichtlijst boven en onder
        for x in range(X0,X1+1):
            t=WY+d(x); hoek=d(x)>0; g=lambda R,i:R[min(3,i+(1 if hoek else 0))]
            for j in range(HO):
                if j<2: k=NV[2]
                elif j<4: k=CY[1]
                elif j==4: k=UIT
                elif j<29: k=g(NV,2) if (x%16!=0) else NV[3]; k=g(NV,1) if (x*3+j*2)%97 in(0,1,2,3,4,5,9) else k
                elif j==29: k=UIT
                elif j<33: k=g(WT,0)
                elif j<44: k=g(WT,1) if x%32 not in(15,16) else g(WT,3 if x%32==15 else 0)
                elif j<46: k=RD[2 if hoek else 1]
                elif j==46: k=RD[3]
                else: k=UIT
                c.p(x,t+j,k)
        for x in (X0+SCH,X1-SCH): c.r(x-1,WY,x+1,WY+HO-1,UIT); c.r(x,WY+1,x,WY+HO-3,WT[1])
        # wandschermen
        scherm(c,49,17,48,26)                                       # de echte kaart van Sielo, verkleind uit de regiokaart in de game
        for y,rij in enumerate(rustig(SIELO)):
            for x,q in enumerate(rij): c.p(52+x,20+y,{'.':(NV[2] if (x+1)%8==0 or (y+1)%8==0 else NV[3]),'b':GR[2],'g':GR[1],'z':OK[1]}[q])
        for x,y in ((60,31),(75,33),(83,25)): c.r(x,y,x+1,y+1,RD[1])
        # schuine hoeken: lichtpaneel
        for z in (0,1):
            for q in range(6,26):
                x=X0+q if not z else X1-q; t=WY+d(x)
                for j in range(9,25): c.p(x,t+j,UIT if q in(6,25) or j in(9,24) else CY[0] if (q+j)%9<2 else CY[1] if j<17 else CY[2])
        # rand
        bn=bin_; dd=np.full((H,Q),99); a=np.pad(bn,6)
        for j in range(-6,7):
            for i in range(-6,7): q=a[6+j:6+j+H,6+i:6+i+Q]&~bn; dd[q]=np.minimum(dd[q],max(abs(i),abs(j)))
        for q,k in ((1,UIT),(2,WT[2]),(3,WT[1]),(4,WT[0]),(5,WT[0]),(6,UIT)): c.a[dd==q,:3]=k; c.a[dd==q,3]=255
        # deurplaat
        c.r(144,208,191,223,UIT); c.r(146,208,189,222,NV[2]); c.r(148,210,187,220,CY[2]); c.r(150,212,185,218,CY[1]); [c.p(x+a,214+b,CY[0]) or c.p(x-a,214+b,CY[0]) for x in (158,168,178) for a,b in ((0,3),(1,2),(2,1),(3,0),(0,2),(1,1),(2,0),(3,-1))]
        c.a[c.a[...,3]==0]=(0,0,0,255)
        for _,X,Y,o,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y,x]=True
        return s
def center():
    k=Center(); z=k.zet
    import meubels as M
    z(M.heler(),CX,80,(7,4,13,4)); z(M.balie(),CX,128,(6,4,14,7)); z(M.boekenrek(),114,76); z(M.automaat(),220,77); z(M.pc(),267,88)
    z(M.plant(0,'cwit','cyaan'),36,102); z(M.plant(1,'cwit','cyaan'),300,142); z(M.bank_d(64),50,143)
    z(M.wereldbol(),72,202); z(M.poef('rood'),32,202); z(M.poef('rood'),112,202); z(M.projector(),263,202); z(M.poef('oker'),219,202); z(M.poef('oker'),307,202)
    for x in (3,4,5): k.gedrag[3,x]=MBN['MB_REGION_MAP']                          # kaart aan de wand: druk op A en de kaart van Sielo gaat open, zoals in Hoenn
    k.achter=[(x,5) for x in range(9,12)]; k.mag={('RAND','heler'),('POP','nurse'),('MUUR',(9,5)),('MUUR',(10,5)),('MUUR',(11,5))}                      # zuster staat in de afgesloten ruimte achter de balie
    k.npc=[('people/nurse',168,96,0),('people/hiker',168,160,1),('people/girl_1',264,112,1),('people/little_boy',216,160,3),('people/old_man_1',88,112,1)]
    from huizen_binnen import cellen
    cellen(k)
    return k
def poppen(k,im,bo):
    for n,cx,yb,r in k.npc:
        if not isinstance(n,str):                                  # Pokémon als los figuur (eigen palet, geen tegels)
            m=(n.a[...,3]>0)&~bo[yb-n.h:yb,cx-n.w//2:cx-n.w//2+n.w]; im[yb-n.h:yb,cx-n.w//2:cx-n.w//2+n.w][m]=n.a[m][:,:3]; continue
        q=Image.open(echt.REPO+f'graphics/object_events/pics/{n}.png'); ix=np.array(q); pal=np.array(q.getpalette()).reshape(-1,3); h=q.height; b=16 if h==32 else h; f=ix[:,min(r,2)*b:min(r,2)*b+b]; f=f[:,::-1] if r==3 else f; X,Y=cx-b//2,yb-h; m=(f>0)&~bo[Y:Y+h,X:X+b]; im[Y:Y+h,X:X+b][m]=pal[f[m]]
    return im
def _noem(f):
    def g(*a,**k):
        o=f(*a,**k)
        if isinstance(o,C): o.naam=f.__name__
        return o
    return g
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True); k=center()
    if 'snel' in sys.argv:
        from binnen import bereik
        k.teken(); im=k.g.a[...,:3].copy(); m=k.b.a[...,3]>0; im[m]=k.b.a[m][:,:3]; bo=np.zeros(m.shape,bool); lim=[(yb,X,Y,o) for yb,X,Y,o,_ in k.ob]
        for n,cx,yb,r in k.npc:                                     # voorbeeld: voorwerpen die verder naar voren staan dekken de pop af
            bb=np.zeros_like(bo)
            for y2,X,Y,o in lim:
                if y2>yb: bb[Y:Y+o.h,X:X+o.w]|=o.a[...,3]>0
            t=k.npc; k.npc=[(n,cx,yb,r)]; poppen(k,im,bb); k.npc=t
        z=bereik(k); print('los',[(int(x),int(y)) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in z])
    else:
        from binnen import set_maken
        print(set_maken('center',[k],uit+'/center')); im=poppen(k,k.beeld.copy(),k.boven)
    Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save(uit+'/center.png')
