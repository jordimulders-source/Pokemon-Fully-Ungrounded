@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Onweersmoeras_MapScripts::
	.byte 0

Onweersmoeras_EventScript_Npc1::
	msgbox Onweersmoeras_Text_Npc1, MSGBOX_NPC
	end

Onweersmoeras_EventScript_Npc2::
	msgbox Onweersmoeras_Text_Npc2, MSGBOX_NPC
	end

Onweersmoeras_EventScript_Filomena::
	trainerbattle_single TRAINER_SIELO_FILOMENA, Onweersmoeras_Text_FilomenaIntro, Onweersmoeras_Text_FilomenaDefeat
	msgbox Onweersmoeras_Text_FilomenaPost, MSGBOX_AUTOCLOSE
	end

Onweersmoeras_EventScript_Crispin::
	trainerbattle_single TRAINER_SIELO_CRISPIN, Onweersmoeras_Text_CrispinIntro, Onweersmoeras_Text_CrispinDefeat
	msgbox Onweersmoeras_Text_CrispinPost, MSGBOX_AUTOCLOSE
	end

Onweersmoeras_EventScript_Sign1::
	msgbox Onweersmoeras_Text_Sign1, MSGBOX_SIGN
	end

Onweersmoeras_EventScript_Sign2::
	msgbox Onweersmoeras_Text_Sign2, MSGBOX_SIGN
	end

Onweersmoeras_Text_Npc1:
	.string "Do not stand under the big trees.\n"
	.string "Do not stand in the open either.\l"
	.string "Keep moving, that is what I do. I\l"
	.string "have not sat since Friday.$"

Onweersmoeras_Text_Npc2:
	.string "Politoed: Croak!$"

Onweersmoeras_Text_FilomenaIntro:
	.string "I have an umbrella and no regrets!$"

Onweersmoeras_Text_FilomenaDefeat:
	.string "One regret.$"

Onweersmoeras_Text_FilomenaPost:
	.string "It has rained since I left the\n"
	.string "house. I left the house in April.$"

Onweersmoeras_Text_CrispinIntro:
	.string "Metal rod, standing in water,\n"
	.string "thunder overhead! I have never\l"
	.string "felt more alive!$"

Onweersmoeras_Text_CrispinDefeat:
	.string "A bit less alive now.$"

Onweersmoeras_Text_CrispinPost:
	.string "The hair is new. It just happened.$"

Onweersmoeras_Text_Sign1:
	.string "Onweersmoeras\n"
	.string "West: Buenas Tazas$"

Onweersmoeras_Text_Sign2:
	.string "Onweersmoeras\n"
	.string "East: Switi Moksi City$"

