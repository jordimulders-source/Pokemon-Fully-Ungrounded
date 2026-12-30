@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kloven_MapScripts::
	.byte 0

Kloven_EventScript_Npc1::
	msgbox Kloven_Text_Npc1, MSGBOX_NPC
	end

Kloven_EventScript_Npc2::
	msgbox Kloven_Text_Npc2, MSGBOX_NPC
	end

Kloven_EventScript_Leandro::
	trainerbattle_single TRAINER_SIELO_LEANDRO, Kloven_Text_LeandroIntro, Kloven_Text_LeandroDefeat
	msgbox Kloven_Text_LeandroPost, MSGBOX_AUTOCLOSE
	end

Kloven_EventScript_Marisol::
	trainerbattle_single TRAINER_SIELO_MARISOL, Kloven_Text_MarisolIntro, Kloven_Text_MarisolDefeat
	msgbox Kloven_Text_MarisolPost, MSGBOX_AUTOCLOSE
	end

Kloven_EventScript_Sign1::
	msgbox Kloven_Text_Sign1, MSGBOX_SIGN
	end

Kloven_EventScript_Sign2::
	msgbox Kloven_Text_Sign2, MSGBOX_SIGN
	end

Kloven_EventScript_Sign3::
	msgbox Kloven_Text_Sign3, MSGBOX_SIGN
	end

Kloven_Text_Npc1:
	.string "Shout something. Go on. It comes\n"
	.string "back in a better voice.$"

Kloven_Text_Npc2:
	.string "East of here is where the old\n"
	.string "trains end up. Watch your\l"
	.string "trousers.$"

Kloven_Text_LeandroIntro:
	.string "Every layer in this wall is a\n"
	.string "million years! I can wait! Can\l"
	.string "you?$"

Kloven_Text_LeandroDefeat:
	.string "I could not wait after all.$"

Kloven_Text_LeandroPost:
	.string "The purple layer is my favourite.\n"
	.string "A bad million years, but a lovely\l"
	.string "colour.$"

Kloven_Text_MarisolIntro:
	.string "I am drawing the canyon and you\n"
	.string "are standing in it!$"

Kloven_Text_MarisolDefeat:
	.string "I will just draw you in, then.$"

Kloven_Text_MarisolPost:
	.string "I ran out of orange on the second\n"
	.string "day.$"

Kloven_Text_Sign1:
	.string "Cumbia Canyon\n"
	.string "North: Pincho Road$"

Kloven_Text_Sign2:
	.string "Cumbia Canyon\n"
	.string "West: Terrazul$"

Kloven_Text_Sign3:
	.string "Cumbia Canyon\n"
	.string "East: Station Unknown$"

