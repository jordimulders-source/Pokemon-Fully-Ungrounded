"""Sombrero r4: kijkhoek en bouw van ronde 2 / de Bug Catcher (hoed schuin van boven), kleuren en schaduw uit het palet van ronde 1. A = een band, B = extra zwarte band op de bol. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/protagonist/ow/'; G='graphics/object_events/pics/people/'
i=Image.open(D+'m2_overworld_r1.png'); R1=np.array(i)[:,:48]; pal=i.getpalette()[:48]
HOED=["......9999......","....f922229f....","..9f32322323f9..",".f2f33222232f2f.","f22e33222233e22f","f323ee3333ee323f",".f322eeeeee223f.",".ff9323223239ff."]
KOP=[[".eae5efeefe5eae.","..eaa5f55f5aae..",".ffea555555aeff.","...fedaaaadef..."],
     [".fefeeeeeeeefef.","..feeefeefeeef..","..ffefeeeefeff..","...fffefeefff..."],
     ["..d5efeeeefeef..","..d55f55e5eeeff.","...da5555aeeff..","....ddaaaeefeff."]]
LIJF=[["..d882ddddc88d..",".d8cd828888dc8d.",".d5cd263226dd5d.","..dddc88cc2239..","...f4444449239..","...f44bffb499...","...f56affa65f...","....fff..fff...."],
      ["..d888ffff288d..",".d8cd888228dc8d.",".d5dd823888dc5d.","..922388cccddd..","..9329444444f...","...994bffb44f...","...f6aaffaa6f...","....fff..fff...."],
      [".....dddd8ff....","....d8888dcd....","....d6d88dcd9...","....d8d55dd229..",".....b4dd4339...",".....f444bf.....","....f5655af.....",".....fffff......"]]
LIJF[2][3]="....d8d55d229..."
def maak(b):
    S=np.zeros((32,48),int); h=list(HOED)
    if b: h[1]="....f9eeee9f...."; h[2]="..9fe322223ef9.."
    for k in range(3): S[11:31,k*16:k*16+16]=[[0 if c=='.' else int(c,16) for c in l] for l in h+KOP[k]+LIJF[k]]
    return S
def beeld(a,p): q=np.array((p+[0]*48)[:48]).reshape(-1,3); q[0]=(150,200,140); return q[a].astype('uint8')
def off(n): o=Image.open(G+n); return beeld(np.array(o)[:,:48],o.getpalette())
r2=np.load(D+'m2_r2_raster.npy').astype('uint8').copy(); r2[r2.min(2)>240]=(150,200,140); V=[('Brendan (Emerald)',off('brendan/walking.png')),('Bug Catcher (Emerald)',off('bug_catcher.png')),('Ronde 2 (Gemini)',r2),('Ronde 3 (verkeerde kijkhoek)',beeld(np.array(Image.open(D+'m2_stil_r3.png')),pal))]
for b,n in enumerate('ab'):
    S=maak(b); o=Image.fromarray(S.astype('uint8'),'P'); o.putpalette(pal); o.save(D+f'm2_stil_r4{n}.png',bits=4); V.append((f'Ronde 4{n.upper()}: '+('extra zwarte band' if b else 'een band'),beeld(S,pal)))
s=9; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(2*(3*17*s+20),3*(23*s+34)),(150,200,140)); d=ImageDraw.Draw(W)
for j,(t,v) in enumerate(V):
    x=10+j%2*(3*17*s+20); y=j//2*(23*s+34); d.text((x,y+4),t,font=f,fill=(0,0,0))
    for k in range(3): W.paste(Image.fromarray(v[9:32,k*16:k*16+16]).resize((16*s,23*s),0),(x+k*17*s,y+28))
W.save(D+'vel_m2_r4.png')
