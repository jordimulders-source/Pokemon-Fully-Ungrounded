#include "config/general.h"
#include "config/battle.h"
#include "config/item.h"
#include "constants/global.h"
#include "constants/apprentice.h"
#include "constants/apricorn_tree.h"
#include "constants/battle.h"
#include "constants/battle_arena.h"
#include "constants/battle_dome.h"
#include "constants/battle_factory.h"
#include "constants/battle_frontier.h"
#include "constants/battle_palace.h"
#include "constants/battle_pike.h"
#include "constants/battle_pyramid.h"
#include "constants/battle_special.h"
#include "constants/battle_tent.h"
#include "constants/battle_tower.h"
#include "constants/berry.h"
#include "constants/cable_club.h"
#include "constants/coins.h"
#include "constants/comparison_operators.h"
#include "constants/contest.h"
#include "constants/daycare.h"
#include "constants/decorations.h"
#include "constants/difficulty.h"
#include "constants/easy_chat.h"
#include "constants/event_objects.h"
#include "constants/event_object_movement.h"
#include "constants/fame_checker.h"
#include "constants/field_effects.h"
#include "constants/field_move.h"
#include "constants/field_poison.h"
#include "constants/field_specials.h"
#include "constants/field_tasks.h"
#include "constants/field_weather.h"
#include "constants/flags.h"
#include "constants/follower_npc.h"
#include "constants/frontier_util.h"
#include "constants/game_stat.h"
#include "constants/item.h"
#include "constants/items.h"
#include "constants/heal_locations.h"
#include "constants/layouts.h"
#include "constants/lilycove_lady.h"
#include "constants/map_scripts.h"
#include "constants/maps.h"
#include "constants/mass_outbreak.h"
#include "constants/mauville_old_man.h"
#include "constants/metatile_labels.h"
#include "constants/move_relearner.h"
#include "constants/moves.h"
#include "constants/mystery_gift.h"
#include "constants/party_menu.h"
#include "constants/pokeball.h"
#include "constants/pokedex.h"
#include "constants/pokemon.h"
#include "constants/pokemon_size_record.h"
#include "constants/random_mon_generation.h"
#include "constants/rtc.h"
#include "constants/roulette.h"
#include "constants/script_menu.h"
#include "constants/seagallop.h"
#include "constants/secret_bases.h"
#include "constants/siirtc.h"
#include "constants/songs.h"
#include "constants/sound.h"
#include "constants/species.h"
#include "constants/trade.h"
#include "constants/trainer_hill.h"
#include "constants/trainer_tower.h"
#include "constants/trainers.h"
#include "constants/trainer_card.h"
#include "constants/tv.h"
#include "constants/union_room.h"
#include "constants/vars.h"
#include "constants/weather.h"
#include "constants/speaker_names.h"
	.include "asm/macros.inc"
	.include "asm/macros/event.inc"
	.include "constants/constants.inc"

	.section script_data, "aw", %progbits

	.set ALLOCATE_SCRIPT_CMD_TABLE, 1
	.include "data/script_cmd_table.inc"

.align 2
gSpecialVars::
	.4byte gSpecialVar_0x8000
	.4byte gSpecialVar_0x8001
	.4byte gSpecialVar_0x8002
	.4byte gSpecialVar_0x8003
	.4byte gSpecialVar_0x8004
	.4byte gSpecialVar_0x8005
	.4byte gSpecialVar_0x8006
	.4byte gSpecialVar_0x8007
	.4byte gSpecialVar_0x8008
	.4byte gSpecialVar_0x8009
	.4byte gSpecialVar_0x800A
	.4byte gSpecialVar_0x800B
	.4byte gSpecialVar_Facing
	.4byte gSpecialVar_Result
	.4byte gSpecialVar_ItemId
	.4byte gSpecialVar_LastTalked
	.4byte gSpecialVar_ContestRank
	.4byte gSpecialVar_ContestCategory
	.4byte gSpecialVar_MonBoxId
	.4byte gSpecialVar_MonBoxPos
	.4byte gSpecialVar_Unused_0x8014
	.4byte gTrainerBattleParameter + 2 // gTrainerBattleParameter.params.opponentA

	.purgem def_special
	.set ALLOCATE_SPECIAL_TABLE, 1
	.include "data/specials.inc"

gStdScripts::
	.4byte Std_ObtainItem              @ STD_OBTAIN_ITEM
	.4byte Std_FindItem                @ STD_FIND_ITEM
	.4byte Std_MsgboxNPC               @ MSGBOX_NPC
	.4byte Std_MsgboxSign              @ MSGBOX_SIGN
	.4byte Std_MsgboxDefault           @ MSGBOX_DEFAULT
	.4byte Std_MsgboxYesNo             @ MSGBOX_YESNO
	.4byte Std_MsgboxAutoclose         @ MSGBOX_AUTOCLOSE
	.4byte Std_ObtainDecoration        @ STD_OBTAIN_DECORATION
	.4byte Std_RegisteredInMatchCall   @ STD_REGISTER_MATCH_CALL
	.4byte Std_MsgboxGetPoints         @ MSGBOX_GETPOINTS
	.4byte Std_MsgboxPokenav           @ MSGBOX_POKENAV
	.4byte Std_PutItemAway             @ STD_PUT_ITEM_AWAY
	.4byte Std_ReceivedItem            @ STD_RECEIVED_ITEM
gStdScripts_End::

	.include "data/scripts/shared_secret_base.inc"

.if IS_FRLG

@ FRLG scripts

	.include "data/scripts/trainer_tower.inc"
	.include "data/scripts/fame_checker_frlg.inc"
	.include "data/text/fame_checker_frlg.inc"
	.include "data/scripts/item_ball_scripts_frlg.inc"
	.include "data/scripts/silphco_doors.inc"
	.include "data/scripts/move_tutors_frlg.inc"
	.include "data/scripts/cable_club_frlg.inc"
	.include "data/scripts/trainer_card_frlg.inc"
	.include "data/text/trainer_card_frlg.inc"
	.include "data/scripts/mystery_event_club.inc"
	.include "data/scripts/day_care_frlg.inc"
	.include "data/text/day_care_frlg.inc"
	.include "data/scripts/seagallop.inc"
	.include "data/scripts/static_pokemon.inc"
	.include "data/scripts/aide.inc"
	.include "data/scripts/pokemon_mansion.inc"
	.include "data/scripts/pokemon_league.inc"
	.include "data/scripts/route23.inc"
	.include "data/text/new_game_intro_frlg.inc"
	.include "data/scripts/trainers_frlg.inc"
	.include "data/text/trainers_frlg.inc"
	.include "data/text/ingame_trade_frlg.inc"
	.include "data/scripts/flavor_text.inc"
	.include "data/scripts/pkmn_center_nurse_frlg.inc"

.endif

	.include "data/scripts/std_msgbox.inc"
	.include "data/scripts/trainer_battle.inc"
	.include "data/scripts/new_game.inc"
	.include "data/scripts/hall_of_fame.inc"
	.include "data/scripts/hall_of_fame_frlg.inc"

	.include "data/scripts/config.inc"
	.include "data/scripts/debug.inc"
	.include "data/scripts/grounded_debug.inc"
	.include "data/scripts/burglar.inc"
	.include "data/scripts/grounded_gifts.inc"
	.include "data/scripts/forces.inc"
	.include "data/scripts/enamorus.inc"

EventScript_WhiteOut::
	call EverGrandeCity_HallOfFame_EventScript_ResetEliteFour
	end

EventScript_AfterWhiteOutHeal::
	lockall
	msgbox gText_FirstShouldRestoreMonsHealth
	call EventScript_PkmnCenterNurse_TakeAndHealPkmn
	call_if_unset FLAG_DEFEATED_RUSTBORO_GYM, EventScript_AfterWhiteOutHealMsgPreFirstBoss
	call_if_set FLAG_DEFEATED_RUSTBORO_GYM, EventScript_AfterWhiteOutHealMsg
	applymovement VAR_LAST_TALKED, Movement_PkmnCenterNurse_Bow
	waitmovement 0
	fadedefaultbgm
	releaseall
	end

EventScript_AfterWhiteOutHealMsgPreFirstBoss::
	msgbox gText_MonsHealedShouldBuyPotions
	return

EventScript_AfterWhiteOutHealMsg::
	msgbox gText_MonsHealed
	return

EventScript_AfterWhiteOutMomHeal::
	lockall
	textcolor NPC_TEXT_COLOR_FEMALE
	applymovement VAR_LAST_TALKED, Common_Movement_WalkInPlaceFasterDown @ Fully Ungrounded: Mom = respawn_npc van de heal location
	waitmovement 0
	msgbox gText_HadQuiteAnExperienceTakeRest
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox gText_MomExplainHPGetPotions
	fadedefaultbgm
	releaseall
	end

EverGrandeCity_HallOfFame_EventScript_ResetEliteFour::
	clearflag FLAG_DEFEATED_ELITE_4_SIDNEY
	clearflag FLAG_DEFEATED_ELITE_4_PHOEBE
	clearflag FLAG_DEFEATED_ELITE_4_GLACIA
	clearflag FLAG_DEFEATED_ELITE_4_DRAKE
	setvar VAR_ELITE_4_STATE, 0
	return

	.include "data/scripts/pkmn_center_nurse.inc"
	.include "data/scripts/obtain_item.inc"
	.include "data/scripts/record_mix.inc"
	.include "data/scripts/pc.inc"
	.include "data/scripts/move_relearner.inc"

@ scripts/notices.inc? signs.inc? See comment about text/notices.inc
Common_EventScript_ShowPokemartSign::
	msgbox gText_PokemartSign, MSGBOX_SIGN
	end

Common_EventScript_ShowPokemonCenterSign::
	msgbox gText_PokemonCenterSign, MSGBOX_SIGN
	end

Common_ShowEasyChatScreen::
	fadescreen FADE_TO_BLACK
	special ShowEasyChatScreen
	fadescreen FADE_FROM_BLACK
	return

Common_EventScript_ReadyPetalburgGymForBattle::
	clearflag FLAG_HIDE_PETALBURG_GYM_GREETER
	setflag FLAG_PETALBURG_MART_EXPANDED_ITEMS
	return

Common_EventScript_BufferTrendyPhrase::
	dotimebasedevents
	setvar VAR_0x8004, 0
	special BufferTrendyPhraseString
	return

	.include "data/scripts/surf.inc"

EventScript_CancelMessageBox::
	special UseBlankMessageToCancelPokemonPic
	release
	end

Common_EventScript_ShowBagIsFull::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	release
	end

Common_EventScript_BagIsFull::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	return

EventScript_BagIsFull::
	textcolor NPC_TEXT_COLOR_NEUTRAL
	msgbox gText_TooBadBagIsFull
	release
	end

Common_EventScript_ShowNoRoomForDecor::
	msgbox gText_NoRoomLeftForAnother, MSGBOX_DEFAULT
	release
	end

Common_EventScript_NoRoomForDecor::
	msgbox gText_NoRoomLeftForAnother, MSGBOX_DEFAULT
	return

Common_EventScript_PlayGymBadgeFanfare::
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	return

Common_EventScript_OutOfCenterPartyHeal::
	fadescreenswapbuffers FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	callnative UpdateFollowingPokemon
	fadescreenswapbuffers FADE_FROM_BLACK
	return

@ Fully Ungrounded: de tekst stond in het oude spelershuis (LittlerootTown_BrendansHouse_2F)
Common_Text_LookCloserAtMap:
	.string "{PLAYER} took a closer look at the\n"
	.string "region map.$"

EventScript_RegionMap::
	lockall
	msgbox Common_Text_LookCloserAtMap, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	special FieldShowRegionMap
	releaseall
	end

	.include "data/scripts/prof_birch.inc"

	.include "data/scripts/kecleon.inc"

Common_EventScript_NameReceivedPartyMon::
	fadescreen FADE_TO_BLACK
	special ChangePokemonNickname
	return

Common_EventScript_PlayerHandedOverTheItem::
	bufferitemname STR_VAR_1, VAR_0x8004
	playfanfare MUS_OBTAIN_TMHM
	message gText_PlayerHandedOverTheItem
	waitmessage
	waitfanfare
	removeitem VAR_0x8004
	return

	.include "data/scripts/movement.inc"
	.include "data/scripts/check_furniture.inc"
	.include "data/scripts/mart_clerk.inc"
	.include "data/text/record_mix.inc"
	.include "data/text/pc.inc"
	.include "data/text/pkmn_center_nurse.inc"
	.include "data/text/obtain_item.inc"
	.include "data/text/move_relearner.inc"

@ The below and surf.inc could be split into some text/notices.inc
gText_PokemartSign::
	.string "“Selected items for your convenience!”\n"
	.string "Pokémon Mart$"

gText_PokemonCenterSign::
	.string "“Rejuvenate your tired partners!”\n"
	.string "Pokémon Center$"

gText_MomOrDadMightLikeThisProgram::
	.string "{STR_VAR_1} might like this program.\n"
	.string "… … … … … … … … … … … … … … … …\p"
	.string "Better get going!$"

gText_WhichFloorWouldYouLike::
	.string "Welcome to Lilycove Department Store.\p"
	.string "Which floor would you like?$"

gText_SandstormIsVicious::
	.string "The sandstorm is vicious.\n"
	.string "It's impossible to keep going.$"

gText_SelectWithoutRegisteredItem::
	.string "An item in the Bag can be\n"
	.string "registered to SELECT for easy use.$"

gText_PokemonTrainerSchoolEmail::
	.string "There's an e-mail from Pokémon Trainer\n"
	.string "School.\p"
	.string "… … … … … …\p"
	.string "A Pokémon may learn up to four moves.\p"
	.string "A Trainer's expertise is tested on the\n"
	.string "move sets chosen for Pokémon.\p"
	.string "… … … … … …$"

gText_PlayerHouseBootPC::
	.string "{PLAYER} booted up the PC.$"

gText_PokeblockLinkCanceled::
	.string "The link was canceled.$"

gText_UnusedNicknameReceivedPokemon::
	.string "Want to give a nickname to\n"
	.string "the {STR_VAR_2} you received?$"

gText_PlayerWhitedOut::
	.string "{PLAYER} is out of usable\n"
	.string "Pokémon!\p{PLAYER} whited out!$"

gText_FirstShouldRestoreMonsHealth::
	.string "First, you should restore your\n"
	.string "Pokémon to full health.$"

gText_MonsHealedShouldBuyPotions::
	.string "Your Pokémon have been healed\n"
	.string "to perfect health.\p"
	.string "If your Pokémon's energy, HP,\n"
	.string "is down, please come see us.\p"
	.string "If you're planning to go far in the\n"
	.string "field, you should buy some Potions\l"
	.string "at the Pokémon Mart.\p"
	.string "We hope you excel!$"

gText_MonsHealed::
	.string "Your Pokémon have been healed\n"
	.string "to perfect health.\p"
	.string "We hope you excel!$"

gText_HadQuiteAnExperienceTakeRest::
	.string "Mom: {PLAYER}!\n"
	.string "Welcome home.\p"
	.string "It sounds like you had quite\n"
	.string "an experience.\p"
	.string "Maybe you should take a quick\n"
	.string "rest.$"

gText_MomExplainHPGetPotions::
	.string "Mom: Oh, good! You and your\n"
	.string "Pokémon are looking great.\p"
	.string "I just heard from {STR_VAR_1}.\p"
	.string "He said that Pokémon's energy is\n"
	.string "measured in HP.\p"
	.string "If your Pokémon lose their HP,\n"
	.string "you can restore them at any\l"
	.string "Pokémon Center.\p"
	.string "If you're going to travel far away,\n"
	.string "the smart Trainer stocks up on\l"
	.string "Potions at the Pokémon Mart.\p"
	.string "Make me proud, honey!\p"
	.string "Take care!$"

gText_RegisteredTrainerinPokeNav::
	.string "Registered {STR_VAR_1} {STR_VAR_2}\n"
	.string "in the PokéNav.$"

gText_ComeBackWithSecretPower::
	.string "Do you know the TM Secret Power?\p"
	.string "Our group, we love the TM Secret\n"
	.string "Power.\p"
	.string "One of our members will give it to you.\n"
	.string "Come back and show me if you get it.\p"
	.string "We'll accept you as a member and sell\n"
	.string "you good stuff in secrecy.$"

gText_PokerusExplanation::
	.string "Your Pokémon may be infected with\n"
	.string "Pokérus.\p"
	.string "Nobody really knows what Pokérus is.\n"
	.string "Tiny life-forms that stick to Pokémon.\p"
	.string "Infected Pokémon grow exceptionally\n"
	.string "well. Don't tell the ministry.$"

	.include "data/text/surf.inc"

gText_DoorOpenedFarAway::
	.string "It sounded as if a door opened\n"
	.string "somewhere far away.$"

gText_BigHoleInTheWall::
	.string "There is a big hole in the wall.$"

gText_SorryWirelessClubAdjustments::
	.string "I'm terribly sorry, this room is\n"
	.string "completely useless.\p"
	.string "This game has never supported\n"
	.string "online play and link cables are\l"
	.string "out of fashion.$"

gText_UndergoingAdjustments::
	.string "It appears to be undergoing\n"
	.string "adjustments…$"

@ Unused
gText_SorryTradeCenterInspections::
	.string "I'm terribly sorry. The Trade Center\n"
	.string "is undergoing inspections.$"

@ Unused
gText_SorryRecordCornerPreparation::
	.string "I'm terribly sorry. The Record Corner\n"
	.string "is under preparation.$"

gText_PlayerHandedOverTheItem::
	.string "{PLAYER} handed over the\n"
	.string "{STR_VAR_1}.$"

gText_ThankYouForAccessingMysteryGift::
	.string "Thank you for accessing the\n"
	.string "Mystery Gift System.$"

gText_PlayerFoundOneTMHM::
	.string "{PLAYER} found one {STR_VAR_1}\n"
	.string "{STR_VAR_2}!$"

gText_PlayerFoundTMHMs::
	.string "{PLAYER} found {STR_VAR_3} {STR_VAR_1}\n"
	.string "{STR_VAR_2}!$"

gText_Sudowoodo_Attacked::
	.string "The weird tree doesn't like the\n"
	.string "Wailmer Pail!\p"
	.string "The weird tree attacked!$"

gText_LegendaryFlewAway::
	.string "The {STR_VAR_1} flew away!$"

gText_WantWhichFloor::
	.string "Which floor do you want?$"

	.include "data/text/pc_transfer.inc"
	.include "data/text/questionnaire.inc"

EventScript_GetInGameTradeSpeciesInfo::
	copyvar VAR_0x8005, VAR_0x8008
	specialvar VAR_0x8009, GetInGameTradeSpeciesInfo
	return

EventScript_ChooseMonForInGameTrade::
	special ChoosePartyMon
	lock
	faceplayer
	return

EventScript_GetInGameTradeSpecies::
	specialvar VAR_RESULT, GetTradeSpecies
	return

EventScript_DoInGameTrade::
	special CreateInGameTradePokemon
	special DoInGameTradeScene
	lock
	faceplayer
	return

EventScript_SelectWithoutRegisteredItem::
	msgbox gText_SelectWithoutRegisteredItem, MSGBOX_SIGN
	end

	.include "data/scripts/field_poison.inc"

Common_EventScript_NopReturn::
	return

EventScript_SetResultTrue::
	setvar VAR_RESULT, TRUE
	return

EventScript_SetResultFalse::
	setvar VAR_RESULT, FALSE
	return

EventScript_GetElevatorFloor::
	special GetElevatorFloor
	return

@ Unused
EventScript_CableClub_SetVarResult1::
	setvar VAR_RESULT, 1
	return

EventScript_CableClub_SetVarResult0::
	setvar VAR_RESULT, 0
	return

Common_EventScript_UnionRoomAttendant::
#if IS_FRLG
	call CableClub_EventScript_UnionRoomAttendant_Frlg
#else
	call CableClub_EventScript_UnionRoomAttendant
#endif
	end

Common_EventScript_WirelessClubAttendant::
#if IS_FRLG
	call CableClub_EventScript_WirelessClubAttendant_Frlg
#else
	call CableClub_EventScript_WirelessClubAttendant
#endif
	end

Common_EventScript_DirectCornerAttendant::
#if IS_FRLG
	call CableClub_EventScript_DirectCornerAttendant_Frlg
#else
	call CableClub_EventScript_DirectCornerAttendant
#endif
	end

Common_EventScript_RemoveStaticPokemon::
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	fadescreenswapbuffers FADE_FROM_BLACK
	release
	end

Common_EventScript_LegendaryFlewAway::
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	fadescreenswapbuffers FADE_FROM_BLACK
	bufferspeciesname STR_VAR_1, VAR_0x8004
	msgbox gText_LegendaryFlewAway, MSGBOX_DEFAULT
	release
	end

EventScript_VsSeekerChargingDone::
	special VsSeekerFreezeObjectsAfterChargeComplete
	waitstate
	special VsSeekerResetObjectMovementAfterChargeComplete
	releaseall
	end

@ FRLG scripts

EventScript_SetExitingCyclingRoad::
	lockall
	clearflag FLAG_SYS_ON_CYCLING_ROAD
	setvar VAR_MAP_SCENE_ROUTE16, 0
	releaseall
	end

EventScript_SetEnteringCyclingRoad::
	lockall
	setvar VAR_MAP_SCENE_ROUTE16, 1
	releaseall
	end

EventScript_TryDarkenRuins::
	goto_if_set FLAG_SYS_UNLOCKED_TANOBY_RUINS, Common_EventScript_NopReturn
	setweather WEATHER_SHADE
	doweather
	return

Text_MonFlewAway::
	.string "The {STR_VAR_1} flew away!$"

@ Call for legendary bird trio
Text_Gyaoo::
	.string "Gyaoo!$"

EventScript_BrailleCursorWaitButton::
	special BrailleCursorToggle
	waitbuttonpress
	closebraillemessage
	playse SE_SELECT
	setvar VAR_0x8006, 1
	special BrailleCursorToggle
	return

EventScript_PalletTown_PlayersHouse_2F_ShutDownPC::
	setvar VAR_0x8004, PC_LOCATION_PLAYER_HOUSE_FRLG
	playse SE_PC_OFF
	special DoPCTurnOffEffect
	releaseall
	end

EventScript_PalletTown_PlayersHouse_2F_TurnOnPC::
	lockall
	setvar VAR_0x8004, PC_LOCATION_PLAYER_HOUSE_FRLG
	special DoPCTurnOnEffect
	playse SE_PC_ON
	msgbox gText_PlayerHouseBootPC
	special BedroomPC
	releaseall
	end


	.include "data/scripts/pc_transfer.inc"
	.include "data/scripts/questionnaire.inc"
	.include "data/scripts/trainer_script.inc"
	.include "data/scripts/berry_tree.inc"
	.include "data/scripts/secret_base.inc"
	.include "data/scripts/cable_club.inc"
	.include "data/text/cable_club.inc"
	.include "data/scripts/contest_hall.inc"
	.include "data/scripts/tv.inc"
	.include "data/text/tv.inc"
	.include "data/scripts/interview.inc"
	.include "data/scripts/gabby_and_ty.inc"
	.include "data/text/pokemon_news.inc"
	.include "data/scripts/mauville_man.inc"
	.include "data/scripts/field_move_scripts.inc"
	.include "data/scripts/item_ball_scripts.inc"
	.include "data/scripts/profile_man.inc"
	.include "data/scripts/day_care.inc"
	.include "data/scripts/flash.inc"
	.include "data/scripts/players_house.inc"
	.include "data/scripts/berry_blender.inc"
	.include "data/text/mauville_man.inc"
	.include "data/text/trainers.inc"
	.include "data/scripts/repel.inc"
	.include "data/scripts/safari_zone.inc"
	.include "data/scripts/roulette.inc"
	.include "data/scripts/pokedex_rating.inc"
	.include "data/text/pokedex_rating.inc"
	.include "data/text/check_furniture.inc"
	.include "data/scripts/cave_hole.inc"
	.include "data/scripts/lilycove_lady.inc"
	.include "data/text/match_call.inc"
	.include "data/scripts/apprentice.inc"
	.include "data/text/apprentice.inc"
	.include "data/scripts/battle_pike.inc"
	.include "data/text/blend_master.inc"
	.include "data/text/battle_tent.inc"
	.include "data/text/move_tutors.inc"
	.include "data/scripts/move_tutors.inc"
	.include "data/scripts/trainer_hill.inc"
	.include "data/scripts/test_signpost.inc"
	.include "data/scripts/follower.inc"
	.include "data/text/save.inc"
	.include "data/text/birch_speech.inc"
	.include "data/text/burglar.inc"
	.include "data/text/grounded_gifts.inc"
	.include "data/scripts/dexnav.inc"
	.include "data/scripts/battle_frontier.inc"
	.include "data/scripts/apricorn_tree.inc"
	.include "data/scripts/map_compat_stubs.inc" @ Fully Ungrounded: stubs voor labels uit verdwenen kaarten (map_compat.py)
	.include "data/maps/StartTown/scripts.inc"
	.include "data/maps/StartTown_PokemonCenter_1F/scripts.inc"
	.include "data/maps/StartTown_PokemonCenter_2F/scripts.inc"
	.include "data/maps/StartTown_Mart/scripts.inc"
	.include "data/maps/Stock_House1/scripts.inc"
	.include "data/maps/Stock_House2/scripts.inc"
	.include "data/maps/Stock_HouseWithBed/scripts.inc"
	.include "data/maps/Stock_SmallHouse/scripts.inc"
	.include "data/maps/Stock_TwoStory_1F/scripts.inc"
	.include "data/maps/Stock_TwoStory_2F/scripts.inc"
	.include "data/maps/Stock_Lab/scripts.inc"
@ SIELO-TESTKAARTEN BEGIN (sielo_wereld.py)
	.include "data/maps/StartTown_House1/scripts.inc"
	.include "data/maps/StartTown_House2/scripts.inc"
	.include "data/maps/StartTown_House3/scripts.inc"
	.include "data/maps/StartTown_House4/scripts.inc"
	.include "data/maps/StartTown_House5/scripts.inc"
	.include "data/maps/StartTown_House6/scripts.inc"
	.include "data/maps/StartTown_House7/scripts.inc"
	.include "data/maps/StartTown_House8/scripts.inc"
	.include "data/maps/StartTown_House9/scripts.inc"
	.include "data/maps/StartTown_House10/scripts.inc"
	.include "data/maps/StartTown_House11/scripts.inc"
	.include "data/maps/StartTown_House12/scripts.inc"
	.include "data/maps/StartTown_House13/scripts.inc"
	.include "data/maps/StartTown_House14/scripts.inc"
	.include "data/maps/StartTown_House15/scripts.inc"
	.include "data/maps/StartTown_House16/scripts.inc"
	.include "data/maps/StartTown_CableStation/scripts.inc"
	.include "data/maps/StartTown_House17/scripts.inc"
	.include "data/maps/StartTown_House18/scripts.inc"
	.include "data/maps/StartTown_House19/scripts.inc"
	.include "data/maps/StartTown_House20/scripts.inc"
	.include "data/maps/StartTown_House21/scripts.inc"
	.include "data/maps/StartTown_House22/scripts.inc"
	.include "data/maps/StartTown_House23/scripts.inc"
	.include "data/maps/StartTown_House24/scripts.inc"
	.include "data/maps/StartTown_House25/scripts.inc"
	.include "data/maps/StartTown_House26/scripts.inc"
	.include "data/maps/StartTown_House27/scripts.inc"
	.include "data/maps/StartTown_House28/scripts.inc"
	.include "data/maps/StartTown_House29/scripts.inc"
	.include "data/maps/StartTown_Hall/scripts.inc"
	.include "data/maps/StartTown_House30/scripts.inc"
	.include "data/maps/StartTown_House31/scripts.inc"
	.include "data/maps/Hoogvlakte_House1/scripts.inc"
	.include "data/maps/Zoutvlakte_House1/scripts.inc"
	.include "data/maps/Zoutvlakte_House2/scripts.inc"
	.include "data/maps/Zoutvlakte_House3/scripts.inc"
	.include "data/maps/Zoutvlakte_Station/scripts.inc"
	.include "data/maps/Sneeuwbergen_House1/scripts.inc"
	.include "data/maps/Sneeuwbergen_House2/scripts.inc"
	.include "data/maps/Sneeuwbergen_House3/scripts.inc"
	.include "data/maps/Sneeuwbergen_House4/scripts.inc"
	.include "data/maps/Sneeuwbergen_House5/scripts.inc"
	.include "data/maps/Sneeuwbergen_House6/scripts.inc"
	.include "data/maps/Sneeuwbergen_House7/scripts.inc"
	.include "data/maps/RodeLagune_House1/scripts.inc"
	.include "data/maps/Woestijndorp_House1/scripts.inc"
	.include "data/maps/Woestijndorp_House2/scripts.inc"
	.include "data/maps/Woestijndorp_House3/scripts.inc"
	.include "data/maps/Woestijndorp_House4/scripts.inc"
	.include "data/maps/Woestijndorp_House5/scripts.inc"
	.include "data/maps/Woestijndorp_House6/scripts.inc"
	.include "data/maps/Woestijndorp_House7/scripts.inc"
	.include "data/maps/Woestijndorp_House8/scripts.inc"
	.include "data/maps/Woestijndorp_House9/scripts.inc"
	.include "data/maps/Wijnvallei_House1/scripts.inc"
	.include "data/maps/Wijnvallei_House2/scripts.inc"
	.include "data/maps/Wijnvallei_House3/scripts.inc"
	.include "data/maps/Wijnvallei_House4/scripts.inc"
	.include "data/maps/Meren_House1/scripts.inc"
	.include "data/maps/Meren_House2/scripts.inc"
	.include "data/maps/Meren_House3/scripts.inc"
	.include "data/maps/Havenstad_House1/scripts.inc"
	.include "data/maps/Havenstad_House2/scripts.inc"
	.include "data/maps/Havenstad_House3/scripts.inc"
	.include "data/maps/Havenstad2_House1/scripts.inc"
	.include "data/maps/Havenstad2_House2/scripts.inc"
	.include "data/maps/Havenstad2_House3/scripts.inc"
	.include "data/maps/Havenstad2_House4/scripts.inc"
	.include "data/maps/Havenstad2_House5/scripts.inc"
	.include "data/maps/Havenstad2_House6/scripts.inc"
	.include "data/maps/Havenstad2_House7/scripts.inc"
	.include "data/maps/Havenstad2_House8/scripts.inc"
	.include "data/maps/Havenstad2_House9/scripts.inc"
	.include "data/maps/Havenstad2_House10/scripts.inc"
	.include "data/maps/Havenstad2_House11/scripts.inc"
	.include "data/maps/Havenstad2_House12/scripts.inc"
	.include "data/maps/Havenstad2_House13/scripts.inc"
	.include "data/maps/Havenstad2_House14/scripts.inc"
	.include "data/maps/Havenstad2_House15/scripts.inc"
	.include "data/maps/Strandstad_House1/scripts.inc"
	.include "data/maps/Strandstad_House2/scripts.inc"
	.include "data/maps/Strandstad_House3/scripts.inc"
	.include "data/maps/Strandstad_House4/scripts.inc"
	.include "data/maps/Strandstad_House5/scripts.inc"
	.include "data/maps/Strandstad_House6/scripts.inc"
	.include "data/maps/Strandstad_House7/scripts.inc"
	.include "data/maps/Strandstad_House8/scripts.inc"
	.include "data/maps/Glitchcity_House1/scripts.inc"
	.include "data/maps/Glitchcity_House2/scripts.inc"
	.include "data/maps/Glitchcity_House3/scripts.inc"
	.include "data/maps/Glitchcity_House4/scripts.inc"
	.include "data/maps/Schroothoop_House1/scripts.inc"
	.include "data/maps/Schroothoop_House2/scripts.inc"
	.include "data/maps/Hoogmeer_House1/scripts.inc"
	.include "data/maps/Hoogmeer_House2/scripts.inc"
	.include "data/maps/Hoogmeer_House3/scripts.inc"
	.include "data/maps/Hoogmeer_House4/scripts.inc"
	.include "data/maps/Ruinestad_House1/scripts.inc"
	.include "data/maps/Ruinestad_House2/scripts.inc"
	.include "data/maps/Ruinestad_House3/scripts.inc"
	.include "data/maps/Ruinestad_House4/scripts.inc"
	.include "data/maps/Ruinestad_House5/scripts.inc"
	.include "data/maps/Ruinestad_House6/scripts.inc"
	.include "data/maps/Ruinestad_House7/scripts.inc"
	.include "data/maps/Ruinestad_House8/scripts.inc"
	.include "data/maps/Ruinestad_House9/scripts.inc"
	.include "data/maps/Haven_House1/scripts.inc"
	.include "data/maps/Haven_House2/scripts.inc"
	.include "data/maps/Haven_House3/scripts.inc"
	.include "data/maps/Haven_House4/scripts.inc"
	.include "data/maps/Haven_House5/scripts.inc"
	.include "data/maps/Galapagos_House1/scripts.inc"
	.include "data/maps/Galapagos_House2/scripts.inc"
	.include "data/maps/Smeltkroes_House1/scripts.inc"
	.include "data/maps/Smeltkroes_House2/scripts.inc"
	.include "data/maps/Smeltkroes_House3/scripts.inc"
	.include "data/maps/Smeltkroes_House4/scripts.inc"
	.include "data/maps/Smeltkroes_House5/scripts.inc"
	.include "data/maps/Smeltkroes_House6/scripts.inc"
	.include "data/maps/Smeltkroes_House7/scripts.inc"
	.include "data/maps/Smeltkroes_House8/scripts.inc"
	.include "data/maps/Smeltkroes_House9/scripts.inc"
	.include "data/maps/Rivierroute_House1/scripts.inc"
	.include "data/maps/Diepejungle_House1/scripts.inc"
	.include "data/maps/Diepejungle_House2/scripts.inc"
	.include "data/maps/Diepejungle_House3/scripts.inc"
	.include "data/maps/Diepejungle_House4/scripts.inc"
	.include "data/maps/Diepejungle_House5/scripts.inc"
	.include "data/maps/Diepejungle_House6/scripts.inc"
	.include "data/maps/Hoogvlakte/scripts.inc"
	.include "data/maps/Zoutvlakte/scripts.inc"
	.include "data/maps/Bergroute/scripts.inc"
	.include "data/maps/Sneeuwbergen/scripts.inc"
	.include "data/maps/RodeLagune/scripts.inc"
	.include "data/maps/Laguneroute/scripts.inc"
	.include "data/maps/Spoortunnel/scripts.inc"
	.include "data/maps/Ijsgrot/scripts.inc"
	.include "data/maps/Lagunegrot/scripts.inc"
	.include "data/maps/Woestijnroute/scripts.inc"
	.include "data/maps/Woestijndorp/scripts.inc"
	.include "data/maps/Kratervallei/scripts.inc"
	.include "data/maps/Kratergrot/scripts.inc"
	.include "data/maps/Hogepas/scripts.inc"
	.include "data/maps/Discogrot/scripts.inc"
	.include "data/maps/Cactuswoestijn/scripts.inc"
	.include "data/maps/Sneeuwtoppen/scripts.inc"
	.include "data/maps/Kloven/scripts.inc"
	.include "data/maps/Wijnvallei/scripts.inc"
	.include "data/maps/Meren/scripts.inc"
	.include "data/maps/Gletsjer/scripts.inc"
	.include "data/maps/Gletsjergrot/scripts.inc"
	.include "data/maps/Kustpad/scripts.inc"
	.include "data/maps/Havenstad/scripts.inc"
	.include "data/maps/Havenstad2/scripts.inc"
	.include "data/maps/Watervalroute/scripts.inc"
	.include "data/maps/Waterval/scripts.inc"
	.include "data/maps/Krimpwereld/scripts.inc"
	.include "data/maps/Strandroute/scripts.inc"
	.include "data/maps/Strandstad/scripts.inc"
	.include "data/maps/Glitchcity/scripts.inc"
	.include "data/maps/Spoorroute/scripts.inc"
	.include "data/maps/Schroothoop/scripts.inc"
	.include "data/maps/Spooktunnel/scripts.inc"
	.include "data/maps/Meerroute/scripts.inc"
	.include "data/maps/Hoogmeer/scripts.inc"
	.include "data/maps/Kleurenberg/scripts.inc"
	.include "data/maps/Wolken/scripts.inc"
	.include "data/maps/Ruinestad/scripts.inc"
	.include "data/maps/Inkapad/scripts.inc"
	.include "data/maps/Inkapad2/scripts.inc"
	.include "data/maps/Inkapad3/scripts.inc"
	.include "data/maps/VerlatenRuines/scripts.inc"
	.include "data/maps/League/scripts.inc"
	.include "data/maps/Psychictempel/scripts.inc"
	.include "data/maps/Haven/scripts.inc"
	.include "data/maps/Galapagos/scripts.inc"
	.include "data/maps/Nevelwoud/scripts.inc"
	.include "data/maps/Feewereld/scripts.inc"
	.include "data/maps/Onweersmoeras/scripts.inc"
	.include "data/maps/Smeltkroes/scripts.inc"
	.include "data/maps/Tafelberg/scripts.inc"
	.include "data/maps/Rivierroute/scripts.inc"
	.include "data/maps/Verdronkenwoud/scripts.inc"
	.include "data/maps/Diepejungle/scripts.inc"
	.include "data/maps/Jungleafdaling/scripts.inc"
	.include "data/maps/Jungleafdaling2/scripts.inc"
	.include "data/maps/Jungleafdaling3/scripts.inc"
	.include "data/maps/Jungleafdaling4/scripts.inc"
	.include "data/maps/Zwammenrijk/scripts.inc"
	.include "data/maps/Zeeroute/scripts.inc"
	.include "data/maps/Onderwater/scripts.inc"
	.include "data/maps/Ruimte/scripts.inc"
	.include "data/maps/Zoutvlakte_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Zoutvlakte_Mart/scripts.inc"
	.include "data/maps/Sneeuwbergen_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Sneeuwbergen_Mart/scripts.inc"
	.include "data/maps/Woestijndorp_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Woestijndorp_Mart/scripts.inc"
	.include "data/maps/Havenstad_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Havenstad_Mart/scripts.inc"
	.include "data/maps/Strandstad_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Strandstad_Mart/scripts.inc"
	.include "data/maps/Ruinestad_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Ruinestad_Mart/scripts.inc"
	.include "data/maps/League_PokemonCenter_1F/scripts.inc"
	.include "data/maps/League_Mart/scripts.inc"
	.include "data/maps/Haven_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Haven_Mart/scripts.inc"
	.include "data/maps/Galapagos_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Smeltkroes_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Smeltkroes_Mart/scripts.inc"
	.include "data/maps/Rivierroute_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Diepejungle_PokemonCenter_1F/scripts.inc"
	.include "data/maps/Diepejungle_Mart/scripts.inc"
	.include "data/maps/StartTown_PlayersHouse_1F/scripts.inc"
	.include "data/maps/StartTown_PlayersHouse_2F/scripts.inc"
@ SIELO-TESTKAARTEN EIND
	.include "data/maps/TestMap/scripts.inc"
	.include "data/scripts/wild_encounter.inc"
