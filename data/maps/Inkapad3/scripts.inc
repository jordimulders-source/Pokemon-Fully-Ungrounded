@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Inkapad3_MapScripts::
	.byte 0

Inkapad3_EventScript_Npc1::
	msgbox Inkapad3_Text_Npc1, MSGBOX_NPC
	end

Inkapad3_EventScript_Npc2::
	msgbox Inkapad3_Text_Npc2, MSGBOX_NPC
	end

Inkapad3_EventScript_Wenceslao::
	trainerbattle_single TRAINER_SIELO_WENCESLAO, Inkapad3_Text_WenceslaoIntro, Inkapad3_Text_WenceslaoDefeat
	msgbox Inkapad3_Text_WenceslaoPost, MSGBOX_AUTOCLOSE
	end

Inkapad3_Text_Npc1:
	.string "The door of the temple is open. I\n"
	.string "have been getting ready to walk in\l"
	.string "since this morning.$"

Inkapad3_Text_Npc2:
	.string "Absol: Hrrr.$"

Inkapad3_Text_WenceslaoIntro:
	.string "The League is at the end of this\n"
	.string "road. I have been at the end of\l"
	.string "this road for years. Show me!$"

Inkapad3_Text_WenceslaoDefeat:
	.string "You may walk on.$"

Inkapad3_Text_WenceslaoPost:
	.string "It is not the distance. It is what\n"
	.string "stands at the door.$"

