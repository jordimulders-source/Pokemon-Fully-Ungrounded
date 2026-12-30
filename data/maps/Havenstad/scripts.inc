@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Havenstad_MapScripts::
	.byte 0

Havenstad_EventScript_Locked::
	msgbox Havenstad_Text_Locked, MSGBOX_SIGN
	end

Havenstad_EventScript_Npc1::
	msgbox Havenstad_Text_Npc1, MSGBOX_NPC
	end

Havenstad_EventScript_Npc2::
	msgbox Havenstad_Text_Npc2, MSGBOX_NPC
	end

Havenstad_EventScript_Npc3::
	msgbox Havenstad_Text_Npc3, MSGBOX_NPC
	end

Havenstad_EventScript_Npc4::
	msgbox Havenstad_Text_Npc4, MSGBOX_NPC
	end

Havenstad_EventScript_Npc5::
	msgbox Havenstad_Text_Npc5, MSGBOX_NPC
	end

Havenstad_EventScript_Npc6::
	msgbox Havenstad_Text_Npc6, MSGBOX_NPC
	end

Havenstad_EventScript_Npc7::
	msgbox Havenstad_Text_Npc7, MSGBOX_NPC
	end

Havenstad_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_DUIKPAK, Havenstad_EventScript_GeefKlaar
	msgbox Havenstad_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_HM_SURF
	giveitem ITEM_HM_DIVE
	setflag FLAG_SIELO_DUIKPAK
Havenstad_EventScript_GeefKlaar:
	msgbox Havenstad_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Havenstad_EventScript_Sign1::
	msgbox Havenstad_Text_Sign1, MSGBOX_SIGN
	end

Havenstad_EventScript_Sign2::
	msgbox Havenstad_Text_Sign2, MSGBOX_SIGN
	end

Havenstad_EventScript_Sign3::
	msgbox Havenstad_Text_Sign3, MSGBOX_SIGN
	end

Havenstad_Text_Locked:
	.string "A strange purple smoke comes from\n"
	.string "under the door. A note says: Gym\l"
	.string "closed for now. Breathe elsewhere.$"

Havenstad_Text_Npc1:
	.string "Everything in this city came in by\n"
	.string "ship. Including me. Including the\l"
	.string "smell.$"

Havenstad_Text_Npc2:
	.string "The water used to be purple on\n"
	.string "Tuesdays. Now it is only purple\l"
	.string "near the Gym.$"

Havenstad_Text_Npc3:
	.string "The tower on the Pokémon Center\n"
	.string "was meant to be a church. Then\l"
	.string "somebody fell off the roof and\l"
	.string "they needed a nurse.$"

Havenstad_Text_Npc4:
	.string "I count containers. I do not want\n"
	.string "to talk about containers.$"

Havenstad_Text_Npc5:
	.string "The upper row has the view, the\n"
	.string "lower row has the bakery. Nobody\l"
	.string "up there is happy.$"

Havenstad_Text_Npc6:
	.string "I sit on this pier every day,\n"
	.string "waiting for a ship. No particular\l"
	.string "one.$"

Havenstad_Text_Npc7:
	.string "Wingull: Pyuuu!$"

Havenstad_Text_Geef:
	.string "The sea south of here goes all the\n"
	.string "way to Rio de Saudade. No bridge,\l"
	.string "no road.\p"
	.string "I am too old for it. Take my gear.\n"
	.string "It works, I think.$"

Havenstad_Text_GeefKlaar:
	.string "Step up to the water and go. Where\n"
	.string "it is dark, you can go down.\p"
	.string "Come back up where the light is.$"

Havenstad_Text_Sign1:
	.string "Malos Aires\n"
	.string "West: Tango Coast$"

Havenstad_Text_Sign2:
	.string "Malos Aires\n"
	.string "East: Yerba Road$"

Havenstad_Text_Sign3:
	.string "Malos Aires\n"
	.string "South: Azul Strait$"

