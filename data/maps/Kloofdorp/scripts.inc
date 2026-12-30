@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kloofdorp_MapScripts::
	.byte 0

Kloofdorp_EventScript_Npc1::
	msgbox Kloofdorp_Text_Npc1, MSGBOX_NPC
	end

Kloofdorp_EventScript_Npc2::
	msgbox Kloofdorp_Text_Npc2, MSGBOX_NPC
	end

Kloofdorp_EventScript_Npc3::
	msgbox Kloofdorp_Text_Npc3, MSGBOX_NPC
	end

Kloofdorp_EventScript_Npc4::
	msgbox Kloofdorp_Text_Npc4, MSGBOX_NPC
	end

Kloofdorp_EventScript_Npc5::
	msgbox Kloofdorp_Text_Npc5, MSGBOX_NPC
	end

Kloofdorp_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_KLOOFDORP, Kloofdorp_EventScript_GeefKlaar
	msgbox Kloofdorp_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_STEALTH_ROCK
	setflag FLAG_SIELO_KLOOFDORP
Kloofdorp_EventScript_GeefKlaar:
	msgbox Kloofdorp_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Kloofdorp_EventScript_Sign1::
	msgbox Kloofdorp_Text_Sign1, MSGBOX_SIGN
	end

Kloofdorp_EventScript_Sign2::
	msgbox Kloofdorp_Text_Sign2, MSGBOX_SIGN
	end

Kloofdorp_Text_Npc1:
	.string "We built the first houses at the\n"
	.string "bottom. Then the river came. Now\l"
	.string "we build upwards and the river can\l"
	.string "knock.$"

Kloofdorp_Text_Npc2:
	.string "I live on the top shelf. My sister\n"
	.string "lives on the bottom shelf. We talk\l"
	.string "with a bucket and a rope.$"

Kloofdorp_Text_Npc3:
	.string "I rolled a potato down from the\n"
	.string "top field. It made it all the way\l"
	.string "to the canyon. I followed it home.$"

Kloofdorp_Text_Npc4:
	.string "Every family has one terrace. Ours\n"
	.string "is the narrow one. We grow\l"
	.string "carrots. Standing up.$"

Kloofdorp_Text_Npc5:
	.string "Nobody here uses a ladder. You\n"
	.string "take the stairs, like a normal\l"
	.string "cliff.$"

Kloofdorp_Text_Geef:
	.string "You came up all those stairs? With\n"
	.string "those shoes? You have earned\l"
	.string "something.\p"
	.string "I found this at the bottom of the\n"
	.string "canyon. It fell on my foot.$"

Kloofdorp_Text_GeefKlaar:
	.string "Leave a few sharp stones on the\n"
	.string "floor and let them come to you. My\l"
	.string "wife does it with the laundry.$"

Kloofdorp_Text_Sign1:
	.string "Kloofdorp\n"
	.string "East: Cumbia Canyon$"

Kloofdorp_Text_Sign2:
	.string "Kloofdorp\n"
	.string "West: Wijnvallei$"

