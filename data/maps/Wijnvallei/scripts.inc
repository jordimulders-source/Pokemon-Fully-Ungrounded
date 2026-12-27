@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wijnvallei_MapScripts::
	.byte 0

Wijnvallei_EventScript_Npc1::
	msgbox Wijnvallei_Text_Npc1, MSGBOX_NPC
	end

Wijnvallei_EventScript_Npc2::
	msgbox Wijnvallei_Text_Npc2, MSGBOX_NPC
	end

Wijnvallei_EventScript_Npc3::
	msgbox Wijnvallei_Text_Npc3, MSGBOX_NPC
	end

Wijnvallei_EventScript_Octavio::
	trainerbattle_single TRAINER_SIELO_OCTAVIO, Wijnvallei_Text_OctavioIntro, Wijnvallei_Text_OctavioDefeat
	msgbox Wijnvallei_Text_OctavioPost, MSGBOX_AUTOCLOSE
	end

Wijnvallei_EventScript_Sign1::
	msgbox Wijnvallei_Text_Sign1, MSGBOX_SIGN
	end

Wijnvallei_EventScript_Sign2::
	msgbox Wijnvallei_Text_Sign2, MSGBOX_SIGN
	end

Wijnvallei_Text_Npc1:
	.string "We harvest in autumn, we taste in\n"
	.string "winter, and in spring we remember\l"
	.string "where we left our shoes.$"

Wijnvallei_Text_Npc2:
	.string "I step on grapes for a living. My\n"
	.string "feet have been purple since March.$"

Wijnvallei_Text_Npc3:
	.string "Miltank: Miiil.$"

Wijnvallei_Text_OctavioIntro:
	.string "I own all of this, as far as you\n"
	.string "can see! Kindly look a little\l"
	.string "further!$"

Wijnvallei_Text_OctavioDefeat:
	.string "I own that defeat as well, I\n"
	.string "suppose.$"

Wijnvallei_Text_OctavioPost:
	.string "The left field is mine. The right\n"
	.string "field is my brother's. We do not\l"
	.string "discuss the middle.$"

Wijnvallei_Text_Sign1:
	.string "Wijnvallei\n"
	.string "East: Kloofdorp$"

Wijnvallei_Text_Sign2:
	.string "Wijnvallei\n"
	.string "West: Meren$"

