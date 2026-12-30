# Stap 1 (correctie Jordi): verre vleugel terug in vleugeltinten zoals r3; alleen de smalle linker voelspriet
# (die het model vóór de verre vleugel toont) in kop-/spriettinten. Silhouet ongewijzigd.
import numpy as np; from PIL import Image
R5=np.array(Image.open('../r5/langpootmug.png')); R3=np.array(Image.open('../r3/langpootmug.png'))
G=np.load('../r3/groepen.npy'); A=R5.copy(); log={}
ZW,W3,H1,H3,W1,W2=1,2,7,9,10,11
def zet(n,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[n]=log.get(n,0)+1
# 1a. groep W (verre vleugel + oude spriet) terug naar r3 (zelfde paletindexen; alleen idx 2 is sinds r4 donkerder)
for y,x in zip(*np.where(G=='W')): zet('1a verre vleugel = r3',y,x,R3[y,x])
# 1b. voelspriet: per rij lijn H3 | kern H1 | zwarte rand (bestaande silhouetrand, = schaduwkant)
#     gemeten in het model (meet_sprieten.py): links ±2,4 px breed (lichte kern 1,3), rechts ±2,7 (kern 1,5);
#     rechter spriet in de sprite = 3 px per rij op 45 graden (9,7,1); links even opgebouwd: 3 px per rij op ±22 graden.
B={13:17,14:17,15:18,16:18,17:19,18:19}     # zwarte rand per rij (bestaand)
for y,b in B.items():
    assert A[y,b]==ZW
    zet('1b spriet',y,b-1,H1); zet('1b spriet',y,b-2,H3)
zet('1b spriet',12,15,H3); zet('1b spriet',12,14,H3)   # punt (model rij 12: donkere kap x13-15 -> sprite x14-16)
zet('1b spriet',19,16,H3)                              # linkerlijn sluit aan op de kop (17,19) = H1
# 1c. oude spriet-lijn uit r3 (kolom x14 rij 13-15, (15,15), (16,15)) wordt vleugelbasis W2: anders dubbele lijn naast de nieuwe
for y,x in ((13,14),(14,14),(15,14),(15,15)):
    zet('1c oude r3-sprietlijn -> W2',y,x,W2)
# 1d. buitenrand verre vleugel: lichtkant (boven/links) selout W3, geen lichte tint en geen zwart om en om
for y,x in zip(*np.where(G=='W')):
    if A[y,x] in (W1,W2,ZW) and (y,x)!=(12,16):
        boven=A[y-1,x]==0; links=A[y,x-1]==0; rechts=A[y,x+1]==0; onder=A[y+1,x]==0
        if (boven or links) and not rechts and A[y,x]!=ZW: zet('1d selout',y,x,W3)
        if A[y,x]==ZW and links and not rechts and not onder: zet('1d selout',y,x,W3)
# 1e. restpunten: punt (11,7) en bovenrand rij 8-9 selout; zwarte (11,16) tussen selout op de linkerrand -> W3
#     (geen zwart en donker om en om); r3-hooglicht (16,17),(16,18) was de oude spriet -> W2
for y,x in ((7,11),(8,11),(8,12),(9,13),(16,11)): zet('1e rest',y,x,W3)
for y,x in ((17,16),(18,16)): zet('1e rest',y,x,W2)
np.save('stap1.npy',A)
print(log,' silhouet-diff r5:',int(((A>0)!=(R5>0)).sum()))
for y in range(6,24): print('%2d '%y+''.join('.' if v==0 else '%x'%v for v in A[y,8:30]))
