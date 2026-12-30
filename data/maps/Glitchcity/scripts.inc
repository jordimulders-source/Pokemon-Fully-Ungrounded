@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Glitchcity_MapScripts::
	.byte 0

Glitchcity_EventScript_Npc1::
	msgbox Glitchcity_Text_Npc1, MSGBOX_NPC
	end

Glitchcity_EventScript_Npc2::
	msgbox Glitchcity_Text_Npc2, MSGBOX_NPC
	end

Glitchcity_EventScript_Npc3::
	msgbox Glitchcity_Text_Npc3, MSGBOX_NPC
	end

Glitchcity_EventScript_Zero::
	trainerbattle_single TRAINER_SIELO_ZERO, Glitchcity_Text_ZeroIntro, Glitchcity_Text_ZeroDefeat
	msgbox Glitchcity_Text_ZeroPost, MSGBOX_AUTOCLOSE
	end

Glitchcity_EventScript_Sign1::
	msgbox Glitchcity_Text_Sign1, MSGBOX_SIGN
	end

Glitchcity_Text_Npc1:
	.string "This is my house. That is also my\n"
	.string "house. I live in the other one.$"

Glitchcity_Text_Npc2:
	.string "Nice weather. Nice weather. Nice\n"
	.string "wea$"

Glitchcity_Text_Npc3:
	.string "Do not mind him. He is me from\n"
	.string "Tuesday.$"

Glitchcity_Text_ZeroIntro:
	.string "I have been standing here since\n"
	.string "version one! Finally, somebody\l"
	.string "moves!$"

Glitchcity_Text_ZeroDefeat:
	.string "That was not in the script.$"

Glitchcity_Text_ZeroPost:
	.string "I would walk with you, but my legs\n"
	.string "are only for show.$"

Glitchcity_Text_Sign1:
	.string "Placeholder Town\n"
	.string "West: Rio de Saudade$"

