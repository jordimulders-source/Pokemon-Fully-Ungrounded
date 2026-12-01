@ Fully Ungrounded: multi battles vanuit scripts (partner + 1 of 2 tegenstanders, of wild).
@ Stond in asm/macros/battle_frontier/battle_tower.inc; de Battle Frontier is weg, deze macro's blijven.
@ SaveMultiBattlePartyOrder/SaveMultiBattleParty (battle_setup.c) vervangen CallFrontierUtilFunc.

	.macro choose_mons
	fadescreen 1
	special ChooseHalfPartyForBattle @ choose 3 mons for battle
	.endm

	.macro multi_do type:req
	callnative AreMultiPartiesFullTeams
	goto_if_eq VAR_RESULT, TRUE, 1f
	special ReducePlayerPartyToSelectedMons
	1:
	callnative SaveMultiBattlePartyOrder @ saves the mon order, so the non-selected mons get restored afterwards
	goto_if_eq VAR_RESULT, TRUE, 2f
	setvar VAR_0x8005, \type | MULTI_BATTLE_CHOOSE_MONS
	goto 3f
	2:
	setvar VAR_0x8005, \type 
	3:
	callnative BattleSetup_StartMultiBattle
	waitstate
	callnative SaveMultiBattleParty
	special LoadPlayerParty
	.endm

	.macro multi_2_vs_2 trainer1Id:req, trainer1LoseText:req, trainer2Id:req, trainer2LoseText:req, partnerId:req
	special SavePlayerParty
	setmultitrainerbattle \trainer1Id, \trainer1LoseText, \trainer2Id, \trainer2LoseText, \partnerId
	multi_do MULTI_BATTLE_2_VS_2
	.endm

	.macro multi_2_vs_1 trainer1Id:req, trainer1LoseText:req, partnerId:req
	special SavePlayerParty
	setmultitrainerbattle \trainer1Id, \trainer1LoseText, TRAINER_NONE, NULL, \partnerId
	multi_do MULTI_BATTLE_2_VS_1
	.endm

	@ Wild mons need to be assigned to opponent parties (1 and 3), other slots need to be cleared out.
	.macro multi_wild partnerId:req
	special SavePlayerParty
	setmultitrainerbattle TRAINER_NONE, NULL, TRAINER_NONE, NULL, \partnerId
	multi_do MULTI_BATTLE_2_VS_WILD
	.endm

	.macro multi_do_fixed type:req
	setvar VAR_0x8005, \type
	callnative BattleSetup_StartMultiBattle
	waitstate
	callnative SaveMultiBattleParty
	special LoadPlayerParty
	.endm

	.macro multi_fixed_2_vs_2 trainer1Id:req, trainer1LoseText:req, trainer2Id:req, trainer2LoseText:req, partnerId:req
	special SavePlayerParty
	setmultitrainerbattle \trainer1Id, \trainer1LoseText, \trainer2Id, \trainer2LoseText, \partnerId
	multi_do_fixed MULTI_BATTLE_2_VS_2
	.endm

	.macro multi_fixed_2_vs_1 trainer1Id:req, trainer1LoseText:req, partnerId:req
	special SavePlayerParty
	setmultitrainerbattle \trainer1Id, \trainer1LoseText, TRAINER_NONE, NULL, \partnerId
	multi_do_fixed MULTI_BATTLE_2_VS_1
	.endm

	@ Wild mons need to be assigned to opponent parties (1 and 3), other slots need to be cleared out.
	.macro multi_fixed_wild partnerId:req
	special SavePlayerParty
	setmultitrainerbattle TRAINER_NONE, NULL, TRAINER_NONE, NULL, \partnerId
	multi_do_fixed MULTI_BATTLE_2_VS_WILD
	.endm
