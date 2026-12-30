import numpy as np,sys
sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/rug_icoon_studie'); import hoekig_meet as hk
a=np.load(sys.argv[1]); m=a>0
pad=np.pad(m,1); edge=m&~(pad[:-2,1:-1]&pad[2:,1:-1]&pad[1:-1,:-2]&pad[1:-1,2:])
for T in (False,True):
    arr=edge.T if T else edge
    for i,row in enumerate(arr):
        j=0
        while j<len(row):
            if row[j]:
                k=j
                while k<len(row) and row[k]: k+=1
                if k-j>=4: print(('kolom' if T else 'rij'),i,'van',j,'tot',k-1)
                j=k
            else: j+=1
print('recht %.2f trapjes %.1f'%hk.maat(a))
