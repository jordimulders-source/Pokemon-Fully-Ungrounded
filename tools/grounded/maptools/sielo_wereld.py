"""Zet de testkaarten van Sielo verbonden in de game (22 dec): tegelsets, layouts, kaarten, warps, NPC's, teksten, items, trainers, wilde Pokémon.
python3 tools/grounded/maptools/sielo_wereld.py [werkmap]   (werkmap = uitvoer van tools/concept/kaarten/spel.py; zonder werkmap wordt hij eerst gemaakt)
Alles wat hier gemaakt wordt, wordt bij opnieuw draaien overschreven: teksten en indeling dus HIER wijzigen, niet in data/maps/."""
import sys,os,json,re,subprocess,textwrap,shutil,numpy as np
from PIL import Image
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sielo_inhoud import *
from sielo_regio import R as REGIO,KL,WAREN
import unicodedata
w=sys.argv[1] if len(sys.argv)>1 else '/tmp/sielo_werk'
if len(sys.argv)<2: subprocess.run([sys.executable,R+'tools/concept/kaarten/spel.py',w],check=True)
rd=lambda p:open(R+p).read()
def wr(p,s): os.makedirs(os.path.dirname(R+p),exist_ok=True); open(R+p,'w').write(s)
def blok(p,s,voor=None,c='//'):
    """vervangt het gegenereerde blok in een bestand, of zet het vóór de regel `voor` (None = achteraan)"""
    z=' */' if c=='/*' else ''; a,b=f'{c} SIELO-TESTKAARTEN BEGIN (sielo_wereld.py){z}\n',f'{c} SIELO-TESTKAARTEN EIND{z}\n'; t=rd(p); n=a+s.rstrip('\n')+'\n'+b
    if a in t: i,j=t.index(a),t.index(b)+len(b); t=t[:i]+n+t[j:]
    elif voor is None: t=t.rstrip('\n')+'\n\n'+n
    else: i=t.rindex(voor); t=t[:i]+n+t[i:]
    wr(p,t)
# ---- de rest van de regio (sielo_regio.py) omzetten naar dezelfde vorm als sielo_inhoud.py
sys.path.insert(0,R+'tools/concept/kaarten')
def discogrot():
    """de goedgekeurde discogrot (docs/concept/kaarten/disco): uitgang en dansvloer (wilde Pokémon) krijgen gedrag, paletten bewegen via tileset_anims.c"""
    B=R+'docs/concept/kaarten/disco/data/discogrot/'; o=w+'/discogrot/'; os.makedirs(o,exist_ok=True); W,H=map(int,open(B+'maat.txt').read().split())
    for f in ('tiles.png','paletten.pal'): shutil.copy(B+f,o+f)
    m=np.fromfile(B+'metatiles.bin','<u2').reshape(-1,8); la=np.fromfile(B+'lagen.bin','<u2'); mp=np.fromfile(B+'map.bin','<u2').reshape(H,W); bo=np.fromfile(B+'botsing.bin','<u2').reshape(H,W)>>10&3; da=np.fromfile(B+'dans.bin',np.uint8).reshape(H,W)>0
    e=rd('include/constants/metatile_behaviors.h'); e=re.sub(r'//.*','',e[e.index('enum'):]); MB=re.findall(r'\bMB_\w+',e); g=np.zeros(len(m),'<u2'); g[np.unique(mp[da])]=MB.index('MB_CAVE'); assert not set(mp[da])&set(mp[~da]); u=[x for x in range(W) if not bo[H-1,x]]
    for x in u: m=np.vstack([m,m[mp[H-1,x]]]); la=np.append(la,la[mp[H-1,x]]).astype('<u2'); g=np.append(g,MB.index('MB_SOUTH_ARROW_WARP')).astype('<u2'); mp[H-1,x]=len(m)-1
    m.astype('<u2').tofile(o+'metatiles.bin'); la.tofile(o+'lagen.bin'); g.tofile(o+'gedrag.bin'); (mp|bo<<10|3<<12).astype('<u2').tofile(w+'/discogrot.map'); np.full(4,np.bincount(mp[:6].ravel()).argmax()|0xC00,'<u2').tofile(w+'/discogrot.border')
    json.dump(dict(discogrot=dict(W=W,H=H,groep='discogrot',deuren=[],items=[],borden=[],npc=[],uit=dict(zuid=[(x,H-1) for x in u]),start=(u[0],H-3),off=(0,0),mens=[],gebouwen=[])),open(w+'/discogrot.json','w'))
discogrot()
GROEPEN+=['ruinestad','verlaten_ruines','discogrot']+[k for k in REGIO if os.path.exists(f'{w}/{k}.json') and k not in('ruinestad','verlaten_ruines','discogrot')]
import gymzalen; GYMSETS=gymzalen.tegels(w)                     # binnenkanten van de gyms
Q={}
for g in GROEPEN: Q.update(json.load(open(f'{w}/{g}.json')))
DUN=['spoortunnel','ijsgrot','lagunegrot','kratergrot','spooktunnel','gletsjergrot','zwammenrijk']   # volgorde = plek in de save (fuDungeons), dus niet omgooien
def dungeons():
    """tabellen voor src/fu_dungeons.c en de alt-kaarten; ontwerp en bewijs staan in tools/concept/kaarten/dungeons.py"""
    C='// Gemaakt door tools/grounded/maptools/sielo_wereld.py uit tools/concept/kaarten/dungeons.py; niet met de hand wijzigen.\n'; T=''; v=lambda l:'{'+', '.join(map(str,l))+'}'
    for k in DUN:
        g=Q[k]['dungeon']; naam,ID=KAART[k][:2]; soort=dict(spoortunnel='SPOOR',ijsgrot='IJS',lagunegrot='LAGUNE',kratergrot='KRATER',spooktunnel='SPOOK',gletsjergrot='GLETSJER',zwammenrijk='ZWAM')[k]; o=f'data/layouts/{naam}/'; os.makedirs(R+o,exist_ok=True)
        C+=f'\n// ---- {naam}\n'+g['tabellen']+f'static const struct FuPatch sPatches_{naam}[] =\n{{\n'+''.join(f'    {v(q)},\n' for q in g['patches'])+f'}};\nstatic const struct FuPunt sPunten_{naam}[] =\n{{\n'+''.join(f'    {v(q)},\n' for q in g['punten'] or [(255,255,0)])+'};\n'
        for i in range(g['nalt']): shutil.copy(f'{w}/{k}_alt{i}.map',R+o+f'alt{i}.bin'); C+=f'static const u16 sAlt_{naam}{i}[] = INCBIN_U16("{o}alt{i}.bin");\n'
        T+=f'''    {{
        .map = MAP_{ID}, .soort = FU_{soort},
        .aantalPatches = ARRAY_COUNT(sPatches_{naam}), .aantalPunten = ARRAY_COUNT(sPunten_{naam}),
        .beginX = {g['begin'][0]}, .beginY = {g['begin'][1]}, .verX = {g['ver'][0]}, .verY = {g['ver'][1]},
        .start = 0x{g['start']:X}, .opgelost = 0x{g['opgelost']:X}, .blijft = 0x{g['blijft']:X},
        .patches = sPatches_{naam}, .punten = sPunten_{naam},
        .alt = {{{', '.join(f'sAlt_{naam}{i}' for i in range(g['nalt']))}}},
    }},
'''
        I=INHOUD.setdefault(k,{}); I['script']=f'{naam}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {naam}_OnTransition\n\tmap_script MAP_SCRIPT_ON_LOAD, {naam}_OnLoad\n'+(f'\tmap_script MAP_SCRIPT_ON_RESUME, {naam}_OnResume\n' if k=='ijsgrot' else '')+f'\t.byte 0\n\n{naam}_OnTransition:\n\tspecial FuDungeon_Enter\n\tend\n\n{naam}_OnLoad:\n\tspecial FuDungeon_Load\n\tend\n\n'+(f'{naam}_OnResume:\n\tsetstepcallback STEP_CB_FU_DUNGEON\n\tend\n\n' if k=='ijsgrot' else '')
    wr('src/data/fu_dungeons.h',C+'\nstatic const struct FuDungeon sDungeons[] =\n{\n'+T+'};\n')
ascii_=lambda t:unicodedata.normalize('NFD',t).encode('ascii','ignore').decode()
VER={}                                                        # (plek, uitgang) -> (plek, uitgang)
for k,q in REGIO.items():
    for u,z in q['v'].items(): a,b=z.split('.'); VER[k,u]=(a,b); VER[a,b]=(k,u)
for k in Q:                                                   # wissels tussen delen van één plek (nieuw7.py)
    for u,(a,b) in Q[k].get('naar',{}).items(): VER[k,u]=(a,b)
def nr(k): return KAART[k][1] if k in KAART else k.upper()
PIC={}; KAMERS=[('HOUSE1',0),('BED',0),('HOUSE2',0),('BED',0)]; NIEUW=set(REGIO)
scherm={**{k:v[2][7:].replace('_',' ') for k,v in KAART.items()},**{k:q['scherm'] for k,q in REGIO.items()}}; scherm.update(  # namen in de game: docs/concept/LOCATIENAMEN.md (de werktitels blijven in de codenamen en MAPSEC's)
    startstad='LA CALTURA',hoogvlakte='ALTIPLANO TRAIL',bergroute='NEVADO PASS',meerroute='ORILLA WALK',spoorroute='RIEL ROAD',rivierroute='CORRIENTE WALK',strandroute='MAREA COAST',
    laguneroute='ROCOTO ROAD',rode_lagune='LOCRO LAGOON',strandstad='RIO DE SAUDADE',zeeroute='AZUL STRAIT',
    zoutvlakte='SALTERRA',sneeuwbergen='HELADO HEIGHTS',woestijndorp='SAN PICANTE',ruinestad='LAS RUINCAS',diepejungle='ASTRAZONAS',smeltkroes='SWITI MOKSI CITY',smeltkroes_zuid='SWITI MOKSI CITY',
    kloven='CUMBIA CANYON',hogepas='PONCHO PASS',kustpad='TANGO COAST',watervalroute='YERBA ROAD',
    oerwouddorp='COPA CABAÑA',koffiedorp='BUENAS TAZAS',meren='CHOCOLAGO',rivierdorp='MERCANOA',vissersdorp='ÚLTIMO PUERTO',haven='PUERTO SIESTA',hoogmeer='ALTO BAY',
    kloofdorp='TERRAZUL',watervalstad='AGUARRIBA',wijnvallei='MALBECA',galapagos='ISLAS CURIOSAS',league='MACHU PIKACHU',kratervallei='LUNA SECA',tafelberg='MESA PERDIDA',
    sneeuwtoppen='DIENTES BLANCOS',gletsjer='HIELO VIEJO',waterval='GARGANTA FALLS',kleurenberg='PAINTED MOUNTAINS',nevelwoud='SHADY WOODS',verdronkenwoud='IGAPÓ FOREST',kruinwoud='CANOPIA',
    krimpwereld='HORMIGA FIELDS',zwammenrijk='SHROOMVILLE',feewereld='GNOMETOPIA',wolken='CLOUD CONCOURSE',donderwolken='CLOUD CONCOURSE',wolkholte='CLOUD CONCOURSE',verlaten_ruines='SILENT RUINS',psychictempel='TEMPLE OF CHANGE',schroothoop='STATION UNKNOWN',
    kruinen='CANOPIA',
    glitchcity='PLACEHOLDER TOWN',onweersmoeras='BLACKOUT BOG',spoortunnel='RUSTY RAILS',ijsgrot='MIRROR CAVE',lagunegrot='GEYSER GROTTO',kratergrot='THE STARGAZER',
    spooktunnel='MIDNIGHT LINE',gletsjergrot='MELTWATER CAVE',discogrot='CUEVA CLUB',ruimte='OUTER SIELO',
    havenstad='MALOS AIRES',havenstad2='MALOS AIRES',woestijnroute='DULCE DUNES',cactuswoestijn='PINCHO ROAD',
    **{k:'LIANA DROP' for k in REGIO if k.startswith('jungleafdaling')},**{k:'INTI TRAIL' for k in REGIO if k.startswith('inkapad')})
for k,q in REGIO.items():
    ID=k.upper(); naam=''.join(t.capitalize() for t in k.split('_')); Z=Q[k]; ox,oy=Z['off']; KAART[k]=(naam,ID,'MAPSEC_'+re.sub(r'[^A-Z]+','_',ascii_(q['scherm'])),q['mus'],q['typ'],q.get('weer','WEATHER_NONE' if q['typ']=='UNDERGROUND' else 'WEATHER_SUNNY'))
    I=dict(uit={},items=q.get('i','').split()); INHOUD[k]=I; deur={}; d=q.get('d',{})
    if 'mart' in q: I.update(mart=q['mart'],waren=WAREN[q['tier']].split())
    if 'pc' in q: I['pc']=q['pc']
    for n,x,y in Z.get('gebouwen',()):
        c=(x-ox,y-oy)
        if n.startswith('pc_'): deur[c]=ID+'_POKEMON_CENTER_1F'
        elif n.startswith('mart'): deur[c]=ID+'_MART'
        elif n=='boot': Z['uit']['boot']=[(x,y)]; Z['deuren']=[c_ for c_ in Z['deuren'] if tuple(c_)!=(x,y)]
        elif n in d: deur[c]='dicht:'+d[n]
    for c,t in d.items():
        if isinstance(c,tuple): deur[c]='dicht:'+t
    if 'pcd' in q: deur[q['pcd']]=ID+'_POKEMON_CENTER_1F'; deur[q['martd']]=ID+'_MART'
    I['deur']=deur; I['huizen']=[(('SMALL' if k in('oerwouddorp','diepejungle') and (i*3+len(k))%4==1 else KAMERS[(i*3+len(k))%4][0]),*h) for i,h in enumerate(q.get('h',()))]
    if 'var' in q: I['script']=f'{naam}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {naam}_OnTransition\n\t.byte 0\n\n{naam}_OnTransition:\n\tsetvar {q["var"]}, 1\n\tend\n\n'
    pl=[(x-ox,y-oy) for x,y in Z.get('mens',())]; pl=pl or [(Z['start'][0]-ox,Z['start'][1]-oy-6-7*i) for i in range(9)]; i=0; I['trainers']=[]; I['npc']=[]
    for kl,nm,team,*t in q.get('t',()):
        gfx,cls,pic,mu,sx=KL[kl]; I['trainers'].append((gfx,*pl[i%len(pl)],cls,nm,sx,mu,[(a.split()[0],int(a.split()[1])) for a in team.split(',')],*t)); PIC[nm]=pic; i+=1
    for gfx,t,*xy in q.get('n',()): I['npc'].append((gfx,*(xy or pl[i%len(pl)]),t)); i+=1
    if 'geef' in q: gfx,x,y,f,*g=q['geef']; I['npc'].append((gfx,x,y,'',dict(script=f'{naam}_EventScript_Geef'))); I['geef']=(f,*g)
    if 'wild' in q: I['wild']=q['wild']
    if 'volk' in q: I.update(volk=q['volk'],bus=q['bus'])
    if 'dive' in q:                                           # duiken en bovenkomen: per strook een vaste plek op de andere kaart
        s=f'{naam}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_DIVE_WARP, {naam}_OnDive\n\t.byte 0\n\n{naam}_OnDive:\n\tgetplayerxy VAR_TEMP_0, VAR_TEMP_1\n'; e=''
        for i,(g,doel,x,y) in enumerate(q['dive']): s+=f'\tgoto_if_lt VAR_TEMP_0, {g}, {naam}_OnDive{i}\n' if i<len(q['dive'])-1 else f'\tgoto {naam}_OnDive{i}\n'; e+=f'\n{naam}_OnDive{i}:\n\tsetdivewarp MAP_{doel.upper()}, {x}, {y}\n\tend\n'
        I['script']=s+e+'\n'
    if 'bordnaar' in Z:
        I['borden']=[f"{scherm[k]}|{dict(W='West',O='East',N='North',Z='South')[Z['richt'][u]]}: {scherm[VER[k,u][0]]}" for u in Z['bordnaar']]
    elif Z['borden']:                                           # wegwijzers: één per uitgang aan de rand
        for u in [u for u in Z['uit'] if 'BOVEN' not in u][:len(Z['borden'])]:
            x,y=Z['uit'][u][0]; r_='West' if x==ox else 'East' if x==Z['W']-9 else 'North' if y==oy else 'South'; I.setdefault('borden',[]).append(f"{scherm[k]}|{r_}: {scherm[VER[k,u][0]]}")
    if 'bordtekst' in q: I['borden']=I['borden'][:len(Z['borden'])-len(q['bordtekst'])]+q['bordtekst']      # vaste borden van de kaart zelf (achteraan in k.borden)
for (k,u),(a,b) in VER.items(): INHOUD[k]['uit'][u]=(nr(a),b)
WATERPOKE=('poke:WAILMER',)
GYMPLEK=dict(smeltkroes_zuid='smeltkroes',smeltkroes=None)     # gym staat op een ander deel van de stad dan het Pokémon Center
ROEP=dict(lotad='Lo lo?',ducklett='Quack!',squawkabilly='Skraaa! Skraaa!',slaking='...Hnnng.',lombre='Lom lom!',toucannon='Tok tok tok.')
DANSERS=[('ORICORIO_POM_POM',18,16,'JOG_IN_PLACE_DOWN'),('ORICORIO_BAILE',22,16,'JOG_IN_PLACE_DOWN'),('SPINDA',20,18,'ROTATE_CLOCKWISE'),('ORICORIO_PAU',24,18,'JOG_IN_PLACE_LEFT'),('ORICORIO_SENSU',16,18,'JOG_IN_PLACE_RIGHT'),('QUAQUAVAL',20,11,'JOG_IN_PLACE_DOWN')]
dungeons()
def rest(p,rx,hoog,laag):                                     # vrije nummers buiten het eigen blok
    t=rd(p); a='// SIELO-TESTKAARTEN BEGIN'; t=t[:t.index(a)]+t[t.index('// SIELO-TESTKAARTEN EIND'):]; u={int(z) for z in re.findall(rx,t)}; return [n for n in range(laag,hoog) if n not in u]
# ---- tegelsets
LEV={g:json.load(open(f'{w}/{g}/levend.json')) for g in GROEPEN+GYMSETS if os.path.exists(f'{w}/{g}/levend.json')}      # stromend water en lichtjes: paletwissels
D=Q; C='// Gemaakt door tools/grounded/maptools/sielo_wereld.py; niet met de hand wijzigen.\n'; H=''
for g in GROEPEN+GYMSETS:
    d=f'{w}/{g}/'; o=f'data/tilesets/sielo/{g}/'; os.makedirs(R+o,exist_ok=True); im=Image.open(d+'tiles.png')
    P=np.zeros((16,16),'<u2')
    for i,l in enumerate(open(d+'paletten.pal')): P[i]=[(int(r)>>3)|(int(q)>>3)<<5|(int(b)>>3)<<10 for r,q,b in (z.split(',') for z in l.split())]
    P.tofile(R+o+'palettes.bin'); m=np.fromfile(d+'metatiles.bin','<u2').reshape(-1,8); assert len(m)<=1024,(g,len(m)); n=len(m); m=np.vstack([m,np.zeros((1024-n,8),'<u2')])
    a=np.zeros(1024,'<u2'); a[:n]=np.fromfile(d+'lagen.bin','<u2')<<12|np.fromfile(d+'gedrag.bin','<u2')
    for s in (0,1):
        t=im.crop((0,256*s,128,256*s+256)); t.save(R+o+f'tiles{s}.png',bits=4); k=max([i+1 for i in range(512) if m[512*s+i].any() or a[512*s+i]]+[1]); m[512*s:512*s+k].tofile(R+o+f'metatiles{s}.bin'); a[512*s:512*s+k].tofile(R+o+f'metatile_attributes{s}.bin'); N=f'Sielo_{g}{s}'
        C+=f'''
static const u32 sTiles_{N}[] = INCGFX_U32("{o}tiles{s}.png", ".4bpp.fastSmol");
static const u16 sMetatiles_{N}[] = INCBIN_U16("{o}metatiles{s}.bin");
static const u16 sAttributes_{N}[] = INCBIN_U16("{o}metatile_attributes{s}.bin");
'''
    C+=f'static const u16 ALIGNED(4) sPalettes_Sielo_{g}[] = INCBIN_U16("{o}palettes.bin");\n'
    for s in (0,1):
        N=f'Sielo_{g}{s}'; H+=f'extern const struct Tileset gTileset_{N};\n'
        C+=f'''const struct Tileset gTileset_{N} = {{
    .isCompressed = TRUE,
    .isSecondary = {'TRUE' if s else 'FALSE'},
    .tiles = sTiles_{N},
    .palettes = (const u16 (*)[16])sPalettes_Sielo_{g},
    .metatiles = sMetatiles_{N},
    .metatileAttributes = sAttributes_{N},
    .callback = {'InitTilesetAnim_Disco' if g=='discogrot' and s else 'InitTilesetAnim_Levend_'+g if g in LEV and s else 'NULL'},
}};
'''
def levend_c():
    """code voor stromend water en lichtjes: elke stap krijgen een paar paletplekken een andere kleur; er bewegen geen tegels"""
    if not LEV: return ''
    rgb=lambda c:c[0]>>3|c[1]>>3<<5|c[2]>>3<<10
    s="""
#define LEVEND_STAPPEN 16
#define LEVEND_FRAMES 7

struct LevendeKleur
{
    u8 palet;
    u8 plek;
    u16 kleuren[LEVEND_STAPPEN];
};

// Sielo: stromend water, glinstering en vuurvliegjes zijn paletwissels
static void UpdateLevendeKleuren(const struct LevendeKleur *lijst, u32 aantal, u16 timer)
{
    u32 i, stap = timer / LEVEND_FRAMES, paletten = 0;

    if (timer % LEVEND_FRAMES != 0)
        return;
    for (i = 0; i < aantal; i++)
    {
        gPlttBufferUnfaded[BG_PLTT_ID(lijst[i].palet) + lijst[i].plek] = lijst[i].kleuren[stap];
        paletten |= 1 << lijst[i].palet;
    }
    if (!gPaletteFade.active && FindTaskIdByFunc(Task_BattleTransition_Intro) == TASK_NONE)
    {
        for (i = 0; i < aantal; i++)
            gPlttBufferFaded[BG_PLTT_ID(lijst[i].palet) + lijst[i].plek] = lijst[i].kleuren[stap];
        UpdatePalettesWithTime(paletten);
    }
}
"""
    for g,L_ in LEV.items():
        s+=f"\nstatic const struct LevendeKleur sLevend_{g}[] =\n{{\n"+''.join('    {%d, %d, {%s}},\n'%(p,i,', '.join('0x%04X'%rgb(c) for c in cs)) for p,i,cs in L_)+f"""}};

static void TilesetAnim_Levend_{g}(u16 timer)
{{
    UpdateLevendeKleuren(sLevend_{g}, ARRAY_COUNT(sLevend_{g}), timer);
}}

void InitTilesetAnim_Levend_{g}(void)
{{
    sSecondaryTilesetAnimCounter = 0;
    sSecondaryTilesetAnimCounterMax = LEVEND_STAPPEN * LEVEND_FRAMES;
    sSecondaryTilesetAnimCallback = TilesetAnim_Levend_{g};
}}
"""
    return s
a=json.load(open(R+'docs/concept/kaarten/disco/data/discogrot/palanim.json')); n=len(a['paletten']); shutil.copy(R+'docs/concept/kaarten/disco/data/discogrot/palanim.bin',R+'data/tilesets/sielo/discogrot/palanim.bin')
blok('src/tileset_anims.c',f"""static const u16 sDiscoPals[] = INCBIN_U16("data/tilesets/sielo/discogrot/palanim.bin");
static const u8 sDiscoPalNums[{n}] = {{ {', '.join(map(str,a['paletten']))} }};

// Discogrot: de lichten zijn paletwissels, er bewegen geen tegels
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
"""+levend_c()); blok('include/tileset_anims.h','void InitTilesetAnim_Disco(void);\n'+''.join(f'void InitTilesetAnim_Levend_{g}(void);\n' for g in LEV),'#endif')
wr('src/data/tilesets/sielo.h',C); blok('src/tilesets.c','#include "data/tilesets/sielo.h"'); blok('include/tilesets.h',H,'#endif')
# ---- layouts
L=json.loads(rd('data/layouts/layouts.json')); lay={l['id']:l for l in L['layouts'] if 'id' in l}
for k,(naam,ID,*_) in KAART.items():
    if k not in D: continue
    o=f'data/layouts/{naam}/'; os.makedirs(R+o,exist_ok=True); shutil.copy(f'{w}/{k}.map',R+o+'map.bin'); shutil.copy(f'{w}/{k}.border',R+o+'border.bin'); q=D[k]
    e=dict(id=f'LAYOUT_{ID}',name=f'{naam}_Layout',width=q['W'],height=q['H'],primary_tileset=f"gTileset_Sielo_{q['groep']}0",secondary_tileset=f"gTileset_Sielo_{q['groep']}1",border_filepath=o+'border.bin',blockdata_filepath=o+'map.bin',layout_version='emerald')
    if e['id'] in lay: lay[e['id']].clear(); lay[e['id']].update(e)
    else: L['layouts'].append(e); lay[e['id']]=e
for k in gymzalen.GYM:
    e=gymzalen.layouts(KAART[k][0],KAART[k][1],k)
    if e['id'] in lay: lay[e['id']].clear(); lay[e['id']].update(e)
    else: L['layouts'].append(e); lay[e['id']]=e
wr('data/layouts/layouts.json',json.dumps(L,indent=2,ensure_ascii=False)+'\n')
# ---- hulp voor kaarten
def cellen(l):
    m=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); return m>>10&3,m>>12,m&1023
def bereik(d,el,s,water=False):
    s=s if isinstance(s,list) else [s]; z={c:0 for c in s}; q=list(s)
    for c in q:
        for a,b in ((0,1),(0,-1),(1,0),(-1,0)):
            n=(c[0]+a,c[1]+b)
            if n in z or not(0<=n[0]<d.shape[1] and 0<=n[1]<d.shape[0]) or d[n[1],n[0]]: continue
            h,i=el[c[1],c[0]],el[n[1],n[0]]
            if 1 in(h,i):
                if not water or h!=i and {h,i}!={1,3}: continue
            elif h and i and h!=i or (h==0)!=(i==0) and b==0: continue
            z[n]=z[c]+1; q.append(n)
    return z
def esc(s): return s.replace('Pokemon','POKéMON').replace('Poke Ball','POKé BALL').replace('Pokedex','POKéDEX').replace('"','')
def tekst(label,s,bord=False):
    """alinea's gescheiden met '|'; breekt zelf af op 34 tekens"""
    uit=[]; al=[textwrap.wrap(p.strip(),34,break_on_hyphens=False) for p in esc(s).split('|')]
    for i,r in enumerate(al):
        for j,q in enumerate(r):
            e='$' if i==len(al)-1 and j==len(r)-1 else '\\p' if j==len(r)-1 else '\\n' if j==0 else '\\l'; uit.append(f'\t.string "{q}{e}"\n')
    if bord and len(al)==2 and len(al[0])==len(al[1])==1: uit=[f'\t.string "{al[0][0]}\\n"\n',f'\t.string "{al[1][0]}$"\n']
    return f'{label}:\n'+''.join(uit)+'\n'
def obj(gfx,x,y,el,script,flag='0',mv='MOVEMENT_TYPE_FACE_DOWN',tr=None,rx=0,ry=0,lid=None,item=None):
    o=dict(local_id=lid) if lid else {}
    return o|dict(graphics_id=gfx if gfx.startswith('OBJ_') else 'OBJ_EVENT_GFX_'+gfx,x=x,y=y,elevation=int(el),movement_type=mv,movement_range_x=rx,movement_range_y=ry,trainer_type='TRAINER_TYPE_NORMAL' if tr else 'TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id=str(tr or item or 0),script=script,flag=flag)
warp=lambda x,y,m,i:dict(x=x,y=y,elevation=0,dest_map=m if m.startswith('MAP_') else 'MAP_'+m,dest_warp_id=str(i))
sign=lambda x,y,s,f='ANY':dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_'+f,script=s)
MAPS=[]
def kaart(naam,ID,layout,muziek,sec,typ,ob,wa,bg,scr,co=(),con=None,weer='WEATHER_NONE',popup=False):
    buiten=typ in('TOWN','ROUTE'); MAPS.append(naam)
    wr(f'data/maps/{naam}/map.json',json.dumps(dict(id='MAP_'+ID,name=naam,layout=layout,music=muziek,region='REGION_HOENN',region_map_section=sec,requires_flash=False,weather=weer,map_type='MAP_TYPE_'+typ,allow_cycling=buiten or typ=='UNDERGROUND',allow_escaping=typ=='UNDERGROUND',allow_running=typ!='INDOOR',show_map_name=popup,battle_scene='MAP_BATTLE_SCENE_NORMAL',connections=con,object_events=ob,warp_events=wa,coord_events=list(co),bg_events=bg),indent=2,ensure_ascii=False)+'\n')
    if '_MapScripts::' not in scr: scr=f'{naam}_MapScripts::\n\t.byte 0\n\n'+scr
    wr(f'data/maps/{naam}/scripts.inc','@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)\n'+scr)
# ---- deuren verdelen: elke deur krijgt een binnenkaart
BIN=dict(HOUSE1='LAYOUT_HOUSE1',HOUSE2='LAYOUT_HOUSE2',BED='LAYOUT_HOUSE_WITH_BED',SMALL='LAYOUT_FORTREE_CITY_HOUSE1',LAB='LAYOUT_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB',F1='LAYOUT_LITTLEROOT_TOWN_BRENDANS_HOUSE_1F')
MAT=dict(HOUSE1=[(3,8),(4,8)],HOUSE2=[(3,7),(4,7)],BED=[(3,7),(4,7)],SMALL=[(3,5),(4,5)],LAB=[(6,12),(7,12)])
STAN={}
def standplaats(soort,n):
    """vrije plek waar een NPC niemand insluit: ver genoeg van de mat, alles blijft bereikbaar"""
    if soort not in STAN:
        d,el,_=cellen(lay[BIN[soort]]); s=MAT[soort][0]; z=bereik(d,el,s); ok=[]
        for c,a in z.items():
            if a<3 or (c[0],c[1]+1) not in z: continue
            d2=d.copy(); d2[c[1],c[0]]=1
            if len(bereik(d2,el,s))==len(z)-1: ok.append(c)
        STAN[soort]=(sorted(ok,key=lambda c:(c[1],c[0])),el)
    ok,el=STAN[soort]; c=ok[(n*7+2)%len(ok)]; return c,el[c[1],c[0]]
FL=[]                                                         # items die op de grond liggen: vlagnaam
GYMTR=set()                                                   # gymtrainers spelen iets slimmer
VB=[]                                                         # verborgen items: eigen nummers vanaf FLAG_HIDDEN_ITEMS_START (de oude Hoenn-namen gebruikt niemand meer)
TR=[]                                                         # trainers
GRFX=lambda s:f'OBJ_EVENT_GFX_SPECIES({s[5:]})' if s.startswith('poke:') else 'OBJ_EVENT_GFX_'+s.upper()
for k,(naam,ID,sec,muziek,typ,weer) in KAART.items():
    q=D[k]; I=INHOUD[k]; ox,oy=q['off']; d,el,mt=cellen(lay['LAYOUT_'+ID]); T=lambda x,y:(x+ox,y+oy); scr=I.get('script',''); txt=''; ob=[]; wa=[]; bg=[]; co=[]; WN={}
    E=lambda x,y:3 if el[y,x]==1 else el[y,x]
    for n,cs in q['uit'].items():
        WN[n]=len(wa)+len(cs)//2
        for i,c in enumerate(cs): wa.append(warp(*c,*I['uit'][n])); n in q.get('naar',{}) and wa[-1].update(cel=i)   # delen: cel voor cel, zo verspringt er niets
    for a,b in q.get('dungeon',{}).get('trap',()): i=len(wa); wa+=[warp(*a,ID,i+1),warp(*b,ID,i)]          # ladders tussen de verdiepingen
    I['wn']=WN; I['q']=q; huis=0
    deuren={tuple(c) for c in q['deuren']}; vast={T(*c):v for c,v in I.get('deur',{}).items()}; assert set(vast)<=deuren,(k,set(vast)-deuren)
    for c in sorted(deuren,key=lambda c:(-c[1],c[0])):
        v=vast.get(c); i=len(wa)
        if isinstance(v,str) and v.startswith('dicht:') and GYMPLEK.get(k,k) in gymzalen.GYM: v=KAART[GYMPLEK.get(k,k)][1]+'_GYM'
        if isinstance(v,str) and v.startswith('dicht:'): lk=f'Locked{(txt.count(naam+"_Text_Locked") or "")}'; bg.append(sign(*c,f'{naam}_EventScript_{lk}','NORTH')); mm=np.fromfile(R+f'data/layouts/{naam}/map.bin','<u2'); mm[c[1]*q['W']+c[0]]|=0x400; mm.tofile(R+f'data/layouts/{naam}/map.bin'); d,el,mt=cellen(lay['LAYOUT_'+ID]); scr+=f'{naam}_EventScript_{lk}::\n\tmsgbox {naam}_Text_{lk}, MSGBOX_SIGN\n\tend\n\n'; txt+=tekst(f'{naam}_Text_{lk}',v[6:]); continue
        if isinstance(v,str): wa.append(warp(*c,v,0)); I.setdefault('terug',{})[v]=i; continue
        if v is None: soort,gfx,t=I['huizen'][huis]; huis+=1; hn=f'{naam}_House{huis}'; hid=f'{ID}_HOUSE{huis}'
        else: hn,hid,soort,gfx,t=naam+'_'+v[0],ID+'_'+v[1],*v[2:]
        wa.append(warp(*c,hid,0)); p,e=standplaats(soort,huis+i); s=f'{hn}_EventScript_Npc::\n\tmsgbox {hn}_Text_Npc, MSGBOX_NPC\n\tend\n\n'+tekst(f'{hn}_Text_Npc',t)
        kaart(hn,hid,BIN[soort],I.get('binnenmuziek',muziek),sec,'INDOOR',[obj(GRFX(gfx),*p,e,f'{hn}_EventScript_Npc',mv='MOVEMENT_TYPE_LOOK_AROUND')],[warp(*m,ID,i) for m in MAT[soort]],[],s)
    assert huis==len(I.get('huizen',())),(k,'huizen',huis,len(I.get('huizen',())))
    nat='richt' in q; start=[tuple(c) for c in (q['start'],*q.get('ook',()))]; los=bereik(d,el,start,nat); bezet=set()
    def plek(x,y,gras=False):
        """dichtstbijzijnde bereikbare plek (kaartcoördinaat van de tekening) die geen doorgang afsluit"""
        X,Y=T(x,y); los_=los; st_=start
        if 'dungeon' in q:                                      # het eiland waar deze plek op ligt; van de puzzel af
            G=q['dungeon']; st_=[min((tuple(c) for c in q['alles'] if not d[c[1],c[0]] and el[c[1],c[0]] not in(0,1)),key=lambda c:abs(c[0]-X)+abs(c[1]-Y))]; los_=bereik(d,el,st_,nat)
            los_={c:v for c,v in los_.items() if not any(a[2]-1<=c[0]<=a[2]+a[4] and a[3]-1<=c[1]<=a[3]+a[5] for a in G['patches']) and not any(abs(c[0]-a[0])+abs(c[1]-a[1])<2 for a in G['punten'])}; n0=len(bereik(d,el,st_,nat))
        else: n0=len(los)
        for c in sorted(los_,key=lambda c:abs(c[0]-X)+abs(c[1]-Y))[:80]:
            if c in bezet or list(c) in q.get('bedekt',()) or el[c[1],c[0]] in(0,1) or any(c==(a['x'],a['y']) for a in wa): continue
            if 'dungeon' not in q and any(abs(c[0]-a['x'])+abs(c[1]-a['y'])<6 for a in wa if a['dest_map'] in {'MAP_'+KAART[z][1] for z in DUN}): continue      # niemand staat je op te wachten voor een grotmond
            d2=d.copy(); d2[c[1],c[0]]=1
            for b in bezet: d2[b[1],b[0]]=1
            if len(bereik(d2,el,st_,nat))>=n0-1-len(bezet): bezet.add(c); return c
        raise SystemExit(f'geen plek {k} {x},{y}')
    def waterplek(x,y):
        """een Pokémon die in het water hoort: vlak bij de kant, zodat je hem kunt aanspreken"""
        X,Y=T(x,y); c=min(((a,b) for b in range(1,d.shape[0]-1) for a in range(1,d.shape[1]-1) if (el[b,a-1:a+2]==1).all() and not d[b,a] and (a,b+1) in los and (a,b) not in bezet),key=lambda c:abs(c[0]-X)+abs(c[1]-Y)); bezet.add(c); return c
    for a,x,y,ri in q['npc']:                                   # Pokémon in het veld
        if 'lamigo' in a.lower(): bezet.add((x,y)); ob.append(obj('OBJ_EVENT_GFX_SPECIES(FLAMIGO)',x,y,E(x,y),f'{naam}_EventScript_Flamigo',mv='MOVEMENT_TYPE_FACE_'+('DOWN','UP','LEFT','RIGHT')[ri]))
    if any('FLAMIGO' in o['graphics_id'] for o in ob): scr+=f'{naam}_EventScript_Flamigo::\n\tlock\n\twaitse\n\tplaymoncry SPECIES_FLAMIGO, CRY_MODE_NORMAL\n\tmsgbox {naam}_Text_Flamigo, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Flamigo','FLAMIGO: Miiigo!')
    for i,n in enumerate(I.get('npc',()),1):
        gfx,x,y,t,*ex=n; ex=ex[0] if ex else {}; nat_=gfx in WATERPOKE; c=waterplek(x,y) if nat_ else plek(x,y); s=ex.get('script',f'{naam}_EventScript_Npc{i}')
        ob.append(obj(GRFX(gfx),*c,E(*c),s,mv=ex.get('mv','MOVEMENT_TYPE_LOOK_AROUND'),lid=ex.get('lid'),rx=int('WANDER' in ex.get('mv','')),ry=int('WANDER' in ex.get('mv',''))))
        if HENGELS.get(naam,(0,))[0]==i: assert gfx=='fisherman'; scr+=hengel(naam,i); txt+=tekst(f'{naam}_Text_Npc{i}',HENGELS[naam][2])+tekst(f'{naam}_Text_Npc{i}Klaar',HENGELS[naam][3]); continue
        if t and 'cry' in ex: scr+=f'{s}::\n\tlock\n\tfaceplayer\n\twaitse\n\tplaymoncry SPECIES_{ex["cry"]}, CRY_MODE_NORMAL\n\tmsgbox {naam}_Text_Npc{i}, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Npc{i}',t)
        elif t: scr+=f'{s}::\n\tmsgbox {naam}_Text_Npc{i}, MSGBOX_NPC\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Npc{i}',t)
    for i,((gfx,x,y,ri),t) in enumerate(zip(q.get('volk',()),I.get('volk',()),strict=True),1):   # mensen, Pokémon, bus en boten precies op de plek van de tekening (switimoksi_rom.py)
        s=f'{naam}_EventScript_Volk{i}'; ob.append(obj(GRFX(gfx),x,y,E(x,y),s,mv='MOVEMENT_TYPE_FACE_'+('DOWN','UP','LEFT','RIGHT')[ri])); scr+=f'{s}::\n\tmsgbox {naam}_Text_Volk{i}, MSGBOX_NPC\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Volk{i}',t); bezet.add((x,y))
    for m_ in dict.fromkeys(a for a,*_ in q.get('mon',())): M_=m_.capitalize(); scr+=f'{naam}_EventScript_{M_}::\n\tlock\n\tfaceplayer\n\twaitse\n\tplaymoncry SPECIES_{m_.upper()}, CRY_MODE_NORMAL\n\tmsgbox {naam}_Text_{M_}, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n'; txt+=tekst(f'{naam}_Text_{M_}',m_.upper()+': '+ROEP[m_])
    for m_,x,y,ri in q.get('mon',()): ob.append(obj(f'OBJ_EVENT_GFX_SPECIES({m_.upper()})',x,y,E(x,y),f'{naam}_EventScript_{m_.capitalize()}',mv='MOVEMENT_TYPE_FACE_'+('DOWN','UP','LEFT','RIGHT')[ri])); bezet.add((x,y))
    for n,x,y in q.get('los',()): ob.append(obj('OBJ_EVENT_GFX_SWITI_'+n.upper(),x,y,E(x,y),f'{naam}_EventScript_Bus' if n=='bus' else '0x0'))
    if 'bus' in I: scr+=f'{naam}_EventScript_Bus::\n\tmsgbox {naam}_Text_Bus, MSGBOX_SIGN\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Bus',I['bus']); bg+=[sign(x+d,y,f'{naam}_EventScript_Bus') for n,x,y in q['los'] if n=='bus' for d in (-1,1,2)]
    if 'geef' in I:
        f,t1,its,t2=I['geef']; n_=f'{naam}_EventScript_Geef'; FL.append(f'FLAG_SIELO_{f}')
        scr+=f'{n_}::\n\tlock\n\tfaceplayer\n\tgoto_if_set FLAG_SIELO_{f}, {n_}Klaar\n\tmsgbox {naam}_Text_Geef, MSGBOX_DEFAULT\n'+''.join(f'\tgiveitem ITEM_{i}\n' for i in its.split())+f'\tsetflag FLAG_SIELO_{f}\n{n_}Klaar:\n\tmsgbox {naam}_Text_GeefKlaar, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Geef',t1)+tekst(f'{naam}_Text_GeefKlaar',t2)
    if 'wild' in I:                                             # Pokémon die op één plek staat te wachten: blijft terugkomen tot hij gevangen is
        so,lvl,x,y,f=I['wild']; c=plek(x,y); f='FLAG_SIELO_'+f; FL.append(f); n_=f'{naam}_EventScript_Wild'; ob.append(obj(f'OBJ_EVENT_GFX_SPECIES({so})',*c,E(*c),n_,f,mv='MOVEMENT_TYPE_LOOK_AROUND'))
        scr+=f'{n_}::\n\tlock\n\tfaceplayer\n\twaitse\n\tplaymoncry SPECIES_{so}, CRY_MODE_ENCOUNTER\n\tdelay 40\n\twaitmoncry\n\tsetwildbattle SPECIES_{so}, {lvl}\n\tdowildbattle\n\tspecialvar VAR_RESULT, GetBattleOutcome\n\tgoto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, {n_}Klaar\n\tsetflag {f}\n\tremoveobject VAR_LAST_TALKED\n{n_}Klaar:\n\trelease\n\tend\n\n'
    if k=='discogrot': ob+=[obj(f'OBJ_EVENT_GFX_SPECIES({s})',x,y,3,'0x0',mv='MOVEMENT_TYPE_'+t) for s,x,y,t in DANSERS]; bezet|={(x,y) for s,x,y,t in DANSERS}
    for gfx,x,y,cls,nm,sexe,mus,team,t1,t2,t3,*ex in I.get('trainers',()):      # achteraan mag dict(kijk='UP',zicht=4): vaste kijkrichting
        ex=ex[0] if ex else {}; c=plek(x,y); ex and c!=T(x,y) and print('  LET OP: trainer verschoven',k,nm,(x,y),c); tid=f'TRAINER_SIELO_{nm.upper()}'; TR.append((tid,nm,cls,sexe,mus,team)); s=f'{naam}_EventScript_{nm}'
        ob.append(obj(GRFX(gfx),*c,E(*c),s,mv='MOVEMENT_TYPE_'+('FACE_'+ex['kijk'] if 'kijk' in ex else 'LOOK_AROUND'),tr=ex.get('zicht',3))); scr+=f'{s}::\n\ttrainerbattle_single {tid}, {naam}_Text_{nm}Intro, {naam}_Text_{nm}Defeat\n\tmsgbox {naam}_Text_{nm}Post, MSGBOX_AUTOCLOSE\n\tend\n\n'
        for a,t in zip(('Intro','Defeat','Post'),(t1,t2,t3)): txt+=tekst(f'{naam}_Text_{nm}{a}',t)
    assert len(q['items'])==len(I.get('items',())),(k,'items',q['items'])
    for (x,y),it in zip(q['items'],I.get('items',())):
        f=f'FLAG_ITEM_{ID}_{it}'; FL.append(f); assert (x,y) in los or [x,y] in q.get('alles',()),(k,x,y); ob.append(obj(GRFX('item_ball'),x,y,E(x,y),'Common_EventScript_FindItem',f,item='ITEM_'+it,rx=1,ry=1))
    vb=q.get('verborgen',[]); assert len(vb)==len(I.get('verborgen',())),(k,'verborgen',vb)
    for (x,y),it in zip(vb,I.get('verborgen',())): f=f'FLAG_HIDDEN_ITEM_SIELO_{len(VB)}'; VB.append(f'{ID} {it}'); bg.append(dict(type='hidden_item',x=x,y=y,elevation=0,item='ITEM_'+it,flag=f))
    assert len(q['borden'])==len(I.get('borden',())),(k,'borden',q['borden'])
    for i,((x,y),t) in enumerate(zip(q['borden'],I.get('borden',())),1): bg.append(sign(x,y,f'{naam}_EventScript_Sign{i}')); scr+=f'{naam}_EventScript_Sign{i}::\n\tmsgbox {naam}_Text_Sign{i}, MSGBOX_SIGN\n\tend\n\n'; txt+=tekst(f'{naam}_Text_Sign{i}',t,True)
    for lb,t in I.get('teksten',{}).items(): txt+=tekst(lb,t)
    for n,s,var in I.get('stop',()): co+=[dict(type='trigger',x=x,y=y,elevation=int(el[y,x]),var=var,var_value='0',script=s) for x,y in q['uit'][n]]
    assert len(ob)<=63,(k,len(ob)); I['klaar']=(naam,'MAP_'+ID,ID,ob,wa,bg,scr+txt,co,sec,muziek,typ,weer)
ID2={v[1]:k for k,v in KAART.items()}
for k,I in INHOUD.items():                                      # nu alle nummers bekend zijn: uitgangen naar elkaar laten wijzen
    naam,mid,ID,ob,wa,bg,scr,co,sec,muziek,typ,weer=I['klaar']
    for q in wa:
        doel=ID2.get(q['dest_map'][4:])
        c=q.pop('cel',None)
        if doel and doel!=k: q['dest_warp_id']=str(INHOUD[doel]['wn'][q['dest_warp_id']]-(c==0))
    kaart(naam,ID,'LAYOUT_'+ID,muziek,sec,typ,ob,wa,bg,scr,co,[dict(map='MAP_'+KAART[m][1],offset=0,direction=r) for m,r in I.get('vast',())] or None,weer,typ in('TOWN','ROUTE','UNDERGROUND'))
# ---- binnenkant van de gyms
def gymtrainer(N,kl,nm,team,intro=None,verlies='',na=None,x=0,y=0,mv='MOVEMENT_TYPE_FACE_DOWN',zicht=1,flag='0'):
    """Trainer in een gym. kl = sleutel uit KL (sielo_regio.py), team = 'SOORT level,SOORT level'. Geeft (trainernummer, object, script, teksten).
    Met intro + na: gewone trainer (object + script klaar). Zonder intro: alleen het team en de verliestekst {N}_Text_{nm}Defeat, voor een eigen script met trainerbattle_no_intro."""
    gfx,cls,pic,mu,sx=KL[kl]; tid=f'TRAINER_SIELO_{nm.upper()}'; assert tid not in {t[0] for t in TR},nm; PIC[nm]=pic; s=f'{N}_EventScript_{nm}'
    TR.append((tid,nm,cls,sx,mu,[(a.split()[0],int(a.split()[1])) for a in team.split(',')])); GYMTR.add(tid); t=tekst(f'{N}_Text_{nm}Defeat',verlies)
    if intro is None: return tid,None,'',t
    t+=tekst(f'{N}_Text_{nm}Intro',intro)+tekst(f'{N}_Text_{nm}Post',na)
    return tid,obj('OBJ_EVENT_GFX_'+gfx.upper(),x,y,3,s,flag=flag,mv=mv,tr=zicht),f'{s}::\n\ttrainerbattle_single {tid}, {N}_Text_{nm}Intro, {N}_Text_{nm}Defeat\n\tmsgbox {N}_Text_{nm}Post, MSGBOX_AUTOCLOSE\n\tend\n\n',t
for k,(n_,fn) in gymzalen.GYM.items():
    naam,ID,sec=KAART[k][:3]; van=next((a for a,b in GYMPLEK.items() if b==k),k); ob,wa,bg,scr,vl_=fn(gymzalen.zaal(n_),naam+'_Gym',ID+'_GYM',dict(obj=obj,warp=warp,sign=sign,tekst=tekst,trainer=gymtrainer)); FL+=vl_
    ob,bg,scr=gymzalen.leider(k,naam+'_Gym',ob,bg,scr)
    kaart(naam+'_Gym',ID+'_GYM',f'LAYOUT_{ID}_GYM','MUS_GYM',sec,'INDOOR',ob,[warp(*q[1:],KAART[van][1],INHOUD[van]['terug'][ID+'_GYM']) if isinstance(q,tuple) else q for q in wa],bg,scr)
# ---- Pokémon Centers, winkels, spelershuis
def pas(naam,fn):
    p=f'data/maps/{naam}/map.json'; j=json.loads(rd(p)); fn(j); wr(p,json.dumps(j,indent=2,ensure_ascii=False)+'\n')
HEAL=[]
for k,I in INHOUD.items():
    ID=KAART[k][1]; naam=KAART[k][0]; tr=I.get('terug',{}); pc,ma=ID+'_POKEMON_CENTER_1F',ID+'_MART'
    if pc in tr:
        x,y=[(q['x'],q['y']) for q in I['klaar'][4]][tr[pc]]; HEAL.append(dict(id='HEAL_LOCATION_'+ID,map='MAP_'+ID,x=x,y=y+1,respawn_map='MAP_'+pc,respawn_npc=f'LOCALID_{ID}_NURSE'))
        if k!='startstad':
            n=naam+'_PokemonCenter_1F'; gfx,t=I['pc']
            kaart(n,pc,'LAYOUT_POKEMON_CENTER_1F','MUS_POKE_CENTER',KAART[k][2],'INDOOR',[obj(GRFX('nurse'),7,2,3,f'{n}_EventScript_Nurse',lid=f'LOCALID_{ID}_NURSE'),obj(GRFX(gfx),10,6,3,f'{n}_EventScript_Npc',mv='MOVEMENT_TYPE_LOOK_AROUND')],
              [warp(7,8,ID,tr[pc]),warp(6,8,ID,tr[pc]),dict(x=1,y=6,elevation=4,dest_map='MAP_START_TOWN_POKEMON_CENTER_2F',dest_warp_id='0')],[],
              f'{n}_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, {n}_OnTransition\n\t.byte 0\n\n{n}_OnTransition:\n\tsetrespawn HEAL_LOCATION_{ID}\n\tend\n\n{n}_EventScript_Nurse::\n\tsetvar VAR_0x800B, 1\n\tcall Common_EventScript_PkmnCenterNurse\n\twaitmessage\n\twaitbuttonpress\n\trelease\n\tend\n\n{n}_EventScript_Npc::\n\tmsgbox {n}_Text_Npc, MSGBOX_NPC\n\tend\n\n'+tekst(f'{n}_Text_Npc',t))
    if ma in tr and k!='startstad':
        n=naam+'_Mart'; gfx,t=I['mart']
        kaart(n,ma,'LAYOUT_MART','MUS_POKE_MART',KAART[k][2],'INDOOR',[obj(GRFX('mart_employee'),1,3,3,f'{n}_EventScript_Clerk',mv='MOVEMENT_TYPE_FACE_RIGHT'),obj(GRFX(gfx),5,5,3,f'{n}_EventScript_Npc')],[warp(3,7,ID,tr[ma]),warp(4,7,ID,tr[ma])],[],
          f'{n}_EventScript_Clerk::\n\tlock\n\tfaceplayer\n\tmessage gText_HowMayIServeYou\n\twaitmessage\n\tpokemart {n}_Pokemart\n\tmsgbox gText_PleaseComeAgain, MSGBOX_DEFAULT\n\trelease\n\tend\n\n\t.align 2\n{n}_Pokemart:\n'+''.join(f'\t.2byte ITEM_{i}\n' for i in I['waren'])+f'\tpokemartlistend\n\n{n}_EventScript_Npc::\n\tmsgbox {n}_Text_Npc, MSGBOX_NPC\n\tend\n\n'+tekst(f'{n}_Text_Npc',t))
st=INHOUD['startstad']['terug']
def naar(ids):
    def f(j):
        for q in j['warp_events']:
            if q['dest_map']=='MAP_START_TOWN': q['dest_warp_id']=str(ids)
    return f
pas('StartTown_PokemonCenter_1F',naar(st['START_TOWN_POKEMON_CENTER_1F'])); pas('StartTown_Mart',naar(st['START_TOWN_MART']))
for n in ('Stock_House1','Stock_House2'): pas(n,naar(0))
pas('StartTown_PokemonCenter_2F',lambda j:j['warp_events'][0].update(dest_map='MAP_DYNAMIC',dest_warp_id='WARP_ID_DYNAMIC'))
pas('TestMap',lambda j:j.update(connections=None))
for v in ('1F','2F'):
    j=json.loads(rd(f'data/maps/Stock_TwoStory_{v}/map.json')); n='StartTown_PlayersHouse_'+v; wa=j['warp_events']
    for q in wa:
        if q['dest_map']=='MAP_TEST_MAP': q.update(dest_map='MAP_START_TOWN',dest_warp_id=str(st['START_TOWN_PLAYERS_HOUSE_1F']))
        else: q['dest_map']='MAP_START_TOWN_PLAYERS_HOUSE_'+('2F' if v=='1F' else '1F')
    for o in j['object_events']: o.pop('local_id',None)
    kaart(n,'START_TOWN_PLAYERS_HOUSE_'+v,j['layout'],'MUS_FU_CALTURA','MAPSEC_START_TOWN','INDOOR',j['object_events'],wa,j['bg_events'],'')
wr('src/data/heal_locations.json',json.dumps(dict(heal_locations=HEAL),indent=2)+'\n')
# ---- registratie
DORPEN={'Kloofdorp','Watervalstad','Oerwouddorp','Koffiedorp','Rivierdorp','Vissersdorp','Wijnvallei','Meren','Hoogmeer','Galapagos'}
j=json.loads(rd('data/maps/map_groups.json')); G1,G2,G3='gMapGroup_FullyUngrounded','gMapGroup_SieloWereld','gMapGroup_SieloHuizen'; g=j[G1]; oud=[m for m in g if m.startswith('StartTown') and m.split('_')[-1][:5]!='House' and m in g[:4] or m.startswith('Stock_') or m=='TestMap']
nieuw=lambda m:m.split('_')[0] in {KAART[k][0] for k in NIEUW}
j[G1]=oud+[m for m in MAPS if m not in oud and not nieuw(m)]; j[G2]=[m for m in MAPS if nieuw(m) and '_House' not in m]; G4='gMapGroup_SieloDorpen'; dorp=lambda m:m.split('_')[0] in DORPEN; H_=[m for m in MAPS if nieuw(m) and '_House' in m]; j[G3]=[m for m in H_ if not dorp(m)]; j[G4]=[m for m in H_ if dorp(m)]   # hooguit 127 per groep
for a,b in ((G1,G2),(G2,G3),(G3,G4)):
    if b not in j['group_order']: j['group_order'].insert(j['group_order'].index(a)+1,b)
print('kaarten per groep:',*(len(j[q]) for q in (G1,G2,G3,G4))); assert max(len(j[q]) for q in (G1,G2,G3,G4))<=127; wr('data/maps/map_groups.json',json.dumps(j,indent=2)+'\n')
blok('data/event_scripts.s',''.join(f'\t.include "data/maps/{m}/scripts.inc"\n' for m in MAPS if m!='StartTown'),'\t.include "data/maps/TestMap/scripts.inc"',c='@')
vl=[1900+i for i in range(100)]; vl=rest('include/constants/flags.h',r'FLAG_GROUNDED\((\d+)\)',2048,1900)+rest('include/constants/flags.h',r'FLAG_GROUNDED\((\d+)\)',1900,1000)[::-1]; assert len(set(FL))==len(FL)
blok('include/constants/flags.h',''.join(f'#define {f:<46} FLAG_GROUNDED({vl[i]})\n' for i,f in enumerate(FL))+''.join(f'#define FLAG_HIDDEN_ITEM_SIELO_{i:<23} (FLAG_HIDDEN_ITEMS_START + {i}) // {t}\n' for i,t in enumerate(VB)),'#endif'); assert len(VB)<=112
vast={a:int(b) for a,b in re.findall(r'#define (TRAINER_\w+)\s+(\d+)',rd('include/constants/opponents.h'))}; _n=list(vast.values()); vast={a:b for i,(a,b) in enumerate(vast.items()) if b not in _n[:i]}   # na een merge kunnen twee trainers hetzelfde nummer hebben: de tweede krijgt een nieuw
vrij=[n for n in rest('include/constants/opponents.h',r'#define TRAINER_\w+\s+(\d+)',1200,6)[::-1] if n not in vast.values()]
assert len({t[0] for t in TR})==len(TR),('trainernaam dubbel',[a for a in {t[0] for t in TR} if [t[0] for t in TR].count(a)>1])
nrs=[vast.get(t[0]) or vrij.pop(0) for t in TR]; assert len(set(nrs))==len(TR); print('trainernummers over',len(vrij),'vlaggen over',len(vl)-len(FL))
blok('include/constants/opponents.h',''.join(f'#define {t[0]:<42} {nrs[i]}\n' for i,t in enumerate(TR)),'// NOTE: Because each Trainer' if '// NOTE: Because each Trainer' in rd('include/constants/opponents.h') else '#define TRAINERS_COUNT_EMERALD')
IV=lambda tm:min(31,8+max(l for _,l in tm)//4)
blok('src/data/trainers.party','\n'.join(f'=== {tid} ===\nName: {nm}\nClass: {cls}\nPic: {PIC.get(nm,cls)}\nGender: {sx}\nMusic: {mu}\nDouble Battle: No\nAI: Check Bad Move / Try To Faint{" / Check Viability"*(tid in GYMTR)}\n\n'+'\n'.join(f'{s}\nLevel: {l}\nIVs: {IV(tm)} HP / {IV(tm)} Atk / {IV(tm)} Def / {IV(tm)} SpA / {IV(tm)} SpD / {IV(tm)} Spe\n' for s,l in tm) for tid,nm,cls,sx,mu,tm in TR),c='/*')
print('items',len(FL),'trainers',len(TR),'kaarten',len(MAPS)); print('spelershuis-warp',st)
# ---- met de hand gemaakte aanpassingen uit de kaartenwerkbank blijven staan
sys.path.insert(0,R+'tools/concept/kaarten/werkbank'); import handwerk
for r in handwerk.alles(): print('LET OP (handwerk)',r)
# ---- namen gewoon met een hoofdletter, alleen Bleb Florp in caps (Jordi, 25 dec)
import subprocess; subprocess.run([sys.executable,R+'tools/grounded/namen_hoofdletters.py'],check=True)
# ---- wilde Pokémon: verdeeld over de plekken (soorten.txt en plekken.txt)
subprocess.run([sys.executable,R+'tools/grounded/vindplaatsen/vindplaatsen.py'],check=True)
