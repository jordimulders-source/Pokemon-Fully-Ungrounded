"""Keurvel voor een iconengesprek: per soort front | icoon frame 1 | frame 2 (8x), onderaan 3x tussen echte iconen.
python3 gesprek_vel.py <uit.png> <front,icon.png> ..."""
import sys,glob,random
from PIL import Image
out=sys.argv[1]; items=[l.split(',') for l in sys.argv[2:]]
R='/home/user/Pokemon-Fully-Ungrounded/'
W=Image.new('RGBA',(3*266,len(items)*266+120),(200,220,200,255))
for r,(front,icon) in enumerate(items):
    f=Image.open(front).convert('RGBA').crop((0,0,64,64)).resize((256,256),0); W.alpha_composite(f,(0,r*266))
    i=Image.open(icon).convert('RGBA')
    for c in range(2): W.alpha_composite(i.crop((0,32*c,32,32*c+32)).resize((256,256),0),(266*(c+1),r*266))
# 1x/3x strook tussen echte iconen
real=[R+'graphics/pokemon/'+n+'/icon.png' for n in ['lapras','mudbray','alpaca','solrock','bronzor','pidgeotto','numel','carkol']]
real=[p for p in real if __import__('os').path.exists(p)]
strip=[Image.open(p).convert('RGBA').crop((0,0,32,32)) for p in real[:4]]+[Image.open(i).convert('RGBA').crop((0,0,32,32)) for _,i in items]+[Image.open(p).convert('RGBA').crop((0,0,32,32)) for p in real[4:]]
x=0
for s in strip: W.alpha_composite(s.resize((96,96),0),(x,len(items)*266+12)); x+=100
W.save(out)
