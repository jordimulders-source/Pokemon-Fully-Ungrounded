"""Gym 3, De Lont, in de ROM: objecten, borden en scripts voor sielo_wereld.py, plus de tabellen voor src/gym_lont.c (src/data/gym_lont.h).
De zaal zelf komt uit tools/concept/kaarten/lont.py; het spoor, de vlam en de camera zitten in src/gym_lont.c."""
import os
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
def tabellen(Z,vlag):
    groep={}                                                    # groep -> plek waar de camera heen kijkt
    for z in Z['zalen']:
        groep[z['dg']]=z['deur']
        for d in z['doelen']: cs=d['cel']; groep.setdefault(d['g'],cs[len(cs)//2])
    s='// Gemaakt door tools/grounded/maptools/gymzaal_lont.py; niet met de hand wijzigen.\n'; ox=Z['zalen'][0]['mond'][0]
    s+=f'#define LONT_OVEN_X {ox}\n#define LONT_LEIDER_OVEN_Y {Z["leidermond"][1]}\n\n'
    for g in sorted(groep): s+=f'static const struct LontWissel sWissels{g}[] =\n{{\n'+''.join(f'    {{{x}, {y}, {{0x{a|b<<10:X}, 0x{c|d<<10:X}}}}},\n' for x,y,((a,b),(c,d)) in Z['wissels'][str(g)])+'};\n'
    s+='\nstatic const struct LontGroep sGroepen[] =\n{\n'+''.join(f'    {{sWissels{g}, ARRAY_COUNT(sWissels{g}), {vlag[g]}, {x}, {y}}},\n' for g,(x,y) in sorted(groep.items()))+'};\n'
    ce=lambda l:'{'+', '.join('{%d, %d}'%tuple(c) for c in l)+'}'
    s+='\nstatic const struct LontZaal sZalen[] =\n{\n'+''.join(f"    {{\n        .y0 = {z['o']}, .y1 = {z['y1']}, .aantalKorven = {len(z['korven'])}, .aantalTouwen = {len(z['touwen'])},\n        .korven = {ce(k['cel'] for k in z['korven'])},\n        .touwen = {ce(k['cel'] for k in z['touwen'])},\n        .groepen = {{{', '.join(str(k['g']) for k in z['touwen'])}}}, .deur = {z['dg']},\n    }},\n" for z in Z['zalen'])+'};\n'
    s+='\nstatic const u8 sLeiderKorven[][2] = '+ce(Z['leiderkorven'])+';\n'
    s+='\n// soort (kruit, as, roet) x verbindingen (1 noord, 2 zuid, 4 west, 8 oost) x vier tegels\nstatic const u16 sSpoorTegels[3][16][4] =\n{\n'+''.join('    {\n'+''.join('        {'+', '.join(f'0x{v:04X}' for v in Z['kruit'][q*16+m])+'},\n' for m in range(16))+'    },\n' for q in range(3))+'};\n'
    open(R+'src/data/gym_lont.h','w').write(s)
MERK=('a red triangle','a blue circle','a purple square','a yellow diamond','a green plus')      # volgorde van MERK in lont.py
def uitleg(Z,vlag,sign,T,E,N):
    """A op een korf, touw, brug of hek zegt wat eraan vastzit en wat er gebeurt als het brandt"""
    s='';t='';bg=[]
    def bord(n,cellen,vl,voor,na):
        nonlocal s,t; t+=T(n,voor)+(T(n+'Na',na) if na else ''); [bg.append(sign(*c,E(n))) for c in cellen]
        s+=f'{E(n)}::\n\tlockall\n\tgoto_if_set {vl}, {E(n+"Na")}\n\tmsgbox {N}_Text_{n}, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n{E(n+"Na")}::\n'+(f'\tmsgbox {N}_Text_{n}Na, MSGBOX_DEFAULT\n' if na else '')+'\treleaseall\n\tend\n\n'
    for i,z in enumerate(Z['zalen'],1):
        bord(f'Korf{i}',[k['cel'] for k in z['korven']],vlag[z['dg']],'A bowl of coals with a bit of rope hanging out.|A burning trail past that rope would light it.','The bowl is burning nicely.')
        for d in z['doelen']:
            m=MERK[d['n']]; hek=d['s']=='v'; q=next(k for k in z['touwen'] if k['g']==d['g']); g=d['g']
            bord(f'Touw{g}',[q['cel']],vlag[g],f'A rope, marked with {m}.|'+('It holds down the gate with the same sign. If it burns, the gate jumps up.' if hek else 'It holds up the bridge with the same sign. If it burns, the bridge drops.'),'Only a burnt end is left. '+('The gate is up.' if hek else 'The bridge is down.'))
            if hek: bord(f'Hek{g}',[d['plaat']],vlag[g],f'There is a gate in the floor here. The rope with {m} holds it down.',f'The gate is up. The rope with {m} is gone.')
            else: bord(f'Brug{g}',[d['cel'][0],d['cel'][-1]],vlag[g],f'The bridge is up. The rope with {m} is holding it.',None)
    return bg,s,t
# wie in een nis staat, vecht: (uiterlijk, naam, team, begin, verloren). Zij zien alleen de cel recht voor zich, dus ze lopen nooit en blokkeren niets; hun oude tip (MENSEN in lont.py) komt na het gevecht
TRAINERS=dict(hiker=('hik','Crisanto','SLUGMA 26,TORKOAL 27',"You there, with the leaky bag! Nobody walks past my corner for free!","Burnt out."),
 expert_f=('exf','Herminia','HOUNDOOM 27,CARKOL 28',"I have been baking pots for fifty years. You look a little raw to me.","Well done. And I mean that as a cook."),
 camper=('cam','Nando','SALANDIT 27,CHARCADET 28',"Zzz... I sleep with my eyes open... And I battle that way too... Zzz...","Zzz... Good match... Zzz..."))
def lont(Z,N,ID,h):
    obj,sign,tekst=h['obj'],h['sign'],h['tekst']; ob=[];bg=[];t='';s=''; KL='FLAG_LONT_KLAAR'; vlag={}
    for i,z in enumerate(Z['zalen'],1):
        for k in z['touwen']: vlag[k['g']]=f'FLAG_LONT_TOUW{k["g"]+1}'
        vlag[z['dg']]=f'FLAG_LONT_DEUR{i}'
    tabellen(Z,vlag); T=lambda n,x:tekst(f'{N}_Text_{n}',x); E=lambda n:f'{N}_EventScript_{n}'
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\tmap_script MAP_SCRIPT_ON_RESUME, {N}_OnResume\n\t.byte 0\n\n{N}_OnLoad:\n\tspecial LontLaden\n\tend\n\n{N}_OnResume:\n\tspecial LontHervat\n\tend\n\n'
    s+=f'{E("Vat")}::\n\tlockall\n\tspecial LontVat\n\tplayse SE_M_SAND_TOMB\n\tgoto_if_eq VAR_RESULT, 2, {E("VatKlaar")}\n\tgoto_if_ne VAR_RESULT, 3, {E("Niet")}\n\tmsgbox {N}_Text_Vat, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{E("VatKlaar")}::\n\tmsgbox {N}_Text_VatKlaar, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n{E("Niet")}::\n\treleaseall\n\tend\n\n{E("Kwijt")}::\n\tlockall\n\tplayse SE_M_SAND_ATTACK\n\tmsgbox {N}_Text_Kwijt, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{E("Mond")}::\n\tlockall\n\tspecial LontAansteken\n\tgoto_if_eq VAR_RESULT, FALSE, {E("MondLeeg")}\n\twaitstate\n\treleaseall\n\tend\n\n{E("MondLeeg")}::\n\tmsgbox {N}_Text_Mond, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{E("Emmer")}::\n\tlockall\n\tspecial LontIetsVerbrand\n\tgoto_if_eq VAR_RESULT, FALSE, {E("EmmerNiets")}\n\tmsgbox {N}_Text_Emmer, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tplayse SE_M_BUBBLE_BEAM\n\tspecial LontZaalTerug\n\tdelay 20\n\treleaseall\n\tend\n\n{E("EmmerNiets")}::\n\tmsgbox {N}_Text_EmmerNiets, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    t+=T('Vat','You pick up a bag of black powder. There is a hole in it.|That seems to be the idea.')+T('VatKlaar','The bowls are burning nicely. Better leave the powder alone.')+T('Kwijt','You leave the leaky bag behind and sweep up after yourself.')
    t+=T('Mond','The kiln is roaring. All it needs is a trail of powder that ends right here.')+T('Emmer','A bucket of water and a coil of new rope.|Put everything in this room back the way it was?')+T('EmmerNiets','A bucket of water. For emergencies, and for tea.')
    for z in Z['zalen']: bg+=[sign(*z['vat'],E('Vat'),'NORTH'),sign(*z['mond'],E('Mond'),'NORTH'),sign(*z['emmer'],E('Emmer'),'NORTH')]
    b_,s_,t_=uitleg(Z,vlag,sign,T,E,N); bg+=b_; s+=s_; t+=t_
    (ix,iy),(ux,uy)=Z['lift_in'],Z['lift_uit']
    s+=f'{E("LiftIn")}::\n\tlockall\n\tgoto_if_unset {KL}, {E("Vast")}\n\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {ux}, {uy+1}\n\twaitstate\n\treleaseall\n\tend\n\n{E("Vast")}::\n\tmsgbox {N}_Text_Vast, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{E("LiftUit")}::\n\tlockall\n\tsetflag {KL}\n\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {ix}, {iy+1}\n\twaitstate\n\treleaseall\n\tend\n\n'
    bg+=[sign(ix,iy,E('LiftIn')),sign(ux,uy,E('LiftUit'))]; t+=T('Vast','A lift for finished pots. It is parked at the top, and nobody up there is sending it down.')
    for i,(gfx,x,y,txt) in enumerate(Z['mensen'],1):
        if gfx in TRAINERS: kl,nm,team,in_,uit_=TRAINERS[gfx]; _,o_,s_,t_=h['trainer'](N,kl,nm,team,in_,uit_,txt,x,y,'MOVEMENT_TYPE_FACE_RIGHT' if gfx=='expert_f' else 'MOVEMENT_TYPE_FACE_DOWN'); ob.append(o_); s+=s_; t+=t_; continue
        slaapt=txt.startswith('Zzz'); ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,E(f'Npc{i}'),mv='MOVEMENT_TYPE_FACE_DOWN' if slaapt or i>1 else 'MOVEMENT_TYPE_LOOK_AROUND'))
        s+=f'{E(f"Npc{i}")}::\n'+(f'\tlockall\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_DEFAULT\n\treleaseall\n' if slaapt else f'\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n')+'\tend\n\n'; t+=T(f'Npc{i}',txt)
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,E('Podium'))); s+=f'{E("Podium")}::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=T('Podium','Reserved for the Gym Leader. The seat is still warm. So is everything else in here.')
    return ob,[('stad',*Z['mat'])],bg,s+t,[vlag[g] for g in sorted(vlag)]+[KL]
