# Palet en label -> index. Index 0 = transparant. Tinten uit het model (labelkleuren), licht bijgesteld naar Gen 3-stappen.
import numpy as np
PAL=[(255,255,255),   # 0 transparant (achtergrond)
 (16,12,8),           # 1 K zwart (buitenlijn schaduwkant)
 (118,108,102),       # 2 Z iris grijs (alleen in de ogen)
 (248,248,240),       # 3 W wit (glans)
 (240,204,96),        # 4 Y geel vals oog
 (200,72,56),         # 5 R rood vals oog
 (64,42,28),          # 6 B1 donkerste bruin (lijf/poot-lijn)
 (96,66,46),          # 7 B2 donkerbruin (selout, pootschaduw)
 (140,102,76),        # 8 B3 middenbruin (lijf, poot)
 (178,138,106),       # 9 B4 lichtbruin (lijf licht, knie)
 (110,90,76),         # 10 T1 vleugelader / vleugelschaduw
 (140,124,110),       # 11 T2 vleugel donker
 (164,146,128),       # 12 T3 vleugel midden
 (194,172,152),       # 13 T4 kop/vleugel licht
 (214,194,176),       # 14 T5 hooglicht
 (66,58,52)]          # 15 E verre poten (donker grijsbruin)
L2I={8:1,0:1,23:2,12:3,2:3,11:4,13:4,9:5,18:5,4:6,19:7,10:7,21:8,1:9,25:9,6:10,22:10,20:11,24:11,7:12,3:12,15:13,5:13,17:14,16:14,14:15}
def naar_index(lab):
    out=np.zeros(lab.shape,int)
    for k,v in L2I.items(): out[lab==k]=v
    return out
def png(idx,pad):
    from PIL import Image
    im=Image.fromarray(idx.astype('uint8'),'P'); im.putpalette([c for p in PAL for c in p]); im.save(pad,transparency=0)
def rgb(idx,s=1,bg=None):
    from PIL import Image
    a=np.array(PAL,'uint8')[idx]
    if bg is not None: a[idx==0]=bg
    return Image.fromarray(a).resize((idx.shape[1]*s,idx.shape[0]*s),Image.NEAREST)
def tekst(idx):
    ch='.KZWYRbcdeT2345E'
    return '\n'.join('%2d '%j+''.join(ch[v] for v in r) for j,r in enumerate(idx))
