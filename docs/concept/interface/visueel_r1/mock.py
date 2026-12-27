import sys,os,math
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../..')); S=os.environ['SC']  # werkmap: eerst achter.py draaien, daarna mkdir $SC/uit
sys.path[:0]=[R+'/docs/concept/interface/r1',R+'/tools/grounded']
import maak as r, opening as o, numpy as np
from maak import T,tw,box,dark,light
from PIL import Image,ImageDraw
_c=r.code; r.code=lambda c:{',':0xB8,"'":0xB4,':':0xF0}.get(c) or _c(c)
W=(255,255,255); SD=(8,8,24); NV=(32,36,56); NL=(72,80,112)
K=R+'/docs/concept/kaarten/'
def kaart(f,x,y,w=240,h=160):
    i=Image.open(K+f+'.png').convert('RGB'); return i.resize((i.width//2,i.height//2),0).crop((x,y,x+w,y+h))
def spr(p,box_=None):
    i=Image.open(p); a=i.convert('RGBA'); q=np.array(i); b=np.array(a); b[q==0]=0; a=Image.fromarray(b); return a.crop(box_) if box_ else a
def loper(n,f,flip=False):
    s=spr(R+f'/docs/concept/sprites/protagonist/af/{n}_overworld.png',(f*16,0,f*16+16,32)); return s.transpose(0) if flip else s
def mon(n,f=0,k='anim_front'):
    i=Image.open(R+f'/graphics/pokemon/{n}/{k}.png'); L=open(R+f'/graphics/pokemon/{n}/normal.pal').read().split()[3:]
    p=np.array(L[:48],int).reshape(-1,3); q=np.array(i)[f*64:f*64+64,:64]; a=np.zeros((64,64,4),np.uint8); a[...,:3]=p[q%16]; a[...,3]=(q>0)*255; return Image.fromarray(a)
def put(im,s,x,y): im.paste(s,(int(x),int(y)),s)
def gif(n,fr,ms=50):
    fr=[f.resize((480,320),0) for f in fr]; pal=Image.new('RGB',(480,320*min(6,len(fr))))
    for k in range(min(6,len(fr))): pal.paste(fr[k*(len(fr)-1)//max(1,min(6,len(fr))-1)],(0,320*k))
    p=pal.quantize(255,dither=0); fr=[f.quantize(palette=p,dither=0) for f in fr]
    fr[0].save(f'{S}/uit/{n}.gif',save_all=True,append_images=fr[1:],duration=ms,loop=0,optimize=False); print(n,len(fr),os.path.getsize(f'{S}/uit/{n}.gif')//1024,'KB')
bgi=lambda n:Image.open(f'{S}/bg/{n}.png').convert('RGB').crop((0,0,240,112))
def gevecht(bg,vijand,eigen,dx=0):
    im=Image.new('RGB',(240,160),NV); im.paste(bgi(bg),(0,0)); put(im,mon(vijand),144+dx,12); put(im,mon(eigen,k='back'),40-dx,48); ImageDraw.Draw(im).rectangle([0,112,239,159],fill=NV); return im
A=lambda im:np.array(im.convert('RGB')).astype(int)
I=lambda a:Image.fromarray(np.clip(a,0,255).astype(np.uint8))
yy,xx=np.mgrid[0:160,0:240]

# ---- 6 overgangen
def blad(kl,rot,s=22):
    im=Image.new('RGBA',(64,64)); d=ImageDraw.Draw(im); pts=[]
    for t in range(-10,11): pts.append((32+t*s/10,32-(1-(t/10)**2)*s*.42))
    for t in range(10,-11,-1): pts.append((32+t*s/10,32+(1-(t/10)**2)*s*.42))
    d.polygon(pts,fill=kl[1]+(255,),outline=kl[2]+(255,)); d.polygon(pts[:21],fill=kl[0]+(255,)); d.line(pts[:21]+[pts[0]],fill=kl[2]+(255,)); d.line([(32-s,32),(32+s,32)],fill=kl[2]+(255,))
    for t in (-.5,0,.5): d.line([(32+t*s,32),(32+t*s+5,32+s*.25)],fill=kl[2]+(255,))
    return im.rotate(rot,0)
def overgang_jungle():
    base=kaart('proto7/jungleafdaling2',110,130); put(base,loper('m1',0),112,64)
    KL=[((132,196,72),(84,156,64),(24,68,52)),((96,172,72),(56,124,64),(20,56,48)),((176,212,84),(120,176,64),(36,84,48)),((64,136,72),(40,100,60),(16,44,44))]
    B=[[blad(k,a*30) for a in range(12)] for k in KL]; g=np.random.default_rng(3); L=[]
    cel=[(x,y) for x in range(-10,250,21) for y in range(-10,175,17)]; g.shuffle(cel)
    for i,(x,y) in enumerate(cel):
        L.append((x,y,6+(240-x)*.055+g.uniform(0,9),int(g.integers(4)),int(g.integers(12)),g.uniform(-1,1)))
    fr=[base]*6; eind=gevecht('jungle','moonkey','coathief')
    for f in range(46):
        im=base.copy() if f<34 else eind.copy()
        for x,y,t0,k,a,w in sorted(L,key=lambda q:q[2]):
            u=(f-t0)/8
            if f<30:
                if u<0: continue
                u=min(u,1); X=x+(1-u)**2*150; Y=y-(1-u)*60+math.sin(f*.5+w*3)*(1-u)*14; aa=int(a+(1-u)*9)%12
            else:
                v=max(0,f-32-(240-x)*.02)/8; X=x-v*v*230; Y=y+v*40*w; aa=int(a+v*8)%12
            put(im,B[k][aa],X-32+8,Y-32+8)
        fr.append(im)
    gif('6a_overgang_jungle',fr+[eind]*16)
def overgang_zout():
    base=Image.new('RGB',(240,160),(236,240,250)); src=kaart('proto4/sneeuwbergen',330,440); base=src; put(base,loper('m1',0),112,64)
    u=xx.astype(float)+300; v=yy.astype(float)+300; e,idn=o.voronoi(u,v,30.,8,30.*999); a=A(base); eind=A(gevecht('salt','cryomet','coathief')); dist=np.hypot(xx-120,yy-84)
    ids=np.unique(idn); fr=[base]*6; g=np.random.default_rng(1)
    for f in range(12):
        c=(e<2.2)&(dist<f*15+o.wn(160,256,16,5)[:,:240]*20-8); q=a.copy(); q[c]=(60,86,150); q[np.roll(c,1,0)&~c]=(255,255,255); s=[0,1,-1,0][f%4]; fr.append(I(np.roll(q,s,1)))
    vol=a.copy(); c=e<2.2; vol[c]=(60,86,150); fr+=[I(vol)]*2
    info=[(k,idn==k) for k in ids if (idn==k).any()]
    cent={k:(xx[m].mean(),yy[m].mean()) for k,m in info}; dl={k:math.hypot(cent[k][0]-120,cent[k][1]-84)*.07+g.uniform(0,4) for k,_ in info}
    for f in range(30):
        q=eind.copy()
        for k,m in info:
            t=max(0,f-dl[k]); dy=int(t*t*1.1); 
            if t<=0: q[m]=vol[m]; continue
            sc=1-t*.05
            if sc<.2 or dy>200: continue
            ys,xs=np.nonzero(m); cx,cy=cent[k]; Y=(cy+(ys-cy)*sc+dy).astype(int); X=(cx+(xs-cx)*sc).astype(int); ok=(Y<160)&(Y>=0)&(X>=0)&(X<240); q[Y[ok],X[ok]]=vol[ys[ok],xs[ok]]*(1-min(t*.04,.4))
        fr.append(I(q))
    gif('6b_overgang_zout',fr+[I(eind)]*16)
def overgang_wind():
    base=kaart('proto4/hoogvlakte',330,420); put(base,loper('m1',0),112,64); a=A(base); eind=A(gevecht('hoogvlakte','llamauler','coathief')); fr=[base]*6
    n=o.fbm(160,512,64,9); n=(n-n.min())/(n.max()-n.min()); K=np.array([(250,232,168),(230,202,128),(204,170,100),(170,132,82)])
    for f in range(44):
        rand=(f/18*340-60) if f<22 else 999; lin=((f-24)/18*340-60) if f>=24 else -999
        q=a if f<24 else eind; m=n[:,(xx[0]-f*14)%512]; hoek=xx-yy*.35+(m-.5)*90
        dicht=(hoek<rand)&(hoek>lin); uit=q.copy()
        d=np.clip((m*5+(o.BAYER[yy%4,xx%4]-.5)*.8),0,3.9).astype(int); uit[dicht]=K[d][dicht]
        pl=(o.BAYER[yy%4,xx%4]>.6)&(hoek<rand+30)&(hoek>lin-30)&~dicht; uit[pl]=K[1]; fr.append(I(uit))
    gif('6c_overgang_wind',fr+[I(eind)]*16)

# ---- 8 evolutie op de plek zelf
def evolutie():
    g0=A(bgi('hoogvlakte')); a,b=mon('palpaca'),mon('llamauler'); fr=[]; g=np.random.default_rng(2); vonk=[(g.uniform(40,200),g.uniform(0,40),g.uniform(.6,1.6),g.uniform(0,6)) for _ in range(46)]
    kl=np.array((255,120,72)); cx,cy=120,64
    def beeld(don,lichtb,spr_,sch,wit,t,flits=0,sterk=0):
        q=g0*(1-don)+np.array((34,14,40))*don*.75
        if lichtb>0:
            h=np.arctan2(yy[:112]-cy-20,xx[:112]-cx)+t*.03; ray=(np.sin(h*9)>.35)&(np.hypot(xx[:112]-cx,yy[:112]-cy-20)<lichtb*150)
            q=np.where(ray[...,None],q*.72+kl*.28,q); rr=((xx[:112]-cx)/52.)**2+((yy[:112]-100)/9.)**2; q=np.where((rr<1)[...,None],q*.4+kl*.6,q); q=np.where(((rr<1.25)&(rr>=1))[...,None],kl*.5+127,q)
        im=Image.new('RGB',(240,160),NV); im.paste(I(q),(0,0)); d=ImageDraw.Draw(im)
        if lichtb>0:
            for x,y,v,p in vonk:
                Y=108-((y+t*v*1.6)%100); X=x+math.sin(t*.12+p)*5; d.rectangle([X,Y,X+(v>1.1),Y+(v>1.1)],fill=(255,226,150) if v>1 else (255,150,90))
        s=spr_.resize((max(1,int(64*sch)),)*2,0)
        if wit>0:
            z=np.array(s).astype(float); z[...,:3]=z[...,:3]*(1-wit)+np.array((255,240,220))*wit; s=Image.fromarray(z.astype(np.uint8))
        put(im,s,cx-s.width//2,102-s.height)
        if flits>0: im=I(A(im)*(1-flits)+255*flits)
        d=ImageDraw.Draw(im); d.rectangle([0,112,239,159],fill=NV); d.line([0,112,239,112],fill=NL)
        return im
    def tekst(im,x,y=''): T(im,10,120,x,W,SD); T(im,10,136,y,W,SD); return im
    t=0
    for f in range(18): fr.append(tekst(beeld(0,0,a,1,0,t),'What?','Palpaca is evolving!'))
    for f in range(16): t+=1; u=f/15; fr.append(tekst(beeld(u*.8,u,a,1,u,t),'What?','Palpaca is evolving!'))
    for f in range(46):
        t+=1; per=max(2,9-f//6); w=(f//per)%2; p=abs(math.sin(math.pi*(f%per+.5)/per)); fr.append(beeld(.8,1,b if w else a,.72+.28*p,1,t))
    for u in(.4,.8,1,1): t+=1; fr.append(beeld(.8,1,b,1,1,t,u))
    for f in range(18): t+=1; u=1-f/17; fr.append(beeld(.8*u,u if u>.05 else 0,b,1,u*.8,t,u*.9))
    for f in range(30): fr.append(tekst(beeld(0,0,b,1,0,t),'Congratulations! Your Palpaca','evolved into Llamauler!'))
    gif('8_evolutie',fr,60)
    v=Image.new('RGB',(240*3+16,320+8)); 
    for i,k in enumerate((4,34,52,84,92,-1)): v.paste(fr[k],(i%3*248,i//3*168))
    v.save(S+'/uit/8_vel.png')

# ---- 9 dialoogvak
def dialoog():
    base=kaart('proto4/startstad',400,440); put(base,loper('m1',1),112,72); N=Image.open(R+'/docs/concept/sprites/trainers_sielo/hiker/af/overworld.png') if os.path.exists(R+'/docs/concept/sprites/trainers_sielo/hiker/af/overworld.png') else None
    put(base,loper('v1',0),112,46)
    L=['The cable car was my idea.','The hill was not.']
    def v1():
        im=base.copy(); d=ImageDraw.Draw(im); d.rectangle([0,117,239,159],fill=(24,27,43)); d.line([0,117,239,117],fill=(208,64,64)); d.line([0,118,239,118],fill=(120,40,56)); d.polygon([(0,103),(66,103),(54,117),(0,117)],fill=(208,64,64)); T(im,8,102,'Evaristo',W,(120,24,32)); T(im,12,123,L[0],W,SD); T(im,12,139,L[1],W,SD); d.polygon([(224,146),(232,146),(228,151)],fill=W); return im
    def v2():
        im=base.copy(); d=ImageDraw.Draw(im); box(d,6,114,233,155,(24,27,43),NL,3); box(d,14,106,74,120,(208,64,64),(120,24,32),2); T(im,20,105,'Evaristo',W,(120,24,32)); T(im,16,121,L[0],W,SD); T(im,16,137,L[1],W,SD); d.polygon([(219,143),(227,143),(223,148)],fill=W); return im
    def v3():
        im=base.copy(); d=ImageDraw.Draw(im); w=max(map(tw,L))+18; x0=120-w//2; box(d,x0,8,x0+w,45,(24,27,43),W,3); d.polygon([(114,45),(126,45),(120,52)],fill=(24,27,43)); d.line([(114,45),(120,52),(126,45)],fill=W); T(im,x0+9,11,L[0],W,SD); T(im,x0+9,27,L[1],W,SD); return im
    for k,f in enumerate((v1,v2,v3)): f().resize((960,640),0).save(f'{S}/uit/9_{"ABC"[k]}.png')
    return [v1(),v2(),v3()]

# ---- 3 titelkaart
def titel():
    base=kaart('proto4/hoogvlakte',330,420); g=np.random.default_rng(0); fr=[]; a=A(base); 
    t='Helado Heights'; base=kaart('proto4/sneeuwbergen',300,420)
    dbl=lambda s,c,sh:(lambda q:q.resize((q.width*2,q.height*2),0))(_t(s,c,sh))
    def _t(s,c,sh):
        q=Image.new('RGB',(240,160),(255,0,255)); T(q,1,0,s,c,sh); z=np.array(q); al=~(z==(255,0,255)).all(2); return Image.fromarray(np.dstack([z,al*255]).astype(np.uint8)).crop((0,0,tw(s)+3,16))
    g_=dbl(t,W,(48,84,152)); sub=None
    fl=[(g.uniform(0,240),g.uniform(0,160),g.uniform(.5,1.8),g.uniform(-.6,.6)) for _ in range(60)]
    for f in range(74):
        u=min(1,f/12) if f<56 else max(0,1-(f-56)/10); im=base.copy(); st=[1,3,4,3][f//5%4] if f<20 else 0
        put(im,loper('m1',st),112,64+max(0,20-f)*2); q=A(im); h=int(24*u)
        band=(yy>=62-h-6)&(yy<62+h-6); band=(yy>=20)&(yy<20+2*h); q=np.where(band[...,None],q*.38+np.array((22,44,98))*.62,q)
        for y in (20,20+2*h-1):
            if h>1: q[y]=(196,220,250)
        im=I(q); d=ImageDraw.Draw(im)
        for x,y,v,w in fl:
            Y=(y+f*v*2)%160; X=(x+f*w*2)%240; d.rectangle([X,Y,X+(v>1),Y+(v>1)],fill=W)
        if h>=20:
            n=max(0,min(g_.width,(f-10)*18)); put(im,g_.crop((0,0,n,32)),120-g_.width//2,28)
        fr.append(im)
    gif('3_plaatsnaam_eerste_keer',fr,60)

# ---- 4 lucht en weer per gebied
def lucht():
    fr=[]; b=kaart('proto4/hoogvlakte',330,420); put(b,loper('m1',0),112,64); a=A(b); n=o.fbm(256,256,64,21); n=(n-n.min())/(n.max()-n.min())
    for f in range(48):
        m=n[(yy+f*2)%256,(xx+f*5)%256]; sch=m+(o.BAYER[yy%4,xx%4]-.5)*.05>.56; q=np.where(sch[...,None],a*.74+np.array((20,30,70))*.10,a); fr.append(I(q))
    gif('4a_wolkenschaduw',fr,60)
    fr=[]; b=kaart('proto7/jungleafdaling2',110,130); put(b,loper('m1',0),112,64); a=A(b); g=np.random.default_rng(5); st=[(g.uniform(0,240),g.uniform(0,160),g.uniform(0,6)) for _ in range(26)]
    for f in range(48):
        q=a*.80; s=(xx+yy*.62); L=np.zeros((160,240))
        for k,(c,w) in enumerate(((60,16),(118,26),(196,14),(262,30))): L=np.maximum(L,(abs(s-c)<w/2)*(.20+.07*math.sin(f*2*math.pi/48+k*1.7)))
        q=q+np.array((255,244,170))*L[...,None]; im=I(q); d=ImageDraw.Draw(im)
        for x,y,p in st:
            X=(x+math.sin(f*2*math.pi/48+p)*6)%240; Y=(y+math.cos(f*2*math.pi/48+p)*5)%160
            if L[int(Y)%160,int(X)%240]>0: d.point([X,Y],fill=(255,255,220))
        fr.append(im)
    gif('4b_lichtbundels',fr,60)
    fr=[]; b=kaart('proto4/hoogvlakte',330,260); put(b,loper('m1',0),112,64); a=A(b)*np.array((1.04,.97,.86))
    for f in range(32):
        q=a.copy()
        for y in range(160): q[y]=np.roll(a[y],int(round(1.3*math.sin(y*.32+f*2*math.pi/16)*(1-y/220))),0)
        fr.append(I(q))
    gif('4c_hitte',fr,60)

# ---- 5 reageren, met wat er al ligt
def reageren():
    b=kaart('proto4/sneeuwbergen',300,100); b=kaart('proto4/sneeuwbergen',300,420); fr=[]; W_=spr(R+'/graphics/pokemon/wingull/overworld.png'); vogels=[(150,6),(168,20),(186,4),(206,14)]
    def vog(k,f): 
        i=4+f//2%2; return W_.crop((i*32,0,i*32+32,32))
    for f in range(70):
        im=b.copy(); d=ImageDraw.Draw(im); x=-10+f*2; 
        for k in range(0,x-4,8): d.ellipse([k,39+(k//8%2)*3,k+3,41+(k//8%2)*3],fill=(176,196,226)); d.line([k,39+(k//8%2)*3,k+3,39+(k//8%2)*3],fill=(140,164,206))
        for k,(vx,vy) in enumerate(vogels):
            t=f-22-k*2
            if t<0: put(im,vog(k,0) if 0 else W_.crop((4*32,0,5*32,32)),vx,vy)
            else: put(im,vog(k,t).transpose(0),vx+t*4,vy-t*t*.12-t*1.5)
        put(im,loper('m1',[7,2,8,2][f//4%4],True),x,10); fr.append(im)
    gif('5_voetstappen_en_vogels',fr,50)
# ---- 7 surfen op bestaande overworlds
def surf():
    v=Image.new('RGB',(240*3+16,160)); z=['lapras','wailmer','gyarados']
    for k,n in enumerate(z):
        p=R+f'/graphics/pokemon/{n}/overworld.png'
        if not os.path.exists(p): print('geen',n); continue
        im=kaart('proto7/zeeroute',430,280); s=spr(p); w=s.height; fig=loper('m1',2).crop((0,0,16,24)); q=s.crop((4*w,0,5*w,w)); put(im,q,120-w//2,96-w); put(im,fig,113,96-w+(w//2-24 if w==32 else 4)); v.paste(im,(k*248,0))
    v.save(S+'/uit/7_surf.png')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
