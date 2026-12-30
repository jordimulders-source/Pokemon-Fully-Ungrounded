@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Gletsjer_MapScripts::
	.byte 0

Gletsjer_EventScript_Npc1::
	msgbox Gletsjer_Text_Npc1, MSGBOX_NPC
	end

Gletsjer_EventScript_Npc2::
	msgbox Gletsjer_Text_Npc2, MSGBOX_NPC
	end

Gletsjer_EventScript_Hilario::
	trainerbattle_single TRAINER_SIELO_HILARIO, Gletsjer_Text_HilarioIntro, Gletsjer_Text_HilarioDefeat
	msgbox Gletsjer_Text_HilarioPost, MSGBOX_AUTOCLOSE
	end

Gletsjer_EventScript_Sign1::
	msgbox Gletsjer_Text_Sign1, MSGBOX_SIGN
	end

Gletsjer_Text_Npc1:
	.string "The ice moves. I put a flag on it,\n"
	.string "and now somebody downstream has a\l"
	.string "flag.$"

Gletsjer_Text_Npc2:
	.string "The road ahead broke off last\n"
	.string "week. There is a cave through the\l"
	.string "ice. It creaks, but it does that\l"
	.string "to everyone.$"

Gletsjer_Text_HilarioIntro:
	.string "My ship is somewhere under here! I\n"
	.string "am waiting for it to come out!$"

Gletsjer_Text_HilarioDefeat:
	.string "Sunk again.$"

Gletsjer_Text_HilarioPost:
	.string "It moves a metre a day. By my sums\n"
	.string "I can sail on in eleven years.$"

Gletsjer_Text_Sign1:
	.string "Hielo Viejo\n"
	.string "East: Chocolago$"

