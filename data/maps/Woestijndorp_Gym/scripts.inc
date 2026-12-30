@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Woestijndorp_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Woestijndorp_Gym_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Woestijndorp_Gym_OnResume
	.byte 0

Woestijndorp_Gym_OnLoad:
	special LontLaden
	end

Woestijndorp_Gym_OnResume:
	special LontHervat
	end

Woestijndorp_Gym_EventScript_Vat::
	lockall
	special LontVat
	playse SE_M_SAND_TOMB
	goto_if_eq VAR_RESULT, 2, Woestijndorp_Gym_EventScript_VatKlaar
	goto_if_ne VAR_RESULT, 3, Woestijndorp_Gym_EventScript_Niet
	msgbox Woestijndorp_Gym_Text_Vat, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_VatKlaar::
	msgbox Woestijndorp_Gym_Text_VatKlaar, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Niet::
	releaseall
	end

Woestijndorp_Gym_EventScript_Kwijt::
	lockall
	playse SE_M_SAND_ATTACK
	msgbox Woestijndorp_Gym_Text_Kwijt, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Mond::
	lockall
	special LontAansteken
	goto_if_eq VAR_RESULT, FALSE, Woestijndorp_Gym_EventScript_MondLeeg
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_MondLeeg::
	msgbox Woestijndorp_Gym_Text_Mond, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Emmer::
	lockall
	special LontIetsVerbrand
	goto_if_eq VAR_RESULT, FALSE, Woestijndorp_Gym_EventScript_EmmerNiets
	msgbox Woestijndorp_Gym_Text_Emmer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Woestijndorp_Gym_EventScript_Niet
	playse SE_M_BUBBLE_BEAM
	special LontZaalTerug
	delay 20
	releaseall
	end

Woestijndorp_Gym_EventScript_EmmerNiets::
	msgbox Woestijndorp_Gym_Text_EmmerNiets, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf1::
	lockall
	goto_if_set FLAG_LONT_DEUR1, Woestijndorp_Gym_EventScript_Korf1Na
	msgbox Woestijndorp_Gym_Text_Korf1, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf1Na::
	msgbox Woestijndorp_Gym_Text_Korf1Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw0::
	lockall
	goto_if_set FLAG_LONT_TOUW1, Woestijndorp_Gym_EventScript_Touw0Na
	msgbox Woestijndorp_Gym_Text_Touw0, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw0Na::
	msgbox Woestijndorp_Gym_Text_Touw0Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug0::
	lockall
	goto_if_set FLAG_LONT_TOUW1, Woestijndorp_Gym_EventScript_Brug0Na
	msgbox Woestijndorp_Gym_Text_Brug0, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug0Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf2::
	lockall
	goto_if_set FLAG_LONT_DEUR2, Woestijndorp_Gym_EventScript_Korf2Na
	msgbox Woestijndorp_Gym_Text_Korf2, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf2Na::
	msgbox Woestijndorp_Gym_Text_Korf2Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw1::
	lockall
	goto_if_set FLAG_LONT_TOUW2, Woestijndorp_Gym_EventScript_Touw1Na
	msgbox Woestijndorp_Gym_Text_Touw1, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw1Na::
	msgbox Woestijndorp_Gym_Text_Touw1Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug1::
	lockall
	goto_if_set FLAG_LONT_TOUW2, Woestijndorp_Gym_EventScript_Brug1Na
	msgbox Woestijndorp_Gym_Text_Brug1, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug1Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw2::
	lockall
	goto_if_set FLAG_LONT_TOUW3, Woestijndorp_Gym_EventScript_Touw2Na
	msgbox Woestijndorp_Gym_Text_Touw2, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw2Na::
	msgbox Woestijndorp_Gym_Text_Touw2Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug2::
	lockall
	goto_if_set FLAG_LONT_TOUW3, Woestijndorp_Gym_EventScript_Brug2Na
	msgbox Woestijndorp_Gym_Text_Brug2, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug2Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw3::
	lockall
	goto_if_set FLAG_LONT_TOUW4, Woestijndorp_Gym_EventScript_Touw3Na
	msgbox Woestijndorp_Gym_Text_Touw3, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw3Na::
	msgbox Woestijndorp_Gym_Text_Touw3Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek3::
	lockall
	goto_if_set FLAG_LONT_TOUW4, Woestijndorp_Gym_EventScript_Hek3Na
	msgbox Woestijndorp_Gym_Text_Hek3, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek3Na::
	msgbox Woestijndorp_Gym_Text_Hek3Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf3::
	lockall
	goto_if_set FLAG_LONT_DEUR3, Woestijndorp_Gym_EventScript_Korf3Na
	msgbox Woestijndorp_Gym_Text_Korf3, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Korf3Na::
	msgbox Woestijndorp_Gym_Text_Korf3Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw5::
	lockall
	goto_if_set FLAG_LONT_TOUW6, Woestijndorp_Gym_EventScript_Touw5Na
	msgbox Woestijndorp_Gym_Text_Touw5, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw5Na::
	msgbox Woestijndorp_Gym_Text_Touw5Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug5::
	lockall
	goto_if_set FLAG_LONT_TOUW6, Woestijndorp_Gym_EventScript_Brug5Na
	msgbox Woestijndorp_Gym_Text_Brug5, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug5Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw4::
	lockall
	goto_if_set FLAG_LONT_TOUW5, Woestijndorp_Gym_EventScript_Touw4Na
	msgbox Woestijndorp_Gym_Text_Touw4, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw4Na::
	msgbox Woestijndorp_Gym_Text_Touw4Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug4::
	lockall
	goto_if_set FLAG_LONT_TOUW5, Woestijndorp_Gym_EventScript_Brug4Na
	msgbox Woestijndorp_Gym_Text_Brug4, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug4Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw8::
	lockall
	goto_if_set FLAG_LONT_TOUW9, Woestijndorp_Gym_EventScript_Touw8Na
	msgbox Woestijndorp_Gym_Text_Touw8, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw8Na::
	msgbox Woestijndorp_Gym_Text_Touw8Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek8::
	lockall
	goto_if_set FLAG_LONT_TOUW9, Woestijndorp_Gym_EventScript_Hek8Na
	msgbox Woestijndorp_Gym_Text_Hek8, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek8Na::
	msgbox Woestijndorp_Gym_Text_Hek8Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw7::
	lockall
	goto_if_set FLAG_LONT_TOUW8, Woestijndorp_Gym_EventScript_Touw7Na
	msgbox Woestijndorp_Gym_Text_Touw7, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw7Na::
	msgbox Woestijndorp_Gym_Text_Touw7Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug7::
	lockall
	goto_if_set FLAG_LONT_TOUW8, Woestijndorp_Gym_EventScript_Brug7Na
	msgbox Woestijndorp_Gym_Text_Brug7, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Brug7Na::
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw6::
	lockall
	goto_if_set FLAG_LONT_TOUW7, Woestijndorp_Gym_EventScript_Touw6Na
	msgbox Woestijndorp_Gym_Text_Touw6, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Touw6Na::
	msgbox Woestijndorp_Gym_Text_Touw6Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek6::
	lockall
	goto_if_set FLAG_LONT_TOUW7, Woestijndorp_Gym_EventScript_Hek6Na
	msgbox Woestijndorp_Gym_Text_Hek6, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Hek6Na::
	msgbox Woestijndorp_Gym_Text_Hek6Na, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_LiftIn::
	lockall
	goto_if_unset FLAG_LONT_KLAAR, Woestijndorp_Gym_EventScript_Vast
	playse SE_ELEVATOR
	warp MAP_WOESTIJNDORP_GYM, 13, 3
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_Vast::
	msgbox Woestijndorp_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_LiftUit::
	lockall
	setflag FLAG_LONT_KLAAR
	playse SE_ELEVATOR
	warp MAP_WOESTIJNDORP_GYM, 12, 46
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_Npc1::
	msgbox Woestijndorp_Gym_Text_Npc1, MSGBOX_NPC
	end

Woestijndorp_Gym_EventScript_Crisanto::
	trainerbattle_single TRAINER_SIELO_CRISANTO, Woestijndorp_Gym_Text_CrisantoIntro, Woestijndorp_Gym_Text_CrisantoDefeat
	msgbox Woestijndorp_Gym_Text_CrisantoPost, MSGBOX_AUTOCLOSE
	end

Woestijndorp_Gym_EventScript_Herminia::
	trainerbattle_single TRAINER_SIELO_HERMINIA, Woestijndorp_Gym_Text_HerminiaIntro, Woestijndorp_Gym_Text_HerminiaDefeat
	msgbox Woestijndorp_Gym_Text_HerminiaPost, MSGBOX_AUTOCLOSE
	end

Woestijndorp_Gym_EventScript_Nando::
	trainerbattle_single TRAINER_SIELO_NANDO, Woestijndorp_Gym_Text_NandoIntro, Woestijndorp_Gym_Text_NandoDefeat
	msgbox Woestijndorp_Gym_Text_NandoPost, MSGBOX_AUTOCLOSE
	end

Woestijndorp_Gym_EventScript_Podium::
	msgbox Woestijndorp_Gym_Text_Podium, MSGBOX_SIGN
	end

Woestijndorp_Gym_Text_Vat:
	.string "You pick up a bag of black powder.\n"
	.string "There is a hole in it.\p"
	.string "That seems to be the idea.$"

Woestijndorp_Gym_Text_VatKlaar:
	.string "The bowls are burning nicely.\n"
	.string "Better leave the powder alone.$"

Woestijndorp_Gym_Text_Kwijt:
	.string "You leave the leaky bag behind and\n"
	.string "sweep up after yourself.$"

Woestijndorp_Gym_Text_Mond:
	.string "The kiln is roaring. All it needs\n"
	.string "is a trail of powder that ends\l"
	.string "right here.$"

Woestijndorp_Gym_Text_Emmer:
	.string "A bucket of water and a coil of\n"
	.string "new rope.\p"
	.string "Put everything in this room back\n"
	.string "the way it was?$"

Woestijndorp_Gym_Text_EmmerNiets:
	.string "A bucket of water. For\n"
	.string "emergencies, and for tea.$"

Woestijndorp_Gym_Text_Korf1:
	.string "A bowl of coals with a bit of rope\n"
	.string "hanging out.\p"
	.string "A burning trail past that rope\n"
	.string "would light it.$"

Woestijndorp_Gym_Text_Korf1Na:
	.string "The bowl is burning nicely.$"

Woestijndorp_Gym_Text_Touw0:
	.string "A rope, marked with a red\n"
	.string "triangle.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw0Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug0:
	.string "The bridge is up. The rope with a\n"
	.string "red triangle is holding it.$"

Woestijndorp_Gym_Text_Korf2:
	.string "A bowl of coals with a bit of rope\n"
	.string "hanging out.\p"
	.string "A burning trail past that rope\n"
	.string "would light it.$"

Woestijndorp_Gym_Text_Korf2Na:
	.string "The bowl is burning nicely.$"

Woestijndorp_Gym_Text_Touw1:
	.string "A rope, marked with a red\n"
	.string "triangle.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw1Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug1:
	.string "The bridge is up. The rope with a\n"
	.string "red triangle is holding it.$"

Woestijndorp_Gym_Text_Touw2:
	.string "A rope, marked with a blue circle.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw2Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug2:
	.string "The bridge is up. The rope with a\n"
	.string "blue circle is holding it.$"

Woestijndorp_Gym_Text_Touw3:
	.string "A rope, marked with a purple\n"
	.string "square.\p"
	.string "It holds down the gate with the\n"
	.string "same sign. If it burns, the gate\l"
	.string "jumps up.$"

Woestijndorp_Gym_Text_Touw3Na:
	.string "Only a burnt end is left. The gate\n"
	.string "is up.$"

Woestijndorp_Gym_Text_Hek3:
	.string "There is a gate in the floor here.\n"
	.string "The rope with a purple square\l"
	.string "holds it down.$"

Woestijndorp_Gym_Text_Hek3Na:
	.string "The gate is up. The rope with a\n"
	.string "purple square is gone.$"

Woestijndorp_Gym_Text_Korf3:
	.string "A bowl of coals with a bit of rope\n"
	.string "hanging out.\p"
	.string "A burning trail past that rope\n"
	.string "would light it.$"

Woestijndorp_Gym_Text_Korf3Na:
	.string "The bowl is burning nicely.$"

Woestijndorp_Gym_Text_Touw5:
	.string "A rope, marked with a blue circle.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw5Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug5:
	.string "The bridge is up. The rope with a\n"
	.string "blue circle is holding it.$"

Woestijndorp_Gym_Text_Touw4:
	.string "A rope, marked with a red\n"
	.string "triangle.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw4Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug4:
	.string "The bridge is up. The rope with a\n"
	.string "red triangle is holding it.$"

Woestijndorp_Gym_Text_Touw8:
	.string "A rope, marked with a green plus.\p"
	.string "It holds down the gate with the\n"
	.string "same sign. If it burns, the gate\l"
	.string "jumps up.$"

Woestijndorp_Gym_Text_Touw8Na:
	.string "Only a burnt end is left. The gate\n"
	.string "is up.$"

Woestijndorp_Gym_Text_Hek8:
	.string "There is a gate in the floor here.\n"
	.string "The rope with a green plus holds\l"
	.string "it down.$"

Woestijndorp_Gym_Text_Hek8Na:
	.string "The gate is up. The rope with a\n"
	.string "green plus is gone.$"

Woestijndorp_Gym_Text_Touw7:
	.string "A rope, marked with a yellow\n"
	.string "diamond.\p"
	.string "It holds up the bridge with the\n"
	.string "same sign. If it burns, the bridge\l"
	.string "drops.$"

Woestijndorp_Gym_Text_Touw7Na:
	.string "Only a burnt end is left. The\n"
	.string "bridge is down.$"

Woestijndorp_Gym_Text_Brug7:
	.string "The bridge is up. The rope with a\n"
	.string "yellow diamond is holding it.$"

Woestijndorp_Gym_Text_Touw6:
	.string "A rope, marked with a purple\n"
	.string "square.\p"
	.string "It holds down the gate with the\n"
	.string "same sign. If it burns, the gate\l"
	.string "jumps up.$"

Woestijndorp_Gym_Text_Touw6Na:
	.string "Only a burnt end is left. The gate\n"
	.string "is up.$"

Woestijndorp_Gym_Text_Hek6:
	.string "There is a gate in the floor here.\n"
	.string "The rope with a purple square\l"
	.string "holds it down.$"

Woestijndorp_Gym_Text_Hek6Na:
	.string "The gate is up. The rope with a\n"
	.string "purple square is gone.$"

Woestijndorp_Gym_Text_Vast:
	.string "A lift for finished pots. It is\n"
	.string "parked at the top, and nobody up\l"
	.string "there is sending it down.$"

Woestijndorp_Gym_Text_Npc1:
	.string "Welcome to the kiln Gym! See the\n"
	.string "barrel next to the fire? Yes, it\l"
	.string "is powder. Yes, next to the fire.\p"
	.string "Grab a bag, walk a lap and come\n"
	.string "back to the kiln. Anything with a\l"
	.string "bit of rope hanging into the path\l"
	.string "will catch fire.\p"
	.string "Bowls light up. Posts lose their\n"
	.string "rope, and then a bridge drops or a\l"
	.string "gate jumps up.\p"
	.string "All the bowls in a room have to\n"
	.string "burn in one go, or they fizzle\l"
	.string "out.$"

Woestijndorp_Gym_Text_CrisantoDefeat:
	.string "Burnt out.$"

Woestijndorp_Gym_Text_CrisantoIntro:
	.string "You there, with the leaky bag!\n"
	.string "Nobody walks past my corner for\l"
	.string "free!$"

Woestijndorp_Gym_Text_CrisantoPost:
	.string "Do not cross your own trail! The\n"
	.string "flame is lazy. It takes the\l"
	.string "shortcut and skips the whole loop.\p"
	.string "I have relit this place eleven\n"
	.string "times. Ask me how I know.$"

Woestijndorp_Gym_Text_HerminiaDefeat:
	.string "Well done. And I mean that as a\n"
	.string "cook.$"

Woestijndorp_Gym_Text_HerminiaIntro:
	.string "I have been baking pots for fifty\n"
	.string "years. You look a little raw to\l"
	.string "me.$"

Woestijndorp_Gym_Text_HerminiaPost:
	.string "Each rope holds something. The\n"
	.string "sign on the post tells you what.\p"
	.string "Some ropes hold up a bridge. Some\n"
	.string "hold down a gate. I would look\l"
	.string "before I burn.$"

Woestijndorp_Gym_Text_NandoDefeat:
	.string "Zzz... Good match... Zzz...$"

Woestijndorp_Gym_Text_NandoIntro:
	.string "Zzz... I sleep with my eyes\n"
	.string "open... And I battle that way\l"
	.string "too... Zzz...$"

Woestijndorp_Gym_Text_NandoPost:
	.string "Zzz... I sleep with my eyes open.\n"
	.string "It is a gift. Mind the bowls...\l"
	.string "Zzz...$"

Woestijndorp_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. The\n"
	.string "seat is still warm. So is\l"
	.string "everything else in here.$"

