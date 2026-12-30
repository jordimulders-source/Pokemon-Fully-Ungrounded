@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Krimpwereld_MapScripts::
	.byte 0

Krimpwereld_EventScript_Npc1::
	msgbox Krimpwereld_Text_Npc1, MSGBOX_NPC
	end

Krimpwereld_EventScript_Npc2::
	msgbox Krimpwereld_Text_Npc2, MSGBOX_NPC
	end

Krimpwereld_EventScript_Tadeo::
	trainerbattle_single TRAINER_SIELO_TADEO, Krimpwereld_Text_TadeoIntro, Krimpwereld_Text_TadeoDefeat
	msgbox Krimpwereld_Text_TadeoPost, MSGBOX_AUTOCLOSE
	end

Krimpwereld_EventScript_Sign1::
	msgbox Krimpwereld_Text_Sign1, MSGBOX_SIGN
	end

Krimpwereld_EventScript_Sign2::
	msgbox Krimpwereld_Text_Sign2, MSGBOX_SIGN
	end

Krimpwereld_Text_Npc1:
	.string "I climbed a flower and now I live\n"
	.string "up there. I came down for lunch.$"

Krimpwereld_Text_Npc2:
	.string "The flowers are normal. I measured\n"
	.string "them. Then I measured the ruler.$"

Krimpwereld_Text_TadeoIntro:
	.string "Either the bugs are very big here\n"
	.string "or I am having a bad day!$"

Krimpwereld_Text_TadeoDefeat:
	.string "A bad day, then.$"

Krimpwereld_Text_TadeoPost:
	.string "I was taller this morning. I have\n"
	.string "marks on a mushroom to prove it.$"

Krimpwereld_Text_Sign1:
	.string "Hormiga Fields\n"
	.string "West: Garganta Falls$"

Krimpwereld_Text_Sign2:
	.string "Hormiga Fields\n"
	.string "East: Marea Coast$"

