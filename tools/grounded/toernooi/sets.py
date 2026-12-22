import os
import json,re,random
W=os.environ['TOERNOOI']+'/'  # werkmap
D=json.load(open(W+'data.json'))['mons']; MV=json.load(open(W+'moves.json'))
D.pop('SMEARGLE',None)  # kent alleen Sketch
ORDER=list(D)
MV['NONE']=dict(power=0,type='NORMAL',cat='STAT',acc=0,pri='0',eff='',strikes='',crit='',flags=[],me=[],name='-',desc='')
txt=open(W+'tour/src/data/types_info.h').read()
T=['NONE','NORMAL','FIGHTING','FLYING','POISON','GROUND','ROCK','BUG','GHOST','STEEL','MYSTERY','FIRE','WATER','GRASS','ELECTRIC','PSYCHIC','ICE','DRAGON','DARK','FAIRY','COSMIC','STELLAR']
rs=dict(re.findall(r'#define (\w+_RS)\s+(?:\(.*\?\s*)?X\(([\d.]+)\)',txt))
CH={}
for m in re.finditer(r'\[TYPE_(\w+)\]\s*= \{([^}]*)\}',txt[:txt.index('};')]):
    CH[m[1]]=[1.0 if '__' in c else float(re.search(r'[\d.]+',c)[0]) if 'X(' in c else 1.0 for c in m[2].split(',')]
def eff(t,types):
    r=1
    for d in types: r*=CH[t][T.index(d)]
    return r
BAD=set('''SELF_DESTRUCT EXPLOSION FINAL_GAMBIT MISTY_EXPLOSION IMPLOSION DREAM_EATER LAST_RESORT FLING NATURAL_GIFT BELCH HORN_DRILL GUILLOTINE
FISSURE SHEER_COLD PRESENT SNORE HIDDEN_POWER BIDE BEAT_UP SPIT_UP TRUMP_CARD SKY_DROP RETALIATE DRAGON_RAGE FOCUS_PUNCH STEEL_ROLLER ECHOED_VOICE FUTURE_SIGHT DOOM_DESIRE ROUND BRINE_X VITAL_THROW FAKE_OUT SECRET_POWER'''.split())
MULTI=set('COMET_PUNCH FURY_ATTACK PIN_MISSILE BARRAGE FURY_SWIPES BULLET_SEED ICICLE_SPEAR ROCK_BLAST SCALE_SHOT COUNTERFEIT_BALL'.split())
FIX=dict(RETURN=102,GYRO_BALL=75,HEAVY_SLAM=80,HEAT_CRASH=80,GRASS_KNOT=70,LOW_KICK=70,ELECTRO_BALL=70,SKI_JUMP=80,FULL_STEAM=80,FLAIL=50,REVERSAL=50,HEX=80,WEATHER_BALL=50,STORED_POWER=50,ACROBATICS=60,KNOCK_OFF=85,TRIPLE_KICK=100,COMBINATION=110,CONCERTO=95,JAB=45,SUPER_FANG=60,NATURES_MADNESS=60,SALT_CURE=95,FURY_CUTTER=60,ROLLOUT=60,ICE_BALL=60,FACADE=70,REVENGE=80,AVALANCHE=80,PURSUIT=40,JUMP_SCARE=100,EVENT_HORIZON=110,SHOWSTOPPER=95,ERUPTION=110,WATER_SPOUT=110,STONE_AXE=70,RAPID_SPIN=50,ENDEAVOR=45,SUNFALL=115,FLYING_PRESS=105,COMEUPPANCE=50,COUNTER=70,MIRROR_COAT=70,METAL_BURST=60,WAKE_UP_SLAP=70,VENOSHOCK=70,GRASSY_GLIDE=60,BODY_PRESS=80,TIME_STOP=40,FIRST_IMPRESSION=60,SMACK_DOWN=50)
ATE=dict(AERILATE='FLYING',REFRIGERATE='ICE',GALVANIZE='ELECTRIC')
def attacks(k,ab):
    d=D[k];hp,a,df,sa,sd,sp=d['stats'];out=[]
    for m in d['moves']:
        x=MV.get(m)
        if not x or x['cat']=='STAT' or m in BAD and len(d['moves'])>12: continue
        p=FIX.get(m) or x['power'] or 0
        if m=='HIDDEN_POWER': p=60
        if m in('SEISMIC_TOSS','NIGHT_SHADE'): v=.55
        else:
            if p<=1: continue
            if m in MULTI: p=x['power']*(5 if ab=='SKILL_LINK' else 3.1)
            elif x['strikes'] and m not in FIX: p*=int(x['strikes'])
            ty=x['type']; f=x['flags']; st=a if x['cat']=='PHYS' else sa
            if ab=='MAESTRO' and 'soundMove' in f: st=a
            if ab=='HUSTLE' and x['cat']=='PHYS': p*=1.3
            if ab=='PIXILATE' and ty=='NORMAL': ty='FAIRY';p*=1.2
            if ab in ATE and ty=='NORMAL': ty=ATE[ab];p*=1.2
            if ab=='LIQUID_VOICE' and 'soundMove' in f: ty='WATER';p*=1.2
            if ab in('HUGE_POWER','PURE_POWER') and x['cat']=='PHYS': p*=2
            if ab=='STRONG_JAW' and 'bitingMove' in f: p*=1.5
            if ab=='MEGA_LAUNCHER' and 'pulseMove' in f: p*=1.5
            if ab=='PUNK_ROCK' and 'soundMove' in f: p*=1.3
            if (ab,ty) in(('STEELWORKER','STEEL'),('STEELY_SPIRIT','STEEL'),('ROCKY_PAYLOAD','ROCK'),('DARK_AURA','DARK'),('WATER_BUBBLE','WATER')): p*=2 if ab=='WATER_BUBBLE' else 1.4
            if ab=='SHARPNESS' and 'slicingMove' in f: p*=1.5
            if ab=='IRON_FIST' and 'punchingMove' in f: p*=1.2
            if ab=='TOUGH_CLAWS' and 'makesContact' in f: p*=1.3
            if ab=='ARTILLERY' and 'ballisticMove' in f: p*=1.3
            if ab=='TECHNICIAN' and x['power']<=60: p*=1.5
            if ab=='RECKLESS' and x['eff'] in('RECOIL','RECOIL_IF_MISS'): p*=1.2
            if ab=='SHEER_FORCE' and x['me'] : p*=1.3
            if ab in('DROUGHT','MEGA_SOL','HELIOTROPISM'):
                if ty=='FIRE': p*=1.4
                if m=='ZENITH': p*=1.5
            if ab=='DRIZZLE' and ty=='WATER': p*=1.4
            if ab=='ELECTRIC_SURGE' and ty=='ELECTRIC': p*=1.3
            acc=x['acc'] or 100
            if ab=='DRIZZLE' and m in('THUNDER','HURRICANE'): acc=100
            if ab=='COMPOUND_EYES': acc=min(100,acc*1.3)
            p*=acc/100
            if m=='BODY_PRESS': st=df
            if m=='FOUL_PLAY': st=85
            if 'RECHARGE' in x['me']: p*=.5
            if x['eff'] in('TWO_TURNS_ATTACK','SEMI_INVULNERABLE') : p*=.5
            if x['eff']=='SOLAR_BEAM' and ab not in('DROUGHT','MEGA_SOL'): p*=.5
            if x['eff']=='FUTURE_SIGHT': p*=.6
            if ty in d['types']: p*=2 if ab=='ADAPTABILITY' else 1.5
            v=p*(st+20)/12000
        out.append((v,m,x['type'],x['cat'],x['pri'] or '0'))
    return sorted(out,reverse=True)
SETP='SWORDS_DANCE DRAGON_DANCE BULK_UP COIL CURSE SHIFT_GEAR BELLY_DRUM VICTORY_DANCE HONE_CLAWS HOWL PACK_HOWL'.split()
SETS='NASTY_PLOT CALM_MIND QUIVER_DANCE TAKE_HEART GEOMANCY GROWTH'.split()
SETU='AGILITY ROCK_POLISH AUTOTOMIZE MACHINE_LEARNING COSMIC_POWER ACID_ARMOR IRON_DEFENSE AMNESIA BEAVER_DAM COTTON_GUARD WORK_UP BARRIER'.split()
REC='RECOVER ROOST SLACK_OFF MILK_DRINK SYNTHESIS MOONLIGHT MORNING_SUN SHORE_UP STRENGTH_SAP LUNAR_BLESSING JUNGLE_HEALING LIFE_DEW HERBAL_GIFT DOCKING WISH REST PAIN_SPLIT SAUNA_SESSION AQUA_RING INGRAIN'.split()
STA='''TOXIC WILL_O_WISP THUNDER_WAVE LEECH_SEED SLEEP_POWDER HYPNOSIS SING GRASS_WHISTLE LOVELY_KISS DARK_VOID YAWN GLARE STUN_SPORE CONFUSE_RAY SWAGGER ENCORE TAUNT
SUBSTITUTE PROTECT SPIKY_SHIELD BANEFUL_BUNKER KINGS_SHIELD DESTINY_BOND CHARM DISABLE MARIONETTE HAZE REFLECT LIGHT_SCREEN FEATHER_DANCE COTTON_SPORE SCARY_FACE EERIE_IMPULSE TICKLE
TRICK_ROOM RAIN_DANCE SUNNY_DAY SNOWSCAPE SANDSTORM ACID_RAIN POLLEN_HAZE GRASSY_TERRAIN ELECTRIC_TERRAIN MISTY_TERRAIN PSYCHIC_TERRAIN GLITCH_CITY TOTALITY TOPSY_TURVY MAGNET_RISE TAILWIND SCREECH METAL_SOUND FAKE_TEARS TOXIC_THREAD SPEED_SWAP CONVERSION CONVERSION_2 WONDER_ROOM'''.split()
SPR={'ATK':('ADAMANT',(4,252,0,252,0,0)),'JOL':('JOLLY',(4,252,0,252,0,0)),'BAT':('ADAMANT',(252,252,4,0,0,0)),'BRV':('BRAVE',(252,252,4,0,0,0)),
 'MOD':('MODEST',(4,0,0,252,252,0)),'TIM':('TIMID',(4,0,0,252,252,0)),'BSA':('MODEST',(252,0,4,0,252,0)),'QUI':('QUIET',(252,0,4,0,252,0)),
 'NAI':('NAIVE',(0,252,0,252,4,0)),'HAS':('HASTY',(0,4,0,252,252,0)),
 'IMP':('IMPISH',(252,0,252,0,0,4)),'BOL':('BOLD',(252,0,252,0,0,4)),'CAR':('CAREFUL',(252,0,4,0,0,252)),'CAL':('CALM',(252,0,4,0,0,252)),
 'ADF':('ADAMANT',(252,4,252,0,0,0)),'ASD':('ADAMANT',(252,4,0,0,0,252)),'MDF':('MODEST',(252,0,252,0,4,0)),'MSD':('MODEST',(252,0,0,0,4,252)),
 'HJO':('JOLLY',(252,4,0,252,0,0)),'HTI':('TIMID',(252,0,0,252,4,0)),'IMA':('IMPISH',(252,252,4,0,0,0)),'CAA':('CAREFUL',(252,252,0,0,0,4)),'BOS':('BOLD',(252,0,4,0,252,0)),'CAS':('CALM',(252,0,0,0,252,4))}
P_SPR='ATK JOL BAT ADF ASD IMP CAR HJO IMA CAA'.split(); S_SPR='MOD TIM BSA MDF MSD BOL CAL HTI BOS CAS'.split(); X_SPR='NAI HAS ATK MOD JOL TIM BAT BSA'.split()
def spreads(cats):
    if cats=={'PHYS'}: return P_SPR
    if cats=={'SPEC'}: return S_SPR
    return X_SPR if cats else ['BOL','CAL']
ITEMS='LEFTOVERS LIFE_ORB FOCUS_SASH SITRUS_BERRY LUM_BERRY EXPERT_BELT ROCKY_HELMET WEAKNESS_POLICY'.split()
def items(k,ms,ab):
    cats={MV[m]['cat'] for m in ms}; st='STAT' in cats; r=list(ITEMS)
    if D[k]['evos']: r+=['EVIOLITE']*3
    if 'POISON' in D[k]['types']: r=[x if x!='LEFTOVERS' else 'BLACK_SLUDGE' for x in r]
    if not st:
        r+=['ASSAULT_VEST']*2
        if 'SPEC' not in cats: r+=['CHOICE_BAND','CHOICE_SCARF']
        if 'PHYS' not in cats: r+=['CHOICE_SPECS','CHOICE_SCARF']
    if 'REST' in ms: r+=['CHESTO_BERRY']*4+['LUM_BERRY']*2
    if any(MV[m]['eff']=='TWO_TURNS_ATTACK' or m in('SOLAR_BEAM','SOLAR_BLADE','GEOMANCY') for m in ms): r+=['POWER_HERB']*3
    if any('soundMove' in MV[m]['flags'] and MV[m]['cat']=='SPEC' for m in ms): r+=['THROAT_SPRAY']
    if any(m in MULTI for m in ms): r+=['LOADED_DICE']
    if sum('punchingMove' in MV[m]['flags'] for m in ms)>=2: r+=['PUNCHING_GLOVE']
    if any(m in('OVERHEAT','DRACO_METEOR','LEAF_STORM','PSYCHO_BOOST','FLEUR_CANNON','CLOSE_COMBAT','SUPERPOWER','ICE_BREAKER') for m in ms): r+=['WHITE_HERB']
    if ab=='UNBURDEN': r+=['WHITE_HERB','SITRUS_BERRY','FOCUS_SASH']
    return r
# signature moves van de nieuwe soorten: een van deze zit verplicht in de set (Jordi)
SIGN={k:v.split() for k,v in (x.split(':') for x in """SOLCLIPSE:TOTALITY;LUNACRIM:CRIMSON_MOON;LEDINAUT:HERO_DIVE;VIGILOOT:SHARE_THE_LOOT;CURIQUI:HERBAL_GIFT;CHOLUCHA:SHOWSTOPPER;SUNPEROR:CROWN_FLARE
SKINGUIN:SKI_JUMP;KRICKESTRO:CONCERTO;GUARANGLE:DECOY_DROP;BIBUILDER:DEMOLITION;WAGOGOGON:DERAIL;HEXPRESS:FULL_STEAM DERAIL;PYROWYRM:GRAND_FINALE;BLASPHLAMOUS:CALAMITY;GNOMETROTTER_ROCK:HIKING_TRAIL
GNOMETROTTER_ICE:HIKING_TRAIL;GNOMETROTTER_GRASS:HIKING_TRAIL;HITMONGROOVE:BATUCADA;YETITOWEL:SAUNA_SESSION;KUDORO:TWIN_BLADES;GRAINGLASS:TIME_STOP;BRAINGLASS:TIME_STOP;MAINGLASS:TIME_STOP;CAPYKART:POLE_POSITION
HARPIARY:IRON_TALONS;ALPHYENA:BONE_CRUSHER;MALHYDRA:GLITCH_CITY;KRASSAULT:DOUBLE_BARREL;SUNOVA:ZENITH;REGIAQUA:CRUSH_DEPTH;REGICOSMO:ALIGNMENT;MR_PRIME:BARTITSU;LUDICOLO_GAUCHO:MALAMBO;KUNTURAY:SUNFALL
PUMAKAY:RECLAIM;MAMALLPA:RETURN_TO_EARTH;YAKURAY:UNDERTOW;JYNX_REGIONAL:SIREN_SONG;HITMONLEE_REGIONAL:BICYCLE_KICK;HITMONCHAN_REGIONAL:ICE_BREAKER;SHUPPETTO:TWIN_PUPPETS;ALTARIA_REGIONAL:STORM_FRONT
ALAKAZAM_REGIONAL:PICK_A_CARD;POLIWRATH_REGIONAL:QUICKSILVER;CLAYDOL_REGIONAL:PETRIFY;ORBIWATCH:ORBITAL_STRIKE;COSMODOME:DOCKING ORBITAL_STRIKE;SINGULORD:EVENT_HORIZON""".replace('\n',';').split(';')) if k in D}
for _k,_v in SIGN.items(): assert all(m in D[_k]['moves'] for m in _v),_k
def valid(k,s):
    it,ab,sp,ms=s
    if k in SIGN and not set(SIGN[k])&set(ms): return False
    ec=[m for m in ms if m!='NONE']
    if len(set(ec))!=len(ec) or len(ec)<min(4,len(D[k]['moves'])) or not all(m in D[k]['moves'] for m in ec): return False
    if len(D[k]['moves'])<=12: return it!='ASSAULT_VEST' and not it.startswith('CHOICE')
    cats={MV[m]['cat'] for m in ms}
    if not cats-{'STAT'}: return False
    if it=='ASSAULT_VEST' or it.startswith('CHOICE'):
        if 'STAT' in cats: return False
    if it=='CHOICE_BAND' and 'SPEC' in cats or it=='CHOICE_SPECS' and 'PHYS' in cats: return False
    if it=='CHESTO_BERRY' and 'REST' not in ms: return False
    dm=[m for m in ms if MV[m]['cat']!='STAT']
    if not any(MV[m]['type'] in D[k]['types'] or m in('SEISMIC_TOSS','NIGHT_SHADE') for m in dm) and not(ab=='PIXILATE' and any(MV[m]['type']=='NORMAL' for m in dm)): return False
    if len({'PROTECT','SPIKY_SHIELD','BANEFUL_BUNKER','KINGS_SHIELD'}&set(ms))>1: return False
    return True
import numpy as np
from collections import Counter
_ft=Counter(tuple(D[o]['types']) for o in ORDER);FW=np.array(list(_ft.values()),float)
FE={t:np.array([eff(t,f) for f in _ft]) for t in T if t in CH}
def greedy(att,n,rng,cat=None,noise=.25):
    pool=[x for x in att if cat is None or x[3]==cat][:28]
    pool=[(m,v*rng.uniform(1-noise,1+noise)*FE[t]) for v,m,t,c,p in pool]
    cov=np.zeros(len(FW));ch=[]
    for _ in range(n):
        best=max(((float(np.maximum(cov,e)@FW),m) for m,e in pool if m not in ch),default=None)
        if not best: break
        ch.append(best[1]);cov=np.maximum(cov,dict(pool)[best[1]])
    return ch
def gen(k,rng,n=16):
    d=D[k];abs_=[a for a in d['abilities'] if a not in('NONE',)];abs_=list(dict.fromkeys(abs_)) or ['NONE']
    hp,a,df,sa,sd,sp=d['stats']; out=[];tries=0
    while len(out)<n and tries<600:
        tries+=1
        ab=rng.choice(abs_); att=attacks(k,ab)
        if not att: break
        vp=sum(sorted([x[0] for x in att if x[3]=='PHYS'],reverse=True)[:3]);vs=sum(sorted([x[0] for x in att if x[3]=='SPEC'],reverse=True)[:3])
        pr=vp**3/(vp**3+vs**3+1e-9); u=rng.random()
        cat='PHYS' if u<pr else 'SPEC'
        if rng.random()<.12: cat=None
        kind=len(out)%5
        mo=d['moves']; su=[m for m in (SETP if cat=='PHYS' else SETS if cat=='SPEC' else SETP+SETS)+SETU if m in mo]
        rc=[m for m in REC if m in mo]; st=[m for m in STA if m in mo]
        ms=[]
        if kind in(1,) and su: ms=[rng.choice(su[:4])]
        elif kind==2 and su: ms=[rng.choice(su[:4])]+([rng.choice(rc[:3])] if rc else [])
        elif kind==3: ms=([rng.choice(rc[:3])] if rc else [])+([rng.choice(st[:10])] if st else [])
        elif kind==4 and st: ms=[rng.choice(st[:12])]
        if k in SIGN: ms.append(rng.choice(SIGN[k]))
        ms=list(dict.fromkeys(ms)); pri=[x[1] for x in att[:40] if x[4] not in('0','') and not x[4].startswith('-') and (cat in(None,x[3]))]
        g=[m for m in greedy(att,4,rng,cat) if m not in ms][:4-len(ms)]
        if len(g)==4 and pri and rng.random()<.4 and pri[0] not in g: g[3]=pri[0]
        ms+=g
        if len(ms)<4:
            for m in [x[1] for x in att]+st+rc+su:
                if m not in ms: ms.append(m)
                if len(ms)==4: break
        if len(ms)<4: continue
        cats={MV[m]['cat'] for m in ms}-{'STAT'}
        s=(rng.choice(items(k,ms,ab)),ab,rng.choice(spreads(cats)),tuple(ms[:4]))
        if valid(k,s) and s not in out: out.append(s)
    return out
SLP='SLEEP_POWDER HYPNOSIS SING GRASS_WHISTLE LOVELY_KISS DARK_VOID YAWN SPORE SIREN_SONG'.split()
SIG=dict(PIKACHU='LIGHT_BALL',MAROWAK='THICK_CLUB',CUBONE='THICK_CLUB',FARFETCHD='LEEK',SIRFETCHD='LEEK',CHANSEY='LUCKY_PUNCH')
def raster(k,rng,n=44):
    """Vast raster per ability x phys/spec: Band/Specs, Scarf, Sash, Life Orb, Vest, opzetten, herstel, slaap; aangevuld met gen()."""
    d=D[k];mo=[m for m in d['moves'] if m in MV]
    if len(d['moves'])<=12:
        ms=[m for m in mo if m!='SKETCH'];out=[]
        for _ in range(200):
            q=rng.sample(ms,min(4,len(ms)));q+=['NONE']*(4-len(q))
            s=(rng.choice(['FOCUS_SASH','LEFTOVERS','SITRUS_BERRY','LIFE_ORB']+(['EVIOLITE'] if d['evos'] else [])),rng.choice([a for a in d['abilities'] if a!='NONE'] or ['NONE']),rng.choice('BAT ATK BSA MOD IMP CAR'.split()),tuple(q))
            if s not in out and valid(k,s): out.append(s)
        return out[:16]
    abs_=list(dict.fromkeys(a for a in d['abilities'] if a!='NONE')) or ['NONE'];out=[]
    rc=[m for m in REC if m in mo];st=[m for m in STA if m in mo];sl=[m for m in SLP if m in mo]
    def add(it,ab,sp,vast,n_att,att,cat):
        if k in SIGN and not set(SIGN[k])&set(vast): vast=[rng.choice(SIGN[k])]+vast
        vast=list(dict.fromkeys(vast));ms=vast+[m for m in greedy(att,4,rng,cat,.12) if m not in vast][:max(0,4-len(vast))]
        if len(ms)<4: ms+=[m for m in [x[1] for x in att]+st+rc if m not in ms][:4-len(ms)]
        s=(it,ab,sp,tuple(ms))
        if len(ms)==4 and valid(k,s) and s not in out: out.append(s)
    for ab in abs_:
        att=attacks(k,ab)
        if not att: continue
        v={c:sum(sorted([x[0] for x in att if x[3]==c],reverse=True)[:3]) for c in('PHYS','SPEC')}
        for cat in('PHYS','SPEC'):
            if v[cat]<.8*max(v.values()): continue
            P=cat=='PHYS';F,F2,B,W,Z=('ATK','JOL','BAT','ADF','ASD') if P else ('MOD','TIM','BSA','MDF','MSD')
            su=[m for m in (SETP if P else SETS) if m in mo];sn=[m for m in('DRAGON_DANCE','SHIFT_GEAR','QUIVER_DANCE','AGILITY','ROCK_POLISH','AUTOTOMIZE') if m in mo]
            ev=bool(d['evos']);H='EVIOLITE' if ev else rng.choice(['LEFTOVERS','SITRUS_BERRY']);C='CHOICE_BAND' if P else 'CHOICE_SPECS'
            add(C,ab,F,[],4,att,cat);add(C,ab,B,[],4,att,cat);add('CHOICE_SCARF',ab,F,[],4,att,cat)
            add('FOCUS_SASH',ab,F,[],4,att,cat);add('LIFE_ORB',ab,F2,[],4,att,cat);add('ASSAULT_VEST',ab,B,[],4,att,cat)
            add('EVIOLITE' if ev else 'EXPERT_BELT',ab,B,[],4,att,cat)
            if su:
                add('FOCUS_SASH',ab,F,su[:1],3,att,cat);add(H,ab,B,su[:1],3,att,cat);add('LUM_BERRY',ab,F2,[rng.choice(su)],3,att,cat)
                if rc: add(H,ab,W,su[:1]+rc[:1],2,att,cat);add(H,ab,Z,[rng.choice(su)]+rc[:1],2,att,cat)
            if sn: add('FOCUS_SASH',ab,F,[rng.choice(sn)],3,att,cat);add('WEAKNESS_POLICY',ab,B,[rng.choice(sn)],3,att,cat)
            if rc: add(H,ab,W,rc[:1],3,att,cat)
            if sl: add('FOCUS_SASH',ab,W,[rng.choice(sl)],3,att,cat);add(H,ab,B,[rng.choice(sl)]+su[:1],2,att,cat)
            if st: add(H,ab,W,[rng.choice(st[:12])]+rc[:1],2,att,cat)
            if k in SIG: add(SIG[k],ab,F,[],4,att,cat);add(SIG[k],ab,F,su[:1],3,att,cat)
    rng.shuffle(out);out=out[:n]
    for s in gen(k,rng,max(6,n-len(out))):
        if s not in out and len(out)<n+6: out.append(s)
    return out
def mutate(k,s,rng):
    it,ab,sp,ms=s; d=D[k]
    if len(d['moves'])<=12: return None
    for _ in range(60):
        r=rng.random(); i2,a2,s2,m2=it,ab,sp,list(ms)
        if r<.5:
            att=attacks(k,ab); w=[(x[0],x[1]) for x in att[:24]]
            u=rng.random(); mo=d['moves']
            if u<.6: new=rng.choices([m for v,m in w],[v**2 for v,m in w])[0]
            else:
                p=[m for m in SETP+SETS+SETU+REC*2+STA if m in mo]
                if not p: continue
                new=rng.choice(p)
            m2[rng.randrange(4)]=new
        elif r<.75: i2=rng.choice(items(k,ms,ab))
        elif r<.93: s2=rng.choice(spreads({MV[m]['cat'] for m in ms}-{'STAT'}))
        else: a2=rng.choice([a for a in d['abilities'] if a!='NONE'] or ['NONE'])
        t=(i2,a2,s2,tuple(m2))
        if t!=s and set(t[3])|{t[:3]}!=set(ms)|{s[:3]} and valid(k,t): return t
    return None
if __name__=='__main__':
    rng=random.Random(1)
    for k in ORDER:
        g=gen(k,rng)
        if len(g)<16: print('weinig',k,len(g))
        if rng.random()<.04: print(k,*g,sep='\n  ')
