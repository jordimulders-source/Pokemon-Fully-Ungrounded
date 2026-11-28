"""Party-icoon regionale Oddish, route 1: graphics/pokemon/oddish/icon.png (pal4) omkleuren naar pal0.
python3 maak.py [variant]"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
var=sys.argv[1] if len(sys.argv)>1 else 'a'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/oddish_regional/icoon/'
PAL={'r3a':0,'r3b':3,'r3c':4}.get(var,0)
def kleur3(x,y,v):
    # r3 (Jordi: "ze missen schaduw"): elke toonlaag van het origineel een eigen toon, zelfde volgorde
    if v==15: return 15
    if PAL==0:   # pal0: één turquoise -> lijf c 13, onderste laag 6 -> 14 (dichtstbijzijnde donkerdere), kelp 5 -> 4, 4 -> 14? nee: 4 -> 4, e -> 14
        if y>=26: return {6:4,14:14,12:4}[v]
        if y<=19 and v in (4,5,14) and not (v==14 and y>=19 and x<16): return {5:4,4:4,14:14}[v]
        if v==13: return 6
        return {12:13,6:14,14:15}[v]
    if PAL==3:   # pal3: lijf 5/4/14, kelp 12/9/14 (licht/midden/donker), ogen 8
        if y>=26: return {6:9,14:14,12:9}[v]
        if y<=19 and v in (4,5,14) and not (v==14 and y>=19 and x<16): return {5:12,4:9,14:14}[v]
        if v==13: return 8
        return {12:5,6:4,14:14}[v]
    # pal4: lijf 12/6/14 (= gewone Oddish), kelp 9/4/14, ogen 13
    if y>=26: return {6:9,14:14,12:9}[v]
    if y<=19 and v in (4,5,14) and not (v==14 and y>=19 and x<16): return {5:9,4:4,14:14}[v]
    if v==13: return 13
    return {12:12,6:6,14:14}[v]
def kleur(x,y,v):
    if var.startswith('r3'): return kleur3(x,y,v)
    if v==15: return 15
    if y>=26: return {6:4,14:14,12:4}[v]            # kelp-hechtvoetjes: goud
    if y<=19 and v in (4,5,14) and not (v==14 and y>=19 and x<16):  # kelpblad
        return {5:4, 4:(14 if var=='a' else 4), 14:14}[v]
    if v==13: return 6                                # rode ogen
    return {12:13, 6:13, 14:14}[v]                    # turquoise lijf
# r2 (var c): mond (13,22) van omlijning naar rood 6, zoals de rode mond van de front (omkleuring, geen nieuwe pixel)
f1={(13,22):6} if var=='c' else ({(13,22):{0:6,3:8,4:13}[PAL]} if var.startswith('r3') else {})
R.bouw('graphics/pokemon/oddish/icon.png','docs/concept/sprites/oddish_regional/af/oddish_regional.png',PAL if var.startswith('r3') else 0,kleur,D+('r2' if var=='c' else (var if var.startswith('r3') else 'r1'+var)),f1_extra=f1,orig_pal=4,dx=(-1 if (var=='c' or var.startswith('r3')) else 0))  # r2: 1 px naar links (midden 17 -> 16, het origineel staat zelf op 17)
