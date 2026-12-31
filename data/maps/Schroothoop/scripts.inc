@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Schroothoop_MapScripts::
	.byte 0

Schroothoop_EventScript_Npc1::
	msgbox Schroothoop_Text_Npc1, MSGBOX_NPC
	end

Schroothoop_EventScript_Npc2::
	msgbox Schroothoop_Text_Npc2, MSGBOX_NPC
	end

Schroothoop_EventScript_Fermin::
	trainerbattle_single TRAINER_SIELO_FERMIN, Schroothoop_Text_FerminIntro, Schroothoop_Text_FerminDefeat
	msgbox Schroothoop_Text_FerminPost, MSGBOX_AUTOCLOSE
	end

Schroothoop_EventScript_Eladio::
	trainerbattle_single TRAINER_SIELO_ELADIO, Schroothoop_Text_EladioIntro, Schroothoop_Text_EladioDefeat
	msgbox Schroothoop_Text_EladioPost, MSGBOX_AUTOCLOSE
	end

Schroothoop_EventScript_Sign1::
	msgbox Schroothoop_Text_Sign1, MSGBOX_SIGN
	end

Schroothoop_EventScript_Sign2::
	msgbox Schroothoop_Text_Sign2, MSGBOX_SIGN
	end

Schroothoop_EventScript_Sign3::
	msgbox Schroothoop_Text_Sign3, MSGBOX_SIGN
	end

Schroothoop_EventScript_Sign4::
	msgbox Schroothoop_Text_Sign4, MSGBOX_SIGN
	end

Schroothoop_EventScript_Sign5::
	msgbox Schroothoop_Text_Sign5, MSGBOX_SIGN
	end

Schroothoop_Text_Npc1:
	.string "At night I hear a whistle from the\n"
	.string "tunnel. There is no line behind\l"
	.string "that tunnel. I went to look, but\l"
	.string "not far.$"

Schroothoop_Text_Npc2:
	.string "West of here the canyons begin.\n"
	.string "The Pokémon are a good deal\l"
	.string "stronger there. I drove to the\l"
	.string "fence once. Good fence.$"

Schroothoop_Text_FerminIntro:
	.string "One man's rubbish is my whole\n"
	.string "collection!$"

Schroothoop_Text_FerminDefeat:
	.string "Put me on the pile.$"

Schroothoop_Text_FerminPost:
	.string "I found three left shoes today. I\n"
	.string "only need one more left foot.$"

Schroothoop_Text_EladioIntro:
	.string "These engines still burn! So do I!$"

Schroothoop_Text_EladioDefeat:
	.string "Out of steam.$"

Schroothoop_Text_EladioPost:
	.string "The big one in the middle was the\n"
	.string "fastest engine on the line. Now it\l"
	.string "is the fastest thing in this yard.$"

Schroothoop_Text_Sign1:
	.string "Station Unknown\n"
	.string "North: Riel Road$"

Schroothoop_Text_Sign2:
	.string "Station Unknown\n"
	.string "West: Cumbia Canyon$"

Schroothoop_Text_Sign3:
	.string "Station\p"
	.string "The rest of the sign has rusted\n"
	.string "away.$"

Schroothoop_Text_Sign4:
	.string "Station\p"
	.string "The rest of the sign has rusted\n"
	.string "away.$"

Schroothoop_Text_Sign5:
	.string "Station\p"
	.string "The rest of the sign has rusted\n"
	.string "away.$"

