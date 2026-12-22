"""Waar gaan de tegels heen? python3 tel.py <kaartmodule>"""
import sys,importlib,numpy as np
def key(t):
    t=np.where(t[...,3:]>0,t,0); return min(v.tobytes() for v in (t,t[::-1],t[:,::-1],t[::-1,::-1]))
def telt(a,zien=None):
    s=set()
    for y in range(0,a.shape[0]//8*8,8):
        for x in range(0,a.shape[1]//8*8,8):
            t=a[y:y+8,x:x+8]
            if t[...,3].any(): s.add(key(t))
    return s
if __name__=='__main__':
    k=importlib.import_module(sys.argv[1]).bouw(); g0=telt(k.g.a); print('grond zonder schaduw',len(g0)); 
    al=set()
    for vb,x,y,o,s in k.ob:
        pad=np.zeros(((o.h+7)//8*8+8,(o.w+7)//8*8+8,4),np.uint8); pad[y%8:y%8+o.h,x%8:x%8+o.w]=o.a; q=telt(pad); n=len(q-al); al|=q
        if n: print('  obj',o.w,o.h,'nieuw',n,'/',len(q))
    k.leg(); g1=telt(k.g.a); b=telt(k.b.a); print('grond met schaduw',len(g1),'boven',len(b),'objecten los',len(al))
    # grond per 4x4-blok kaart: waar zit het
    c={}; 
    for y in range(0,k.ph,8):
        for x in range(0,k.pw,8): c.setdefault(key(k.g.a[y:y+8,x:x+8]),[]).append((y//64,x//64))
    m=np.zeros((k.ph//64+1,k.pw//64+1),int)
    for v in c.values():
        if len(v)==1: m[v[0]]+=1
    print('unieke grondtegels per blok van 4x4 cellen:'); print(m)
