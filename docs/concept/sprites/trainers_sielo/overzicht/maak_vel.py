"""Vel met alle trainerfoto's die in de ROM zitten (genummerd). Repo-root: python3 docs/concept/sprites/trainers_sielo/overzicht/maak_vel.py
Bron: gTrainerPicInfo in src/data/graphics/trainers.h; 'x in Sielo' telt TRAINER_SIELO_* in src/data/trainers.party.
De nummers zijn waar Jordi naar verwijst: groepen of volgorde hieronder dus niet meer omgooien."""
import re, collections
from PIL import Image, ImageDraw, ImageFont
UIT="docs/concept/sprites/trainers_sielo/overzicht/alle_trainers.png"
h=open('src/data/graphics/trainers.h').read()
arr=dict(re.findall(r'(\w+)\[\] = INC\w+\("([^"]+)"',h))
PIC={k:(arr[f],arr[p]) for k,f,p in re.findall(r'\[TRAINER_PIC_(\w+)\] =[^{]*\{\s*\.frontPic = TRAINER_FRONT_PIC\((\w+), (\w+)',h)}
PIC.pop('NONE'); PIC.pop('JOEY')   # Joey deelt de front met Youngster
tel=collections.Counter()
for b in re.split(r'(?m)^=== ',open('src/data/trainers.party').read())[1:]:
    if b.startswith('TRAINER_SIELO_'): tel[re.search(r'(?m)^Pic: (.*)',b)[1].strip().upper().replace(' ','_')]+=1
G=[("Gewone trainers",
"""YOUNGSTER LASS BUG_CATCHER CAMPER PICNICKER SCHOOL_KID_M SCHOOL_KID_F NINJA_BOY TUBER_M TUBER_F TWINS RICH_BOY LADY
HIKER FISHERMAN SAILOR BIRD_KEEPER BLACK_BELT BATTLE_GIRL COOLTRAINER_M COOLTRAINER_F POKEMON_RANGER_M POKEMON_RANGER_F
POKEMON_BREEDER_M POKEMON_BREEDER_F PSYCHIC_M PSYCHIC_F HEX_MANIAC RUIN_MANIAC BUG_MANIAC POKEMANIAC COLLECTOR SCIENTIST KINDLER
DRAGON_TAMER GUITARIST BEAUTY AROMA_LADY PARASOL_LADY GENTLEMAN POKEFAN_M POKEFAN_F EXPERT_M EXPERT_F SWIMMER_M SWIMMER_F
CYCLING_TRIATHLETE_M CYCLING_TRIATHLETE_F RUNNING_TRIATHLETE_M RUNNING_TRIATHLETE_F SWIMMING_TRIATHLETE_M SWIMMING_TRIATHLETE_F
INTERVIEWER SR_AND_JR YOUNG_COUPLE OLD_COUPLE SIS_AND_BRO"""),
("Kanto: klassen die Hoenn niet heeft",
"""SUPER_NERD_FRLG BIKER_FRLG CUE_BALL_FRLG BURGLAR_FRLG ENGINEER_FRLG GAMER_FRLG ROCKER_FRLG JUGGLER_FRLG TAMER_FRLG CHANNELER_FRLG
CRUSH_GIRL_FRLG CRUSH_KIN_FRLG COOL_COUPLE_FRLG PAINTER_FRLG"""),
("Kanto: tweede versie van een klasse hierboven",
"""YOUNGSTER_FRLG LASS_FRLG BUG_CATCHER_FRLG CAMPER_FRLG PICNICKER_FRLG TUBER_F_FRLG TWINS_FRLG LADY_FRLG HIKER_FRLG FISHERMAN_FRLG
SAILOR_FRLG BIRD_KEEPER_FRLG BLACK_BELT_FRLG COOLTRAINER_M_FRLG COOLTRAINER_F_FRLG POKEMON_RANGER_M_FRLG POKEMON_RANGER_F_FRLG
POKEMON_BREEDER_FRLG PSYCHIC_M_FRLG PSYCHIC_F_FRLG RUIN_MANIAC_FRLG POKEMANIAC_FRLG SCIENTIST_FRLG BEAUTY_FRLG AROMA_LADY_FRLG
GENTLEMAN_FRLG SWIMMER_M_FRLG SWIMMER_F_FRLG YOUNG_COUPLE_FRLG SIS_AND_BRO_FRLG"""),
("Teams",
"""AQUA_GRUNT_M AQUA_GRUNT_F AQUA_ADMIN_M AQUA_ADMIN_F AQUA_LEADER_ARCHIE MAGMA_GRUNT_M MAGMA_GRUNT_F MAGMA_ADMIN MAGMA_LEADER_MAXIE
ROCKET_GRUNT_M ROCKET_GRUNT_F PETREL GIOVANNI ROCKET_GRUNT_M_FRLG ROCKET_GRUNT_F_FRLG LEADER_GIOVANNI_FRLG
NEO_PLASMA_GRUNT_M NEO_PLASMA_GRUNT_F SHADOW_TRIAD ZINZOLIN ROOD GHETSIS COLRESS"""),
("Gym leaders, Elite Four en champions",
"""LEADER_ROXANNE LEADER_BRAWLY LEADER_WATTSON LEADER_FLANNERY LEADER_NORMAN LEADER_WINONA LEADER_TATE_AND_LIZA LEADER_JUAN
ELITE_FOUR_SIDNEY ELITE_FOUR_PHOEBE ELITE_FOUR_GLACIA ELITE_FOUR_DRAKE CHAMPION_WALLACE STEVEN
LEADER_BROCK_FRLG LEADER_MISTY_FRLG LEADER_LT_SURGE_FRLG LEADER_ERIKA_FRLG LEADER_KOGA_FRLG LEADER_SABRINA_FRLG LEADER_BLAINE_FRLG
ELITE_FOUR_LORELEI_FRLG ELITE_FOUR_BRUNO_FRLG ELITE_FOUR_AGATHA_FRLG ELITE_FOUR_LANCE_FRLG CHAMPION_RIVAL_FRLG"""),
("Battle Frontier",
"""SALON_MAIDEN_ANABEL DOME_ACE_TUCKER PALACE_MAVEN_SPENSER ARENA_TYCOON_GRETA FACTORY_HEAD_NOLAND PIKE_QUEEN_LUCY PYRAMID_KING_BRANDON"""),
("Gasten uit Ungrounded",
"""KECLEON BROCK MISTY ERIKA LORELEI AGATHA BLUE CYNTHIA ZINNIA MUSTARD MIMIKYU GUEST_DITTO GUEST_BURGLAR"""),
("Hoofdpersonen, rivalen en professoren",
"""BRENDAN MAY RS_BRENDAN RS_MAY RED LEAF WALLY RIVAL_EARLY_FRLG RIVAL_LATE_FRLG BIRCH OAK PROFESSOR_OAK_FRLG"""),
]
G=[(t,k.split()) for t,k in G]
alles=[k for _,l in G for k in l]
assert len(alles)==len(set(alles)) and set(alles)==set(PIC),(set(PIC)^set(alles),[k for k in alles if alles.count(k)>1])
NAAM={'KECLEON':'Keccles','GUEST_DITTO':'Ditto','GUEST_BURGLAR':'Burglar (Simon)','INTERVIEWER':'Interviewer (Gabby & Ty)','RS_BRENDAN':'Brendan (Ruby/Sapphire)','RS_MAY':'May (Ruby/Sapphire)',
'RIVAL_EARLY_FRLG':'Rival (begin)','RIVAL_LATE_FRLG':'Rival (later)','CHAMPION_RIVAL_FRLG':'Rival (champion)','LEADER_TATE_AND_LIZA':'Tate & Liza','LEADER_LT_SURGE_FRLG':'Lt. Surge',
'LEADER_GIOVANNI_FRLG':'Giovanni (Kanto)','ROCKET_GRUNT_M_FRLG':'Rocket Grunt ♂ (Kanto)','ROCKET_GRUNT_F_FRLG':'Rocket Grunt ♀ (Kanto)','PROFESSOR_OAK_FRLG':'Oak (Kanto)','AQUA_LEADER_ARCHIE':'Archie','MAGMA_LEADER_MAXIE':'Maxie'}
def naam(k):
    if k in NAAM: return NAAM[k]
    n=re.sub(r'_FRLG$','',k); n=re.sub(r'^(LEADER|ELITE_FOUR|CHAMPION|SALON_MAIDEN|DOME_ACE|PALACE_MAVEN|ARENA_TYCOON|FACTORY_HEAD|PIKE_QUEEN|PYRAMID_KING)_','',n)
    n=re.sub(r'_M$',' ♂',re.sub(r'_F$',' ♀',n)).replace('_',' ').title().replace(' And ',' & ')
    return re.sub('Poke(mon|fan|maniac)',lambda m:'Poké'+m[1],n)
STAND={'HIKER':'Sielo-versie af','FISHERMAN':'Sielo-versie bezig'}
def foto(png,pal):
    i=Image.open(png).crop((0,0,64,64)); assert i.mode=='P',png
    if pal.endswith('.pal'): kl=[tuple(map(int,r.split()[:3])) for r in open(pal).read().split('\n')[3:] if r.strip()]
    else: p=i.getpalette(); kl=[tuple(p[j:j+3]) for j in range(0,len(p),3)]
    uit=Image.new('RGBA',(64,64)); uit.putdata([(0,0,0,0) if v%16==0 else kl[v%16]+(255,) for v in i.getdata()]); return uit
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; f=lambda z,b=1:ImageFont.truetype(F if b else F.replace('-Bold',''),z)
S=3; C=8; pad=28; cw=64*S+24; ch=64*S+78; kop=62; top=130
W=pad*2+C*cw; H=top+sum(kop+-(-len(l)//C)*ch for _,l in G)+pad
img=Image.new('RGB',(W,H),(246,242,233)); d=ImageDraw.Draw(img)
d.text((pad,24),f"Alle trainers in de game ({len(alles)})",font=f(38),fill=(50,40,35))
d.text((pad,78),"Groen = staat nu in de wereld van Sielo, met hoe vaak. De rest zit in de ROM maar staat (nog) niet op een kaart van Sielo.",font=f(20,0),fill=(90,80,70))
y0=top; nr=0
for t,l in G:
    d.text((pad,y0+10),f"{t} ({nr+1}–{nr+len(l)})",font=f(28),fill=(90,60,40)); d.line((pad,y0+50,W-pad,y0+50),fill=(200,185,165),width=2); y0+=kop
    for k,key in enumerate(l):
        nr+=1; x=pad+k%C*cw; y=y0+k//C*ch; n=tel[key]
        d.rounded_rectangle((x+4,y,x+cw-4,y+ch-10),14,fill=(222,240,214) if n else (255,253,248),outline=(120,170,100) if n else (220,212,198),width=2)
        a=foto(*PIC[key]).resize((64*S,64*S),Image.NEAREST); img.paste(a,(x+12,y+6),a)
        d.text((x+13,y+7),str(nr),font=f(22),fill=(190,60,40),stroke_width=3,stroke_fill=(255,253,248))
        s=naam(key); z=19
        while d.textlength(s,font=f(z))>cw-20: z-=1
        d.text((x+cw/2,y+64*S+20),s,font=f(z),fill=(40,35,30),anchor='mm')
        r=' · '.join(q for q in (f"{n}×" if n else '',STAND.get(key,'')) if q)
        d.text((x+cw/2,y+64*S+45),r,font=f(16,0),fill=(60,110,50),anchor='mm')
    y0+=-(-len(l)//C)*ch
img.save(UIT,optimize=True); print(W,H,nr,sum(1 for k in alles if tel[k]))
z=collections.defaultdict(list)
for i,k in enumerate(alles,1): z[foto(*PIC[k]).tobytes()].append(i)
print('exact dubbel:',[v for v in z.values() if len(v)>1])
