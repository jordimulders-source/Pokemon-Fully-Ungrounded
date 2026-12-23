"""Alien, rugzak en vissershoedje r2: Gemini-model (lees_r2.py) op het echte raster, loopframes op de pasjes van Boy 3, Mom/Boy 3 en Bug Catcher. Ogen mensen: 1x2 zwart, voor kolom 6 en 9, opzij kolom 5. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'; H=B+'af/'
AK=["......ffff......","....ffeeeeff....","...fe8cceeeff...","...f8cceeeeff...","..fecceeeeefff.."]; AO=["...ffffffffff...","....ffffffff...."]
AV=["...d9ffffff9d...","..dd99477499dd..","..a2d949949d2a..",".a9bfd5599dfb9a.",".a225a9999df22a.","..a525abbb1faa..","...aa1bffb1bf...","...f255ff552f...","....fff..fff...."]
AR=["...d9ffffff9d...","..d999ddd9dd9d..","..a2d999d99d2a..",".a9b9999444db9a.",".a2d4449dd5a22a.","..aadddbbb525a..","...fb1bffb1aa...","...f255ff552f...","....fff..fff...."]
AZ=[".....ffffff.....",".....d9dd9d.....","....ddd22d9d....","....d9ab9ddd....","....d9a22ad4d...",".....fbaabdd....",".....fb1bbf.....","....f2555ff.....",".....fffff......"]
OA=(["..fe111ee111ff..","..fe1b1ee1b1ff..","..fe111ee111ff.."],["..fe11eeeeefff..","..feb1eeeeffff..","..fe11eeeeffff.."])
OB=(["..fe11eeee11ff..","..f1bb1ee1bb1f..","..fe11eeee11ff.."],["..fe1eeeeeefff..","..f1b1eeeeffff..","..fe1eeeeeffff.."])
AW=["..feeeeeeefff...","..feeeeeeeffff..","..ffeeeeefffff.."]; AW[0]="..feeeeeeefff..."[:13]+"f.."
al=lambda o:[AK+o[0]+AO+AV,AK+AW+AO+AR,AK+o[1]+AO+AZ]
AP=[["..a29ffffff9d...","..a9d9477499d...","..fbdd499499d...","...d95599db92a..","...a25999d22aa..","...a52abbb1aa...","....fabbbbf.....","....f255f.......",".....fff........"],
 ["...d9ffffff92a..","...d9947749d9a..","...d994994ddbf..","..a29bd5599d9...","..aa225a9999d...","...aa25bbb1bf...",".....fbbb1bf....",".......f552f....","........fff....."],
 ["..a29ffffff9d...","..a9999ddd9dd...","..fbd999d999d...","...d999944db9a..","...d4449dd522a..","...addbbb522a...","....fbbbb1f.....","....f255f.......",".....fff........"],
 ["...d9ffffff92a..","...dd9ddd9999a..","...d999d999dbf..","..a9bd9994449...","..a2d4449d52a...","...aadbbb525a...",".....f1bbbbf....",".......f552f....","........fff....."],
 [".....ffffff.....",".....d9dd9d.....","....d9d99d9d....","....a2b99ddd....","....a229d9d4d...","...f2bbbbb1dd...","...f55bbbbb52f..","....ff...f25f...","..........ff...."],
 [".....ffffff.....",".....d9dd9d.....","....d9d99d9d....","....d99b2add....","....d9922ad4d...","...f2bb1bbbdd...","...f52bbbb55f...","....f52f..ff....",".....ff........."]]
RS=[[".....eeeeee.....","....ecceccce....","...eacceeccce...","..eccaeaaeaace..","..eece4444ecee..","..ececc44ccece..",".c4e86666668e4c.",".c4e84f66f48e4c.","..c384f66f483e..","...c88444488ece.","....8c8888c8eee.","...a93caac39a...","..a375a11a573a..",".c35b3a22a3b53c.","ca5a33aaaa33a5ac",".ccd539b9935dcc.","...db999999bd...","...d999bb999d...","....f11ff11f....",".....ff..ff....."],
 [".....eeeeee.....","....ecccccce....","...eaccccccae...","..ecaacccccace..","..eccaacacacce..","..ecccccccccce..",".c4ececcccece4c.",".c4eeceffecee4c.","..cfeefccfeefc..","...5ffccccff5...","....afeccefa....","...a99ffff99a...","..a35b9999b53a..",".c35ad3333da53c.","ca5a5d9999d5a5ac",".ccdbd5335dbdcc.","...d99dddd99d...","...d999bb999d...","....f12ff21f....",".....ff..ff....."],
 ["......eeeee.....","....eeccccce....","...ecccccccce...","..ececcccccaae..","..eeaecaccaace..","...cccecceccce..","...c648eececee..","...c6f4e4eceece.","..c46f448ceecce.","...c8448cceecee.","....cc8855.eee..",".....a3bbbb.....","....a5999b9b....","....a3b33a9b....","....a3a35a93d...","....a5caacb9d...",".....d9cc9dd....",".....d999d......",".....f12df......",".....fffff......"]]
RP=[["..ca93caac39a...",".c3375a11a573a..","..a5b3a22a3b5a..","...d33aaaa33ac..","...d539b993aac..","...db99999bcc...","....d99bddd.....",".....f11f.......","......ff........"],
 ["...a93caac39ac..","..a375a11a5733c.","..a5b3a22a3b5a..","..ca33aaaa33d...","..cac39b9935d...","...ccb99999bd...",".....dddb99d....",".......f11f.....","........ff......"],
 ["..ca99ffff99a...",".c335b9999b53a..","..a5ad3333da5a..","...a5d9999d5ac..","...dbd5335dbac..","...d99dddd9cc...","....d99bddd.....",".....f12f.......","......ff........"],
 ["...a99ffff99ac..","..a35b9999b533c.","..a5ad3333da5a..","..ca5d9999d5a...","..cabd5335dbd...","...cc9dddd99d...",".....dddb99d....",".......f21f.....","........ff......"],
 [".....a3bbbb.....","....a5999b9b....","....a3b33a9b....","....aaa35a93d...","....cca35cb9d...","...f1d99999dd...","...f11d9999d1f..","....ff...f11f...","..........ff...."],
 [".....a3bbbb.....","....a5999b9b....","....a3b33a9b....","....a33aaa93d...","....a53acab9d...","...f1d99999dd...","...f11d99991f...","....f12f..ff....",".....ff........."]]
HK=["......eeee......","....ee2222ee....","..ee42222224ee..",".e2e44222244e2e.","e22544444444522e","e22454444445422e","e42225555552224e",".f422222222224f."]
HS=[HK+["..fe42222224ef..",".ee6d6f66f6d6ee.",".ede65f55f56ede.","..a98b5555b98a..",".b688abbbb8c86b.",".b56a8a66a9cb5b.","..bf99a66a8c99c.","...74a2442ac99c.","...742277224cc..","...7227..7227...","...f5df..fd5f...","....ff....ff...."],
 HK+["..ff42222224ff..",".edeeffffffeede.","..fdeddeededef..","..a8eeeddeee9a..",".b689c8ee98a86b.",".b5c9c88988a65b.","..c99c988899fb..","..c99caaaaa47...","...cc22772227...","...7227..7227...","...f65f..f56f...","....ff....ff...."],
 HK+["..fb42222224ff..","..b66f6bfffeede.","...b5f5565eedde.","....b5555eedde..","....abbaa8eee...","....a8a88aca....","....b9a55a99c...",".....aa55a99c...",".....72bb2cc....",".....72227......",".....f5d5f......","......fff......."]]
HP=[[".b598b5555b98a..",".b588abbbb8c8a..","..a8a8a66a9c5b..","...f99a66a8c5b..","...74a2442ac99c.","...f72227224cc..","....722277f.....","....f5df........",".....ff........."],
 ["..a98b5555b985b.","..a88abbbb8c85b.","..b5a8a66a9c8a..","..b599a66a8c99c.","...74a2442ac99c.","....42277222cc..",".....f772227....","........fd5f....",".........ff....."],
 [".b58eeeddeee9a..",".b589c8ee98a8a..","..c99c88988a5b..","..c99c98889f5b..","..c99caaaaa4b...","...cc2277227f...","....722277f.....","....f56f........",".....ff........."],
 ["..a8eeeddeee85b.","..a89c8ee98a85b.","..c99c88988a8a..","..c99c988899f...","..c99caaaaa47...","...cc72227227...",".....f772227....","........f65f....",".........ff....."],
 ["....b5555eedde..","....abbaa8eee...","....a8a88aca....","....b5aa8a99c...","...b5aaaaa99c...","...f5722222cc...","...f5d72227d5f..","....ff...f5df...","..........ff...."],
 ["....b5555eedde..","....abbaa8eee...","....a8a88aca....","....a98a5599c...","....aaab5b99c...","...f5722222cc...","...f5d722275f...","....f5df..ff....",".....ff........."]]
BG=(136,192,112); num=lambda L:np.array([[0 if c=='.' else int(c,16) for c in l] for l in L],'uint8')
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(n); return beeld(np.array(x)[:,:144],x.getpalette())
def bouw(k,stil,pas,uit):
    for L in stil+pas: assert all(len(l)==16 for l in L),(k,[(l,len(l)) for l in L if len(l)!=16])
    if k=='m4': stil=[L[:8]+[l.replace('5','3') for l in L[8:]] for L in stil]; pas=[[l.replace('5','3') for l in L] for L in pas] # huid los van de hoedschaduw
    U=[]
    for L in stil: m=np.zeros((32,16),'uint8'); m[31-len(L):31]=num(L); U.append(m)
    for j,L in enumerate(pas): m=np.zeros((32,16),'uint8'); m[1:23]=U[j//2][:22]; m[23:]=num(L); U.append(m)
    S=np.hstack(U); pal=Image.open(D+k+'_stil_r2.png').getpalette()[:48]
    if k=='m4': pal[9:12]=[int(v) for v in np.median(np.load(D+'m4_r2_raster.npy')[22:24,6:9].reshape(-1,3),0)]; print('huid',pal[9:12])
    if k=='v2': pal[12:15]=[0xab,0x58,0x36]; pal[24:27]=[0x86,0x3d,0x2b]; pal[18:21]=[0xc8,0x73,0x48] # huid, schaduw (model), licht
    o=Image.fromarray(S,'P'); o.putpalette(pal); o.save(D+uit,bits=4); return beeld(S,pal)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
def model(k):
    R=np.load(D+k+'_r2_raster.npy'); return R
def toon(L,nm,s=7,X=150):
    h=24*s+6; fr=[]
    for t in range(4):
        W=Image.new('RGB',(4*17*s+X,len(L)*h),BG); d=ImageDraw.Draw(W)
        for j,(n,v0) in enumerate(L):
            d.text((8,j*h+80),n,font=f,fill=(0,0,0))
            for q,z in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
                v=v0[8:32,z[t]*16:z[t]*16+16]; v=v[:,::-1] if q==3 else v; W.paste(Image.fromarray(v).resize((16*s,24*s),0),(X+q*17*s,j*h))
        fr.append(W)
    fr[0].save(D+nm+'_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
    W=Image.new('RGB',(X+9*17*s,len(L)*h),BG); d=ImageDraw.Draw(W)
    for j,(n,v) in enumerate(L):
        d.text((8,j*h+80),n,font=f,fill=(0,0,0))
        for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
    W.save(D+nm+'_frames.png')
br=('Brendan',off(G+'brendan/walking.png'))
A=bouw('alien',al(OA),AP,'alien_overworld_r2a.png'); A2=bouw('alien',al(OB),AP,'alien_overworld_r2b.png')
R=bouw('v2',RS,RP,'v2_overworld_r3.png'); M=bouw('m4',HS,HP,'m4_overworld_r2.png')
toon([br,('Rugzak',R),('Vissershoedje',M),('Alien A',A),('Alien B',A2)],'ronde2')
# groot: stilstaand, model naast sprite
s=12; W=Image.new('RGB',(4*52*s//1,2*(24*s+26)),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate((('Rugzak: model',model('v2')),('Vissershoedje: model',model('m4')),('Alien: model',model('alien')),(None,None),('Rugzak',R),('Vissershoedje',M),('Alien A',A),('Alien B',A2))):
    if n is None: continue
    x,y=(j%4)*52*s+10,(j//4)*(24*s+26); d.text((x,y+4),n,font=f,fill=(0,0,0)); W.paste(Image.fromarray(v[8:32,:48]).resize((48*s,24*s),0),(x,y+26))
W.save(D+'ronde2_stil.png')
# ogen van alle zeven naast elkaar
s=9; L=[('Sombrero',off(B+'af/m2_overworld.png')),('Gele muts',off(B+'af/m3_overworld.png')),('Blonde man',off(D+'m1_overworld_r2.png')),('Blonde vrouw',off(D+'v1_overworld_r2.png')),('Rugzak',R),('Vissershoedje',M),('Alien A',A),('Alien B',A2)]
W=Image.new('RGB',(4*(35*s),2*(24*s+30)),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(L):
    x,y=(j%4)*35*s+8,(j//4)*(24*s+30); d.text((x,y+4),n,font=f,fill=(0,0,0))
    for q,z in enumerate((0,2)): W.paste(Image.fromarray(v[8:32,z*16:z*16+16]).resize((16*s,24*s),0),(x+q*17*s,y+28))
W.save(D+'ogen_alle.png')
# gezicht rugzak: model, vlak, nieuw, met gele muts en Brendan als maatstaf
s=14; L=[('Model',model('v2')),('Oud (r2)',off(D+'v2_overworld_r2.png')),('Nieuw (r3)',R),('Brendan',br[1])]; W=Image.new('RGB',(4*(33*s+12),24*s+30),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(L):
    d.text((j*(33*s+12)+8,5),n,font=f,fill=(0,0,0))
    for q,z in enumerate((0,2)): W.paste(Image.fromarray(v[8:32,z*16:z*16+16]).resize((16*s,24*s),0),(j*(33*s+12)+q*(16*s+4)+4,28))
W.save(D+'rugzak_gezicht.png')
