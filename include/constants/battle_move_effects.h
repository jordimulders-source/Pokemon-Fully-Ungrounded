#ifndef GUARD_CONSTANTS_BATTLE_MOVE_EFFECTS_H
#define GUARD_CONSTANTS_BATTLE_MOVE_EFFECTS_H

enum  BattleMoveEffects
{
    EFFECT_PLACEHOLDER,
    EFFECT_HIT,
    EFFECT_STAT_CHANGE,
    EFFECT_DEFENSE_CURL,
    EFFECT_MINIMIZE,
    EFFECT_AUTOTOMIZE,
    EFFECT_NON_VOLATILE_STATUS,
    EFFECT_TERRAIN_BOOST,
    EFFECT_DREAM_EATER, // Same as EFFECT_ABSORB but it can only be used on sleeping targets
    EFFECT_MIRROR_MOVE,
    EFFECT_HAZE,
    EFFECT_BIDE,
    EFFECT_ROAR,
    EFFECT_CONVERSION,
    EFFECT_RESTORE_HP,
    EFFECT_LIGHT_SCREEN,
    EFFECT_REST,
    EFFECT_OHKO,
    EFFECT_FUSION_COMBO,
    EFFECT_FIXED_PERCENT_DAMAGE,
    EFFECT_FIXED_HP_DAMAGE,
    EFFECT_HEAL_BLOCK,
    EFFECT_RECOIL_IF_MISS,
    EFFECT_MIST,
    EFFECT_FOCUS_ENERGY,
    EFFECT_CONFUSE,
    EFFECT_TRANSFORM,
    EFFECT_REFLECT,
    EFFECT_TWO_TURNS_ATTACK,
    EFFECT_SUBSTITUTE,
    EFFECT_MIMIC,
    EFFECT_METRONOME,
    EFFECT_LEECH_SEED,
    EFFECT_DO_NOTHING,
    EFFECT_HOLD_HANDS,
    EFFECT_CELEBRATE,
    EFFECT_HAPPY_HOUR,
    EFFECT_DISABLE,
    EFFECT_LEVEL_DAMAGE,
    EFFECT_PSYWAVE,
    EFFECT_REFLECT_DAMAGE,
    EFFECT_ENCORE,
    EFFECT_PAIN_SPLIT,
    EFFECT_SNORE,
    EFFECT_CONVERSION_2,
    EFFECT_LOCK_ON,
    EFFECT_SKETCH,
    EFFECT_SLEEP_TALK,
    EFFECT_DESTINY_BOND,
    EFFECT_FLAIL,
    EFFECT_SPITE,
    EFFECT_FALSE_SWIPE,
    EFFECT_HEAL_BELL,
    EFFECT_TRIPLE_KICK,
    EFFECT_MEAN_LOOK,
    EFFECT_NIGHTMARE,
    EFFECT_CURSE,
    EFFECT_HEALING_WISH,
    EFFECT_LUNAR_DANCE, // Same as EFFECT_HEALING_WISH, but also heals PP.
    EFFECT_PROTECT,
    EFFECT_SPIKES,
    EFFECT_FORESIGHT,
    EFFECT_PERISH_SONG,
    EFFECT_ENDURE,
    EFFECT_ROLLOUT,
    EFFECT_SWAGGER,
    EFFECT_FURY_CUTTER,
    EFFECT_ATTRACT,
    EFFECT_RETURN,
    EFFECT_PRESENT,
    EFFECT_FRUSTRATION,
    EFFECT_SAFEGUARD,
    EFFECT_MAGNITUDE,
    EFFECT_BATON_PASS,
    EFFECT_PURSUIT,
    EFFECT_CAPTIVATE,
    EFFECT_MORNING_SUN,
    EFFECT_SYNTHESIS,
    EFFECT_MOONLIGHT,
    EFFECT_HIDDEN_POWER,
    EFFECT_WEATHER,
    EFFECT_FELL_STINGER,
    EFFECT_STAT_CHANGE_HALF_HP, // HP is reduced after stat change.
    EFFECT_BELLY_DRUM, // HP is reduced before change and can still fail with contrary
    EFFECT_PSYCH_UP,
    EFFECT_EARTHQUAKE,
    EFFECT_FUTURE_SIGHT,
    EFFECT_SOLAR_BEAM,
    EFFECT_TELEPORT,
    EFFECT_BEAT_UP,
    EFFECT_SEMI_INVULNERABLE,
    EFFECT_SOFTBOILED, // differences vs Recover - can be used outside of battle to restore HP
    EFFECT_FIRST_TURN_ONLY,
    EFFECT_STOCKPILE,
    EFFECT_SPIT_UP,
    EFFECT_SWALLOW,
    EFFECT_OVERWRITE_ABILITY,
    EFFECT_TORMENT,
    EFFECT_MEMENTO,
    EFFECT_FACADE,
    EFFECT_FOCUS_PUNCH,
    EFFECT_DOUBLE_POWER_ON_ARG_STATUS,
    EFFECT_FOLLOW_ME,
    EFFECT_NATURE_POWER,
    EFFECT_CHARGE,
    EFFECT_TAUNT,
    EFFECT_HELPING_HAND,
    EFFECT_TRICK,
    EFFECT_ROLE_PLAY,
    EFFECT_WISH,
    EFFECT_ASSIST,
    EFFECT_INGRAIN,
    EFFECT_MAGIC_COAT,
    EFFECT_RECYCLE,
    EFFECT_REVENGE,
    EFFECT_YAWN,
    EFFECT_KNOCK_OFF,
    EFFECT_STEAL_ITEM,
    EFFECT_ENDEAVOR,
    EFFECT_POWER_BASED_ON_USER_HP,
    EFFECT_SKILL_SWAP,
    EFFECT_IMPRISON,
    EFFECT_REFRESH,
    EFFECT_GRUDGE,
    EFFECT_SNATCH,
    EFFECT_LOW_KICK,
    EFFECT_HIT_ESCAPE,
    EFFECT_MUD_SPORT,
    EFFECT_WEATHER_BALL,
    EFFECT_WATER_SPORT,
    EFFECT_CAMOUFLAGE,
    EFFECT_PLEDGE,
    EFFECT_FLING,
    EFFECT_NATURAL_GIFT,
    EFFECT_POWER_BASED_ON_TARGET_HP,
    EFFECT_ASSURANCE,
    EFFECT_TRUMP_CARD,
    EFFECT_ACROBATICS,
    EFFECT_HEAT_CRASH,
    EFFECT_PUNISHMENT,
    EFFECT_STORED_POWER,
    EFFECT_ELECTRO_BALL,
    EFFECT_GYRO_BALL,
    EFFECT_ECHOED_VOICE,
    EFFECT_PAYBACK,
    EFFECT_ROUND,
    EFFECT_BRINE,
    EFFECT_RETALIATE,
    EFFECT_FOUL_PLAY,
    EFFECT_PSYSHOCK,
    EFFECT_ROOST,
    EFFECT_GRAVITY,
    EFFECT_MIRACLE_EYE,
    EFFECT_TAILWIND,
    EFFECT_EMBARGO,
    EFFECT_AQUA_RING,
    EFFECT_TRICK_ROOM,
    EFFECT_WONDER_ROOM,
    EFFECT_MAGIC_ROOM,
    EFFECT_MAGNET_RISE,
    EFFECT_TOXIC_SPIKES,
    EFFECT_GASTRO_ACID,
    EFFECT_STEALTH_ROCK,
    EFFECT_TELEKINESIS,
    EFFECT_POWER_SWAP,
    EFFECT_GUARD_SWAP,
    EFFECT_HEART_SWAP,
    EFFECT_POWER_SPLIT,
    EFFECT_GUARD_SPLIT,
    EFFECT_STICKY_WEB,
    EFFECT_LUCKY_CHANT,
    EFFECT_SUCKER_PUNCH,
    EFFECT_ENTRAINMENT,
    EFFECT_HEAL_PULSE,
    EFFECT_QUASH,
    EFFECT_ION_DELUGE,
    EFFECT_SUPER_EFFECTIVE_ON_ARG,
    EFFECT_TOPSY_TURVY,
    EFFECT_TERRAIN,
    EFFECT_TWO_TYPED_MOVE,
    EFFECT_ME_FIRST,
    EFFECT_ELECTRIFY,
    EFFECT_REFLECT_TYPE,
    EFFECT_SOAK,
    EFFECT_GROWTH,
    EFFECT_LAST_RESORT,
    EFFECT_STAT_CHANGE_ON_STATUS,
    EFFECT_TOXIC_THREAD,
    EFFECT_HIT_SWITCH_TARGET,
    EFFECT_FINAL_GAMBIT,
    EFFECT_CHANGE_TYPE_ON_ITEM,
    EFFECT_COPYCAT,
    EFFECT_DEFOG,
    EFFECT_HIT_ENEMY_HEAL_ALLY,
    EFFECT_SYNCHRONOISE,
    EFFECT_PSYCHO_SHIFT,
    EFFECT_POWER_TRICK,
    EFFECT_AFTER_YOU,
    EFFECT_BESTOW,
    EFFECT_ROTOTILLER,
    EFFECT_FLOWER_SHIELD,
    EFFECT_SPEED_SWAP,
    EFFECT_REVELATION_DANCE,
    EFFECT_AURORA_VEIL,
    EFFECT_THIRD_TYPE,
    EFFECT_ACUPRESSURE,
    EFFECT_POWDER,
    EFFECT_BELCH,
    EFFECT_PARTING_SHOT,
    EFFECT_MAT_BLOCK,
    EFFECT_STOMPING_TANTRUM,
    EFFECT_INSTRUCT,
    EFFECT_LASER_FOCUS,
    EFFECT_STAT_CHANGE_MAGNETIC,
    EFFECT_STRENGTH_SAP,
    EFFECT_PURIFY,
    EFFECT_FAIL_IF_NOT_ARG_TYPE,
    EFFECT_SHORE_UP,
    EFFECT_GEOMANCY,
    EFFECT_FAIRY_LOCK,
    EFFECT_ALLY_SWITCH,
    EFFECT_BODY_PRESS,
    EFFECT_JUNGLE_HEALING,
    EFFECT_LASH_OUT,
    EFFECT_GRASSY_GLIDE,
    EFFECT_DYNAMAX_DOUBLE_DMG,
    EFFECT_SNIPE_SHOT,
    EFFECT_STRUGGLE,
    EFFECT_STUFF_CHEEKS,
    EFFECT_GRAV_APPLE,
    EFFECT_HYPERSPACE_FURY,
    EFFECT_AURA_WHEEL,
    EFFECT_PHOTON_GEYSER,
    EFFECT_TERRAIN_PULSE,
    EFFECT_NO_RETREAT,
    EFFECT_TAR_SHOT,
    EFFECT_POLTERGEIST,
    EFFECT_OCTOLOCK,
    EFFECT_CLANGOROUS_SOUL,
    EFFECT_BOLT_BEAK,
    EFFECT_SKY_DROP,
    EFFECT_BEAK_BLAST,
    EFFECT_COURT_CHANGE,
    EFFECT_MAX_HP_50_RECOIL,
    EFFECT_CHLOROBLAST, // Same effect as EFFECT_MAX_HP_50_RECOIL but follows the same rules as EFFECT_RECOIL
    EFFECT_EXTREME_EVOBOOST,
    EFFECT_DARK_VOID,
    EFFECT_TEATIME,
    EFFECT_SHELL_TRAP,
    EFFECT_HYDRO_STEAM,
    EFFECT_REVIVAL_BLESSING,
    EFFECT_TAKE_HEART,
    EFFECT_COLLISION_COURSE,
    EFFECT_CORROSIVE_GAS,
    EFFECT_POPULATION_BOMB,
    EFFECT_WEATHER_AND_SWITCH,
    EFFECT_MAX_MOVE,
    EFFECT_RAGING_BULL,
    EFFECT_RAGE_FIST,
    EFFECT_DOODLE,
    EFFECT_IVY_CUDGEL,
    EFFECT_FICKLE_BEAM,
    EFFECT_SHED_TAIL,
    EFFECT_UPPER_HAND,
    EFFECT_DRAGON_CHEER,
    EFFECT_LAST_RESPECTS,
    EFFECT_TIDY_UP,
    EFFECT_TERA_BLAST,
    EFFECT_TERA_STARSTORM,
    EFFECT_SHELL_SIDE_ARM,
    EFFECT_RAPID_SPIN,
    EFFECT_RECOIL,
    EFFECT_SMACK_DOWN,
    EFFECT_LIFE_DEW,
    EFFECT_ICE_SPINNER, // Removes terrain unless attacker is removed from field either by fainting or ejected out
    EFFECT_STEEL_ROLLER, // Will fail if there is no terrain up but removes it regardless if attacker is removed from field or not
    EFFECT_STONE_AXE, // Not to be confused with MOVE_EFFECT_STEALTH_ROCK. They have two different activation timings.
    EFFECT_CEASELESS_EDGE, // Same applies to spikes
    EFFECT_FLASH, // Project Grounded: verlaagt Accuracy, Attack en Sp. Atk van het doelwit
    EFFECT_FUNGAL_CONTROL, // Project Grounded: de gebruiker kiest 3 beurten lang de move van het doelwit
    EFFECT_TRANSMUTATION, // Project Grounded: het doelwit wordt een kopie van de gebruiker (omgekeerde Transform)
    EFFECT_MACHINE_LEARNING, // Project Grounded: steeds meer stats +1, 20% kans op hallucinatie (Metronome)
    EFFECT_ACID_RAIN, // Project Grounded: zure regen (weer)
    EFFECT_POLLEN_HAZE, // Project Grounded: stuifmeel (weer)
    EFFECT_PACK_HOWL, // Project Grounded: dubbel +1 Atk voor het team, solo +1 Atk +1 Spe
    EFFECT_HEARTBREAK, // Project Grounded: dubbele kracht tegen het andere geslacht of een verliefd doelwit
    EFFECT_ECLIPSE, // Project Grounded: Rock/fysiek of Cosmic/speciaal, sterker op het eigen moment van de dag
    EFFECT_TIPSY_WALTZ, // Project Grounded: dubbele kracht als de gebruiker verward is, en dan geen zelfschade
    EFFECT_WEATHER_REPORT, // Project Grounded: zet het weer waar het doelwit het zwakst tegen is, dan Weather Ball
    EFFECT_STRAIGHT_LINE, // Project Grounded: dubbele kracht bij herhaling
    EFFECT_WIND_CHIME, // Project Grounded: healt het team, sterker met Tailwind en tegen status
    EFFECT_PRIMEVAL_WARD, // Project Grounded: +1 Def/SpDef en geen stat-verlagingen tot wisselen
    EFFECT_GULP_DOWN, // Project Grounded: slikt het item van het doelwit in
    EFFECT_NINE_LIVES, // Project Grounded: één keer per gevecht een KO overleven
    EFFECT_TWIN_LANCE, // Project Grounded: vergif per klap, al vergiftigd wordt badly poisoned
    EFFECT_FLYTRAP, // Project Grounded: drain, dubbele kracht tegen Bug/Flying
    EFFECT_BURROW_MAZE, // Project Grounded: Furret graaft uitwegen (max. 3); elke uitweg ontwijkt één aanval
    EFFECT_PRAISE_HELIX, // Project Grounded: Omastar raadpleegt de Helix (4 willekeurige uitkomsten)
    EFFECT_EYE_SPOTS, // Project Grounded: -2 Atk/-1 Spe, in Pollen Haze ook verward
    EFFECT_OMEN_STRIKE, // Project Grounded: x2 als het doelwit een statusmove koos of wisselt
    EFFECT_MIMIC_SHADE, // Project Grounded: type van de laatste move die de gebruiker raakte
    EFFECT_JOUST, // Project Grounded: tegen een sneller doelwit +1 prioriteit en 100 BP
    EFFECT_SOLSTICE_GATE, // Project Grounded: x1,5 in zon of Snow/Hail
    EFFECT_TOTEM_GAZE, // Project Grounded: na de klap mist de volgende schadelijke move tegen de gebruiker
    EFFECT_BUBBLE_DOME, // Project Grounded: Reflect + Light Screen (alleen Araquanid), breekt door snijdende moves
    EFFECT_THE_OLD_DAYS, // Project Grounded: Yawn op het doelwit, +1 Sp. Atk voor de gebruiker
    EFFECT_OLIVE_OIL, // Project Grounded: heelt 1/2 (Pollen Haze 2/3) en zet Grassy Terrain
    EFFECT_LIFE_BUOY, // Project Grounded: +1 prioriteit in regen; bij uitwisselen 1/4 HP terug
    EFFECT_KEYSTONE_CURSE, // Project Grounded: +20 BP per flauwgevallen teamlid (max 160)
    EFFECT_ROLLING_THUNDER, // Project Grounded: gaat door Protect heen en raakt dan altijd
    EFFECT_KUSARIGAMA, // Project Grounded: x2 als het doelwit deze beurt wisselt
    EFFECT_INNARD_PUNCH, // Project Grounded: deze beurt geraakt: 2x de schade terug, anders een gewone klap
    EFFECT_COLD_SHOULDER, // Project Grounded: het doelwit kan zijn laatste move de volgende beurt niet gebruiken
    EFFECT_JUMP_SCARE, // Project Grounded: x2 in de eerste beurt van de gebruiker (zoals Fake Out)
    EFFECT_DIM_MAK, // Project Grounded: negeert Defense-boosts, werkt niet op Unaware
    EFFECT_UPDRAFT, // Project Grounded: x1,5 met Tailwind aan de eigen kant
    EFFECT_BRAMBLE_LASH, // Project Grounded: legt doornen (hazard, 1/16) bij het doelwit
    EFFECT_OVERKILL, // Project Grounded: overtollige KO-schade blijft liggen voor de volgende die binnenkomt
    EFFECT_MARIONETTE, // Project Grounded: het doelwit raakt zichzelf met zijn laatst gebruikte move
    EFFECT_SPACE_JUNK, // FU: Cosmic-hazard, 1/8 x Cosmic-effectiviteit bij inwisselen (zoals Stealth Rock)
    EFFECT_ORBITAL_STRIKE, // FU: raakt altijd, ook semi-onkwetsbare doelwitten (zoals No Guard)
    EFFECT_DOCKING, // FU: heelt 1/2 en Def +1
    EFFECT_EVENT_HORIZON, // FU: doelwit kan niet wisselen en verliest 1/8 per beurt zolang de gebruiker staat
    EFFECT_TOTALITY, // FU: Solclipse, side status (zoals Reflect): supereffectieve treffers op deze kant tellen als neutraal
    EFFECT_ZENITH, // FU: Sunova, x1,5 in de zon (ook met Mega Sol)
    EFFECT_CRIMSON_MOON, // FU: Lunacrim, heelt 1/2 van de schade, x1,5 's nachts (zoals Eclipse)
    EFFECT_HERO_DIVE, // FU: Ledinaut, +1 prioriteit als het doelwit onder 1/3 HP zit
    EFFECT_HERBAL_GIFT, // FU: Curiqui, gebruiker of partner heelt 1/2 en wordt van zijn status genezen
    EFFECT_GRAVITY_ASSIST, // FU: Gravity Assist, rekent met de Speed (en Speed-stages) van het doelwit in plaats van de Atk van de gebruiker
    EFFECT_SHARE_THE_LOOT, // FU: Vigiloot, slaat het item weg en heelt de zwakste uit het team (ook op de bank) 1/4
    EFFECT_JAB, // FU: Palpaca-lijn, de volgende move krijgt dubbele power als het een punch is
    EFFECT_SHOWSTOPPER, // FU: Cholucha, x1,5 als de vorige move van de gebruiker een andere was
    EFFECT_CONCERTO, // FU: Krickestro, drie delen in drie beurten (60, 110, 170)
    EFFECT_SAUNA_SESSION, // FU: Yetitowel, heelt zichzelf helemaal; iedereen op het veld valt in slaap
    EFFECT_GLITCH_CITY, // FU: Malhydra, 5 beurten staat de typetabel op zijn kop (werkt als een Room)
    EFFECT_DEMOLITION, // FU: Bibuilder, sloopt zijn eigen Beaver Dam: +30 power per laag, de lagen zijn daarna weg
    EFFECT_BARTITSU, // FU: Mr. Prime, rekent met de hoogste Attack van gebruiker en doelwit (met hun stages)
    EFFECT_PICK_A_CARD, // FU: Alakazam (regional), trekt een van vier kaarten; de kaart bepaalt alleen het bijeffect
    EFFECT_RETURN_TO_EARTH, // FU: Mamallpa, na een KO heelt ze 1/2 en komt een uitgeschakelde teamgenoot terug met 1/2 HP
    EFFECT_SPECIES_POWER_OVERRIDE, // Uses argument field to for the species, power and (number of hits, used only for multi hit moves)
    EFFECT_SCALE_SHOT,
    EFFECT_SECRET_POWER,
    NUM_BATTLE_MOVE_EFFECTS,
};

#endif  // GUARD_CONSTANTS_BATTLE_MOVE_EFFECTS_H
