"""Zet de binnenkanten van de gyms in de ROM. Wordt aangeroepen door sielo_wereld.py; de tekening en de puzzel staan in tools/concept/kaarten/ (bijv. zandloper.py).
GYM: plek -> (mapnaam van de tekening, functie die objecten, warps, borden en scripts maakt). Wie hier staat, krijgt vanzelf een open deur in de stad."""
import json,os,shutil,re
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; D=R+'docs/concept/kaarten/gyms/zalen/'
def zaal(naam): return json.load(open(f'{D}{naam}/data/zaal.json'))
def zandloper(Z,N,ID,h):
    """De Zandloper. Vlag per stop; bij binnenkomst zet OnLoad het zand goed, een hendel laat het zakken en de camera kijkt even een ring lager."""
    obj,warp,sign,tekst=h['obj'],h['warp'],h['sign'],h['tekst']; ob=[];wa=[];bg=[];t='';s=''; F=lambda i:f'FLAG_ZANDLOPER_STOP{i+1}'; KL='FLAG_ZANDLOPER_KLAAR'
    vl=[F(i) for i in range(len(Z['stoppen']))]+[KL]; ox=Z['ladders'][0][1][0]-Z['ladders'][0][0][0]
    wa.append(('stad',*Z['mat']))
    for a,b in Z['ladders']: i=len(wa); wa+=[warp(*a,ID,i+1),warp(*b,ID,i)]
    s+=f'{N}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, {N}_OnLoad\n\t.byte 0\n\n{N}_OnLoad:\n'+''.join(f'\tcall_if_set {F(i)}, {N}_Zand{i}_2\n' for i in range(len(vl)-1))+'\tend\n\n'
    for i,q in enumerate(Z['stoppen']):
        w=Z['wissels'][str(q['n'])]; bv=[c for c in w if c[0]<ox-4]; on=[c for c in w if c[0]>=ox-4]
        for st in (1,2):
            for nm,cs in (('B',bv),('O',on)):
                s+=f'{N}_Zand{i}{nm}_{st}:\n'+''.join(f'\tsetmetatile {x}, {y}, {m[st][0]}, {("FALSE","TRUE")[m[st][1]]}\n' for x,y,m in cs)+'\treturn\n\n'
        s+=f'{N}_Zand{i}_2:\n\tcall {N}_Zand{i}B_2\n\tcall {N}_Zand{i}O_2\n\treturn\n\n'
        # camera: naar de zandbak (als die niet in beeld is), dan naar dezelfde plek een ring lager, en terug
        hx,hy=q['hendel']; bx,by=q['boven']; kn=lambda v,r:0 if abs(v)<=r else v-r if v>0 else v+r; dx,dy=kn(bx-hx,4),kn(by-hy,2); mv=lambda x,y:'\twalk_faster_right\n'*max(0,x)+'\twalk_faster_left\n'*max(0,-x)+'\twalk_faster_down\n'*max(0,y)+'\twalk_faster_up\n'*max(0,-y)
        s+=f'{N}_Movement_Kijk{i}:\n{mv(dx,dy)}\tstep_end\n\n{N}_Movement_Terug{i}:\n{mv(-ox,0)}{mv(-dx,-dy)}\tstep_end\n\n'
        s+=(f'{N}_EventScript_Stop{i}::\n\tlockall\n\tgoto_if_set {F(i)}, {N}_EventScript_Leeg\n\tplayse SE_SWITCH\n\tspecial SpawnCameraObject\n\tapplymovement LOCALID_CAMERA, {N}_Movement_Kijk{i}\n\twaitmovement 0\n\tcall {N}_Zand{i}B_1\n\tspecial DrawWholeMapView\n\tplayse SE_M_SAND_ATTACK\n\tdelay 14\n\tcall {N}_Zand{i}B_2\n\tspecial DrawWholeMapView\n\tdelay 18\n'
            f'\tapplymovement LOCALID_CAMERA, {N}_Movement_Heen\n\twaitmovement 0\n\tplayse SE_M_SAND_TOMB\n\tcall {N}_Zand{i}O_1\n\tspecial DrawWholeMapView\n\tdelay 14\n\tcall {N}_Zand{i}O_2\n\tspecial DrawWholeMapView\n\tdelay 34\n'
            f'\tapplymovement LOCALID_CAMERA, {N}_Movement_Terug{i}\n\twaitmovement 0\n\tspecial RemoveCameraObject\n\tsetflag {F(i)}\n\treleaseall\n\tend\n\n')
        bg.append(sign(*q['hendel'],f'{N}_EventScript_Stop{i}'))
    s+=f'{N}_Movement_Heen:\n'+'\twalk_faster_right\n'*ox+'\tstep_end\n\n'
    s+=f'{N}_EventScript_Leeg::\n\tmsgbox {N}_Text_Leeg, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'; t+=tekst(f'{N}_Text_Leeg','The plug is out. All of the sand went down.')
    for j,l in enumerate(Z['liften']):
        z=l['zaal']; vs=[F(i) for i,q in enumerate(Z['stoppen']) if q['zaal']==z]; x,y=Z['start'][z]
        if f'{N}_EventScript_Lift{z}::' not in s: s+=f'{N}_EventScript_Lift{z}::\n\tlockall\n\tmsgbox {N}_Text_Lift, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, {N}_EventScript_Niet\n\tplayse SE_ELEVATOR\n'+''.join(f'\tclearflag {v}\n' for v in vs)+f'\twarp MAP_{ID}, {x}, {y}\n\twaitstate\n\treleaseall\n\tend\n\n'
        bg.append(sign(*l['plek'],f'{N}_EventScript_Lift{z}'))
    s+=f'{N}_EventScript_Niet::\n\treleaseall\n\tend\n\n'; t+=tekst(f'{N}_Text_Lift','A sand lift. It carries all of the sand in this room back up, and you to the start of the room.|Use it?')
    (ix,iy),(ux,uy)=Z['lift_in'],Z['lift_uit']
    # trainers; de laatste twee zalen beginnen met een trainer waar je niet omheen kunt: verslagen = zo ver was je al, dus daar brengt de lift bij de ingang je heen (na verlies of weglopen)
    ver={}
    for q in Z['trainers']:
        tid,o,sc,te=h['trainer'](N,q['kl'],q['naam'],q['team'],q['intro'],q['verlies'],q['na'],q['x'],q['y'],'MOVEMENT_TYPE_FACE_'+q['kijk'],1); ob.append(o); s+=sc; t+=te
        for z in (1,2):
            if abs(q['x']-Z['start'][z][0])+abs(q['y']-Z['start'][z][1])==1: ver[z]=tid
    s+=f'{N}_EventScript_LiftIn::\n\tlockall\n\tgoto_if_set {KL}, {N}_EventScript_LiftNaar3\n\tgoto_if_defeated {ver[2]}, {N}_EventScript_LiftNaar2\n\tgoto_if_defeated {ver[1]}, {N}_EventScript_LiftNaar1\n\tmsgbox {N}_Text_Vast, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    for z,(x,y) in ((1,Z['start'][1]),(2,Z['start'][2]),(3,(ux-1,uy+1))): s+=f'{N}_EventScript_LiftNaar{z}::\n\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {x}, {y}\n\twaitstate\n\treleaseall\n\tend\n\n'
    s+=f'{N}_EventScript_LiftUit::\n\tlockall\n\tsetflag {KL}\n\tplayse SE_ELEVATOR\n\twarp MAP_{ID}, {ix+1}, {iy}\n\twaitstate\n\treleaseall\n\tend\n\n'
    bg+=[sign(ix,iy,f'{N}_EventScript_LiftIn'),sign(ux,uy,f'{N}_EventScript_LiftUit')]; t+=tekst(f'{N}_Text_Vast','A lift to the very bottom. There is no sand down there to pull it up. Not yet.')
    for i,(gfx,x,y,txt) in enumerate(Z['mensen'],1): ob.append(obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,f'{N}_EventScript_Npc{i}',mv='MOVEMENT_TYPE_LOOK_AROUND')); s+=f'{N}_EventScript_Npc{i}::\n\tmsgbox {N}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'; t+=tekst(f'{N}_Text_Npc{i}',txt)
    lx,ly=Z['leader']; bg.append(sign(lx,ly-1,f'{N}_EventScript_Podium')); s+=f'{N}_EventScript_Podium::\n\tmsgbox {N}_Text_Podium, MSGBOX_SIGN\n\tend\n\n'; t+=tekst(f'{N}_Text_Podium','Reserved for the Gym Leader. There is a thin layer of salt on it.')
    return ob,wa,bg,s+t,vl
from gymzaal_stoet import stoet
GYM=dict(zoutvlakte=('zandloper',zandloper),
         strandstad=('stoet',stoet))
import gymzaal_lont; GYM['woestijndorp']=('lont',gymzaal_lont.lont)            # gym 3, San Picante
import gymzaal_ontdooiers; GYM['sneeuwbergen']=('ontdooiers',gymzaal_ontdooiers.ontdooiers)  # gym 2, Helado Heights
import gymzaal_dakraam; GYM['smeltkroes']=('dakraam',gymzaal_dakraam.dakraam)
import gymzaal_planeten; GYM['diepejungle']=('planeten',gymzaal_planeten.planeten)  # gym 8, Astrazonas
import gymzaal_veelvraat; GYM['havenstad']=('veelvraat',gymzaal_veelvraat.veelvraat)  # gym 5, Malos Aires
def tegels(w):
    """kopieert de tegelsets naar de werkmap, zodat sielo_wereld.py ze omzet als alle andere"""
    uit=[]
    for k,(n,_) in GYM.items(): shutil.copytree(f'{D}{n}/data',f'{w}/gym_{n}',dirs_exist_ok=True); uit.append('gym_'+n)
    return uit
def layouts(naam,ID,k):
    n=GYM[k][0]; Z=zaal(n); o=f'data/layouts/{naam}_Gym/'; os.makedirs(R+o,exist_ok=True); shutil.copy(f'{D}{n}/data/zaal.bin',R+o+'map.bin'); import numpy as np; np.full(4,Z['rand']|0xC00,'<u2').tofile(R+o+'border.bin')
    return dict(id=f'LAYOUT_{ID}_GYM',name=f'{naam}_Gym_Layout',width=Z['W'],height=Z['H'],primary_tileset=f'gTileset_Sielo_gym_{n}0',secondary_tileset=f'gTileset_Sielo_gym_{n}1',border_filepath=o+'border.bin',blockdata_filepath=o+'map.bin',layout_version='emerald')
# gymleaders op het podium (sprites: tools/grounded/leaders_ow.py). Nog geen gevecht: de teams kiest Jordi; de zin is een plaatshouder
LEIDERS=dict(havenstad=('Siouxsie','Malos Aires'),zoutvlakte=('Salvador','Salterra'),sneeuwbergen=('Nieves','Helado Heights'),woestijndorp=('Ignacio','San Picante'),strandstad=('Joaninha','Rio de Saudade'),smeltkroes=('Ray','Switi Moksi City'),diepejungle=('Cosmo','Astrazonas'))
def leider(k,N,ob,bg,scr):
    """het bord van het podium wordt de gymleader zelf, op dezelfde cel; nieuwe mensen komen achteraan, zodat bestaande nummers gelijk blijven"""
    if k not in LEIDERS or f'{N}_EventScript_Leader::' in scr: return ob,bg,scr
    naam,stad=LEIDERS[k]; b=next(q for q in bg if q['script']==f'{N}_EventScript_Podium')
    for m in (f'{N}_EventScript_Podium::',f'{N}_Text_Podium:'): a=scr.index(m); e=scr.index('\n\n',a)+2; scr=scr[:a]+scr[e:]
    o=dict(graphics_id=f'OBJ_EVENT_GFX_LEADER_{naam.upper()}',x=b['x'],y=b['y'],elevation=3,movement_type='MOVEMENT_TYPE_FACE_DOWN',movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=f'{N}_EventScript_Leader',flag='0')
    scr=scr.rstrip('\n')+f'\n\n{N}_EventScript_Leader::\n\tmsgbox {N}_Text_Leader, MSGBOX_NPC\n\tend\n\n{N}_Text_Leader:\n\t.string "I am {naam}, the Gym Leader of\\n"\n\t.string "{stad}.$"\n\n'
    return ob+[o],[q for q in bg if q is not b],scr
if __name__=='__main__':
    """python3 gymzalen.py: zet de leaders in de bestaande data/maps, zonder de wereld opnieuw te bouwen"""
    import json; K=dict(havenstad='Havenstad',zoutvlakte='Zoutvlakte',sneeuwbergen='Sneeuwbergen',woestijndorp='Woestijndorp',strandstad='Strandstad',smeltkroes='Smeltkroes',diepejungle='Diepejungle')
    for k,n in K.items():
        N=n+'_Gym'; m,c=f'{R}data/maps/{N}/map.json',f'{R}data/maps/{N}/scripts.inc'; j=json.load(open(m)); j['object_events'],j['bg_events'],t=leider(k,N,j['object_events'],j['bg_events'],open(c).read()); open(m,'w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n'); open(c,'w').write(t)
