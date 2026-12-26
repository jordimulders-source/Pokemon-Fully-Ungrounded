@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kruinwoud_MapScripts::
	.byte 0

Kruinwoud_EventScript_Npc1::
	msgbox Kruinwoud_Text_Npc1, MSGBOX_NPC
	end

Kruinwoud_EventScript_Npc2::
	msgbox Kruinwoud_Text_Npc2, MSGBOX_NPC
	end

Kruinwoud_EventScript_Npc3::
	msgbox Kruinwoud_Text_Npc3, MSGBOX_NPC
	end

Kruinwoud_EventScript_Npc4::
	msgbox Kruinwoud_Text_Npc4, MSGBOX_NPC
	end

Kruinwoud_EventScript_Wild::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DRAGONAIR, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_DRAGONAIR, 60
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Kruinwoud_EventScript_WildKlaar
	setflag FLAG_SIELO_KRUINWOUD_DAL
	removeobject VAR_LAST_TALKED
Kruinwoud_EventScript_WildKlaar:
	release
	end

Kruinwoud_EventScript_Sign1::
	msgbox Kruinwoud_Text_Sign1, MSGBOX_SIGN
	end

Kruinwoud_EventScript_Sign2::
	msgbox Kruinwoud_Text_Sign2, MSGBOX_SIGN
	end

Kruinwoud_Text_Npc1:
	.string "Stand still! Something rare just\n"
	.string "landed on you!\p"
	.string "No. Leaf.\p"
	.string "The rare ones live upstairs. I am\n"
	.string "not good with stairs. Or lianas.$"

Kruinwoud_Text_Npc2:
	.string "Each big tree has its own colour,\n"
	.string "and it looks the same from above.\p"
	.string "People climb up, walk about and\n"
	.string "jump down a hole. I look at the\l"
	.string "crown first. I am too old to land\l"
	.string "just anywhere.$"

Kruinwoud_Text_Npc3:
	.string "Pink leaves come down the stream\n"
	.string "after rain. There is no pink tree\l"
	.string "anywhere on this path. I have\l"
	.string "walked it eleven times.$"

Kruinwoud_Text_Npc4:
	.string "Slakoth: ...Slaaa.$"

Kruinwoud_Text_Sign1:
	.string "Kruinwoud\n"
	.string "South: Verdronken Woud$"

Kruinwoud_Text_Sign2:
	.string "Kruinwoud\n"
	.string "North: Tafelberg$"

