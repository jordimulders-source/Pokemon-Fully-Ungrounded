from PIL import Image
import numpy as np
m=Image.open('model/model.png').convert('RGB')
mc=m.crop((112,153,969,856))
s=Image.open('sprite_r2/sprite_r2.png').convert('RGBA')
sa=np.array(s); sa[np.array(Image.open('sprite_r2/sprite_r2.png'))==0]=[255,255,255,255]
s=Image.fromarray(sa).convert('RGB')
mm=mc.resize((54,44),Image.LANCZOS)
can=Image.new('RGB',(64,64),'white'); can.paste(mm,(5,19))
big_m=mc.resize((54*8,44*8),Image.LANCZOS); cm=Image.new('RGB',(512,512),'white'); cm.paste(big_m,(40,152))
W=Image.new('RGB',(512*2+16,512+150),'white')
W.paste(cm,(0,0)); W.paste(s.resize((512,512),Image.NEAREST),(528,0))
W.paste(can,(0,520)); W.paste(s,(70,520)); W.paste(can.resize((128,128),Image.NEAREST),(140,520)); W.paste(s.resize((128,128),Image.NEAREST),(280,520))
W.save('keuring_r2/vel_8x.png')
# overlay outline
sm=np.array(Image.open('sprite_r2/sprite_r2.png'))>0
mbig=np.array(mc.resize((54*8,44*8),Image.LANCZOS)).astype(int)
mask=np.abs(mbig-255).sum(2)>60
o=np.array(s.resize((512,512),Image.NEAREST))
full=np.zeros((512,512),bool); full[152:152+352,40:40+432]=mask
edge=full ^ (np.roll(full,1,0)&np.roll(full,-1,0)&np.roll(full,1,1)&np.roll(full,-1,1))
o[edge]=[0,255,0]
Image.fromarray(o.astype(np.uint8)).save('keuring_r2/overlay.png')
