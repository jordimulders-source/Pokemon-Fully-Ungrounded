@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Psychictempel_MapScripts::
	.byte 0

Psychictempel_EventScript_Locked::
	msgbox Psychictempel_Text_Locked, MSGBOX_SIGN
	end

Psychictempel_EventScript_Npc1::
	msgbox Psychictempel_Text_Npc1, MSGBOX_NPC
	end

Psychictempel_EventScript_Npc2::
	msgbox Psychictempel_Text_Npc2, MSGBOX_NPC
	end

Psychictempel_EventScript_Teofilo::
	trainerbattle_single TRAINER_SIELO_TEOFILO, Psychictempel_Text_TeofiloIntro, Psychictempel_Text_TeofiloDefeat
	msgbox Psychictempel_Text_TeofiloPost, MSGBOX_AUTOCLOSE
	end

Psychictempel_EventScript_Sign1::
	msgbox Psychictempel_Text_Sign1, MSGBOX_SIGN
	end

Psychictempel_EventScript_Sign2::
	msgbox Psychictempel_Text_Sign2, MSGBOX_SIGN
	end

Psychictempel_Text_Locked:
	.string "The doorway is dark and it does\n"
	.string "not let you through.\p"
	.string "You have the feeling that you were\n"
	.string "just politely asked to come back\l"
	.string "later.$"

Psychictempel_Text_Npc1:
	.string "I sat here for a year without a\n"
	.string "thought in my head. Then I\l"
	.string "wondered if I had left the stove\l"
	.string "on.$"

Psychictempel_Text_Npc2:
	.string "Espeon: ...Esp.$"

Psychictempel_Text_TeofiloIntro:
	.string "You were going to say hello! I\n"
	.string "answered an hour ago!$"

Psychictempel_Text_TeofiloDefeat:
	.string "I had also seen this. I came\n"
	.string "anyway.$"

Psychictempel_Text_TeofiloPost:
	.string "The temple opens when it feels\n"
	.string "like it. Do not knock. It takes\l"
	.string "that badly.$"

Psychictempel_Text_Sign1:
	.string "Temple of Change\n"
	.string "South: Las Ruincas$"

Psychictempel_Text_Sign2:
	.string "Temple of Change\n"
	.string "East: Puerto Siesta$"

