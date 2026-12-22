import const,sets,json
_n=['SPECIES_'+k for k in sets.ORDER]
IT=sorted(set(sets.ITEMS+'EVIOLITE BLACK_SLUDGE ASSAULT_VEST CHOICE_BAND CHOICE_SCARF CHOICE_SPECS CHESTO_BERRY POWER_HERB THROAT_SPRAY LOADED_DICE PUNCHING_GLOVE WHITE_HERB LIGHT_BALL THICK_CLUB LEEK LUCKY_PUNCH'.split()))
V=const.vals(_n+['ITEM_'+i for i in IT]+['MOVE_'+m for m in sets.MV]+['NATURE_'+v[0] for v in sets.SPR.values()])
def enc(k,s):
    it,ab,sp,ms=s; na,ev=sets.SPR[sp]
    return (V['SPECIES_'+k],V['ITEM_'+it],tuple(V['MOVE_'+m] for m in ms),V['NATURE_'+na],sets.D[k]['abilities'].index(ab),ev,(31,)*6)
