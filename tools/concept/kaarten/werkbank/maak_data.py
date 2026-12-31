"""Maakt de data van de kaartenwerkbank uit de kaarten zoals ze NU in de repo staan (data/maps, data/layouts, tilesets).
python3 tools/concept/kaarten/werkbank/maak_data.py <uitmap>     -> index.html, wereld.png, wereld.json, sprites.png, d/NN.json"""
import sys,os,re,json,glob,base64,io,zlib,ast,shutil,numpy as np
from PIL import Image,ImageDraw
HIER=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(HIER+'/../../../..')+'/'; os.chdir(R)
sys.path[:0]=[R+'tools/grounded/maptools']
from sielo_regio import R as REG
from sielo_inhoud import KAART
rd=lambda p:open(p,encoding='utf8').read(); b64=lambda b:base64.b64encode(b).decode()
_e=re.sub(r'//.*','',rd('include/constants/metatile_behaviors.h')); MB=re.findall(r'\bMB_\w+',_e[_e.index('enum'):])
LAY={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
SPEEL='StartTown'
def basis(l): return '%08x'%zlib.crc32(open(LAY[l]['blockdata_filepath'],'rb').read())
# ---- tilesets
def snake(s): return re.sub(r'(?<!^)(?=[A-Z])','_',s.replace('gTileset_','')).lower()
def jasc(d): return np.array([[list(map(int,l.split())) for l in rd(f'{d}/palettes/{i:02}.pal').split('\n')[3:19]] for i in range(13)],np.uint8)
def tegels(p,n=512):
    a=np.array(Image.open(p))&15; h,w=a.shape; t=a.reshape(h//8,8,w//8,8).transpose(0,2,1,3).reshape(-1,8,8)[:n]; return np.concatenate([t,np.zeros((n-len(t),8,8),np.uint8)])
def tileset(p,s):
    """-> tegels (1024,8,8), paletten (13,16,3), metatiles (1024,8), attributen (1024)"""
    m=re.match(r'gTileset_Sielo_(\w+)0$',p)
    if m:
        d='data/tilesets/sielo/'+m[1]; q=np.fromfile(d+'/palettes.bin','<u2').reshape(16,16)[:13]; P=np.stack([(q>>v&31)<<3 for v in (0,5,10)],-1).astype(np.uint8); rds=lambda n,z:np.concatenate([(lambda x:np.concatenate([x,np.zeros((512-len(x),)+x.shape[1:],x.dtype)]))(np.fromfile(f'{d}/{n}{i}.bin','<u2').reshape(-1,*z)) for i in (0,1)])
        return np.concatenate([tegels(f'{d}/tiles{i}.png') for i in (0,1)]),P,rds('metatiles',(8,)),rds('metatile_attributes',())
    a,b='data/tilesets/primary/'+snake(p),'data/tilesets/secondary/'+snake(s); P=jasc(a); P[6:]=jasc(b)[6:]; vul=lambda x,n:np.concatenate([x,np.zeros((n-len(x),)+x.shape[1:],x.dtype)]); M=[np.fromfile(d+'/metatiles.bin','<u2').reshape(-1,8) for d in (a,b)]; A=[np.fromfile(d+'/metatile_attributes.bin','<u2') for d in (a,b)]
    return np.concatenate([tegels(d+'/tiles.png') for d in (a,b)]),P,np.concatenate([vul(x,512) for x in M]),np.concatenate([vul(x,512) for x in A])
def atlas(ts):
    """kleurnummers (palet*16+index, 0 = doorzichtig) van de onderste en bovenste laag, per metatile 16x16"""
    T,P,M,A=ts; o=np.zeros((2,1024,16,16),np.uint8)
    for i in range(8):
        e=M[:,i].astype(int); q=T[e&1023]; q=np.where((e>>10&1)[:,None,None]>0,q[:,:,::-1],q); q=np.where((e>>11&1)[:,None,None]>0,q[:,::-1],q); y,x=i%4//2*8,i%2*8; o[i//4,:,y:y+8,x:x+8]=np.where(q>0,q+((e>>12)*16)[:,None,None],0)
    return o
def vingers(ts):
    """vingerafdruk per metatile: uiterlijk van beide lagen + gedrag; blijft gelijk als de nummering verandert"""
    import hashlib
    o=atlas(ts); pal=np.concatenate([ts[1].reshape(-1,3),np.zeros((48,3),np.uint8)]).astype(np.uint8); return [hashlib.sha1((pal[o[:,i]]*(o[:,i]>0)[...,None]).tobytes()+(o[:,i]>0).tobytes()+ts[3][i].tobytes()).hexdigest()[:16] for i in range(1024)]
def png(ix,pal,n):
    """(n,16,16) kleurnummers -> palet-PNG van 32 metatiles breed"""
    im=Image.fromarray(ix[:n].reshape(n//32,32,16,16).transpose(0,2,1,3).reshape(n//2,512)); im.putpalette(np.concatenate([pal.reshape(-1,3),np.zeros((48,3),np.uint8)]).tobytes()); b=io.BytesIO(); im.save(b,'PNG',optimize=True,transparency=0); return b.getvalue()
# ---- poppetjes en Pokémon op de kaart
INFO=rd('src/data/object_events/object_event_graphics_info.h'); PTR=rd('src/data/object_events/object_event_graphics_info_pointers.h'); PICT=rd('src/data/object_events/object_event_pic_tables.h'); GFX=rd('src/data/object_events/object_event_graphics.h'); PKM=rd('src/data/graphics/pokemon.h')
SOORT=''.join(rd(f) for f in sorted(glob.glob('src/data/pokemon/species_info/*.h')))
def sprite(g,frame=0):
    m=re.match(r'OBJ_EVENT_GFX_SPECIES\((\w+)\)',g)
    if m:
        b=SOORT[re.search(rf'\[SPECIES_{m[1]}(_\w+)?\]',SOORT).start():]; pic=re.search(r'sPicTable_(\w+)',b)[1]; p=re.search(r'gObjectEventPic_'+pic+r'\[\] = \w+\("([^"]+)"',PKM)[1]; w=h=Image.open(p).height
    elif g=='OBJ_EVENT_GFX_BRENDAN_NORMAL': p='graphics/protagonist/mads/walk.png'; w,h=16,32      # de speler: Mads, de eerste van de negen protagonisten
    else:
        i=re.search(r'\['+g+r'\]\s*=\s*&gObjectEventGraphicsInfo_(\w+)',PTR)[1]; b=re.search(r'gObjectEventGraphicsInfo_'+i+r' = \{(.*?)\n\};',INFO,re.S)[1]; w,h=(int(re.search(rf'\.{k} = (\d+)',b)[1]) for k in ('width','height')); t=re.search(r'\.images = (\w+)',b)[1]; pic=re.search(re.escape(t)+r'\[\] = \{.*?(gObjectEventPic_\w+)',PICT,re.S)[1]; p=re.search(pic+r'\[\] = \w+\("([^"]+)"',GFX)[1]
    im=Image.open(p.replace('.4bpp','.png')); a=np.array(im); v=np.array(im.convert('RGBA')); v[...,3]=(a>0)*255 if a.ndim==2 else 255; return Image.fromarray(v).crop((w*frame,0,w*frame+w,h))
# ---- teksten, trainers, wilde Pokémon
TRN={}
for b in re.split(r'\n(?==== )',rd('src/data/trainers.party')):
    m=re.match(r'=== (TRAINER_SIELO_\w+) ===',b)
    if m: TRN[m[1]]=dict(naam=re.search(r'Name: (.*)',b)[1].title(),klasse=re.search(r'Class: (.*)',b)[1],team=[f'{s.title()} {l}' for s,l in re.findall(r'\n\n([^\n:]+)\nLevel: (\d+)',b)])
def mooi(s): return s.replace('SPECIES_','').replace('ITEM_','').replace('_',' ').title()
WILD={}
for e in json.load(open('src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']:
    w={}
    for k,n in (('land_mons','Gras'),('water_mons','Water'),('fishing_mons','Vissen')):
        if k in e:
            z={}
            for q in e[k]['mons']: a=z.setdefault(q['species'],[99,0]); a[0]=min(a[0],q['min_level']); a[1]=max(a[1],q['max_level'])
            w[n]=[f'{mooi(s)} {a}–{b}' if a!=b else f'{mooi(s)} {a}' for s,(a,b) in z.items()]
    WILD.setdefault(e['map'],w)
class Scr:
    def __init__(s,naam): s.t=rd(f'data/maps/{naam}/scripts.inc'); s.b=dict(re.findall(r'^(\w+)::?\n(.*?)(?=^\w+::?$|\Z)',s.t,re.S|re.M))
    def tekst(s,l): return ''.join(re.findall(r'\.string "(.*?)"\n',s.b.get(l,'')+'\n')).replace('$','').replace('\\p','\n\n').replace('\\n','\n').replace('\\l','\n')
    def lees(s,l):
        """alle teksten en de trainer die bij een script horen"""
        z=[l]; T=[]; tr=None
        for q in z:
            b=s.b.get(q,''); m=re.search(r'TRAINER_SIELO_\w+',b); tr=tr or (m and m[0])
            for x in re.findall(r'\b\w+_\w+\b',b):
                if x in s.b and x not in z and x not in T: (T if '.string' in s.b[x] else z).append(x)
        return [s.tekst(x) for x in T],tr
# ---- kaarten
GR=json.load(open('data/maps/map_groups.json')); ALLE=[m for g in ('gMapGroup_FullyUngrounded','gMapGroup_SieloWereld','gMapGroup_SieloHuizen','gMapGroup_SieloDorpen') for m in GR[g] if not m.startswith('Stock_') and m!='TestMap']; J={m:json.load(open(f'data/maps/{m}/map.json')) for m in ALLE}; NAAM={j['id']:m for m,j in J.items()}
KEY={v[0]:k for k,v in KAART.items()}
for k in REG: KEY[''.join(t.capitalize() for t in k.split('_'))]=k
def scherm(m):
    k=KEY.get(m)
    if k: 
        s=REG[k]['scherm'] if k in REG and k not in ('discogrot','kratergrot','onderwater') else 'startstad' if k=='startstad' else k.replace('_',' '); s=s[0].upper()+s[1:].lower(); q=re.search(r'\d$',k); return s+(' '+q[0] if q else '')
    a,b=m.split('_',1); b=b.replace('PokemonCenter','Pokémon Center').replace('House','Huis ').replace('PlayersHuis ','Jouw huis').replace('_',' ').replace('CableStation','Kabelstation').replace('Mart','Winkel').replace('Hall','Stadhuis'); return scherm(a)+': '+b.strip()
def main(U):
    shutil.rmtree(U,ignore_errors=True); os.makedirs(U+'/d'); SP={}; TS={}; K={}; W=[]
    for m in ALLE:
        j=J[m]; l=LAY[j['layout']]; ts=(l['primary_tileset'],l['secondary_tileset']); TS.setdefault(ts,[]).append(m); S=Scr(m); ob=[]
        for o in j.get('object_events') or []:
            SP.setdefault(o['graphics_id'],0); t,tr=S.lees(o['script']); it=str(o['trainer_sight_or_berry_tree_id']); q=dict(s='item' if it.startswith('ITEM_') else 'npc',x=o['x'],y=o['y'],g=o['graphics_id'],scr=o['script'],vl=str(o['flag']))
            if it.startswith('ITEM_'): q['n']=mooi(it)
            elif tr: q['n']=TRN[tr]['klasse']+' '+TRN[tr]['naam']; q['team']=TRN[tr]['team']; q['s']='trainer'
            else: q['n']=mooi(re.sub(r'OBJ_EVENT_GFX_(SPECIES\()?','',o['graphics_id']).strip(')'))
            if t: q['t']=t
            ob.append(q)
        for o in j.get('bg_events') or []: ob.append(dict(s='bord',x=o['x'],y=o['y'],scr=o.get('script',''),vl='',n='Bord of deur met tekst',t=S.lees(o.get('script',''))[0]))
        wa=[[q['x'],q['y'],NAAM.get(q['dest_map'],''),int(q['dest_warp_id']) if q['dest_warp_id'].isdigit() else 0] for q in j.get('warp_events') or []]
        K[m]=dict(n=scherm(m),W=l['width'],H=l['height'],c=b64(open(l['blockdata_filepath'],'rb').read()),basis=basis(j['layout']),r=np.fromfile(l['border_filepath'],'<u2').tolist()[:4],ob=ob,wa=wa,muz=j['music'],wild=WILD.get(j['id'],{}),bin=m not in KEY)
    # sprites op één vel
    SP['OBJ_EVENT_GFX_BRENDAN_NORMAL']=0; vel=[]; x=y=0; pos={}
    lijst=[(g,sprite(g)) for g in SP]+[(f'speler{f}',sprite('OBJ_EVENT_GFX_BRENDAN_NORMAL',f)) for f in range(9)]
    for g,im in lijst:
        if x+im.width>512: x=0; y+=64
        pos[g]=[x,y,im.width,im.height]; vel.append((im,x,y)); x+=im.width
    v=Image.new('RGBA',(512,y+64))
    for im,x,y in vel: v.paste(im,(x,y))
    v.save(U+'/sprites.png',optimize=True)
    # wereldbeeld: zelfde plekken als overzicht.py
    src=rd('tools/concept/kaarten/overzicht.py'); POS=eval(re.search(r'^POS=(dict\(.*?\))\n(?=K=)',src,re.S|re.M)[1]); POS.update(smeltkroes_zuid=(1510,395),donderwolken=(1060,325),wolkholte=(1095,345),kruinwoud=(1235,490),kruinen=(1310,490),havenstad2=(400,650),inkapad2=(1115,215),inkapad3=(1120,190),league=(1190,170),jungleafdaling2=(935,640),jungleafdaling3=(935,670),jungleafdaling4=(935,700),zwammenrijk=(1010,740),zeeroute=(600,840),onderwater=(600,900),ruimte=(1060,290),kloofdorp=(365,640),watervalstad=(590,760),oerwouddorp=(870,700),koffiedorp=(1375,140),rivierdorp=(1320,585),vissersdorp=(1320,690)); P=3; F=2.75; beeld={}
    BUIT=[m for m in ALLE if m in KEY]; zonder=[m for m in BUIT if KEY[m] not in POS]; assert not zonder,zonder
    tset=[]
    for ts,ms in TS.items():
        t=tileset(*ts); a=atlas(t); used=max(int((np.frombuffer(base64.b64decode(K[m]['c']),'<u2')&1023).max()) for m in ms)+1; n=max(used,int((t[2]>0).any(1).nonzero()[0].max())+1); n=min(1024,(n+31)//32*32); pl=t[1].copy(); laag=t[3]>>12; plat=np.where(a[1]>0,a[1],a[0]); bv=np.where((laag==1)[:,None,None],0,a[1])
        q=np.where(plat[:n]==0,255,plat[:n]).astype(np.uint8); tset.append(dict(ts=ts,ms=ms,d=dict(n=n,plat=b64(png(np.where(q==255,0,q),pl,n)),boven=b64(png(bv,pl,n)),leeg='rgb(%d,%d,%d)'%tuple(pl[0,0]),g=b64((t[3][:n]&255).astype(np.uint8).tobytes()))))
        kl=np.concatenate([pl.reshape(-1,3),np.zeros((48,3),np.uint8)]); kl[0]=pl[0,0]
        for m in ms:
            if m in KEY: c=np.frombuffer(base64.b64decode(K[m]['c']),'<u2').reshape(K[m]['H'],K[m]['W'])&1023; im=kl[plat[c]].transpose(0,2,1,3,4).reshape(K[m]['H']*16,K[m]['W']*16,3); beeld[m]=Image.fromarray(im).resize((K[m]['W']*P,K[m]['H']*P),Image.BOX)
    C={m:[POS[KEY[m]][0]*F,POS[KEY[m]][1]*F] for m in BUIT}
    for _ in range(6000):
        b=0
        for a in C:
            for c in C:
                if a<c:
                    dx,dy=C[c][0]-C[a][0],C[c][1]-C[a][1]; ox=(beeld[a].width+beeld[c].width)/2+30-abs(dx); oy=(beeld[a].height+beeld[c].height)/2+50-abs(dy)
                    if ox>0 and oy>0: b=1; i=0 if ox<oy else 1; s=(1 if (dx,dy)[i]>=0 else -1)*min(ox,oy)/4+.2; C[a][i]-=s; C[c][i]+=s
        if not b: break
    x0=min(C[k][0]-beeld[k].width/2 for k in C)-40; y0=min(C[k][1]-beeld[k].height/2 for k in C)-60; X=int(max(C[k][0]+beeld[k].width/2 for k in C)-x0+40); Y=int(max(C[k][1]+beeld[k].height/2 for k in C)-y0+40); v=Image.new('RGBA',(X,Y))
    for m in BUIT: p=(round(C[m][0]-x0-beeld[m].width/2),round(C[m][1]-y0-beeld[m].height/2)); K[m]['p']=p; v.paste(beeld[m],p)
    v.quantize(255,method=Image.Quantize.FASTOCTREE,dither=0).save(U+'/wereld.png',optimize=True)
    lijn={}
    for m in BUIT:
        for i,(x,y,d,w) in enumerate(K[m]['wa']):
            if d in BUIT and w<len(K[d]['wa']):
                q=K[d]['wa'][w]; k=tuple(sorted((m,d)))+((x+y)//12 if m<d else (q[0]+q[1])//12,); lijn.setdefault(k,[m,x,y,d,q[0],q[1]])
    # bundels: een paar tilesets per bestand, zodat er weinig bestanden zijn en telefoons niet alles laden
    B=[]; cur=None
    for t in sorted(tset,key=lambda t:(all(K[m]['bin'] for m in t['ms']),KEY.get(t['ms'][0],''))):
        s=len(t['d']['plat'])+len(t['d']['boven'])+sum(len(json.dumps(K[m])) for m in t['ms'])
        if cur is None or cur[0]+s>900000: cur=[0,{'ts':[],'k':{}}]; B.append(cur)
        cur[0]+=s; i=len(cur[1]['ts']); cur[1]['ts'].append(t['d'])
        for m in t['ms']: K[m]['ts']=i; K[m]['b']=len(B)-1; cur[1]['k'][m]=K[m]
    for i,(s,d) in enumerate(B):
        json.dump(d,open(f'{U}/d/{i:02}.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump(dict(maat=[X,Y],schaal=P,kaarten={m:{q:K[m][q] for q in ('n','W','H','b','bin','basis','p') if q in K[m]}|dict(tel=[sum(o['s']==s for o in K[m]['ob']) for s in ('npc','trainer','item')]) for m in ALLE},lijnen=list(lijn.values()),sprites=pos,mb=MB),open(U+'/wereld.json','w'),ensure_ascii=False,separators=(',',':'))
    shutil.copy(HIER+'/index.html',U+'/index.html') if os.path.exists(HIER+'/index.html') else None
    print(len(ALLE),'kaarten,',len(BUIT),'buiten;',len(B),'bundels',[s//1000 for s,_ in B],'kB; wereld',X,Y,os.path.getsize(U+'/wereld.png')//1000,'kB')
if __name__=='__main__': main(os.path.abspath(sys.argv[1]))
