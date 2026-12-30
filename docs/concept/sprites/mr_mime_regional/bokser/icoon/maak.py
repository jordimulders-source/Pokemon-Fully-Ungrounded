"""Party-icoon bokser-Mr. Mime (Jordi: "gewoon een pallette swap"), route 1: graphics/pokemon/mr_mime/icon.png, pal0 blijft.
Alleen kleuren per zone, geen vormwijziging. python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
r=sys.argv[1] if len(sys.argv)>1 else 'r1'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/mr_mime_regional/bokser/icoon/'
def kleur(x,y,v):
    if v==15: return 15
    if x<=10 and 20<=y<=24 and v in (1,2,3,14):                            # linker handschoen: wit -> donkergrijze bokshandschoen (front (80,80,80))
        if r>='r3': return {1:14,2:1,3:2,14:14}[v]   # r3: drie tonen in volgorde
        return {1:14,2:1,3:1,14:14}[v]
    if r>='r2' and 11<=x<=18 and 23<=y<=24 and v in (2,3,14,6):   # r2: broekje (front donkergrijs (80,80,80))
        if r>='r3': return {3:1,2:14,14:14,6:14}[v]
        return {2:1,3:1,14:14,6:14}[v]
    # haar en schoenen blauw 9 -> 14 (front zwart/donkergrijs), lichtblauw 8 -> 1;
    # gezicht/benen roze b -> wit 3, roze schaduw a -> 2 (front (208,208,208)); rood (schouders/lijf) 6 -> 1 (front (112-144));
    return {9:14,8:1,11:3,10:2,6:1,3:3,2:2,1:1,14:14}[v]
R.bouw('graphics/pokemon/mr_mime/icon.png','docs/concept/sprites/mr_mime_regional/bokser/af/mr_mime_regional.png',0,kleur,D+r,orig_pal=0)
