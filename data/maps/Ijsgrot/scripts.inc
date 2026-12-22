@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Ijsgrot_MapScripts::
	.byte 0

Ijsgrot_EventScript_Ramon::
	trainerbattle_single TRAINER_SIELO_RAMON, Ijsgrot_Text_RamonIntro, Ijsgrot_Text_RamonDefeat
	msgbox Ijsgrot_Text_RamonPost, MSGBOX_AUTOCLOSE
	end

Ijsgrot_Text_RamonIntro:
	.string "I train in the cold because it\n"
	.string "hurts! Come and hurt with me!$"

Ijsgrot_Text_RamonDefeat:
	.string "That did hurt. Thank you.$"

Ijsgrot_Text_RamonPost:
	.string "Now I will go and stand in it some\n"
	.string "more.$"

