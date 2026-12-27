@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Spoortunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Spoortunnel_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Spoortunnel_OnLoad
	.byte 0

Spoortunnel_OnTransition:
	special FuDungeon_Enter
	end

Spoortunnel_OnLoad:
	special FuDungeon_Load
	end

Spoortunnel_EventScript_Npc1::
	msgbox Spoortunnel_Text_Npc1, MSGBOX_NPC
	end

Spoortunnel_EventScript_Emilio::
	trainerbattle_single TRAINER_SIELO_EMILIO, Spoortunnel_Text_EmilioIntro, Spoortunnel_Text_EmilioDefeat
	msgbox Spoortunnel_Text_EmilioPost, MSGBOX_AUTOCLOSE
	end

Spoortunnel_Text_Npc1:
	.string "The cart goes where the switches\n"
	.string "send it, and I do not mean me.\p"
	.string "Pull a lever, see which rail\n"
	.string "turns, then step into the cart.\p"
	.string "The old mine is below us. One\n"
	.string "lever down there still works on\l"
	.string "the rails up here. Nobody knows\l"
	.string "why, so nobody touches it.$"

Spoortunnel_Text_EmilioIntro:
	.string "Mind the gap! Mind the rails! Mind\n"
	.string "my Pokémon!$"

Spoortunnel_Text_EmilioDefeat:
	.string "I should have minded yours.$"

Spoortunnel_Text_EmilioPost:
	.string "They stopped laying rails right\n"
	.string "here. Ran out of rails, they said.$"

