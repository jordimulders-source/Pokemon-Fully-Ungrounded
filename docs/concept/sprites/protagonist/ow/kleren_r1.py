"""Kleren in hele vlakken (Jordi, 30 dec, over blonde man D: "De achterkant van de pet is alleen bij A goed bij de pet, verder lijken ze goed"): blonde man = D met kraag en schouders achter van A; sombrero, vissershoedje, rugzak, vlechten en baret op dezelfde manier, naar hun eigen front en rug. Alleen rijen onder het hoofd, omtrek gelijk. Versies van ervoor: ow/voor_kleren/. Uit de repo-root."""
import numpy as np, os, shutil, importlib.util
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; V=D+'voor_kleren/'; os.makedirs(V,exist_ok=True)
N=dict(m1='Blonde man',m2='Sombrero',m4='Vissershoedje',v2='Rugzak',v3='Vlechten',v4='Baret')
for k in N:
    if not os.path.exists(V+k+'.png'): shutil.copy(B+f'af/{k}_overworld.png',V+k+'.png')
E={'m2':{0:{23:"..d888dddd888d..",24:".d8cd888882dc8d.",25:".d5cd226622dd5d.",26:"..dddccccc2239.."},
 1:{25:".d5dd822888dc5d.",26:"..9222cccccddd.."},2:{25:"....d8888dcd9..."},
 3:{24:".d5c88dddd8cd...",25:"..dc888888c8d...",26:"...dc2662d55d...",27:"...fdccccda5d9.."},
 4:{24:"...dc8dddd88c5d.",25:"...d8c888888cd..",26:"...d55d2662239..",27:"...d5adccc2239.."},
 5:{26:"..9222288cd55d..",27:"..9322ccccda5d.."},6:{26:"..d55d82288cd...",27:"..d5ad22cccdf..."},
 7:{25:"....d88888cd....",26:"....d88d55dd9..."}},
'm4':{0:{22:"..a88b3333b88a..",23:".b688abbbb8986b.",24:".b3a88a66a89c3b.",25:"..bf88a66a8899c.",26:"...74222244c99c."},
 1:{23:".b68988ee888a6b.",24:".b3c98889988a3b.",25:"..c99c888888fb.."},2:{24:"....a8888aca....",25:"....b8a33a99c..."},
 3:{23:".b388b3333b88a..",24:".b388abbbb898a..",25:"..a888a66a893b..",26:"...f88a66a893b..",27:"...74222244c99c."},
 4:{23:"..a88b3333b883b.",24:"..a88abbbb8983b.",25:"..b388a66a898a..",26:"..b388a66a8899c.",27:"...74222244c99c."},
 5:{24:".b38988ee88a8a..",25:"..c99888998a3b..",26:"..c99c88888f3b.."},6:{24:"..a8988ee88a83b.",25:"..c99888998a8a..",26:"..c99c888888f..."},
 7:{25:"....a8888aca....",26:"....b3888a99c..."},8:{25:"....a8888aca....",26:"....a88a3399c..."}},
'v2':{0:{23:"..a339a11a933a..",24:".c3393a22a3933c.",26:".ccd55999955dcc."},1:{23:"..a33b9999b33a..",24:".c33ad3333da33c.",26:".ccdbd3333dbdcc."},2:{23:"....a3999b9b...."},
 3:{24:".c3339a11a933a..",25:"..a393a22a393a..",27:"...d5599995aac.."},4:{24:"..a339a11a9333c.",25:"..a393a22a393a..",27:"..caa5999955d..."},
 5:{24:".c333b9999b33a..",25:"..a3ad3333da3a.."},6:{24:"..a33b9999b333c.",25:"..a3ad3333da3a.."},7:{24:"....a3999b9b...."},8:{24:"....a3999b9b...."}},
'v3':{0:{22:"ef.8222dd2228.fe",23:"..822236632228..",24:".82282211228228.",25:"d688caa66aa5586d",27:"...c447cc744c...",28:"...c447cc744c..."},
 1:{21:"f5f8223333228f5f",22:"ef.8222222228.fe",23:"..822222222228..",24:".82283333338228."},2:{23:"....82222228....",24:"....8228328.....",25:".....883388c...."},
 3:{23:"ef.8222dd2228.fe",24:"..822236632228..",25:"..d62211228228..",29:"...c447cc7cf...."},4:{23:"ef.8222dd2228.fe",24:"..822236632228..",25:"..82282211226d.."},
 5:{22:"f5f8223333228f5f",23:"ef.8222222228.fe",24:"..822222222228..",25:"..d622333338228."},6:{22:"f5f8223333228f5f",23:"ef.8222222228.fe",24:"..822222222228..",25:".822833333226d.."},
 7:{24:"....82222228....",25:"....82228228...."},8:{24:"....82222228....",25:"....82282228...."}},
'v4':{0:{22:"..dbe8811d8ebd..",23:"...e886ca688e...",24:"..e8c88a888c8e..",25:".911ecacccce119.",26:".92f7777777ad29.",27:"..9fbbbbbbbdf9.."},
 1:{24:"..e88cccacc88e..",25:".913eccccace319.",26:".92d77777777f29.",27:"..9fbbbbbbbbf9.."},2:{27:"....d777bbd....."},
 3:{23:"..dbe8811d8ebd..",24:"...e886ca688e...",25:"..e8c88a888c8e..",26:"..911ecaccce19..",27:"..92f77777d129..",28:"...9fbbbbbbf9..."},
 4:{23:"..dbe8811d8ebd..",24:"...e886ca688e...",25:"..e8c88a888c8e..",26:"..91ecaccce119..",27:"..921d77777f29..",28:"...9fbbbbbbf9..."},
 5:{25:"..e88cccacc88e..",26:"..913ecccace39..",27:"..92d777777329..",28:"...9fbbbbbbf9..."},6:{25:"..e88cccacc88e..",26:"..93ecccace319..",27:"..923777777f29..",28:"...9fbbbbbbf9..."},
 7:{28:"....d777bbbd...."},8:{28:"....d777bbbd...."}}}
r=lambda l:np.array([0 if c=='.' else int(c,16) for c in l])
sp=importlib.util.spec_from_file_location('m',D+'meet_emerald.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
for k in N:
    if k=='m1':
        i=Image.open(D+'m1_overworld_r4d.png'); A=np.array(i); O=np.array(Image.open(D+'m1_overworld_r3a.png'))
        for f,y in ((1,22),(5,23),(6,23)): A[y:y+2,f*16:f*16+16]=O[y:y+2,f*16:f*16+16]
    else:
        i=Image.open(V+k+'.png'); A=np.array(i)
        for f,T in E[k].items():
            for y,l in T.items():
                z=A[y,f*16:f*16+16]; assert len(l)==16 and ((r(l)>0)==(z>0)).all(),(k,f,y,l); z[:]=r(l)
    o=Image.fromarray(A,'P'); o.putpalette(i.getpalette()[:48]); o.save(B+f'af/{k}_overworld.png',bits=4)
    a,b=m.meet(V+k+'.png'),m.meet(B+f'af/{k}_overworld.png'); print('%-14s los %d -> %d, lijf %d -> %d'%(N[k],a[0],b[0],a[1],b[1]))
BG=(136,192,112); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); s=5; h=24*s+6; X=175
def off(n): x=Image.open(n); q=np.array((x.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[np.array(x)[:,:144]].astype('uint8')
R=[(N[k]+t,off(q)) for k in N for t,q in ((' voor',V+k+'.png'),(' nu',B+f'af/{k}_overworld.png'))]
W=Image.new('RGB',(X+9*17*s,len(R)*h),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(R):
    d.text((6,j*h+55),n,font=f,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'kleren_voor_na.png'); fr=[]
for t in range(4):
    W=Image.new('RGB',(9*17*s,3*h),BG)
    for j,k in enumerate(('m1','m2','m3','m4','v1','v2','v3','v4','alien')):
        v0=off(B+'af/'+k+'_overworld.png')
        for z,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8))): W.paste(Image.fromarray(v0[8:32,q[t]*16:q[t]*16+16]).resize((16*s,24*s),0),(j*17*s,z*h))
    fr.append(W)
fr[0].save(D+'alle_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
