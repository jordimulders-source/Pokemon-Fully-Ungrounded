#!/usr/bin/env python3
"""Variant B: Regicosmo overworld op de maat van de Regi's (model: gemini_r2.png, kleuren: af/regicosmo.png). Voor, achter, opzij; geen loopframes."""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
K='.#drRopbBicgGnsS'
PAL=[(152,208,160),(16,16,16),(120,36,36),(168,64,48),(220,96,68),(240,148,96),(248,192,152),(84,60,50),(120,90,74),(214,238,246),(120,216,212),(118,126,142),(200,200,204),(52,64,84),(206,182,136),(151,124,96)]
MARS='''.....ddddd.....
...ddppoRRdd...
..dppppoRRRRd..
.dpppppoRoRRRd.
.dppppooRRRRRd.
dppoppoRRRRRRr#
dpooooRRRRRRRr#
doooobbRRbbRrr#
dbbbbbbbbbbbbb#
doooooobbbbbbr#
.dooooooooRRr#.
.dooopooooRrr#.
..dooooooRrr#..
...##RRrrr##...
.....#####.....'''
IJS='''..gg..
.giic.
giiic#
giicc#
.gcc#.
..##..'''
SAT='''......Bb
..ooRGGb
.opoRGb.
.ooRGRb.
BoGGRr#.
bGGrr#..
.bb##...'''
STEEN='''..BB..
.BSBb.
BSBbb#
BBbSb#
bBbb#.
.###..'''
MAAN='''.ggg..
gGGGg.
gGgGg#
gGGGg#
.ggg#.
..##..'''
DONKER='''.gn...
ngggn.
nggnn#
nnnnn#
.####.'''
ZAND='''.s.S..
sssSS.
ssSsS#
SSSSS#
.####.'''
STIP={'voor':[(4,4,'i'),(8,4,'i'),(6,6,'i'),(3,9,'c'),(9,9,'c'),(5,11,'c'),(7,11,'c')],'opzij':[(2,4,'i'),(1,6,'i'),(1,9,'c'),(2,11,'c')],'achter':[]}
PLEK={'voor':[(MARS,7,0),(IJS,0,4),(SAT,23,3),(STEEN,0,11),(MAAN,24,11),(DONKER,8,17),(ZAND,16,17)],
 'achter':[(MARS,9,0),(IJS,25,4),(SAT,0,3),(STEEN,25,11),(MAAN,1,11),(DONKER,17,17),(ZAND,9,17)],
 'opzij':[(MARS,1,0),(DONKER,1,17),(ZAND,8,17),(SAT,5,4),(MAAN,6,11)]}
def frame(naam):
    I=Image.new('P',(32,32),0);I.putpalette([v for c in PAL for v in c]);b=max(x+len(g.split()[0]) for g,x,y in PLEK[naam]);ox=(33-b)//2
    def zet(g,x,y):
        for j,r in enumerate(g.split('\n')):
            for i,c in enumerate(r):
                if c!='.': I.putpixel((ox+x+i,y+7+j),K.index(c))
    for k,(g,x,y) in enumerate(PLEK[naam]):
        if naam=='opzij' and k>2:                                        # schouder en hand liggen op Mars: donkere rand eromheen
            for j,r in enumerate(g.split('\n')):
                for i,c in enumerate(r):
                    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                        q=(ox+x+i+a,y+7+j+b)
                        if c!='.' and q[1]<21 and I.getpixel(q): I.putpixel(q,K.index('d'))
        zet(g,x,y)
        if k==0:
            for dx,dy,c in STIP[naam]: zet(c,x+dx,y+dy)
    return I
if __name__=='__main__':
    os.makedirs(H+'r2',exist_ok=True);W=Image.new('P',(96,32),0);W.putpalette([v for c in PAL for v in c])
    for k,n in enumerate(('voor','achter','opzij')): W.paste(frame(n),(k*32,0))
    W.save(H+'r2/overworld.png')
