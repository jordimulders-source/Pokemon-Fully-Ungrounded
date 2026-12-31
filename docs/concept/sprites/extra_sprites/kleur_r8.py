#!/usr/bin/env python3
"""Ronde 8 in de tinten van de echte overworlds (Jordi, 31 dec: "zijn wel anders dan de overworlds?"). De vorm blijft; elke tint krijgt de tint van hetzelfde deel in de overworld,
en de omlijning wordt zoals daar: zacht waar het licht erop valt (lucht erboven), zwart aan de zijkant en onderkant. Slakoth: strepen van de buik naar de rug (die hangt onder), spleet tussen de poten open."""
import sys; sys.dont_write_bytecode=True
import numpy as np
from PIL import Image
from lees_r8 import N,lees
Z=(0,0,0)
MAP={
'slakoth_hangt_r3':dict(lijn=(35,24,20),zacht=(80,64,64),k={(232,215,195):(224,200,144),(186,159,130):(184,152,112),(104,68,43):(168,56,56),(234,125,145):(208,88,88),(240,229,211):(184,176,192),(172,138,107):(184,152,112)}),
'smeargle_schildert_r3':dict(lijn=(36,25,21),zacht=(96,88,72),k={(237,224,205):(216,216,184),(211,188,146):(184,184,136),(187,160,120):(160,152,104),(64,172,53):(72,176,64),(37,122,27):(40,112,40),(143,83,45):(112,96,32),(93,52,27):(64,56,48),(255,255,255):(216,216,184)}),
'flamigo_vliegt_r3':dict(lijn=(36,23,33),zacht=(98,40,52),k={(248,118,152):(250,120,154),(213,82,122):(189,84,112),(219,46,110):(189,84,112),(177,37,89):(142,68,92),(159,32,75):(98,40,52),(251,213,224):(251,242,244),(179,150,162):(151,143,151),(231,191,64):(255,219,99),(76,64,65):(77,66,69)}),
}
def om(n):
    im=Image.open(f'r8/{n}.png'); a=np.array(im); b=a.copy(); M=MAP[n]; H,W=a.shape[:2]; op=a[...,3]>0
    for o,z in M['k'].items(): b[(a[...,:3]==o).all(-1)&op,:3]=z
    L=(a[...,:3]==M['lijn']).all(-1)&op
    for y,x in zip(*np.nonzero(L)): b[y,x,:3]=M['zacht'] if y==0 or not op[y-1,x] else Z
    if 'slakoth' in n:
        wit=(a[...,:3]==255).all(-1); b[wit]=0
        for y in range(9,14):
            for x in range(16,24):
                if tuple(a[y,x,:3])==(104,68,43): b[y,x,:3]=(184,152,112)
        for x0 in (13,17,21):                                              # drie strepen dwars over de rug, zoals opzij in de overworld
            for y in range(H-1,-1,-1):
                if tuple(b[y,x0,:3]) in((184,152,112),(224,200,144)) and op[y,x0]:
                    for j in range(3): b[y-j,x0+(j==2),:3]=(112,64,56); b[y-j,x0+1,:3]=(112,64,56) if j<2 else b[y-j,x0+1,:3]
                    break
    r=Image.fromarray(b); r.save(f'r8/{n}_k.png'); return r
if __name__=='__main__':
    from vel_r6 import sp
    from r7.bijlagen import ow as OW
    from PIL import ImageDraw
    K=8; V=Image.new('RGB',(150*K,4*40*K),(150,170,140)); d=ImageDraw.Draw(V)
    for r,n in enumerate(N):
        lees(n,N[n]); s=n.split('_')[0]; A=Image.open(f'r8/{n}.png'); L=[('speler',sp),('Gemini',A)]+([('kleur van de overworld',om(n)),('in de game',OW(s,2 if s=='smeargle' else 4))] if n in MAP else [('Noibat in de game',OW('noibat',0))]); x=2
        for t,i in L: i=i.crop(i.getbbox()); q=i.convert('RGBA').resize((i.width*K,i.height*K),0); V.paste(q,(x*K,(r*40+38)*K-q.height),q); d.text((x*K,(r*40+38)*K),t,fill='black',font_size=12); x+=max(i.width,18)+4
    V.crop((0,0,138*K,V.height)).save('r8/vel.png')
