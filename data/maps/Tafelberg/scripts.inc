@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Tafelberg_MapScripts::
	.byte 0

Tafelberg_EventScript_Npc1::
	msgbox Tafelberg_Text_Npc1, MSGBOX_NPC
	end

Tafelberg_EventScript_Npc2::
	msgbox Tafelberg_Text_Npc2, MSGBOX_NPC
	end

Tafelberg_EventScript_Emperatriz::
	trainerbattle_single TRAINER_SIELO_EMPERATRIZ, Tafelberg_Text_EmperatrizIntro, Tafelberg_Text_EmperatrizDefeat
	msgbox Tafelberg_Text_EmperatrizPost, MSGBOX_AUTOCLOSE
	end

Tafelberg_EventScript_Sign1::
	msgbox Tafelberg_Text_Sign1, MSGBOX_SIGN
	end

Tafelberg_EventScript_Sign2::
	msgbox Tafelberg_Text_Sign2, MSGBOX_SIGN
	end

Tafelberg_EventScript_Sign3::
	msgbox Tafelberg_Text_Sign3, MSGBOX_SIGN
	end

Tafelberg_Text_Npc1:
	.string "The top is flat. I climbed for two\n"
	.string "days to stand on something flat.\l"
	.string "We have flat at home.$"

Tafelberg_Text_Npc2:
	.string "Bellsprout: Bell, bell.$"

Tafelberg_Text_EmperatrizIntro:
	.string "Everything up here has been alone\n"
	.string "for a very long time. Me since\l"
	.string "Thursday.$"

Tafelberg_Text_EmperatrizDefeat:
	.string "Company at last.$"

Tafelberg_Text_EmperatrizPost:
	.string "I saw something small and pink\n"
	.string "above the falls. It looked at me\l"
	.string "as if I was the rare one.$"

Tafelberg_Text_Sign1:
	.string "Mesa Perdida\n"
	.string "North: Shady Woods$"

Tafelberg_Text_Sign2:
	.string "Mesa Perdida\n"
	.string "East: Switi Moksi City$"

Tafelberg_Text_Sign3:
	.string "Mesa Perdida\n"
	.string "South: Canopia$"

