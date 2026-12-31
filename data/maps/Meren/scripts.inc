@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Meren_MapScripts::
	.byte 0

Meren_EventScript_Npc1::
	msgbox Meren_Text_Npc1, MSGBOX_NPC
	end

Meren_EventScript_Npc2::
	msgbox Meren_Text_Npc2, MSGBOX_NPC
	end

Meren_EventScript_Npc3::
	msgbox Meren_Text_Npc3, MSGBOX_NPC
	end

Meren_EventScript_Evaristo::
	trainerbattle_single TRAINER_SIELO_EVARISTO, Meren_Text_EvaristoIntro, Meren_Text_EvaristoDefeat
	msgbox Meren_Text_EvaristoPost, MSGBOX_AUTOCLOSE
	end

Meren_EventScript_Noelia::
	trainerbattle_single TRAINER_SIELO_NOELIA, Meren_Text_NoeliaIntro, Meren_Text_NoeliaDefeat
	msgbox Meren_Text_NoeliaPost, MSGBOX_AUTOCLOSE
	end

Meren_EventScript_Sign1::
	msgbox Meren_Text_Sign1, MSGBOX_SIGN
	end

Meren_EventScript_Sign2::
	msgbox Meren_Text_Sign2, MSGBOX_SIGN
	end

Meren_EventScript_Sign3::
	msgbox Meren_Text_Sign3, MSGBOX_SIGN
	end

Meren_Text_Npc1:
	.string "I rent out the cabins. The view is\n"
	.string "included, the roof is extra.$"

Meren_Text_Npc2:
	.string "I threw bread in the lake and\n"
	.string "something said thank you.$"

Meren_Text_Npc3:
	.string "Ducklett: Kwa?$"

Meren_Text_EvaristoIntro:
	.string "Shh! You are scaring the fish!\n"
	.string "...There are no fish. Fight me\l"
	.string "instead!$"

Meren_Text_EvaristoDefeat:
	.string "The fish were rooting for you.$"

Meren_Text_EvaristoPost:
	.string "I had one this big. I say that\n"
	.string "about every one.$"

Meren_Text_NoeliaIntro:
	.string "I run around the big lake every\n"
	.string "morning. You are standing on the\l"
	.string "finish line!$"

Meren_Text_NoeliaDefeat:
	.string "A new personal worst.$"

Meren_Text_NoeliaPost:
	.string "Seven kilometres. Six if you count\n"
	.string "the shortcut, and I do.$"

Meren_Text_Sign1:
	.string "Chocolago\n"
	.string "West: Hielo Viejo$"

Meren_Text_Sign2:
	.string "Chocolago\n"
	.string "East: Malbeca$"

Meren_Text_Sign3:
	.string "Chocolago\n"
	.string "North: Dientes Blancos$"

