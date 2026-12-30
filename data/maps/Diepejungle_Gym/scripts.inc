@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Diepejungle_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, Diepejungle_Gym_OnResume
	.byte 0

Diepejungle_Gym_OnResume:
	special PlanetenHervat
	end

Diepejungle_Gym_EventScript_Niet::
	releaseall
	end

Diepejungle_Gym_EventScript_Gat0::
	lockall
	setflag FLAG_PLANETEN_ZAAL1
	playse SE_WARP_IN
	fadescreen FADE_TO_BLACK
	warp MAP_DIEPEJUNGLE_GYM, 15, 64
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Gat1::
	lockall
	setflag FLAG_PLANETEN_ZAAL2
	playse SE_WARP_IN
	fadescreen FADE_TO_BLACK
	warp MAP_DIEPEJUNGLE_GYM, 15, 38
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Gat2::
	lockall
	setflag FLAG_PLANETEN_KLAAR
	playse SE_WARP_IN
	fadescreen FADE_TO_BLACK
	warp MAP_DIEPEJUNGLE_GYM, 15, 13
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Terug::
	lockall
	msgbox Diepejungle_Gym_Text_Terug, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_WARP_IN
	warp MAP_DIEPEJUNGLE_GYM, 18, 93
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Ring::
	lockall
	goto_if_set FLAG_PLANETEN_KLAAR, Diepejungle_Gym_EventScript_Ring2
	goto_if_set FLAG_PLANETEN_ZAAL2, Diepejungle_Gym_EventScript_Ring1
	goto_if_set FLAG_PLANETEN_ZAAL1, Diepejungle_Gym_EventScript_Ring0
	msgbox Diepejungle_Gym_Text_RingDicht, MSGBOX_DEFAULT
	releaseall
	end

Diepejungle_Gym_EventScript_Ring0::
	msgbox Diepejungle_Gym_Text_Ring, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_WARP_IN
	warp MAP_DIEPEJUNGLE_GYM, 15, 64
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Ring1::
	msgbox Diepejungle_Gym_Text_Ring, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_WARP_IN
	warp MAP_DIEPEJUNGLE_GYM, 15, 38
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Ring2::
	msgbox Diepejungle_Gym_Text_Ring, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_WARP_IN
	warp MAP_DIEPEJUNGLE_GYM, 15, 13
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Model0::
	lockall
	msgbox Diepejungle_Gym_Text_Model, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_SWITCH
	delay 10
	warp MAP_DIEPEJUNGLE_GYM, 15, 86
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Kijker0::
	lockall
	msgbox Diepejungle_Gym_Text_Kijker, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Diepejungle_Gym_Movement_Kijk0
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Diepejungle_Gym_Movement_Kijk0:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end

Diepejungle_Gym_EventScript_Model1::
	lockall
	msgbox Diepejungle_Gym_Text_Model, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_SWITCH
	delay 10
	warp MAP_DIEPEJUNGLE_GYM, 15, 64
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Kijker1::
	lockall
	msgbox Diepejungle_Gym_Text_Kijker, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Diepejungle_Gym_Movement_Kijk1
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Diepejungle_Gym_Movement_Kijk1:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	walk_fast_up
	walk_fast_up
	walk_fast_up
	delay_16
	delay_16
	delay_16
	delay_16
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end

Diepejungle_Gym_EventScript_Model2::
	lockall
	msgbox Diepejungle_Gym_Text_Model, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	playse SE_SWITCH
	delay 10
	warp MAP_DIEPEJUNGLE_GYM, 15, 38
	waitstate
	releaseall
	end

Diepejungle_Gym_EventScript_Kijker2::
	lockall
	msgbox Diepejungle_Gym_Text_Kijker, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Diepejungle_Gym_EventScript_Niet
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Diepejungle_Gym_Movement_Kijk2
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Diepejungle_Gym_Movement_Kijk2:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	delay_16
	walk_fast_up
	walk_fast_up
	walk_fast_up
	delay_16
	delay_16
	delay_16
	delay_16
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end

Diepejungle_Gym_EventScript_Npc1::
	msgbox Diepejungle_Gym_Text_Npc1, MSGBOX_NPC
	end

Diepejungle_Gym_EventScript_Quillen::
	trainerbattle_single TRAINER_SIELO_QUILLEN, Diepejungle_Gym_Text_QuillenIntro, Diepejungle_Gym_Text_QuillenDefeat
	msgbox Diepejungle_Gym_Text_QuillenPost, MSGBOX_AUTOCLOSE
	end

Diepejungle_Gym_EventScript_Nova::
	trainerbattle_single TRAINER_SIELO_NOVA, Diepejungle_Gym_Text_NovaIntro, Diepejungle_Gym_Text_NovaDefeat
	msgbox Diepejungle_Gym_Text_NovaPost, MSGBOX_AUTOCLOSE
	end

Diepejungle_Gym_EventScript_Cosimo::
	lockall
	playse SE_SELECT
	msgbox Diepejungle_Gym_Text_CosimoIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_SIELO_COSIMO, Diepejungle_Gym_Text_CosimoDefeat
	msgbox Diepejungle_Gym_Text_CosimoPost, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_PLANETEN_COSIMO_WEG
	playse SE_M_ROCK_THROW
	delay 50
	releaseall
	end

Diepejungle_Gym_EventScript_Lucero::
	trainerbattle_single TRAINER_SIELO_LUCERO, Diepejungle_Gym_Text_LuceroIntro, Diepejungle_Gym_Text_LuceroDefeat
	msgbox Diepejungle_Gym_Text_LuceroPost, MSGBOX_AUTOCLOSE
	end

Diepejungle_Gym_EventScript_Estrella::
	lockall
	playse SE_SELECT
	msgbox Diepejungle_Gym_Text_EstrellaIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_SIELO_ESTRELLA, Diepejungle_Gym_Text_EstrellaDefeat
	msgbox Diepejungle_Gym_Text_EstrellaPost, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_PLANETEN_ESTRELLA_WEG
	playse SE_M_ROCK_THROW
	delay 50
	releaseall
	end

Diepejungle_Gym_EventScript_Podium::
	msgbox Diepejungle_Gym_Text_Podium, MSGBOX_SIGN
	end

Diepejungle_Gym_Text_Terug:
	.string "The ring hums. On the other side\n"
	.string "you can see the entrance hall, and\l"
	.string "a very tidy bookcase.\p"
	.string "Step through?$"

Diepejungle_Gym_Text_Ring:
	.string "The ring hums. On the other side\n"
	.string "is the farthest place you have\l"
	.string "reached.\p"
	.string "Step through?$"

Diepejungle_Gym_Text_RingDicht:
	.string "A brass ring with stars in it. It\n"
	.string "only leads to places you have\l"
	.string "already been.\p"
	.string "So far that is this hall.$"

Diepejungle_Gym_Text_Model:
	.string "A little model of this room. Turn\n"
	.string "the crank and every planet goes\l"
	.string "back to where it started.\p"
	.string "Turn it?$"

Diepejungle_Gym_Text_Kijker:
	.string "A big brass telescope. It takes\n"
	.string "coins, but somebody has jammed the\l"
	.string "slot open.\p"
	.string "Look at the black hole?$"

Diepejungle_Gym_Text_Npc1:
	.string "Welcome to the Gym at the end of\n"
	.string "the jungle! It's bigger on the\l"
	.string "inside. We stopped asking.\p"
	.string "Out there nothing moves until you\n"
	.string "do. Every step you take, every\l"
	.string "planet moves up one spot on its\l"
	.string "orbit.\p"
	.string "Stand still and the universe waits\n"
	.string "for you. Take all the time you\l"
	.string "need. Then use it.$"

Diepejungle_Gym_Text_QuillenDefeat:
	.string "Interesting. I will write that\n"
	.string "down in pencil.$"

Diepejungle_Gym_Text_QuillenIntro:
	.string "A visitor! Everybody here already\n"
	.string "knows how it ends. You, I can\l"
	.string "still test things on.$"

Diepejungle_Gym_Text_QuillenPost:
	.string "Is a planet right in front of you?\n"
	.string "Face it and press A to hop on.\l"
	.string "Then just keep walking.\p"
	.string "Your planet sails through the\n"
	.string "rocks. You don't. So look where it\l"
	.string "is going before you get on.\p"
	.string "The first one to come by is not\n"
	.string "always the right one. The exit is\l"
	.string "the hole in the middle.$"

Diepejungle_Gym_Text_NovaDefeat:
	.string "I saw that coming too. I had hoped\n"
	.string "to be wrong.$"

Diepejungle_Gym_Text_NovaIntro:
	.string "I saw you coming. You were on the\n"
	.string "stairs of my mind.$"

Diepejungle_Gym_Text_NovaPost:
	.string "Two planets that travel side by\n"
	.string "side never meet the same rocks at\l"
	.string "the same time.\p"
	.string "So when yours is in trouble, step\n"
	.string "over to the neighbor. You can\l"
	.string "always step back.\p"
	.string "Cosimo lives on the inside. He\n"
	.string "says he likes the quiet.$"

Diepejungle_Gym_Text_CosimoDefeat:
	.string "Hmph. It was getting small anyway.$"

Diepejungle_Gym_Text_CosimoIntro:
	.string "Get your own planet!\p"
	.string "...Fine. If you can beat me, you\n"
	.string "can have a turn on it.$"

Diepejungle_Gym_Text_CosimoPost:
	.string "It's yours. Mind the rocks, it\n"
	.string "goes straight through them every\l"
	.string "time.\p"
	.string "I'll float home and put the kettle\n"
	.string "on.$"

Diepejungle_Gym_Text_LuceroDefeat:
	.string "All right. You may walk past me.$"

Diepejungle_Gym_Text_LuceroIntro:
	.string "Nobody walks past me. The floor is\n"
	.string "not wide enough.$"

Diepejungle_Gym_Text_LuceroPost:
	.string "Almost every planet here is\n"
	.string "heading for a rock. What counts is\l"
	.string "who is next to you just before it\l"
	.string "hits.\p"
	.string "And if the only one next to you is\n"
	.string "farther out? Then you go farther\l"
	.string "out.\p"
	.string "I've been standing here since\n"
	.string "spring. It is still spring, as\l"
	.string "long as I don't move.$"

Diepejungle_Gym_Text_EstrellaDefeat:
	.string "You burn brighter than I thought.$"

Diepejungle_Gym_Text_EstrellaIntro:
	.string "You came all this way in, just to\n"
	.string "stand on my doorstep?\p"
	.string "Then we battle. The planet waits.\n"
	.string "So does everything else.$"

Diepejungle_Gym_Text_EstrellaPost:
	.string "Take my planet, I know the way\n"
	.string "home by heart.\p"
	.string "Don't unpack, though. There is a\n"
	.string "rock on this orbit too.$"

Diepejungle_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. Back\n"
	.string "in five minutes, says a note. The\l"
	.string "date on it is next year.$"

