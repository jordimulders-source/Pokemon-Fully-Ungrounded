"""Gym 6 (Bug, Rio de Saudade): De Stoet in de ROM. Aangeroepen via GYM in gymzalen.py; tekening en puzzel: tools/concept/kaarten/stoet.py, spelregels: src/gym_stoet.c.
Schrijft ook src/data/gym_stoet.h (trommels en poorten). De dansers staan vooraan in de objectenlijst: local id 1..STOET_DANSERS."""
import os
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
ZK=[f'FLAG_STOET_ZAAL{i}' for i in (1,2,3)]; HEK='FLAG_STOET_HEK'
# per danser: aanspreken, tekst als zijn zaal gehaald is
TEKST=[("Finally, somebody to follow! I have been standing here dressed as a leg.","We'll keep the drums warm. Go on!"),
 ("I'm the smallest, so I get to be anywhere. Right behind you!","That was only two of us. Imagine six!"),
 ("I danced in from the harbor. The wrong harbor, but the right party.","A sailor always knows his way out. This time somebody else did."),
 ("Watch the wings, honey. They took me a week.","Not a single feather lost. Well, scale. Bugs have scales."),
 ("Is there food at the end of this line? No? Oh well. I'm in.","I have found the food. It was behind the float."),
 ("I was hiding behind the bee. He's a good listener.","I told the bee everything."),
 ("Art is a line. Today it is a line with legs.",""),("I wore the wrong shoes. Let's go before I notice.",""),("I have been in this line since 1974. It has moved a little.",""),
 ("My float is around my waist. Budget cuts.",""),("Hands on shoulders, right? I practiced on my brother.",""),("If anyone asks, I'm segment six.","")]
def stoet(Z,N,ID,h):
    obj,warp,sign,tekst=h['obj'],h['warp'],h['sign'],h['tekst']; ob=[];wa=[];bg=[];s='';t=''
    DA=Z['dansers']; PO=sorted(Z['poorten'],key=lambda p:p['groep']); TR=Z['trommels']; NG=len(PO); vlag=[ZK[p['zaal']] if p['deur'] else HEK for p in PO]; wis=lambda e:Z['wissels'][str(e)]
    zet=lambda e,st:''.join(f'\tsetmetatile {x}, {y}, {m[st][0]}, {("FALSE","TRUE")[m[st][1]]}\n' for x,y,m in wis(e))
    # ---- warps: 0 = de mat (stad), dan per zaal de doorgang en de mat van de volgende zaal, dan de deur achterom
    wa.append(('stad',*Z['matten'][0]))
    for i,(x,y) in enumerate(Z['deuren']): n=len(wa); wa+=[warp(x,y,ID,n+1),warp(*Z['matten'][i+1],ID,n)]
    # ---- kaartscripts: gehaalde zalen blijven open, een halve zaal begint opnieuw
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {N}_OnTransition\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\t.byte 0\n\n{N}_OnTransition:\n\tcall_if_unset {ZK[2]}, {N}_HekDicht\n'+''.join(f'\tcall_if_set {ZK[z]}, {N}_Feest{z}\n' for z in (0,1))+f'\tend\n\n{N}_HekDicht:\n\tclearflag {HEK}\n\treturn\n\n'
    for z in (0,1): s+=f'{N}_Feest{z}:\n'+''.join(f'\tsetobjectxyperm {i}, {d["feest"][0]}, {d["feest"][1]}\n' for i,d in enumerate(DA,1) if d['zaal']==z)+'\treturn\n\n'
    s+=f'{N}_OnLoad:\n'+''.join(f'\tcall_if_set {v}, {N}_Poort{g}_Open\n' for g,v in enumerate(vlag))+'\tend\n\n'
    for g,p in enumerate(PO):                                   # doorgang open, trommels blijven ingedrukt
        s+=f'{N}_Poort{g}_Open:\n{zet(100+g,1)}'+''.join(zet(i,1) for i,q in enumerate(TR) if q['groep']==g)+'\treturn\n\n'
        omhoog=max(0,max(q['plek'][1] for q in TR if q['groep']==g)-p['plek'][1]-3); pan=lambda r:f'\twalk_fast_{r}\n'*omhoog; cam=omhoog>2
        s+=f'{N}_Movement_Kijk{g}:\n{pan("up")}\tstep_end\n\n{N}_Movement_Terug{g}:\n{pan("down")}\tstep_end\n\n' if cam else ''
        s+=f'{N}_EventScript_Poort{g}::\n\tlockall\n\tdelay 12\n\tplayse SE_SUCCESS\n\tdelay 20\n'+(f'\tspecial SpawnCameraObject\n\tapplymovement LOCALID_CAMERA, {N}_Movement_Kijk{g}\n\twaitmovement 0\n' if cam else '')+f'\tplayse SE_UNLOCK\n{zet(100+g,1)}\tspecial DrawWholeMapView\n\tdelay 30\n'+(f'\tapplymovement LOCALID_CAMERA, {N}_Movement_Terug{g}\n\twaitmovement 0\n\tspecial RemoveCameraObject\n' if cam else '')+(f'\tgoto {N}_EventScript_Vlinders\n\n' if p['deur'] and p['zaal']==2 else '\treleaseall\n\tend\n\n')
    # ---- slot: de rups gaat liggen en komt als vlinders overeind; ze fladderen de zaal uit
    s+=f'{N}_EventScript_Vlinders::\n\tmsgbox {N}_Text_Liggen, MSGBOX_DEFAULT\n\tclosemessage\n\tplayse SE_M_CHARM\n\tspecial Stoet_Cocons\n\tdelay 70\n'
    for n in range(6,0,-1): s+=f'\tsetvar VAR_0x8004, {n}\n\tspecial Stoet_Vlinder\n\tplayse SE_BALL_OPEN\n\tapplymovement VAR_0x8005, {N}_Movement_Uitkomen\n\tdelay 22\n'
    s+='\twaitmovement 0\n\tdelay 10\n\tplayse SE_APPLAUSE\n'
    for n in range(6,0,-1): s+=f'\tsetvar VAR_0x8004, {n}\n\tspecial Stoet_Vlinder\n\tapplymovement VAR_0x8005, {N}_Movement_Dans{n%2}\n\tdelay 14\n'
    s+='\twaitmovement 0\n'+''.join(f'\tremoveobject {i}\n' for i,d in enumerate(DA,1) if d['zaal']==2)+f'\tmsgbox {N}_Text_Weg, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{N}_Movement_Uitkomen:\n\tjump_in_place_down\n\twalk_in_place_fast_down\n\twalk_in_place_fast_down\n\tstep_end\n\n'
    for a,w in enumerate(('ulu ruu luu ruuuu','uul uur uul uruuu')): s+=f'{N}_Movement_Dans{a}:\n\twalk_in_place_fast_left\n\twalk_in_place_fast_right\n'+''.join('\twalk_fast_'+dict(u='up',l='left',r='right')[c]+'\n' for c in w if c!=' ')+'\tset_invisible\n\tstep_end\n\n'
    t+=tekst(f'{N}_Text_Liggen','The caterpillar is complete. It lies down on the floor.|Nobody told you about this part.')+tekst(f'{N}_Text_Weg','They have been working on those wings since last carnival.')
    # ---- dansers
    for i,d in enumerate(DA,1):
        z=d['zaal']; ob.append(obj('OBJ_EVENT_GFX_'+d['gfx'].upper(),*d['plek'],3,f'{N}_EventScript_Danser{i}',flag=ZK[2] if z==2 else '0',mv='MOVEMENT_TYPE_WALK_IN_PLACE_DOWN'))
        s+=f'{N}_EventScript_Danser{i}::\n\tlock\n\tfaceplayer\n'+(f'\tgoto_if_set {ZK[z]}, {N}_EventScript_Klaar{i}\n' if z<2 else '')
        s+=f'\tspecial Stoet_InStoet\n\tgoto_if_eq VAR_RESULT, TRUE, {N}_EventScript_Loslaten{z}\n\tmsgbox {N}_Text_Danser{i}, MSGBOX_DEFAULT\n'
        s+=f'\tcall {N}_EventScript_Gevecht{i}\n\tgoto {N}_EventScript_SluitAan\n\n'
        # HIER KOMT HET GEVECHT zodra er trainernummers vrij zijn: één regel vóór de return, bijv. trainerbattle_no_intro TRAINER_STOET_<i>, <verliestekst>
        s+=f'@ later: trainerbattle_no_intro vóór de return (gymzaal_stoet.py)\n{N}_EventScript_Gevecht{i}:\n\treturn\n\n'
        if z<2: s+=f'{N}_EventScript_Klaar{i}:\n\tmsgbox {N}_Text_Klaar{i}, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'; t+=tekst(f'{N}_Text_Klaar{i}',TEKST[i-1][1])
        t+=tekst(f'{N}_Text_Danser{i}',TEKST[i-1][0])
    s+=f'{N}_EventScript_SluitAan:\n\tclosemessage\n\tplayse SE_M_CHARM\n\tapplymovement VAR_LAST_TALKED, {N}_Movement_Hop\n\twaitmovement 0\n\tspecial Stoet_SluitAan\n\trelease\n\tend\n\n{N}_Movement_Hop:\n\tjump_in_place_down\n\tstep_end\n\n'
    # ---- opnieuw beginnen: aan de staart of aan het bordje naast de mat
    t+=tekst(f'{N}_Text_Loslaten','Stuck? We can all let go and start this room over.')+tekst(f'{N}_Text_Bord','A sign with an arrow going in a circle. The line lets go and everyone returns to their spot.|Start this room over?')
    for z in range(3):
        x,y=Z['start'][z]; s+=f'{N}_EventScript_Loslaten{z}::\n\tmsgbox {N}_Text_Loslaten, MSGBOX_YESNO\n\tgoto {N}_EventScript_Opnieuw{z}\n\n{N}_EventScript_Bord{z}::\n\tlockall\n\tmsgbox {N}_Text_Bord, MSGBOX_YESNO\n{N}_EventScript_Opnieuw{z}:\n\tgoto_if_eq VAR_RESULT, NO, {N}_EventScript_Niet\n\tclosemessage\n\tplayse SE_M_GUST\n\twarpsilent MAP_{ID}, {x}, {y}\n\twaitstate\n\treleaseall\n\tend\n\n'; bg.append(sign(*Z['bellen'][z],f'{N}_EventScript_Bord{z}'))
    s+=f'{N}_EventScript_Niet:\n\treleaseall\n\tend\n\n'
    # ---- deur achterom: van de zaal van de leader naar de ingang, en daarna ook terug
    (ix,iy),(vx,vy),(ux,uy),(wx,wy)=Z['ingang'],Z['ingang_voor'],Z['uitgang'],Z['uitgang_voor']
    s+=f'{N}_EventScript_Ingang::\n\tlockall\n\tgoto_if_unset {ZK[2]}, {N}_EventScript_Dicht\n\tplayse SE_DOOR\n\twarp MAP_{ID}, {wx}, {wy}\n\twaitstate\n\treleaseall\n\tend\n\n{N}_EventScript_Dicht:\n\tmsgbox {N}_Text_Dicht, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n{N}_EventScript_Uitgang::\n\tlockall\n\tplayse SE_DOOR\n\twarp MAP_{ID}, {vx}, {vy}\n\twaitstate\n\treleaseall\n\tend\n\n'
    bg+=[sign(ix,iy,f'{N}_EventScript_Ingang'),sign(ux,uy,f'{N}_EventScript_Uitgang')]; t+=tekst(f'{N}_Text_Dicht','Backstage. A note says: "Butterflies only."')
    for i,(gfx,x,y,txt) in enumerate(Z['mensen'],1): ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,f'{N}_EventScript_Npc{i}',mv='MOVEMENT_TYPE_LOOK_AROUND')); s+=f'{N}_EventScript_Npc{i}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'; t+=tekst(f'{N}_Text_Npc{i}',txt)
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,f'{N}_EventScript_Podium')); s+=f'{N}_EventScript_Podium::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=tekst(f'{N}_Text_Podium','Reserved for the Gym Leader. Somebody has already spilled confetti on it.')
    # ---- tabel voor src/gym_stoet.c
    c='// Gemaakt door tools/grounded/maptools/gymzaal_stoet.py\n#define STOET_DANSERS '+str(len(DA))+'\n\n'+''.join(f'extern const u8 {N}_EventScript_Poort{g}[];\n' for g in range(NG))
    c+='\nstatic const struct StoetTrom sStoetTrommels[] =\n{\n'+''.join(f'    {{{q["plek"][0]}, {q["plek"][1]}, {q["groep"]}, {wis(i)[0][2][0][0]}, {wis(i)[0][2][1][0]}}},\n' for i,q in enumerate(TR))+'};\n\nstatic const struct StoetGroep sStoetGroepen[] =\n{\n'+''.join(f'    {{{v}, {N}_EventScript_Poort{g}}},\n' for g,v in enumerate(vlag))+'};\n'
    open(R+'src/data/gym_stoet.h','w').write(c)
    assert all(len(wis(i))==1 for i in range(len(TR)))
    return ob,wa,bg,s+t,ZK+[HEK]
