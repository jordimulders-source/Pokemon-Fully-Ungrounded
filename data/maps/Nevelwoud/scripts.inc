@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Nevelwoud_MapScripts::
	.byte 0

Nevelwoud_EventScript_Npc1::
	msgbox Nevelwoud_Text_Npc1, MSGBOX_NPC
	end

Nevelwoud_EventScript_Npc2::
	msgbox Nevelwoud_Text_Npc2, MSGBOX_NPC
	end

Nevelwoud_EventScript_Eulalia::
	trainerbattle_single TRAINER_SIELO_EULALIA, Nevelwoud_Text_EulaliaIntro, Nevelwoud_Text_EulaliaDefeat
	msgbox Nevelwoud_Text_EulaliaPost, MSGBOX_AUTOCLOSE
	end

Nevelwoud_EventScript_Pablito::
	trainerbattle_single TRAINER_SIELO_PABLITO, Nevelwoud_Text_PablitoIntro, Nevelwoud_Text_PablitoDefeat
	msgbox Nevelwoud_Text_PablitoPost, MSGBOX_AUTOCLOSE
	end

Nevelwoud_EventScript_Ramiro::
	trainerbattle_single TRAINER_SIELO_RAMIRO, Nevelwoud_Text_RamiroIntro, Nevelwoud_Text_RamiroDefeat
	msgbox Nevelwoud_Text_RamiroPost, MSGBOX_AUTOCLOSE
	end

Nevelwoud_EventScript_Sign1::
	msgbox Nevelwoud_Text_Sign1, MSGBOX_SIGN
	end

Nevelwoud_EventScript_Sign2::
	msgbox Nevelwoud_Text_Sign2, MSGBOX_SIGN
	end

Nevelwoud_EventScript_Sign3::
	msgbox Nevelwoud_Text_Sign3, MSGBOX_SIGN
	end

Nevelwoud_Text_Npc1:
	.string "There is a hole in the rock to the\n"
	.string "west. I put my hand in once and it\l"
	.string "smelled of sugar.$"

Nevelwoud_Text_Npc2:
	.string "South is the table mountain, east\n"
	.string "is the swamp. Or the other way\l"
	.string "around. I follow whoever looks\l"
	.string "sure.$"

Nevelwoud_Text_EulaliaIntro:
	.string "I have been following you for an\n"
	.string "hour. Or you have been following\l"
	.string "me. Let us settle it.$"

Nevelwoud_Text_EulaliaDefeat:
	.string "It was you, then.$"

Nevelwoud_Text_EulaliaPost:
	.string "In the mist everybody is a\n"
	.string "stranger. Even Pablo, and I am\l"
	.string "married to Pablo.$"

Nevelwoud_Text_PablitoIntro:
	.string "You cannot see me! ...You are\n"
	.string "looking straight at me.$"

Nevelwoud_Text_PablitoDefeat:
	.string "How did you do that?$"

Nevelwoud_Text_PablitoPost:
	.string "I will hide again. Count to a\n"
	.string "hundred, and do not look near the\l"
	.string "pond.$"

Nevelwoud_Text_RamiroIntro:
	.string "There was a rare one right here\n"
	.string "and you walked through it!$"

Nevelwoud_Text_RamiroDefeat:
	.string "It is gone. So am I.$"

Nevelwoud_Text_RamiroPost:
	.string "It was blue, or it was a leaf.$"

Nevelwoud_Text_Sign1:
	.string "Shady Woods\n"
	.string "North: Puerto Siesta$"

Nevelwoud_Text_Sign2:
	.string "Shady Woods\n"
	.string "East: Buenas Tazas$"

Nevelwoud_Text_Sign3:
	.string "Shady Woods\n"
	.string "South: Mesa Perdida$"

