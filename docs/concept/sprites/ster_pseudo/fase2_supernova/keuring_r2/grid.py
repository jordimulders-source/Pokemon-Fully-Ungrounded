from PIL import Image, ImageDraw
import numpy as np
p=Image.open('sprite_r2/sprite_r2.png'); a=np.array(p)
s=p.convert('RGB'); sa=np.array(s); sa[a==0]=[255,255,255]
S=14
im=Image.fromarray(sa).crop((4,17,60,64)).resize((56*S,47*S),Image.NEAREST)
d=ImageDraw.Draw(im)
for i in range(57):
    d.line([(i*S,0),(i*S,47*S)],fill=(200,200,200) if (i+4)%5 else (0,160,255))
for j in range(48):
    d.line([(0,j*S),(56*S,j*S)],fill=(200,200,200) if (j+17)%5 else (0,160,255))
for i in range(0,56):
    if (i+4)%5==0: d.text((i*S+2,2),str(i+4),fill=(0,0,255))
for j in range(0,47):
    if (j+17)%5==0: d.text((2,j*S+2),str(j+17),fill=(0,0,255))
im.save('keuring_r2/grid14.png')
m=Image.open('model/model.png').convert('RGB').crop((112-16*1,153-16*2,969+16,856+16*1))
m.resize((56*S,47*S),Image.LANCZOS).save('keuring_r2/model_match.png')
