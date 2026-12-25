@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Sneeuwbergen_MapScripts::
	.byte 0

Sneeuwbergen_EventScript_StopSouth::
	lockall
	msgbox Sneeuwbergen_Text_StopSouth, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Sielo_Movement_Up
	waitmovement 0
	releaseall
	end

Sneeuwbergen_EventScript_Locked::
	msgbox Sneeuwbergen_Text_Locked, MSGBOX_SIGN
	end

Sneeuwbergen_EventScript_Npc1::
	msgbox Sneeuwbergen_Text_Npc1, MSGBOX_NPC
	end

Sneeuwbergen_EventScript_Npc2::
	msgbox Sneeuwbergen_Text_Npc2, MSGBOX_NPC
	end

Sneeuwbergen_EventScript_Npc3::
	msgbox Sneeuwbergen_Text_Npc3, MSGBOX_NPC
	end

Sneeuwbergen_EventScript_Npc4::
	msgbox Sneeuwbergen_Text_Npc4, MSGBOX_NPC
	end

Sneeuwbergen_EventScript_Npc5::
	msgbox Sneeuwbergen_Text_Npc5, MSGBOX_NPC
	end

Sneeuwbergen_EventScript_Sign1::
	msgbox Sneeuwbergen_Text_Sign1, MSGBOX_SIGN
	end

Sneeuwbergen_EventScript_Sign2::
	msgbox Sneeuwbergen_Text_Sign2, MSGBOX_SIGN
	end

Sneeuwbergen_Text_Locked:
	.string "The door is frozen shut. A note\n"
	.string "says: Gym closed for now. It is\l"
	.string "not personal.$"

Sneeuwbergen_Text_Npc1:
	.string "The Leader has gone out. The door\n"
	.string "froze behind them. We are all\l"
	.string "being very polite about it.$"

Sneeuwbergen_Text_Npc2:
	.string "Do not eat the snow by the trees.\n"
	.string "Do not ask me why.$"

Sneeuwbergen_Text_Npc3:
	.string "I climbed all the way up here for\n"
	.string "the view. It is white.$"

Sneeuwbergen_Text_Npc4:
	.string "The ice holds. I checked. Then I\n"
	.string "checked again from the side.$"

Sneeuwbergen_Text_Npc5:
	.string "Warm yourself up in the Center,\n"
	.string "dear. It is the big house with the\l"
	.string "chimney.$"

Sneeuwbergen_Text_Sign1:
	.string "Helado Heights\p"
	.string "A small village with a large\n"
	.string "amount of snow.$"

Sneeuwbergen_Text_Sign2:
	.string "Helado Heights Gym$"

Sneeuwbergen_Text_StopSouth:
	.string "The path down to the jungle is\n"
	.string "iced over. From below it should be\l"
	.string "climbable, slowly.$"

