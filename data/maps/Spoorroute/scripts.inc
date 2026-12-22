@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Spoorroute_MapScripts::
	.byte 0

Spoorroute_EventScript_Npc1::
	msgbox Spoorroute_Text_Npc1, MSGBOX_NPC
	end

Spoorroute_EventScript_Npc2::
	msgbox Spoorroute_Text_Npc2, MSGBOX_NPC
	end

Spoorroute_EventScript_Ezequiel::
	trainerbattle_single TRAINER_SIELO_EZEQUIEL, Spoorroute_Text_EzequielIntro, Spoorroute_Text_EzequielDefeat
	msgbox Spoorroute_Text_EzequielPost, MSGBOX_AUTOCLOSE
	end

Spoorroute_EventScript_Sign1::
	msgbox Spoorroute_Text_Sign1, MSGBOX_SIGN
	end

Spoorroute_EventScript_Sign2::
	msgbox Spoorroute_Text_Sign2, MSGBOX_SIGN
	end

Spoorroute_Text_Npc1:
	.string "I check these rails every week. No\n"
	.string "train in years, but nobody told me\l"
	.string "to stop.$"

Spoorroute_Text_Npc2:
	.string "GROWLITHE: Raff!$"

Spoorroute_Text_EzequielIntro:
	.string "I am following the rails to see\n"
	.string "where they go! You go first!$"

Spoorroute_Text_EzequielDefeat:
	.string "You go first again.$"

Spoorroute_Text_EzequielPost:
	.string "They go to the scrapyard.\n"
	.string "Everybody told me that. I wanted\l"
	.string "to be surprised.$"

Spoorroute_Text_Sign1:
	.string "SPOORROUTE\n"
	.string "North: ZOUTVLAKTE$"

Spoorroute_Text_Sign2:
	.string "SPOORROUTE\n"
	.string "South: SCHROOTHOOP$"

