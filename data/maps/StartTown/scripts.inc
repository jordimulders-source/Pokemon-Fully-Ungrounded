@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
StartTown_MapScripts::
	.byte 0

StartTown_EventScript_Scientist::
	lock
	faceplayer
	goto_if_set FLAG_SYS_POKEMON_GET, StartTown_EventScript_ScientistLater
	msgbox StartTown_Text_ScientistIntro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special ChooseStarter
	waitstate
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_SYS_POKEDEX_GET
	setflag FLAG_ADVENTURE_STARTED
	setvar VAR_SIELO_STARTER, 1
	bufferpartymonnick STR_VAR_1, 0
	playfanfare MUS_OBTAIN_ITEM
	message StartTown_Text_ReceivedStarter
	waitfanfare
	waitmessage
	msgbox StartTown_Text_ScientistBalls, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 10
	giveitem ITEM_POTION, 5
	msgbox StartTown_Text_ScientistLater, MSGBOX_DEFAULT
	release
	end

StartTown_EventScript_ScientistLater::
	msgbox StartTown_Text_ScientistLater, MSGBOX_DEFAULT
	release
	end

StartTown_EventScript_StopWest::
	lockall
	msgbox StartTown_Text_Stop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Right
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopEast::
	lockall
	msgbox StartTown_Text_Stop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Left
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopPass::
	lockall
	msgbox StartTown_Text_StopPass, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Right
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopJungle::
	lockall
	msgbox StartTown_Text_StopJungle, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Sielo_Movement_Up
	waitmovement 0
	releaseall
	end

Sielo_Movement_Up::
	walk_up
	walk_up
	step_end

StartTown_Movement_Right:
	walk_right
	walk_right
	step_end

StartTown_Movement_Left:
	walk_left
	walk_left
	step_end

StartTown_EventScript_Npc2::
	msgbox StartTown_Text_Npc2, MSGBOX_NPC
	end

StartTown_EventScript_Npc3::
	msgbox StartTown_Text_Npc3, MSGBOX_NPC
	end

StartTown_EventScript_Npc4::
	msgbox StartTown_Text_Npc4, MSGBOX_NPC
	end

StartTown_EventScript_Npc5::
	msgbox StartTown_Text_Npc5, MSGBOX_NPC
	end

StartTown_EventScript_Npc6::
	msgbox StartTown_Text_Npc6, MSGBOX_NPC
	end

StartTown_EventScript_Npc7::
	msgbox StartTown_Text_Npc7, MSGBOX_NPC
	end

StartTown_EventScript_Npc8::
	msgbox StartTown_Text_Npc8, MSGBOX_NPC
	end

StartTown_Text_Npc2:
	.string "Fresh today! Well, fresh this\n"
	.string "week.$"

StartTown_Text_Npc3:
	.string "I can hold my breath under the\n"
	.string "fountain for ten seconds! The\l"
	.string "guard counted nine.$"

StartTown_Text_Npc4:
	.string "The blue stall has the better\n"
	.string "fruit. The red stall has the\l"
	.string "better gossip.$"

StartTown_Text_Npc5:
	.string "Three terraces of stairs, and they\n"
	.string "built the POKéMON CENTER at the\l"
	.string "bottom.$"

StartTown_Text_Npc6:
	.string "From up here you can see both\n"
	.string "roads. The snow is to the east,\l"
	.string "the salt to the west.$"

StartTown_Text_Npc7:
	.string "That building was put up in one\n"
	.string "summer. The colours were chosen in\l"
	.string "one afternoon.$"

StartTown_Text_Npc8:
	.string "My ball rolled down the stairs.\n"
	.string "All the stairs.$"

StartTown_Text_ScientistIntro:
	.string "Ah, someone without a POKéMON!\n"
	.string "Perfect.\p"
	.string "I have three of them here and only\n"
	.string "two hands. Would you take one off\l"
	.string "me?\p"
	.string "Have a good look and pick the one\n"
	.string "you like.$"

StartTown_Text_ReceivedStarter:
	.string "{PLAYER} received {STR_VAR_1}!$"

StartTown_Text_ScientistBalls:
	.string "You two look good together. Here,\n"
	.string "take these as well. There is\l"
	.string "plenty of tall grass outside town.$"

StartTown_Text_ScientistLater:
	.string "West of town is the high plain,\n"
	.string "and behind that the salt flat.\p"
	.string "East of town the road climbs up to\n"
	.string "the snow. Both ways are fine.\l"
	.string "Neither is flat.$"

StartTown_Text_StopPass:
	.string "The high pass is snowed in on this\n"
	.string "side. They say it can be crossed\l"
	.string "from the desert village.$"

StartTown_Text_StopJungle:
	.string "The stairs down to the jungle are\n"
	.string "closed until somebody has walked\l"
	.string "them from below. Nobody has\l"
	.string "volunteered.$"

StartTown_Text_Stop:
	.string "The scientist on the square is\n"
	.string "waving at you. Better see what\l"
	.string "that is about first.$"

