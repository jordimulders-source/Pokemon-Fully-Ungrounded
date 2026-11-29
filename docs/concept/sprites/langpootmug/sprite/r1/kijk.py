import numpy as np, sys; from PIL import Image
from palet import rgb
S=np.load(sys.argv[1])
a=rgb(S[12:64,4:60],8,bg=(240,240,236))
m=Image.open('../../model/model.png').convert('RGB').crop((405,40,1030,720))
m=m.resize((int(m.width*a.height/m.height),a.height),Image.LANCZOS)
W=Image.new('RGB',(a.width+m.width+10,a.height),(255,255,255)); W.paste(a,(0,0)); W.paste(m,(a.width+10,0)); W.save(sys.argv[2])
