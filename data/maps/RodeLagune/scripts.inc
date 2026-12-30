@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
RodeLagune_MapScripts::
	.byte 0

RodeLagune_EventScript_Flamigo::
	lock
	waitse
	playmoncry SPECIES_FLAMIGO, CRY_MODE_NORMAL
	msgbox RodeLagune_Text_Flamigo, MSGBOX_DEFAULT
	waitmoncry
	release
	end

RodeLagune_EventScript_Npc1::
	msgbox RodeLagune_Text_Npc1, MSGBOX_NPC
	end

RodeLagune_EventScript_Npc2::
	msgbox RodeLagune_Text_Npc2, MSGBOX_NPC
	end

RodeLagune_EventScript_Npc3::
	lock
	faceplayer
	checkitem ITEM_GOOD_ROD
	goto_if_eq VAR_RESULT, TRUE, RodeLagune_EventScript_Npc3Klaar
	msgbox RodeLagune_Text_Npc3, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
RodeLagune_EventScript_Npc3Klaar:
	msgbox RodeLagune_Text_Npc3Klaar, MSGBOX_DEFAULT
	release
	end

RodeLagune_EventScript_Rufino::
	trainerbattle_single TRAINER_SIELO_RUFINO, RodeLagune_Text_RufinoIntro, RodeLagune_Text_RufinoDefeat
	msgbox RodeLagune_Text_RufinoPost, MSGBOX_AUTOCLOSE
	end

RodeLagune_EventScript_Sign1::
	msgbox RodeLagune_Text_Sign1, MSGBOX_SIGN
	end

RodeLagune_Text_Flamigo:
	.string "Flamigo: Miiigo!$"

RodeLagune_Text_Npc1:
	.string "You can walk right across on the\n"
	.string "white part! Do not look at your\l"
	.string "shoes afterwards.$"

RodeLagune_Text_Npc2:
	.string "The water is red because of what\n"
	.string "lives in it. The birds are pink\l"
	.string "because of what they eat. I am red\l"
	.string "because I forgot my hat.$"

RodeLagune_Text_Npc3:
	.string "Things do live in there. I caught\n"
	.string "one. It looked as surprised as I\l"
	.string "was.\p"
	.string "I brought two rods today. My wife\n"
	.string "says nobody needs two rods. Take\l"
	.string "this one, and she is right again.$"

RodeLagune_Text_Npc3Klaar:
	.string "That one sinks a little deeper\n"
	.string "than an Old Rod. Different things\l"
	.string "live down there.$"

RodeLagune_Text_RufinoIntro:
	.string "The ground is warm here! Good for\n"
	.string "the knees! Bad for you!$"

RodeLagune_Text_RufinoDefeat:
	.string "My knees feel fine. The rest does\n"
	.string "not.$"

RodeLagune_Text_RufinoPost:
	.string "Do not stand on the steaming bits.\n"
	.string "I did, once.$"

RodeLagune_Text_Sign1:
	.string "Locro Lagoon\p"
	.string "Please do not feed the Flamigo.\n"
	.string "They will tell the others.$"

