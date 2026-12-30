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

Spoortunnel_EventScript_Npc2::
	msgbox Spoortunnel_Text_Npc2, MSGBOX_NPC
	end

Spoortunnel_EventScript_Npc3::
	msgbox Spoortunnel_Text_Npc3, MSGBOX_NPC
	end

Spoortunnel_EventScript_Wild::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SCRAPSTACK, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_SCRAPSTACK, 10
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Spoortunnel_EventScript_WildKlaar
	setflag FLAG_SIELO_SCRAPSTACK_MIJN
	removeobject VAR_LAST_TALKED
Spoortunnel_EventScript_WildKlaar:
	release
	end

Spoortunnel_EventScript_Emilio::
	trainerbattle_single TRAINER_SIELO_EMILIO, Spoortunnel_Text_EmilioIntro, Spoortunnel_Text_EmilioDefeat
	msgbox Spoortunnel_Text_EmilioPost, MSGBOX_AUTOCLOSE
	end

Spoortunnel_EventScript_Demetrio::
	trainerbattle_single TRAINER_SIELO_DEMETRIO, Spoortunnel_Text_DemetrioIntro, Spoortunnel_Text_DemetrioDefeat
	msgbox Spoortunnel_Text_DemetrioPost, MSGBOX_AUTOCLOSE
	end

Spoortunnel_EventScript_Lorenzo::
	trainerbattle_single TRAINER_SIELO_LORENZO, Spoortunnel_Text_LorenzoIntro, Spoortunnel_Text_LorenzoDefeat
	msgbox Spoortunnel_Text_LorenzoPost, MSGBOX_AUTOCLOSE
	end

Spoortunnel_EventScript_Noemi::
	trainerbattle_single TRAINER_SIELO_NOEMI, Spoortunnel_Text_NoemiIntro, Spoortunnel_Text_NoemiDefeat
	msgbox Spoortunnel_Text_NoemiPost, MSGBOX_AUTOCLOSE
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

Spoortunnel_Text_Npc2:
	.string "This is where they used to unload.\n"
	.string "Then the hole got bigger than the\l"
	.string "mountain was willing to discuss,\l"
	.string "and everyone went home.$"

Spoortunnel_Text_Npc3:
	.string "Lunch. The passage east came down\n"
	.string "last week. Whoever gets across\l"
	.string "first can shove those rocks aside\l"
	.string "from the other end.$"

Spoortunnel_Text_EmilioIntro:
	.string "Mind the gap! Mind the rails! Mind\n"
	.string "my Pokémon!$"

Spoortunnel_Text_EmilioDefeat:
	.string "I should have minded yours.$"

Spoortunnel_Text_EmilioPost:
	.string "They stopped laying rails right\n"
	.string "here. Ran out of rails, they said.$"

Spoortunnel_Text_DemetrioIntro:
	.string "You're standing in my lunch break!$"

Spoortunnel_Text_DemetrioDefeat:
	.string "Fine. Back to work.$"

Spoortunnel_Text_DemetrioPost:
	.string "From this bench you can see every\n"
	.string "rail in the mine. That is why my\l"
	.string "break takes so long.$"

Spoortunnel_Text_LorenzoIntro:
	.string "Made it across? Then you still\n"
	.string "have some energy left!$"

Spoortunnel_Text_LorenzoDefeat:
	.string "Not enough of mine, though.$"

Spoortunnel_Text_LorenzoPost:
	.string "The light down that way is\n"
	.string "Salterra. Bring sunglasses.$"

Spoortunnel_Text_NoemiIntro:
	.string "Say something! No, louder! The\n"
	.string "echo in here is wonderful!$"

Spoortunnel_Text_NoemiDefeat:
	.string "The echo says I lost.$"

Spoortunnel_Text_NoemiPost:
	.string "All this white is salt. It was a\n"
	.string "lake once, and then the lake had\l"
	.string "enough.$"

