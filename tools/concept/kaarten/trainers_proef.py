"""Proef eigen trainers (front 64x64 + overworld 9 frames 16x32).
A Gids: hoofd-gezicht, vuist en benen van pokemon_ranger_m (Gen 3), eigen muts, poncho en kleuren.
B Marktvrouw: helemaal vanaf nul, zonder bron."""
import numpy as np, math
from PIL import Image
REPO=__file__.rsplit('/tools/',1)[0]+'/'
UIT=REPO+'docs/concept/sprites/trainers_proef/r2/'
BG=(115,197,164)
HEX='0123456789abcdef'
def sla(a,p,naam):
    i=Image.fromarray(a.astype(np.uint8),'P'); q=[c for k in p for c in k]; i.putpalette(q+[0]*(768-len(q))); i.info['transparency']=0; i.save(UIT+naam+'.png',transparency=0)
def zet(a,x,y,s):
    for k,c in enumerate(s):
        if c==' ': continue
        a[y,x+k]=0 if c=='.' else HEX.index(c)
def ip(pt,x): return np.interp(x,[p[0] for p in pt],[p[1] for p in pt])
def omlijn(a,mask,kl=15,):
    """alleen buitenste pixels van mask donker"""
    b=mask.copy(); H,W=a.shape
    for y,x in np.argwhere(mask):
        if any(not(0<=y+d<H and 0<=x+e<W) or not mask[y+d,x+e] for d,e in((1,0),(-1,0),(0,1),(0,-1))): a[y,x]=kl
# ---------------------------------------------------------------- A gids
PA=[BG,(246,205,172),(222,156,115),(180,115,82),(123,74,57),(57,32,41),(82,148,156),(49,98,115),(33,57,82),(230,222,197),(255,205,90),(230,106,82),(189,57,65),(115,33,57),(255,255,255),(16,16,24)]
def gids():
    a=np.array(Image.open(REPO+'graphics/trainers/front_pics/pokemon_ranger_m.png')).copy()
    a[:15,:]=0; a[15:16,23:29]=0
    # poncho
    top=[(17,32),(19,26),(22,24),(28,22),(37,22),(41,24),(44,29),(47,36),(49,41)]
    hem=[(17,39),(20,41),(25,44),(31,48),(36,46),(42,44),(47,43),(49,43)]
    M=np.zeros((64,64),bool)
    for x in range(17,50):
        t,h=int(round(ip(top,x))),int(round(ip(hem,x)))
        M[t:h+1,x]=True
    a[24:43,40:56]=0
    for y in range(42,51):
        for x in range(36,49):
            if a[y,x] in(1,2,3,4,5): a[y,x]=7 if x<43 else 8
    for y,x in np.argwhere(M):
        t,h=ip(top,x),ip(hem,x); d=h-y; v=(y-t)/(h-t+.01); u=(x-18)/30
        q=(x-33)/(y-13)                                     # plooien waaieren uit vanaf de hals
        k=11 if q<-.12 else 12 if q<.62 else 13
        for g,b,w,kk in((-.42,.45,1.3,12),(-.12,.3,1.6,13),(.16,.42,1.4,13),(.4,.3,1.7,13)):
            z=(q-g)*(y-13)
            if v>b and 0<=z<w*min(1,(v-b)*2.5+.35): k=kk
            elif v>b+.1 and -1.2<=z<0 and k==12: k=11
        if v>.93 and k==11: k=12
        r=int(round(d)); licht=k==11; don=k==13
        if r in(3,8): k=9 if not don else 10 if False else 3
        if 4<=r<=7:
            z=(x+[0,1,2,1][r-4])%4==0
            k=(9 if not don else 3) if z else (6 if licht else 7 if not don else 8)
        a[y,x]=k
    omlijn(a,M)
    # halsopening + sjaal
    zet(a,29,21,'fd999df'); zet(a,28,22,'fd9e999df'); zet(a,29,23,'f39993f'); zet(a,31,24,'fff')
    # muts
    R=[(33,2,'fff'),(32,3,'fa9af'),(32,4,'f9a3f'),(32,5,'df3fd'),(31,6,'dbbcdf'),(30,7,'dbbbccdf'),(29,8,'dbbbbcccdf'),(28,9,'dbbbbbcccddf'),
       (28,10,'d99e999993df'),(27,11,'d69669669678f'),(27,12,'d96696696773f'),(27,13,'d99e9999933df'),(26,14,'dbbbbbbccccdddf'),(26,15,'ddccccccccccdddf')]
    for x,y,s in R: zet(a,x,y,s)
    zet(a,26,16,'.44d'); a[16,26]=0
    for y,s in((16,'dbcdf'),(17,'dbcdf'),(18,'dbcdf'),(19,'db9df'),(20,'fdcf '),(21,' f9f '),(22,' f9f '),(23,' fbf '),(24,' fcf ')): zet(a,36,y,s)
    zet(a,40,14,'f.'); zet(a,40,15,'f..')
    return a
# ---------------------------------------------------------------- B marktvrouw, vanaf nul
PB=[BG,(246,205,172),(222,156,115),(180,115,82),(123,74,57),(49,32,49),(148,98,82),(98,57,57),(255,222,115),(230,164,65),(115,205,180),(57,148,148),(41,90,115),(238,106,131),(255,250,240),(16,16,24)]
def rij(a,y,l,r,f):
    for x in range(int(round(l)),int(round(r))+1): a[y,x]=f((x-l)/(r-l+.01),x)
def markt():
    a=np.zeros((64,64),np.uint8)
    # benen en schoenen
    for x0,dx in((26,0),(36,1)):
        for y in range(52,59): zet(a,x0+(y>55)*0,y,'f1123f' if y<56 else 'f1233f')
        zet(a,x0-2+dx,58,'ff1123f'); zet(a,x0-3+dx,59,'f667777f'); zet(a,x0-3+dx,60,'f777777f'); zet(a,x0-2+dx,61,'ffffff')
    # rok: bol, plooien
    S=np.zeros((64,64),bool)
    for y in range(36,55):
        t=(y-36)/18; b=7+13.5*math.sin(min(1,t*1.12)*math.pi/2)**.85
        l,r=32-b,32+b
        for x in range(64):
            if l<=x<=r:
                u=(x-32)/b; golf=2*math.cos(u*9.2)
                if y>52+golf*.8-(abs(u)**3)*3: continue
                S[y,x]=1; p=math.sin(math.asin(max(-1,min(1,u)))*6.2+.6)
                k=10 if p>.35 and u<.55 else 11 if p>-.55 else 12
                if u>.72 and k==11: k=12
                o=52+golf*.8-(abs(u)**3)*3-y
                if 3<=o<5: k=8 if k!=12 else 9
                if 7<=o<8: k=14 if k!=12 else 9
                a[y,x]=k
    omlijn(a,S)
    # romp met omslagdoek
    D=np.zeros((64,64),bool)
    for y in range(22,40):
        t=(y-22)/17; b=[6,8,9.5,10.5,11,11,11,10.5,10,9.5,9,8.6,8.2,8,7,5.5,3.8,1.6][y-22]; l,r=32-b,32+b
        for x in range(64):
            if l<=x<=r:
                D[y,x]=1; u=(x-32)/b; k=13 if u>.45 else 8 if u<-.1 else 9
                k=8 if u<.2 else 9
                rand=[1.5,2.6,4][min(2,int(t*4))]
                w=min(x-l,r-x)
                if (y+int(abs(x-32)*.7))%6 in(0,): k=13
                if (y+int(abs(x-32)*.7))%6==1: k=14 if u<.4 else 9
                if u>.72: k=9 if k!=13 else 6
                a[y,x]=k
    omlijn(a,D)
    zet(a,31,29,'faf'); zet(a,30,30,'fbacf'); zet(a,31,31,'fcf')          # broche
    # linkerarm (kijker): gestrekt met bal
    for x,y,s in((18,27,'ffff'),(15,28,'ffeeeeff'),(12,29,'fffeeeee9f'),(8,30,'fff1ff9eee99f'),(7,31,'f1112229999ff'),(7,32,'f2222333ffff'),(8,33,'ffffffff')): zet(a,x,y,s)
    for y,s in enumerate(('  fff  ',' feddf ','fdedddf','fddfddf','ffefeff','feefeef',' feeef ')): zet(a,4,23+y,s)
    zet(a,5,30,'fff11')
    # rechterarm: hand op de heup
    for x,y,s in((42,27,'fff'),(43,28,'eeff'),(43,29,'eee9f'),(43,30,'9eee9f'),(44,31,'9ee99f'),(45,32,'fee99f'),(46,33,'fe99f'),(45,34,'f999f'),(43,35,'ff999ff'),(41,36,'f1f99ff'),(40,37,'f122fff'),(40,38,'f2233f'),(41,39,'ffff')): zet(a,x,y,s)
    # hoofd: gezicht driekwart naar links
    F=[(26,11,'55555555555'),(25,12,'f55111555555f'),(25,13,'451111115555f'),(25,14,'4177111771255'),(25,15,'41ff111ff1235'),(25,16,'41ef111ef1235'),(25,17,'4dd11111dd235'),(26,18,'41131111235'),(26,19,'42117d112355'),(27,20,'4211122355'),(28,21,'44222234'),(30,22,'3333')]
    for x,y,s in F: zet(a,x,y,s)
    zet(a,24,17,'5'); zet(a,24,18,'f5'); zet(a,24,19,'f5'); zet(a,24,20,'ff5'); zet(a,37,17,'5f'); zet(a,37,18,'5f')
    for bx,y0 in((20,21),(36,19)):                      # vlechten: per lok een insnoering
        for k in range(17):
            s=['ff5cff',' f55cf',' f5c5f','  f5f '][k%4] if k<14 else [' fdddf',' f5c5f','  fff '][k-14]
            zet(a,bx+(2 if bx<30 and k<2 else 1 if bx<30 and k<4 else 0),y0+k,s)
    # bolhoed
    for x,y,s in((29,1,'ffffff'),(27,2,'ff6666677f'),(26,3,'f6666666777f'),(25,4,'f666666667777f'),(25,5,'f666666677777f'),(25,6,'f667777777777f'),(25,7,'fddddddddddddf'),(22,8,'fffd6dddddddddfff'),(21,9,'f66667777777777777f'),(21,10,'ff677777777777777ff'),(23,11,'fffffffffffffff')): zet(a,x,y,s)
    return a
# ---------------------------------------------------------------- overworlds
E16='.'*16
KA=dict(
 v=['.......aa.......','......a55a......','......a89a......','.....a8889a.....','....a888889a....','...a88888899a...','..a5656565656a..','..a6565656565a..','.a98d111111d89a.','.a9813f33f3189a.','..a922f11f229a..','..a9332222339a..','...5a433334a5...'],
 a=['.......aa.......','......a55a......','......a89a......','.....a8889a.....','....a888889a....','...a88888899a...','..a5656565656a..','..a6565656565a..','.a988888888999a.','.a988888889999a.','..a9999999999a..','..aadddddddda a..'.replace(' ','')[:16],'...5addddddda...'],
 z=['........aa......','.......a55a.....','......a889a.....','.....a88889a....','....a8888889a...','...a888888899a..','..a565656565 6a..'.replace(' ',''),'..a656565656 5a..'.replace(' ',''),'..a33d118899a...','..433f238899a...','..422f23a899a...','...433333a9a....','....4433345a....'],
 bv=['...5a844448a5...','...a88888889a...','..a8888888889a..','..a5656565656a..','.a888888888899a.','.a555555555556a.','.4a9999999999a4.'],
 ba=['...5a888889a5...','...a88888889a...','..a8888888889a..','..a5656565656a..','.a888888888899a.','.a555555555556a.','.4a9999999999a4.'],
 bz=['.....a4448a.....','....a888889a....','....a888889a....','...a56565656a...','...a888888899a..','...a555555556a..','...a99944999a...'],
 l=['...a777aa777a...','....ddd..ddd....'],lz=['....a77777a.....','....ddddd.......'],
 w1=['...a777aa77a....','....ddd.aaa.....','....ddd.........'],w2=['....a77aa777a...','.....aaa.ddd....','.........ddd....'],
 z1=['...a777a777a....','..dd77..a77dd...','..ddd.....dd....'],z2=['....a77777a.....','...d777a77dd....','...ddd...dd.....'])
KB=dict(
 v=[E16,'......aaaa......','.....a9889a.....','....a988899a....','....a9b9999a....','..aaabbbbbbaaa..','.a999999999999a.','..aaaaaaaaaaaa..','..dd11111111dd..','.d.d13f33f31d.d.','.dd422f11f224dd.','.dcd33222233dcd.','.dd.44333344.dd.'],
 a=[E16,'......aaaa......','.....a9889a.....','....a988899a....','....a999999a....','..aaabbbbbbaaa..','.a999999999999a.','..aaaaaaaaaaaa..','..dddddddddddd..','..dcdddddddccd..','..ddddddddddcd..','..ddcddddddcdd..','...ddddddddd....'],
 z=[E16,'......aaaa......','.....a8889a.....','....a889999a....','....abbb999a....','..aaabbbbbbaaa..','.a999999999999a.','..aaaaaaaaaaaa..','..433d11dddd....','..433f23dcdd....','..422f23dddd....','...433333dcd....','....443334dd....'],
 bv=['.dca75444457acd.','.dd7575555757dd.','.417755665577 14.'.replace(' ',''),'.42a77577577a24.','..7666666666 67..'.replace(' ',''),'.766e66e66e6667.','.7555555555555 7.'.replace(' ','')],
 ba=['...a7dcddcd7a...','..a75dc55cd57a..','.417755665577 14.'.replace(' ',''),'.42a77577577a24.','..7666666666 67..'.replace(' ',''),'.766e66e66e6667.','.7555555555555 7.'.replace(' ','')],
 bz=['.....a7577cd....','....a757577d....','....a742577a....','.....a4377a.....','....76666667....','...766e66e667...','...7555555557...'],
 l=['..7777777777 77..'.replace(' ',''),'....ddd..ddd....'],lz=['....77777777....','.....dddd.......'],
 w1=['..777777777777..','....d44d........','.....ddd........'],w2=['..777777777777..','........d44d....','........ddd.....'],
 z1=['....77777777....','...d44..d44d....','...ddd...ddd....'],z2=['....77777777....','.....d44dd......','.....dddd.......'])
OA=[BG,(255,213,180),(246,184,139),(205,131,98),(115,57,57),(238,230,205),(65,140,156),(41,65,98),(222,82,74),(164,41,65),(82,16,41),(139,82,57),(98,49,41),(41,24,32),(255,255,255),(8,8,16)]
OB=[BG,(255,213,180),(246,184,139),(205,131,98),(115,57,57),(255,222,115),(82,189,172),(41,98,115),(164,106,82),(106,57,57),(49,24,41),(238,106,131),(82,57,82),(41,24,41),(255,250,240),(8,8,16)]
def ow(K):
    fr=[]
    def f(h,b,l,dy=0):
        r=[E16]*(9+dy)+h+b+l; r=r+[E16]*(32-len(r)); r=r[:32]
        for s in r: assert len(s)==16,(s,len(s))
        g=np.zeros((32,16),np.uint8)
        for y,s in enumerate(r): zet(g,0,y,s)
        return g
    fr=[f(K['v'],K['bv'],K['l']),f(K['a'],K['ba'],K['l']),f(K['z'],K['bz'],K['lz']),
        f(K['v'],K['bv'][:-1],K['w1'],1),f(K['v'],K['bv'][:-1],K['w2'],1),f(K['a'],K['ba'][:-1],K['w1'],1),f(K['a'],K['ba'][:-1],K['w2'],1),f(K['z'],K['bz'][:-1],K['z1'],1),f(K['z'],K['bz'][:-1],K['z2'],1)]
    return np.hstack(fr)
if __name__=='__main__':
    sla(gids(),PA,'gids_front'); sla(markt(),PB,'marktvrouw_front'); sla(ow(KA),OA,'gids_overworld'); sla(ow(KB),OB,'marktvrouw_overworld')
