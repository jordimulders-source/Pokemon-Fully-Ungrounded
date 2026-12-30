@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Strandstad_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Strandstad_Gym_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Strandstad_Gym_OnLoad
	.byte 0

Strandstad_Gym_OnTransition:
	call_if_unset FLAG_STOET_ZAAL3, Strandstad_Gym_HekDicht
	call_if_set FLAG_STOET_ZAAL1, Strandstad_Gym_Feest0
	call_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_Feest1
	end

Strandstad_Gym_HekDicht:
	clearflag FLAG_STOET_HEK
	return

Strandstad_Gym_Feest0:
	setobjectxyperm 1, 6, 24
	setobjectxyperm 2, 8, 24
	return

Strandstad_Gym_Feest1:
	setobjectxyperm 3, 10, 3
	setobjectxyperm 4, 8, 4
	setobjectxyperm 5, 10, 6
	setobjectxyperm 6, 8, 7
	return

Strandstad_Gym_OnLoad:
	call_if_set FLAG_STOET_ZAAL1, Strandstad_Gym_Poort0_Open
	call_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_Poort1_Open
	call_if_set FLAG_STOET_HEK, Strandstad_Gym_Poort2_Open
	call_if_set FLAG_STOET_ZAAL3, Strandstad_Gym_Poort3_Open
	end

Strandstad_Gym_Poort0_Open:
	setmetatile 7, 22, 346, TRUE
	setmetatile 7, 23, 347, FALSE
	setmetatile 7, 24, 348, FALSE
	setmetatile 7, 25, 349, FALSE
	setmetatile 7, 26, 350, FALSE
	return

Strandstad_Gym_EventScript_Poort0::
	lockall
	delay 12
	playse SE_SUCCESS
	delay 20
	playse SE_UNLOCK
	setmetatile 7, 22, 346, TRUE
	setmetatile 7, 23, 347, FALSE
	special DrawWholeMapView
	delay 30
	releaseall
	end

Strandstad_Gym_Poort1_Open:
	setmetatile 9, 1, 333, TRUE
	setmetatile 9, 2, 335, FALSE
	setmetatile 12, 6, 338, FALSE
	setmetatile 11, 7, 340, FALSE
	setmetatile 10, 8, 342, FALSE
	return

Strandstad_Gym_Movement_Kijk1:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

Strandstad_Gym_Movement_Terug1:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end

Strandstad_Gym_EventScript_Poort1::
	lockall
	delay 12
	playse SE_SUCCESS
	delay 20
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Strandstad_Gym_Movement_Kijk1
	waitmovement 0
	playse SE_UNLOCK
	setmetatile 9, 1, 333, TRUE
	setmetatile 9, 2, 335, FALSE
	special DrawWholeMapView
	delay 30
	applymovement LOCALID_CAMERA, Strandstad_Gym_Movement_Terug1
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Strandstad_Gym_Poort2_Open:
	setmetatile 26, 7, 89, FALSE
	setmetatile 26, 8, 163, FALSE
	setmetatile 24, 9, 343, FALSE
	setmetatile 26, 9, 344, FALSE
	setmetatile 25, 10, 345, FALSE
	return

Strandstad_Gym_EventScript_Poort2::
	lockall
	delay 12
	playse SE_SUCCESS
	delay 20
	playse SE_UNLOCK
	setmetatile 26, 7, 89, FALSE
	setmetatile 26, 8, 163, FALSE
	special DrawWholeMapView
	delay 30
	releaseall
	end

Strandstad_Gym_Poort3_Open:
	setmetatile 31, 1, 334, TRUE
	setmetatile 31, 2, 336, FALSE
	setmetatile 35, 5, 337, FALSE
	setmetatile 34, 6, 339, FALSE
	setmetatile 36, 6, 339, FALSE
	setmetatile 35, 7, 341, FALSE
	return

Strandstad_Gym_EventScript_Poort3::
	lockall
	delay 12
	playse SE_SUCCESS
	delay 20
	playse SE_UNLOCK
	setmetatile 31, 1, 334, TRUE
	setmetatile 31, 2, 336, FALSE
	special DrawWholeMapView
	delay 30
	goto Strandstad_Gym_EventScript_Vlinders

Strandstad_Gym_EventScript_Vlinders::
	msgbox Strandstad_Gym_Text_Liggen, MSGBOX_DEFAULT
	closemessage
	playse SE_M_CHARM
	special Stoet_Cocons
	delay 70
	setvar VAR_0x8004, 6
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	setvar VAR_0x8004, 5
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	setvar VAR_0x8004, 4
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	setvar VAR_0x8004, 3
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	setvar VAR_0x8004, 2
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	setvar VAR_0x8004, 1
	special Stoet_Vlinder
	playse SE_BALL_OPEN
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Uitkomen
	delay 22
	waitmovement 0
	delay 10
	playse SE_APPLAUSE
	setvar VAR_0x8004, 6
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans0
	delay 14
	setvar VAR_0x8004, 5
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans1
	delay 14
	setvar VAR_0x8004, 4
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans0
	delay 14
	setvar VAR_0x8004, 3
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans1
	delay 14
	setvar VAR_0x8004, 2
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans0
	delay 14
	setvar VAR_0x8004, 1
	special Stoet_Vlinder
	applymovement VAR_0x8005, Strandstad_Gym_Movement_Dans1
	delay 14
	waitmovement 0
	removeobject 7
	removeobject 8
	removeobject 9
	removeobject 10
	removeobject 11
	removeobject 12
	msgbox Strandstad_Gym_Text_Weg, MSGBOX_DEFAULT
	releaseall
	end

Strandstad_Gym_Movement_Uitkomen:
	jump_in_place_down
	walk_in_place_fast_down
	walk_in_place_fast_down
	step_end

Strandstad_Gym_Movement_Dans0:
	walk_in_place_fast_left
	walk_in_place_fast_right
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	set_invisible
	step_end

Strandstad_Gym_Movement_Dans1:
	walk_in_place_fast_left
	walk_in_place_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_up
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_up
	set_invisible
	step_end

Strandstad_Gym_EventScript_Danser1::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Klaar1
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten0
	goto_if_defeated TRAINER_SIELO_JOAO, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_JOAO, Strandstad_Gym_Text_JoaoDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar1:
	msgbox Strandstad_Gym_Text_Klaar1, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser2::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL1, Strandstad_Gym_EventScript_Klaar2
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten0
	goto_if_defeated TRAINER_SIELO_BIA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_BIA, Strandstad_Gym_Text_BiaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar2:
	msgbox Strandstad_Gym_Text_Klaar2, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser3::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Klaar3
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten1
	goto_if_defeated TRAINER_SIELO_CAETANO, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_CAETANO, Strandstad_Gym_Text_CaetanoDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar3:
	msgbox Strandstad_Gym_Text_Klaar3, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser4::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Klaar4
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten1
	goto_if_defeated TRAINER_SIELO_IRACEMA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser4, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_IRACEMA, Strandstad_Gym_Text_IracemaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar4:
	msgbox Strandstad_Gym_Text_Klaar4, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser5::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Klaar5
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten1
	goto_if_defeated TRAINER_SIELO_ZECA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser5, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_ZECA, Strandstad_Gym_Text_ZecaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar5:
	msgbox Strandstad_Gym_Text_Klaar5, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser6::
	lock
	faceplayer
	goto_if_set FLAG_STOET_ZAAL2, Strandstad_Gym_EventScript_Klaar6
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten1
	goto_if_defeated TRAINER_SIELO_LUANA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser6, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_LUANA, Strandstad_Gym_Text_LuanaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Klaar6:
	msgbox Strandstad_Gym_Text_Klaar6, MSGBOX_DEFAULT
	release
	end

Strandstad_Gym_EventScript_Danser7::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_OTAVIO, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser7, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_OTAVIO, Strandstad_Gym_Text_OtavioDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Danser8::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_DALVA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser8, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_DALVA, Strandstad_Gym_Text_DalvaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Danser9::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_TINO, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser9, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_TINO, Strandstad_Gym_Text_TinoDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Danser10::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_NINA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser10, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_NINA, Strandstad_Gym_Text_NinaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Danser11::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_RAFINHA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser11, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_RAFINHA, Strandstad_Gym_Text_RafinhaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_Danser12::
	lock
	faceplayer
	special Stoet_InStoet
	goto_if_eq VAR_RESULT, TRUE, Strandstad_Gym_EventScript_Loslaten2
	goto_if_defeated TRAINER_SIELO_CELIA, Strandstad_Gym_EventScript_SluitAan
	msgbox Strandstad_Gym_Text_Danser12, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_CELIA, Strandstad_Gym_Text_CeliaDefeat
	goto Strandstad_Gym_EventScript_SluitAan

Strandstad_Gym_EventScript_SluitAan:
	closemessage
	playse SE_M_CHARM
	applymovement VAR_LAST_TALKED, Strandstad_Gym_Movement_Hop
	waitmovement 0
	special Stoet_SluitAan
	release
	end

Strandstad_Gym_Movement_Hop:
	jump_in_place_down
	step_end

Strandstad_Gym_EventScript_Loslaten0::
	msgbox Strandstad_Gym_Text_Loslaten, MSGBOX_YESNO
	goto Strandstad_Gym_EventScript_Opnieuw0

Strandstad_Gym_EventScript_Bord0::
	lockall
	msgbox Strandstad_Gym_Text_Bord, MSGBOX_YESNO
Strandstad_Gym_EventScript_Opnieuw0:
	goto_if_eq VAR_RESULT, NO, Strandstad_Gym_EventScript_Niet
	closemessage
	playse SE_M_GUST
	warpsilent MAP_STRANDSTAD_GYM, 7, 30
	waitstate
	releaseall
	end

Strandstad_Gym_EventScript_Loslaten1::
	msgbox Strandstad_Gym_Text_Loslaten, MSGBOX_YESNO
	goto Strandstad_Gym_EventScript_Opnieuw1

Strandstad_Gym_EventScript_Bord1::
	lockall
	msgbox Strandstad_Gym_Text_Bord, MSGBOX_YESNO
Strandstad_Gym_EventScript_Opnieuw1:
	goto_if_eq VAR_RESULT, NO, Strandstad_Gym_EventScript_Niet
	closemessage
	playse SE_M_GUST
	warpsilent MAP_STRANDSTAD_GYM, 7, 11
	waitstate
	releaseall
	end

Strandstad_Gym_EventScript_Loslaten2::
	msgbox Strandstad_Gym_Text_Loslaten, MSGBOX_YESNO
	goto Strandstad_Gym_EventScript_Opnieuw2

Strandstad_Gym_EventScript_Bord2::
	lockall
	msgbox Strandstad_Gym_Text_Bord, MSGBOX_YESNO
Strandstad_Gym_EventScript_Opnieuw2:
	goto_if_eq VAR_RESULT, NO, Strandstad_Gym_EventScript_Niet
	closemessage
	playse SE_M_GUST
	warpsilent MAP_STRANDSTAD_GYM, 30, 14
	waitstate
	releaseall
	end

Strandstad_Gym_EventScript_Niet:
	releaseall
	end

Strandstad_Gym_EventScript_Ingang::
	lockall
	goto_if_unset FLAG_STOET_ZAAL3, Strandstad_Gym_EventScript_Dicht
	playse SE_DOOR
	warp MAP_STRANDSTAD_GYM, 35, 25
	waitstate
	releaseall
	end

Strandstad_Gym_EventScript_Dicht:
	msgbox Strandstad_Gym_Text_Dicht, MSGBOX_DEFAULT
	releaseall
	end

Strandstad_Gym_EventScript_Uitgang::
	lockall
	playse SE_DOOR
	warp MAP_STRANDSTAD_GYM, 5, 24
	waitstate
	releaseall
	end

Strandstad_Gym_EventScript_Npc1::
	msgbox Strandstad_Gym_Text_Npc1, MSGBOX_NPC
	end

Strandstad_Gym_EventScript_Wagen1::
	lockall
	playmoncry SPECIES_SNOM, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen2::
	lockall
	playmoncry SPECIES_COMBEE, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen3::
	lockall
	playmoncry SPECIES_CATERPIE, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen4::
	lockall
	playmoncry SPECIES_YANMA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen5::
	lockall
	playmoncry SPECIES_DURANT, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen6::
	lockall
	playmoncry SPECIES_VENIPEDE, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen7::
	lockall
	playmoncry SPECIES_WHIRLIPEDE, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen8::
	lockall
	playmoncry SPECIES_PARAS, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen9::
	lockall
	playmoncry SPECIES_KRICKETOT, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen10::
	lockall
	playmoncry SPECIES_LEDYBA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen11::
	lockall
	playmoncry SPECIES_LEDYBA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen12::
	lockall
	playmoncry SPECIES_LARVESTA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen13::
	lockall
	playmoncry SPECIES_VOLCARONA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen14::
	lockall
	playmoncry SPECIES_LARVESTA, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Wagen15::
	lockall
	playmoncry SPECIES_LEDIAN, CRY_MODE_NORMAL
	waitmoncry
	releaseall
	end

Strandstad_Gym_EventScript_Podium::
	msgbox Strandstad_Gym_Text_Podium, MSGBOX_SIGN
	end

Strandstad_Gym_Text_Liggen:
	.string "The caterpillar is complete. It\n"
	.string "lies down on the floor.\p"
	.string "Nobody told you about this part.$"

Strandstad_Gym_Text_Weg:
	.string "They have been working on those\n"
	.string "wings since last carnival.$"

Strandstad_Gym_Text_JoaoDefeat:
	.string "Good. A leg should not lead.$"

Strandstad_Gym_Text_Klaar1:
	.string "We'll keep the drums warm. Go on!$"

Strandstad_Gym_Text_Danser1:
	.string "Finally, somebody to follow! I\n"
	.string "have been standing here dressed as\l"
	.string "a leg.\p"
	.string "But I only follow people who can\n"
	.string "win.$"

Strandstad_Gym_Text_BiaDefeat:
	.string "The parasol goes down.$"

Strandstad_Gym_Text_Klaar2:
	.string "That was only two of us. Imagine\n"
	.string "six!$"

Strandstad_Gym_Text_Danser2:
	.string "The line follows the parasol. That\n"
	.string "is how a parade works.\p"
	.string "Show me you can keep up with it.$"

Strandstad_Gym_Text_CaetanoDefeat:
	.string "Man overboard.$"

Strandstad_Gym_Text_Klaar3:
	.string "A sailor always knows his way out.\n"
	.string "This time somebody else did.$"

Strandstad_Gym_Text_Danser3:
	.string "I danced in from the harbor. The\n"
	.string "wrong harbor, but the right party.\p"
	.string "My crew has sea legs. A lot of\n"
	.string "legs.$"

Strandstad_Gym_Text_IracemaDefeat:
	.string "One feather loose. I can live with\n"
	.string "that.$"

Strandstad_Gym_Text_Klaar4:
	.string "Bugs have scales, not feathers. I\n"
	.string "found out after I glued them on.$"

Strandstad_Gym_Text_Danser4:
	.string "Watch the wings, honey. They took\n"
	.string "me a week.\p"
	.string "Let's see what yours can do.$"

Strandstad_Gym_Text_ZecaDefeat:
	.string "Now I'm hungry and beaten.$"

Strandstad_Gym_Text_Klaar5:
	.string "I have found the food. It was\n"
	.string "behind the float.$"

Strandstad_Gym_Text_Danser5:
	.string "Is there food at the end of this\n"
	.string "line? No?\p"
	.string "Then at least help me work up an\n"
	.string "appetite.$"

Strandstad_Gym_Text_LuanaDefeat:
	.string "The Yanma was wrong.$"

Strandstad_Gym_Text_Klaar6:
	.string "I told the Yanma everything.$"

Strandstad_Gym_Text_Danser6:
	.string "I was hiding by the Yanma. It's a\n"
	.string "good listener.\p"
	.string "It says I can take you.$"

Strandstad_Gym_Text_OtavioDefeat:
	.string "A strong line. Hardly a smudge.$"

Strandstad_Gym_Text_Danser7:
	.string "Art is a line. Today it is a line\n"
	.string "with legs.\p"
	.string "Let us see whether yours is worth\n"
	.string "standing in.$"

Strandstad_Gym_Text_DalvaDefeat:
	.string "It wasn't the shoes.$"

Strandstad_Gym_Text_Danser8:
	.string "I wore the wrong shoes. I did\n"
	.string "bring the right Pokémon.$"

Strandstad_Gym_Text_TinoDefeat:
	.string "There. It moved again.$"

Strandstad_Gym_Text_Danser9:
	.string "I have been in this line since\n"
	.string "1974. It has moved a little.\p"
	.string "Nobody has gotten me out of it\n"
	.string "yet.$"

Strandstad_Gym_Text_NinaDefeat:
	.string "That one I felt.$"

Strandstad_Gym_Text_Danser10:
	.string "They gave me the back of the\n"
	.string "costume. I can't see a thing in\l"
	.string "there.\p"
	.string "My Pokémon can.$"

Strandstad_Gym_Text_RafinhaDefeat:
	.string "Don't tell my brother.$"

Strandstad_Gym_Text_Danser11:
	.string "Hands on shoulders, right? I\n"
	.string "practiced on my brother.\p"
	.string "Battling too. He won.$"

Strandstad_Gym_Text_CeliaDefeat:
	.string "Segment six is out of tune.$"

Strandstad_Gym_Text_Danser12:
	.string "If anyone asks, I'm segment six.\p"
	.string "Segment six also conducts the\n"
	.string "band.$"

Strandstad_Gym_Text_Loslaten:
	.string "Stuck? We can all let go and start\n"
	.string "this room over.$"

Strandstad_Gym_Text_Bord:
	.string "A sign with an arrow going in a\n"
	.string "circle. The line lets go and\l"
	.string "everyone returns to their spot.\p"
	.string "Start this room over?$"

Strandstad_Gym_Text_Dicht:
	.string "Backstage. A note says:\n"
	.string "Butterflies only.$"

Strandstad_Gym_Text_Npc1:
	.string "Happy carnival! Beat a dancer and\n"
	.string "they will join your line. Beat\l"
	.string "them once and they stay beaten.\p"
	.string "Every drum of a color has to be\n"
	.string "stepped on at the same time. The\l"
	.string "curtain does the rest.\p"
	.string "And you cannot walk through your\n"
	.string "own line. People have tried. There\l"
	.string "was a lot of apologizing.$"

Strandstad_Gym_Text_Podium:
	.string "Reserved for the Gym Leader.\n"
	.string "Somebody has already spilled\l"
	.string "confetti on it.$"

