"""Zet de gecompileerde testkaarten TIJDELIJK in de ROM (TestMap krijgt hun layout) en maakt emulatorbeelden.
python3.11 tools/concept/kaarten/rom_test.py bouw <werkmap>  |  beeld <werkmap> <kaart> x y ...
Alle aangeraakte bestanden worden daarna teruggezet; pokeemerald.gba daarna opnieuw bouwen."""
import sys,os,subprocess,json,numpy as np
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; RONDE=os.environ.get('RONDE','proto3'); D=R+f'docs/concept/kaarten/{RONDE}/data/'      # RONDE=proto4 voor de plekken van Sielo
ST={'proto3':{'zoutvlakte':(20,26),'paaldorp':(22,15),'terrassenstad':(22,44),'ruines':(21,45),'watervalstad':(7,48)},'proto4':{'startstad':(28,53),'hoogvlakte':(57,28),'rode_lagune':(11,25),'sneeuwbergen':(25,47)}}[RONDE]; K=list(ST)
RAAK=['src/tilesets.c','include/tilesets.h','data/layouts/layouts.json','data/maps/TestMap/map.json','data/maps/TestMap/scripts.inc']
def zet(w):
    from PIL import Image
    c='\n// tijdelijk: testkaarten\n'; h=''; L=open(R+RAAK[2]).read(); lay=''; os.makedirs(R+'data/layouts/_proto3',exist_ok=True)
    for k in K:
        d=D+k+'/'; o='data/layouts/_proto3/'+k; W,H=map(int,open(d+'maat.txt').read().split())
        t=np.array(Image.open(d+'tiles.png')).reshape(64,8,16,8).transpose(0,2,1,3).reshape(-1,8,8).astype(np.uint8); b=(t[:,:,0::2]|t[:,:,1::2]<<4).astype(np.uint8); b[:512].tofile(R+o+'_t0.bin'); b[512:].tofile(R+o+'_t1.bin')
        P=np.zeros((16,16),'<u2')
        for i,l in enumerate(open(d+'paletten.pal')): P[i]=[(int(r)>>3)|(int(g)>>3)<<5|(int(bb)>>3)<<10 for r,g,bb in (q.split(',') for q in l.split())]
        P.tofile(R+o+'_p.bin'); m=np.fromfile(d+'metatiles.bin','<u2').reshape(-1,8); m=np.vstack([m,np.zeros((1024-len(m),8),'<u2')]); m[:512].tofile(R+o+'_m0.bin'); m[512:].tofile(R+o+'_m1.bin')
        a=np.fromfile(d+'lagen.bin','<u2'); a=np.concatenate([a,np.zeros(1024-len(a),'<u2')])<<12; a[:512].tofile(R+o+'_a0.bin'); a[512:].tofile(R+o+'_a1.bin')
        mp=np.fromfile(d+'map.bin','<u2'); (mp|np.fromfile(d+'botsing.bin','<u2')).astype('<u2').tofile(R+o+'_map.bin'); (np.array([mp[0]]*4)|0x0C00).astype('<u2').tofile(R+o+'_border.bin')
        for s in (0,1):
            c+=f'''static const u32 sT_{k}{s}[] = INCBIN_U32("{o}_t{s}.bin");\nstatic const u16 ALIGNED(4) sP_{k}{s}[] = INCBIN_U16("{o}_p.bin");\nstatic const u16 sM_{k}{s}[] = INCBIN_U16("{o}_m{s}.bin");\nstatic const u16 sA_{k}{s}[] = INCBIN_U16("{o}_a{s}.bin");
const struct Tileset gTileset_Proto_{k}{s} = {{ .isCompressed = FALSE, .isSecondary = {'TRUE' if s else 'FALSE'}, .tiles = sT_{k}{s}, .palettes = (const u16 (*)[16])sP_{k}{s}, .metatiles = sM_{k}{s}, .metatileAttributes = sA_{k}{s}, .callback = NULL }};\n'''; h+=f'extern const struct Tileset gTileset_Proto_{k}{s};\n'
        lay+=',\n    '+json.dumps(dict(id=f'LAYOUT_PROTO_{k.upper()}',name=f'Proto_{k}_Layout',width=W,height=H,primary_tileset=f'gTileset_Proto_{k}0',secondary_tileset=f'gTileset_Proto_{k}1',border_filepath=o+'_border.bin',blockdata_filepath=o+'_map.bin',layout_version='emerald'))
    open(R+RAAK[0],'a').write(c); s=open(R+RAAK[1]).read(); i=s.rindex('#endif'); open(R+RAAK[1],'w').write(s[:i]+h+s[i:]); i=L.rindex(']'); open(R+RAAK[2],'w').write(L[:i].rstrip()+lay+'\n  '+L[i:])
    j=json.load(open(R+RAAK[3])); j['connections']=None; j['object_events']=j['warp_events']=j['bg_events']=[]; j['show_map_name']=False
    if (q:=os.environ.get('MONS')): j['object_events']=[dict(graphics_id=f'OBJ_EVENT_GFX_SPECIES({n.upper()})',x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_FACE_'+('DOWN','UP','LEFT','RIGHT')[r],movement_range_x=0,movement_range_y=0,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script='0x0',flag='0') for n,x,y,r in json.load(open(D+q+'/pokemon.json'))]      # MONS=<kaart>: de Pokémon van die kaart als echte objecten (alleen die kaart bekijken)
    json.dump(j,open(R+RAAK[3],'w'),indent=2)
    s=open(R+RAAK[4]).read().replace('TestMap_MapScripts::\n\t.byte 0','TestMap_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, TestMap_Proto\n\t.byte 0\nTestMap_Proto:\n\tsetmaplayoutindex VAR_0x8009\n\tend',1); open(R+RAAK[4],'w').write(s)
def terug():
    subprocess.run(['git','checkout','--']+RAAK,cwd=R,check=True)
    import shutil; shutil.rmtree(R+'data/layouts/_proto3',ignore_errors=True)
if __name__=='__main__':
    w=sys.argv[2]
    if sys.argv[1]=='bouw':
        if subprocess.run(['git','diff','--quiet','--']+RAAK,cwd=R).returncode: sys.exit('RAAK-bestanden zijn al gewijzigd')
        try: zet(w); subprocess.run([sys.executable,R+'tools/grounded/maptools/testrom.py',w]+[f'setvar VAR_0x8009, LAYOUT_PROTO_{k.upper()}; warpsilent MAP_TEST_MAP, {ST[k][0]}, {ST[k][1]}; waitstate' for k in K],check=True)
        finally: terug()
    else:
        sys.path.insert(0,R+'tools/grounded/maptools'); from emu import *
        k=sys.argv[3]; e=Emu(w+'/test.gba'); load(e,w+'/intro.bin'); debug_script(e,K.index(k)+1); e.run(120); e.shot(f'{w}/{k}_0.png')
        # stap: UPx3 = lopen; 12,30 = zelf de weg zoeken (botsing.bin, zelfde hoogteregels als de game) en controleren of de speler er echt aankomt
        import re; adr=int(re.search(r'(0x[0-9a-f]+)\s+gSaveBlock1Ptr',open(R+'pokeemerald.map').read()).group(1),16); W,H=map(int,open(D+k+'/maat.txt').read().split()); b=np.fromfile(D+k+'/botsing.bin','<u2').reshape(H,W); m=e.core.memory
        def pos(): p=m.u32[adr]; return m.u16[p],m.u16[p+2]
        def weg(a,z):
            van={a:None}; q=[a]
            for c in q:
                if c==z: break
                for r,dx,dy in (('UP',0,-1),('DOWN',0,1),('LEFT',-1,0),('RIGHT',1,0)):
                    n=(c[0]+dx,c[1]+dy)
                    if n in van or not(0<=n[0]<W and 0<=n[1]<H) or b[n[1],n[0]]>>10&3: continue
                    h0,h1=b[c[1],c[0]]>>12,b[n[1],n[0]]>>12
                    if h0 and h1 and h0!=h1 or (h0==0)!=(h1==0) and dy==0: continue
                    van[n]=(c,r); q.append(n)
            uit=[]
            while van[z]: z,r=van[z]; uit.append(r)
            return uit[::-1]
        print(k,'start',pos())
        for i,z in enumerate(sys.argv[4:]):
            if ',' in z:
                doel=tuple(map(int,z.split(',')))
                for _ in range(400):
                    if pos()==doel: break
                    e.press(weg(pos(),doel)[0],hold=8,after=10)
                print(k,'doel',doel,'aangekomen' if pos()==doel else f'VAST op {pos()}')
            else:
                r,n=z.split('x')
                for _ in range(int(n)): e.press(r,hold=16,after=2)
            e.run(20); e.shot(f'{w}/{k}_{i+1}.png')
