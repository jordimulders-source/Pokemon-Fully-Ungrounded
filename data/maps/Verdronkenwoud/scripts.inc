@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Verdronkenwoud_MapScripts::
	.byte 0

Verdronkenwoud_EventScript_Npc1::
	msgbox Verdronkenwoud_Text_Npc1, MSGBOX_NPC
	end

Verdronkenwoud_EventScript_Npc2::
	msgbox Verdronkenwoud_Text_Npc2, MSGBOX_NPC
	end

Verdronkenwoud_EventScript_Aurelio::
	trainerbattle_single TRAINER_SIELO_AURELIO, Verdronkenwoud_Text_AurelioIntro, Verdronkenwoud_Text_AurelioDefeat
	msgbox Verdronkenwoud_Text_AurelioPost, MSGBOX_AUTOCLOSE
	end

Verdronkenwoud_EventScript_Perpetua::
	trainerbattle_single TRAINER_SIELO_PERPETUA, Verdronkenwoud_Text_PerpetuaIntro, Verdronkenwoud_Text_PerpetuaDefeat
	msgbox Verdronkenwoud_Text_PerpetuaPost, MSGBOX_AUTOCLOSE
	end

Verdronkenwoud_EventScript_Sign1::
	msgbox Verdronkenwoud_Text_Sign1, MSGBOX_SIGN
	end

Verdronkenwoud_EventScript_Sign2::
	msgbox Verdronkenwoud_Text_Sign2, MSGBOX_SIGN
	end

Verdronkenwoud_EventScript_Sign3::
	msgbox Verdronkenwoud_Text_Sign3, MSGBOX_SIGN
	end

Verdronkenwoud_Text_Npc1:
	.string "I tied my boat to a treetop. In\n"
	.string "summer I will need a very long\l"
	.string "ladder.$"

Verdronkenwoud_Text_Npc2:
	.string "Masquerain: Rrrain...$"

Verdronkenwoud_Text_AurelioIntro:
	.string "The bugs here can swim! I cannot!\n"
	.string "Let us stay on the planks!$"

Verdronkenwoud_Text_AurelioDefeat:
	.string "Overboard, in a manner of\n"
	.string "speaking.$"

Verdronkenwoud_Text_AurelioPost:
	.string "The planks are new. The old ones\n"
	.string "are down there. So are the older\l"
	.string "ones.$"

Verdronkenwoud_Text_PerpetuaIntro:
	.string "Half the year this is a forest.\n"
	.string "Half the year it is a lake. All\l"
	.string "year it is mine.$"

Verdronkenwoud_Text_PerpetuaDefeat:
	.string "Half of it is yours.$"

Verdronkenwoud_Text_PerpetuaPost:
	.string "When the water drops you can walk\n"
	.string "where the fish are now. The fish\l"
	.string "hate it.$"

Verdronkenwoud_Text_Sign1:
	.string "Verdronken Woud\n"
	.string "East: Corriente Walk$"

Verdronkenwoud_Text_Sign2:
	.string "Verdronken Woud\n"
	.string "West: Astrazonas$"

Verdronkenwoud_Text_Sign3:
	.string "Verdronken Woud\n"
	.string "North: Kruinwoud$"

