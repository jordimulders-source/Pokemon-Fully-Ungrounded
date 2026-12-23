@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Woestijnroute_MapScripts::
	.byte 0

Woestijnroute_EventScript_Npc1::
	msgbox Woestijnroute_Text_Npc1, MSGBOX_NPC
	end

Woestijnroute_EventScript_Npc2::
	msgbox Woestijnroute_Text_Npc2, MSGBOX_NPC
	end

Woestijnroute_EventScript_Fausto::
	trainerbattle_single TRAINER_SIELO_FAUSTO, Woestijnroute_Text_FaustoIntro, Woestijnroute_Text_FaustoDefeat
	msgbox Woestijnroute_Text_FaustoPost, MSGBOX_AUTOCLOSE
	end

Woestijnroute_EventScript_Elena::
	trainerbattle_single TRAINER_SIELO_ELENA, Woestijnroute_Text_ElenaIntro, Woestijnroute_Text_ElenaDefeat
	msgbox Woestijnroute_Text_ElenaPost, MSGBOX_AUTOCLOSE
	end

Woestijnroute_EventScript_Sign1::
	msgbox Woestijnroute_Text_Sign1, MSGBOX_SIGN
	end

Woestijnroute_EventScript_Sign2::
	msgbox Woestijnroute_Text_Sign2, MSGBOX_SIGN
	end

Woestijnroute_Text_Npc1:
	.string "They say it rained here once. My\n"
	.string "grandfather missed it. He was\l"
	.string "asleep.$"

Woestijnroute_Text_Npc2:
	.string "SANDILE: Krr. ...Krr.$"

Woestijnroute_Text_FaustoIntro:
	.string "I have been walking in circles\n"
	.string "since noon! You are a new face!\l"
	.string "Fight me!$"

Woestijnroute_Text_FaustoDefeat:
	.string "At least that broke the routine.$"

Woestijnroute_Text_FaustoPost:
	.string "If you see a rock that looks like\n"
	.string "a mushroom, you have been there\l"
	.string "before.$"

Woestijnroute_Text_ElenaIntro:
	.string "I brought everything for a picnic\n"
	.string "except shade!$"

Woestijnroute_Text_ElenaDefeat:
	.string "And now I have lost as well.$"

Woestijnroute_Text_ElenaPost:
	.string "I sat down next to a cactus. It\n"
	.string "was already taken, by the cactus.$"

Woestijnroute_Text_Sign1:
	.string "WOESTIJNROUTE\n"
	.string "East: LOCRO LAGOON$"

Woestijnroute_Text_Sign2:
	.string "WOESTIJNROUTE\n"
	.string "West: WOESTIJNDORP$"

