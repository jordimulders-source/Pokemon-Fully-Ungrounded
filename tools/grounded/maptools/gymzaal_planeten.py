"""Gym 8, De Planeten, in de ROM: objecten, borden en scripts voor sielo_wereld.py, plus de tabellen voor src/gym_planeten.c (src/data/gym_planeten.h).
De zaal komt uit tools/concept/kaarten/planeten.py, de bollen uit planeten_bollen.py; klok, planeten en sprongen zitten in src/gym_planeten.c."""
import os
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
FL=['FLAG_PLANETEN_ZAAL1','FLAG_PLANETEN_ZAAL2','FLAG_PLANETEN_KLAAR']   # zaal 1, 2 en 3 gehaald
VL=lambda b:f'FLAG_PLANETEN_{b["naam"].upper()}_WEG'                       # bewoner verslagen: zijn planeet is vrij
def tabellen(Z,N):
    GZ=['aarde','zand','ijs','gas','lava','goud','snoep','jungle','stad']; s='// Gemaakt door tools/grounded/maptools/gymzaal_planeten.py; niet met de hand wijzigen.\n'
    s+=f'#define PLANETEN_KLOK {Z["klok"]}\n#define PLATEAU_BREED {Z["plateau"]}\n#define GAT_X {Z["W"]//2}\n\n'+''.join(f'extern const u8 {N}_EventScript_Gat{z}[];\n' for z in range(3))+''.join(f'extern const u8 {N}_EventScript_{b["naam"]}[];\n' for b in Z['trainers'] if 'x' not in b)+'\n'
    for i,b in enumerate(Z['banen']): s+=f'static const s8 sBaan{i}[][2] =\n{{\n'+''.join('    '+' '.join('{%d, %d},'%tuple(c) for c in b[k:k+10])+'\n' for k in range(0,len(b),10))+'};\n'
    s+='\nstatic const struct PlBaan sBanen[] =\n{\n'+''.join(f'    {{sBaan{i}, ARRAY_COUNT(sBaan{i})}},\n' for i in range(3))+'};\n\nenum\n{\n'+''.join(f'    GEZICHT_{g.upper()},\n' for g in GZ)+'};\n\n'
    s+=''.join(f'static const u8 sTextuur_{g}[] = INCBIN_U8("graphics/gym_planeten/{g}.bin");\nstatic const u16 ALIGNED(4) sPalet_{g}[] = INCBIN_U16("graphics/gym_planeten/{g}.gbapal.bin");\n' for g in GZ)+'\nstatic const struct PlGezicht sGezichten[] =\n{\n'+''.join(f'    [GEZICHT_{g.upper()}] = {{sTextuur_{g}, sPalet_{g}}},\n' for g in GZ)+'};\n\n'
    s+='static const struct PlZaal sZalen[] =\n{\n'
    for z,q in enumerate(Z['zalen']):
        s+=f'    {{\n        .gatY = {q["y"]}, .plateauY = {q["py"]}, .buiten = {q["buiten"]}, .aantal = {len(q["p"])}, .aantalPuin = {len(q["puin"])},\n        .richting = {{{", ".join(map(str,q["dir"]))}}},\n        .planeten =\n        {{\n'
        B=next((b for b in Z['trainers'] if b['zaal']==z and 'x' not in b),None)
        for i,p in enumerate(q['p']): s+=f'            {{.baan = {p[0]}, .begin = {p[1]}, .gezicht = GEZICHT_{p[2].upper()}'+(f', .bewoner = OBJ_EVENT_GFX_{B["gfx"].upper()}, .vlag = {VL(B)}, .script = {N}_EventScript_{B["naam"]}' if len(p)>3 else '')+'},\n'
        s+='        },\n        .puin = {'+', '.join('{%d, %d}'%tuple(c) for c in q['puin'])+f'}},\n        .script = {N}_EventScript_Gat{z},\n    }},\n'
    s+='};\n\n// de schijf van het zwarte gat: zes stappen in twee tinten, als plek in de achtergrondpaletten\nstatic const u8 sSchijf[12] = {'+', '.join(f'{p*16+i}' for p,i in Z['schijf'])+'};\n'
    open(R+'src/data/gym_planeten.h','w').write(s)
def planeten(Z,N,ID,h):
    obj,sign,tekst=h['obj'],h['sign'],h['tekst']; ob=[];bg=[];t='';s=''; tabellen(Z,N); T=lambda n,x:tekst(f'{N}_Text_{n}',x); E=lambda n:f'{N}_EventScript_{n}'; A=Z['aankomst']; ph=Z['poort_hal']
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_RESUME, {N}_OnResume\n\t.byte 0\n\n{N}_OnResume:\n\tspecial PlanetenHervat\n\tend\n\n{E("Niet")}::\n\treleaseall\n\tend\n\n'
    naar=lambda x,y,spin=False:f'\t{"warpspinenter" if spin else "warp"} MAP_{ID}, {x}, {y}\n\twaitstate\n\treleaseall\n\tend\n\n'
    for z in range(3): s+=f'{E(f"Gat{z}")}::\n\tlockall\n\tsetflag {FL[z]}\n\tplayse SE_WARP_IN\n\tfadescreen FADE_TO_BLACK\n'+naar(*A[z+1])          # het gat in: naar het volgende plateau
    # de koperen ringen: vanuit elke zaal naar de hal, en vanuit de hal naar de verste zaal
    for i,(x,y) in enumerate(Z['poort']): bg+=[sign(x+d,y,E('Terug')) for d in (0,1)]
    s+=f'{E("Terug")}::\n\tlockall\n\tmsgbox {N}_Text_Terug, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tplayse SE_WARP_IN\n'+naar(ph[0],ph[1]+1)
    bg+=[sign(ph[0]+d,ph[1],E('Ring')) for d in (0,1)]
    s+=f'{E("Ring")}::\n\tlockall\n'+''.join(f'\tgoto_if_set {FL[z]}, {E(f"Ring{z}")}\n' for z in (2,1,0))+f'\tmsgbox {N}_Text_RingDicht, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    for z in range(3): s+=f'{E(f"Ring{z}")}::\n\tmsgbox {N}_Text_Ring, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tplayse SE_WARP_IN\n'+naar(*A[z+1])
    t+=T('Terug','The ring hums. On the other side you can see the entrance hall, and a very tidy bookcase.|Step through?')+T('Ring','The ring hums. On the other side is the farthest place you have reached.|Step through?')+T('RingDicht','A brass ring with stars in it. It only leads to places you have already been.|So far that is this hall.')
    for z,q in enumerate(Z['zalen']):
        bg+=[sign(Z['model'][z][0]+d,Z['model'][z][1],E(f'Model{z}')) for d in (0,1)]+[sign(Z['kijker'][z][0]+d,Z['kijker'][z][1],E(f'Kijker{z}')) for d in (0,1)]
        s+=f'{E(f"Model{z}")}::\n\tlockall\n\tmsgbox {N}_Text_Model, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tplayse SE_SWITCH\n\tdelay 10\n'+naar(*A[z])
        n=q['py']+4-q['y']; s+=f'{E(f"Kijker{z}")}::\n\tlockall\n\tmsgbox {N}_Text_Kijker, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tspecial SpawnCameraObject\n\tapplymovement LOCALID_CAMERA, {N}_Movement_Kijk{z}\n\twaitmovement 0\n\tspecial RemoveCameraObject\n\treleaseall\n\tend\n\n{N}_Movement_Kijk{z}:\n'+'\twalk_fast_up\n'*n+'\tdelay_16\n'*6+('\twalk_fast_up\n'*3+'\tdelay_16\n'*4+'\twalk_fast_down\n'*3)*(z>0)+'\twalk_fast_down\n'*n+'\tstep_end\n\n'
    t+=T('Model','A little model of this room. Turn the crank and every planet goes back to where it started.|Turn it?')+T('Kijker','A big brass telescope. It takes coins, but somebody has jammed the slot open.|Look at the black hole?')
    for i,(gfx,x,y,txt) in enumerate(Z['mensen'],1): ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,E(f'Npc{i}'),mv='MOVEMENT_TYPE_LOOK_AROUND')); s+=f'{E(f"Npc{i}")}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'; t+=T(f'Npc{i}',txt)
    for b in Z['trainers']:
        nm=b['naam']
        if 'x' in b: _,o,c,x_=h['trainer'](N,b['kl'],nm,b['team'],b['intro'],b['verlies'],b['na'],b['x'],b['y'],b['mv'],b['zicht']); ob.append(o); s+=c; t+=x_; continue
        # bewoner van een planeet: vecht vanaf de planeet (of het plateau) ernaast, daarna zweeft hij weg en is zijn planeet vrij (src/gym_planeten.c kijkt naar de vlag)
        tid,_,_,x_=h['trainer'](N,b['kl'],nm,b['team'],verlies=b['verlies']); t+=x_+T(nm+'Intro',b['intro'])+T(nm+'Post',b['na'])
        s+=f'{E(nm)}::\n\tlockall\n\tplayse SE_SELECT\n\tmsgbox {N}_Text_{nm}Intro, MSGBOX_DEFAULT\n\tclosemessage\n\ttrainerbattle_no_intro {tid}, {N}_Text_{nm}Defeat\n\tmsgbox {N}_Text_{nm}Post, MSGBOX_DEFAULT\n\tclosemessage\n\tsetflag {VL(b)}\n\tplayse SE_M_ROCK_THROW\n\tdelay 50\n\treleaseall\n\tend\n\n'
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,E('Podium'))); s+=f'{E("Podium")}::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=T('Podium','Reserved for the Gym Leader. Back in five minutes, says a note. The date on it is next year.')
    return ob,[('stad',*Z['mat'])],bg,s+t,FL+[VL(b) for b in Z['trainers'] if 'x' not in b]
