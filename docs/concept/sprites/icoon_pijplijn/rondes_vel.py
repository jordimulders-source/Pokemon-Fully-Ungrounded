import json,sys,os,glob
from PIL import Image, ImageDraw
R='/home/user/Pokemon-Fully-Ungrounded/'
rows=json.load(open(sys.argv[2]))  # [[label, cfgpath]]
Z=4; cw=32*Z+8
W=Image.new('RGBA',(150+4*cw, len(rows)*(32*Z+24)),(200,220,200,255)); d=ImageDraw.Draw(W)
for r,(lab,cfg) in enumerate(rows):
    c=json.load(open(R+cfg)); y=r*(32*Z+24)
    W.alpha_composite(Image.open(R+c['model']).convert('RGBA').crop((0,0,64,64)).resize((128,128),0),(4,y+20))
    d.text((4,y+4),lab,fill=(0,0,0,255))
    k=open(R+c['uit']+'/KEUZE.txt').read().split('\n')[0].split()[2:4]
    for i,f in enumerate(['f00','f01','f10','f11']):
        p=R+c['uit']+'/'+f+'/icon.png'
        if not os.path.exists(p): continue
        im=Image.open(p).convert('RGBA').crop((0,0,32,32))
        x=150+i*cw; W.alpha_composite(im.resize((32*Z,32*Z),0),(x,y+20))
        d.text((x,y+4),f+(' *' if f==f'f{k[0][-1]}{k[1][-1]}' else ''),fill=(0,0,0,255))
W.save(sys.argv[1])
