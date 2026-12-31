"""Gym 2, De Ontdooiers, in de ROM: objecten, borden en scripts voor sielo_wereld.py, plus de tabellen voor src/gym_ontdooiers.c (src/data/gym_ontdooiers.h).
De zalen komen uit tools/concept/kaarten/ontdooiers.py, de blokken ijs uit ontdooiers_ijs.py; ontdooien, lopen en terugzetten zitten in src/gym_ontdooiers.c."""
import os,json
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
SOORT=dict(P='MENS',M='DUWER',T='TRAINER',Z='ZWEMMER'); DIR=dict(UP='DIR_NORTH',DOWN='DIR_SOUTH',LEFT='DIR_WEST',RIGHT='DIR_EAST')
# per zaal, in de volgorde van ZALEN: wat je op het ijs leest, wat hij zegt als hij ontdooit (midden in zijn zin), en wat hij daarna nog zegt
WIE=[[("A hiker, frozen mid-step. He has his eye on the lever.","...so I said: gloves! Always wear gloves! Now, that lever.","Where was I? Right. Gloves."),
      ("A Delibird, frozen mid-push. There is a sled right in front of its beak.",None,"The Delibird looks proud of its work."),
      ("A camper, frozen mid-step. He was about to charge straight ahead.","...and nobody gets past me! Huh. Did it get late?","I was going somewhere. This must be it.")],
     [("A picnicker, frozen mid-step. She was about to take one step forward. Just the one.","...and with one more step, I win! Wait, who are you?","I did take that step, though."),
      ("A Spheal, stuck in an ice floe. It was swimming up the stream.|The floe looks thick enough to walk on.",None,None),
      ("A Teddiursa, frozen mid-push. The sled in front of it points straight at the fence.",None,"The Teddiursa parked the sled against the fence. It is very proud."),
      ("A Snover, stepping out of line. It looks like it was done waiting.",None,"The Snover likes this corner a lot better."),
      ("An old man, frozen mid-stride. He is staring at the lever on the far side of the room.|There is quite a line in front of him.","...forty years I have pulled that lever, and I will pull it today!","That is as far as I go. My knees are still frozen.")],
     [("A man, frozen mid-step. He was marching to the edge of the water.","...and I have never been cold in my life! Oh. Hello.","I will just stand here and look at the water for a while."),
      ("A Spheal, stuck in an ice floe. There is a lever at the end of the water, and the Spheal has seen it.",None,None),
      ("A Sneasel, ready to push whatever ends up in front of it.",None,"The Sneasel is looking for something else to push."),
      ("A girl on her way to the lever. She has not noticed the water in between.","...I will just grab that lever! Oh. Water.","My arms are too short. By about a room."),
      ("An old man on his way to the stove. There is a fence in between.|He does not look like someone who walks around things.","...the shortest route is a straight line!","The fence won."),
      ("A Mudbray, right behind a sled. Once it pushes, that sled will not stop on its own.",None,"The Mudbray is done. It did not check where the sled went."),
      ("A woman, frozen mid-step. She was walking away from the water.","...and nobody ever makes it across! Oh. You did.","Go on through. It only gets colder.")]]
# (kl, naam, team, verloren), per zaal en figuur. Ieder mens kan een trainer zijn; per zaal vechten er GEVECHTEN, en wie dat zijn loot de game per speelstand (Jordi, 30 dec: "dan maar willekeurig wie er gaat vechten")
GEVECHTEN=(1,1,2)
TRAINERS={(0,0):('hik','Hernando','MUDBRAY 20,SWINUB 20',"Cold hands. That must be it."),
          (1,4):('exp','Teodulo','TEDDIURSA 21,DELIBIRD 20',"Forty years, and now this."),
          (2,3):('las','Martina','SNOM 21,SPHEAL 22',"I should have stayed frozen!"),
          (2,4):('exp','Anacleto','SNOVER 22,SNEASEL 21',"I went straight for it. It did not work."),
          (0,2):('cam','Casimiro','SWINUB 20,SANDSHREW 20',"I was a lot better before I froze."),
          (1,0):('pic','Ofelia','SNOM 20,SNOVER 21',"My fingers are still stiff. That counts as an excuse."),
          (2,0):('kin','Remigio','SLUGMA 21,SPHEAL 21',"All right. Now I am a little cold."),
          (2,6):('cof','Leocadia','BERGMITE 22,SNEASEL 22',"That was over fast. And I just got moving again.")}
EERST="Hold on. You are a Trainer! Then that comes first."
AL_GEHAD="...wait. I already lost to you, didn't I?"
def tabellen(Z,B,ids,vlag):
    s='// Gemaakt door tools/grounded/maptools/gymzaal_ontdooiers.py; niet met de hand wijzigen.\n'; w=Z['wissels']; n=len(w)
    for g in range(n): s+=f'static const struct OntWissel sWissels{g}[] =\n{{\n'+''.join(f'    {{{x}, {y}, {{'+', '.join(f'0x{a|b<<10:X}' for a,b in v)+'}},\n' for x,y,v in w[str(g)])+'};\n'
    s+='\nstatic const struct OntGroep sGroepen[] =\n{\n'+''.join(f'    {{sWissels{g}, ARRAY_COUNT(sWissels{g})}},\n' for g in range(n))+'};\n\nstatic const struct SpriteFrameImage sBeelden_Blok[] =\n{\n'; begin=[0]
    for p,m in enumerate(B['n']): begin.append(begin[-1]+m*4); s+=''.join(f'    overworld_frame(sBlok{p}, 4, 8, {i}),\n' for i in range(m*4))
    s+='};\n'; tel=''
    for z,q in enumerate(Z['zalen']):
        s+=f'\nstatic const struct OntWie sWie{z}[] =\n{{\n'
        for i,(so,x,y,k,nm,dx) in enumerate(q['wie']): p,b=B['blok'].get(f'{z},{i}',(0,0)); gfx=f'OBJ_EVENT_GFX_{nm.upper()}' if so in 'PT' else f'OBJ_EVENT_GFX_SPECIES({nm.upper()})'; s+=f"    {{{SOORT[so]}, {x}, {y}, {DIR[k]}, {ids.get((z,i),0)}, {p}, {begin[p]+b}, {dx}, {gfx}}},\n"
        s+='};\n'; g=q['g']; po=[(i%13,i//13) for i,c in enumerate(g) if c in 'ABCabc']; mx,my=(min(a for a,_ in po)+max(a for a,_ in po))//2,(min(b for _,b in po)+max(b for _,b in po))//2; op=len(q['oplossing'])<<12|sum(i<<3*k for k,i in enumerate(q['oplossing'])); sl=[ids[z,'S',j] for j in range(g.count('S'))]
        assert len(q['brug'])<2 and len(q['schots'])<2; br=q['brug'][0] if q['brug'] else (0,0,'GEEN'); sc=q['schots'][0][1:] if q['schots'] else (0,0,'GEEN')
        tel+=f"    {{\n        .kaart = \"{g}\",\n        .wie = sWie{z}, .aantal = ARRAY_COUNT(sWie{z}), .y0 = {q['y0']}, .ketels = {q['K']}, .sleeen = {len(sl)}, .sleeId = {{{', '.join(map(str,sl))}}},\n        .ketelGroep = {q['ketel']}, .hendelGroep = {q['hendel']}, .kijkX = {mx}, .kijkY = {my}, .kijkBreed = {2 if len(po)>1 else 6}, .gevechten = {GEVECHTEN[z]},\n        .brug = {{{br[0]}, {br[1]}, {br[2]}}}, .schots = {{{sc[0]}, {sc[1]}, {sc[2]}}}, .oplossing = 0x{op:X}, .vlag = {vlag[z]},\n    }},\n"
    open(R+'src/data/gym_ontdooiers.h','w').write(s+'\nstatic const struct OntZaal sZalen[ZALEN] =\n{\n'+tel+'};\n')
def ontdooiers(Z,N,ID,h):
    obj,sign,tekst=h['obj'],h['sign'],h['tekst']; ob=[];bg=[];t='';s=''; vlag=[f'FLAG_ONTDOOIERS_ZAAL{z+1}' for z in range(3)]; ids={}; OX=1
    T=lambda n,x:tekst(f'{N}_Text_{n}',x); E=lambda n:f'{N}_EventScript_{n}'; B=json.load(open(R+'docs/concept/kaarten/gyms/zalen/ontdooiers/data/blokken.json'))
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {N}_OnTransition\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\tmap_script MAP_SCRIPT_ON_RESUME, {N}_OnResume\n\t.byte 0\n\n{N}_OnTransition:\n\tspecial Ontdooi_Overgang\n\tend\n\n{N}_OnLoad:\n\tspecial Ontdooi_Laden\n\tend\n\n{N}_OnResume:\n\tspecial Ontdooi_Hervat\n\tend\n\n'
    toon=lambda n:f'\tmsgbox {N}_Text_{n}, MSGBOX_DEFAULT\n'; klaar='\treleaseall\n\tend\n\n'
    for z,q in enumerate(Z['zalen']):
        for i,(so,x,y,k,nm,_) in enumerate(q['wie']):
            blok,zin,na=WIE[z][i]; n=f'Wie{z+1}_{i}'; sp=f'SPECIES_{nm.upper()}'; X,Y=x+OX,y+q['y0']; cry=f'\tplaymoncry {sp}, CRY_MODE_NORMAL\n'
            if so=='Z': bg.append(sign(X,Y,E(n)))
            else: ob.append(obj('OBJ_EVENT_GFX_ITEM_BALL',X,Y,3,E(n),mv=f'MOVEMENT_TYPE_FACE_{k}')); ids[z,i]=len(ob)
            t+=T(n,blok)+(T(n+'Zin',zin) if zin else '')+T(n+'Na',na or 'Nothing but water. The floe is gone, and so is the Spheal.')
            s+=f'{E(n)}::\n\tlockall\n\tsetvar VAR_0x8004, {i}\n\tspecial Ontdooi_Mag\n\tgoto_if_eq VAR_RESULT, 3, {E(n+"Na")}\n{toon(n)}\tgoto_if_eq VAR_RESULT, 2, {E("InDeWeg")}\n\tgoto_if_ne VAR_RESULT, 1, {E("Niet")}\n\tmsgbox {N}_Text_Schenk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tsetvar VAR_0x8004, {i}\n\tspecial Ontdooi_Smelt\n\twaitstate\n'.replace(toon(n)+'\tgoto_if_eq VAR_RESULT, 2',f'\tcopyvar VAR_0x8005, VAR_RESULT\n{toon(n)}\tgoto_if_eq VAR_0x8005, 2').replace('goto_if_ne VAR_RESULT, 1','goto_if_ne VAR_0x8005, 1')
            loop='\tclosemessage\n\tspecial Ontdooi_Loop\n\twaitstate\n'+klaar
            if so in 'PT':
                kl,naam,team,uit=TRAINERS[z,i]; tid,_,_,t_=h['trainer'](N,kl,naam,team,None,uit); t+=t_
                s+=f'\tsetvar VAR_0x8004, {i}\n\tspecial Ontdooi_Vecht\n\tgoto_if_eq VAR_RESULT, FALSE, {E(n+"Niet")}\n\tgoto_if_defeated {tid}, {E(n+"Al")}\n{toon(n+"Zin")}{toon("Eerst")}\ttrainerbattle_no_intro {tid}, {N}_Text_{naam}Defeat\n{loop}{E(n+"Al")}::\n{toon("AlGehad")}{loop}{E(n+"Niet")}::\n{toon(n+"Zin")}{loop}'
            else: s+=cry+'\twaitmoncry\n'+loop
            if so in 'PT': s+=f'{E(n+"Na")}::\n\tfaceplayer\n{toon(n+"Na")}{klaar}'
            else: s+=f'{E(n+"Na")}::\n'+(cry if na else '')+toon(n+'Na')+('\twaitmoncry\n' if na else '')+klaar
        for j,i in enumerate(i for i,c in enumerate(q['g']) if c=='S'): ob.append(obj('OBJ_EVENT_GFX_ITEM_BALL',i%13+OX,i//13+q['y0'],3,E('Slee'))); ids[z,'S',j]=len(ob)
        for i,c in enumerate(q['g']):
            if c in '123': bg.append(sign(i%13+OX,i//13+q['y0'],E('Hendel')))
            if c in 'ABCabc': bg.append(sign(i%13+OX,i//13+q['y0'],E('Balk')))
        bg+=[sign(x+OX,q['y0']+6,E('Kachel'),'NORTH') for x in (5,6,7)]
    tabellen(Z,B,ids,vlag)
    s+=f'{E("InDeWeg")}::\n{toon("InDeWeg")}{klaar}{E("Niet")}::\n{klaar}{E("Slee")}::\n\tlockall\n{toon("Slee")}{klaar}{E("Hendel")}::\n\tlockall\n{toon("Hendel")}{klaar}{E("Balk")}::\n\tlockall\n{toon("Balk")}{klaar}'
    s+=f'{E("Kachel")}::\n\tlockall\n\tspecial Ontdooi_Kachel\n\tgoto_if_eq VAR_RESULT, 1, {E("KachelHeb")}\n\tgoto_if_eq VAR_RESULT, 2, {E("KachelTerug")}\n\tgoto_if_eq VAR_RESULT, 3, {E("KachelKlaar")}\n\tplayse SE_SELECT\n{klaar}{E("KachelHeb")}::\n{toon("KachelHeb")}{klaar}{E("KachelKlaar")}::\n{toon("KachelKlaar")}{klaar}'
    s+=f'{E("KachelTerug")}::\n\tmsgbox {N}_Text_KachelTerug, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {E("Niet")}\n\tclosemessage\n\tplayse SE_M_ICY_WIND\n\tfadescreenspeed FADE_TO_WHITE, 0\n\tspecial Ontdooi_Terug\n\tdelay 8\n\tfadescreenspeed FADE_FROM_WHITE, 0\n{klaar}'
    t+=T('Schenk','Pour the hot water over the ice?')+T('AlGehad',AL_GEHAD)+T('Eerst',EERST)+T('InDeWeg','You are standing right in the way. Better pour it from another side.')+T('Slee','A crate of firewood on a sled. It is too heavy for you.')
    t+=T('Hendel','A lever, cold as ice. Your fingers would stick to it. The people here wear gloves.')+T('Balk','A beam in the floor. It goes up or down with the lever that has the same sign.')
    t+=T('KachelHeb','You already have a kettle. One is enough for one block of ice.')+T('KachelKlaar','The stove is humming. Everyone here is where they want to be. Best leave it that way.')+T('KachelTerug','You could open the window and let the cold in. Everyone would be frozen again, right where they were.|Do it?')
    lift=lambda x,y:f'\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {x}, {y}\n\twaitstate\n{klaar}'
    (ix,iy),(ux,uy)=Z['lift_in'],Z['lift_uit']; y0=[q['y0'] for q in Z['zalen']]; MX=OX+6
    s+=f'{E("LiftIn")}::\n\tlockall\n'+''.join(f'\tgoto_if_set {vlag[z]}, {E(f"LiftNaar{z+2}")}\n' for z in (2,1,0))+f'{toon("Vast")}{klaar}'
    s+=''.join(f'{E(f"LiftNaar{z}")}::\n{lift(*p)}' for z,p in ((2,(MX,y0[1]+8)),(3,(MX,y0[2]+8)),(4,(ux,uy+1))))+f'{E("LiftUit")}::\n\tlockall\n{lift(ix,iy+1)}'
    bg+=[sign(ix,iy,E('LiftIn'),'NORTH'),sign(ux,uy,E('LiftUit'),'NORTH')]; t+=T('Vast','A chairlift. It only goes to rooms you have already walked to. House rules.')
    for i,(gfx,x,y,_) in enumerate(Z['mensen'],1): ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,E(f'Npc{i}'),mv='MOVEMENT_TYPE_LOOK_AROUND')); s+=f'{E(f"Npc{i}")}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'
    t+=T('Npc1',"Hey there! Everyone in this Gym froze in the middle of something.|Take a kettle from the stove and pour it over a block of ice. One kettle, one block.|Once they thaw, they do exactly what they were about to do. They won't ask if it suits you.|So look which way they are facing first. Some of them are more useful frozen.")
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,E('Podium'))); s+=f'{E("Podium")}::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=T('Podium','Reserved for the Gym Leader. Someone has left a pair of mittens on it.')
    return ob,[('stad',*Z['mat'])],bg,s+t,vlag
