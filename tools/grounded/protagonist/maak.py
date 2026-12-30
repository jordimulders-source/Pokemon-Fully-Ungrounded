"""Zet de negen protagonisten (docs/concept/sprites/protagonist/af) klaar voor de ROM: graphics/protagonist/<naam>/.
front, back = de goedgekeurde sprites, onveranderd; walk = idem, met de armen van drie personages hersteld; run = zie ledematen.py.
wide.png = PLAATSHOUDERS (32x32) voor standen die nog niet getekend zijn, samengesteld uit de goedgekeurde overworld:
  0-2 staan (voor, achter, opzij), 3-5 surfen, 6-8 duiken, 9-20 vissen, 21-25 field move (hengel, Poké Ball en plek van de handen uit de oude Emerald-vellen).
icon.png = hoofd voor de wereldkaart. Gebruik: python3 tools/grounded/protagonist/maak.py [voorbeeld.png]"""
import os, sys
from PIL import Image
import ledematen
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'); A=R+'/docs/concept/sprites/protagonist/af/'
N=dict(mads='m1',eduardo='m2',juninho='m3',carlos='m4',kylie='v1',donna='v2',selena='v3',ophelie='v4',xzoyc='alien')
HENGEL=os.path.join(os.path.dirname(os.path.abspath(__file__)),'hengel.png')
# per visframe: richting (0 voor, 1 achter, 2 opzij), midden x, onderkant y, vak met de hengel
VIS=[(2,17,31,(24,5,32,14)),(2,23,31,(27,4,31,12)),(2,22,32,(4,10,16,23)),(2,24,31,(3,20,17,25)),
(1,15,26,(20,18,22,31)),(1,15,32,(20,17,25,30)),(1,15,29,(21,6,25,16)),(1,16,31,(15,3,17,12)),
(0,17,29,(10,2,12,17)),(0,16,31,(7,9,11,22)),(0,17,23,(8,20,12,30)),(0,16,23,(15,21,17,32))]
HAND=[(10,22),(19,25),(14,21),(17,23),(20,17),None,None,None,(9,17),(8,22),(11,18),(15,20)]
BAL={3:(4,17,11,24),4:(3,16,10,23)}
VELD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'veldmove.png')
def pal(im): p=(im.getpalette()+[0]*48)[:48]; return [tuple(p[i:i+3]) for i in range(0,48,3)]
def nieuw(w,h,p):
    i=Image.new('P',(w,h),0); i.putpalette(sum(map(list,p),[])); return i
def dichtst(c,p): return min(range(1,16),key=lambda k:sum((a-b)**2 for a,b in zip(c,p[k])))
def leg(dst,src,x,y,rij=32):
    for yy in range(rij):
        for xx in range(src.width):
            v=src.getpixel((xx,yy))
            if v and 0<=x+xx<dst.width and 0<=y+yy<dst.height: dst.putpixel((x+xx,y+yy),v)
def bewaar(im,p): im.save(p,bits=4)
def main():
    h=Image.open(HENGEL); hp=pal(h); vm=Image.open(VELD); vp=pal(vm); blob=Image.open(R+'/graphics/field_effects/pics/surf_blob.png'); alle=[]
    for naam,b in N.items():
        D=f'{R}/graphics/protagonist/{naam}/'; os.makedirs(D,exist_ok=True)
        for s,d in (('overworld','walk'),('front','front'),('rug','back')):
            i=Image.open(f'{A}{b}_{s}.png'); j=nieuw(*i.size,pal(i)); j.putdata(i.get_flattened_data()); bewaar(j,D+d+'.png')
        w=ledematen.lopen(naam,Image.open(D+'walk.png')); bewaar(w,D+'walk.png'); bewaar(ledematen.rennen(naam,w),D+'run.png'); p=pal(w); f=[w.crop((k*16,0,k*16+16,32)) for k in range(3)]
        onder=max(y for y in range(32) for x in range(16) if f[0].getpixel((x,y)))+1
        V=nieuw(26*32,32,p); vak=[nieuw(32,32,p) for _ in range(26)]; zwart=dichtst((0,0,0),p)
        for k in range(3):
            leg(vak[k],f[k],8,0)
            leg(vak[3+k],f[k],8,2,onder-3)                  # surfen: benen verdwijnen in de blob
            for y in range(32):                              # duiken: donkere vorm onder de figuur
                for x in range(32):
                    if blob.getpixel((k*32+x,y)) and y>=6: vak[6+k].putpixel((x,y-6),zwart)
            leg(vak[6+k],f[k],8,-3,onder-4)
        for k,(r,cx,voet,(x0,y0,x1,y1)) in enumerate(VIS):
            q=vak[9+k]; g=f[r] if HAND[k] is None else ledematen.zonder_arm(naam,f[r],r==2,k in(8,9,10,11),k in(4,11)); leg(q,g,min(cx-8,16),voet-onder)
            for y in range(y0,y1):
                for x in range(x0,x1):
                    v=h.getpixel((k*32+x,y))
                    if v: q.putpixel((x,y),dichtst(hp[v],p))
            if HAND[k]: ledematen.vuistje(naam,q,*HAND[k])
        for k in range(5):
            q=vak[21+k]
            if k<3: leg(q,f[0],8,0); continue
            leg(q,ledematen.zonder_arm(naam,f[0],False),8,0); x0,y0,x1,y1=BAL[k]
            for y in range(y0,y1):
                for x in range(x0,x1):
                    v=vm.getpixel((k*32+x,y))
                    if v: q.putpixel((x,y),dichtst(vp[v],p))
            ledematen.vuistje(naam,q,x1-1,y1-3)
        for k,q in enumerate(vak): V.paste(q,(k*32,0))
        bewaar(V,D+'wide.png'); alle.append(V)
        boven=min(y for y in range(32) for x in range(16) if f[0].getpixel((x,y)))
        ic=nieuw(16,16,p); leg(ic,f[0].crop((0,boven,16,boven+13)),0,2,13); bewaar(ic,D+'icon.png')
        lucht=[tuple(int(c*m+t) for c,m,t in zip(k,(.35,.45,.6),(8,16,48))) for k in p]  # onder water: blauw
        open(D+'underwater.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in lucht))
    if len(sys.argv)>1:
        U=Image.new('RGB',(26*32,9*34),(115,197,164))
        for k,v in enumerate(alle):
            m=v.convert('L'); m.putdata([255 if t else 0 for t in v.get_flattened_data()]); U.paste(v.convert('RGB'),(0,k*34),m)
        U.resize((U.width*2,U.height*2),0).save(sys.argv[1])
main()
