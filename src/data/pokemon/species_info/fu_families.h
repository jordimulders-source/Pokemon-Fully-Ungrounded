// GEGENEREERD door tools/grounded/fu_soorten.py uit docs/concept/NAMEN.md en tools/grounded/fu_data.json.
// Niet met de hand aanpassen: waarden in fu_data.json zetten en het script opnieuw draaien.
// VOORLOPIG = nog niet besproken met Jordi (stats, abilities, moves, geslacht, Pokédex, evoluties).
#ifdef __INTELLISENSE__
const struct SpeciesInfo gSpeciesInfoFU[] =
{
#endif

#if P_FU_SOORTEN
    [SPECIES_PALPACA] = // "Palpaca"
    {
        .baseHP        = 60,
        .baseAttack    = 70,
        .baseDefense   = 58,
        .baseSpeed     = 45,
        .baseSpAttack  = 25,
        .baseSpDefense = 52,
        .types = MON_TYPES(TYPE_FIGHTING),
        .catchRate = 45,
        .expYield = 62,
        .evYield_Attack = 1,
        .genderRatio = PERCENT_FEMALE(87.5),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_STAMINA, ABILITY_ROCK_HEAD, ABILITY_NONE },
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Palpaca"),
        .cryId = CRY_PALPACA,
        .natDexNum = NATIONAL_DEX_PALPACA,
        .categoryName = _("Sparring"),
        .height = 7, // VOORLOPIG
        .weight = 185, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Disciplined and good-natured, Palpaca love\n"
            "to box with one another. The fastest and\n"
            "strongest earn the respect of the whole\n"
            "herd, and even of Llamauler."),
        .pokemonScale = 365,
        .pokemonOffset = 13,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Palpaca,
        .frontPicSize = MON_COORDS_SIZE(40, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Palpaca,
        .backPicSize = MON_COORDS_SIZE(32, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Palpaca,
        .shinyPalette = gMonShinyPalette_Palpaca,
        .iconSprite = gMonIcon_Palpaca,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Palpaca)
        .evolutions = EVOLUTION({EVO_LEVEL, 16, SPECIES_LLAMAULER}),
        .levelUpLearnset = sPalpacaLevelUpLearnset,
        .teachableLearnset = sPalpacaTeachableLearnset,
        .eggMoveLearnset = sPalpacaEggMoveLearnset,
    },

    [SPECIES_LLAMAULER] = // "Llamauler"
    {
        .baseHP        = 80,
        .baseAttack    = 95,
        .baseDefense   = 75,
        .baseSpeed     = 55,
        .baseSpAttack  = 30,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(87.5),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_STAMINA, ABILITY_ROCK_HEAD, ABILITY_NONE },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Llamauler"),
        .cryId = CRY_LLAMAULER,
        .natDexNum = NATIONAL_DEX_LLAMAULER,
        .categoryName = _("Grappler"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Stoic and gentle, Llamauler harm no one\n"
            "unless provoked. If annoyed, they spit as\n"
            "a warning. Those who keep their distance\n"
            "are spared a takedown."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Llamauler,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Llamauler,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Llamauler,
        .shinyPalette = gMonShinyPalette_Llamauler,
        .iconSprite = gMonIcon_Llamauler,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Llamauler)
        .evolutions = EVOLUTION({EVO_LEVEL, 36, SPECIES_CHOLUCHA}),
        .levelUpLearnset = sLlamaulerLevelUpLearnset,
        .teachableLearnset = sLlamaulerTeachableLearnset,
        .eggMoveLearnset = sLlamaulerEggMoveLearnset,
    },

    [SPECIES_CHOLUCHA] = // "Cholucha"
    {
        .baseHP        = 100,
        .baseAttack    = 125,
        .baseDefense   = 95,
        .baseSpeed     = 80,
        .baseSpAttack  = 35,
        .baseSpDefense = 90,
        .types = MON_TYPES(TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(87.5),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_STAMINA, ABILITY_ROCK_HEAD, ABILITY_NONE },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Cholucha"),
        .cryId = CRY_CHOLUCHA,
        .natDexNum = NATIONAL_DEX_CHOLUCHA,
        .categoryName = _("Luchadora"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Cholucha see fighting as an art. Every\n"
            "leap and dive is performed with flair,\n"
            "for they are performers as much as they\n"
            "are wrestlers."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Cholucha,
        .frontPicSize = MON_COORDS_SIZE(40, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Cholucha,
        .backPicSize = MON_COORDS_SIZE(40, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Cholucha,
        .shinyPalette = gMonShinyPalette_Cholucha,
        .iconSprite = gMonIcon_Cholucha,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Cholucha)
        .levelUpLearnset = sCholuchaLevelUpLearnset,
        .teachableLearnset = sCholuchaTeachableLearnset,
        .eggMoveLearnset = sCholuchaEggMoveLearnset,
    },

    [SPECIES_BANDOLINGO] = // "Bandolingo"
    {
        .baseHP        = 45,
        .baseAttack    = 60,
        .baseDefense   = 45,
        .baseSpeed     = 85,
        .baseSpAttack  = 35,
        .baseSpDefense = 40,
        .types = MON_TYPES(TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_PICKPOCKET, ABILITY_SUPER_LUCK, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Bandolingo"),
        .cryId = CRY_BANDOLINGO,
        .natDexNum = NATIONAL_DEX_BANDOLINGO,
        .categoryName = _("Scavenger"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Quick and nimble, Bandolingo know no\n"
            "other life than scavenging and stealing.\n"
            "Their claws are made for running,\n"
            "leaping, climbing and grabbing alike."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Bandolingo,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Bandolingo,
        .backPicSize = MON_COORDS_SIZE(48, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Bandolingo,
        .shinyPalette = gMonShinyPalette_Bandolingo,
        .iconSprite = gMonIcon_Bandolingo,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Bandolingo)
        .evolutions = EVOLUTION({EVO_LEVEL, 17, SPECIES_COATHIEF}),
        .levelUpLearnset = sBandolingoLevelUpLearnset,
        .teachableLearnset = sBandolingoTeachableLearnset,
        .eggMoveLearnset = sBandolingoEggMoveLearnset,
    },

    [SPECIES_COATHIEF] = // "Coathief"
    {
        .baseHP        = 65,
        .baseAttack    = 90,
        .baseDefense   = 60,
        .baseSpeed     = 95,
        .baseSpAttack  = 40,
        .baseSpDefense = 55,
        .types = MON_TYPES(TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_PICKPOCKET, ABILITY_SUPER_LUCK, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Coathief"),
        .cryId = CRY_COATHIEF,
        .natDexNum = NATIONAL_DEX_COATHIEF,
        .categoryName = _("Bandit"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Everyone thinks Coathief are cute, but\n"
            "their gangs cause utter chaos, stealing\n"
            "food from people and Pokémon alike."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Coathief,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Coathief,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Coathief,
        .shinyPalette = gMonShinyPalette_Coathief,
        .iconSprite = gMonIcon_Coathief,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Coathief)
        .evolutions = EVOLUTION({EVO_LEVEL, 37, SPECIES_VIGILOOT}),
        .levelUpLearnset = sCoathiefLevelUpLearnset,
        .teachableLearnset = sCoathiefTeachableLearnset,
        .eggMoveLearnset = sCoathiefEggMoveLearnset,
    },

    [SPECIES_VIGILOOT] = // "Vigiloot"
    {
        .baseHP        = 80,
        .baseAttack    = 120,
        .baseDefense   = 70,
        .baseSpeed     = 125,
        .baseSpAttack  = 45,
        .baseSpDefense = 85,
        .types = MON_TYPES(TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_PICKPOCKET, ABILITY_SUPER_LUCK, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Vigiloot"),
        .cryId = CRY_VIGILOOT,
        .natDexNum = NATIONAL_DEX_VIGILOOT,
        .categoryName = _("Vigilante"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Calculating and cunning, Vigiloot move\n"
            "in the shadows. They look after weak\n"
            "Pokémon that cannot fend for themselves,\n"
            "which makes them hugely popular."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Vigiloot,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Vigiloot,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Vigiloot,
        .shinyPalette = gMonShinyPalette_Vigiloot,
        .iconSprite = gMonIcon_Vigiloot,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Vigiloot)
        .levelUpLearnset = sVigilootLevelUpLearnset,
        .teachableLearnset = sVigilootTeachableLearnset,
        .eggMoveLearnset = sVigilootEggMoveLearnset,
    },

    [SPECIES_NOCTICUE] = // "Nocticue"
    {
        .baseHP        = 80,
        .baseAttack    = 20,
        .baseDefense   = 40,
        .baseSpeed     = 55,
        .baseSpAttack  = 40,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_TRIAGE, ABILITY_HEALER, ABILITY_NONE },
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Nocticue"),
        .cryId = CRY_NOCTICUE,
        .natDexNum = NATIONAL_DEX_NOCTICUE,
        .categoryName = _("Staring"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Nocticue can stare for hours without\n"
            "blinking. Though unsettling, it is gentle\n"
            "and rushes to heal anyone nearby who has\n"
            "been lightly hurt."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Nocticue,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 8,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Nocticue,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Nocticue,
        .shinyPalette = gMonShinyPalette_Nocticue,
        .iconSprite = gMonIcon_Nocticue,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Nocticue)
        .evolutions = EVOLUTION({EVO_LEVEL, 16, SPECIES_MOONKEY}),
        .levelUpLearnset = sNocticueLevelUpLearnset,
        .teachableLearnset = sNocticueTeachableLearnset,
        .eggMoveLearnset = sNocticueEggMoveLearnset,
    },

    [SPECIES_MOONKEY] = // "Moonkey"
    {
        .baseHP        = 100,
        .baseAttack    = 30,
        .baseDefense   = 50,
        .baseSpeed     = 70,
        .baseSpAttack  = 55,
        .baseSpDefense = 100,
        .types = MON_TYPES(TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_TRIAGE, ABILITY_HEALER, ABILITY_NONE },
        .bodyColor = BODY_COLOR_PURPLE,
        .speciesName = _("Moonkey"),
        .cryId = CRY_MOONKEY,
        .natDexNum = NATIONAL_DEX_MOONKEY,
        .categoryName = _("Half Moon"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Moonkey are only seen at night. When the\n"
            "moon is half full, they appear out of\n"
            "nowhere to search for injured Pokémon.\n"
            "Their healing almost never fails."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Moonkey,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Moonkey,
        .backPicSize = MON_COORDS_SIZE(56, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Moonkey,
        .shinyPalette = gMonShinyPalette_Moonkey,
        .iconSprite = gMonIcon_Moonkey,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Moonkey)
        .evolutions = EVOLUTION({EVO_LEVEL, 34, SPECIES_CURIQUI}),
        .levelUpLearnset = sMoonkeyLevelUpLearnset,
        .teachableLearnset = sMoonkeyTeachableLearnset,
        .eggMoveLearnset = sMoonkeyEggMoveLearnset,
    },

    [SPECIES_CURIQUI] = // "Curiqui"
    {
        .baseHP        = 130,
        .baseAttack    = 35,
        .baseDefense   = 65,
        .baseSpeed     = 90,
        .baseSpAttack  = 70,
        .baseSpDefense = 135,
        .types = MON_TYPES(TYPE_PSYCHIC, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_TRIAGE, ABILITY_HEALER, ABILITY_NONE },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Curiqui"),
        .cryId = CRY_CURIQUI,
        .natDexNum = NATIONAL_DEX_CURIQUI,
        .categoryName = _("Herbalist"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "A true magician, Curiqui can conjure any\n"
            "plant out of thin air. Using its psychic\n"
            "powers, it climbs through the sky on\n"
            "vines and trees of its own making."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Curiqui,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Curiqui,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Curiqui,
        .shinyPalette = gMonShinyPalette_Curiqui,
        .iconSprite = gMonIcon_Curiqui,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Curiqui)
        .levelUpLearnset = sCuriquiLevelUpLearnset,
        .teachableLearnset = sCuriquiTeachableLearnset,
        .eggMoveLearnset = sCuriquiEggMoveLearnset,
    },

    [SPECIES_CUYBY] = // "Cuyby"
    {
        .baseHP        = 55,
        .baseAttack    = 30,
        .baseDefense   = 50,
        .baseSpeed     = 50,
        .baseSpAttack  = 30,
        .baseSpDefense = 45,
        .types = MON_TYPES(TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_CUTE_CHARM, ABILITY_FLUFFY, ABILITY_NONE },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Cuyby"),
        .cryId = CRY_CUYBY,
        .natDexNum = NATIONAL_DEX_CUYBY,
        .categoryName = _("Guinea Pig"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Small, sweet and gentle, Cuyby are\n"
            "adored wherever they live. Poor fighters,\n"
            "they avoid most battles with their cute\n"
            "looks alone."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Cuyby,
        .frontPicSize = MON_COORDS_SIZE(32, 40),
        .frontPicYOffset = 16,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Cuyby,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Cuyby,
        .shinyPalette = gMonShinyPalette_Cuyby,
        .iconSprite = gMonIcon_Cuyby,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Cuyby)
        .evolutions = EVOLUTION({EVO_LEVEL, 20, SPECIES_CUYCHU}),
        .levelUpLearnset = sCuybyLevelUpLearnset,
        .teachableLearnset = sCuybyTeachableLearnset,
        .eggMoveLearnset = sCuybyEggMoveLearnset,
    },

    [SPECIES_CUYCHU] = // "Cuychu"
    {
        .baseHP        = 105,
        .baseAttack    = 75,
        .baseDefense   = 120,
        .baseSpeed     = 45,
        .baseSpAttack  = 45,
        .baseSpDefense = 100,
        .types = MON_TYPES(TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_CUTE_CHARM, ABILITY_FLUFFY, ABILITY_NONE },
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Cuychu"),
        .cryId = CRY_CUYCHU,
        .natDexNum = NATIONAL_DEX_CUYCHU,
        .categoryName = _("Haystack"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Its messy coat shields it from attacks\n"
            "and harsh weather alike. In dry grass,\n"
            "Cuychu is easily mistaken for a haystack."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Cuychu,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 9,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Cuychu,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Cuychu,
        .shinyPalette = gMonShinyPalette_Cuychu,
        .iconSprite = gMonIcon_Cuychu,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Cuychu)
        .levelUpLearnset = sCuychuLevelUpLearnset,
        .teachableLearnset = sCuychuTeachableLearnset,
        .eggMoveLearnset = sCuychuEggMoveLearnset,
    },

    [SPECIES_TILLEGS] = // "Tillegs"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Tillegs"),
        .cryId = CRY_TILLEGS,
        .natDexNum = NATIONAL_DEX_TILLEGS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Tillegs,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 9,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 10,
        .backPic = gMonBackPic_Tillegs,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Tillegs,
        .shinyPalette = gMonShinyPalette_Tillegs,
        .iconSprite = gMonIcon_Tillegs,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 14, SHADOW_SIZE_M)
        FOOTPRINT(Tillegs)
        .levelUpLearnset = sTillegsLevelUpLearnset,
        .teachableLearnset = sTillegsTeachableLearnset,
        .eggMoveLearnset = sTillegsEggMoveLearnset,
    },

    [SPECIES_HARVESTILT] = // "Harvestilt"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_GROUND),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Harvestilt"),
        .cryId = CRY_HARVESTILT,
        .natDexNum = NATIONAL_DEX_HARVESTILT,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Harvestilt,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Harvestilt,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Harvestilt,
        .shinyPalette = gMonShinyPalette_Harvestilt,
        .iconSprite = gMonIcon_Harvestilt,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Harvestilt)
        .levelUpLearnset = sHarvestiltLevelUpLearnset,
        .teachableLearnset = sHarvestiltTeachableLearnset,
        .eggMoveLearnset = sHarvestiltEggMoveLearnset,
    },

    [SPECIES_KISKIDDO] = // "Kiskiddo"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_KEEN_EYE, ABILITY_FRISK, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Kiskiddo"),
        .cryId = CRY_KISKIDDO,
        .natDexNum = NATIONAL_DEX_KISKIDDO,
        .categoryName = _("Messenger"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "Strong and proud messengers of the bird\n"
            "Pokémon. They keep an eye on everything,\n"
            "follow the orders of Princadee and\n"
            "worship Sunperor."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Kiskiddo,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Kiskiddo,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Kiskiddo,
        .shinyPalette = gMonShinyPalette_Kiskiddo,
        .iconSprite = gMonIcon_Kiskiddo,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Kiskiddo)
        .evolutions = EVOLUTION({EVO_LEVEL, 18, SPECIES_PRINCADEE}),
        .levelUpLearnset = sKiskiddoLevelUpLearnset,
        .teachableLearnset = sKiskiddoTeachableLearnset,
        .eggMoveLearnset = sKiskiddoEggMoveLearnset,
    },

    [SPECIES_PRINCADEE] = // "Princadee"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_KEEN_EYE, ABILITY_INTIMIDATE, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Princadee"),
        .cryId = CRY_PRINCADEE,
        .natDexNum = NATIONAL_DEX_PRINCADEE,
        .categoryName = _("Crown Prince"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "The crown prince of the Kiskiddo tribes.\n"
            "An army of Kiskiddo stands ready to obey\n"
            "its every command. It is able to fight,\n"
            "but hardly ever does."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Princadee,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Princadee,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Princadee,
        .shinyPalette = gMonShinyPalette_Princadee,
        .iconSprite = gMonIcon_Princadee,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Princadee)
        .levelUpLearnset = sPrincadeeLevelUpLearnset,
        .teachableLearnset = sPrincadeeTeachableLearnset,
        .eggMoveLearnset = sPrincadeeEggMoveLearnset,
    },

    [SPECIES_SUNPEROR] = // "Sunperor"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_DROUGHT, ABILITY_NONE, ABILITY_NONE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Sunperor"),
        .cryId = CRY_SUNPEROR,
        .natDexNum = NATIONAL_DEX_SUNPEROR,
        .categoryName = _("Sun King"),
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(
            "It carries its own tail as a staff,\n"
            "calling forth flames and psychic power\n"
            "with it. The larger its crown, the\n"
            "higher its rank among all Sunperor."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Sunperor,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Sunperor,
        .backPicSize = MON_COORDS_SIZE(48, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Sunperor,
        .shinyPalette = gMonShinyPalette_Sunperor,
        .iconSprite = gMonIcon_Sunperor,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Sunperor)
        .levelUpLearnset = sSunperorLevelUpLearnset,
        .teachableLearnset = sSunperorTeachableLearnset,
        .eggMoveLearnset = sSunperorEggMoveLearnset,
    },

    [SPECIES_ZAPACHA] = // "Zapacha"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Zapacha"),
        .cryId = CRY_ZAPACHA,
        .natDexNum = NATIONAL_DEX_ZAPACHA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Zapacha,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Zapacha,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 13,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Zapacha,
        .shinyPalette = gMonShinyPalette_Zapacha,
        .iconSprite = gMonIcon_Zapacha,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Zapacha)
        .levelUpLearnset = sZapachaLevelUpLearnset,
        .teachableLearnset = sZapachaTeachableLearnset,
        .eggMoveLearnset = sZapachaEggMoveLearnset,
    },

    [SPECIES_HUMMLET] = // "Hummlet"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Hummlet"),
        .cryId = CRY_HUMMLET,
        .natDexNum = NATIONAL_DEX_HUMMLET,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hummlet,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hummlet,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hummlet,
        .shinyPalette = gMonShinyPalette_Hummlet,
        .iconSprite = gMonIcon_Hummlet,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Hummlet)
        .levelUpLearnset = sHummletLevelUpLearnset,
        .teachableLearnset = sHummletTeachableLearnset,
        .eggMoveLearnset = sHummletEggMoveLearnset,
    },

    [SPECIES_SOULIBRI] = // "Soulibri"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GHOST, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Soulibri"),
        .cryId = CRY_SOULIBRI,
        .natDexNum = NATIONAL_DEX_SOULIBRI,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Soulibri,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_WOBBLE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Soulibri,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Soulibri,
        .shinyPalette = gMonShinyPalette_Soulibri,
        .iconSprite = gMonIcon_Soulibri,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Soulibri)
        .levelUpLearnset = sSoulibriLevelUpLearnset,
        .teachableLearnset = sSoulibriTeachableLearnset,
        .eggMoveLearnset = sSoulibriEggMoveLearnset,
    },

    [SPECIES_PICAPAU] = // "Picapau"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Picapau"),
        .cryId = CRY_PICAPAU,
        .natDexNum = NATIONAL_DEX_PICAPAU,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Picapau,
        .frontPicSize = MON_COORDS_SIZE(40, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Picapau,
        .backPicSize = MON_COORDS_SIZE(48, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Picapau,
        .shinyPalette = gMonShinyPalette_Picapau,
        .iconSprite = gMonIcon_Picapau,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Picapau)
        .levelUpLearnset = sPicapauLevelUpLearnset,
        .teachableLearnset = sPicapauTeachableLearnset,
        .eggMoveLearnset = sPicapauEggMoveLearnset,
    },

    [SPECIES_PICARAIO] = // "Picaraio"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Picaraio"),
        .cryId = CRY_PICARAIO,
        .natDexNum = NATIONAL_DEX_PICARAIO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Picaraio,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Picaraio,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Picaraio,
        .shinyPalette = gMonShinyPalette_Picaraio,
        .iconSprite = gMonIcon_Picaraio,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Picaraio)
        .levelUpLearnset = sPicaraioLevelUpLearnset,
        .teachableLearnset = sPicaraioTeachableLearnset,
        .eggMoveLearnset = sPicaraioEggMoveLearnset,
    },

    [SPECIES_PUPOODLE] = // "Pupoodle"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Pupoodle"),
        .cryId = CRY_PUPOODLE,
        .natDexNum = NATIONAL_DEX_PUPOODLE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pupoodle,
        .frontPicSize = MON_COORDS_SIZE(40, 32),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pupoodle,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pupoodle,
        .shinyPalette = gMonShinyPalette_Pupoodle,
        .iconSprite = gMonIcon_Pupoodle,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Pupoodle)
        .levelUpLearnset = sPupoodleLevelUpLearnset,
        .teachableLearnset = sPupoodleTeachableLearnset,
        .eggMoveLearnset = sPupoodleEggMoveLearnset,
    },

    [SPECIES_PURRPILLAR] = // "Purrpillar"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Purrpillar"),
        .cryId = CRY_PURRPILLAR,
        .natDexNum = NATIONAL_DEX_PURRPILLAR,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Purrpillar,
        .frontPicSize = MON_COORDS_SIZE(56, 40),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Purrpillar,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Purrpillar,
        .shinyPalette = gMonShinyPalette_Purrpillar,
        .iconSprite = gMonIcon_Purrpillar,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Purrpillar)
        .levelUpLearnset = sPurrpillarLevelUpLearnset,
        .teachableLearnset = sPurrpillarTeachableLearnset,
        .eggMoveLearnset = sPurrpillarEggMoveLearnset,
    },

    [SPECIES_LANYMPH] = // "Lanymph"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Lanymph"),
        .cryId = CRY_LANYMPH,
        .natDexNum = NATIONAL_DEX_LANYMPH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Lanymph,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Lanymph,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Lanymph,
        .shinyPalette = gMonShinyPalette_Lanymph,
        .iconSprite = gMonIcon_Lanymph,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Lanymph)
        .levelUpLearnset = sLanymphLevelUpLearnset,
        .teachableLearnset = sLanymphTeachableLearnset,
        .eggMoveLearnset = sLanymphEggMoveLearnset,
    },

    [SPECIES_BOOTOO] = // "Bootoo"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GHOST, TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Bootoo"),
        .cryId = CRY_BOOTOO,
        .natDexNum = NATIONAL_DEX_BOOTOO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Bootoo,
        .frontPicSize = MON_COORDS_SIZE(32, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Bootoo,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Bootoo,
        .shinyPalette = gMonShinyPalette_Bootoo,
        .iconSprite = gMonIcon_Bootoo,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Bootoo)
        .levelUpLearnset = sBootooLevelUpLearnset,
        .teachableLearnset = sBootooTeachableLearnset,
        .eggMoveLearnset = sBootooEggMoveLearnset,
    },

    [SPECIES_GLOBSNAIL] = // "Globsnail"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Globsnail"),
        .cryId = CRY_GLOBSNAIL,
        .natDexNum = NATIONAL_DEX_GLOBSNAIL,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Globsnail,
        .frontPicSize = MON_COORDS_SIZE(48, 40),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Globsnail,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Globsnail,
        .shinyPalette = gMonShinyPalette_Globsnail,
        .iconSprite = gMonIcon_Globsnail,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Globsnail)
        .levelUpLearnset = sGlobsnailLevelUpLearnset,
        .teachableLearnset = sGlobsnailTeachableLearnset,
        .eggMoveLearnset = sGlobsnailEggMoveLearnset,
    },

    [SPECIES_CLIONICE] = // "Clionice"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Clionice"),
        .cryId = CRY_CLIONICE,
        .natDexNum = NATIONAL_DEX_CLIONICE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Clionice,
        .frontPicSize = MON_COORDS_SIZE(56, 40),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Clionice,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Clionice,
        .shinyPalette = gMonShinyPalette_Clionice,
        .iconSprite = gMonIcon_Clionice,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Clionice)
        .levelUpLearnset = sClioniceLevelUpLearnset,
        .teachableLearnset = sClioniceTeachableLearnset,
        .eggMoveLearnset = sClioniceEggMoveLearnset,
    },

    [SPECIES_CRYOMET] = // "Cryomet"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Cryomet"),
        .cryId = CRY_CRYOMET,
        .natDexNum = NATIONAL_DEX_CRYOMET,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Cryomet,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 5,
        .backPic = gMonBackPic_Cryomet,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Cryomet,
        .shinyPalette = gMonShinyPalette_Cryomet,
        .iconSprite = gMonIcon_Cryomet,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 9, SHADOW_SIZE_L)
        FOOTPRINT(Cryomet)
        .levelUpLearnset = sCryometLevelUpLearnset,
        .teachableLearnset = sCryometTeachableLearnset,
        .eggMoveLearnset = sCryometEggMoveLearnset,
    },

    [SPECIES_CHISELCUB] = // "Chiselcub"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Chiselcub"),
        .cryId = CRY_CHISELCUB,
        .natDexNum = NATIONAL_DEX_CHISELCUB,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Chiselcub,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Chiselcub,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Chiselcub,
        .shinyPalette = gMonShinyPalette_Chiselcub,
        .iconSprite = gMonIcon_Chiselcub,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Chiselcub)
        .levelUpLearnset = sChiselcubLevelUpLearnset,
        .teachableLearnset = sChiselcubTeachableLearnset,
        .eggMoveLearnset = sChiselcubEggMoveLearnset,
    },

    [SPECIES_MOSAGUAR] = // "Mosaguar"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Mosaguar"),
        .cryId = CRY_MOSAGUAR,
        .natDexNum = NATIONAL_DEX_MOSAGUAR,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Mosaguar,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Mosaguar,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Mosaguar,
        .shinyPalette = gMonShinyPalette_Mosaguar,
        .iconSprite = gMonIcon_Mosaguar,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Mosaguar)
        .levelUpLearnset = sMosaguarLevelUpLearnset,
        .teachableLearnset = sMosaguarTeachableLearnset,
        .eggMoveLearnset = sMosaguarEggMoveLearnset,
    },

    [SPECIES_GUMFISH] = // "Gumfish"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Gumfish"),
        .cryId = CRY_GUMFISH,
        .natDexNum = NATIONAL_DEX_GUMFISH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Gumfish,
        .frontPicSize = MON_COORDS_SIZE(56, 32),
        .frontPicYOffset = 9,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Gumfish,
        .backPicSize = MON_COORDS_SIZE(48, 32),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Gumfish,
        .shinyPalette = gMonShinyPalette_Gumfish,
        .iconSprite = gMonIcon_Gumfish,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Gumfish)
        .levelUpLearnset = sGumfishLevelUpLearnset,
        .teachableLearnset = sGumfishTeachableLearnset,
        .eggMoveLearnset = sGumfishEggMoveLearnset,
    },

    [SPECIES_BLOBBLE] = // "Blobble"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Blobble"),
        .cryId = CRY_BLOBBLE,
        .natDexNum = NATIONAL_DEX_BLOBBLE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Blobble,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Blobble,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Blobble,
        .shinyPalette = gMonShinyPalette_Blobble,
        .iconSprite = gMonIcon_Blobble,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Blobble)
        .levelUpLearnset = sBlobbleLevelUpLearnset,
        .teachableLearnset = sBlobbleTeachableLearnset,
        .eggMoveLearnset = sBlobbleEggMoveLearnset,
    },

    [SPECIES_SCRAPSTACK] = // "Scrapstack"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Scrapstack"),
        .cryId = CRY_SCRAPSTACK,
        .natDexNum = NATIONAL_DEX_SCRAPSTACK,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Scrapstack,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Scrapstack,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Scrapstack,
        .shinyPalette = gMonShinyPalette_Scrapstack,
        .iconSprite = gMonIcon_Scrapstack,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Scrapstack)
        .levelUpLearnset = sScrapstackLevelUpLearnset,
        .teachableLearnset = sScrapstackTeachableLearnset,
        .eggMoveLearnset = sScrapstackEggMoveLearnset,
    },

    [SPECIES_WAGOGOGON] = // "Wagogogon"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_GHOST),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Wagogogon"),
        .cryId = CRY_WAGOGOGON,
        .natDexNum = NATIONAL_DEX_WAGOGOGON,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Wagogogon,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Wagogogon,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Wagogogon,
        .shinyPalette = gMonShinyPalette_Wagogogon,
        .iconSprite = gMonIcon_Wagogogon,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Wagogogon)
        .levelUpLearnset = sWagogogonLevelUpLearnset,
        .teachableLearnset = sWagogogonTeachableLearnset,
        .eggMoveLearnset = sWagogogonEggMoveLearnset,
    },

    [SPECIES_HEXPRESS] = // "Hexpress"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_GHOST),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Hexpress"),
        .cryId = CRY_HEXPRESS,
        .natDexNum = NATIONAL_DEX_HEXPRESS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hexpress,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hexpress,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hexpress,
        .shinyPalette = gMonShinyPalette_Hexpress,
        .iconSprite = gMonIcon_Hexpress,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Hexpress)
        .levelUpLearnset = sHexpressLevelUpLearnset,
        .teachableLearnset = sHexpressTeachableLearnset,
        .eggMoveLearnset = sHexpressEggMoveLearnset,
    },

    [SPECIES_PITALING] = // "Pitaling"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_DRAGON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Pitaling"),
        .cryId = CRY_PITALING,
        .natDexNum = NATIONAL_DEX_PITALING,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pitaling,
        .frontPicSize = MON_COORDS_SIZE(32, 56),
        .frontPicYOffset = 8,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pitaling,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pitaling,
        .shinyPalette = gMonShinyPalette_Pitaling,
        .iconSprite = gMonIcon_Pitaling,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Pitaling)
        .levelUpLearnset = sPitalingLevelUpLearnset,
        .teachableLearnset = sPitalingTeachableLearnset,
        .eggMoveLearnset = sPitalingEggMoveLearnset,
    },

    [SPECIES_PITALEAP] = // "Pitaleap"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_DRAGON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Pitaleap"),
        .cryId = CRY_PITALEAP,
        .natDexNum = NATIONAL_DEX_PITALEAP,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pitaleap,
        .frontPicSize = MON_COORDS_SIZE(64, 40),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pitaleap,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pitaleap,
        .shinyPalette = gMonShinyPalette_Pitaleap,
        .iconSprite = gMonIcon_Pitaleap,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Pitaleap)
        .levelUpLearnset = sPitaleapLevelUpLearnset,
        .teachableLearnset = sPitaleapTeachableLearnset,
        .eggMoveLearnset = sPitaleapEggMoveLearnset,
    },

    [SPECIES_PITAREX] = // "Pitarex"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_DRAGON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Pitarex"),
        .cryId = CRY_PITAREX,
        .natDexNum = NATIONAL_DEX_PITAREX,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pitarex,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pitarex,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pitarex,
        .shinyPalette = gMonShinyPalette_Pitarex,
        .iconSprite = gMonIcon_Pitarex,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Pitarex)
        .levelUpLearnset = sPitarexLevelUpLearnset,
        .teachableLearnset = sPitarexTeachableLearnset,
        .eggMoveLearnset = sPitarexEggMoveLearnset,
    },

    [SPECIES_AXOLAUNCH] = // "Axolaunch"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PURPLE,
        .speciesName = _("Axolaunch"),
        .cryId = CRY_AXOLAUNCH,
        .natDexNum = NATIONAL_DEX_AXOLAUNCH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Axolaunch,
        .frontPicSize = MON_COORDS_SIZE(40, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Axolaunch,
        .backPicSize = MON_COORDS_SIZE(48, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Axolaunch,
        .shinyPalette = gMonShinyPalette_Axolaunch,
        .iconSprite = gMonIcon_Axolaunch,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_S)
        FOOTPRINT(Axolaunch)
        .levelUpLearnset = sAxolaunchLevelUpLearnset,
        .teachableLearnset = sAxolaunchTeachableLearnset,
        .eggMoveLearnset = sAxolaunchEggMoveLearnset,
    },

    [SPECIES_PYROWYRM] = // "Pyrowyrm"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Pyrowyrm"),
        .cryId = CRY_PYROWYRM,
        .natDexNum = NATIONAL_DEX_PYROWYRM,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pyrowyrm,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Pyrowyrm,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pyrowyrm,
        .shinyPalette = gMonShinyPalette_Pyrowyrm,
        .iconSprite = gMonIcon_Pyrowyrm,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Pyrowyrm)
        .levelUpLearnset = sPyrowyrmLevelUpLearnset,
        .teachableLearnset = sPyrowyrmTeachableLearnset,
        .eggMoveLearnset = sPyrowyrmEggMoveLearnset,
    },

    [SPECIES_SIPMATE] = // "Sipmate"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_WATER),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Sipmate"),
        .cryId = CRY_SIPMATE,
        .natDexNum = NATIONAL_DEX_SIPMATE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Sipmate,
        .frontPicSize = MON_COORDS_SIZE(40, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Sipmate,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Sipmate,
        .shinyPalette = gMonShinyPalette_Sipmate,
        .iconSprite = gMonIcon_Sipmate,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Sipmate)
        .levelUpLearnset = sSipmateLevelUpLearnset,
        .teachableLearnset = sSipmateTeachableLearnset,
        .eggMoveLearnset = sSipmateEggMoveLearnset,
    },

    [SPECIES_ROWMATE] = // "Rowmate"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_WATER),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Rowmate"),
        .cryId = CRY_ROWMATE,
        .natDexNum = NATIONAL_DEX_ROWMATE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Rowmate,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Rowmate,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Rowmate,
        .shinyPalette = gMonShinyPalette_Rowmate,
        .iconSprite = gMonIcon_Rowmate,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Rowmate)
        .levelUpLearnset = sRowmateLevelUpLearnset,
        .teachableLearnset = sRowmateTeachableLearnset,
        .eggMoveLearnset = sRowmateEggMoveLearnset,
    },

    [SPECIES_FLYTRON] = // "Flytron"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Flytron"),
        .cryId = CRY_FLYTRON,
        .natDexNum = NATIONAL_DEX_FLYTRON,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Flytron,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Flytron,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Flytron,
        .shinyPalette = gMonShinyPalette_Flytron,
        .iconSprite = gMonIcon_Flytron,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Flytron)
        .levelUpLearnset = sFlytronLevelUpLearnset,
        .teachableLearnset = sFlytronTeachableLearnset,
        .eggMoveLearnset = sFlytronEggMoveLearnset,
    },

    [SPECIES_BUZZQUITO] = // "Buzzquito"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_POISON, TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Buzzquito"),
        .cryId = CRY_BUZZQUITO,
        .natDexNum = NATIONAL_DEX_BUZZQUITO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Buzzquito,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Buzzquito,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Buzzquito,
        .shinyPalette = gMonShinyPalette_Buzzquito,
        .iconSprite = gMonIcon_Buzzquito,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_M)
        FOOTPRINT(Buzzquito)
        .levelUpLearnset = sBuzzquitoLevelUpLearnset,
        .teachableLearnset = sBuzzquitoTeachableLearnset,
        .eggMoveLearnset = sBuzzquitoEggMoveLearnset,
    },

    [SPECIES_IMPYRE] = // "Impyre"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Impyre"),
        .cryId = CRY_IMPYRE,
        .natDexNum = NATIONAL_DEX_IMPYRE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Impyre,
        .frontPicSize = MON_COORDS_SIZE(40, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Impyre,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Impyre,
        .shinyPalette = gMonShinyPalette_Impyre,
        .iconSprite = gMonIcon_Impyre,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Impyre)
        .levelUpLearnset = sImpyreLevelUpLearnset,
        .teachableLearnset = sImpyreTeachableLearnset,
        .eggMoveLearnset = sImpyreEggMoveLearnset,
    },

    [SPECIES_BLASPHLAMOUS] = // "Blasphlamous"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Blasphlamous"),
        .cryId = CRY_BLASPHLAMOUS,
        .natDexNum = NATIONAL_DEX_BLASPHLAMOUS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Blasphlamous,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Blasphlamous,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Blasphlamous,
        .shinyPalette = gMonShinyPalette_Blasphlamous,
        .iconSprite = gMonIcon_Blasphlamous,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Blasphlamous)
        .levelUpLearnset = sBlasphlamousLevelUpLearnset,
        .teachableLearnset = sBlasphlamousTeachableLearnset,
        .eggMoveLearnset = sBlasphlamousEggMoveLearnset,
    },

    [SPECIES_GNOMINI] = // "Gnomini"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Gnomini"),
        .cryId = CRY_GNOMINI,
        .natDexNum = NATIONAL_DEX_GNOMINI,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Gnomini,
        .frontPicSize = MON_COORDS_SIZE(40, 48),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Gnomini,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Gnomini,
        .shinyPalette = gMonShinyPalette_Gnomini,
        .iconSprite = gMonIcon_Gnomini,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Gnomini)
        .levelUpLearnset = sGnominiLevelUpLearnset,
        .teachableLearnset = sGnominiTeachableLearnset,
        .eggMoveLearnset = sGnominiEggMoveLearnset,
    },

    [SPECIES_GNOMAD] = // "Gnomad"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Gnomad"),
        .cryId = CRY_GNOMAD,
        .natDexNum = NATIONAL_DEX_GNOMAD,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Gnomad,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Gnomad,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Gnomad,
        .shinyPalette = gMonShinyPalette_Gnomad,
        .iconSprite = gMonIcon_Gnomad,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Gnomad)
        .levelUpLearnset = sGnomadLevelUpLearnset,
        .teachableLearnset = sGnomadTeachableLearnset,
        .eggMoveLearnset = sGnomadEggMoveLearnset,
    },

    [SPECIES_GNOMETROTTER_ROCK] = // "Gnometrotter" (Rock)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY, TYPE_ROCK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Gnometrotter"),
        .cryId = CRY_GNOMETROTTER_ROCK,
        .natDexNum = NATIONAL_DEX_GNOMETROTTER,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_GnometrotterRock,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_GnometrotterRock,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_GnometrotterRock,
        .shinyPalette = gMonShinyPalette_GnometrotterRock,
        .iconSprite = gMonIcon_GnometrotterRock,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(GnometrotterRock)
        .levelUpLearnset = sGnometrotterRockLevelUpLearnset,
        .teachableLearnset = sGnometrotterRockTeachableLearnset,
        .eggMoveLearnset = sGnometrotterRockEggMoveLearnset,
    },

    [SPECIES_GNOMETROTTER_ICE] = // "Gnometrotter" (Ice)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY, TYPE_ICE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Gnometrotter"),
        .cryId = CRY_GNOMETROTTER_ROCK,
        .natDexNum = NATIONAL_DEX_GNOMETROTTER,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_GnometrotterIce,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_GnometrotterIce,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_GnometrotterIce,
        .shinyPalette = gMonShinyPalette_GnometrotterIce,
        .iconSprite = gMonIcon_GnometrotterIce,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(GnometrotterIce)
        .levelUpLearnset = sGnometrotterIceLevelUpLearnset,
        .teachableLearnset = sGnometrotterIceTeachableLearnset,
        .eggMoveLearnset = sGnometrotterIceEggMoveLearnset,
    },

    [SPECIES_GNOMETROTTER_GRASS] = // "Gnometrotter" (Grass)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY, TYPE_GRASS),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Gnometrotter"),
        .cryId = CRY_GNOMETROTTER_ROCK,
        .natDexNum = NATIONAL_DEX_GNOMETROTTER,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_GnometrotterGrass,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_GnometrotterGrass,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_GnometrotterGrass,
        .shinyPalette = gMonShinyPalette_GnometrotterGrass,
        .iconSprite = gMonIcon_GnometrotterGrass,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(GnometrotterGrass)
        .levelUpLearnset = sGnometrotterGrassLevelUpLearnset,
        .teachableLearnset = sGnometrotterGrassTeachableLearnset,
        .eggMoveLearnset = sGnometrotterGrassEggMoveLearnset,
    },

    [SPECIES_SPUTNOT] = // "Sputnot"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Sputnot"),
        .cryId = CRY_SPUTNOT,
        .natDexNum = NATIONAL_DEX_SPUTNOT,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Sputnot,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 9,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 10,
        .backPic = gMonBackPic_Sputnot,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Sputnot,
        .shinyPalette = gMonShinyPalette_Sputnot,
        .iconSprite = gMonIcon_Sputnot,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 14, SHADOW_SIZE_M)
        FOOTPRINT(Sputnot)
        .levelUpLearnset = sSputnotLevelUpLearnset,
        .teachableLearnset = sSputnotTeachableLearnset,
        .eggMoveLearnset = sSputnotEggMoveLearnset,
    },

    [SPECIES_ORBIWATCH] = // "Orbiwatch"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PURPLE,
        .speciesName = _("Orbiwatch"),
        .cryId = CRY_ORBIWATCH,
        .natDexNum = NATIONAL_DEX_ORBIWATCH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Orbiwatch,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 9,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Orbiwatch,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Orbiwatch,
        .shinyPalette = gMonShinyPalette_Orbiwatch,
        .iconSprite = gMonIcon_Orbiwatch,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Orbiwatch)
        .levelUpLearnset = sOrbiwatchLevelUpLearnset,
        .teachableLearnset = sOrbiwatchTeachableLearnset,
        .eggMoveLearnset = sOrbiwatchEggMoveLearnset,
    },

    [SPECIES_COSMODOME] = // "Cosmodome"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Cosmodome"),
        .cryId = CRY_COSMODOME,
        .natDexNum = NATIONAL_DEX_COSMODOME,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Cosmodome,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 8,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Cosmodome,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Cosmodome,
        .shinyPalette = gMonShinyPalette_Cosmodome,
        .iconSprite = gMonIcon_Cosmodome,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Cosmodome)
        .levelUpLearnset = sCosmodomeLevelUpLearnset,
        .teachableLearnset = sCosmodomeTeachableLearnset,
        .eggMoveLearnset = sCosmodomeEggMoveLearnset,
    },

    [SPECIES_STELLET] = // "Stellet"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DRAGON, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Stellet"),
        .cryId = CRY_STELLET,
        .natDexNum = NATIONAL_DEX_STELLET,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Stellet,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 7,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Stellet,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Stellet,
        .shinyPalette = gMonShinyPalette_Stellet,
        .iconSprite = gMonIcon_Stellet,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Stellet)
        .levelUpLearnset = sStelletLevelUpLearnset,
        .teachableLearnset = sStelletTeachableLearnset,
        .eggMoveLearnset = sStelletEggMoveLearnset,
    },

    [SPECIES_SUPERNYX] = // "Supernyx"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DRAGON, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PURPLE,
        .speciesName = _("Supernyx"),
        .cryId = CRY_SUPERNYX,
        .natDexNum = NATIONAL_DEX_SUPERNYX,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Supernyx,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Supernyx,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Supernyx,
        .shinyPalette = gMonShinyPalette_Supernyx,
        .iconSprite = gMonIcon_Supernyx,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Supernyx)
        .levelUpLearnset = sSupernyxLevelUpLearnset,
        .teachableLearnset = sSupernyxTeachableLearnset,
        .eggMoveLearnset = sSupernyxEggMoveLearnset,
    },

    [SPECIES_SINGULORD] = // "Singulord"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DRAGON, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Singulord"),
        .cryId = CRY_SINGULORD,
        .natDexNum = NATIONAL_DEX_SINGULORD,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Singulord,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Singulord,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Singulord,
        .shinyPalette = gMonShinyPalette_Singulord,
        .iconSprite = gMonIcon_Singulord,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Singulord)
        .levelUpLearnset = sSingulordLevelUpLearnset,
        .teachableLearnset = sSingulordTeachableLearnset,
        .eggMoveLearnset = sSingulordEggMoveLearnset,
    },

    [SPECIES_CAPYBARREL] = // "Capybarrel"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Capybarrel"),
        .cryId = CRY_CAPYBARREL,
        .natDexNum = NATIONAL_DEX_CAPYBARREL,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Capybarrel,
        .frontPicSize = MON_COORDS_SIZE(48, 40),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Capybarrel,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Capybarrel,
        .shinyPalette = gMonShinyPalette_Capybarrel,
        .iconSprite = gMonIcon_Capybarrel,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Capybarrel)
        .levelUpLearnset = sCapybarrelLevelUpLearnset,
        .teachableLearnset = sCapybarrelTeachableLearnset,
        .eggMoveLearnset = sCapybarrelEggMoveLearnset,
    },

    [SPECIES_CAPYKART] = // "Capykart"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Capykart"),
        .cryId = CRY_CAPYKART,
        .natDexNum = NATIONAL_DEX_CAPYKART,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Capykart,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Capykart,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Capykart,
        .shinyPalette = gMonShinyPalette_Capykart,
        .iconSprite = gMonIcon_Capykart,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Capykart)
        .levelUpLearnset = sCapykartLevelUpLearnset,
        .teachableLearnset = sCapykartTeachableLearnset,
        .eggMoveLearnset = sCapykartEggMoveLearnset,
    },

    [SPECIES_HUACASA] = // "Huacasa"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GHOST, TYPE_ROCK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Huacasa"),
        .cryId = CRY_HUACASA,
        .natDexNum = NATIONAL_DEX_HUACASA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Huacasa,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Huacasa,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Huacasa,
        .shinyPalette = gMonShinyPalette_Huacasa,
        .iconSprite = gMonIcon_Huacasa,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Huacasa)
        .levelUpLearnset = sHuacasaLevelUpLearnset,
        .teachableLearnset = sHuacasaTeachableLearnset,
        .eggMoveLearnset = sHuacasaEggMoveLearnset,
    },

    [SPECIES_HORNLET] = // "Hornlet"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Hornlet"),
        .cryId = CRY_HORNLET,
        .natDexNum = NATIONAL_DEX_HORNLET,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hornlet,
        .frontPicSize = MON_COORDS_SIZE(48, 56),
        .frontPicYOffset = 6,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hornlet,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hornlet,
        .shinyPalette = gMonShinyPalette_Hornlet,
        .iconSprite = gMonIcon_Hornlet,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Hornlet)
        .levelUpLearnset = sHornletLevelUpLearnset,
        .teachableLearnset = sHornletTeachableLearnset,
        .eggMoveLearnset = sHornletEggMoveLearnset,
    },

    [SPECIES_IMPALAR] = // "Impalar"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL, TYPE_STEEL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Impalar"),
        .cryId = CRY_IMPALAR,
        .natDexNum = NATIONAL_DEX_IMPALAR,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Impalar,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Impalar,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Impalar,
        .shinyPalette = gMonShinyPalette_Impalar,
        .iconSprite = gMonIcon_Impalar,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Impalar)
        .levelUpLearnset = sImpalarLevelUpLearnset,
        .teachableLearnset = sImpalarTeachableLearnset,
        .eggMoveLearnset = sImpalarEggMoveLearnset,
    },

    [SPECIES_KUDORO] = // "Kudoro"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_NORMAL, TYPE_STEEL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Kudoro"),
        .cryId = CRY_KUDORO,
        .natDexNum = NATIONAL_DEX_KUDORO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Kudoro,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Kudoro,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Kudoro,
        .shinyPalette = gMonShinyPalette_Kudoro,
        .iconSprite = gMonIcon_Kudoro,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Kudoro)
        .levelUpLearnset = sKudoroLevelUpLearnset,
        .teachableLearnset = sKudoroTeachableLearnset,
        .eggMoveLearnset = sKudoroEggMoveLearnset,
    },

    [SPECIES_MISSINGRAPH] = // "Missingraph."
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Missingraph."),
        .cryId = CRY_MISSINGRAPH,
        .natDexNum = NATIONAL_DEX_MISSINGRAPH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Missingraph,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 6,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SHAKE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Missingraph,
        .backPicSize = MON_COORDS_SIZE(56, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Missingraph,
        .shinyPalette = gMonShinyPalette_Missingraph,
        .iconSprite = gMonIcon_Missingraph,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Missingraph)
        .levelUpLearnset = sMissingraphLevelUpLearnset,
        .teachableLearnset = sMissingraphTeachableLearnset,
        .eggMoveLearnset = sMissingraphEggMoveLearnset,
    },

    [SPECIES_ERRORLOG] = // "Errorlog"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_BUG),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Errorlog"),
        .cryId = CRY_ERRORLOG,
        .natDexNum = NATIONAL_DEX_ERRORLOG,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Errorlog,
        .frontPicSize = MON_COORDS_SIZE(64, 40),
        .frontPicYOffset = 10,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE_H_SLIDE,
        .enemyMonElevation = 10,
        .backPic = gMonBackPic_Errorlog,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Errorlog,
        .shinyPalette = gMonShinyPalette_Errorlog,
        .iconSprite = gMonIcon_Errorlog,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 14, SHADOW_SIZE_L)
        FOOTPRINT(Errorlog)
        .levelUpLearnset = sErrorlogLevelUpLearnset,
        .teachableLearnset = sErrorlogTeachableLearnset,
        .eggMoveLearnset = sErrorlogEggMoveLearnset,
    },

    [SPECIES_MALHYDRA] = // "Malhydra"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_BUG),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Malhydra"),
        .cryId = CRY_MALHYDRA,
        .natDexNum = NATIONAL_DEX_MALHYDRA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Malhydra,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SHAKE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Malhydra,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Malhydra,
        .shinyPalette = gMonShinyPalette_Malhydra,
        .iconSprite = gMonIcon_Malhydra,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Malhydra)
        .levelUpLearnset = sMalhydraLevelUpLearnset,
        .teachableLearnset = sMalhydraTeachableLearnset,
        .eggMoveLearnset = sMalhydraEggMoveLearnset,
    },

    [SPECIES_GUARANEYE] = // "Guaraneye"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_GHOST),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Guaraneye"),
        .cryId = CRY_GUARANEYE,
        .natDexNum = NATIONAL_DEX_GUARANEYE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Guaraneye,
        .frontPicSize = MON_COORDS_SIZE(48, 40),
        .frontPicYOffset = 12,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Guaraneye,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Guaraneye,
        .shinyPalette = gMonShinyPalette_Guaraneye,
        .iconSprite = gMonIcon_Guaraneye,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Guaraneye)
        .levelUpLearnset = sGuaraneyeLevelUpLearnset,
        .teachableLearnset = sGuaraneyeTeachableLearnset,
        .eggMoveLearnset = sGuaraneyeEggMoveLearnset,
    },

    [SPECIES_GUARANGLE] = // "Guarangle"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_GHOST),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Guarangle"),
        .cryId = CRY_GUARANGLE,
        .natDexNum = NATIONAL_DEX_GUARANGLE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Guarangle,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 12,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Guarangle,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Guarangle,
        .shinyPalette = gMonShinyPalette_Guarangle,
        .iconSprite = gMonIcon_Guarangle,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Guarangle)
        .levelUpLearnset = sGuarangleLevelUpLearnset,
        .teachableLearnset = sGuarangleTeachableLearnset,
        .eggMoveLearnset = sGuarangleEggMoveLearnset,
    },

    [SPECIES_SLOSHIE] = // "Sloshie"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Sloshie"),
        .cryId = CRY_SLOSHIE,
        .natDexNum = NATIONAL_DEX_SLOSHIE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Sloshie,
        .frontPicSize = MON_COORDS_SIZE(32, 48),
        .frontPicYOffset = 11,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Sloshie,
        .backPicSize = MON_COORDS_SIZE(48, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Sloshie,
        .shinyPalette = gMonShinyPalette_Sloshie,
        .iconSprite = gMonIcon_Sloshie,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Sloshie)
        .levelUpLearnset = sSloshieLevelUpLearnset,
        .teachableLearnset = sSloshieTeachableLearnset,
        .eggMoveLearnset = sSloshieEggMoveLearnset,
    },

    [SPECIES_SAUNOWMAN] = // "Saunowman"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_FIRE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Saunowman"),
        .cryId = CRY_SAUNOWMAN,
        .natDexNum = NATIONAL_DEX_SAUNOWMAN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Saunowman,
        .frontPicSize = MON_COORDS_SIZE(48, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Saunowman,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Saunowman,
        .shinyPalette = gMonShinyPalette_Saunowman,
        .iconSprite = gMonIcon_Saunowman,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Saunowman)
        .levelUpLearnset = sSaunowmanLevelUpLearnset,
        .teachableLearnset = sSaunowmanTeachableLearnset,
        .eggMoveLearnset = sSaunowmanEggMoveLearnset,
    },

    [SPECIES_YETITOWEL] = // "Yetitowel"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_FIRE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Yetitowel"),
        .cryId = CRY_YETITOWEL,
        .natDexNum = NATIONAL_DEX_YETITOWEL,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Yetitowel,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Yetitowel,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Yetitowel,
        .shinyPalette = gMonShinyPalette_Yetitowel,
        .iconSprite = gMonIcon_Yetitowel,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Yetitowel)
        .levelUpLearnset = sYetitowelLevelUpLearnset,
        .teachableLearnset = sYetitowelTeachableLearnset,
        .eggMoveLearnset = sYetitowelEggMoveLearnset,
    },

    [SPECIES_STINKLING] = // "Stinkling"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_POISON, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Stinkling"),
        .cryId = CRY_STINKLING,
        .natDexNum = NATIONAL_DEX_STINKLING,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Stinkling,
        .frontPicSize = MON_COORDS_SIZE(40, 48),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Stinkling,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Stinkling,
        .shinyPalette = gMonShinyPalette_Stinkling,
        .iconSprite = gMonIcon_Stinkling,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Stinkling)
        .levelUpLearnset = sStinklingLevelUpLearnset,
        .teachableLearnset = sStinklingTeachableLearnset,
        .eggMoveLearnset = sStinklingEggMoveLearnset,
    },

    [SPECIES_HOATOXIN] = // "Hoatoxin"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_POISON, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Hoatoxin"),
        .cryId = CRY_HOATOXIN,
        .natDexNum = NATIONAL_DEX_HOATOXIN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hoatoxin,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hoatoxin,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hoatoxin,
        .shinyPalette = gMonShinyPalette_Hoatoxin,
        .iconSprite = gMonIcon_Hoatoxin,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Hoatoxin)
        .levelUpLearnset = sHoatoxinLevelUpLearnset,
        .teachableLearnset = sHoatoxinTeachableLearnset,
        .eggMoveLearnset = sHoatoxinEggMoveLearnset,
    },

    [SPECIES_GRAINGLASS] = // "Grainglass"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Grainglass"),
        .cryId = CRY_GRAINGLASS,
        .natDexNum = NATIONAL_DEX_GRAINGLASS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Grainglass,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Grainglass,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Grainglass,
        .shinyPalette = gMonShinyPalette_Grainglass,
        .iconSprite = gMonIcon_Grainglass,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Grainglass)
        .levelUpLearnset = sGrainglassLevelUpLearnset,
        .teachableLearnset = sGrainglassTeachableLearnset,
        .eggMoveLearnset = sGrainglassEggMoveLearnset,
    },

    [SPECIES_BRAINGLASS] = // "Brainglass"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Brainglass"),
        .cryId = CRY_BRAINGLASS,
        .natDexNum = NATIONAL_DEX_BRAINGLASS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Brainglass,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Brainglass,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Brainglass,
        .shinyPalette = gMonShinyPalette_Brainglass,
        .iconSprite = gMonIcon_Brainglass,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Brainglass)
        .levelUpLearnset = sBrainglassLevelUpLearnset,
        .teachableLearnset = sBrainglassTeachableLearnset,
        .eggMoveLearnset = sBrainglassEggMoveLearnset,
    },

    [SPECIES_MAINGLASS] = // "Mainglass"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Mainglass"),
        .cryId = CRY_MAINGLASS,
        .natDexNum = NATIONAL_DEX_MAINGLASS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Mainglass,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Mainglass,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Mainglass,
        .shinyPalette = gMonShinyPalette_Mainglass,
        .iconSprite = gMonIcon_Mainglass,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Mainglass)
        .levelUpLearnset = sMainglassLevelUpLearnset,
        .teachableLearnset = sMainglassTeachableLearnset,
        .eggMoveLearnset = sMainglassEggMoveLearnset,
    },

    [SPECIES_PECKLITH] = // "Pecklith"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Pecklith"),
        .cryId = CRY_PECKLITH,
        .natDexNum = NATIONAL_DEX_PECKLITH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pecklith,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pecklith,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Pecklith,
        .shinyPalette = gMonShinyPalette_Pecklith,
        .iconSprite = gMonIcon_Pecklith,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Pecklith)
        .levelUpLearnset = sPecklithLevelUpLearnset,
        .teachableLearnset = sPecklithTeachableLearnset,
        .eggMoveLearnset = sPecklithEggMoveLearnset,
    },

    [SPECIES_TERRORAXE] = // "Terroraxe"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Terroraxe"),
        .cryId = CRY_TERRORAXE,
        .natDexNum = NATIONAL_DEX_TERRORAXE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Terroraxe,
        .frontPicSize = MON_COORDS_SIZE(64, 40),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_BIG,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Terroraxe,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Terroraxe,
        .shinyPalette = gMonShinyPalette_Terroraxe,
        .iconSprite = gMonIcon_Terroraxe,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Terroraxe)
        .levelUpLearnset = sTerroraxeLevelUpLearnset,
        .teachableLearnset = sTerroraxeTeachableLearnset,
        .eggMoveLearnset = sTerroraxeEggMoveLearnset,
    },

    [SPECIES_GLYPTOT] = // "Glyptot"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Glyptot"),
        .cryId = CRY_GLYPTOT,
        .natDexNum = NATIONAL_DEX_GLYPTOT,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Glyptot,
        .frontPicSize = MON_COORDS_SIZE(56, 32),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Glyptot,
        .backPicSize = MON_COORDS_SIZE(64, 32),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Glyptot,
        .shinyPalette = gMonShinyPalette_Glyptot,
        .iconSprite = gMonIcon_Glyptot,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Glyptot)
        .levelUpLearnset = sGlyptotLevelUpLearnset,
        .teachableLearnset = sGlyptotTeachableLearnset,
        .eggMoveLearnset = sGlyptotEggMoveLearnset,
    },

    [SPECIES_GLYPTITAN] = // "Glyptitan"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Glyptitan"),
        .cryId = CRY_GLYPTITAN,
        .natDexNum = NATIONAL_DEX_GLYPTITAN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Glyptitan,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Glyptitan,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Glyptitan,
        .shinyPalette = gMonShinyPalette_Glyptitan,
        .iconSprite = gMonIcon_Glyptitan,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Glyptitan)
        .levelUpLearnset = sGlyptitanLevelUpLearnset,
        .teachableLearnset = sGlyptitanTeachableLearnset,
        .eggMoveLearnset = sGlyptitanEggMoveLearnset,
    },

    [SPECIES_HITMONGROOVE] = // "Hitmongroove" (Hitmontop)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIGHTING, TYPE_GROUND),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Hitmongroove"),
        .cryId = CRY_HITMONGROOVE,
        .natDexNum = NATIONAL_DEX_HITMONGROOVE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hitmongroove,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hitmongroove,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hitmongroove,
        .shinyPalette = gMonShinyPalette_Hitmongroove,
        .iconSprite = gMonIcon_Hitmongroove,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Hitmongroove)
        .levelUpLearnset = sHitmongrooveLevelUpLearnset,
        .teachableLearnset = sHitmongrooveTeachableLearnset,
        .eggMoveLearnset = sHitmongrooveEggMoveLearnset,
    },

    [SPECIES_KRASSAULT] = // "Krassault" (Octillery)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_STEEL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Krassault"),
        .cryId = CRY_KRASSAULT,
        .natDexNum = NATIONAL_DEX_KRASSAULT,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Krassault,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Krassault,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Krassault,
        .shinyPalette = gMonShinyPalette_Krassault,
        .iconSprite = gMonIcon_Krassault,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Krassault)
        .levelUpLearnset = sKrassaultLevelUpLearnset,
        .teachableLearnset = sKrassaultTeachableLearnset,
        .eggMoveLearnset = sKrassaultEggMoveLearnset,
    },

    [SPECIES_SHUPPETTO] = // "Shuppetto" (Banette)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GHOST, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Shuppetto"),
        .cryId = CRY_SHUPPETTO,
        .natDexNum = NATIONAL_DEX_SHUPPETTO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Shuppetto,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 6,
        .backPic = gMonBackPic_Shuppetto,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Shuppetto,
        .shinyPalette = gMonShinyPalette_Shuppetto,
        .iconSprite = gMonIcon_Shuppetto,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 10, SHADOW_SIZE_L)
        FOOTPRINT(Shuppetto)
        .levelUpLearnset = sShuppettoLevelUpLearnset,
        .teachableLearnset = sShuppettoTeachableLearnset,
        .eggMoveLearnset = sShuppettoEggMoveLearnset,
    },

    [SPECIES_SKINGUIN] = // "Skinguin" (Delibird)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_WATER),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Skinguin"),
        .cryId = CRY_SKINGUIN,
        .natDexNum = NATIONAL_DEX_SKINGUIN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Skinguin,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Skinguin,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Skinguin,
        .shinyPalette = gMonShinyPalette_Skinguin,
        .iconSprite = gMonIcon_Skinguin,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Skinguin)
        .levelUpLearnset = sSkinguinLevelUpLearnset,
        .teachableLearnset = sSkinguinTeachableLearnset,
        .eggMoveLearnset = sSkinguinEggMoveLearnset,
    },

    [SPECIES_DUNDRAGOON] = // "Dundragoon" (Dunsparce)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DRAGON, TYPE_NORMAL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Dundragoon"),
        .cryId = CRY_DUNDRAGOON,
        .natDexNum = NATIONAL_DEX_DUNDRAGOON,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Dundragoon,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Dundragoon,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Dundragoon,
        .shinyPalette = gMonShinyPalette_Dundragoon,
        .iconSprite = gMonIcon_Dundragoon,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Dundragoon)
        .levelUpLearnset = sDundragoonLevelUpLearnset,
        .teachableLearnset = sDundragoonTeachableLearnset,
        .eggMoveLearnset = sDundragoonEggMoveLearnset,
    },

    [SPECIES_ALPHYENA] = // "Alphyena" (Mightyena)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DARK, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Alphyena"),
        .cryId = CRY_ALPHYENA,
        .natDexNum = NATIONAL_DEX_ALPHYENA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Alphyena,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Alphyena,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Alphyena,
        .shinyPalette = gMonShinyPalette_Alphyena,
        .iconSprite = gMonIcon_Alphyena,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Alphyena)
        .levelUpLearnset = sAlphyenaLevelUpLearnset,
        .teachableLearnset = sAlphyenaTeachableLearnset,
        .eggMoveLearnset = sAlphyenaEggMoveLearnset,
    },

    [SPECIES_BIBUILDER] = // "Bibuilder" (Bibarel)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Bibuilder"),
        .cryId = CRY_BIBUILDER,
        .natDexNum = NATIONAL_DEX_BIBUILDER,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Bibuilder,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Bibuilder,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Bibuilder,
        .shinyPalette = gMonShinyPalette_Bibuilder,
        .iconSprite = gMonIcon_Bibuilder,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Bibuilder)
        .levelUpLearnset = sBibuilderLevelUpLearnset,
        .teachableLearnset = sBibuilderTeachableLearnset,
        .eggMoveLearnset = sBibuilderEggMoveLearnset,
    },

    [SPECIES_SUNOVA] = // "Sunova" (Sunflora)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Sunova"),
        .cryId = CRY_SUNOVA,
        .natDexNum = NATIONAL_DEX_SUNOVA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Sunova,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Sunova,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Sunova,
        .shinyPalette = gMonShinyPalette_Sunova,
        .iconSprite = gMonIcon_Sunova,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Sunova)
        .levelUpLearnset = sSunovaLevelUpLearnset,
        .teachableLearnset = sSunovaTeachableLearnset,
        .eggMoveLearnset = sSunovaEggMoveLearnset,
    },

    [SPECIES_KRICKESTRO] = // "Krickestro" (Kricketune)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Krickestro"),
        .cryId = CRY_KRICKESTRO,
        .natDexNum = NATIONAL_DEX_KRICKESTRO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Krickestro,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Krickestro,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Krickestro,
        .shinyPalette = gMonShinyPalette_Krickestro,
        .iconSprite = gMonIcon_Krickestro,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(Krickestro)
        .levelUpLearnset = sKrickestroLevelUpLearnset,
        .teachableLearnset = sKrickestroTeachableLearnset,
        .eggMoveLearnset = sKrickestroEggMoveLearnset,
    },

    [SPECIES_SOLCLIPSE] = // "Solclipse" (Solrock)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Solclipse"),
        .cryId = CRY_SOLCLIPSE,
        .natDexNum = NATIONAL_DEX_SOLCLIPSE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Solclipse,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Solclipse,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Solclipse,
        .shinyPalette = gMonShinyPalette_Solclipse,
        .iconSprite = gMonIcon_Solclipse,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Solclipse)
        .levelUpLearnset = sSolclipseLevelUpLearnset,
        .teachableLearnset = sSolclipseTeachableLearnset,
        .eggMoveLearnset = sSolclipseEggMoveLearnset,
    },

    [SPECIES_LUNACRIM] = // "Lunacrim" (Lunatone)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Lunacrim"),
        .cryId = CRY_LUNACRIM,
        .natDexNum = NATIONAL_DEX_LUNACRIM,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Lunacrim,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 7,
        .backPic = gMonBackPic_Lunacrim,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Lunacrim,
        .shinyPalette = gMonShinyPalette_Lunacrim,
        .iconSprite = gMonIcon_Lunacrim,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 11, SHADOW_SIZE_L)
        FOOTPRINT(Lunacrim)
        .levelUpLearnset = sLunacrimLevelUpLearnset,
        .teachableLearnset = sLunacrimTeachableLearnset,
        .eggMoveLearnset = sLunacrimEggMoveLearnset,
    },

    [SPECIES_VOLUGO] = // "Volugo" (Emolga)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Volugo"),
        .cryId = CRY_VOLUGO,
        .natDexNum = NATIONAL_DEX_VOLUGO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Volugo,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Volugo,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Volugo,
        .shinyPalette = gMonShinyPalette_Volugo,
        .iconSprite = gMonIcon_Volugo,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_M)
        FOOTPRINT(Volugo)
        .levelUpLearnset = sVolugoLevelUpLearnset,
        .teachableLearnset = sVolugoTeachableLearnset,
        .eggMoveLearnset = sVolugoEggMoveLearnset,
    },

    [SPECIES_BATANGO] = // "Batango" (Emolga)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Batango"),
        .cryId = CRY_BATANGO,
        .natDexNum = NATIONAL_DEX_BATANGO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Batango,
        .frontPicSize = MON_COORDS_SIZE(32, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Batango,
        .backPicSize = MON_COORDS_SIZE(40, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Batango,
        .shinyPalette = gMonShinyPalette_Batango,
        .iconSprite = gMonIcon_Batango,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_S)
        FOOTPRINT(Batango)
        .levelUpLearnset = sBatangoLevelUpLearnset,
        .teachableLearnset = sBatangoTeachableLearnset,
        .eggMoveLearnset = sBatangoEggMoveLearnset,
    },

    [SPECIES_LEDINAUT] = // "Ledinaut" (Ledian)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_BUG, TYPE_COSMIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Ledinaut"),
        .cryId = CRY_LEDINAUT,
        .natDexNum = NATIONAL_DEX_LEDINAUT,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Ledinaut,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Ledinaut,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Ledinaut,
        .shinyPalette = gMonShinyPalette_Ledinaut,
        .iconSprite = gMonIcon_Ledinaut,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Ledinaut)
        .levelUpLearnset = sLedinautLevelUpLearnset,
        .teachableLearnset = sLedinautTeachableLearnset,
        .eggMoveLearnset = sLedinautEggMoveLearnset,
    },

    [SPECIES_SILICOBRA_REGIONAL] = // "Silicobra" (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Silicobra"),
        .cryId = CRY_SILICOBRA,
        .natDexNum = NATIONAL_DEX_SILICOBRA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_SilicobraRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 12,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_SilicobraRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_SilicobraRegional,
        .shinyPalette = gMonShinyPalette_SilicobraRegional,
        .iconSprite = gMonIcon_SilicobraRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(SilicobraRegional)
        .levelUpLearnset = sSilicobraRegionalLevelUpLearnset,
        .teachableLearnset = sSilicobraRegionalTeachableLearnset,
        .eggMoveLearnset = sSilicobraRegionalEggMoveLearnset,
    },

    [SPECIES_SALTICONDA] = // "Salticonda"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_ELECTRIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Salticonda"),
        .cryId = CRY_SALTICONDA,
        .natDexNum = NATIONAL_DEX_SALTICONDA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Salticonda,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Salticonda,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Salticonda,
        .shinyPalette = gMonShinyPalette_Salticonda,
        .iconSprite = gMonIcon_Salticonda,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Salticonda)
        .levelUpLearnset = sSalticondaLevelUpLearnset,
        .teachableLearnset = sSalticondaTeachableLearnset,
        .eggMoveLearnset = sSalticondaEggMoveLearnset,
    },

    [SPECIES_ABRA_REGIONAL] = // Abra (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Abra"),
        .cryId = CRY_ABRA,
        .natDexNum = NATIONAL_DEX_ABRA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_AbraRegional,
        .frontPicSize = MON_COORDS_SIZE(48, 56),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_AbraRegional,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_AbraRegional,
        .shinyPalette = gMonShinyPalette_AbraRegional,
        .iconSprite = gMonIcon_AbraRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(AbraRegional)
        .levelUpLearnset = sAbraRegionalLevelUpLearnset,
        .teachableLearnset = sAbraRegionalTeachableLearnset,
        .eggMoveLearnset = sAbraRegionalEggMoveLearnset,
    },

    [SPECIES_KADABRA_REGIONAL] = // Kadabra (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DARK, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Kadabra"),
        .cryId = CRY_KADABRA,
        .natDexNum = NATIONAL_DEX_KADABRA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_KadabraRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_KadabraRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_KadabraRegional,
        .shinyPalette = gMonShinyPalette_KadabraRegional,
        .iconSprite = gMonIcon_KadabraRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(KadabraRegional)
        .levelUpLearnset = sKadabraRegionalLevelUpLearnset,
        .teachableLearnset = sKadabraRegionalTeachableLearnset,
        .eggMoveLearnset = sKadabraRegionalEggMoveLearnset,
    },

    [SPECIES_ALAKAZAM_REGIONAL] = // Alakazam (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DARK, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Alakazam"),
        .cryId = CRY_ALAKAZAM,
        .natDexNum = NATIONAL_DEX_ALAKAZAM,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_AlakazamRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_AlakazamRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_AlakazamRegional,
        .shinyPalette = gMonShinyPalette_AlakazamRegional,
        .iconSprite = gMonIcon_AlakazamRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(AlakazamRegional)
        .levelUpLearnset = sAlakazamRegionalLevelUpLearnset,
        .teachableLearnset = sAlakazamRegionalTeachableLearnset,
        .eggMoveLearnset = sAlakazamRegionalEggMoveLearnset,
    },

    [SPECIES_DUSTLY] = // "Dustly"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_COSMIC, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Dustly"),
        .cryId = CRY_DUSTLY,
        .natDexNum = NATIONAL_DEX_DUSTLY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Dustly,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 14,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 13,
        .backPic = gMonBackPic_Dustly,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Dustly,
        .shinyPalette = gMonShinyPalette_Dustly,
        .iconSprite = gMonIcon_Dustly,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 17, SHADOW_SIZE_M)
        FOOTPRINT(Dustly)
        .levelUpLearnset = sDustlyLevelUpLearnset,
        .teachableLearnset = sDustlyTeachableLearnset,
        .eggMoveLearnset = sDustlyEggMoveLearnset,
    },

    [SPECIES_HAUNTFLARE] = // "Hauntflare"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_COSMIC, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Hauntflare"),
        .cryId = CRY_HAUNTFLARE,
        .natDexNum = NATIONAL_DEX_HAUNTFLARE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Hauntflare,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Hauntflare,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Hauntflare,
        .shinyPalette = gMonShinyPalette_Hauntflare,
        .iconSprite = gMonIcon_Hauntflare,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_L)
        FOOTPRINT(Hauntflare)
        .levelUpLearnset = sHauntflareLevelUpLearnset,
        .teachableLearnset = sHauntflareTeachableLearnset,
        .eggMoveLearnset = sHauntflareEggMoveLearnset,
    },

    [SPECIES_GENGAS] = // "Gengas"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_COSMIC, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Gengas"),
        .cryId = CRY_GENGAS,
        .natDexNum = NATIONAL_DEX_GENGAS,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Gengas,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Gengas,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Gengas,
        .shinyPalette = gMonShinyPalette_Gengas,
        .iconSprite = gMonIcon_Gengas,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Gengas)
        .levelUpLearnset = sGengasLevelUpLearnset,
        .teachableLearnset = sGengasTeachableLearnset,
        .eggMoveLearnset = sGengasEggMoveLearnset,
    },

    [SPECIES_RUFFLET_REGIONAL] = // Rufflet (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Rufflet"),
        .cryId = CRY_RUFFLET,
        .natDexNum = NATIONAL_DEX_RUFFLET,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_RuffletRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 48),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_RuffletRegional,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_RuffletRegional,
        .shinyPalette = gMonShinyPalette_RuffletRegional,
        .iconSprite = gMonIcon_RuffletRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(RuffletRegional)
        .levelUpLearnset = sRuffletRegionalLevelUpLearnset,
        .teachableLearnset = sRuffletRegionalTeachableLearnset,
        .eggMoveLearnset = sRuffletRegionalEggMoveLearnset,
    },

    [SPECIES_HARPIARY] = // "Harpiary"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_STEEL, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Harpiary"),
        .cryId = CRY_HARPIARY,
        .natDexNum = NATIONAL_DEX_HARPIARY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Harpiary,
        .frontPicSize = MON_COORDS_SIZE(40, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Harpiary,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Harpiary,
        .shinyPalette = gMonShinyPalette_Harpiary,
        .iconSprite = gMonIcon_Harpiary,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(Harpiary)
        .levelUpLearnset = sHarpiaryLevelUpLearnset,
        .teachableLearnset = sHarpiaryTeachableLearnset,
        .eggMoveLearnset = sHarpiaryEggMoveLearnset,
    },

    [SPECIES_ODDISH_REGIONAL] = // Oddish (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_GRASS),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Oddish"),
        .cryId = CRY_ODDISH,
        .natDexNum = NATIONAL_DEX_ODDISH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_OddishRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 15,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_OddishRegional,
        .backPicSize = MON_COORDS_SIZE(48, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_OddishRegional,
        .shinyPalette = gMonShinyPalette_OddishRegional,
        .iconSprite = gMonIcon_OddishRegional,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(OddishRegional)
        .levelUpLearnset = sOddishRegionalLevelUpLearnset,
        .teachableLearnset = sOddishRegionalTeachableLearnset,
        .eggMoveLearnset = sOddishRegionalEggMoveLearnset,
    },

    [SPECIES_GLOOM_REGIONAL] = // Gloom (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_FIRE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Gloom"),
        .cryId = CRY_GLOOM,
        .natDexNum = NATIONAL_DEX_GLOOM,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_GloomRegional,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 11,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_GloomRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_GloomRegional,
        .shinyPalette = gMonShinyPalette_GloomRegional,
        .iconSprite = gMonIcon_GloomRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(GloomRegional)
        .levelUpLearnset = sGloomRegionalLevelUpLearnset,
        .teachableLearnset = sGloomRegionalTeachableLearnset,
        .eggMoveLearnset = sGloomRegionalEggMoveLearnset,
    },

    [SPECIES_VILEPLUME_REGIONAL] = // Vileplume (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_FIRE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Vileplume"),
        .cryId = CRY_VILEPLUME,
        .natDexNum = NATIONAL_DEX_VILEPLUME,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_VileplumeRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_VileplumeRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_VileplumeRegional,
        .shinyPalette = gMonShinyPalette_VileplumeRegional,
        .iconSprite = gMonIcon_VileplumeRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(VileplumeRegional)
        .levelUpLearnset = sVileplumeRegionalLevelUpLearnset,
        .teachableLearnset = sVileplumeRegionalTeachableLearnset,
        .eggMoveLearnset = sVileplumeRegionalEggMoveLearnset,
    },

    [SPECIES_BALTOY_REGIONAL] = // Baltoy (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Baltoy"),
        .cryId = CRY_BALTOY,
        .natDexNum = NATIONAL_DEX_BALTOY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_BaltoyRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_BaltoyRegional,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_BaltoyRegional,
        .shinyPalette = gMonShinyPalette_BaltoyRegional,
        .iconSprite = gMonIcon_BaltoyRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_S)
        FOOTPRINT(BaltoyRegional)
        .levelUpLearnset = sBaltoyRegionalLevelUpLearnset,
        .teachableLearnset = sBaltoyRegionalTeachableLearnset,
        .eggMoveLearnset = sBaltoyRegionalEggMoveLearnset,
    },

    [SPECIES_CLAYDOL_REGIONAL] = // Claydol (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ROCK, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Claydol"),
        .cryId = CRY_CLAYDOL,
        .natDexNum = NATIONAL_DEX_CLAYDOL,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_ClaydolRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_ClaydolRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_ClaydolRegional,
        .shinyPalette = gMonShinyPalette_ClaydolRegional,
        .iconSprite = gMonIcon_ClaydolRegional,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(ClaydolRegional)
        .levelUpLearnset = sClaydolRegionalLevelUpLearnset,
        .teachableLearnset = sClaydolRegionalTeachableLearnset,
        .eggMoveLearnset = sClaydolRegionalEggMoveLearnset,
    },

    [SPECIES_SWABLU_REGIONAL] = // Swablu (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Swablu"),
        .cryId = CRY_SWABLU,
        .natDexNum = NATIONAL_DEX_SWABLU,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_SwabluRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 40),
        .frontPicYOffset = 14,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 12,
        .backPic = gMonBackPic_SwabluRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_SwabluRegional,
        .shinyPalette = gMonShinyPalette_SwabluRegional,
        .iconSprite = gMonIcon_SwabluRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 16, SHADOW_SIZE_S)
        FOOTPRINT(SwabluRegional)
        .levelUpLearnset = sSwabluRegionalLevelUpLearnset,
        .teachableLearnset = sSwabluRegionalTeachableLearnset,
        .eggMoveLearnset = sSwabluRegionalEggMoveLearnset,
    },

    [SPECIES_ALTARIA_REGIONAL] = // Altaria (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_DRAGON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Altaria"),
        .cryId = CRY_ALTARIA,
        .natDexNum = NATIONAL_DEX_ALTARIA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_AltariaRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 6,
        .backPic = gMonBackPic_AltariaRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_AltariaRegional,
        .shinyPalette = gMonShinyPalette_AltariaRegional,
        .iconSprite = gMonIcon_AltariaRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 10, SHADOW_SIZE_L)
        FOOTPRINT(AltariaRegional)
        .levelUpLearnset = sAltariaRegionalLevelUpLearnset,
        .teachableLearnset = sAltariaRegionalTeachableLearnset,
        .eggMoveLearnset = sAltariaRegionalEggMoveLearnset,
    },

    [SPECIES_ORICORIO_CUMBIA] = // Oricorio (cumbia)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Oricorio"),
        .cryId = CRY_ORICORIO_BAILE,
        .natDexNum = NATIONAL_DEX_ORICORIO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_OricorioCumbia,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_OricorioCumbia,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_OricorioCumbia,
        .shinyPalette = gMonShinyPalette_OricorioCumbia,
        .iconSprite = gMonIcon_OricorioCumbia,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(OricorioCumbia)
        .levelUpLearnset = sOricorioCumbiaLevelUpLearnset,
        .teachableLearnset = sOricorioCumbiaTeachableLearnset,
        .eggMoveLearnset = sOricorioCumbiaEggMoveLearnset,
    },

    [SPECIES_ORICORIO_TANGO] = // Oricorio (tango)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_DARK, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Oricorio"),
        .cryId = CRY_ORICORIO_BAILE,
        .natDexNum = NATIONAL_DEX_ORICORIO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_OricorioTango,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_OricorioTango,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_OricorioTango,
        .shinyPalette = gMonShinyPalette_OricorioTango,
        .iconSprite = gMonIcon_OricorioTango,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(OricorioTango)
        .levelUpLearnset = sOricorioTangoLevelUpLearnset,
        .teachableLearnset = sOricorioTangoTeachableLearnset,
        .eggMoveLearnset = sOricorioTangoEggMoveLearnset,
    },

    [SPECIES_ORICORIO_SAMBA] = // Oricorio (samba)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_FLYING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Oricorio"),
        .cryId = CRY_ORICORIO_BAILE,
        .natDexNum = NATIONAL_DEX_ORICORIO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_OricorioSamba,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_OricorioSamba,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_OricorioSamba,
        .shinyPalette = gMonShinyPalette_OricorioSamba,
        .iconSprite = gMonIcon_OricorioSamba,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(OricorioSamba)
        .levelUpLearnset = sOricorioSambaLevelUpLearnset,
        .teachableLearnset = sOricorioSambaTeachableLearnset,
        .eggMoveLearnset = sOricorioSambaEggMoveLearnset,
    },

    [SPECIES_PINCURCHIN_REGIONAL] = // Pincurchin (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_POISON, TYPE_ROCK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Pincurchin"),
        .cryId = CRY_PINCURCHIN,
        .natDexNum = NATIONAL_DEX_PINCURCHIN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_PincurchinRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_PincurchinRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_PincurchinRegional,
        .shinyPalette = gMonShinyPalette_PincurchinRegional,
        .iconSprite = gMonIcon_PincurchinRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(PincurchinRegional)
        .levelUpLearnset = sPincurchinRegionalLevelUpLearnset,
        .teachableLearnset = sPincurchinRegionalTeachableLearnset,
        .eggMoveLearnset = sPincurchinRegionalEggMoveLearnset,
    },

    [SPECIES_STARYU_REGIONAL] = // Staryu (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Staryu"),
        .cryId = CRY_STARYU,
        .natDexNum = NATIONAL_DEX_STARYU,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_StaryuRegional,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 10,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_StaryuRegional,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_StaryuRegional,
        .shinyPalette = gMonShinyPalette_StaryuRegional,
        .iconSprite = gMonIcon_StaryuRegional,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(StaryuRegional)
        .levelUpLearnset = sStaryuRegionalLevelUpLearnset,
        .teachableLearnset = sStaryuRegionalTeachableLearnset,
        .eggMoveLearnset = sStaryuRegionalEggMoveLearnset,
    },

    [SPECIES_STARMIE_REGIONAL] = // Starmie (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Starmie"),
        .cryId = CRY_STARMIE,
        .natDexNum = NATIONAL_DEX_STARMIE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_StarmieRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 8,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_StarmieRegional,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_StarmieRegional,
        .shinyPalette = gMonShinyPalette_StarmieRegional,
        .iconSprite = gMonIcon_StarmieRegional,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(StarmieRegional)
        .levelUpLearnset = sStarmieRegionalLevelUpLearnset,
        .teachableLearnset = sStarmieRegionalTeachableLearnset,
        .eggMoveLearnset = sStarmieRegionalEggMoveLearnset,
    },

    [SPECIES_LOTAD_GAUCHO] = // Lotad (gaucho)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Lotad"),
        .cryId = CRY_LOTAD,
        .natDexNum = NATIONAL_DEX_LOTAD,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_LotadGaucho,
        .frontPicSize = MON_COORDS_SIZE(48, 48),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_LotadGaucho,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_LotadGaucho,
        .shinyPalette = gMonShinyPalette_LotadGaucho,
        .iconSprite = gMonIcon_LotadGaucho,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(LotadGaucho)
        .levelUpLearnset = sLotadGauchoLevelUpLearnset,
        .teachableLearnset = sLotadGauchoTeachableLearnset,
        .eggMoveLearnset = sLotadGauchoEggMoveLearnset,
    },

    [SPECIES_LOMBRE_GAUCHO] = // Lombre (gaucho)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Lombre"),
        .cryId = CRY_LOMBRE,
        .natDexNum = NATIONAL_DEX_LOMBRE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_LombreGaucho,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 10),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 10),
            ANIMCMD_FRAME(0, 1),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_LombreGaucho,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_LombreGaucho,
        .shinyPalette = gMonShinyPalette_LombreGaucho,
        .iconSprite = gMonIcon_LombreGaucho,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(LombreGaucho)
        .levelUpLearnset = sLombreGauchoLevelUpLearnset,
        .teachableLearnset = sLombreGauchoTeachableLearnset,
        .eggMoveLearnset = sLombreGauchoEggMoveLearnset,
    },

    [SPECIES_LUDICOLO_GAUCHO] = // Ludicolo (gaucho)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_FIGHTING),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Ludicolo"),
        .cryId = CRY_LUDICOLO,
        .natDexNum = NATIONAL_DEX_LUDICOLO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_LudicoloGaucho,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_LudicoloGaucho,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_LudicoloGaucho,
        .shinyPalette = gMonShinyPalette_LudicoloGaucho,
        .iconSprite = gMonIcon_LudicoloGaucho,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(LudicoloGaucho)
        .levelUpLearnset = sLudicoloGauchoLevelUpLearnset,
        .teachableLearnset = sLudicoloGauchoTeachableLearnset,
        .eggMoveLearnset = sLudicoloGauchoEggMoveLearnset,
    },

    [SPECIES_MR_MIME_REGIONAL] = // Mr. Mime (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIGHTING, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_PINK,
        .speciesName = _("Mr. Mime"),
        .cryId = CRY_MR_MIME,
        .natDexNum = NATIONAL_DEX_MR_MIME,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_MrMimeRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_MrMimeRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_MrMimeRegional,
        .shinyPalette = gMonShinyPalette_MrMimeRegional,
        .iconSprite = gMonIcon_MrMimeRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(MrMimeRegional)
        .levelUpLearnset = sMrMimeRegionalLevelUpLearnset,
        .teachableLearnset = sMrMimeRegionalTeachableLearnset,
        .eggMoveLearnset = sMrMimeRegionalEggMoveLearnset,
    },

    [SPECIES_MR_PRIME] = // "Mr. Prime"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIGHTING, TYPE_PSYCHIC),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Mr. Prime"),
        .cryId = CRY_MR_PRIME,
        .natDexNum = NATIONAL_DEX_MR_PRIME,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_MrPrime,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_MrPrime,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_MrPrime,
        .shinyPalette = gMonShinyPalette_MrPrime,
        .iconSprite = gMonIcon_MrPrime,
        .iconPalIndex = 1,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(MrPrime)
        .levelUpLearnset = sMrPrimeLevelUpLearnset,
        .teachableLearnset = sMrPrimeTeachableLearnset,
        .eggMoveLearnset = sMrPrimeEggMoveLearnset,
    },

    [SPECIES_JYNX_REGIONAL] = // Jynx (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FAIRY, TYPE_DARK),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Jynx"),
        .cryId = CRY_JYNX,
        .natDexNum = NATIONAL_DEX_JYNX,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_JynxRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_JynxRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_JynxRegional,
        .shinyPalette = gMonShinyPalette_JynxRegional,
        .iconSprite = gMonIcon_JynxRegional,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(JynxRegional)
        .levelUpLearnset = sJynxRegionalLevelUpLearnset,
        .teachableLearnset = sJynxRegionalTeachableLearnset,
        .eggMoveLearnset = sJynxRegionalEggMoveLearnset,
    },

    [SPECIES_POLIWAG_REGIONAL] = // Poliwag (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Poliwag"),
        .cryId = CRY_POLIWAG,
        .natDexNum = NATIONAL_DEX_POLIWAG,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_PoliwagRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_PoliwagRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_PoliwagRegional,
        .shinyPalette = gMonShinyPalette_PoliwagRegional,
        .iconSprite = gMonIcon_PoliwagRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(PoliwagRegional)
        .levelUpLearnset = sPoliwagRegionalLevelUpLearnset,
        .teachableLearnset = sPoliwagRegionalTeachableLearnset,
        .eggMoveLearnset = sPoliwagRegionalEggMoveLearnset,
    },

    [SPECIES_POLIWHIRL_REGIONAL] = // Poliwhirl (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Poliwhirl"),
        .cryId = CRY_POLIWHIRL,
        .natDexNum = NATIONAL_DEX_POLIWHIRL,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_PoliwhirlRegional,
        .frontPicSize = MON_COORDS_SIZE(56, 48),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_PoliwhirlRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_PoliwhirlRegional,
        .shinyPalette = gMonShinyPalette_PoliwhirlRegional,
        .iconSprite = gMonIcon_PoliwhirlRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_M)
        FOOTPRINT(PoliwhirlRegional)
        .levelUpLearnset = sPoliwhirlRegionalLevelUpLearnset,
        .teachableLearnset = sPoliwhirlRegionalTeachableLearnset,
        .eggMoveLearnset = sPoliwhirlRegionalEggMoveLearnset,
    },

    [SPECIES_POLIWRATH_REGIONAL] = // Poliwrath (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE, TYPE_POISON),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Poliwrath"),
        .cryId = CRY_POLIWRATH,
        .natDexNum = NATIONAL_DEX_POLIWRATH,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_PoliwrathRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_PoliwrathRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_PoliwrathRegional,
        .shinyPalette = gMonShinyPalette_PoliwrathRegional,
        .iconSprite = gMonIcon_PoliwrathRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(PoliwrathRegional)
        .levelUpLearnset = sPoliwrathRegionalLevelUpLearnset,
        .teachableLearnset = sPoliwrathRegionalTeachableLearnset,
        .eggMoveLearnset = sPoliwrathRegionalEggMoveLearnset,
    },

    [SPECIES_HITMONLEE_REGIONAL] = // Hitmonlee (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Hitmonlee"),
        .cryId = CRY_HITMONLEE,
        .natDexNum = NATIONAL_DEX_HITMONLEE,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_HitmonleeRegional,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_HitmonleeRegional,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_HitmonleeRegional,
        .shinyPalette = gMonShinyPalette_HitmonleeRegional,
        .iconSprite = gMonIcon_HitmonleeRegional,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(HitmonleeRegional)
        .levelUpLearnset = sHitmonleeRegionalLevelUpLearnset,
        .teachableLearnset = sHitmonleeRegionalTeachableLearnset,
        .eggMoveLearnset = sHitmonleeRegionalEggMoveLearnset,
    },

    [SPECIES_HITMONCHAN_REGIONAL] = // Hitmonchan (regional)
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ICE),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Hitmonchan"),
        .cryId = CRY_HITMONCHAN,
        .natDexNum = NATIONAL_DEX_HITMONCHAN,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_HitmonchanRegional,
        .frontPicSize = MON_COORDS_SIZE(40, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 36),
            ANIMCMD_FRAME(0, 1),
        ),
        .frontAnimId = ANIM_FU_SHORYUKEN,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_HitmonchanRegional,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_HitmonchanRegional,
        .shinyPalette = gMonShinyPalette_HitmonchanRegional,
        .iconSprite = gMonIcon_HitmonchanRegional,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_S)
        FOOTPRINT(HitmonchanRegional)
        .levelUpLearnset = sHitmonchanRegionalLevelUpLearnset,
        .teachableLearnset = sHitmonchanRegionalTeachableLearnset,
        .eggMoveLearnset = sHitmonchanRegionalEggMoveLearnset,
    },

    [SPECIES_ROTOM_DJ] = // "DJ Rotom"
    {
        .baseHP        = 60, // VOORLOPIG
        .baseAttack    = 60, // VOORLOPIG
        .baseDefense   = 60, // VOORLOPIG
        .baseSpeed     = 60, // VOORLOPIG
        .baseSpAttack  = 60, // VOORLOPIG
        .baseSpDefense = 60, // VOORLOPIG
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_STEEL),
        .catchRate = 45, // VOORLOPIG
        .expYield = 100, // VOORLOPIG
        .evYield_HP = 1, // VOORLOPIG
        .genderRatio = PERCENT_FEMALE(50), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Rotom"),
        .cryId = CRY_ROTOM,
        .natDexNum = NATIONAL_DEX_ROTOM,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_RotomDj,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_RotomDj,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_RotomDj,
        .shinyPalette = gMonShinyPalette_RotomDj,
        .iconSprite = gMonIcon_RotomDj,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(RotomDj)
        .levelUpLearnset = sRotomDjLevelUpLearnset,
        .teachableLearnset = sRotomDjTeachableLearnset,
        .eggMoveLearnset = sRotomDjEggMoveLearnset,
    },

    [SPECIES_REGIAQUA] = // "Regiaqua"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Regiaqua"),
        .cryId = CRY_REGIAQUA,
        .natDexNum = NATIONAL_DEX_REGIAQUA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Regiaqua,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 1),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Regiaqua,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Regiaqua,
        .shinyPalette = gMonShinyPalette_Regiaqua,
        .iconSprite = gMonIcon_Regiaqua,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Regiaqua)
        .isSubLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sRegiaquaLevelUpLearnset,
        .teachableLearnset = sRegiaquaTeachableLearnset,
        .eggMoveLearnset = sRegiaquaEggMoveLearnset,
    },

    [SPECIES_REGICOSMO] = // "Regicosmo"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_COSMIC),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Regicosmo"),
        .cryId = CRY_REGICOSMO,
        .natDexNum = NATIONAL_DEX_REGICOSMO,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Regicosmo,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FU_REGICOSMO,
        .enemyMonElevation = 6,
        .backPic = gMonBackPic_Regicosmo,
        .backPicSize = MON_COORDS_SIZE(64, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Regicosmo,
        .shinyPalette = gMonShinyPalette_Regicosmo,
        .iconSprite = gMonIcon_Regicosmo,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 10, SHADOW_SIZE_L)
        FOOTPRINT(Regicosmo)
        .isSubLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sRegicosmoLevelUpLearnset,
        .teachableLearnset = sRegicosmoTeachableLearnset,
        .eggMoveLearnset = sRegicosmoEggMoveLearnset,
    },

    [SPECIES_KUNTURAY] = // "Kunturay"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIRE, TYPE_FLYING),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Kunturay"),
        .cryId = CRY_KUNTURAY,
        .natDexNum = NATIONAL_DEX_KUNTURAY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Kunturay,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FU_KUNTURAY,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Kunturay,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_FU_KUNTURAY,
        .palette = gMonPalette_Kunturay,
        .shinyPalette = gMonShinyPalette_Kunturay,
        .iconSprite = gMonIcon_Kunturay,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 8, SHADOW_SIZE_L)
        FOOTPRINT(Kunturay)
        .isRestrictedLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sKunturayLevelUpLearnset,
        .teachableLearnset = sKunturayTeachableLearnset,
        .eggMoveLearnset = sKunturayEggMoveLearnset,
    },

    [SPECIES_PUMAKAY] = // "Pumakay"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_GRASS, TYPE_PSYCHIC),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Pumakay"),
        .cryId = CRY_PUMAKAY,
        .natDexNum = NATIONAL_DEX_PUMAKAY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pumakay,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FU_PUMAKAY,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pumakay,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_FU_PUMAKAY,
        .palette = gMonPalette_Pumakay,
        .shinyPalette = gMonShinyPalette_Pumakay,
        .iconSprite = gMonIcon_Pumakay,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Pumakay)
        .isRestrictedLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sPumakayLevelUpLearnset,
        .teachableLearnset = sPumakayTeachableLearnset,
        .eggMoveLearnset = sPumakayEggMoveLearnset,
    },

    [SPECIES_YAKURAY] = // "Yakuray"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_WATER, TYPE_GHOST),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Yakuray"),
        .cryId = CRY_YAKURAY,
        .natDexNum = NATIONAL_DEX_YAKURAY,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Yakuray,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FU_YAKURAY,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Yakuray,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_FU_YAKURAY,
        .palette = gMonPalette_Yakuray,
        .shinyPalette = gMonShinyPalette_Yakuray,
        .iconSprite = gMonIcon_Yakuray,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Yakuray)
        .isRestrictedLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sYakurayLevelUpLearnset,
        .teachableLearnset = sYakurayTeachableLearnset,
        .eggMoveLearnset = sYakurayEggMoveLearnset,
    },

    [SPECIES_MAMALLPA] = // "Mamallpa"
    {
        .baseHP        = 90, // VOORLOPIG
        .baseAttack    = 90, // VOORLOPIG
        .baseDefense   = 90, // VOORLOPIG
        .baseSpeed     = 90, // VOORLOPIG
        .baseSpAttack  = 90, // VOORLOPIG
        .baseSpDefense = 90, // VOORLOPIG
        .types = MON_TYPES(TYPE_GROUND, TYPE_FAIRY),
        .catchRate = 3, // VOORLOPIG
        .expYield = 270, // VOORLOPIG
        .evYield_HP = 3, // VOORLOPIG
        .genderRatio = MON_GENDERLESS, // VOORLOPIG
        .eggCycles = 120,
        .friendship = 0,
        .growthRate = GROWTH_SLOW, // VOORLOPIG
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED), // VOORLOPIG
        .abilities = { ABILITY_BALL_FETCH, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Mamallpa"),
        .cryId = CRY_MAMALLPA,
        .natDexNum = NATIONAL_DEX_MAMALLPA,
        .categoryName = _("Unknown"), // VOORLOPIG
        .height = 10, // VOORLOPIG
        .weight = 100, // VOORLOPIG
        .description = COMPOUND_STRING(// VOORLOPIG
            "Data on this Pokémon is still being\n"
            "gathered."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Mamallpa,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 15),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FU_MAMALLPA,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Mamallpa,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_FU_MAMALLPA,
        .palette = gMonPalette_Mamallpa,
        .shinyPalette = gMonShinyPalette_Mamallpa,
        .iconSprite = gMonIcon_Mamallpa,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 2, SHADOW_SIZE_L)
        FOOTPRINT(Mamallpa)
        .isRestrictedLegendary = TRUE,
        .isFrontierBanned = TRUE,
        .perfectIVCount = LEGENDARY_PERFECT_IV_COUNT,
        .levelUpLearnset = sMamallpaLevelUpLearnset,
        .teachableLearnset = sMamallpaTeachableLearnset,
        .eggMoveLearnset = sMamallpaEggMoveLearnset,
    },

#endif //P_FU_SOORTEN

#ifdef __INTELLISENSE__
};
#endif
