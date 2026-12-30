#!/usr/bin/env python3
"""Variant B: Regiaqua overworld op de maat van de Regi's (31x24 in een vak van 32), naar gemini_r2.png. Zeven stippen zoals de front: 1 - 4 - 2.
Schrijft r2/overworld.png (96x32: voor, achter, opzij; geen loopframes, hij loopt niet rond) en r2/overworld_normal.pal."""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
K='.#dmlwoO'; PAL=[(152,208,160),(16,16,24),(16,64,100),(22,98,128),(60,156,174),(150,214,220),(24,236,210),(18,172,162)]   # O = stip in de schaduw, zoals bij Regirock, Regice en Registeel (Jordi, 31 dec); kleuren van af/regiaqua.png
VOOR='''#############
##llmmmmmmmllll##
#lwmdddddddddddmll#
#lwmdddddddddddddmlm#
#mlwwmdddddddddmlllm#
#mmlwwwwlllllllllmmd#
#dmmmmmmmmmmmmmmmmdd#
#mllmmmmmmommmmmmddm#
#mllmmmmmmmmmmdddm#
#mmmmOmomomOmmdd#
#dmmmmmmmmmmdd#
#ddmmOmmmOmmmd#
#lldddddddmm#
#mlllmmmmddd#
#dmmmmmmmmmd#
#dddmmmmdd#
#lmdddddddml#
#lllmmmdddmm#
##mllmmmd##
#ddmmmdd#
#dmmmd#
#mmd#
#dmd#
###'''.split()
ACHTER=[r.replace('o','m').replace('O','m') for r in VOOR]; ACHTER[9]='#dddddmmmmmmmmdd#'; ACHTER[11]='#mmmmmmmdddmmd#'
HAND='''....#...
...#l#..
..#lm#..
..#lmm#.
.#llmmd#
.#lwwmd#
.#wlmmm#
#lmmmmm#
#lmmmmd#
#mlmdml#
#m#ml#l#
#m#ml##.
.#.##...'''.split()
OPZIJ='''........########....
.....###lllllllm##..
...##llmdddddmmlmm#.
.#wmdddddddddllmmml#
#mwmmdddddmlllmmmlm#
#mlwwwlllllmmmmmlld#
#mmmmmmmmmmmmmllddm#
#ommmmmmmmlllldddmm#
#mmmmmmmmmdddddmmm#.
#Omommmmmmmmmmmmdd#.
#mmmmmmmmmmmmmdddm#.
.#Ommmmmmmmmmdddmd#.
.#mmmmmmmmmmmmmmd#..
..#mmmmmmmmmmdddd#..
..#llmmmmmmmdddm#...
...#mmmmmmmmdmm#....
...#dddmmmmmmmdm#...
...#llmmmmmmmddm#...
....#mmdddddddd#....
.....#ddmmmmmd#.....
......##ddddd#......
........#dmd#.......
........#mmd#.......
.........###........'''.split()
OH='''....##.
...#wl#
..#wll#
.#wwlm#
#wlllm#
#wwlmm#
#mllmm#
#mmmml#
#mlmmm#
#m#mlm#
#m#mm#.
.#.##..'''.split()
def zet(im,rs,x,y):
    for j,r in enumerate(rs):
        for i,c in enumerate(r):
            if c!='.': im.putpixel((x+i,y+j),K.index(c))
def frame(soort,op):
    im=Image.new('P',(32,32),0); Y=6
    if soort=='opzij': zet(im,OPZIJ,6,Y); zet(im,OH,9,Y+10-op); return im
    for j,r in enumerate(VOOR if soort=='voor' else ACHTER): assert len(r)%2; zet(im,[r],16-len(r)//2,Y+j)
    zet(im,HAND,1,Y+8-op); zet(im,[r[::-1].replace('w','l') for r in HAND],24,Y+8-op); return im
if __name__=='__main__':
    W=Image.new('P',(96,32),0); W.putpalette([v for c in PAL+[(0,0,0)]*8 for v in c]+[0]*720)
    for k,s in enumerate(('voor','achter','opzij')): W.paste(frame(s,0),(k*32,0))
    os.makedirs(H+'r2',exist_ok=True); W.save(H+'r2/overworld.png')
    open(H+'r2/overworld_normal.pal','w').write('JASC-PAL\n0100\n16\n'+''.join('%d %d %d\n'%c for c in PAL+[(0,0,0)]*8))
