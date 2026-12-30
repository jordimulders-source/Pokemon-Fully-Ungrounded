"""Inhoud van de testkaarten van Sielo: teksten, trainers, items, wilde Pokémon. Coördinaten = die van de tekening (tools/concept/kaarten/).
Werknamen en teksten zijn van Claude en voorlopig. In teksten: '|' = nieuwe alinea; afbreken gaat vanzelf."""
GROEPEN=['startstad','hoogvlakte','zoutvlakte','bergroute','sneeuwbergen','lagune','spoortunnel','ijsgrot','lagunegrot']
#        kaartnaam, id, naam op het scherm, muziek, soort, weer
KAART=dict(
 startstad=('StartTown','START_TOWN','MAPSEC_START_TOWN','MUS_LITTLEROOT','TOWN','WEATHER_SUNNY'),
 hoogvlakte=('Hoogvlakte','HOOGVLAKTE','MAPSEC_HOOGVLAKTE','MUS_FU_ALTIPLANO','ROUTE','WEATHER_SUNNY_CLOUDS'),
 zoutvlakte=('Zoutvlakte','ZOUTVLAKTE','MAPSEC_ZOUTVLAKTE','MUS_FALLARBOR','TOWN','WEATHER_SUNNY_CLOUDS'),
 bergroute=('Bergroute','BERGROUTE','MAPSEC_BERGROUTE','MUS_FU_ALTIPLANO','ROUTE','WEATHER_SUNNY_CLOUDS'),
 sneeuwbergen=('Sneeuwbergen','SNEEUWBERGEN','MAPSEC_SNEEUWBERGEN','MUS_VERDANTURF','TOWN','WEATHER_SUNNY'),
 rode_lagune=('RodeLagune','RODE_LAGUNE','MAPSEC_RODE_LAGUNE','MUS_ROUTE113','ROUTE','WEATHER_SUNNY'),
 laguneroute=('Laguneroute','LAGUNEROUTE','MAPSEC_LAGUNEROUTE','MUS_ROUTE113','ROUTE','WEATHER_SUNNY'),
 spoortunnel=('Spoortunnel','SPOORTUNNEL','MAPSEC_SPOORTUNNEL','MUS_CAVE_OF_ORIGIN','UNDERGROUND','WEATHER_NONE'),
 ijsgrot=('Ijsgrot','IJSGROT','MAPSEC_IJSGROT','MUS_CAVE_OF_ORIGIN','UNDERGROUND','WEATHER_NONE'),
 lagunegrot=('Lagunegrot','LAGUNEGROT','MAPSEC_LAGUNEGROT','MUS_CAVE_OF_ORIGIN','UNDERGROUND','WEATHER_NONE'))
STARTER='''StartTown_EventScript_Scientist::
	lock
	faceplayer
	goto_if_set FLAG_SYS_POKEMON_GET, StartTown_EventScript_ScientistLater
	msgbox StartTown_Text_ScientistIntro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special ChooseStarter
	waitstate
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_SYS_POKEDEX_GET
	setflag FLAG_ADVENTURE_STARTED
	setvar VAR_SIELO_STARTER, 1
	bufferpartymonnick STR_VAR_1, 0
	playfanfare MUS_OBTAIN_ITEM
	message StartTown_Text_ReceivedStarter
	waitfanfare
	waitmessage
	msgbox StartTown_Text_ScientistBalls, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 10
	giveitem ITEM_POTION, 5
	msgbox StartTown_Text_ScientistLater, MSGBOX_DEFAULT
	release
	end

StartTown_EventScript_ScientistLater::
	msgbox StartTown_Text_ScientistLater, MSGBOX_DEFAULT
	release
	end

StartTown_EventScript_StopWest::
	lockall
	msgbox StartTown_Text_Stop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Right
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopEast::
	lockall
	msgbox StartTown_Text_Stop, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Left
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopPass::
	lockall
	msgbox StartTown_Text_StopPass, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, StartTown_Movement_Right
	waitmovement 0
	releaseall
	end

StartTown_EventScript_StopJungle::
	lockall
	msgbox StartTown_Text_StopJungle, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Sielo_Movement_Up
	waitmovement 0
	releaseall
	end

Sielo_Movement_Up::
	walk_up
	walk_up
	step_end

StartTown_Movement_Right:
	walk_right
	walk_right
	step_end

StartTown_Movement_Left:
	walk_left
	walk_left
	step_end

'''
ROD='''Hoogvlakte_EventScript_Fisherman::
	lock
	faceplayer
	checkitem ITEM_OLD_ROD
	goto_if_eq VAR_RESULT, TRUE, Hoogvlakte_EventScript_FishermanDone
	msgbox Hoogvlakte_Text_FishermanRod, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
Hoogvlakte_EventScript_FishermanDone::
	msgbox Hoogvlakte_Text_FishermanDone, MSGBOX_DEFAULT
	release
	end

'''
# Hengels (30 dec): kaart → (hoeveelste npc, item, tekst met cadeau, tekst daarna). Die npc geeft de hengel in plaats van zijn gewone tekst.
HENGELS=dict(
 RodeLagune=(3,'GOOD_ROD',"Things do live in there. I caught one. It looked as surprised as I was.|I brought two rods today. My wife says nobody needs two rods. Take this one, and she is right again.","That one sinks a little deeper than an Old Rod. Different things live down there."),
 Hoogmeer=(2,'SUPER_ROD',"The walkways are new. Before that we shouted.|This is the best rod on the lake, and that is the problem. Last week something pulled back and I was in the water. You have it.","The big ones are right at the bottom. Hold on with both hands."))
def hengel(naam,i):
    s=f'{naam}_EventScript_Npc{i}'; r=HENGELS[naam][1]
    return f'{s}::\n\tlock\n\tfaceplayer\n\tcheckitem ITEM_{r}\n\tgoto_if_eq VAR_RESULT, TRUE, {s}Klaar\n\tmsgbox {naam}_Text_Npc{i}, MSGBOX_DEFAULT\n\tgiveitem ITEM_{r}\n{s}Klaar:\n\tmsgbox {naam}_Text_Npc{i}Klaar, MSGBOX_DEFAULT\n\trelease\n\tend\n\n'
INHOUD=dict(
 startstad=dict(
  uit=dict(west=('HOOGVLAKTE','oost'),oost=('BERGROUTE','west')),script=STARTER,
  stop=[('west','StartTown_EventScript_StopWest','VAR_SIELO_STARTER'),('oost','StartTown_EventScript_StopEast','VAR_SIELO_STARTER'),('meer','StartTown_EventScript_StopEast','VAR_SIELO_STARTER'),
   ('pas','StartTown_EventScript_StopPass','VAR_SIELO_PAS'),('jungle','StartTown_EventScript_StopJungle','VAR_SIELO_JUNGLE')],
  teksten=dict(
   StartTown_Text_ScientistIntro="Ah, someone without a Pokemon! Perfect.|I have three of them here and only two hands. Would you take one off me?|Have a good look and pick the one you like.",
   StartTown_Text_ReceivedStarter="{PLAYER} received {STR_VAR_1}!",
   StartTown_Text_ScientistBalls="You two look good together. Here, take these as well. There is plenty of tall grass outside town.",
   StartTown_Text_ScientistLater="West of town is the high plain, and behind that the salt flat.|East of town the road climbs up to the snow. Both ways are fine. Neither is flat.",
   StartTown_Text_StopPass="The high pass is snowed in on this side. They say it can be crossed from the desert village.",
   StartTown_Text_StopJungle="The stairs down to the jungle are closed until somebody has walked them from below. Nobody has volunteered.",
   StartTown_Text_Stop="The scientist on the square is waving at you. Better see what that is about first."),
  deur={(16,48):'START_TOWN_POKEMON_CENTER_1F',(40,48):'START_TOWN_MART',(10,48):'START_TOWN_PLAYERS_HOUSE_1F',
   (20,31):('CableStation','CABLE_STATION','HOUSE1','worker_m',"The cable car to the upper town is not running yet.|The cable is fine. The car is fine. We are waiting for a form."),
   (42,17):('Hall','HALL','HOUSE2','beauty',"We rent this hall out for parties.|Last week we had a wedding, a wrestling match and a baptism. The same family.")},
  huizen=[
   ('HOUSE1','man_1',"I bought this house because it is close to the square.|Then they started holding a market there. Every day. At six."),
   ('HOUSE2','woman_2',"If a POKéMON is asleep or frozen it is easier to catch. A sleeping one is kinder."),
   ('BED','little_boy',"I am sick today. I was also sick on Monday. We have sums on Mondays."),
   ('BED','old_man',"I have lived here for seventy years. I still take the wrong stairs home."),
   ('HOUSE1','woman_4',"My son moved to the upper town. He says the view is better.|I say I can see him from here. He never waves."),
   ('HOUSE2','boy_1',"POKéMON get tired of bad matchups too. Switch them out. Nobody will call you a coward."),
   ('BED','expert_f',"At this height water boils early. So my potatoes take an hour, and everybody blames me."),
   ('HOUSE2','girl_3',"I am saving up for a trip to the sea. I have enough for the bus to the edge of town."),
   ('HOUSE1','pokefan_m',"Hold a POKéMON in your arms and it calms down. I tried it with a GEODUDE. Once."),
   ('HOUSE2','man_4',"The neighbours have a yellow house. We have a pink one. We do not talk about it."),
   ('BED','woman_1',"Some moves hit harder in the rain, some in the sun. Look up before you attack."),
   ('BED','fat_man',"The stall on the square sells soup. The stall next to it sells the same soup, but louder."),
   ('HOUSE1','lass',"I named my POKéMON after my best friend. Now they both come when I call."),
   ('HOUSE2','old_woman',"Sit down, sit down. You are much too thin. No, that was not a question."),
   ('BED','youngster',"I am going to be a TRAINER too. Mum says after dinner."),
   ('HOUSE2','man_3',"I paint the roofs here. By the time I finish the last one, the first one needs paint. Good business."),
   ('HOUSE1','woman_5',"If you walk east it gets cold quickly. People laugh at my three jumpers. Then they come back and ask for one."),
   ('HOUSE2','camper',"I camped on the high plain. In the morning a KISKIDDO was sitting on my face. Best alarm I ever had."),
   ('BED','girl_1',"You can press L in battle to see what a move does. I read the manual. Somebody had to."),
   ('BED','expert_m',"In my day we walked up these stairs. We still do. Nothing has changed, really."),
   ('HOUSE1','rich_boy',"Father says we will move to the upper town soon. He has said that since I was born."),
   ('HOUSE2','woman_3',"My husband fishes in the big pond west of town. He has never caught our dinner."),
   ('BED','twin',"My sister is hiding. Do not tell me where she is. I want to win fairly."),
   ('HOUSE2','sailor',"A SAILOR in the mountains, yes. I took a wrong turn and met a nice woman."),
   ('HOUSE1','gentleman',"I collect stones from every place I visit. My wife collects reasons why I should stop."),
   ('HOUSE2','picnicker',"The stacks of stones along the road are for luck. Add one if you like. Do not take one."),
   ('BED','man_5',"I work nights. This is my night. Good night."),
   ('BED','girl_2',"I heard a train in the hills. There has not been a train in the hills for years."),
   ('HOUSE1','scientist_1',"POKéMON that evolve late are often worth the wait. The same goes for my research, I keep telling them."),
   ('HOUSE2','boy_3',"I beat everyone on this street. There are three of us and one was asleep."),
   ('BED','maniac',"I have slept in every bed on this terrace. It was a survey.")],
  npc=[('scientist_1',28,49,None,dict(script='StartTown_EventScript_Scientist',mv='MOVEMENT_TYPE_FACE_DOWN')),
   ('old_woman',22,48,"Fresh today! Well, fresh this week."),('little_boy',31,50,"I can hold my breath under the fountain for ten seconds! The guard counted nine."),
   ('girl_1',35,48,"The blue stall has the better fruit. The red stall has the better gossip."),
   ('man_2',7,35,"Three terraces of stairs, and they built the POKéMON CENTER at the bottom."),
   ('hiker',26,21,"From up here you can see both roads. The snow is to the east, the salt to the west."),
   ('expert_m',43,20,"That building was put up in one summer. The colours were chosen in one afternoon."),
   ('little_girl',14,29,"My ball rolled down the stairs. All the stairs.")]),
 hoogvlakte=dict(
  uit=dict(oost=('START_TOWN','west'),west=('ZOUTVLAKTE','oost'),grot=('SPOORTUNNEL','west')),script=ROD,binnenmuziek='MUS_FU_ALTIPLANO',
  teksten=dict(Hoogvlakte_Text_FishermanRod="I have been sitting here since sunrise and caught nothing. It must be the rod.|You take it. I will go on sitting, that part I am good at.",
   Hoogvlakte_Text_FishermanDone="Face the water and use the rod. If nothing bites, look calm. That is most of fishing."),
  huizen=[('HOUSE2','old_woman',"The roof is grass, the walls are stone and the wind gets in anyway.|Rest a while. The road is not going anywhere.")],
  npc=[('old_man',62,28,"The path splits further on. Follow the road for the salt flat, or go through the old rail tunnel up on the ledge."),
   ('fisherman',50,33,None,dict(script='Hoogvlakte_EventScript_Fisherman'))],
  trainers=[('hiker',44,28,'Hiker','Benito','Male','Hiker',[('GEODUDE',5),('SANDSHREW',5)],"I walked all day to get here! Now I want to see you sit down!","I am sitting. Well done.","The thin air gets everyone in the end."),
   ('picnicker',21,30,'Picnicker','Ines','Female','Female',[('CUYBY',5)],"You stepped on my picnic! Nearly!","There goes lunch.","It was only cheese. I will live."),
   ('camper',34,17,'Camper','Mateo','Male','Male',[('KISKIDDO',5),('NICKIT',6)],"I live up here now! It has been two days!","I miss my bed.","The tunnel over there comes out at the salt flat. It is dark, so I have only heard about it.")],
  items=['POTION','POKE_BALL','REPEL','ORAN_BERRY'],
  borden=["ALTIPLANO TRAIL|West: the salt flat East: the city","The salt flat is just ahead. Bring something for your eyes."]),
 zoutvlakte=dict(
  uit=dict(oost=('HOOGVLAKTE','west'),west=('LAGUNEROUTE','oost'),tunnel=('SPOORTUNNEL','oost')),
  deur={(24,15):'ZOUTVLAKTE_POKEMON_CENTER_1F',(32,15):'ZOUTVLAKTE_MART',(27,30):"dicht:The door is locked. A note says: GYM closed for now. Please do not lick the building.",
   (12,16):('Station','STATION','HOUSE1','gentleman',"The next train leaves at a quarter past.|I have never found out a quarter past what.")},
  huizen=[('BED','woman_4',"We live in a carriage. It never moves, but the children still ask if we are there yet."),
   ('HOUSE2','boy_2',"My room is first class! It says so on the door. Dad sleeps in second."),
   ('BED','old_man',"I drove this train for thirty years. When the line closed I just stayed in it.")],
  npc=[('woman_2',6,32,"Laundry dries in five minutes out here. It also stands up by itself."),('hiker',22,18,"The old rails run west, towards the red lagoon. So does the path."),
   ('old_man',14,22,"The engine over there last ran before you were born. Before I was born, too. I am younger than I look."),
   ('girl_1',27,34,"The GYM uses the salt itself. Everyone who comes out of there needs a glass of water."),
   ('fisherman',37,39,"I came here for the big blue lake. It is ten centimetres deep.")],
  pc=('hiker',"This CENTER used to be a dining car. The nurse says the healing machine is where the oven was."),
  mart=('woman_5',"Everything here is priced as if it had to come by train. The train does not run."),
  waren=['POKE_BALL','GREAT_BALL','POTION','SUPER_POTION','ANTIDOTE','PARALYZE_HEAL','REPEL']),
 bergroute=dict(                                                # ontwerp: tools/concept/kaarten/nevado.py; trainers staan precies waar het staat, met kijkrichting en zicht
  uit=dict(west=('START_TOWN','oost'),oost=('SNEEUWBERGEN','west'),grot=('IJSGROT','west')),
  trainers=[('camper',38,89,'Camper','Nilo','Male','Male',[('WOOPER',8),('LEDYBA',9)],"I'm guarding this bridge. Nobody asked me to.","The bridge is yours.","My brother guards the one upstream. He takes it less seriously, so he isn't there.",dict(kijk='UP',zicht=3)),
   ('hiker',38,74,'Hiker','Tomas','Male','Hiker',[('MUDBRAY',9),('GEODUDE',9)],"Careful, it gets steep! Let me slow you down!","I slowed myself down.","Up the stairs, then up the other stairs. You will notice when it turns white.",dict(kijk='DOWN',zicht=3)),
   ('picnicker',44,53,'Picnicker','Alma','Female','Female',[('BLIPBUG',9),('HUMMLET',10)],"Shh. If you listen, you can hear the waterfall.","I heard that one land.","There are places on this mountain you can only slide into. I sat on one for a whole afternoon.",dict(kijk='DOWN',zicht=3)),
   ('youngster',20,42,'Youngster','Beto','Male','Male',[('KRICKETOT',9),('RUFFLET_REGIONAL',10)],"I'm racing my brother to the snow! You're not him!","He's going to win now.","He took the stairs. I took the grass. I think about that a lot.",dict(kijk='LEFT',zicht=4)),
   ('lass',30,26,'Lass','Paloma','Female','Girl',[('SWABLU_REGIONAL',10),('WOOLOO',10)],"Is it snow or is it wool? I keep picking up the wrong one!","It was snow. My hands are freezing.","The wool one walks away. That is how you tell.",dict(kijk='DOWN',zicht=3)),
   ('hiker',28,13,'Hiker','Abundio','Male','Hiker',[('GEODUDE',11),('CRYOGONAL',12)],"You came all the way up for the view? So did I. Forty years ago.","Still a good view.","Everyone who gets here puts a stone on the pile. It was a small pile once.",dict(kijk='LEFT',zicht=3))],
  items=['RARE_CANDY','NEVER_MELT_ICE','SUPER_POTION','GREAT_BALL','ETHER','REVIVE','HARD_STONE','SNOWBALL'],                       # volgorde van `it` in nevado.py
  verborgen=['STARDUST','MOOMOO_MILK','STAR_PIECE','FRESH_WATER','NUGGET'],                                                        # volgorde van VERBORGEN in nevado.py
  npc=[('old_woman',49,88,"The wall is for the wind, not for the Wooloo. They could walk out any time. They never think of it."),
   ('poke:WOOLOO',49,84,"Wooloo: Meeeh.",dict(mv='MOVEMENT_TYPE_WANDER_AROUND',cry='WOOLOO')),('poke:WOOLOO',52,86,"Wooloo: Meh.",dict(mv='MOVEMENT_TYPE_LOOK_AROUND',cry='WOOLOO')),
   ('man_3',50,55,"It breathes cold air, that cave. In summer half the city comes up here to stand in front of it.")],
  borden=["Uphill: Helado Heights|Downhill: La Caltura|Loose earth: down only","Helado Heights, just ahead. Please stamp your feet before entering."]),
 sneeuwbergen=dict(
  uit=dict(west=('BERGROUTE','oost'),grot=('IJSGROT','oost')),stop=[('zuid','Sneeuwbergen_EventScript_StopSouth','VAR_SIELO_JUNGLE')],
  script='''Sneeuwbergen_EventScript_StopSouth::
	lockall
	msgbox Sneeuwbergen_Text_StopSouth, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Sielo_Movement_Up
	waitmovement 0
	releaseall
	end

''',teksten=dict(Sneeuwbergen_Text_StopSouth="The path down to the jungle is iced over. From below it should be climbable, slowly."),
  deur={(8,41):'SNEEUWBERGEN_POKEMON_CENTER_1F',(38,40):'SNEEUWBERGEN_MART',(25,20):"dicht:The door is frozen shut. A note says: GYM closed for now. It is not personal."},
  huizen=[('HOUSE1','woman_3',"We heat the house with one stove and a lot of complaining."),('BED','man_1',"I am not getting up until spring. I made an agreement with myself."),
   ('HOUSE2','little_girl',"I built the snowman by the road! He has a better hat than Dad."),('HOUSE2','expert_f',"I knit. You can never have too many scarves. My husband is under there somewhere."),
   ('BED','boy_1',"The lake is frozen all year. We play on it. Nobody has won yet, we lost the ball."),
   ('BED','pokefan_m',"An Ice POKéMON is lovely in summer. We do not have summer."),
   ('HOUSE1','old_man',"There is a cave up on the ledge. It comes out halfway down the mountain. Good for going home early.")],
  npc=[('expert_m',28,22,"The leader has gone out. The gym froze behind them, with people in it. We are all being very polite about it."),
   ('little_boy',23,46,"Do not eat the snow by the trees. Do not ask me why."),('hiker',40,23,"I climbed all the way up here for the view. It is white."),
   ('girl_1',25,34,"The ice holds. I checked. Then I checked again from the side."),('old_woman',32,41,"Warm yourself up in the CENTER, dear. It is the big house with the chimney.")],
  items=['HYPER_POTION'],borden=["HELADO HEIGHTS|A small village with a large amount of snow.","HELADO HEIGHTS GYM"],
  pc=('picnicker',"Everybody here says they came to heal their POKéMON. Everybody here is sitting next to the stove."),
  mart=('man_4',"They sell ice here. I respect that."),
  waren=['POKE_BALL','GREAT_BALL','SUPER_POTION','ICE_HEAL','AWAKENING','PARALYZE_HEAL','REPEL']),
 rode_lagune=dict(
  uit=dict(grot=('LAGUNEGROT','zuid')),vast=[('laguneroute','down')],
  huizen=[('HOUSE2','expert_m',"I count the FLAMIGO every morning. There are twenty.|Some mornings there are nineteen and I have to start over.")],
  npc=[('picnicker',24,25,"You can walk right across on the white part! Do not look at your shoes afterwards."),
   ('gentleman',14,11,"The water is red because of what lives in it. The birds are pink because of what they eat. I am red because I forgot my hat."),
   ('fisherman',38,41,"Things do live in there. I caught one. It looked as surprised as I was.")],
  trainers=[('hiker',4,27,'Hiker','Rufino','Male','Hiker',[('SLUGMA',15),('NACLI',16)],"The ground is warm here! Good for the knees! Bad for you!","My knees feel fine. The rest does not.","Do not stand on the steaming bits. I did, once.")],
  items=['SOFT_SAND','CHARCOAL'],borden=["LOCRO LAGOON|Please do not feed the FLAMIGO. They will tell the others."]),
 laguneroute=dict(
  uit=dict(oost=('ZOUTVLAKTE','west')),vast=[('rode_lagune','up')],
  trainers=[('fisherman',14,38,'Fisherman','Anselmo','Male','Male',[('MAGIKARP',12),('BARBOACH',14)],"A red pond, a red face and no fish! Battle me!","Still no fish.","Maybe they only bite for people they like."),
   ('youngster',26,8,'Youngster','Bruno','Male','Male',[('GLIGAR',14),('VULPIX',14)],"I ran all the way from the salt flat! I am not even tired!","Fine. I am tired.","The lagoon is just north of here. It is really red. I am not exaggerating.")],
  items=['SUPER_REPEL','GREAT_BALL','HARD_STONE','REVIVE'],
  borden=["East: SALTERRA|North: LOCRO LAGOON","LOCRO LAGOON ahead. Yes, it is supposed to look like that."]),
 spoortunnel=dict(uit=dict(west=('HOOGVLAKTE','grot'),oost=('ZOUTVLAKTE','tunnel')),                # ontwerp: tools/concept/kaarten/dungeons.py
  npc=[('worker_m',9,42,"The cart goes where the switches send it, and I do not mean me.|Pull a lever, see which rail turns, then step into the cart.|The old mine is below us. One lever down there still works on the rails up here. Nobody knows why, so nobody touches it."),
   ('old_man',10,9,"This is where they used to unload. Then the hole got bigger than the mountain was willing to discuss, and everyone went home."),
   ('worker_m',31,50,"Lunch. The passage east came down last week. Whoever gets across first can shove those rocks aside from the other end.")],
  trainers=[('worker_m',12,13,'Hiker','Emilio','Male','Hiker',[('MAGNEMITE',7),('DRILBUR',8)],"Mind the gap! Mind the rails! Mind my Pokémon!","I should have minded yours.","They stopped laying rails right here. Ran out of rails, they said."),
   ('hiker',24,51,'Hiker','Demetrio','Male','Hiker',[('ROLYCOLY',7),('GEODUDE',7)],"You're standing in my lunch break!","Fine. Back to work.","From this bench you can see every rail in the mine. That is why my break takes so long.",dict(kijk='LEFT',zicht=4)),
   ('worker_m',57,38,'Hiker','Lorenzo','Male','Hiker',[('TIMBURR',8),('MACHOP',8)],"Made it across? Then you still have some energy left!","Not enough of mine, though.","The light down that way is Salterra. Bring sunglasses.",dict(kijk='LEFT',zicht=4)),
   ('picnicker',77,44,'Picnicker','Noemi','Female','Female',[('WHISMUR',7),('SABLEYE',8)],"Say something! No, louder! The echo in here is wonderful!","The echo says I lost.","All this white is salt. It was a lake once, and then the lake had enough.",dict(kijk='LEFT',zicht=4))],
  wild=('SCRAPSTACK',10,54,24,'SCRAPSTACK_MIJN'),
  items=['SUPER_POTION','GREAT_BALL','METAL_COAT','THUNDER_STONE','RARE_CANDY','ESCAPE_ROPE'],verborgen=['STARDUST','NUGGET','HARD_STONE']),
 ijsgrot=dict(uit=dict(west=('BERGROUTE','grot'),oost=('SNEEUWBERGEN','grot')),
  npc=[('lass',13,103,"Your reflection in there has a mind of its own. Well, no. It has yours. It walks when you walk.|But it bumps into its own rocks, not into yours. That is how you get it where you want it.|If it goes wrong, just walk out and in again.")],
  trainers=[('black_belt',31,60,'Black Belt','Ramon','Male','Intense',[('SNEASEL',12),('SWINUB',12)],"I train in the cold because it hurts! Come and hurt with me!","That did hurt. Thank you.","Now I will go and stand in it some more.")],
  items=['ICE_STONE','HYPER_POTION','ETHER','ICE_HEAL','REVIVE']),
 lagunegrot=dict(uit=dict(zuid=('RODE_LAGUNE','grot'),noord=('WOESTIJNROUTE','grot')),
  npc=[('hiker',22,94,"Four big holes, one big pressure. Two down here, two upstairs, same steam. With all of them open you get a warm foot and nothing else.|Put a lid on one, and the others start to throw. Put a lid on three, and the last one throws you across the room."),
   ('gentleman',24,10,"I came in by the desert. The small holes only ever blow you back where you came from. One of them has my hat.")],
  items=['FIRE_STONE','MAX_REPEL','RARE_CANDY','CHARCOAL','HEAT_ROCK']))
# Wilde Pokémon: tools/grounded/vindplaatsen/ (soorten.txt en plekken.txt)
