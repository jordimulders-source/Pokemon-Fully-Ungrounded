@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Watervalroute_MapScripts::
	.byte 0

Watervalroute_EventScript_Locked::
	msgbox Watervalroute_Text_Locked, MSGBOX_SIGN
	end

Watervalroute_EventScript_Npc1::
	msgbox Watervalroute_Text_Npc1, MSGBOX_NPC
	end

Watervalroute_EventScript_Npc2::
	msgbox Watervalroute_Text_Npc2, MSGBOX_NPC
	end

Watervalroute_EventScript_Npc3::
	msgbox Watervalroute_Text_Npc3, MSGBOX_NPC
	end

Watervalroute_EventScript_Damaso::
	trainerbattle_single TRAINER_SIELO_DAMASO, Watervalroute_Text_DamasoIntro, Watervalroute_Text_DamasoDefeat
	msgbox Watervalroute_Text_DamasoPost, MSGBOX_AUTOCLOSE
	end

Watervalroute_EventScript_Lisandro::
	trainerbattle_single TRAINER_SIELO_LISANDRO, Watervalroute_Text_LisandroIntro, Watervalroute_Text_LisandroDefeat
	msgbox Watervalroute_Text_LisandroPost, MSGBOX_AUTOCLOSE
	end

Watervalroute_EventScript_Sign1::
	msgbox Watervalroute_Text_Sign1, MSGBOX_SIGN
	end

Watervalroute_EventScript_Sign2::
	msgbox Watervalroute_Text_Sign2, MSGBOX_SIGN
	end

Watervalroute_Text_Locked:
	.string "The gate is locked. Something\n"
	.string "inside is making a very regular\l"
	.string "noise.\p"
	.string "A sign says there have been zero\n"
	.string "days without an incident.$"

Watervalroute_Text_Npc1:
	.string "I work at the plant. I press the\n"
	.string "green button. There is also a red\l"
	.string "button, but I am not on red until\l"
	.string "March.$"

Watervalroute_Text_Npc2:
	.string "You can hear it already, can you\n"
	.string "not? The falls. Or the plant. No,\l"
	.string "the falls.$"

Watervalroute_Text_Npc3:
	.string "Magnemite: ...Bzz.$"

Watervalroute_Text_DamasoIntro:
	.string "Nobody is allowed near the plant!\n"
	.string "I am not allowed near it either,\l"
	.string "these days!$"

Watervalroute_Text_DamasoDefeat:
	.string "My badge stopped working too.$"

Watervalroute_Text_DamasoPost:
	.string "The chimneys are only steam. That\n"
	.string "is what it says on the chimneys.$"

Watervalroute_Text_LisandroIntro:
	.string "I caught these right behind the\n"
	.string "fence! They glow a little!$"

Watervalroute_Text_LisandroDefeat:
	.string "They dimmed.$"

Watervalroute_Text_LisandroPost:
	.string "My mum says I have to wash my\n"
	.string "hands after every battle.$"

Watervalroute_Text_Sign1:
	.string "Watervalroute\n"
	.string "West: Malos Aires$"

Watervalroute_Text_Sign2:
	.string "Watervalroute\n"
	.string "East: Watervalstad$"

