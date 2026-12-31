"""Gym 5, De Veelvraat, in de ROM: objecten, borden en scripts voor sielo_wereld.py, plus de tabellen voor src/gym_veelvraat.c (src/data/gym_veelvraat.h).
De zalen komen uit tools/concept/kaarten/veelvraat.py; meelopen, slikken en spugen zitten in src/gym_veelvraat.c."""
import os
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; B,HZ,OX=13,9,1
# per trainer (in de volgorde van de zalen): sleutel uit KL, naam, team, aanspreken, verloren, als hij de bek in moet, vanuit de buik (eerste keer), als Gulpin er niet bij is, als hij vol is
TR=[('sai','Nazario','TENTACRUEL 44,QWILFISH 45',"I work the docks. Heavy lifting, rough seas, bad coffee.|A Gym does not scare me.","All right. That scared me a little.","You need something heavy? Say no more.","It is roomier than my cabin.","I am good for eighty kilos. You just need someone to carry me.","It has no room left? I can wait. I am paid by the hour."),
    ('hik','Epifanio','GARBODOR 45,WEEZING 44',"I am holding up this wall. If I leave, someone has to do it for me.|Can you hold up a wall?","The wall is fine. I am not.","Inside? Is it dry in there?","It is not dry in here.","I would move, but I would only go and lean on something else.","Full? Then I will keep holding this wall."),
    ('bea','Candela','SEVIPER 45,SALAZZLE 46',"I came here for a mud bath. They sent me to the wrong building.|Nobody has said sorry yet.","I am still waiting for that sorry.","Fine. This is the closest thing to a mud bath today.","My skin has never been this soft!","No Gulpin, no treatment. I have an appointment.","Fully booked? Typical."),
    ('sci','Fulgencio','TOXICROAK 45,DRAPION 46',"I have a theory about how much fits in one Gulpin.|It is not finished. Neither am I.","Now I am finished. The theory is not.","At last! Field work!","Two. The answer is two!","I need a Gulpin for this. It is all in the theory.","See? Two. Please write that down.")]
def tabellen(Z,ids,vlag):
    s='// Gemaakt door tools/grounded/maptools/gymzaal_veelvraat.py; niet met de hand wijzigen.\n'; w=Z['wissels']; tel=''
    for g in sorted(map(int,w)): s+=f'static const struct VeelWissel sWissels{g}[] =\n{{\n'+''.join(f'    {{{x}, {y}, {{'+', '.join(f'0x{a|b<<10:X}' for a,b in v)+'}},\n' for x,y,v in w[str(g)])+'};\n'
    for z,q in enumerate(Z['zalen']):
        g=q['g']; k=''.join('#' if c in '#DK' else '.' if c in 'VT' else c for c in g); c=lambda x,y:y*B+x
        t=''.join(f"        {{'{a}', {g.index(a)}, ARRAY_COUNT(sWissels{e}), sWissels{e}}},\n" for a,e in q['groep'].items())
        tel+=f'    {{\n        .kaart = "{k}",\n        .tegels =\n        {{\n'+t.replace('        {','            {')+f"        }},\n        .aantal = {len(q['groep'])}, .dingen = {len(q['dingen'])}, .y0 = {q['y0']}, .gulpinId = {ids[z][0]}, .dingId = {{{', '.join(map(str,ids[z][1:]))}}}, .dingCel = {{{', '.join(str(c(x,y)) for x,y,_ in q['dingen'])}}},\n        .gulpin = {c(*Z['gulpin'])}, .vlag = {vlag[z]},\n    }},\n"
    open(R+'src/data/gym_veelvraat.h','w').write(s+'\nstatic const struct VeelZaal sZalen[ZALEN] =\n{\n'+tel+'};\n')
def loopbaar(q):
    """een gehaalde zaal (poorten open, gat dicht, alles terug op zijn plek) moet van onder naar boven te lopen zijn"""
    g=q['g']; van={(6,8)}; r=[(6,8)]
    for x,y in r:
        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=a<B and 0<=b<HZ and g[b*B+a] in '.ABabG' and (a,b) not in van: van.add((a,b)); r.append((a,b))
    return (6,0) in van
def veelvraat(Z,N,ID,h):
    obj,sign,tekst=h['obj'],h['sign'],h['tekst']; ob=[];bg=[];t='';s=''; vlag=[f'FLAG_VEELVRAAT_ZAAL{z+1}' for z in range(3)]; ids=[]; n=0
    T=lambda k,x:tekst(f'{N}_Text_{k}',x); E=lambda k:f'{N}_EventScript_{k}'; toon=lambda k:f'\tmsgbox {N}_Text_{k}, MSGBOX_DEFAULT\n'; klaar='\treleaseall\n\tend\n\n'
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {N}_OnTransition\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\tmap_script MAP_SCRIPT_ON_RESUME, {N}_OnResume\n\t.byte 0\n\n'+''.join(f'{N}_{a}:\n\tspecial Veel_{b}\n\tend\n\n' for a,b in (('OnTransition','Overgang'),('OnLoad','Laden'),('OnResume','Hervat')))
    for z,q in enumerate(Z['zalen']):
        assert loopbaar(q),z; gx,gy=Z['gulpin']; ob.append(obj('OBJ_EVENT_GFX_VEEL_GULPIN',gx+OX,gy+q['y0'],3,E('Gulpin'),mv='MOVEMENT_TYPE_NONE')); ids.append([len(ob)]); k=0
        for x,y,c in q['dingen']:
            X,Y=x+OX,y+q['y0']
            if c=='V': ob.append(obj('OBJ_EVENT_GFX_VEEL_VAT',X,Y,3,E('Vat'),mv='MOVEMENT_TYPE_NONE')); ids[z].append(len(ob)); continue
            gfx,kant=q['trainers'][k]; k+=1; kl,nm,team,intro,verlies,erin,buik,weg,vol=TR[n]; n+=1; tid,_,_,tt=h['trainer'](N,kl,nm,team,None,verlies); t+=tt+T(nm+'Intro',intro)+T(nm+'Erin',erin)+T(nm+'Buik',buik)+T(nm+'Weg',weg)+T(nm+'Vol',vol)
            ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),X,Y,3,E(nm),mv=f'MOVEMENT_TYPE_FACE_{kant}')); ids[z].append(len(ob))
            s+=f'{E(nm)}::\n\tlockall\n\tfaceplayer\n\tgoto_if_defeated {tid}, {E(nm+"Na")}\n{toon(nm+"Intro")}\ttrainerbattle_no_intro {tid}, {N}_Text_{nm}Defeat\n\tgoto {E(nm+"Klaar")}\n\n{E(nm+"Klaar")}::\n{toon(nm+"Weg")}{klaar}'
            s+=f'{E(nm+"Na")}::\n\tspecial Veel_Kan\n\tgoto_if_eq VAR_RESULT, 1, {E(nm+"Klaar")}\n\tgoto_if_eq VAR_RESULT, 2, {E(nm+"Vol")}\n\tgoto_if_eq VAR_0x8005, FALSE, {E(nm+"Weer")}\n{toon(nm+"Erin")}\tclosemessage\n\tspecial Veel_Slik\n\twaitstate\n\tdelay 10\n{toon(nm+"Buik")}{klaar}{E(nm+"Weer")}::\n\tspecial Veel_Slik\n\twaitstate\n{klaar}{E(nm+"Vol")}::\n{toon(nm+"Vol")}{klaar}'
        for i,c in enumerate(q['g']):
            if c in 'KG': bg.append(sign(i%B+OX,i//B+q['y0'],E(dict(K='Kier',G='Gat')[c])))
            if c in 'AB': bg.append(sign(i%B+OX,i//B+q['y0'],E('Poort')))
    tabellen(Z,ids,vlag)
    cry='\tplaymoncry SPECIES_GULPIN, CRY_MODE_NORMAL\n'
    s+=f'{E("Vat")}::\n\tlockall\n\tspecial Veel_Kan\n\tgoto_if_eq VAR_RESULT, 1, {E("VatWeg")}\n\tgoto_if_eq VAR_RESULT, 2, {E("Vol")}\n\tspecial Veel_Slik\n\twaitstate\n{klaar}{E("VatWeg")}::\n{toon("VatWeg")}{klaar}{E("Vol")}::\n{cry}{toon("Vol")}\twaitmoncry\n{klaar}'
    s+=f'{E("Gulpin")}::\n\tlockall\n\tspecial Veel_Gulpin\n\tgoto_if_eq VAR_RESULT, 2, {E("GulpinGat")}\n\tgoto_if_eq VAR_0x8005, 0, {E("Wissel")}\n\tcopyvar VAR_0x8006, VAR_RESULT\n\tcall_if_eq VAR_RESULT, 0, {E("KeuzeWacht")}\n\tcall_if_eq VAR_0x8006, 1, {E("KeuzeMee")}\n\tgoto_if_eq VAR_RESULT, 0, {E("Spuug")}\n\tgoto_if_eq VAR_RESULT, 1, {E("Wissel")}\n{klaar}'
    s+=''.join(f'{E(k)}::\n\tdynmultichoice 0, 0, FALSE, 2, 0, DYN_MULTICHOICE_CB_NONE, {N}_Text_KeuzeSpuug, {N}_Text_{k}\n\treturn\n\n' for k in ('KeuzeWacht','KeuzeMee'))
    s+=f'{E("Spuug")}::\n\tspecial Veel_Spuug\n\tgoto_if_eq VAR_RESULT, FALSE, {E("GeenPlek")}\n\twaitstate\n{klaar}{E("GeenPlek")}::\n{toon("GeenPlek")}{klaar}'
    s+=f'{E("Wissel")}::\n\tspecial Veel_Wissel\n\tspecial Veel_Gulpin\n{cry}\tgoto_if_eq VAR_RESULT, 1, {E("Wacht")}\n{toon("Mee")}\twaitmoncry\n{klaar}{E("Wacht")}::\n{toon("Wacht")}\twaitmoncry\n{klaar}{E("GulpinGat")}::\n{toon("GulpinGat")}{klaar}'
    s+=f'{E("Kier")}::\n\tlockall\n\tspecial Veel_Kier\n'+''.join(f'\tgoto_if_eq VAR_RESULT, {i}, {E(k)}\n' for i,k in ((1,'KierWeg'),(2,'KierDik'),(3,'KierVol'),(4,'GeenPlek')))+f'\twaitstate\n{klaar}'+''.join(f'{E(k)}::\n{toon(k)}{klaar}' for k in ('KierWeg','KierDik','KierVol'))
    s+=f'{E("Gat")}::\n\tlockall\n\tspecial Veel_Gat\n'+''.join(f'\tgoto_if_eq VAR_RESULT, {i}, {E(k)}\n' for i,k in ((1,'GatWeg'),(2,'GatDun'),(3,'GulpinGat')))+f'\twaitstate\n{klaar}'+''.join(f'{E(k)}::\n{toon(k)}{klaar}' for k in ('GatWeg','GatDun'))+f'{E("Poort")}::\n\tlockall\n{toon("Poort")}{klaar}'
    t+=T('VatWeg','An empty barrel. It is far too heavy for you, but Gulpin would not mind.')+T('Vol','Gulpin is full. It has two things inside, and it is very happy about both.')+f'{N}_Text_KeuzeSpuug:\n\t.string "Spit it out$"\n\n{N}_Text_KeuzeWacht:\n\t.string "Wait here$"\n\n{N}_Text_KeuzeMee:\n\t.string "Come along$"\n\n'
    t+=T('GeenPlek','There is no room behind Gulpin. It holds it in.')+T('Mee','Gulpin is coming along!')+T('Wacht','Gulpin sits down and waits.')+T('GulpinGat','Gulpin fits the hole exactly. It looks proud. You can walk over it.')
    t+=T('KierWeg','A crack in the wall. You will never fit through there. Something soft might.')+T('KierDik','Gulpin pushes its face into the crack. It is too fat right now. It has something inside.')+T('KierVol','Something is standing right behind the crack. Gulpin cannot get through.')
    t+=T('GatWeg','A hole in the floor. It is too wide to step over.')+T('GatDun','Gulpin looks at the hole. It would fall right through. It needs to be a lot rounder.')+T('Poort','A steel gate. It opens when the plate with the same sign goes down. You are too light for that.')
    lift=lambda x,y:f'\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {x}, {y}\n\twaitstate\n{klaar}'
    (ix,iy),(ux,uy)=Z['lift_in'],Z['lift_uit']; y0=[q['y0'] for q in Z['zalen']]; MX=OX+6
    s+=f'{E("LiftIn")}::\n\tlockall\n'+''.join(f'\tgoto_if_set {vlag[z]}, {E(f"LiftNaar{z+2}")}\n' for z in (2,1,0))+f'{toon("Vast")}{klaar}'
    s+=''.join(f'{E(f"LiftNaar{z}")}::\n{lift(*p)}' for z,p in ((2,(MX,y0[1]+8)),(3,(MX,y0[2]+8)),(4,(ux,uy+1))))+f'{E("LiftUit")}::\n\tlockall\n{lift(ix,iy+1)}'
    bg+=[sign(ix,iy,E('LiftIn'),'NORTH'),sign(ux,uy,E('LiftUit'),'NORTH')]; t+=T('Vast','A freight lift. It only goes to rooms you have already walked to. House rules.')
    for i,(gfx,x,y,_) in enumerate(Z['mensen'],1): ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,E(f'Npc{i}'),mv='MOVEMENT_TYPE_LOOK_AROUND')); s+=f'{E(f"Npc{i}")}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'
    t+=T('Npc1',"Hey there! This place used to be a distillery. The Gulpin stayed. There is one in every room, and it will follow you.|It swallows barrels whole. Trainers too, once you have beaten them. Nobody gets hurt. Everybody gets sticky.|Empty, it fits through a crack. With something inside, it is heavy. With two things inside, it is as round as the holes in our floor.|Talk to it if you want something back.")
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,E('Podium'))); s+=f'{E("Podium")}::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=T('Podium','Reserved for the Gym Leader.')
    return ob,[('stad',*Z['mat'])],bg,s+t,vlag
