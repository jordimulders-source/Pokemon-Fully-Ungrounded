TestMap_MapScripts::
	.byte 0

@ Keccles blijft te bevechten: na elk gevecht gaat zijn trainerflag weer uit.
TestMap_EventScript_Keccles::
	lock
	faceplayer
	msgbox TestMap_Text_KecclesIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TestMap_EventScript_KecclesDeclined
	trainerbattle_no_intro TRAINER_KECCLES_1, TestMap_Text_KecclesDefeat
	cleartrainerflag TRAINER_KECCLES_1
	msgbox TestMap_Text_KecclesPostBattle, MSGBOX_DEFAULT
	release
	end

TestMap_EventScript_KecclesDeclined::
	msgbox TestMap_Text_KecclesDeclined, MSGBOX_DEFAULT
	release
	end

TestMap_EventScript_PC::
	goto EventScript_PC
	end

TestMap_EventScript_Sign::
	msgbox TestMap_Text_Sign, MSGBOX_SIGN
	end

TestMap_Text_KecclesIntro:
	.string "Keccles: Ah. The test map.\p"
	.string "Everything here gets tested.\n"
	.string "Including me, apparently.\p"
	.string "Battle? For science?$"

TestMap_Text_KecclesDeclined:
	.string "Keccles: A control group. Sensible.$"

TestMap_Text_KecclesDefeat:
	.string "Results inconclusive.$"

TestMap_Text_KecclesPostBattle:
	.string "Keccles: Same time tomorrow.\n"
	.string "Or in five seconds. I'll be here.$"

TestMap_Text_Sign:
	.string "Test Map\n"
	.string "Everything new gets tried here first.$"

@ Bleb Florp (docs/concept/sprites/dada_team/SPEC.md): steeds opnieuw te bevechten. Klunp vecht na zijn gevecht met je mee.
TestMap_EventScript_Klunp::
	lock
	faceplayer
	msgbox TestMap_Text_KlunpIntro, MSGBOX_DEFAULT
	clearflag FLAG_KLUNP_EIGEN_THEMA
	trainerbattle_no_intro TRAINER_KLUNP, TestMap_Text_KlunpDefeat
	cleartrainerflag TRAINER_KLUNP
	msgbox TestMap_Text_KlunpPostBattle, MSGBOX_DEFAULT
	msgbox TestMap_Text_KlunpJoins, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TestMap_EventScript_KlunpEnd
	closemessage
	multi_fixed_2_vs_2 TRAINER_FLOYL, TestMap_Text_FloylDefeat, TRAINER_SLUNK, TestMap_Text_SlunkDefeat, PARTNER_KLUNP
	cleartrainerflag TRAINER_FLOYL
	cleartrainerflag TRAINER_SLUNK
TestMap_EventScript_KlunpEnd::
	release
	end

@ Extra Klunp (Jordi, 26 dec): zelfde gevecht, maar op zijn eigen nummer, zoals later het derde gevecht.
TestMap_EventScript_KlunpEigenThema::
	lock
	faceplayer
	msgbox TestMap_Text_KlunpIntro, MSGBOX_DEFAULT
	setflag FLAG_KLUNP_EIGEN_THEMA
	trainerbattle_no_intro TRAINER_KLUNP, TestMap_Text_KlunpDefeat
	cleartrainerflag TRAINER_KLUNP
	clearflag FLAG_KLUNP_EIGEN_THEMA
	msgbox TestMap_Text_KlunpPostBattle, MSGBOX_DEFAULT
	release
	end

TestMap_EventScript_Floyl::
	lock
	faceplayer
	msgbox TestMap_Text_FloylIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_FLOYL, TestMap_Text_FloylDefeat
	cleartrainerflag TRAINER_FLOYL
	msgbox TestMap_Text_FloylPostBattle, MSGBOX_DEFAULT
	release
	end

TestMap_EventScript_Slunk::
	lock
	faceplayer
	msgbox TestMap_Text_SlunkIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SLUNK, TestMap_Text_SlunkDefeat
	cleartrainerflag TRAINER_SLUNK
	msgbox TestMap_Text_SlunkPostBattle, MSGBOX_DEFAULT
	release
	end

TestMap_EventScript_Ooump::
	lock
	faceplayer
	msgbox TestMap_Text_OoumpIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_OOUMP, TestMap_Text_OoumpDefeat
	cleartrainerflag TRAINER_OOUMP
	msgbox TestMap_Text_OoumpPostBattle, MSGBOX_DEFAULT
	release
	end

TestMap_Text_KlunpIntro:
	.string "KLUNP.$"

TestMap_Text_KlunpDefeat:
	.string "KLUNP?$"

TestMap_Text_KlunpPostBattle:
	.string "KLUNP.$"

TestMap_Text_FloylIntro:
	.string "Florp. Florp florp.$"

TestMap_Text_FloylDefeat:
	.string "Blep.$"

TestMap_Text_FloylPostBattle:
	.string "Bleb.$"

TestMap_Text_SlunkIntro:
	.string "SLUNK.\p...\pSLUNK!$"

TestMap_Text_SlunkDefeat:
	.string "Snunkoople.$"

TestMap_Text_SlunkPostBattle:
	.string "...SLUNK.$"

TestMap_Text_OoumpIntro:
	.string "Ooooooump.$"

TestMap_Text_OoumpDefeat:
	.string "Oomp.$"

TestMap_Text_OoumpPostBattle:
	.string "OOUMP. Blep.$"

TestMap_Text_KlunpJoins:
	.string "KLUNP is standing next to you now.\n"
	.string "Is that all right?$"
