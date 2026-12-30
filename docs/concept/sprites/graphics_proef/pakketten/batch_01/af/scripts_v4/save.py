import numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/baa723ca-9a59-57cb-a7fa-8bc38c6c4272/scratchpad/v4'; SP='../../../../'
FR={'cholucha':'llamauler_lijn/fase3/af/cholucha.png','nocticue':'nocticue/af/nocticue.png'}
RAND={'cholucha':{(34,21):1,(34,22):1},   # open oorrand dicht (zelfde als v3)
 'nocticue':{(33,29):13,(34,31):13,(34,32):13,(35,35):13,(18,24):3,(16,25):3,(48,44):3}}  # crème gezichtsrand -> eigen bruine selout; lichte paars op rand -> selout 3
def rgb(a,pal):
    p=list(pal); p[0:3]=[255,255,255]; im=Image.fromarray(a.astype('uint8'),'P'); im.putpalette(p); return im.convert('RGB')
C=256; G=12; rows=[]
for s,f in FR.items():
    fr=Image.open(SP+f); pal=fr.getpalette()[:48]; front=np.array(fr)[:64]
    o=np.load(S+'/fin_%s.npy'%s)
    for (x,y),v in RAND[s].items(): o[y,x]=v
    assert o.shape==(64,64) and (o[63]>0).any() and not (set(np.unique(o))-set(np.unique(front)))
    im=Image.fromarray(o.astype('uint8'),'P'); im.putpalette(pal); im.save('%s_rug_v4.png'%s,transparency=0)
    rgb(o,pal).resize((512,512),0).save('%s_rug_v4_8x.png'%s)
    v3=np.array(Image.open('%s_rug_v3.png'%s))
    rows.append([rgb(front,pal),rgb(v3,pal),rgb(o,pal)])
V=Image.new('RGB',(3*C+2*G,2*C+G),(255,255,255))
for i,r in enumerate(rows):
    for j,im in enumerate(r): V.paste(im.resize((C,C),0),(j*(C+G),i*(C+G)))
V.save('vel_v4.png'); V.resize((V.width*2,V.height*2),0).save(S+'/vel_v4_8x.png')
