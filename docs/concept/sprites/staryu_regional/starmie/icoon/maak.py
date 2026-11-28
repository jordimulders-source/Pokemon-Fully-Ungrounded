"""Party-icoon regionale Starmie (versierd koekje), route 1: graphics/pokemon/starmie/icon.png (pal2) omkleuren naar pal5.
python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
r=sys.argv[1] if len(sys.argv)>1 else 'r1a'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/staryu_regional/starmie/icoon/'
O=R.lees('graphics/pokemon/starmie/icon.png')
def kleur(x,y,v):
    if v==15: return 15
    if v==4: return 13                                  # achterste ster: koek
    if 12<=x<=15 and 21<=y<=24 and v in (7,10,3,6):     # kern: paars juweel met lichte facet (front: geen wit, geen rood)
        return {10:11,7:12,3:12,6:11}[v]
    if r>='r3':   # r3 (Jordi: "ze missen schaduw"): toonlagen in volgorde: ring 9 licht -> 12, 8 -> 11; ster c 12, b 11, 1 14
        if v in (9,8): return {9:12,8:11}[v]
        return {12:12,11:11,1:14,14:14}[v]
    if v in (9,8): return 11                            # gouden ring bestaat niet in de front: glazuur
    if r.endswith('a'): return {12:11,11:11,1:14,14:14}[v]
    return {12:12,11:11,1:11,14:14}[v]
f1={}
if r>='r2' and not r.startswith('r3x'):
    # koekrand: pixels van de voorste ster (c/b/1 in het origineel) die aan de omlijning of de achterste ster grenzen -> licht koek 7
    for y in range(32):
        for x in range(32):
            if O[y][x] in (12,11,1) and not (9<=x<=18 and 18<=y<=26):
                nb=[O[y+j][x+i] if 0<=y+j<32 and 0<=x+i<32 else 0 for i,j in ((1,0),(-1,0),(0,1),(0,-1))]
                if any(n in (0,15,4) for n in nb): f1[(x,y)]=7
R.bouw('graphics/pokemon/starmie/icon.png','docs/concept/sprites/staryu_regional/starmie/af/starmie_regional.png',5,kleur,D+r,f1_extra=f1,orig_pal=2)
