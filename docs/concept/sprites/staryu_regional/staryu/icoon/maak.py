"""Party-icoon regionale Staryu (koekje), route 1: graphics/pokemon/staryu/icon.png (pal2) omkleuren naar pal5.
python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
r=sys.argv[1] if len(sys.argv)>1 else 'r1'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/staryu_regional/staryu/icoon/'
def kleur(x,y,v):
    # koek: licht 7 -> 7, middentoon 6 -> 13 oranje, schaduw 1 -> 6, donker e -> e
    # gouden ring rond de kern bestaat niet in de front (koek loopt door tot de kern): 9 -> 13, 8 -> 6
    # kern: rood a -> 10, glans 3 -> 3
    schaduw=6 if r.endswith('a') else 10
    if 12<=x<=14 and 21<=y<=24 and v in (7,10,3):                     # kern 3x3: rood met witte glans linksboven
        return {7:10,10:10,3:(10 if (x,y)==(13,23) else 3)}[v]
    if v==14 and 10<=x<=17 and 19<=y<=21 and not (11<=x<=15 and y==21):
        return schaduw                                # binnenlijnen van de verdwenen ring -> koekschaduw
    ring8=13 if r>="r6" else schaduw
    if r>="r7" and v==8 and y>=22: ring8=10   # r7 (Jordi: "ze missen schaduw"): onderste ringhelft is schaduwlaag -> 10    # r6: ring vlak koek (9 en 8 beide 13); 8 -> 10 gaf een schaakbord dat de front niet heeft
    return {7:7,6:13,1:schaduw,14:14,9:13,8:ring8,10:10,3:3,15:15}[v]
CHIPS=[(15,16),(10,19),(20,19),(18,21)] if r>="r5" else [(13,15),(10,18),(20,19),(9,24),(18,26)]  # r5: alleen binnenpixels (r3/r4 lagen tegen de omlijning en lazen als randbobbels); top, links, rechts, rechts van de kern
f1={}
if r>='r3':
    # chocoladestukjes: per arm/lijfdeel één bestaande koekpixel omkleuren naar 14, op de plek uit de front
    for p in CHIPS: f1[p]=(14 if r=="r3" else 15)   # r4: 15, want frontchip (56,26,18) ligt het dichtst bij 15
R.bouw('graphics/pokemon/staryu/icon.png','docs/concept/sprites/staryu_regional/staryu/af/staryu_regional.png',5,kleur,D+r,f1_extra=f1,orig_pal=2)
