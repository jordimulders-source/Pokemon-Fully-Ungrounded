// Fully Ungrounded: eigen soorten. Per lijn één P_FAMILY_-schakelaar (include/config/species_enabled.h).
// VOORLOPIG = nog in overleg met Jordi (base stats, abilities, moves, geslachtsverhouding, evolutie);
// zie docs/concept/sprites/alpaca/DATA.md.
#ifdef __INTELLISENSE__
const struct SpeciesInfo gSpeciesInfoFU[] =
{
#endif

#if P_FAMILY_PALPACA
    [SPECIES_PALPACA] =
    {
        .baseHP        = 50, // VOORLOPIG
        .baseAttack    = 65, // VOORLOPIG
        .baseDefense   = 45, // VOORLOPIG
        .baseSpeed     = 50, // VOORLOPIG
        .baseSpAttack  = 40, // VOORLOPIG
        .baseSpDefense = 45, // VOORLOPIG
        .types = MON_TYPES(TYPE_FIGHTING),
        .catchRate = 45,
        .expYield = 62,
        .evYield_Attack = 1,
        .genderRatio = PERCENT_FEMALE(12.5), // VOORLOPIG
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_IRON_FIST, ABILITY_NONE, ABILITY_NONE }, // VOORLOPIG
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Palpaca"),
        .cryId = CRY_PALPACA,
        .natDexNum = NATIONAL_DEX_PALPACA,
        .categoryName = _("Sparring"),
        .height = 7,
        .weight = 185,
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
        .backPic = gMonBackPic_Palpaca,
        .backPicSize = MON_COORDS_SIZE(32, 40),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_CONCAVE_ARC_SMALL,
        .palette = gMonPalette_Palpaca,
        .shinyPalette = gMonShinyPalette_Palpaca,
        .iconSprite = gMonIcon_Palpaca,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(-1, 2, SHADOW_SIZE_M)
        FOOTPRINT(Palpaca)
        .levelUpLearnset = sPalpacaLevelUpLearnset,
        .teachableLearnset = sPalpacaTeachableLearnset,
        .eggMoveLearnset = sPalpacaEggMoveLearnset,
    },
#endif //P_FAMILY_PALPACA

#ifdef __INTELLISENSE__
};
#endif
