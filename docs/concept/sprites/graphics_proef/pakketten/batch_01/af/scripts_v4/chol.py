import numpy as np; from PIL import Image
S='/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/baa723ca-9a59-57cb-a7fa-8bc38c6c4272/scratchpad/v4'
a3=np.load(S+'/raw_v3.npy'); a4=np.load(S+'/raw_v4.npy'); o=a3.copy(); D=set([1,9])
log=[]
# 1) rode hoedband uit v4 (rij 10, x33-39), zelfde raster, uitgelijnd op hoed/oor (dx=dy=0)
for x in range(33,40): o[10,x]=a4[10,x]
log.append('band %s'%list(a4[10,33:40]))
# 2) v3-haar/vlecht langs de nek (rij 13-25): run {1,9} vanaf links; aangrenzende bruine 5 meenemen
hair=np.zeros_like(a3,bool)
for y in range(13,26):
    xs=np.where(a3[y]>0)[0]; x=xs[0]
    if a3[y,x] not in D:  # rij 25: cape-omlijning/trim links, haar begint later
        x=33
    while a3[y,x] in D: hair[y,x]=True; x+=1
    if a3[y,x]==5 and y in (15,16,17): hair[y,x]=True
# 3) vlecht-staart over de cape (rij 27-31)
for y,x0,x1 in [(27,33,35),(28,33,34),(29,33,34),(30,33,35),(31,34,36)]: hair[y,x0:x1+1]=True
# 4) v4-vlecht: run {1,9} vanaf links, rij 12-26
br=np.zeros_like(a4,bool)
for y in range(12,27):
    xs=np.where(a4[y]>0)[0]; x=xs[0]
    if y==26: x=29
    while a4[y,x] in D and x<34: br[y,x]=True; x+=1
log.append('v4-vlecht %d px, v3-vlecht %d px'%(br.sum(),hair.sum()))
# vul v3-vlecht: nekdeel (rij 13-25) met de v4-nekpixels op dezelfde plek, staart met de capekleur links ernaast
for y,x in zip(*np.where(hair)):
    if y<=25: o[y,x]=a4[y,x]
    else: o[y,x]=o[y,x-1] if not hair[y,x-1] else o[y,x-1]
for y in range(27,32):
    for x in range(30,40):
        if hair[y,x]: o[y,x]=o[y,x-1]
o[br]=a4[br]
np.save(S+'/chol_o.npy',o); print(log)
fr=Image.open('../../../../llamauler_lijn/fase3/af/cholucha.png'); pal=list(fr.getpalette()[:48]); pal[0:3]=[255,255,255]
for n,arr in [('v3',a3),('v4',a4),('new',o)]:
    im=Image.fromarray(arr.astype('uint8'),'P'); im.putpalette(pal); im.convert('RGB').resize((63*8,63*8),0).save(S+'/c_%s.png'%n)
V=Image.new('RGB',(3*504+40,504),'white')
for i,n in enumerate(['v3','new','v4']): V.paste(Image.open(S+'/c_%s.png'%n),(i*524,0))
V.save(S+'/c_cmp.png')
