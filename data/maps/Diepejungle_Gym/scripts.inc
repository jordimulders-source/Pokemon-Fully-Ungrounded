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
	warp MAP_DIEPEJUNGLE_GYM, 17, 93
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
	step_end

Diepejungle_Gym_EventScript_Npc1::
	msgbox Diepejungle_Gym_Text_Npc1, MSGBOX_NPC
	end

Diepejungle_Gym_EventScript_Npc2::
	msgbox Diepejungle_Gym_Text_Npc2, MSGBOX_NPC
	end

Diepejungle_Gym_EventScript_Npc3::
	msgbox Diepejungle_Gym_Text_Npc3, MSGBOX_NPC
	end

Diepejungle_Gym_EventScript_Npc4::
	msgbox Diepejungle_Gym_Text_Npc4, MSGBOX_NPC
	end

Diepejungle_Gym_EventScript_Bewoner::
	lockall
	playse SE_SELECT
	msgbox Diepejungle_Gym_Text_Bewoner, MSGBOX_DEFAULT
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

Diepejungle_Gym_Text_Npc2:
	.string "Is a planet right in front of you?\n"
	.string "Face it and press A to hop on.\p"
	.string "Then just keep walking. You go\n"
	.string "around your planet, and your\l"
	.string "planet goes around the hole.\p"
	.string "The exit? In the middle.\n"
	.string "Management says it's perfectly\l"
	.string "safe. Management has never used\l"
	.string "it.$"

Diepejungle_Gym_Text_Npc3:
	.string "See the rocks on the outer orbit?\n"
	.string "A planet sails right through. A\l"
	.string "person does not.\p"
	.string "You'd float back here, unharmed\n"
	.string "and slightly embarrassed. So hop\l"
	.string "off in time.\p"
	.string "I knew you were going to ask that.$"

Diepejungle_Gym_Text_Npc4:
	.string "Three of the four ways in are full\n"
	.string "of rocks. So where is the open\l"
	.string "side, and who is going there?\p"
	.string "Sometimes the way in goes back out\n"
	.string "for a bit.\p"
	.string "I've been standing here since\n"
	.string "spring. It is still spring, as\l"
	.string "long as I don't move.$"

Diepejungle_Gym_Text_Bewoner:
	.string "Get your own planet!\p"
	.string "...Sorry. It's one room, it's\n"
	.string "rent-free, and the view changes\l"
	.string "every step you take. I'm not\l"
	.string "sharing it.$"

Diepejungle_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. Back\n"
	.string "in five minutes, says a note. The\l"
	.string "date on it is next year.$"

