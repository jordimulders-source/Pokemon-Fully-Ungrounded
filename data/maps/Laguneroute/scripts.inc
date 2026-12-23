@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Laguneroute_MapScripts::
	.byte 0

Laguneroute_EventScript_Anselmo::
	trainerbattle_single TRAINER_SIELO_ANSELMO, Laguneroute_Text_AnselmoIntro, Laguneroute_Text_AnselmoDefeat
	msgbox Laguneroute_Text_AnselmoPost, MSGBOX_AUTOCLOSE
	end

Laguneroute_EventScript_Bruno::
	trainerbattle_single TRAINER_SIELO_BRUNO, Laguneroute_Text_BrunoIntro, Laguneroute_Text_BrunoDefeat
	msgbox Laguneroute_Text_BrunoPost, MSGBOX_AUTOCLOSE
	end

Laguneroute_EventScript_Sign1::
	msgbox Laguneroute_Text_Sign1, MSGBOX_SIGN
	end

Laguneroute_EventScript_Sign2::
	msgbox Laguneroute_Text_Sign2, MSGBOX_SIGN
	end

Laguneroute_Text_AnselmoIntro:
	.string "A red pond, a red face and no\n"
	.string "fish! Battle me!$"

Laguneroute_Text_AnselmoDefeat:
	.string "Still no fish.$"

Laguneroute_Text_AnselmoPost:
	.string "Maybe they only bite for people\n"
	.string "they like.$"

Laguneroute_Text_BrunoIntro:
	.string "I ran all the way from the salt\n"
	.string "flat! I am not even tired!$"

Laguneroute_Text_BrunoDefeat:
	.string "Fine. I am tired.$"

Laguneroute_Text_BrunoPost:
	.string "The lagoon is just north of here.\n"
	.string "It is really red. I am not\l"
	.string "exaggerating.$"

Laguneroute_Text_Sign1:
	.string "East: ZOUTVLAKTE\n"
	.string "North: LOCRO LAGOON$"

Laguneroute_Text_Sign2:
	.string "LOCRO LAGOON ahead. Yes, it is\n"
	.string "supposed to look like that.$"

