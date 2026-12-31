@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
SmeltkroesZuid_MapScripts::
	.byte 0

SmeltkroesZuid_EventScript_Volk1::
	msgbox SmeltkroesZuid_Text_Volk1, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk2::
	msgbox SmeltkroesZuid_Text_Volk2, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk3::
	msgbox SmeltkroesZuid_Text_Volk3, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk4::
	msgbox SmeltkroesZuid_Text_Volk4, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk5::
	msgbox SmeltkroesZuid_Text_Volk5, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk6::
	msgbox SmeltkroesZuid_Text_Volk6, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk7::
	msgbox SmeltkroesZuid_Text_Volk7, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk8::
	msgbox SmeltkroesZuid_Text_Volk8, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk9::
	msgbox SmeltkroesZuid_Text_Volk9, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk10::
	msgbox SmeltkroesZuid_Text_Volk10, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk11::
	msgbox SmeltkroesZuid_Text_Volk11, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk12::
	msgbox SmeltkroesZuid_Text_Volk12, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk13::
	msgbox SmeltkroesZuid_Text_Volk13, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk14::
	msgbox SmeltkroesZuid_Text_Volk14, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk15::
	msgbox SmeltkroesZuid_Text_Volk15, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk16::
	msgbox SmeltkroesZuid_Text_Volk16, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk17::
	msgbox SmeltkroesZuid_Text_Volk17, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk18::
	msgbox SmeltkroesZuid_Text_Volk18, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk19::
	msgbox SmeltkroesZuid_Text_Volk19, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk20::
	msgbox SmeltkroesZuid_Text_Volk20, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk21::
	msgbox SmeltkroesZuid_Text_Volk21, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk22::
	msgbox SmeltkroesZuid_Text_Volk22, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk23::
	msgbox SmeltkroesZuid_Text_Volk23, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk24::
	msgbox SmeltkroesZuid_Text_Volk24, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk25::
	msgbox SmeltkroesZuid_Text_Volk25, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk26::
	msgbox SmeltkroesZuid_Text_Volk26, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk27::
	msgbox SmeltkroesZuid_Text_Volk27, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Volk28::
	msgbox SmeltkroesZuid_Text_Volk28, MSGBOX_NPC
	end

SmeltkroesZuid_EventScript_Lombre::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LOMBRE, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Lombre, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Toucannon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_TOUCANNON, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Toucannon, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Slaking::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SLAKING, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Slaking, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Lotad::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LOTAD, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Lotad, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Ducklett::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DUCKLETT, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Ducklett, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Squawkabilly::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SQUAWKABILLY, CRY_MODE_NORMAL
	msgbox SmeltkroesZuid_Text_Squawkabilly, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SmeltkroesZuid_EventScript_Bus::
	msgbox SmeltkroesZuid_Text_Bus, MSGBOX_SIGN
	end

SmeltkroesZuid_Text_Volk1:
	.string "Three stalls, three prices. The\n"
	.string "fourth one is my cousin. He is the\l"
	.string "most expensive.$"

SmeltkroesZuid_Text_Volk2:
	.string "I always buy the same thing. They\n"
	.string "always act surprised.$"

SmeltkroesZuid_Text_Volk3:
	.string "I am not in the queue. I am the\n"
	.string "queue.$"

SmeltkroesZuid_Text_Volk4:
	.string "She lets me taste first. I have\n"
	.string "never bought anything.$"

SmeltkroesZuid_Text_Volk5:
	.string "Everyone came here from somewhere\n"
	.string "else. I came from across the road,\l"
	.string "and I still get asked about it.$"

SmeltkroesZuid_Text_Volk6:
	.string "Over the bridge they have clocks.\n"
	.string "Here we have lunch.$"

SmeltkroesZuid_Text_Volk7:
	.string "The Gym Leader waters the whole\n"
	.string "town. If you stand still too long,\l"
	.string "you get done as well.$"

SmeltkroesZuid_Text_Volk8:
	.string "The tree was here before the Gym.\n"
	.string "They built around it. Then it\l"
	.string "built around them.$"

SmeltkroesZuid_Text_Volk9:
	.string "I can smell nine kitchens from\n"
	.string "here! I have been to eight.$"

SmeltkroesZuid_Text_Volk10:
	.string "The road south follows the river.\n"
	.string "Bring something for the bugs. Not\l"
	.string "food.$"

SmeltkroesZuid_Text_Volk11:
	.string "I planted these when my son was\n"
	.string "born. The plants visit more often.$"

SmeltkroesZuid_Text_Volk12:
	.string "Everything I hang out to dry comes\n"
	.string "back smelling of soup. I have\l"
	.string "stopped fighting it.$"

SmeltkroesZuid_Text_Volk13:
	.string "Three chairs, one parasol. The\n"
	.string "third chair is for people who like\l"
	.string "the sun.$"

SmeltkroesZuid_Text_Volk14:
	.string "I am waiting for the boat! Any\n"
	.string "boat!$"

SmeltkroesZuid_Text_Volk15:
	.string "The hammock is mine until noon.\n"
	.string "After that it is also mine.$"

SmeltkroesZuid_Text_Volk16:
	.string "I can hear the forest at night. It\n"
	.string "is mostly frogs. I hope it is\l"
	.string "mostly frogs.$"

SmeltkroesZuid_Text_Volk17:
	.string "We are twins, but not with each\n"
	.string "other.$"

SmeltkroesZuid_Text_Volk18:
	.string "That tree is the biggest thing I\n"
	.string "have ever not been allowed to\l"
	.string "climb.$"

SmeltkroesZuid_Text_Volk19:
	.string "Red sand, green trees, and nobody\n"
	.string "in a hurry. I came to sell a\l"
	.string "horse. I forgot the horse.$"

SmeltkroesZuid_Text_Volk20:
	.string "I tell the children stories under\n"
	.string "this tree. The tree has heard them\l"
	.string "all. It is very polite.$"

SmeltkroesZuid_Text_Volk21:
	.string "I am guarding the vegetables.\n"
	.string "Nothing has happened. I am very\l"
	.string "good.$"

SmeltkroesZuid_Text_Volk22:
	.string "Two for one! The one is a bit more\n"
	.string "expensive now.$"

SmeltkroesZuid_Text_Volk23:
	.string "This pineapple came by boat. I\n"
	.string "came by the same boat. We do not\l"
	.string "talk about it.$"

SmeltkroesZuid_Text_Volk24:
	.string "I have sold fruit here for sixty\n"
	.string "years. The secret is to shout.$"

SmeltkroesZuid_Text_Volk25:
	.string "I sell what my brother picks. My\n"
	.string "brother picks what he does not\l"
	.string "want to eat.$"

SmeltkroesZuid_Text_Volk26:
	.string "Fish on the left, fruit in the\n"
	.string "middle, gossip on the right.$"

SmeltkroesZuid_Text_Volk27:
	.string "The roof is new. Now it only rains\n"
	.string "next to us.$"

SmeltkroesZuid_Text_Volk28:
	.string "You look like someone who needs a\n"
	.string "melon. Everybody does.$"

SmeltkroesZuid_Text_Lombre:
	.string "Lombre: Lom lom!$"

SmeltkroesZuid_Text_Toucannon:
	.string "Toucannon: Tok tok tok.$"

SmeltkroesZuid_Text_Slaking:
	.string "Slaking: ...Hnnng.$"

SmeltkroesZuid_Text_Lotad:
	.string "Lotad: Lo lo?$"

SmeltkroesZuid_Text_Ducklett:
	.string "Ducklett: Quack!$"

SmeltkroesZuid_Text_Squawkabilly:
	.string "Squawkabilly: Skraaa! Skraaa!$"

SmeltkroesZuid_Text_Bus:
	.string "The driver is at the market. The\n"
	.string "luggage is in charge.$"

