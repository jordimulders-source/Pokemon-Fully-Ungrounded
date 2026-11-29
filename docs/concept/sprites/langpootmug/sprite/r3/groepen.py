# Groepenkaart van de r2-sprite (alleen voor het inkleuren; vorm/indices r2 blijven de basis).
# Letters: K kop, V vleugel rechts (nabij), W vleugel links (ver), S spriet, A achterlijf, B borst/handjes, P nabije poot,
#          Q verre poot, O ogen (bevroren), F vals oog (bevroren), . leeg ; zwart wordt apart als lijn behandeld.
import numpy as np; from PIL import Image
a=np.array(Image.open('../r2/langpootmug.png'))
G=np.full((64,64),'.')
T={10,11,12,13,14}; BR={6,7,8,9}
ant={(12,26),(12,27),(13,25),(13,26),(13,27),(14,24),(14,25),(14,26),(15,23),(15,24),(15,25),(16,23),(16,24),(16,25),
     (17,22),(17,23),(17,24),(18,21),(18,22),(18,23)}
for y in range(64):
  for x in range(64):
    v=a[y,x]
    if v==0: continue
    if (y,x) in ant: g='S'
    elif v in (4,5) or (31<=x<=47 and 10<=y<=22 and v==1 and not (y==22 and x<31)): g='F'
    elif (20<=x<=24 and 22<=y<=27) or (14<=x<=16 and 23<=y<=27): g='O'
    elif v==15 and y>=30: g='Q'
    elif y<=22 and x<=19 and not (y>=19 and x>=17): g='W'
    elif (y==28 and x>=31) or (y==29 and 33<=x<=37): g='V'
    elif 28<=y<=38 and 28<=x<=42 and v in T|{9,7} and not (y>=36 and v in(7,9) and x<38): g='A'
    elif y>=29 and v in BR and not (y<=35 and x<=31 and x>=13 and y<=33): g='P'
    elif v in BR and 27<=y<=35 and 13<=x<=31: g='B'
    elif 19<=y<=28 and 15<=x<=27: g='K'
    elif y<=28 and x>=24: g='V'
    else: g='?'
    G[y,x]=g
np.save('groepen.npy',G)
if __name__=='__main__':
  print('   '+''.join(str(x//10) for x in range(8,56)));print('   '+''.join(str(x%10) for x in range(8,56)))
  for y in range(7,56): print('%2d '%y+''.join(G[y,8:56]))
