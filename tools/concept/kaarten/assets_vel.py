"""Controlevel: elk verschillend object van La Caltura, links zoals getekend, rechts zoals het na de GBA-omzetting op de kaart staat.
Gebruik: python3 assets_vel.py <map met kaal_rand/midden/bodem.png> <uitmap>   ->  assets_1.png .. en assets.txt (nummer, naam, plek)"""
import sys,os
uit=sys.argv[1:]; sys.argv=['lacaltura.py','/tmp/x']
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lacaltura.py')).read().split("if __name__=='__main__':")[0]
exec(compile(src,'lacaltura.py','exec'))
from PIL import ImageDraw
IN,UIT=uit; os.makedirs(UIT,exist_ok=True)
L,h=plan(); _i=veld.Kaart.__init__
def init(s,*a,**k): _i(s,*a,**k); s.zijwand=s.vastrots=True; s.voet=8; s.kab=C(s.pw,s.ph); s.kabien=[]; s.rots=np.zeros((s.ph,s.pw),bool)
veld.Kaart.__init__=init; k=gebied(S,'lacaltura'); zien={}      # links dezelfde kleurenset als op de kaart, anders lijkt elk kleurverschil een fout
for vb,x,y,o,sc in sorted(k.ob,key=lambda t:-t[3].w*t[3].h):
    for nm,(a,b),(c,d) in zip(('rand','midden','bodem'),S['deel'],S['breed']):
        if a*P<=y and y+o.h<=b*P and c*P<=x and x+o.w<=d*P: zien.setdefault((nm,o.w,o.h,o.a.tobytes()),(nm,x-c*P,y-a*P,o))
kaal={n:Image.open(f'{IN}/kaal_{n}.png').convert('RGB') for n in ('rand','midden','bodem')}; lijst=list(zien.values()); Z=4; vel=[]; txt=[]
W=1600; im=Image.new('RGB',(W,1500),(224,200,120)); dr=ImageDraw.Draw(im); X=Y=8; rij=0
for i,(nm,x,y,o) in enumerate(lijst,1):
    w=(o.w*2+12)*Z+10; hh=(o.h+8)*Z+16
    if X+w>W: X=8; Y+=rij+8; rij=0
    if Y+hh>1500: vel.append(im); im=Image.new('RGB',(W,1500),(224,200,120)); dr=ImageDraw.Draw(im); X=Y=8; rij=0
    dr.text((X,Y),f'{i} {nm}',fill=(0,0,0)); q_=o.a.copy(); kleurset.vast(q_,True); a=Image.fromarray(q_.astype('uint8'),'RGBA').resize((o.w*Z,o.h*Z),0); im.paste(a,(X,Y+14),a)
    im.paste(kaal[nm].crop((x-2,y-2,x+o.w+2,y+o.h+2)).resize(((o.w+4)*Z,(o.h+4)*Z),0),(X+(o.w+4)*Z,Y+14)); X+=w+8; rij=max(rij,hh); txt.append(f'{i} {nm} {o.w}x{o.h} op {x//16},{y//16} {getattr(o,"merk","")}')
vel.append(im)
for i,q in enumerate(vel,1): q.save(f'{UIT}/assets_{i}.png')
open(f'{UIT}/assets.txt','w').write('\n'.join(txt)); print(len(lijst),'objecten,',len(vel),'vellen')
