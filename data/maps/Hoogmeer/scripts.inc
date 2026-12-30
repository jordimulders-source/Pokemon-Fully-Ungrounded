@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Hoogmeer_MapScripts::
	.byte 0

Hoogmeer_EventScript_Npc1::
	msgbox Hoogmeer_Text_Npc1, MSGBOX_NPC
	end

Hoogmeer_EventScript_Npc2::
	lock
	faceplayer
	checkitem ITEM_SUPER_ROD
	goto_if_eq VAR_RESULT, TRUE, Hoogmeer_EventScript_Npc2Klaar
	msgbox Hoogmeer_Text_Npc2, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_ROD
Hoogmeer_EventScript_Npc2Klaar:
	msgbox Hoogmeer_Text_Npc2Klaar, MSGBOX_DEFAULT
	release
	end

Hoogmeer_EventScript_Npc3::
	msgbox Hoogmeer_Text_Npc3, MSGBOX_NPC
	end

Hoogmeer_EventScript_Npc4::
	msgbox Hoogmeer_Text_Npc4, MSGBOX_NPC
	end

Hoogmeer_EventScript_Teodoro::
	trainerbattle_single TRAINER_SIELO_TEODORO, Hoogmeer_Text_TeodoroIntro, Hoogmeer_Text_TeodoroDefeat
	msgbox Hoogmeer_Text_TeodoroPost, MSGBOX_AUTOCLOSE
	end

Hoogmeer_EventScript_Amparo::
	trainerbattle_single TRAINER_SIELO_AMPARO, Hoogmeer_Text_AmparoIntro, Hoogmeer_Text_AmparoDefeat
	msgbox Hoogmeer_Text_AmparoPost, MSGBOX_AUTOCLOSE
	end

Hoogmeer_EventScript_Sign1::
	msgbox Hoogmeer_Text_Sign1, MSGBOX_SIGN
	end

Hoogmeer_EventScript_Sign2::
	msgbox Hoogmeer_Text_Sign2, MSGBOX_SIGN
	end

Hoogmeer_Text_Npc1:
	.string "There is a city down there. When\n"
	.string "the water is very still you can\l"
	.string "see a roof.\p"
	.string "I dropped my glasses in the year I\n"
	.string "wanted to look.$"

Hoogmeer_Text_Npc2:
	.string "The walkways are new. Before that\n"
	.string "we shouted.\p"
	.string "This is the best rod on the lake,\n"
	.string "and that is the problem. Last week\l"
	.string "something pulled back and I was in\l"
	.string "the water. You have it.$"

Hoogmeer_Text_Npc2Klaar:
	.string "The big ones are right at the\n"
	.string "bottom. Hold on with both hands.$"

Hoogmeer_Text_Npc3:
	.string "My room moved three metres last\n"
	.string "night. Nobody believes me.$"

Hoogmeer_Text_Npc4:
	.string "Psyduck: ...Psy?$"

Hoogmeer_Text_TeodoroIntro:
	.string "My boat is made of reeds! My rod\n"
	.string "is made of reeds! My Pokémon are\l"
	.string "not!$"

Hoogmeer_Text_TeodoroDefeat:
	.string "Made of reeds after all.$"

Hoogmeer_Text_TeodoroPost:
	.string "If you sit still on the island you\n"
	.string "can feel it move. If you stand up,\l"
	.string "everybody can.$"

Hoogmeer_Text_AmparoIntro:
	.string "I live on an island I built\n"
	.string "myself! No visitors before noon!$"

Hoogmeer_Text_AmparoDefeat:
	.string "All right, all right. Come in.$"

Hoogmeer_Text_AmparoPost:
	.string "Every spring we put new reeds on\n"
	.string "top. My house is mostly older\l"
	.string "floors.$"

Hoogmeer_Text_Sign1:
	.string "Hoog Meer\n"
	.string "South: Orilla Walk$"

Hoogmeer_Text_Sign2:
	.string "Hoog Meer\n"
	.string "East: Las Ruincas$"

