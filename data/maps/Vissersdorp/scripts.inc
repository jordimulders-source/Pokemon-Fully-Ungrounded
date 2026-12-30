@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Vissersdorp_MapScripts::
	.byte 0

Vissersdorp_EventScript_Npc1::
	msgbox Vissersdorp_Text_Npc1, MSGBOX_NPC
	end

Vissersdorp_EventScript_Npc2::
	msgbox Vissersdorp_Text_Npc2, MSGBOX_NPC
	end

Vissersdorp_EventScript_Npc3::
	msgbox Vissersdorp_Text_Npc3, MSGBOX_NPC
	end

Vissersdorp_EventScript_Npc4::
	msgbox Vissersdorp_Text_Npc4, MSGBOX_NPC
	end

Vissersdorp_EventScript_Npc5::
	msgbox Vissersdorp_Text_Npc5, MSGBOX_NPC
	end

Vissersdorp_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_VISSERSDORP, Vissersdorp_EventScript_GeefKlaar
	msgbox Vissersdorp_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_BLIZZARD
	giveitem ITEM_NEVER_MELT_ICE
	setflag FLAG_SIELO_VISSERSDORP
Vissersdorp_EventScript_GeefKlaar:
	msgbox Vissersdorp_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Vissersdorp_EventScript_Sign1::
	msgbox Vissersdorp_Text_Sign1, MSGBOX_SIGN
	end

Vissersdorp_Text_Npc1:
	.string "You walked here? Nobody walks\n"
	.string "here. We only have a road because\l"
	.string "somebody once wanted to leave.$"

Vissersdorp_Text_Npc2:
	.string "Two boats go out in the morning.\n"
	.string "Two come back. That is all the\l"
	.string "news we need.$"

Vissersdorp_Text_Npc3:
	.string "I found a shell with somebody in\n"
	.string "it. We both said sorry.$"

Vissersdorp_Text_Npc4:
	.string "The houses are round so the wind\n"
	.string "has nothing to hold on to. My hat\l"
	.string "was not round.$"

Vissersdorp_Text_Npc5:
	.string "Pelipper: Peeeh.$"

Vissersdorp_Text_Geef:
	.string "So you walked all the way to the\n"
	.string "end of the road, and then along\l"
	.string "the pier as well. I like that.\p"
	.string "I pulled this out of the sea last\n"
	.string "winter. I never dared to open it.$"

Vissersdorp_Text_GeefKlaar:
	.string "That explains why the fish next to\n"
	.string "it were already frozen.$"

Vissersdorp_Text_Sign1:
	.string "Último Puerto\n"
	.string "North: Mercanoa$"

