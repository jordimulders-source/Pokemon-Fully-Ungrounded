"""Zet de discogrot TIJDELIJK in de ROM (via rom_test.py), met paletanimatie, wilde danssoorten en dansers op de kaart.
python3.11 tools/concept/kaarten/disco_rom.py bouw <werkmap>  |  film <werkmap>      Alles wordt daarna teruggezet."""
import sys,os,subprocess,json,re,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rom_test as T
R=T.R; T.D=R+'docs/concept/kaarten/disco/data/'; T.K=['discogrot']; T.RAAK+=['src/tileset_anims.c','include/tileset_anims.h','src/data/wild_encounters.json']
D=T.D+'discogrot/'
# (soort, levels) in de twaalf slots 20/20/10/10/10/10/5/5/4/4/1/1 %
WILD=['ORICORIO_POM_POM','SPINDA','LOTAD_GAUCHO','ORICORIO_SAMBA','ORICORIO_CUMBIA','ORICORIO_TANGO','ORICORIO_BAILE','LOMBRE_GAUCHO','ORICORIO_PAU','ORICORIO_SENSU','HITMONTOP','HITMONTOP']
DANS=[('ORICORIO_POM_POM',18,16,'JOG_IN_PLACE_DOWN'),('ORICORIO_BAILE',22,16,'JOG_IN_PLACE_DOWN'),('SPINDA',20,18,'ROTATE_CLOCKWISE'),('ORICORIO_PAU',24,18,'JOG_IN_PLACE_LEFT'),('ORICORIO_SENSU',16,18,'JOG_IN_PLACE_RIGHT'),('QUAQUAVAL',20,11,'JOG_IN_PLACE_DOWN')]
def zet(w):
    T.zet(w); a=json.load(open(D+'palanim.json')); o='data/layouts/_proto3/discogrot'; n=len(a['paletten'])
    import shutil; shutil.copy(D+'palanim.bin',R+o+'_anim.bin')
    # dansvloer = MB_CAVE (wilde Pokémon), de rest geen encounters
    mp=np.fromfile(D+'map.bin','<u2'); dans=np.fromfile(D+'dans.bin',np.uint8)>0; m=set(mp[dans].tolist()); assert not m&set(mp[~dans].tolist()),'metatile binnen en buiten de dansvloer'
    for s in (0,1):
        f=R+o+f'_a{s}.bin'; q=np.fromfile(f,'<u2')
        for i in m:
            if i//512==s: q[i%512]|=8
        q.tofile(f)
    assert re.search(r'MB_CAVE,',open(R+'include/constants/metatile_behaviors.h').read())
    c=open(R+'src/tilesets.c').read(); i=c.index('gTileset_Proto_discogrot1 ='); c=c[:i]+c[i:].replace('.callback = NULL','.callback = InitTilesetAnim_Disco',1); open(R+'src/tilesets.c','w').write(c)
    h=open(R+'include/tileset_anims.h').read(); i=h.rindex('#endif'); open(R+'include/tileset_anims.h','w').write(h[:i]+'void InitTilesetAnim_Disco(void);\n'+h[i:])
    open(R+'src/tileset_anims.c','a').write(f'''
static const u16 sDiscoPals[] = INCBIN_U16("{o}_anim.bin");
static const u8 sDiscoPalNums[{n}] = {{ {', '.join(map(str,a['paletten']))} }};
static void TilesetAnim_Disco(u16 timer)
{{
    u32 i, stap = timer / {a['frames']};
    if (timer % {a['frames']} != 0)
        return;
    for (i = 0; i < {n}; i++)
    {{
        CpuCopy16(&sDiscoPals[(stap * {n} + i) * 16], &gPlttBufferUnfaded[BG_PLTT_ID(sDiscoPalNums[i])], PLTT_SIZE_4BPP);
        if (!gPaletteFade.active && FindTaskIdByFunc(Task_BattleTransition_Intro) == TASK_NONE)
            CpuCopy16(&sDiscoPals[(stap * {n} + i) * 16], &gPlttBufferFaded[BG_PLTT_ID(sDiscoPalNums[i])], PLTT_SIZE_4BPP);
    }}
}}
void InitTilesetAnim_Disco(void)
{{
    sSecondaryTilesetAnimCounter = 0;
    sSecondaryTilesetAnimCounterMax = {a['stappen']*a['frames']};
    sSecondaryTilesetAnimCallback = TilesetAnim_Disco;
}}
''')
    p=R+'data/maps/TestMap/map.json'; j=json.load(open(p)); j['weather']='WEATHER_NONE'; j['map_type']='MAP_TYPE_UNDERGROUND'
    j['object_events']=[dict(graphics_id=f'OBJ_EVENT_GFX_SPECIES({s})',x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_'+t,movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script='0x0',flag='0') for s,x,y,t in DANS]; json.dump(j,open(p,'w'),indent=2)
    p=R+'src/data/wild_encounters.json'; s=open(p).read(); i=s.index('"base_label": "gTestMap"'); i=s.index('"mons": [',i)+9; e=s.index(']',i); s=s[:i]+','.join(json.dumps(dict(min_level=28,max_level=30,species='SPECIES_'+x)) for x in WILD)+s[e:]; open(p,'w').write(s)
if __name__=='__main__':
    w=sys.argv[2]
    if sys.argv[1]=='bouw':
        if subprocess.run(['git','diff','--quiet','--']+T.RAAK,cwd=R).returncode: sys.exit('RAAK-bestanden zijn al gewijzigd')
        try: zet(w); subprocess.run([sys.executable,R+'tools/grounded/maptools/testrom.py',w,'setflag FLAG_SYS_POKEMON_GET; givemon SPECIES_MEWTWO, 40, move1=MOVE_DARK_PULSE, move2=MOVE_PSYCHIC, move3=MOVE_THUNDERBOLT, move4=MOVE_ICE_BEAM; setvar VAR_0x8009, LAYOUT_PROTO_DISCOGROT; warpsilent MAP_TEST_MAP, 15, 43; waitstate'],check=True)
        finally: T.terug()
    else:
        sys.path.insert(0,R+'tools/grounded/maptools'); from emu import *
        from collections import deque
        nm=subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout; sym={l.split()[2]:int(l.split()[0],16) for l in nm.splitlines() if len(l.split())==3}
        e=Emu(w+'/test.gba'); load(e,w+'/intro.bin'); debug_script(e,1); e.run(200); m=e.core.memory; os.makedirs(w+'/film',exist_ok=True); [os.remove(w+'/film/'+f) for f in os.listdir(w+'/film')]
        W,H=map(int,open(D+'maat.txt').read().split()); b=np.fromfile(D+'botsing.bin','<u2').reshape(H,W); vast={(x,y) for _,x,y,_ in DANS}; n=[0]; cb=m.u32[sym['gMain']+4]
        pos=lambda:(m.u16[m.u32[sym['gSaveBlock1Ptr']]],m.u16[m.u32[sym['gSaveBlock1Ptr']]+2]); gevecht=lambda:m.u32[sym['gMain']+4]!=cb
        def loop(k,f):
            if k: e.core.set_keys(*[KEYS[q] for q in k.split('+')])
            else: e.core.set_keys()
            for i in range(f):
                e.core.run_frame(); n[0]+=1
                if n[0]%2==0: e.img.to_pil().convert('RGB').save(f'{w}/film/{n[0]//2:05d}.png')
        def weg(a,z):
            van={a:None}; q=deque([a])
            while q:
                c=q.popleft()
                if c==z: break
                for r,dx,dy in (('UP',0,-1),('DOWN',0,1),('LEFT',-1,0),('RIGHT',1,0)):
                    v=(c[0]+dx,c[1]+dy)
                    if v in van or v in vast or not(0<=v[0]<W and 0<=v[1]<H) or b[v[1],v[0]]>>10&3: continue
                    van[v]=(c,r); q.append(v)
            uit=[]
            while van[z]: z,r=van[z]; uit.append(r)
            return uit[::-1]
        def naar(z):
            for _ in range(300):
                if gevecht(): return False
                if pos()==z: print('aangekomen',z,'beeld',n[0]//2); return True
                r=weg(pos(),z)[0]; p=pos(); t=0
                while pos()==p and t<40 and not gevecht(): loop(r,2); t+=2
            print('VAST',pos(),'->',z); return False
        loop('',60)
        for z in ((15,37),(11,31),(5,16),(10,14),(20,10),(30,12),(33,18),(36,22),(28,31),(24,24)): naar(z); loop('',40)
        for i in range(40):                                  # over de dansvloer tot er iets komt
            if not all(naar(z) for z in ((18,20),(24,17),(19,15),(22,19))): break
        print('gevecht na beeld',n[0]//2); loop('',420); e.shot(w+'/gevecht.png')
