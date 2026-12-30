import numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/baa723ca-9a59-57cb-a7fa-8bc38c6c4272/scratchpad/v4'
a3=np.load(S+'/raw_v3.npy'); a4=np.load(S+'/raw_v4.npy'); o=a3.copy(); D={1,9}
o[10,33:40]=a4[10,33:40]                         # rode hoedband v4
hair=np.zeros_like(a3,bool)                       # v3-vlecht
for y in range(13,26):
    x=26+np.where(a3[y,26:]>0)[0][0]
    if a3[y,x] not in D or y==25: x=33
    while a3[y,x] in D: hair[y,x]=True; x+=1
    if a3[y,x]==5 and y in (15,16,17): hair[y,x]=True
for y,x0,x1 in [(27,33,35),(28,33,34),(29,33,34),(30,33,35),(31,34,36)]: hair[y,x0:x1+1]=True
runs={}                                           # v4-vlecht per rij
for y in range(12,27):
    x=26+np.where(a4[y,26:]>0)[0][0]
    if y==26: x=29
    r=[]
    while a4[y,x] in D and x<34: r.append(x); x+=1
    runs[y]=r
# 1) v3-vlecht weg: nek met de v4-nekpixels op dezelfde plek, staart met capekleur links
for y,x in zip(*np.where(hair)):
    if y<=25: o[y,x]=a4[y,x] if a4[y,x] not in D or x>=34 else 4
for y in range(27,32):
    for x in range(30,40):
        if hair[y,x]: o[y,x]=o[y,x-1]
# 2) vlecht 2 (zijkant): v4-vlecht 2 px naar links/achter; rechterkolom valt achter de nek (bij runs > 3 px)
for y,r in runs.items():
    if y==26: continue
    keep=r[:-1] if len(r)>3 else r
    for x in r: o[y,x]=4 if y>12 else 1
    if y>12:
        for x in r[1:]: o[y,x]=3
    for x in keep: o[y,x-2]=a4[y,x]
    e=keep[-1]-1
    if y>12: o[y,e]=4
# 3) vlecht 1: dezelfde v4-vlechtpixels 8 px naar rechts, op de nek achter de kaak, tot op de cape
for y,r in runs.items():
    if y<13: continue
    for x in r:
        if x+8<=40 or y>16: o[y,x+8]=a4[y,x]
o[25,30:33]=a3[25,30:33]  # cape-omlijning/trim onder vlecht 2 terug
np.save(S+'/chol_o2.npy',o)
fr=Image.open('../../../../llamauler_lijn/fase3/af/cholucha.png'); pal=list(fr.getpalette()[:48]); pal[0:3]=[255,255,255]
def r(arr,z=8):
    im=Image.fromarray(arr.astype('uint8'),'P'); im.putpalette(pal); return im.convert('RGB').resize((arr.shape[1]*z,arr.shape[0]*z),0)
V=Image.new('RGB',(3*504+40,504),'white')
for i,arr in enumerate([a3,o,a4]): V.paste(r(arr),(i*524,0))
V.save(S+'/c_cmp2.png')
c=r(o[0:34,20:50],16); c.save(S+'/c_zoom2.png')
