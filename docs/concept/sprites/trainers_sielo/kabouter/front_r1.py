"""Kabouter r1: Gemini-front (64x64, cel 16) -> GBA, vorm 1:1, 15 kleuren met de hand gekoppeld. Vanuit de repo-root.
A = zwart en donkerblauw apart, stoppels in de huidkleur; B = stoppels eigen kleur, zwart en donkerblauw samen;
C = als B, met het baardtouwtje (in het model dunner dan 1 pixel) als doorlopende lijn van 1 pixel;
D = zwart, donkerblauw en stoppels alle drie apart; de donkere rand van de muts deelt een kleur met het donkere haar."""
import sys; sys.argv=['x','gaucho']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import glob, os, re, numpy as np, omzet as z
from PIL import Image, ImageDraw
R='docs/concept/sprites/trainers_sielo/kabouter/r1/'; T='graphics/trainers/front_pics/'
o=z.raster(np.array(Image.open(R+'gemini_front.jpg').convert('RGB')).astype(float),0,0,16,64,64); m=z.figuur(o)
for x,y in [(x,y) for y in range(34,41) for x in range(43,49)]:      # wit tussen arm en lijf = doorzichtig
    if o[y,x].min()>235: m[y,x]=False
N=dict(wit=(242,244,240),lgrijs=(179,192,203),huidL=(251,202,157),huidM=(218,145,107),stoppel=(202,157,123),bruinL=(153,96,62),bruinM=(107,67,40),bruinD=(66,42,27),
 rood=(231,65,52),roodM=(172,37,37),roodD=(96,20,25),blauw=(71,131,176),blauwM=(49,87,127),navy=(35,46,73),zwart=(16,16,15),goud=(247,194,55),inkt=(22,28,42),donker=(80,30,26))
# modelkleur -> materiaal
K={(238,240,236):'wit',(251,251,250):'wit',(179,192,203):'lgrijs',(149,162,170):'lgrijs',(138,148,157):'lgrijs',(251,202,157):'huidL',(253,191,186):'huidL',(218,145,107):'huidM',(208,131,97):'huidM',
 (202,157,123):'stoppel',(175,131,104):'stoppel',(153,98,66):'bruinL',(150,87,46):'bruinL',(174,109,80):'bruinL',(107,67,40):'bruinM',(112,61,33):'bruinM',(124,90,66):'bruinM',(66,42,27):'bruinD',(83,56,39):'bruinD',
 (231,65,52):'rood',(180,38,37):'roodM',(149,32,34):'roodM',(96,20,25):'roodD',(77,23,22):'roodD',(71,131,176):'blauw',(49,87,127):'blauwM',(42,68,105):'blauwM',(35,46,73):'navy',(59,57,71):'navy',(67,74,78):'navy',(85,93,98):'navy',
 (124,135,142):'lgrijs',(115,124,131):'lgrijs',(16,16,15):'zwart',(27,30,39):'zwart',(247,194,55):'goud',(254,236,176):'goud',(211,140,34):'bruinL',(189,118,31):'bruinL'}
near=((o[:,:,None]-np.array(list(K),float))**2).sum(3).argmin(2); mat=np.array(list(K.values()))[near]
touw=[(39,21),(39,22),(38,23),(38,24),(37,25),(36,26)]
for k,weg in (('a',{'stoppel':'huidM'}),('b',{'zwart':'inkt','navy':'inkt'}),('c',{'zwart':'inkt','navy':'inkt'}),('d',{'roodD':'donker','bruinD':'donker'})):
    q=np.vectorize(lambda s:weg.get(s,s))(mat)
    if k=='c':
        for x,y in touw: q[y,x]='inkt'
    L=[n for n in N if n in set(q[m])]; assert len(L)<=15,L
    P=np.array([N[n] for n in L],float); f=np.vectorize(L.index)(q)+1; f[~m]=0
    print(k,len(L),'kleurfout gem',np.sqrt(((o-P[f-1])**2).sum(2))[m].mean().round(1)); z.bewaar(f,P,R+f'uit/front_{k}.png')
BG=(232,240,232)
def g(q,s):
    i=Image.open(q).crop((0,0,64,64)); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize((64*s,64*s),0)
V=Image.new('RGB',(5*400,1000),BG); d=ImageDraw.Draw(V)
V.paste(Image.open(R+'gemini_front.jpg').convert('RGB').resize((384,384)),(8,24)); d.text((8,6),'Jouw model',fill=0)
for n,k in enumerate('abcd'): V.paste(g(R+f'uit/front_{k}.png',6),(400*(n+1)+8,24)); d.text((400*(n+1)+8,6),'Sprite '+k.upper(),fill=0)
for r,L in enumerate((['gentleman','hiker','D','ruin_maniac','expert_m','ninja_boy'],['fisherman','camper','D','leader_wattson','black_belt','collector'])):
    for n,q in enumerate(L): V.paste(g(R+'uit/front_d.png' if q=='D' else T+q+'.png',4),(n*265+8,440+r*280)); d.text((n*265+8,424+r*280),'KABOUTER D' if q=='D' else q,fill=0)
V.save(R+'vel.png')
hoog={}
for q in 'ruin_maniac ninja_boy youngster camper hiker gentleman expert_m leader_wattson fisherman collector black_belt sailor'.split():
    y=np.where(np.array(Image.open(T+q+'.png').crop((0,0,64,64))))[0]; hoog[q]=int(np.ptp(y)+1)
print('hoogtes',hoog)
# stijlmeting: alleen de functies uit stijl_check
src=open('docs/concept/sprites/trainers_sielo/stijl_check.py').read(); ns={}; exec(src[:src.index("O='docs")],ns)
em='aqua_grunt_m sailor swimmer_m camper youngster bug_catcher black_belt psychic_m gentleman expert_m cooltrainer_m ruin_maniac kindler guitarist bird_keeper pokefan_m ninja_boy parasol_lady lass picnicker lady beauty collector battle_girl pokemon_ranger_m swimmer_f rich_boy school_kid_m dragon_tamer aroma_lady hex_maniac'.split()
ref=[ns['meet'](*q) for q in (ns['laad'](T+n+'.png') for n in em) if q and q[0].shape==(64,64)]
ns['tabel']('FRONT',ref,{k.upper():ns['meet'](*ns['laad'](R+f'uit/front_{k}.png')) for k in 'abcd'})
# stijlvergelijking groot
W=Image.new('RGB',(4*460,480),BG); d=ImageDraw.Draw(W)
for n,(q,t) in enumerate(((R+'uit/front_a.png','KABOUTER A'),(R+'uit/front_d.png','KABOUTER D'),(T+'ruin_maniac.png','Ruin Maniac (Emerald)'),(T+'leader_wattson.png','Wattson (Emerald)'))): W.paste(g(q,7),(n*460+6,24)); d.text((n*460+10,6),t,fill=0)
W.save(R+'stijl.png')
