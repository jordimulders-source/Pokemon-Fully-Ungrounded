"""Party-icoon regionale Oddish, route 1: graphics/pokemon/oddish/icon.png (pal4) omkleuren naar pal0.
python3 maak.py [variant]"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
var=sys.argv[1] if len(sys.argv)>1 else 'a'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/oddish_regional/icoon/'
def kleur(x,y,v):
    if v==15: return 15
    if y>=26: return {6:4,14:14,12:4}[v]            # kelp-hechtvoetjes: goud
    if y<=19 and v in (4,5,14) and not (v==14 and y>=19 and x<16):  # kelpblad
        return {5:4, 4:(14 if var=='a' else 4), 14:14}[v]
    if v==13: return 6                                # rode ogen
    return {12:13, 6:13, 14:14}[v]                    # turquoise lijf
# r2 (var c): mond (13,22) van omlijning naar rood 6, zoals de rode mond van de front (omkleuring, geen nieuwe pixel)
f1={(13,22):6} if var=='c' else {}
R.bouw('graphics/pokemon/oddish/icon.png','docs/concept/sprites/oddish_regional/af/oddish_regional.png',0,kleur,D+('r2' if var=='c' else 'r1'+var),f1_extra=f1,orig_pal=4,dx=(-1 if var=='c' else 0))  # r2: 1 px naar links (midden 17 -> 16, het origineel staat zelf op 17)
