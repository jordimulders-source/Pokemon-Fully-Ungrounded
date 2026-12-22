@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Spoortunnel_MapScripts::
	.byte 0

Spoortunnel_EventScript_Emilio::
	trainerbattle_single TRAINER_SIELO_EMILIO, Spoortunnel_Text_EmilioIntro, Spoortunnel_Text_EmilioDefeat
	msgbox Spoortunnel_Text_EmilioPost, MSGBOX_AUTOCLOSE
	end

Spoortunnel_Text_EmilioIntro:
	.string "Mind the gap! Mind the rails! Mind\n"
	.string "my POKéMON!$"

Spoortunnel_Text_EmilioDefeat:
	.string "I should have minded yours.$"

Spoortunnel_Text_EmilioPost:
	.string "They stopped laying rails right\n"
	.string "here. Ran out of rails, they said.$"

