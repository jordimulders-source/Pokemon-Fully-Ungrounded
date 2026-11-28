"""Party-icoon regionale Abra (Jordi: "gewoon een pallette swap"), route 1: graphics/pokemon/abra/icon.png, pal2 blijft (grijzen).
Alleen kleuren per zone, geen vormwijziging. python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
r=sys.argv[1] if len(sys.argv)>1 else 'r1'
O=R.lees('graphics/pokemon/abra/icon.png')
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/abra_regional/icoon/'
def kleur(x,y,v):
    # geel lijf 9 -> lichtgrijs 2 (front (180,179,191)), donkergeel 8 -> grijs 1 (front (130,126,150));
    # bruin pantser 6 -> 14 (front (89,88,103)/(71,68,87); de donkerste plaattint (60,54,80) ligt bij 15 = omlijning);
    # lichtbruin 7 -> 2; wit 3 -> 2 (front heeft geen wit; lichtste (209,206,219) ligt het dichtst bij 2); e blijft 14
    if r>='r2' and x>=22 and y<=23 and v in (9,8):   # r2: staart is in de front middengrijs (130,126,150), niet licht
        return {9:1,8:14}[v]
    if r>='r3' and v==14:   # r3 (Jordi: "ze missen schaduw"): e naast het pantser (6) is de schaduwlaag van het pantser -> 15
        nb=[O[y+j][x+i] for i,j in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+i<32 and 0<=y+j<32]
        if 6 in nb: return 15
    return {9:2,8:1,6:14,7:2,3:2,14:14,15:15}[v]
R.bouw('graphics/pokemon/abra/icon.png','docs/concept/sprites/abra_regional/af/abra_regional.png',2,kleur,D+r,orig_pal=2)
