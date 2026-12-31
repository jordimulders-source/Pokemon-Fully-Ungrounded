@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Smeltkroes_MapScripts::
	.byte 0

Smeltkroes_EventScript_Locked::
	msgbox Smeltkroes_Text_Locked, MSGBOX_SIGN
	end

Smeltkroes_EventScript_Locked1::
	msgbox Smeltkroes_Text_Locked1, MSGBOX_SIGN
	end

Smeltkroes_EventScript_Locked2::
	msgbox Smeltkroes_Text_Locked2, MSGBOX_SIGN
	end

Smeltkroes_EventScript_Volk1::
	msgbox Smeltkroes_Text_Volk1, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk2::
	msgbox Smeltkroes_Text_Volk2, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk3::
	msgbox Smeltkroes_Text_Volk3, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk4::
	msgbox Smeltkroes_Text_Volk4, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk5::
	msgbox Smeltkroes_Text_Volk5, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk6::
	msgbox Smeltkroes_Text_Volk6, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk7::
	msgbox Smeltkroes_Text_Volk7, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk8::
	msgbox Smeltkroes_Text_Volk8, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk9::
	msgbox Smeltkroes_Text_Volk9, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk10::
	msgbox Smeltkroes_Text_Volk10, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk11::
	msgbox Smeltkroes_Text_Volk11, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk12::
	msgbox Smeltkroes_Text_Volk12, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk13::
	msgbox Smeltkroes_Text_Volk13, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk14::
	msgbox Smeltkroes_Text_Volk14, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk15::
	msgbox Smeltkroes_Text_Volk15, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk16::
	msgbox Smeltkroes_Text_Volk16, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk17::
	msgbox Smeltkroes_Text_Volk17, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk18::
	msgbox Smeltkroes_Text_Volk18, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk19::
	msgbox Smeltkroes_Text_Volk19, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk20::
	msgbox Smeltkroes_Text_Volk20, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk21::
	msgbox Smeltkroes_Text_Volk21, MSGBOX_NPC
	end

Smeltkroes_EventScript_Volk22::
	msgbox Smeltkroes_Text_Volk22, MSGBOX_NPC
	end

Smeltkroes_EventScript_Lotad::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LOTAD, CRY_MODE_NORMAL
	msgbox Smeltkroes_Text_Lotad, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_EventScript_Ducklett::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DUCKLETT, CRY_MODE_NORMAL
	msgbox Smeltkroes_Text_Ducklett, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_EventScript_Squawkabilly::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SQUAWKABILLY, CRY_MODE_NORMAL
	msgbox Smeltkroes_Text_Squawkabilly, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_EventScript_Slaking::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SLAKING, CRY_MODE_NORMAL
	msgbox Smeltkroes_Text_Slaking, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_EventScript_Lombre::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LOMBRE, CRY_MODE_NORMAL
	msgbox Smeltkroes_Text_Lombre, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_EventScript_Bus::
	msgbox Smeltkroes_Text_Bus, MSGBOX_SIGN
	end

Smeltkroes_Text_Locked:
	.string "A list of forty holidays hangs on\n"
	.string "the door. Today is not one of\l"
	.string "them.$"

Smeltkroes_Text_Locked1:
	.string "A note on the door says: back in\n"
	.string "five minutes. The paper has turned\l"
	.string "yellow.$"

Smeltkroes_Text_Locked2:
	.string "Town hall. Open from nine to five,\n"
	.string "according to the clock.$"

Smeltkroes_Text_Volk1:
	.string "Everyone brings something for the\n"
	.string "pot. I brought a spoon.$"

Smeltkroes_Text_Volk2:
	.string "My mother is from the coast, my\n"
	.string "father is from the snow. We keep\l"
	.string "the window half open.$"

Smeltkroes_Text_Volk3:
	.string "I have been in this queue since\n"
	.string "Tuesday. Nobody told me it moves\l"
	.string "on the other side.$"

Smeltkroes_Text_Volk4:
	.string "That was my third bowl. I am only\n"
	.string "tasting.$"

Smeltkroes_Text_Volk5:
	.string "The road west goes up a mountain\n"
	.string "with a flat top. My uncle went to\l"
	.string "look. He sent a postcard. It was\l"
	.string "blank.$"

Smeltkroes_Text_Volk6:
	.string "Every street here celebrates\n"
	.string "something else. That makes forty\l"
	.string "holidays a year. I could use a day\l"
	.string "off.$"

Smeltkroes_Text_Volk7:
	.string "Seven kinds of houses, nine kinds\n"
	.string "of bread and one bridge. That is\l"
	.string "where it goes wrong.$"

Smeltkroes_Text_Volk8:
	.string "We are playing hide and seek. I am\n"
	.string "very good at it. Nobody has come\l"
	.string "to look in two hours.$"

Smeltkroes_Text_Volk9:
	.string "The bus leaves when it is full. I\n"
	.string "have a good feeling about this\l"
	.string "week.$"

Smeltkroes_Text_Volk10:
	.string "I count the boats. Some of them\n"
	.string "count me back.$"

Smeltkroes_Text_Volk11:
	.string "I came for one pineapple. Now I\n"
	.string "have opinions about pineapples.$"

Smeltkroes_Text_Volk12:
	.string "Back home we grill everything.\n"
	.string "Here they boil everything. I am\l"
	.string "trying to keep an open mind.$"

Smeltkroes_Text_Volk13:
	.string "It is quiet on this side of the\n"
	.string "dome. I come here to think. Mostly\l"
	.string "about lunch.$"

Smeltkroes_Text_Volk14:
	.string "Fruit from the forest, fish from\n"
	.string "the river. The money comes from\l"
	.string "me.$"

Smeltkroes_Text_Volk15:
	.string "Mum said I can play as far as the\n"
	.string "bridge. She did not say which end.$"

Smeltkroes_Text_Volk16:
	.string "The market has everything. I went\n"
	.string "in for salt and I own a drum.$"

Smeltkroes_Text_Volk17:
	.string "My boat was here this morning. So\n"
	.string "was my husband. I am not worried\l"
	.string "about the boat.$"

Smeltkroes_Text_Volk18:
	.string "Picked this morning! The tree is\n"
	.string "right behind the house.$"

Smeltkroes_Text_Volk19:
	.string "Red, yellow, sweet, sour. If\n"
	.string "nobody knows what it is, it is\l"
	.string "half price.$"

Smeltkroes_Text_Volk20:
	.string "You may squeeze the fruit. The\n"
	.string "fruit will remember.$"

Smeltkroes_Text_Volk21:
	.string "My grandmother runs this stall. I\n"
	.string "only carry it.$"

Smeltkroes_Text_Volk22:
	.string "It all goes in the same pot, and\n"
	.string "you can still taste every part.\l"
	.string "That took us a hundred years.$"

Smeltkroes_Text_Lotad:
	.string "Lotad: Lo lo?$"

Smeltkroes_Text_Ducklett:
	.string "Ducklett: Quack!$"

Smeltkroes_Text_Squawkabilly:
	.string "Squawkabilly: Skraaa! Skraaa!$"

Smeltkroes_Text_Slaking:
	.string "Slaking: ...Hnnng.$"

Smeltkroes_Text_Lombre:
	.string "Lombre: Lom lom!$"

Smeltkroes_Text_Bus:
	.string "The bus is packed to the roof. On\n"
	.string "the roof, mostly.$"

