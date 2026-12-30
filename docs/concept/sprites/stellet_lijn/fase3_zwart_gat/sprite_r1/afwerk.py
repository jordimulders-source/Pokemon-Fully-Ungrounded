# Stap 7: technisch opschonen (buitenlijn + losse tintpixels). Vormen blijven; alleen de kleur van randpixels en van losse
# 1-px-tintvlekjes verandert. Licht linksboven.
#  - Randpixel (grenst 4-buur aan transparant) van een deel dat dik genoeg is:
#      schaduwkant (normaal wijst rechts/onder) -> zwart (1)            [deel >= 2 px dik in die richting]
#      lichtkant (normaal wijst links/boven)  -> een tint donkerder (min. donkerste eigen tint)   [deel >= 3 px dik in die richting]
#    Ogen (oranje in de kop, rij 20-26, kolom 11-22) blijven zoals ze zijn.
#    Staartspies (blauw-wit): schaduwkant -> 10, lichtkant -> 11, binnenin blijft 12 (geen zwart, het model heeft daar geen zwarte lijn).
#    Dunne delen (1 px, oranje banden) houden hun kleur: anders verdwijnen ze.
#  - Losse tintpixel (geen enkele 8-buur met dezelfde index, binnen een groep, niet op de rand, niet in het oog) -> de meest
#    voorkomende buurtint van dezelfde groep.
# Uit: afwerk_<T>.npy + afwerk_<T>.txt (telling per regel)
import numpy as np, sys
T=sys.argv[1]; k=np.load('scheid_%s.npy'%T).copy(); H,W=k.shape; k0=k.copy()
GR={1:'Z',2:'N',3:'N',4:'N',5:'N',6:'O',7:'O',8:'O',9:'O',10:'W',11:'W',12:'W'}
DON={'N':2,'O':6,'W':10}
def g(y,x): return GR.get(k0[y,x],'.') if 0<=y<H and 0<=x<W else '.'
log={'schaduw->zwart':0,'licht->tint donkerder':0,'spies':0,'losse tint':0}
# oogzone (spritecoord.) uitsluiten: wordt apart bekeken
ys,xs=np.where(k0>0)
for y in range(H):
    for x in range(W):
        G=g(y,x)
        if G in '.Z': continue
        nb=[(dy,dx) for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)) if g(y+dy,x+dx)=='.']
        if not nb: continue
        ny=sum(dy for dy,dx in ((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)) if g(y+dy,x+dx)=='.')
        nx=sum(dx for dy,dx in ((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)) if g(y+dy,x+dx)=='.')
        schaduw=(nx+ny)>0
        sy,sx=(-np.sign(ny),-np.sign(nx))   # stap naar binnen
        d1=g(y+sy,x+sx); d2=g(y+2*sy,x+2*sx)
        if G=='W':
            k[y,x]=10 if schaduw else 11; log['spies']+=k[y,x]!=k0[y,x]; continue
        if G=='O' and 20<=y<=26 and 11<=x<=22: continue   # ogen (ook het verre oog aan de snuitrand) houden hun modelkleur
        if schaduw and d1!='.' :
            k[y,x]=1; log['schaduw->zwart']+=1
        elif not schaduw and d1 not in '.' and d2 not in '.':
            # selout = een stap donkerder dan de eigen modeltoon (zo blijft het lichte facet van de scherven bovenaan lezen)
            t=max(DON[G],k0[y,x]-1)
            if t!=k0[y,x]: k[y,x]=t; log['licht->tint donkerder']+=1
k1=k.copy()
for y in range(1,H-1):
    for x in range(1,W-1):
        v=k1[y,x]; G=GR.get(v,'.')
        if G not in 'NOW': continue
        n8=[k1[y+dy,x+dx] for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx]
        if 0 in n8 or v in n8: continue
        same=[u for u in n8 if GR.get(u)==G]
        if len(same)>=5:
            k[y,x]=max(set(same),key=same.count); log['losse tint']+=1
np.save('afwerk_%s.npy'%T,k); open('afwerk_%s.txt'%T,'w').write('\n'.join('%s: %d'%i for i in log.items())+'\n'); print(log)
