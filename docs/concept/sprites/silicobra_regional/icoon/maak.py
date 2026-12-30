"""Party-icoon Uyuni-Silicobra, route 1: graphics/pokemon/silicobra/icon.png (pal1) omkleuren naar pal3,
plus een lichte pixelfix in nek/hoofd (Jordi: "kijk maar of je silicobra kan doen met een lichte pixel fix"). python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
r=sys.argv[1] if len(sys.argv)>1 else 'r1a'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/silicobra_regional/icoon/'
# r1: alleen de olijfgroene nek (9) turquoise
NEK1={(17,21):6,(18,21):5,(19,21):5,(20,21):5,(18,22):5,(19,22):4,(16,23):5,(17,23):5,(18,23):4}
# r2 (lichte pixelfix nek/hoofd, alleen bestaande pixels binnen het silhouet omgekleurd): de halsband zit in de front direct onder
# de kop (front rij 32-38, ±14 % van de hoogte = ±3 icoonrijen) en loopt rechts omhoog langs de achterkop; onder de band is de nek lijf.
# rij 20 x18-21 (onderkant achterkop) en rij 21 x13-20 (onderkant kop) -> band; rij 22 band; rij 23 nek -> lijfkleur (oker 9 blijft)
NEK2={(18,20):5,(19,20):5,(20,20):4,(21,20):4,
      (14,21):6,(15,21):6,(16,21):6,(17,21):5,(18,21):5,(19,21):5,(20,21):4,
      (18,22):5,(19,22):4}
if r>='r3':   # r3: lichte bandrand 6 (164,197,255) las als lila streep; band alleen in 5/4
    NEK2={k:(5 if v==6 else v) for k,v in NEK2.items()}
NEK=NEK1 if r<'r2' else NEK2
def kleur(x,y,v):
    if v==15: return 15
    if (x,y) in NEK and (v==9 or (r>='r2' and v==14)): return NEK[(x,y)]   # nek -> turquoise pekelhalsband
    if v==5: return 5                                     # oog: groen -> turquoise iris (front (96,204,192)), lid en opbouw blijven
    c=11 if r.endswith('a') else 2                        # kap licht: front (228,220,202): 11 (afstand 44) of 2 (51), bijna gelijk
    return {12:c,9:9,3:3,11:2,1:1,14:14}[v]
R.bouw('graphics/pokemon/silicobra/icon.png','docs/concept/sprites/silicobra_regional/af/silicobra_regional.png',3,kleur,D+r,orig_pal=1)
