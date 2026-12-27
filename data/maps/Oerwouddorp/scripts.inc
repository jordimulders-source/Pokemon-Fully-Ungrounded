@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Oerwouddorp_MapScripts::
	.byte 0

Oerwouddorp_EventScript_Npc1::
	msgbox Oerwouddorp_Text_Npc1, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Npc2::
	msgbox Oerwouddorp_Text_Npc2, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Npc3::
	msgbox Oerwouddorp_Text_Npc3, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Npc4::
	msgbox Oerwouddorp_Text_Npc4, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Npc5::
	msgbox Oerwouddorp_Text_Npc5, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Npc6::
	msgbox Oerwouddorp_Text_Npc6, MSGBOX_NPC
	end

Oerwouddorp_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_OERWOUDDORP, Oerwouddorp_EventScript_GeefKlaar
	msgbox Oerwouddorp_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_ROOST
	setflag FLAG_SIELO_OERWOUDDORP
Oerwouddorp_EventScript_GeefKlaar:
	msgbox Oerwouddorp_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Oerwouddorp_EventScript_Sign1::
	msgbox Oerwouddorp_Text_Sign1, MSGBOX_SIGN
	end

Oerwouddorp_EventScript_Sign2::
	msgbox Oerwouddorp_Text_Sign2, MSGBOX_SIGN
	end

Oerwouddorp_Text_Npc1:
	.string "The village grows about a hand\n"
	.string "higher every year. My knees have\l"
	.string "noticed.$"

Oerwouddorp_Text_Npc2:
	.string "You are not allowed to run on the\n"
	.string "bridges. You are allowed to walk\l"
	.string "very fast.$"

Oerwouddorp_Text_Npc3:
	.string "If you drop something here you\n"
	.string "have to wait until somebody\l"
	.string "downstairs brings it back. Usually\l"
	.string "they do. Usually with a bite out\l"
	.string "of it.$"

Oerwouddorp_Text_Npc4:
	.string "Every tree has its own colour. We\n"
	.string "were pink. The neighbours are gold\l"
	.string "and will not stop talking about\l"
	.string "it.$"

Oerwouddorp_Text_Npc5:
	.string "In the evening the whole jungle\n"
	.string "sounds like it is applauding. We\l"
	.string "bow, sometimes.$"

Oerwouddorp_Text_Npc6:
	.string "Aipom: Kikiki!$"

Oerwouddorp_Text_Geef:
	.string "Sit down a moment. Go on, sit. The\n"
	.string "jungle will still be there.\p"
	.string "You do not know how to rest, I can\n"
	.string "see that. The birds do. I wrote\l"
	.string "down how they do it.$"

Oerwouddorp_Text_GeefKlaar:
	.string "First you land. Then you do\n"
	.string "nothing. The second part takes\l"
	.string "practice.$"

Oerwouddorp_Text_Sign1:
	.string "Oerwouddorp\n"
	.string "North: Bajada Path$"

Oerwouddorp_Text_Sign2:
	.string "Oerwouddorp\n"
	.string "South: Rio de Saudade$"

