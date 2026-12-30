# Poten: de 6 poten liggen in het natieve raster los van elkaar (rij >= 63). Per poot per natieve rij het midden van de run
# (= de as van de modelpoot), plus de breedte (knie = breedste runs). Uit: poten.json met per poot de as en knieen.
import numpy as np, json
N=np.load('natief.npy')
def runs(r):
    row=N[r]; out=[]; c=0
    while c<len(row):
        if row[c]>=0:
            s=c
            while c<len(row) and row[c]>=0: c+=1
            out.append((s,c-1))
        else: c+=1
    return out
# startpunten onderaan (rij, kolom) per poot, van links naar rechts: A B C(ver) D E(ver) F
start={'A':(100,22),'B':(107,30),'C':(98,42),'D':(108,57),'E':(102,71),'F':(100,85)}
stop={'A':63,'B':62,'C':58,'D':60,'E':62,'F':67}
P={}
for k,(r,c) in start.items():
    pts=[]; cur=c
    for rr in range(r,stop[k]-1,-1):
        rs=[(s,e) for s,e in runs(rr) if s-2<=cur<=e+2]
        if not rs: break
        s,e=min(rs,key=lambda t:abs((t[0]+t[1])/2-cur))
        if e-s>7: break  # samengegroeid met lijf
        cur=(s+e)/2; pts.append((rr,cur,e-s+1))
    P[k]=pts[::-1]
    w=[p[2] for p in pts]; print(k,len(pts),'van',pts[-1][:2],'tot',pts[0][:2],'max breedte',max(w),[p[0] for p in pts if p[2]>=5])
json.dump(P,open('poten.json','w'))
