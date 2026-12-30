@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kustpad_MapScripts::
	.byte 0

Kustpad_EventScript_Npc1::
	msgbox Kustpad_Text_Npc1, MSGBOX_NPC
	end

Kustpad_EventScript_Npc2::
	msgbox Kustpad_Text_Npc2, MSGBOX_NPC
	end

Kustpad_EventScript_Baltasar::
	trainerbattle_single TRAINER_SIELO_BALTASAR, Kustpad_Text_BaltasarIntro, Kustpad_Text_BaltasarDefeat
	msgbox Kustpad_Text_BaltasarPost, MSGBOX_AUTOCLOSE
	end

Kustpad_EventScript_Rocio::
	trainerbattle_single TRAINER_SIELO_ROCIO, Kustpad_Text_RocioIntro, Kustpad_Text_RocioDefeat
	msgbox Kustpad_Text_RocioPost, MSGBOX_AUTOCLOSE
	end

Kustpad_EventScript_Sign1::
	msgbox Kustpad_Text_Sign1, MSGBOX_SIGN
	end

Kustpad_EventScript_Sign2::
	msgbox Kustpad_Text_Sign2, MSGBOX_SIGN
	end

Kustpad_Text_Npc1:
	.string "I built a sandcastle and it bit\n"
	.string "me!$"

Kustpad_Text_Npc2:
	.string "The steps up there lead nowhere.\n"
	.string "Very popular with couples.$"

Kustpad_Text_BaltasarIntro:
	.string "I have been at sea for a year! I\n"
	.string "forgot how to talk to people, so\l"
	.string "let us fight!$"

Kustpad_Text_BaltasarDefeat:
	.string "That was nice. Same time next\n"
	.string "year?$"

Kustpad_Text_BaltasarPost:
	.string "The harbour is just east. You will\n"
	.string "smell it before you see it.$"

Kustpad_Text_RocioIntro:
	.string "Sand in my shoes, salt in my hair,\n"
	.string "and now you!$"

Kustpad_Text_RocioDefeat:
	.string "And a loss on top of that.$"

Kustpad_Text_RocioPost:
	.string "I am going to lie down until the\n"
	.string "tide has an opinion.$"

Kustpad_Text_Sign1:
	.string "Tango Coast\n"
	.string "West: Meltwater Cave$"

Kustpad_Text_Sign2:
	.string "Tango Coast\n"
	.string "East: Malos Aires$"

