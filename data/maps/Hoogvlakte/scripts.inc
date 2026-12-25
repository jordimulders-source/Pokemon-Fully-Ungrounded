@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Hoogvlakte_MapScripts::
	.byte 0

Hoogvlakte_EventScript_Fisherman::
	lock
	faceplayer
	checkitem ITEM_OLD_ROD
	goto_if_eq VAR_RESULT, TRUE, Hoogvlakte_EventScript_FishermanDone
	msgbox Hoogvlakte_Text_FishermanRod, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
Hoogvlakte_EventScript_FishermanDone::
	msgbox Hoogvlakte_Text_FishermanDone, MSGBOX_DEFAULT
	release
	end

Hoogvlakte_EventScript_Npc1::
	msgbox Hoogvlakte_Text_Npc1, MSGBOX_NPC
	end

Hoogvlakte_EventScript_Benito::
	trainerbattle_single TRAINER_SIELO_BENITO, Hoogvlakte_Text_BenitoIntro, Hoogvlakte_Text_BenitoDefeat
	msgbox Hoogvlakte_Text_BenitoPost, MSGBOX_AUTOCLOSE
	end

Hoogvlakte_EventScript_Ines::
	trainerbattle_single TRAINER_SIELO_INES, Hoogvlakte_Text_InesIntro, Hoogvlakte_Text_InesDefeat
	msgbox Hoogvlakte_Text_InesPost, MSGBOX_AUTOCLOSE
	end

Hoogvlakte_EventScript_Mateo::
	trainerbattle_single TRAINER_SIELO_MATEO, Hoogvlakte_Text_MateoIntro, Hoogvlakte_Text_MateoDefeat
	msgbox Hoogvlakte_Text_MateoPost, MSGBOX_AUTOCLOSE
	end

Hoogvlakte_EventScript_Sign1::
	msgbox Hoogvlakte_Text_Sign1, MSGBOX_SIGN
	end

Hoogvlakte_EventScript_Sign2::
	msgbox Hoogvlakte_Text_Sign2, MSGBOX_SIGN
	end

Hoogvlakte_Text_Npc1:
	.string "The path splits further on. Follow\n"
	.string "the road for the salt flat, or go\l"
	.string "through the old rail tunnel up on\l"
	.string "the ledge.$"

Hoogvlakte_Text_BenitoIntro:
	.string "I walked all day to get here! Now\n"
	.string "I want to see you sit down!$"

Hoogvlakte_Text_BenitoDefeat:
	.string "I am sitting. Well done.$"

Hoogvlakte_Text_BenitoPost:
	.string "The thin air gets everyone in the\n"
	.string "end.$"

Hoogvlakte_Text_InesIntro:
	.string "You stepped on my picnic! Nearly!$"

Hoogvlakte_Text_InesDefeat:
	.string "There goes lunch.$"

Hoogvlakte_Text_InesPost:
	.string "It was only cheese. I will live.$"

Hoogvlakte_Text_MateoIntro:
	.string "I live up here now! It has been\n"
	.string "two days!$"

Hoogvlakte_Text_MateoDefeat:
	.string "I miss my bed.$"

Hoogvlakte_Text_MateoPost:
	.string "The tunnel over there comes out at\n"
	.string "the salt flat. It is dark, so I\l"
	.string "have only heard about it.$"

Hoogvlakte_Text_Sign1:
	.string "Altiplano Trail\n"
	.string "West: the salt flat East: the city$"

Hoogvlakte_Text_Sign2:
	.string "The salt flat is just ahead. Bring\n"
	.string "something for your eyes.$"

Hoogvlakte_Text_FishermanRod:
	.string "I have been sitting here since\n"
	.string "sunrise and caught nothing. It\l"
	.string "must be the rod.\p"
	.string "You take it. I will go on sitting,\n"
	.string "that part I am good at.$"

Hoogvlakte_Text_FishermanDone:
	.string "Face the water and use the rod. If\n"
	.string "nothing bites, look calm. That is\l"
	.string "most of fishing.$"

