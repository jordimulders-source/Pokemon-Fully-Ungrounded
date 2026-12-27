@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Watervalstad_MapScripts::
	.byte 0

Watervalstad_EventScript_Npc1::
	msgbox Watervalstad_Text_Npc1, MSGBOX_NPC
	end

Watervalstad_EventScript_Npc2::
	msgbox Watervalstad_Text_Npc2, MSGBOX_NPC
	end

Watervalstad_EventScript_Npc3::
	msgbox Watervalstad_Text_Npc3, MSGBOX_NPC
	end

Watervalstad_EventScript_Npc4::
	msgbox Watervalstad_Text_Npc4, MSGBOX_NPC
	end

Watervalstad_EventScript_Npc5::
	msgbox Watervalstad_Text_Npc5, MSGBOX_NPC
	end

Watervalstad_EventScript_Npc6::
	msgbox Watervalstad_Text_Npc6, MSGBOX_NPC
	end

Watervalstad_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_WATERVALSTAD, Watervalstad_EventScript_GeefKlaar
	msgbox Watervalstad_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_RAIN_DANCE
	giveitem ITEM_WATER_STONE
	setflag FLAG_SIELO_WATERVALSTAD
Watervalstad_EventScript_GeefKlaar:
	msgbox Watervalstad_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Watervalstad_Text_Npc1:
	.string "Three little falls in town, and\n"
	.string "the big one just up the road. We\l"
	.string "stopped washing the windows years\l"
	.string "ago.$"

Watervalstad_Text_Npc2:
	.string "I have shouted over this water for\n"
	.string "sixty years. People tell me I am\l"
	.string "quite loud in the library.$"

Watervalstad_Text_Npc3:
	.string "You get used to the noise. It is\n"
	.string "when I visit my aunt that I cannot\l"
	.string "sleep.$"

Watervalstad_Text_Npc4:
	.string "The fish fall down three times to\n"
	.string "get here. They look a bit annoyed,\l"
	.string "and I understand that.$"

Watervalstad_Text_Npc5:
	.string "I put a letter in a bottle\n"
	.string "upstairs and ran down to catch it.\l"
	.string "I won. It was addressed to me.$"

Watervalstad_Text_Npc6:
	.string "Ducklett: Kwa!$"

Watervalstad_Text_Geef:
	.string "I study rain. In this town that is\n"
	.string "difficult, because you never know\l"
	.string "if it is raining.\p"
	.string "Take this. It rains when you say\n"
	.string "so. Then at least somebody knows.$"

Watervalstad_Text_GeefKlaar:
	.string "Is it raining now? No? Then it is\n"
	.string "the waterfall. I will write that\l"
	.string "down.$"

