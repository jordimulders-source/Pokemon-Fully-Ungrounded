"""Bouwt de testkaarten van Sielo als één wereld voor in de game: marges rond elke kaart, gedrag per cel, gedeelde tegelsets.
Alleen beeld en data per kaart; tools/grounded/maptools/sielo_wereld.py zet het in de ROM. python3 tools/concept/kaarten/spel.py <uitmap> [groep ...]"""
import sys,os,json
import veld; veld.SPEL=True
from sielo import *
import gba
L_,R_,O_,B_=8,8,6,6                                             # marge in cellen (links, rechts, onder, boven): zover ziet de camera buiten de rand
MB=dict(gras=2,grot=0x08,deur=None)
import re
_e=open(REPO+'include/constants/metatile_behaviors.h').read(); _e=re.sub(r'//.*','',_e[_e.index('enum'):]); MBN={n:i for i,n in enumerate(re.findall(r'\bMB_\w+',_e))}
def verruim(k,l,r,b,o):
    """kaart met marges: de grond van de buitenste twee cellen loopt door (texturen herhalen per 32px), objecten schuiven mee"""
    n=Kaart(k.W+l+r,k.H+b+o,k.naam); iy=lambda H,b_,o_:np.r_[[ (i-b_)%2 for i in range(b_)],np.arange(H),[H-2+(i%2) for i in range(o_)]].astype(int)
    cy,cx=iy(k.H,b,o),iy(k.W,l,r); py=(cy[:,None]*P+np.arange(P)).ravel(); px=(cx[:,None]*P+np.arange(P)).ravel()
    n.g.a[:]=k.g.a[py][:,px]; a=n.g.a; n.a=a; x1=(l+k.W)*P; y1=(b+k.H)*P
    for y in range(b,b+k.H):                                    # effen buitenrand in deze rij: rechtdoor trekken in plaats van herhalen
        q=a[y*P:y*P+P]
        if l and (q[:,l*P:l*P+8]==q[:,l*P:l*P+1]).all(): q[:,:l*P]=q[:,l*P:l*P+1]
        if r and (q[:,x1-8:x1]==q[:,x1-1:x1]).all(): q[:,x1:]=q[:,x1-1:x1]
    for x in range(n.W):
        q=a[:,x*P:x*P+P]
        if b and (q[b*P:b*P+8]==q[b*P:b*P+1]).all(): q[:b*P]=q[b*P:b*P+1]
        if o and (q[y1-8:y1]==q[y1-1:y1]).all(): q[y1:]=q[y1-1:y1]
    n.ramps=k.ramps; n.vul=k.vul
    if hasattr(k,'blokramps'): n.blokramps=k.blokramps
    for q in ('dicht','bezet','niv','padcel','wand'): setattr(n,q,getattr(k,q)[cy][:,cx].copy())
    n.nat=k.nat[py][:,px]; n.b.a[b*P:(b+k.H)*P,l*P:(l+k.W)*P]=k.b.a              # ook wat al op de bovenlaag getekend is (kabels)
    for q in ('trap','grascel','grassoort'): z=getattr(n,q); z[b:b+k.H,l:l+k.W]=getattr(k,q)
    n.marge=np.ones((n.H,n.W),bool); n.marge[b:b+k.H,l:l+k.W]=False; n.bezet&=~n.marge; n.dicht|=n.marge
    n.motief=[(kl,ob_,[(x+l*P,y+b*P) for x,y in pl]) for kl,ob_,pl in k.motief]; n.ob=[(v+b*P,x+l*P,y+b*P,ob_,sc) for v,x,y,ob_,sc in k.ob]
    s=lambda pts:[(q[0]+l,q[1]+b) for q in pts]
    n.deuren=s(k.deuren); n.items=s(k.items); n.borden=s(k.borden); n.npc=[(a,x+l,y+b,ri) for a,x,y,ri in k.npc]; n.off=(l,b); n.grotvloer=getattr(k,'grotvloer',False); return n
def dichte_marge(k,uit):
    """wegen die in de marge doorlopen zonder uitgang worden grond, en een oever die in de marge valt loopt rechtdoor in plaats van als zaagrand (28 dec)"""
    H,W=k.H,k.W; c_=k.g.a[...,:3].reshape(H,P,W,P,3).transpose(0,2,1,3,4); rein=(c_==c_[:,:,:1,:1]).all((-1,-2,-3)); nat=k.nat.reshape(H,P,W,P).any((1,3))
    z=k.marge&rein&~k.padcel&~nat&~k.wand
    if not z.any(): z=rein&~k.padcel&~nat&~k.wand
    kl,n=np.unique(c_[z][:,0,0],axis=0,return_counts=True); grond=kl[n.argmax()]; l,b=k.off; bi=~k.marge; ys,xs=np.flatnonzero(bi.any(1)),np.flatnonzero(bi.any(0)); o,r=ys[-1],xs[-1]
    mag=np.zeros((H,W),bool)
    for x,y,s in uit:
        if 'WEST' in s: mag[max(b,y-3):min(o,y+3)+1,:l]=True
        if 'EAST' in s: mag[max(b,y-3):min(o,y+3)+1,r+1:]=True
        if 'NORTH' in s: mag[:b,max(l,x-3):min(r,x+3)+1]=True
        if 'SOUTH' in s: mag[o+1:,max(l,x-3):min(r,x+3)+1]=True
    weg_=k.marge&(k.padcel|~rein&~nat&~k.wand&sh(k.padcel,1,0,)|~rein&~nat&~k.wand&(sh(k.padcel,-1,0)|sh(k.padcel,0,1)|sh(k.padcel,0,-1)))&~mag
    k.g.a[np.kron(weg_,np.ones((P,P),bool)),:3]=grond; k.padcel&=~weg_
    m=np.kron(k.marge&nat&~rein,np.ones((P,P),bool)); a=k.g.a; Y0,Y1,X0,X1=b*P,(o+1)*P,l*P,(r+1)*P      # oevercellen: laatste beeldlijn doortrekken
    for y0,y1,bron in ((0,Y0,Y0),(Y1,H*P,Y1-1)):
        q=m[y0:y1]; w=np.broadcast_to(a[bron],a[y0:y1].shape); a[y0:y1][q]=w[q]; k.nat[y0:y1][q]=np.broadcast_to(k.nat[bron],q.shape)[q]
    for x0,x1,bron in ((0,X0,X0),(X1,W*P,X1-1)):
        q=m[:,x0:x1]; w=np.broadcast_to(a[:,bron:bron+1],a[:,x0:x1].shape); a[:,x0:x1][q]=w[q]; k.nat[:,x0:x1][q]=np.broadcast_to(k.nat[:,bron:bron+1],q.shape)[q]
def massa_(objs,zuinig=False):
    """waar de rand van gemaakt wordt: alleen bomen als die er zijn (nooit bomen en keien door elkaar), anders rotsen"""
    hoog=[o for o in objs if o.h>=48 and not getattr(o,'los',False)]
    if hoog: return hoog
    q=[o for o in objs if o.h<48 and not getattr(o,'los',False)] or objs; R=getattr(q[0],'ramp',None)
    return [kei(R,0,32,32),kei(R,1,32,40),kei(R,1,32,32),kei(R,0,32,24),kei(R,0,32,40)] [:1 if zuinig else 5] if R else q      # rotsen van verschillende hoogte: geen schubben
def zoom(k,objs,open_=(),seed=1,houd=(),diep=2,zuinig=False):
    """vult de marge met één dichte massa (verspringend, zelfde raster als jungle.bosrand) die golvend het speelveld in loopt.
    Nooit over een weg, wand, spoor of water: een boom staat alleen waar de hele tekening eronder nog kale grond is (28 dec)"""
    objs=massa_(objs,zuinig); w=k.padcel.copy(); H,W=k.H,k.W
    for x0,y0,x1,y1 in open_: w[max(0,y0):y1+1,max(0,x0):x1+1]=True
    c_=k.g.a[...,:3].reshape(H,P,W,P,3).transpose(0,2,1,3,4); rein=(c_==c_[:,:,:1,:1]).all((-1,-2,-3)); goed=rein&~w&~k.wand&~k.bezet&~k.trap&~k.nat.reshape(H,P,W,P).any((1,3))
    hh=max(1,(min(o.h for o in objs)+15)//16); r=random.Random(seed); v=k.marge&goed
    def past(x,y,m): return m[y,x:x+2].all() and goed[max(0,y-hh+1):y+1,x:x+2].all()
    n_=len(objs); kies=(lambda x,y:objs[(y//2)%n_]) if n_<5 else (lambda x,y:objs[((x//2)*3+(y//2)*2+(x//2&1)*(y&1))%n_])
    def zet(x,y): k.zetob(kies(x,y),x,y,None); k.dicht[y,x:x+2]=True
    def rij_(p): return [(x,y) for y in range(H) for x in range(W-1) if (x+y)%2==p and past(x,y,v)]
    def kaal(p):                                                # cellen vlak langs het speelveld die dan leeg blijven: kies het raster dat op de bomen binnen de kaart aansluit
        m=v.copy()
        for x,y in rij_(p): m[y,x:x+2]=False
        return int((m&(sh(k.bezet,0,1)|sh(k.bezet,0,-1))).sum())
    par=min((0,1),key=kaal); plek=rij_(par)
    for x,y in plek: zet(x,y)
    bz=k.bezet.copy()                                           # de massa loopt door voorbij de rand van de kaart: geen losse stammen of halve gaten
    for x,y in plek:
        if y>=H-2:
            for d in (1,2,3):
                if y+d>=H and (x+y+d)%2==par: k.zetob(kies(x,y+d),x,y+d,None)
                if y+d>=H and (x+y+d)%2!=par and x+1<W: k.zetob(kies(x+1,y+d),x+1,y+d,None)
        if x==1 and v[y,0] and goed[max(0,y-hh+1):y+1,0].all(): k.zetob(kies(-1,y),-1,y,None); k.dicht[y,0]=True
        if x==W-3 and v[y,W-1] and goed[max(0,y-hh+1):y+1,W-1].all(): k.zetob(kies(W-1,y),W-1,y,None); k.dicht[y,W-1]=True
    k.bezet|=bz
    # golvende binnenrand: per kant een diepte die langzaam wisselt; alleen als niemand er de weg door kwijtraakt
    if not diep: return
    l,b=k.off; l2=int(np.flatnonzero(~k.marge.all(0))[-1]); o=int(np.flatnonzero(~k.marge.all(1))[-1])
    def golf(n): p=[r.randint(0,diep+1) for _ in range(n//5+3)]; return [int(round(p[i//5]+(p[i//5+1]-p[i//5])*(i%5)/5)) for i in range(n)]
    gl,gr,gb,go=golf(H),golf(H),golf(W),golf(W); m=np.zeros((H,W),bool)
    for y in range(H): m[y,l:l+gl[y]]=True; m[y,l2+1-gr[y]:l2+1]=True
    for x in range(W): m[b:b+gb[x],x]=True; m[o+1-go[x]:o+1,x]=True
    m&=~k.marge&~k.dicht
    for x,y in houd: m[max(0,y-1):y+hh+1,max(0,x-2):x+3]=False
    for x,y in k.deuren: m[y-1:y+hh+1,max(0,x-2):x+3]=False
    m2=m|k.marge
    st=next((c for c in houd if not k.dicht[c[1],c[0]]),None)
    if st is None: return
    z=k.bereik(st)
    for y in range(H):
        for x in range(W-1):
            if (x+y)%2!=par or not m[y,x:x+2].any() or not past(x,y,m2&goed): continue
            n=k.dicht[y,x:x+2].copy(); k.dicht[y,x:x+2]=True; q=k.bereik(st)
            if len(z-q)>2: k.dicht[y,x:x+2]=n
            else: k.zetob(kies(x,y),x,y,None); z=q
def gedrag(k,extra,hoger=0):
    g=np.zeros((k.H,k.W),int); d=k.dicht.copy(); el=np.where(k.trap,0,3+2*np.clip(k.niv+hoger,0,5))
    nat=k.nat.reshape(k.H,P,k.W,P).mean((1,3))>=.6; w=nat&k.dicht&~k.marge; 
    for v,x,y,o,sc in k.ob:                                     # objecten in het water blijven dicht
        w[max(0,y//P):(y+o.h+P-1)//P,max(0,x//P):(x+o.w+P-1)//P]=False
    g[w]=MBN['MB_POND_WATER']; d[w]=False; el[w]=1
    if k.grotvloer: g[~d]=MBN['MB_CAVE']
    q=k.grascel&~d; g[q]=MBN['MB_TALL_GRASS']|k.grassoort[q]<<8      # bit 8/9: kleur van het gras dat meebeweegt (geel, wit)
    for x,y,soort in extra:
        if soort=='dicht': d[y,x]=True; continue
        g[y,x]=MBN[soort]; d[y,x]=False
        if el[y,x]==1: el[y,x]=3
    return g,d,el
# ---- de wereld: per kaart de tekening, de marges, wat er in de marge staat en de uitgangen (in de coördinaten van de tekening)
def boom(): return [tree(1,None,R=QUE),tree(2,None,R=QUE)]
def rots(R): return [kei(R,0,32,32),kei(R,1,32,32)]
def kaarten():
    import jungle,waterval,terras,ruine,startstad,hoogvlakte,lagune,sneeuwdorp,bergroute,laguneroute,zout
    global D_; W_,E_,S_,D_='MB_WEST_ARROW_WARP','MB_EAST_ARROW_WARP','MB_SOUTH_ARROW_WARP','MB_NON_ANIMATED_DOOR'
    D0={
     'startstad':dict(f=startstad.bouw,m=(8,8,0,6),obj=boom()+[kei(KLEI,0,32,32)],uit=dict(west=[(0,51,W_),(0,52,W_)],oost=[(55,49,E_),(55,50,E_)],pas=[(0,20,W_),(0,21,W_)],meer=[(55,17,E_),(55,18,E_)],jungle=[(27,59,S_),(28,59,S_)]),start=(28,53)),
     'hoogvlakte':dict(f=hoogvlakte.bouw,m=(8,8,6,6),obj=boom()+[kei(KLEI,0,32,32)],uit=dict(oost=[(67,27,E_),(67,28,E_)],west=[(0,29,W_),(0,30,W_)],grot=[(31,8,D_)]),start=(57,28)),
     'zoutvlakte':dict(zuinig=True,diep=0,f=zout.bouw,m=(8,8,0,6),obj=[kei(Z,0,32,32),kei(Z,1,32,32)],open=[(47,9,48,13),(-8,17,0,23),(15,41,20,48)],uit=dict(oost=[(47,10,E_),(47,11,E_)],west=[(0,20,W_),(0,21,W_)],tunnel=[(43,7,D_),(44,7,D_)],zuid=[(17,41,S_),(18,41,S_)]),start=(20,26)),
     'bergroute':dict(f=bergroute.bouw,m=(8,8,6,6),obj=boom()+[kei(KLEI,0,32,32)],obj2=[den(1)],uit=dict(west=[(0,40,W_),(0,41,W_)],oost=[(63,10,E_),(63,11,E_)],grot=[(57,None,D_)]),start=(10,33)),
     'sneeuwbergen':dict(f=sneeuwdorp.bouw,m=(8,8,0,6),obj=[den(1)],uit=dict(west=[(0,43,W_),(0,44,W_)],grot=[(5,None,D_)],oost=[(51,22,E_),(51,23,E_)],zuid=[(25,53,S_),(26,53,S_)]),start=(25,47)),
     'rode_lagune':dict(zuinig=True,diep=0,hoger=1,f=lagune.bouw,m=(8,8,0,0),obj=rots(VULK),uit=dict(grot=[(33,None,D_)],west=[(0,24,W_),(0,25,W_)]),blok=[(57,31),(57,32)],start=(11,25)),
     'laguneroute':dict(zuinig=True,diep=0,f=laguneroute.bouw,m=(8,8,0,6),obj=rots(VULK),uit=dict(oost=[(57,36,E_),(57,37,E_)]),start=(30,33)),
     'ruinestad':dict(f=terras.bouw,m=(8,8,6,6),obj=boom(),uit=dict(west=[(0,24,W_),(0,25,W_)],oost=[(45,24,E_),(45,25,E_)],noord=[(45,10,E_),(45,11,E_)],zuid=[(22,49,S_),(23,49,S_)]),start=(22,44)),
     'verlaten_ruines':dict(f=ruine.bouw,m=(8,8,6,6),obj=[tree(5,None,R=ruine.NB),tree(6,None,R=ruine.NB)],uit=dict(zuid=[(21,47,S_),(22,47,S_)]),start=(21,45)),
     'rivierdorp':dict(f=jungle.bouw,m=(8,8,6,6),obj=[tree(3,None,R=jungle.JB),tree(4,None,R=jungle.JB)],uit=dict(oost=[(45,40,E_),(45,41,E_)],west=[(0,18,W_),(0,19,W_)],zuid=[(12,45,S_),(13,45,S_)]),start=(40,40)),
     'watervalstad':dict(f=waterval.bouw,m=(8,8,6,6),obj=[tree(1,None),tree(1,None,R=jungle.JB)],uit=dict(west=[(0,48,W_),(0,49,W_)],oost=[(45,43,E_),(45,44,E_)]),start=(6,48)),
    }
    import wereld
    for n,S in wereld.PLEK.items(): D0[n]=dict(auto=True,f=lambda n=n,S=S:wereld.plek(S,n),m=(8,8,6,6),obj=[o for o in wereld.BIO[S['b']]['bm']()]+wereld.steen_(S['b'])[:1])
    D0['strandstad']['extra']=dict(zee=([(30,46),(31,46)],S_))    # aanlegplaats van de zeeroute
    return D0
GROEP=dict(startstad=['startstad'],hoogvlakte=['hoogvlakte'],zoutvlakte=['zoutvlakte'],bergroute=['bergroute'],sneeuwbergen=['sneeuwbergen'],lagune=['rode_lagune','laguneroute'],ruinestad=['ruinestad'],verlaten_ruines=['verlaten_ruines'],rivierdorp=['rivierdorp'],watervalstad=['watervalstad'])
from wereld import PLEK
GROEP.update({n:[n] for n in PLEK})
from nieuw7 import NAMEN,PLEKVAN
GROEP.update({n:[n] for n in PLEKVAN})
DUNGEON=('spoortunnel','ijsgrot','lagunegrot','kratergrot','spooktunnel','gletsjergrot','zwammenrijk')   # dungeons.py: basis + alt-tekeningen in één tegelset
GROEP.update({n:[n] for n in DUNGEON})
def wereld_start(n): return PLEK[n]['start']
def maak(naam,d):
    k0=d['f'](); l,r,b,o=d['m']; uit={}
    if d.get('auto'):                                       # uitgangen, grotten en boten komen uit de beschrijving
        d['uit']={n:[(x,y,s) for x,y in cs] for n,(cs,s) in k0.uitgang.items()}|{n:[(x,y,'MB_NON_ANIMATED_DOOR')] for n,(x,y) in k0.grot2.items()}|{n:[(x,y,s) for x,y in cs] for n,(cs,s) in d.get('extra',{}).items()}
        d['start']=next(iter(k0.uitgang.values()))[0][0] if k0.uitgang else wereld_start(naam)
    for n,cs in d['uit'].items(): uit[n]=[(x,(k0.grot if hasattr(k0,'grot') and k0.grot[0]==x else next((x,y) for y in range(2,40) if not k0.dicht[y,x] and k0.dicht[y-1,x] and k0.bezet[y,x]))[1] if y is None else y,s) for x,y,s in cs]
    k=verruim(k0,l,r,b,o); T=lambda x,y:(x+l,y+b)
    dichte_marge(k,[(*T(x,y),s) for cs in uit.values() for x,y,s in cs])
    if 'obj' in d:
        op=[(x0+l,y0+b,x1+l,y1+b) for x0,y0,x1,y1 in d.get('open',())]
        hd=[T(x,y) for cs in uit.values() for x,y,s in cs]+k.items+k.borden+[q[1:3] for q in k.npc]+[tuple(map(int,T(*c))) for c in [*getattr(k0,'mens',()),*getattr(k0,'houd',())]]+[T(*d['start'])]
        if 'obj2' in d:                                         # boven de sneeuwgrens andere bomen
            bez=k.bezet.copy(); hoog=k.niv>=2; k.bezet|=hoog; zoom(k,d['obj'],op,1,hd); k.bezet&=~(hoog&~bez); nb=k.bezet.copy(); k.bezet|=~hoog; zoom(k,d['obj2'],op,2,hd); k.bezet&=~(~hoog&~nb)
        else: zoom(k,d['obj'],op,1,hd,d.get('diep',2),d.get('zuinig',False))
    ex=[(*T(x,y),s) for cs in uit.values() for x,y,s in cs]
    for x,y in d.get('blok',()):                                # weg versperd door rotsblokken
        X,Y=T(x,y); ex.append((X,Y,'dicht'))
    done=set()
    for x,y in d.get('blok',()):
        if (x,y) in done: continue
        X,Y=T(x,y); done|={(x,y),(x+1,y),(x,y+1)}; hor=(x+1,y) in d['blok']
        k.zetob(d['obj'][-1] if naam!='sneeuwbergen' else kei(BROTS,0,32,32),X-(x and not hor),Y+(not hor),'rond')
    vrijmaken(k,k.items+k.borden+[tuple(map(int,T(*c))) for c in getattr(k0,'mens',())])
    for x,y in k.deuren: ex.append((x,y-1,'MB_NON_ANIMATED_DOOR'))
    k.leg()
    for x,y,s in ex:
        if s==D_: k.over[y,x]=False                             # in een deuropening staat de speler vóór de tekening
    g,dd,el=gedrag(k,ex,d.get('hoger',0)); k.uit={n:[T(x,y) for x,y,s in cs] for n,cs in uit.items()}; k.geb=(g,dd,el); k.start=T(*d['start']); k.mens=[tuple(map(int,T(*c))) for c in getattr(k0,'mens',())]; k.gebouwen=[(n,int(x+l),int(y+b)) for n,x,y in getattr(k0,'gebouwen',())]; return k
def vrijmaken(k,cellen):
    """haalt losse bomen en keien weg die een item, bord of persoon (bijna) helemaal bedekken (28 dec)"""
    for X,Y in cellen:
        for t in k.ob[:]:
            vb,x,y,o,sc=t; h=Y*P-y; b=X*P-x
            if vb<=(Y+1)*P or getattr(o,'soort',None) or o.w>48 or o.h>72 or sc=='gebouw' or vb>9000: continue
            if h<=-P or b<=-P or h>=o.h or b>=o.w or (o.a[max(0,h):h+P,max(0,b):b+P,3]>0).sum()<P*P*.3: continue
            k.ob.remove(t); c=vb//P-1; k.dicht[c,x//P:(x+o.w-1)//P+1]=False; k.bezet[c,x//P:(x+o.w-1)//P+1]=False
def bedekt(k):
    """cellen waar iemand die er staat achter de bovenlaag verdwijnt: daar komt geen mens of Pokémon (sielo_wereld.py)"""
    a=(k.b.a[...,3]>0).reshape(k.H,P,k.W,P).mean((1,3))>=.4; return [(int(x),int(y)) for y,x in np.argwhere(a)]
def bereik(k):
    """zelfde regels als de game: hoogte 0 past overal, anders gelijk; water telt niet"""
    g,d,el=k.geb; zien={k.start}; st=[k.start]
    while st:
        x,y=st.pop()
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in zien or not(0<=q[0]<k.W and 0<=q[1]<k.H) or d[q[1],q[0]]: continue
            a,b=el[y,x],el[q[1],q[0]]
            if 1 in(a,b) or a and b and a!=b or (a==0)!=(b==0) and q[1]==y: continue
            zien.add(q); st.append(q)
    return zien
def levend(naam,uit):
    """paletwissels van kruinwoud.LEVEND: zoekt de kleuren terug en schrijft per stap de nieuwe kleur (sielo_wereld.py maakt er code van)"""
    from kruinwoud import LEVEND,UIT7
    if naam not in UIT7: return                                  # alleen kaarten die ermee getekend zijn
    P_=[[tuple(map(int,c.split(','))) for c in l.split()] for l in open(f'{uit}/{naam}/paletten.pal')]; TRAAG=dict(val=1,glins=4,vlieg=8); L=[]; mis=[]
    for n,F in LEVEND.items():
        F=[tuple(v&0xF8 for v in c) for c in F]
        for f,c in enumerate(F):
            w=[(p,i) for p,q in enumerate(P_) for i,z in enumerate(q) if i and z==c]; w or mis.append((n,f))
            for p,i in w: L.append((p,i,[F[(f-s//TRAAG[n])%len(F)] for s in range(16)]))
    if not L: return
    print('  levende kleuren',len(L),'ontbreekt',mis or 'niets'); json.dump(L,open(f'{uit}/{naam}/levend.json','w'),default=int)
def groep(naam,leden,uit,defs,ks=None):
    import kruinwoud; gba.LEEFKLEUR.clear(); naam in kruinwoud.UIT7 and gba.LEEFKLEUR.update(kruinwoud.leefkleuren()); gba.PROEF=kruinwoud.PROEF.get(naam,0); gba.ZACHT.clear(); naam in kruinwoud.PROEF and kruinwoud.zacht(gba)
    ks=ks or [maak(n,defs[n]) for n in leden]; W=max(k.W for k in ks); H=sum(k.H for k in ks); g=np.zeros((H*P,W*P,4),np.uint8); b=g.copy(); ov=np.zeros((H,W),bool); ge=np.zeros((H,W),int); y=0
    for k in ks:
        g[y*P:(y+k.H)*P,:k.pw]=k.g.a; b[y*P:(y+k.H)*P,:k.pw]=k.b.a; ov[y:y+k.H,:k.W]=k.over; ge[y:y+k.H,:k.W]=k.geb[0]; k.y0=y
        if k.W<W: g[y*P:(y+k.H)*P,k.pw:]=np.tile(k.g.a[:32,:32],((k.H+1)//2,(W-k.W+1)//2,1))[:k.H*P,:(W-k.W)*P]
        y+=k.H
    r=gba.compileer(g,b,uit+'/'+naam,naam,ov,gedrag=ge); mp=np.fromfile(uit+'/'+naam+'/map.bin','<u2').reshape(H,W); beeld,_=gba.render(uit+'/'+naam); info={}
    for n,k in zip(leden,ks):
        m=mp[k.y0:k.y0+k.H,:k.W]; _,d,el=k.geb; (m|d.astype('<u2')<<10|el.astype('<u2')<<12).astype('<u2').tofile(f'{uit}/{n}.map'); rand=[]
        for i in range(4): c=np.bincount(m[i//2::2,i%2::2].ravel()); rand.append(int(c.argmax()))
        rc=getattr(k,'randc',None)
        if rc: ry=int(np.clip(rc[1]-k.a0,0,k.H-2))//2*2; rx=rc[0]//2*2; rand=[int(m[ry+i//2,rx+i%2])&1023 for i in range(4)]
        (np.array(rand,'<u2')|0x0C00).astype('<u2').tofile(f'{uit}/{n}.border'); z=bereik(k) if not hasattr(k,'nr7') else {(x,y) for x in range(k.W) for y in range(k.H)}; L=dict(k.uit,deur=[(x,y-1) for x,y in k.deuren]); los={a:[c for c in cs if c not in z] for a,cs in L.items()}; it=[c for c in k.items if c not in z]
        info[n]=dict(W=k.W,H=k.H,groep=naam,past=bool(r['past']),deuren=L['deur'],items=k.items,borden=k.borden,npc=k.npc,uit=k.uit,start=k.start,off=k.off,mens=k.mens,bedekt=bedekt(k),gebouwen=k.gebouwen,**(dict(richt=k.richt,naar=k.naar,bordnaar=k.bordnaar,ook=k.ook) if hasattr(k,'nr7') else {})); print(' ',n,k.W,'x',k.H,(k.W+15)*(k.H+14),'past',r['past'],'onbereikbaar',{a:c for a,c in los.items() if c and not(a=='deur' and len(c)==0)},'items',it)
        im=Image.fromarray(beeld[k.y0*P:(k.y0+k.H)*P,:k.pw]); im.save(f'{uit}/{n}.png')
    levend(naam,uit); json.dump(info,open(f'{uit}/{naam}.json','w'),default=int); return r
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); D=kaarten()
    import nieuw7; al=set()
    for g in sys.argv[2:] or GROEP:
        if g in DUNGEON:
            import dungeons; d=getattr(dungeons,g)().bouw(); ks=d.kaarten(); assert not dungeons.keur(d),g
            groep(g,[g]+[f'{g}_alt{i}' for i in range(len(ks)-1)],U,D,ks); j=json.load(open(f'{U}/{g}.json')); j={g:j[g]|dict(alles=sorted(d.alles),dungeon=dungeons.gegevens(d))}; json.dump(j,open(f'{U}/{g}.json','w'),default=int); continue
        if g not in PLEKVAN: groep(g,GROEP[g],U,D); continue
        p=PLEKVAN[g][0]                                         # alle delen van één plek tegelijk
        if p in al: continue
        al.add(p); print(p)
        for nm,k in zip(NAMEN[p],nieuw7.delen(p)): groep(nm,[nm],U,D,[k])
