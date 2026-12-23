import sys,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'; R=D+'../../../../../graphics/trainers/front_pics/'
n=sys.argv[2:]; S=7
W=Image.new('RGB',(64*S*max(4,len(n)),64*S+64*2+20),(200,216,200))
for i,k in enumerate(n):
    a=Image.open(D+f'{k}_front_64_v1.png').convert('RGBA'); b=a.resize((64*S,64*S),0); W.paste(b,(i*64*S,0),b)
    b=a.resize((128,128),0); W.paste(b,(i*132+4,64*S+10),b)
for i,k in enumerate(['brendan','may','cooltrainer_m','leader_norman']):
    im=Image.open(R+k+'.png'); im.info['transparency']=0; b=im.convert('RGBA').resize((128,128),0); W.paste(b,((i+len(n))*132+40,64*S+10),b)
W.save(D+sys.argv[1])
