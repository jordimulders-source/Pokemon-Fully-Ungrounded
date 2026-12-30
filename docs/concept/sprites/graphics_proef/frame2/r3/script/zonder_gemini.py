# Frame 2's die zonder Gemini kunnen: reparaties met pixels uit frame 1 en vervormingen van frame 1 (Jordi's teksten: keuze_r2/HOUDINGEN.md)
import math,subprocess,io,numpy as np
from PIL import Image
H='docs/concept/sprites/graphics_proef/frame2/r3/script/'
def laad(n):
    im=Image.open(f'graphics/pokemon/{n}/anim_front.png'); a=np.array(im); return a[:64].copy(),a[64:].copy(),im.getpalette()
def bewaar(n,f1,f2,p):
    o=Image.fromarray(np.vstack([f1,f2]),'P'); o.putpalette(p); o.save(H+n+'_anim_front.png',transparency=0)
def indruk(f,rijen,kol,heilig=()):  # heilig = rijen met ogen   # rijen weg en kolommen erbij waar het het minst opvalt (nooit in ogen/mond: hoogste verschil)
    ys=np.where(f.any(1))[0]; onder=ys[-1]; g=f[ys[0]:onder+1]
    nr=list(range(ys[0],onder+1))
    for _ in range(rijen):
        k=[(g[i]!=g[i+1]).sum()+(999 if nr[i] in heilig else 0)+(40 if i and nr[i]-nr[i-1]>1 else 0) for i in range(2,len(g)-3)]; i=int(np.argmin(k))+2; g=np.delete(g,i,0); del nr[i]
    for q in range(kol):
        xs=np.where(g.any(0))[0]; m=[(g[:,i]!=g[:,i+1]).sum() if 8*q<=abs(i-xs[0]-3) else 999 for i in range(xs[0]+3,xs[-1]-3)]; i=int(np.argmin(m))+xs[0]+3
        g=np.insert(g,i,g[:,i],1); g=g[:,1:] if q%2==0 and not g[:,0].any() else g[:,:-1]
    o=np.zeros_like(f); o[onder+1-len(g):onder+1]=g; return o
# Mr. Prime "de ogen zijn anders"
f,q,p=laad('mr_prime'); q[14:21,22:50]=f[14:21,22:50]; bewaar('mr_prime',f,q,p)
# Harpiary "veer weggeknipt bij de kop links"
f,q,p=laad('harpiary')
for y in range(11,16):
    for x in range(13,20):
        if f[y,x]: q[y,x]=f[y,x]
bewaar('harpiary',f,q,p)
# Sunova "onafgemaakt, mist pixels, verder prima dat die een beetje op en neer beweegt": bloem uit frame 1, 2 px omhoog, steel rekt mee
f,q,p=laad('sunova'); q=f.copy(); q[0:53]=f[2:55]; q[53]=f[54]; q[54]=f[54]; bewaar('sunova',f,q,p)
# Abra (regional) "de staart is opeens ene mewtwo staart": staart uit frame 1
f,q,p=laad('abra_regional'); q[24:44,46:]=0; q[44:51,41:]=f[44:51,41:]; q[51:58,40:]=f[51:58,40:]; q[58:]=f[58:]; bewaar('abra_regional',f,q,p)
# Gumfish "nog meer indrukken"
f,q,p=laad('gumfish'); bewaar('gumfish',f,indruk(f,6,3,range(41,47)),p)
# Blobble "helemaal een flubby pudding effect"
f,q,p=laad('blobble'); g=indruk(f,4,0,range(29,34)); o=np.zeros_like(g)
for y in range(64): o[y]=np.roll(g[y],round((2.4 if y<50 else 1.2)*math.sin(2*math.pi*((y|1 if y<40 else y)-20)/24)))
bewaar('blobble',f,o,p)
# Dundragoon "beetje op en neer zwevend met het hele lichaam": hele lijf, rest uit de beweging in de game (ANIM_V_SLIDE_SLOW)
f,q,p=laad('dundragoon'); ys=np.where(f.any(1))[0]; d=63-ys[-1]; print('dundragoon rijen',ys[0],ys[-1]); bewaar('dundragoon',f,np.roll(f,d,0),p)
# Scrapstack "het wiel moet natuurlijker draaien, nu alleen de bovenste helft, verder prima": spaken als geheel gedraaid
f,q,p=laad('scrapstack'); q0=q.copy(); w=np.roll(f,0,0)
cy,cx,ry,rx=49.5,49.,11.5,9.5; h=math.radians(20)
for y in range(36,64):
    for x in range(38,64):
        v,u=(y-cy)/ry,(x-cx)/rx; r=u*u+v*v
        if r<=1.12: q[y,x]=w[y,x]
        if r<=.5:
            uu,vv=u*math.cos(h)-v*math.sin(h),u*math.sin(h)+v*math.cos(h); q[y,x]=w[round(cy+vv*ry),round(cx+uu*rx)]
bewaar('scrapstack',f,q,p)
