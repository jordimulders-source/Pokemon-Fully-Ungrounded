"""Eén gedeelde kleurenset voor La Caltura. Bijna gelijke tinten (KLEI/BAKS, KEI/STEEN, GLAS/BLW, alle donkere randen) worden één tint:
dan passen alle kleuren in de 13 paletten en is dezelfde vorm in een andere kleur ook echt dezelfde tegel. Gebruikt aan het eind van leg() op grond en bovenlaag."""
import numpy as np
SET='''403858 482838 281838 183840 c8f078 80d058 48a050 287050 a0d070 98a048 687838 e0c878 c0a058 f8e8a0 987840 f8c8a0 e89870 c06858 884850
e8b070 c08050 905840 683838 f8c868 e0a048 b07048 e0b088 c09068 f8f0d8 f0d8b0 f8f8f8 d8d0d8 b8b0c0 888098 98a0b8 585880 e8f0f8 c0d8f0 90b0d8 98e0f8 50b0e8 3880d0 3058a0 68b8e0
f8a088 f06050 d03848 982848 f8d0c8 f8a8a8 e07890 b0f0d8 70d0b8 48a0a0 387088 f8c8e8 f080c0 c84898 88e8e8 40c0d8 2890c0'''.split()
NAAR=dict(p.split('>') for p in '''502848>482838 604048>482838 581840>482838 605038>482838 603848>482838 381828>482838 503848>482838 402030>482838 501000>482838 683038>683838 784838>683838
282848>403858 303050>403858 283068>403858 283868>403858 284878>403858 184858>403858 384868>403858 281830>281838 301828>281838 000000>281838 183838>183840 386848>183840 404830>183840
60a050>48a050 387048>287050 d8f0a0>c8f078 c8c860>e0c878 f8f8a8>f8e8a0 f8f8c8>f8f0d8 e0c070>e0c878 f8d848>f8c868 f8b850>f8c868 f8e078>f8c868
e09060>e89870 c06848>c06858 f8c090>f8c8a0 904840>884850 e8b090>f8c8a0 c07858>c06858 985040>884850 c86048>c06858 f0c890>e8b070 d09860>c08050 a87048>905840
f0c8a0>f8c8a0 986038>905840 d8b080>e0b088 a87860>c09068 d8b8a0>e0b088 b09080>c09068 786068>905840 f0e0c8>f0d8b0 e0d0b8>f0d8b0 b8a0a0>b8b0c0 d8a890>e0b088 a87068>c06858 785058>884850
f8f0f0>f8f8f8 d0d8e8>d8d0d8 687090>585880 484868>585880 484878>585880 485890>585880 585070>403858 d8d8e8>d8d0d8 a8a8c8>b8b0c0 8080a8>888098 b8b8d8>b8b0c0 d8d8f0>d8d0d8 8888b0>888098 c8c8d8>d8d0d8 9898b8>98a0b8 706880>888098 c0b8b8>b8b0c0 e8e0d8>d8d0d8
d8e8f0>e8f0f8 a0b8c8>90b0d8 6880a0>888098 b8f0f8>98e0f8 70c0e8>68b8e0 4078b8>3880d0 4080b8>3880d0 a8e0f0>98e0f8 d8f8f8>f8f8f8 e0f8f8>f8f8f8 286870>387088
f8d8d0>f8d0c8 a85078>982848 883078>982848 e84088>f06050 903828>982848'''.split())
_h=lambda s:int(s,16)
# alleen voor voorwerpen: glas is hetzelfde blauw als het blauwe zeil, muurschaduw hetzelfde als hout
OB_={int(a,16):int(b,16) for a,b in (p.split('>') for p in '68b8e0>50b0e8 e0b088>e8b070 c09068>c08050 3058a0>3880d0'.split()[:3])}
def vast(a,ob=False):
    """alle zichtbare pixels van a (h,w,4) naar de set; onbekende kleuren naar de dichtstbijzijnde"""
    m=a[...,3]>0; q=(a[...,:3]&0xF8).astype(int); k=(q[...,0]<<16)|(q[...,1]<<8)|q[...,2]; u,i=np.unique(k,return_inverse=True); doel=np.array([[_h(s)>>16,_h(s)>>8&255,_h(s)&255] for s in SET]); tab={_h(x):_h(y) for x,y in NAAR.items()}; S_={_h(s) for s in SET}; n=[]
    for v in u.tolist():
        if v in S_: n.append(v)
        elif v in tab: n.append(tab[v])
        else: d=((doel-np.array([v>>16,v>>8&255,v&255]))**2*[.3,.59,.11]).sum(1); t=doel[d.argmin()]; n.append(int(t[0])<<16|int(t[1])<<8|int(t[2]))
    if ob: n=[OB_.get(v,v) for v in n]
    n=np.array(n)[i].reshape(k.shape); a[...,0][m]=(n>>16)[m]; a[...,1][m]=(n>>8&255)[m]; a[...,2][m]=(n&255)[m]

# vaste paletten: grond en rots per gebied, en één rijtje per zeil-/vlagkleur met dezelfde opbouw. Dan is een rood zeil dezelfde tegels als een blauw, en rots in de sneeuw dezelfde als rots in de stad.
_D='482838 403858 281838 f8f8f8 f8f0d8 f0d8b0 b8b0c0 e8b070 c08050 905840 683838 '
_M='482838 403858 f8f8f8 f8f0d8 f0d8b0 b8b0c0 e8b070 c08050 905840 98e0f8 50b0e8 3880d0 '      # muur met raam: donker, kalk, hout, glas en drie muurtinten
PAL=dict(plein='e0c878 c0a058 f8e8a0 987840 e0b088 c09068 f8f8f8 d8d0d8 b8b0c0 888098 585880 403858 482838 98a048 687838',tuin='482838 281838 287050 48a050 80d058 d03848 f06050 f8a088 e8b070 f8c868 f8e8a0 c08050 905840 f8f8f8 b8b0c0',      # alles met planten, fruit, vlaggetjes
 cholet='482838 403858 f8f8f8 f8f0d8 b8b0c0 98e0f8 50b0e8 3880d0 b0f0d8 70d0b8 48a0a0 f8c8e8 f080c0 c84898 f8c868',
 m_roze=_M+'f8d0c8 f8a8a8 e07890',m_oker=_M+'f8e8a0 f8c868 e0a048',m_turk=_M+'b0f0d8 70d0b8 48a0a0',stad='e0c878 c0a058 f8e8a0 987840 482838 f8c8a0 e89870 c06858 884850 e0b088 c09068 98a048 687838 403858 905840',
 sneeuw='e8f0f8 c0d8f0 f8f8f8 90b0d8 403858 d8d0d8 b8b0c0 888098 585880 e0c878 c0a058 f8e8a0 987840 482838 98a048',
 mos='a0d070 48a050 c8f078 287050 183840 f8c8a0 c06858 884850 683838 482838 e89870 e0b088 c09068 e0c878 c0a058',
 rood=_D+'f8a088 f06050 d03848 982848',oker=_D+'f8e8a0 f8c868 e0a048 b07048',blauw=_D+'98e0f8 50b0e8 3880d0 3058a0',turk=_D+'b0f0d8 70d0b8 48a0a0 387088')
def vaste(*n): return [np.array([[_h(q)>>16,_h(q)>>8&255,_h(q)&255] for q in PAL[z].split()],np.uint8) for z in n]

TUIN_={_h(a):_h(b) for a,b in (p.split('>') for p in """987840>905840 403858>482838 183840>482838 c8f078>80d058 a0d070>80d058 98a048>48a050 687838>287050 982848>905840 e0a048>e8b070 b07048>905840 e89870>c08050 c06858>905840 884850>905840 683838>482838
f8c8a0>e8b070 d8d0d8>f8f8f8 888098>b8b0c0 98a0b8>b8b0c0 585880>482838 f8f0d8>f8f8f8 f0d8b0>f8e8a0 b0f0d8>80d058 70d0b8>80d058 48a0a0>48a050 387088>287050 f8c8e8>f8e8a0 f080c0>f8a088 c84898>f06050 f8a8a8>f8a088 e07890>f06050 e0b088>e8b070 c09068>c08050 f8d0c8>f8e8a0""".split())}
def zet(o,tab,y0=0,x0=0,x1=9999):
    """kleuren van een voorwerp vervangen (na vast): tab = 'van>naar van>naar'"""
    vast(o.a); a=o.a[y0:,x0:x1]; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=k.copy()
    for p in tab.split(): n[k==_h(p[:6])]=_h(p[7:])
    a[...,0],a[...,1],a[...,2]=n>>16,(n>>8)&255,n&255; return o
def pertegel(o,*regels):
    """regels (kleuren die er alle in moeten zitten, tabel) per tegel van 8x8: alleen waar kleuren samenkomen die niet in één palet passen"""
    vast(o.a)
    for y in range(0,o.h,8):
        for x in range(0,o.w,8):
            t=o.a[y:y+8,x:x+8]; v=(t[...,0].astype(int)<<16)|(t[...,1].astype(int)<<8)|t[...,2]
            for als,tab in regels:
                if not all((v==_h(q)).any() for q in als.split()): continue
                for p in tab.split(): u,w=_h(p[:6]),_h(p[7:]); t[v==u,:3]=(w>>16,w>>8&255,w&255)
    return o
LINT=('d03848 48a0a0','48a0a0>48a050 387088>287050 f0d8b0>f8e8a0 f8f0d8>f8f8f8 403858>482838')      # geweven band: rood, geel, groen
def tuin(o,y0=0):
    """planten, fruit en waar op een toonbank: alles in de vijftien kleuren van PAL['tuin'] (blauwe stenen blijven blauw, die passen in het blauwe rijtje)"""
    vast(o.a); a=o.a[y0:]; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=k.copy()
    for u,v in TUIN_.items(): n[k==u]=v
    a[...,0],a[...,1],a[...,2]=n>>16,(n>>8)&255,n&255; return o
