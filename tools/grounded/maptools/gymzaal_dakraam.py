"""Het Dakraam (gym 7, Switi Moksi City) in de ROM; tekening en puzzel: tools/concept/kaarten/dakraam.py. Wordt aangeroepen via gymzalen.GYM.
Een vlag per luik (luik 0 = geen vlag). Een touw: het oude luik gaat dicht en de planten krimpen, dan kijkt de camera naar het nieuwe luik en groeit alles daar in twee stappen.
Wie op een liftblad staat, gaat mee omhoog of omlaag."""
def dakraam(Z,N,ID,h):
    obj,sign,tekst=h['obj'],h['sign'],h['tekst']; ob=[];bg=[];s='';t=''; KL='FLAG_DAKRAAM_KLAAR'; GR=Z['groepen']; n=[len(l) for _,l in GR]; gz=lambda z:[g for g,(zz,_) in enumerate(GR) if zz==z]      # groep = luiken waarvan er steeds één open staat; zaal 3 heeft er twee
    F=lambda g,w:f'FLAG_DAKRAAM_ZAAL{GR[g][0]+1}_LUIK{GR[g][1][w]+1}'; vl=[F(z,w) for z in range(len(GR)) for w in range(1,n[z])]+[KL]; wa=[('stad',*Z['mat'])]
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\t.byte 0\n\n{N}_OnLoad:\n'+''.join(f'\tcall_if_set {F(z,w)}, {N}_Laad{z}_{w}\n' for z in range(len(GR)) for w in range(1,n[z]))+'\tend\n\n'
    def zet(label,z,van,naar):
        """cellen van zaal z die tussen twee standen verschillen"""
        c=[(x,y,m[naar]) for x,y,m in Z['wissels'][str(z)] if m[van]!=m[naar]]; assert c,label
        return f'{label}:\n'+''.join(f'\tsetmetatile {x}, {y}, {m[0]}, {("FALSE","TRUE")[m[1]]}\n' for x,y,m in c)+'\treturn\n\n'
    for z in range(len(GR)):
        for w in range(n[z]):
            s+=zet(f'{N}_Dicht{z}_{w}',z,w,4)+zet(f'{N}_Half{z}_{w}',z,4,5+w)+zet(f'{N}_Vol{z}_{w}',z,5+w,w)
            if w: s+=zet(f'{N}_Laad{z}_{w}',z,0,w)
    # het oude luik dicht: gedeeld per zaal; wie op het grote blad staat, zakt mee
    lift=lambda z,w:[l for l in Z['liften'] if l['groep']==[z,w]]
    for z in range(len(GR)):
        s+=f'{N}_Sluit{z}:\n'+''.join(f'\tgoto_if_set {F(z,w)}, {N}_Sluit{z}_{w}\n' for w in range(1,n[z]))+f'\tgoto {N}_Sluit{z}_0\n\n'
        for w in range(n[z]):
            s+=f'{N}_Sluit{z}_{w}:\n'+(f'\tclearflag {F(z,w)}\n' if w else '')+f'\tcall {N}_Dicht{z}_{w}\n\tplayse SE_M_ABSORB_2\n\tspecial DrawWholeMapView\n'
            for l in lift(z,w): x,y=l['hoog']; s+=f'\tcall_if_eq VAR_TEMP_2, {100*y+x}, {N}_Omlaag\n'
            s+='\tdelay 16\n\treturn\n\n'
    s+=f'{N}_Omlaag:\n\tapplymovement LOCALID_PLAYER, {N}_Movement_Omlaag\n\twaitmovement 0\n\treturn\n\n{N}_Movement_Omlaag:\n\tlock_facing_direction\n\twalk_down\n\twalk_down\n\tunlock_facing_direction\n\tstep_end\n\n'
    s+=f'{N}_Movement_Omhoog:\n\tlock_facing_direction\n\twalk_up\n\tunlock_facing_direction\n\tstep_end\n\n'
    # touwen
    kn=lambda v,r:0 if abs(v)<=r else v-r if v>0 else v+r; mv=lambda x,y:'\twalk_faster_right\n'*max(0,x)+'\twalk_faster_left\n'*max(0,-x)+'\twalk_faster_down\n'*max(0,y)+'\twalk_faster_up\n'*max(0,-y)
    for i,q in enumerate(Z['touwen']):
        z,w=q['groep']; x,y=q['plek']; e=f'{N}_EventScript_Touw{i}'; a,b=Z['luiken'][q['zaal']][q['luik']]; mx,my=a+2.5,b+2.5
        dx,dy=[int(v) for v in (kn(round(mx-x),3),kn(round(my-y-1),1))]                       # het hele vlak van 6x6 in beeld (scherm 15x10)
        s+=f'{e}::\n\tlockall\n'+(f'\tgoto_if_set {F(z,w)}, {N}_EventScript_AlOpen\n' if w else ''.join(f'\tgoto_if_set {F(z,j)}, {e}Trek\n' for j in range(1,n[z]))+f'\tgoto {N}_EventScript_AlOpen\n{e}Trek:\n')
        s+=f'\tgetplayerxy VAR_TEMP_0, VAR_TEMP_1\n\tcall {N}_Plaats\n\tplayse SE_SWITCH\n\tdelay 12\n\tcall {N}_Sluit{z}\n'
        mee=[l for l in lift(z,w) if q['kant'] and l['laag']==[x-q['kant'],y]]
        if mee: l=mee[0]; s+=f'\tgoto_if_eq VAR_TEMP_2, {100*l["laag"][1]+l["laag"][0]}, {e}Mee\n'
        kijk=dx or dy
        if kijk: s+=f'\tspecial SpawnCameraObject\n\tapplymovement LOCALID_CAMERA, {e}Kijk\n\twaitmovement 0\n'
        s+=f'\tplayse SE_M_MORNING_SUN\n\tcall {N}_Half{z}_{w}\n\tspecial DrawWholeMapView\n\tdelay 14\n\tplayse SE_M_PETAL_DANCE\n\tcall {N}_Vol{z}_{w}\n\tspecial DrawWholeMapView\n\tdelay {26 if kijk else 12}\n'
        if kijk: s+=f'\tapplymovement LOCALID_CAMERA, {e}Terug\n\twaitmovement 0\n\tspecial RemoveCameraObject\n'
        klaar=(f'\tsetflag {F(z,w)}\n' if w else '')+'\treleaseall\n\tend\n\n'; s+=klaar
        if mee: s+=f'{e}Mee:\n\tplayse SE_M_MORNING_SUN\n\tcall {N}_Half{z}_{w}\n\tspecial DrawWholeMapView\n\tapplymovement LOCALID_PLAYER, {N}_Movement_Omhoog\n\twaitmovement 0\n\tplayse SE_M_PETAL_DANCE\n\tcall {N}_Vol{z}_{w}\n\tspecial DrawWholeMapView\n\tapplymovement LOCALID_PLAYER, {N}_Movement_Omhoog\n\twaitmovement 0\n'+klaar
        if kijk: s+=f'{e}Kijk:\n{mv(dx,dy)}\tstep_end\n\n{e}Terug:\n{mv(-dx,-dy)}\tstep_end\n\n'
        bg.append(sign(x,y,e,'NORTH') if not q['kant'] else sign(x,y,e))
        if q['kant']: bg.append(sign(x,y-2,e,'EAST' if q['kant']>0 else 'WEST'))
    # VAR_TEMP_2 = 100*y+x als de speler op een liftblad staat, anders 0
    C={tuple(c) for l in Z['liften'] for c in (l['laag'],l['hoog'])}; Y=sorted({y for x,y in C})
    s+=f'{N}_Plaats:\n\tsetvar VAR_TEMP_2, 0\n'+''.join(f'\tcall_if_eq VAR_TEMP_1, {y}, {N}_Plaats{y}\n' for y in Y)+'\treturn\n\n'
    for y in Y: s+=f'{N}_Plaats{y}:\n'+''.join(f'\tcall_if_eq VAR_TEMP_0, {a}, {N}_Plaats{y}_{a}\n' for a,b in sorted(C) if b==y)+'\treturn\n\n'
    for a,b in sorted(C): s+=f'{N}_Plaats{b}_{a}:\n\tsetvar VAR_TEMP_2, {100*b+a}\n\treturn\n\n'
    s+=f'{N}_EventScript_AlOpen::\n\tmsgbox {N}_Text_AlOpen, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'; t+=tekst(f'{N}_Text_AlOpen','This window is already open. The sun has nothing to add.')
    # bellen: de zaal terug naar het begin
    for z in range(3):
        x,y=Z['start'][z]; s+=f'{N}_EventScript_Bel{z}::\n\tlockall\n\tmsgbox {N}_Text_Bel, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {N}_EventScript_Niet\n\tplayse SE_M_HEAL_BELL\n\tdelay 30\n'+''.join(f'\tclearflag {F(g,w)}\n' for g in gz(z) for w in range(1,n[g]))+f'\twarp MAP_{ID}, {x}, {y}\n\twaitstate\n\treleaseall\n\tend\n\n'
    bg+=[sign(*b['plek'],f'{N}_EventScript_Bel{b["zaal"]}') for b in Z['bellen']]
    s+=f'{N}_EventScript_Niet::\n\treleaseall\n\tend\n\n'; t+=tekst(f'{N}_Text_Bel','A garden bell. Ring it, and the family puts every window in this garden back the way it was, and you back at the gate.|Ring it?')
    # holle wortel: korte weg
    (ix,iy),(ux,uy)=Z['wortels']
    s+=f'{N}_EventScript_WortelIn::\n\tlockall\n\tgoto_if_unset {KL}, {N}_EventScript_Vast\n\tplayse SE_M_DIG\n\twarp MAP_{ID}, {ux}, {uy+1}\n\twaitstate\n\treleaseall\n\tend\n\n{N}_EventScript_Vast::\n\tmsgbox {N}_Text_Vast, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s+=f'{N}_EventScript_WortelUit::\n\tlockall\n\tsetflag {KL}\n\tplayse SE_M_DIG\n\twarp MAP_{ID}, {ix}, {iy+1}\n\twaitstate\n\treleaseall\n\tend\n\n'
    bg+=[sign(ix,iy,f'{N}_EventScript_WortelIn'),sign(ux,uy,f'{N}_EventScript_WortelUit')]; t+=tekst(f'{N}_Text_Vast','A hollow root. It is blocked from the other end by somebody\'s compost.')
    # mensen, borden, podium
    for i,(gfx,x,y,kijkt,txt) in enumerate(Z['mensen'],1):
        e=f'{N}_EventScript_Npc{i}'; so=gfx[5:] if gfx.startswith('poke:') else None; ob.append(obj(f'OBJ_EVENT_GFX_SPECIES({so})' if so else 'OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,e,mv='MOVEMENT_TYPE_'+(kijkt if kijkt[:4]=='LOOK' else 'FACE_'+kijkt.replace('FACE_',''))))
        if so: s+=f'{e}::\n\tlock\n\twaitse\n\tplaymoncry SPECIES_{so}, CRY_MODE_NORMAL\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n'; t+=tekst(f'{N}_Text_Npc{i}',txt)
        else: s+=f'{e}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'; t+=tekst(f'{N}_Text_Npc{i}',txt)
    for q in Z['trainers']:                                       # zicht 1: ze spreken je aan op de cel ernaast en lopen dus nooit
        _,o,a,b=h['trainer'](N,q['kl'],q['naam'],q['team'],q['intro'],q['verlies'],q['na'],*q['plek'],'MOVEMENT_TYPE_FACE_'+q['kijkt'],1); ob.append(o); s+=a; t+=b
    for i,(x,y,txt) in enumerate(Z['borden'],1): bg.append(sign(x,y,f'{N}_EventScript_Bord{i}')); s+=f'{N}_EventScript_Bord{i}::\n\tmsgbox {N}_Text_Bord{i}, MSGBOX_SIGN\n\tend\n\n'; t+=tekst(f'{N}_Text_Bord{i}',txt)
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,f'{N}_EventScript_Podium')); s+=f'{N}_EventScript_Podium::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=tekst(f'{N}_Text_Podium','Reserved for the Gym Leader. Someone has started growing cress on it.')
    return ob,wa,bg,s+t,vl
