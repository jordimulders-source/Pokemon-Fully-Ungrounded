"""Inhoud van de rest van de regio (plekken uit tools/concept/kaarten/wereld.py): verbindingen, mensen, trainers, items, wilde Pokémon.
Eén regel per ding; posities, huizen en borden volgen uit de kaart. Alle namen en teksten zijn van Claude en voorlopig. '|' in een tekst = nieuwe alinea.
Velden: v = verbindingen (uitgang='plek.uitgang'), lv = levels van wilde Pokémon, w = wilde Pokémon van gewoon naar zeldzaam, vis = vissen,
t = trainers (soort, naam, team, begin, verloren, daarna), n = mensen (uiterlijk, tekst; 'poke:SOORT' = een Pokémon), h = huizen, i = items, d = dichte deuren."""
R={}
def r(k,scherm,mus,typ,**q): R[k]=dict(scherm=scherm,mus=mus,typ=typ,**q)
S_='WEATHER_SUNNY'
r('woestijnroute','WOESTIJNROUTE','MUS_DESERT','ROUTE',lv=(19,22),v=dict(oost='rode_lagune.west',west='woestijndorp.oost'),
 w='SANDILE CACNEA SILICOBRA_REGIONAL TRAPINCH HIPPOPOTAS SIZZLIPEDE SKORUPI GLIGAR VULPIX BALTOY_REGIONAL SALANDIT GIBLE',vis='MAGIKARP BARBOACH GUMFISH',i='SUPER_POTION GREAT_BALL SOFT_SAND',
 t=[('hik','Fausto','SANDILE 21,GEODUDE 21',"I have been walking in circles since noon! You are a new face! Fight me!","At least that broke the routine.","If you see a rock that looks like a mushroom, you have been there before."),
    ('pic','Elena','CACNEA 21,VULPIX 22',"I brought everything for a picnic except shade!","And now I have lost as well.","I sat down next to a cactus. It was already taken, by the cactus.")],
 n=[('expert_m',"They say it rained here once. My grandfather missed it. He was asleep."),('poke:SANDILE',"SANDILE: Krr. ...Krr.")])
r('woestijndorp','WOESTIJNDORP','MUS_RG_CINNABAR','TOWN',v=dict(oost='woestijnroute.west',noord='kratervallei.zuid',zuid='cactuswoestijn.noord',pas='hogepas.west'),tier=2,
 n=[('old_man',"The big hole up north was made by something that fell out of the sky.|My cousin says he saw it land. My cousin is forty. The hole is older than that."),
  ('woman_2',"We paint the roofs white so the sun bounces off. The sun has not commented."),('little_boy',"I can fry an egg on that step! Mum wants to know who keeps wasting eggs."),
  ('hiker',"The road in the north-east goes over the high pass and all the way back to the city. Bring a coat."),('girl_1',"The pond is the coolest place in the village. Everyone pretends they are here to look at it.")],
 h=[('expert_f',"My house has thick walls and small windows. Cool in the day, warm at night, dark always."),('man_1',"I moved to the desert for my hay fever. It worked. There is nothing here."),
  ('boy_1',"A burned POKéMON hits less hard. So does a burned cook. We are having soup."),('woman_4',"You came on foot? Through all that? For fun?"),
  ('old_woman',"I sweep the sand out in the morning. In the evening it comes back. We have an understanding."),('pokefan_m',"My TORKOAL is the best heater in the village. Shame about where we live."),
  ('lass',"At night you can see every star from my bed. I have named eleven of them Pedro."),('man_4',"I sell sunglasses. Business is bright."),('scientist_1',"I measure how far the desert moves. This year: into my kitchen.")],
 i='SUN_STONE',d=dict(g_vuur="The door handle is far too hot to touch. A note says: GYM closed for now. Do try the handle if you do not believe us."),
 pc=('camper',"I came in to cool down. The nurse healed me too. I did not have the heart to stop her."),mart=('fat_man',"The cold drinks sold out at eight this morning. I bought them."))
r('kratervallei','KRATERVALLEI','MUS_ROUTE113','ROUTE',lv=(22,25),v=dict(zuid='woestijndorp.noord',grot='kratergrot.zuid'),
 w='LUNATONE SOLROCK STARYU_REGIONAL ELGYEM GEODUDE DRILBUR CLEFAIRY SKARMORY SPUTNOT MINIOR_METEOR_RED BELDUM STELLET',i='MOON_STONE HYPER_POTION HARD_STONE',
 t=[('psy','Abel','ELGYEM 24,LUNATONE 25',"I knew you would come! I also said that yesterday, to nobody!","I did not see that one coming.","The stone in the middle hums. If you hear words, go and drink some water.")],
 n=[('scientist_1',"We point the big dish at the sky and listen.|So far we have heard a taxi company."),('hiker',"I threw a stone into the crater. It is all crater, so it was not difficult.")])
r('kratergrot','KRATERVALLEI','MUS_CAVE_OF_ORIGIN','UNDERGROUND',lv=(24,27),kans=8,v=dict(zuid='kratervallei.grot'),w='CLEFFA GEODUDE LUNATONE SOLROCK CARBINK ELGYEM CLEFAIRY SPUTNOT STELLET BELDUM SPUTNOT STELLET',i='COMET_SHARD STARDUST')
r('hogepas','HOGE PAS','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',lv=(25,28),v=dict(west='woestijndorp.pas',zuid='startstad.pas',disco='discogrot.zuid'),var='VAR_SIELO_PAS',
 w='SWINUB SNOVER RUFFLET_REGIONAL SWABLU_REGIONAL SNOM ABSOL SNEASEL VULPIX_ALOLA SANDSHREW_ALOLA MUDBRAY SKARMORY FRIGIBAX',i='GREAT_BALL REVIVE ICE_STONE',
 t=[('hik','Severo','MUDBRAY 27,PILOSWINE 28,GRAVELER 27',"This is the highest road in the region! And I am the tallest man on it!","I feel shorter.","From here it is downhill to the city. Your knees will hear about it."),
    ('bir','Renata','RUFFLET_REGIONAL 28,SWABLU_REGIONAL 28',"My birds do not like it up here. I do not like it either. Shall we?","Good. Now we can all go home.","The wind took my hat in spring. I still come and look.")],
 n=[('expert_f',"Do you hear that? A thumping, up there behind the rock. Every night. People need to sleep, you know."),('old_man',"Add a stone to the stack and ask for a safe trip. I asked for a chair once. Nothing yet.")])
r('discogrot','HOGE PAS','MUS_GAME_CORNER','UNDERGROUND',lv=(28,32),kans=18,v=dict(zuid='hogepas.disco'),
 w='ORICORIO_POM_POM SPINDA LOTAD_GAUCHO ORICORIO_SAMBA ORICORIO_CUMBIA ORICORIO_TANGO ORICORIO_BAILE LOMBRE_GAUCHO ORICORIO_PAU ORICORIO_SENSU HITMONTOP HITMONTOP')
r('cactuswoestijn','CACTUSWOESTIJN','MUS_DESERT','ROUTE',lv=(36,38),v=dict(noord='woestijndorp.zuid',zuid='kloven.noord',west='sneeuwtoppen.oost'),
 w='CACNEA CACTURNE MARACTUS KROKOROK BRAMBLIN SANDACONDA HIPPOWDON SKORUPI VIBRAVA SIGILYPH GABITE LARVESTA',vis='BARBOACH WHISCASH GUMFISH',i='HYPER_POTION MIRACLE_SEED ULTRA_BALL MAX_REPEL',
 t=[('cam','Nestor','CACTURNE 38,KROKOROK 38',"I set up my tent between two cacti! I turn over very carefully!","Ouch. That one was not the cactus.","Nobody steals from a tent like mine."),
    ('rui','Isidro','CLAYDOL_REGIONAL 39,YAMASK 37',"I dig for treasure! I have found sand! Stand still while I look under you!","Nothing under you either.","The old tower over there was somebody's grave. I dug next to it. Politely.")],
 n=[('picnicker',"West of here it gets cold in about ten minutes. I am wearing shorts under my coat, and a coat over my shorts."),('poke:MARACTUS',"MARACTUS: Mara! Tus!")])
r('sneeuwtoppen','SNEEUWTOPPEN','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',lv=(38,41),v=dict(oost='cactuswoestijn.west',zuid='meren.noord'),
 w='PILOSWINE ABOMASNOW SNEASEL FROSMOTH SANDSLASH_ALOLA BERGMITE GLOBSNAIL CRYOGONAL ABSOL NINETALES_ALOLA ARCTIBAX LAPRAS',i='HYPER_POTION ULTRA_BALL NEVER_MELT_ICE FULL_HEAL',
 t=[('blb','Ignacio','SNEASEL 41,MACHOKE 41',"I punched a snowman this morning! It deserved better, and so do you!","Now I know how it felt.","I rebuilt him. We are fine now.")],
 n=[('hiker',"On a clear day you can see the lakes to the south. I have been here for nine days."),('poke:GLACEON',"GLACEON: Glaa...")])
r('kloven','KLOVEN','MUS_ROUTE113','ROUTE',lv=(38,40),v=dict(noord='cactuswoestijn.zuid',west='wijnvallei.oost',oost='schroothoop.west'),
 w='GRAVELER KROKOROK GLIGAR PECKLITH SKARMORY VIBRAVA NACLSTACK CLAYDOL_REGIONAL TORKOAL GABITE GLIMMET LARVITAR',vis='BARBOACH WHISCASH BASCULIN_RED_STRIPED',i='ULTRA_BALL REVIVE HARD_STONE FIRE_STONE',
 t=[('hik','Leandro','GRAVELER 39,NACLSTACK 40,GLIGAR 39',"Every layer in this wall is a million years! I can wait! Can you?","I could not wait after all.","The purple layer is my favourite. A bad million years, but a lovely colour."),
    ('las','Marisol','PECKLITH 40,VIBRAVA 39',"I am drawing the canyon and you are standing in it!","I will just draw you in, then.","I ran out of orange on the second day.")],
 n=[('expert_m',"Shout something. Go on. It comes back in a better voice."),('worker_m',"East of here is where the old trains end up. Watch your trousers.")])
r('wijnvallei','WIJNVALLEI','MUS_ROUTE104','ROUTE',lv=(39,41),v=dict(oost='kloven.west',west='meren.oost'),
 w='SWELLOW SUNFLORA GROWLITHE PONYTA HARVESTILT MILTANK TAUROS COMBEE FLOETTE_RED HERACROSS LEAFEON CHANSEY',vis='MAGIKARP POLIWHIRL GOLDUCK',i='ORAN_BERRY LEPPA_BERRY LEAF_STONE',
 t=[('gau','Octavio','MILTANK 41,ARCANINE 42',"I own all of this, as far as you can see! Kindly look a little further!","I own that defeat as well, I suppose.","The left field is mine. The right field is my brother's. We do not discuss the middle.")],
 n=[('woman_4',"We harvest in autumn, we taste in winter, and in spring we remember where we left our shoes."),('girl_2',"I step on grapes for a living. My feet have been purple since March."),('poke:MILTANK',"MILTANK: Miiil.")],
 h=[('old_man',"This bottle is older than you are. Put it down."),('beauty',"I came for a weekend. That was six years ago."),('man_2',"My brother says the middle field is his. Did he say anything about the middle field?"),('expert_f',"A good grape has had a hard life. The same goes for my husband.")])
r('meren','MEREN','MUS_FORTREE','ROUTE',lv=(40,43),v=dict(oost='wijnvallei.west',west='gletsjer.oost',noord='sneeuwtoppen.zuid'),
 w='BIBAREL SWANNA DEERLING_AUTUMN DUBWOOL SAWSBUCK_AUTUMN FLOATZEL ALTARIA_REGIONAL DODRIO CAPYBARREL URSARING SMEARGLE DRAGONAIR',vis='POLIWHIRL FLOATZEL FEEBAS',i='HYPER_POTION MYSTIC_WATER WATER_STONE MAX_ETHER',
 t=[('fis','Evaristo','FLOATZEL 42,WHISCASH 42,GYARADOS 43',"Shh! You are scaring the fish! ...There are no fish. Fight me instead!","The fish were rooting for you.","I had one this big. I say that about every one."),
    ('cof','Noelia','SAWSBUCK_AUTUMN 43,SWANNA 43',"I run around the big lake every morning. You are standing on the finish line!","A new personal worst.","Seven kilometres. Six if you count the shortcut, and I do.")],
 n=[('gentleman',"I rent out the cabins. The view is included, the roof is extra."),('little_girl',"I threw bread in the lake and something said thank you."),('poke:DUCKLETT',"DUCKLETT: Kwa?")],
 h=[('man_3',"I came here to write a book. I have written the title. It is a good title."),('old_woman',"The leaves have been orange since I moved in. I am starting to think it is not autumn."),('camper',"The oven heats the room and the room heats the oven. I do not touch anything.")])
r('gletsjer','GLETSJER','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',lv=(42,45),v=dict(oost='meren.west',grot='gletsjergrot.west'),
 w='BERGMITE SEALEO PILOSWINE CRYOGONAL DEWGONG FROSMOTH GLOBSNAIL EISCUE_ICE WEAVILE CLIONICE AVALUGG BAXCALIBUR',vis='SEEL SHELLDER LAPRAS',i='ULTRA_BALL ICE_STONE FULL_HEAL',
 t=[('sai','Hilario','SEALEO 44,DEWGONG 44',"My ship is somewhere under here! I am waiting for it to come out!","Sunk again.","It moves a metre a day. By my sums I can sail on in eleven years.")],
 n=[('scientist_1',"The ice moves. I put a flag on it, and now somebody downstream has a flag."),('expert_m',"The road ahead broke off last week. There is a cave through the ice. It creaks, but it does that to everyone.")])
r('gletsjergrot','GLETSJERGROT','MUS_CAVE_OF_ORIGIN','UNDERGROUND',lv=(43,46),kans=8,v=dict(west='gletsjer.grot',oost='kustpad.west'),w='BERGMITE CRYOGONAL PILOSWINE SNEASEL FROSMOTH AVALUGG GLOBSNAIL WEAVILE CRYOMET GLACEON CRYOMET MAMOSWINE',i='HYPER_POTION DUSK_STONE ICE_HEAL NEVER_MELT_ICE MAX_REVIVE ICY_ROCK')
r('kustpad','KUSTPAD','MUS_ROUTE110','ROUTE',lv=(44,46),v=dict(west='gletsjergrot.oost',oost='havenstad.west'),
 w='PELIPPER KINGLER BRAMBLEGHAST SANDYGAST PALOSSAND SEALEO CRAMORANT TROPIUS MAREANIE DHELMISE KILOWATTREL TOXAPEX',vis='TENTACRUEL QWILFISH REMORAID',i='ULTRA_BALL PEARL REVIVE',
 t=[('sai','Baltasar','KINGLER 45,TENTACRUEL 45',"I have been at sea for a year! I forgot how to talk to people, so let us fight!","That was nice. Same time next year?","The harbour is just east. You will smell it before you see it."),
    ('bea','Rocio','DHELMISE 46,PELIPPER 45',"Sand in my shoes, salt in my hair, and now you!","And a loss on top of that.","I am going to lie down until the tide has an opinion.")],
 n=[('tuber_m',"I built a sandcastle and it bit me!"),('fisherman',"The steps up there lead nowhere. Very popular with couples.")])
r('havenstad','HAVENSTAD','MUS_SLATEPORT','TOWN',v=dict(west='kustpad.oost',oost='watervalroute.west',zee='zeeroute.west'),tier=3,
 n=[('sailor',"Everything in this city came in by ship. Including me. Including the smell."),('worker_m',"The water used to be purple on Tuesdays. Now it is only purple near the GYM."),
  ('beauty',"The tower on the POKéMON CENTER was meant to be a church. Then somebody fell off the roof and they needed a nurse."),('man_2',"I count containers. I do not want to talk about containers."),
  ('girl_3',"The upper row has the view, the lower row has the bakery. Nobody up there is happy."),('old_man',"I sit on this pier every day, waiting for a ship. No particular one."),('poke:WINGULL',"WINGULL: Pyuuu!")],
 h=[('man_5',"I live next to the factory road. After a while you only hear it when it stops."),('woman_3',"My son went to sea and came back with a tattoo of our own street."),('expert_f',"You can cure poison with an ANTIDOTE. You can also stop eating at the third stall.")],
 i='NUGGET DIVE_BALL',geef=('sailor',56,60,'DUIKPAK',"The sea south of here goes all the way to RIO DE SAUDADE. No bridge, no road.|I am too old for it. Take my gear. It works, I think.",'HM_SURF HM_DIVE',"Step up to the water and go. Where it is dark, you can go down.|Come back up where the light is."),d=dict(g_gif="A strange purple smoke comes from under the door. A note says: GYM closed for now. Breathe elsewhere."),
 pc=('sailor',"I get seasick on land. The nurse says there is no word for that. There should be."),mart=('woman_5',"I asked for something fresh. They gave me a REPEL."))
r('havenstad2','HAVENSTAD','MUS_SLATEPORT','TOWN',v={},
 n=[('woman_2',"From up here you can see the ships come in. You can also see who is late for work."),('fat_man',"Two stairs down for bread, two stairs up to eat it. I break even."),('poke:WINGULL',"WINGULL: Pyuuu!")],
 h=[('boy_3',"From this window I can see twelve ships. One of them has been sinking since Monday."), ('gentleman',"I am a captain. The ship is being repaired. It has been a long repair. I have a garden now."),
  ('lass',"I speak four languages. I use them to shout at the traffic."), ('fat_man',"Fish on Monday, fish on Tuesday. On Wednesday we eat out. At the fish place."),
  ('scientist_1',"I test the harbour water. It passed! It passed right through the bottle."), ('old_woman',"Seventeen stairs up, no lift. I throw my rubbish at people I like."),
  ('pokefan_m',"My GRIMER keeps the drains clean. The drains keep my GRIMER happy. I do nothing and it is wonderful."), ('camper',"I was only going to change trains here. Nobody told me about the trains."),
  ('maniac',"I have a map of every sewer in the city. Please ask me about it. ...No?"),
  ('man_1',"I moved up here for the quiet. Then they built the cranes."),('girl_1',"My room looks out on the sea. My brother's room looks out on my room."),('hiker',"Everyone says the upper town is flat once you are up. Everyone is wrong."),
  ('expert_m',"I painted my house pink so the ships could find it. None of them were looking."),('woman_4',"I hang the washing out at night. By day the gulls have opinions."),('youngster',"I counted the steps to the harbour. Then I had to come back up and lost count.")],i='PEARL_STRING')
r('watervalroute','WATERVALROUTE','MUS_ROUTE119','ROUTE',lv=(46,48),v=dict(west='havenstad.oost',oost='waterval.west'),
 w='MAGNETON WEEZING MUK_HOENN GARBODOR SKUNTANK BUZZQUITO TANGELA SCOLIPEDE CHARJABUG TOXTRICITY_AMPED HEATMOR PORYGON',vis='POLIWHIRL BASCULIN_RED_STRIPED BARBOACH',i='HYPER_POTION MAGNET THUNDER_STONE',
 t=[('sci','Damaso','MAGNETON 47,WEEZING 48',"Nobody is allowed near the plant! I am not allowed near it either, these days!","My badge stopped working too.","The chimneys are only steam. That is what it says on the chimneys."),
    ('you','Lisandro','BUZZQUITO 47,SCOLIPEDE 47',"I caught these right behind the fence! They glow a little!","They dimmed.","My mum says I have to wash my hands after every battle.")],
 n=[('worker_m',"I work at the plant. I press the green button. There is also a red button, but I am not on red until March."),('hiker',"You can hear it already, can you not? The falls. Or the plant. No, the falls."),('poke:MAGNEMITE',"MAGNEMITE: ...Bzz.")],
 d=dict(fabriek="The gate is locked. Something inside is making a very regular noise.|A sign says there have been zero days without an incident."))
r('waterval','WATERVAL','MUS_ROUTE119','ROUTE',lv=(48,50),v=dict(west='watervalroute.oost',zuid='krimpwereld.west',spoor='spooktunnel.oost'),
 w='TOUCANNON TROPIUS TANGELA WHIRLIPEDE GOLDUCK EXEGGUTOR_ALOLA AIPOM POLIWHIRL MOSAGUAR ARAQUANID PICARAIO SCYTHER',vis='BASCULIN_RED_STRIPED GYARADOS MILOTIC',i='ULTRA_BALL MYSTIC_WATER FULL_RESTORE RARE_CANDY WATER_STONE MAX_REPEL',
 t=[('cou','Gaspar','MOSAGUAR 49,GOLDUCK 49,PICARAIO 50',"I CANNOT HEAR A THING HERE! ARE WE FIGHTING?","WHAT? OH. WELL DONE.","IT IS QUIETER AT THE TOP. NOT MUCH."),
    ('las','Yolanda','TOUCANNON 49,TROPIUS 49',"My camera got wet, my map got wet, and I am still smiling!","All right. Now I am not.","The best view is from the top. You have to walk past all the other best views.")],
 n=[('old_man',"I was young when I started up the first stairs. I was still young at the second. Then I stopped to look."),('girl_1',"There is a rainbow every day at ten. At eleven the tourists come and it leaves."),('gentleman',"There is an old rail tunnel up on the east side. The last train went in a long time ago. In.")])
r('krimpwereld','KRIMPWERELD','MUS_PETALBURG_WOODS','ROUTE',lv=(50,52),v=dict(west='waterval.zuid',oost='strandroute.west'),
 w='BUTTERFREE VENOMOTH ARIADOS MASQUERAIN PARASECT NINJASK SHIINOTIC AMOONGUSS GALVANTULA VESPIQUEN PINSIR CENTISKORCH',vis='SURSKIT MASQUERAIN ARAQUANID',i='TINY_MUSHROOM BIG_MUSHROOM SILVER_POWDER MAX_REVIVE',
 t=[('bug','Tadeo','PINSIR 51,ARIADOS 51,MASQUERAIN 51',"Either the bugs are very big here or I am having a bad day!","A bad day, then.","I was taller this morning. I have marks on a mushroom to prove it.")],
 n=[('little_boy',"I climbed a flower and now I live up there. I came down for lunch."),('scientist_1',"The flowers are normal. I measured them. Then I measured the ruler.")])
r('strandroute','STRANDROUTE','MUS_ROUTE110','ROUTE',lv=(51,53),v=dict(west='krimpwereld.oost',oost='strandstad.west'),
 w='KINGLER PELIPPER TROPIUS EXEGGUTOR SQUAWKABILLY_GREEN PALOSSAND CRAMORANT TOUCANNON STARMIE GOLISOPOD KILOWATTREL RAICHU',vis='TENTACRUEL OCTILLERY CORSOLA',i='ULTRA_BALL BIG_PEARL MAX_POTION',
 t=[('sai','Anibal','OCTILLERY 52,KINGLER 52',"That little island is mine! I found it! It was in the sea!","Fine, you can have a corner of it.","I also claimed that rock. The PELIPPER disagrees."),
    ('bea','Catalina','STARMIE 53,RAICHU 53',"I am on holiday, so I am only going to try a little!","Imagine if I had tried.","I have three more days. I intend to do nothing with great care.")],
 n=[('tuber_f',"My brother buried me in the sand and then forgot which hill."),('fat_man',"I float very well. It is my one sport."),('poke:PELIPPER',"PELIPPER: Peeeh.")])
r('strandstad','STRANDSTAD','MUS_FU_BOSSA_VILLAGE','TOWN',v=dict(west='strandroute.oost',oost='glitchcity.west',noord='jungleafdaling4.zuid',zee='zeeroute.oost'),tier=4,
 n=[('beauty',"In this city you walk slowly, you talk quickly, and you are always late. Welcome."),('youngster',"The CENTER looks like a giant POKé BALL. My uncle tried to catch it. With a crane."),
  ('man_3',"We dance on Friday, Saturday and Sunday. Monday is for finding our shoes."),('tuber_m',"I can swim to the edge of the world and back before dinner. The edge is the red buoy."),
  ('old_woman',"There used to be a town east of here, just over the hill. There still is, I think. It is hard to say."),('girl_2',"The GYM is full of bugs. That is on purpose. The one in my kitchen is not."),('poke:LEDYBA',"LEDYBA: Ledi!")],
 h=[('man_4',"I have the sea on one side and my mother-in-law on the other. I look at the sea."),('lass',"I am practising for the parade. It is in eleven months. I am already behind."),
  ('fat_man',"The best rice in the city is on this street. The second best is in this pan."),('boy_2',"I kicked my ball onto the CENTER. It rolled off on the other side and hit the mayor."),
  ('expert_m',"I have played drums for sixty years. What? You will have to speak up."),('woman_1',"Everyone here has a cousin with a boat. Nobody has seen the boat."),
  ('maniac',"The town in the east: I took a photo of it. This photo. It was a different photo yesterday."),('hiker',"North of town the road climbs through the jungle, all the way up to the snow. You would have to be mad. I did it twice.")],
 i='HEART_SCALE BRIGHT_POWDER',d=dict(g_kever="Something with many legs is moving behind the door. A note says: GYM closed for now. They are fed on Thursdays."),
 pc=('beauty',"I got sunburn, my POKéMON got sunburn, and the nurse has sunburn. A fair city."),mart=('youngster',"They sell sun cream by the litre. That is not a joke. Look at me."))
r('glitchcity','GLITCH CITY','MUS_CAVE_OF_ORIGIN','ROUTE',lv=(53,56),v=dict(west='strandstad.oost'),
 w='PORYGON MISSINGRAPH PORYGON2 ELECTRODE ROTOM DITTO MAGNETON UNOWN ERRORLOG PORYGON2 UNOWN_QUESTION ERRORLOG',i='UP_GRADE PP_UP DUBIOUS_DISC',
 t=[('pom','Zero','PORYGON2 56,ELECTRODE 55',"I have been standing here since version one! Finally, somebody moves!","That was not in the script.","I would walk with you, but my legs are only for show.")],
 n=[('little_girl',"This is my house. That is also my house. I live in the other one."),('old_man',"Nice weather. Nice weather. Nice wea"),('old_man',"Do not mind him. He is me from Tuesday.")],
 h=[('mom',"Oh! You are home early. ...You are not mine, are you?"),('woman_4',"There were stairs in this room. We are getting used to it."),('mom',"Oh! You are home early. ...Did I already say that?"),('scientist_1',"I came to find out what is wrong here.|I found it. I put it back.")])
r('spoorroute','SPOORROUTE','MUS_ROUTE113','ROUTE',lv=(16,18),v=dict(noord='zoutvlakte.zuid',zuid='schroothoop.noord'),
 w='NACLI MUDBRAY NICKIT GROWLITHE STUNKY MAGNEMITE KOFFING HOUNDOUR TRUBBISH MINCCINO SCRAPSTACK VOLTORB',vis='MAGIKARP BARBOACH POLIWAG',i='GREAT_BALL SUPER_POTION PARALYZE_HEAL',
 t=[('hik','Ezequiel','MAGNEMITE 17,NACLI 18',"I am following the rails to see where they go! You go first!","You go first again.","They go to the scrapyard. Everybody told me that. I wanted to be surprised.")],
 n=[('worker_m',"I check these rails every week. No train in years, but nobody told me to stop."),('poke:GROWLITHE',"GROWLITHE: Raff!")])
r('schroothoop','SCHROOTHOOP','MUS_DESERT','ROUTE',lv=(18,21),v=dict(noord='spoorroute.zuid',west='kloven.oost',spoor='spooktunnel.west'),
 w='TRUBBISH SCRAPSTACK MAGNEMITE KOFFING GRIMER_HOENN VOLTORB CHARJABUG ARON GASTLY PAWNIARD ELECTRODE ROTOM',i='METAL_COAT IRON_BALL NUGGET SUPER_POTION',
 t=[('you','Fermin','TRUBBISH 20,ARON 20',"One man's rubbish is my whole collection!","Put me on the pile.","I found three left shoes today. I only need one more left foot."),
    ('kin','Eladio','SCRAPSTACK 21,KOFFING 20',"These engines still burn! So do I!","Out of steam.","The big one in the middle was the fastest engine on the line. Now it is the fastest thing in this yard.")],
 n=[('expert_m',"At night I hear a whistle from the tunnel. There is no line behind that tunnel. I went to look, but not far."),('worker_m',"West of here the canyons begin. The POKéMON are a good deal stronger there. I drove to the fence once. Good fence.")],
 h=[('old_woman',"I live in the driver's cab. The children wanted to know if it still works. It does not. I checked it with them, for safety."),('man_1',"First class! The seats are gone, the windows are gone, but the sign is still up.")])
r('spooktunnel','SPOOKTUNNEL','MUS_MT_PYRE','UNDERGROUND',lv=(44,48),kans=8,v=dict(west='schroothoop.spoor',oost='waterval.spoor'),w='HAUNTER DUSCLOPS LAMPENT MISDREAVUS HEXPRESS BANETTE SABLEYE HEXPRESS GOLURK SPIRITOMB CARKOL MISMAGIUS',i='SPELL_TAG DUSK_STONE MAX_POTION')
r('meerroute','MEERROUTE','MUS_FU_ALTIPLANO','ROUTE',lv=(28,31),v=dict(west='startstad.meer',noord='hoogmeer.zuid'),
 w='MUDBRAY NATU WOOLOO MINCCINO GRAVELER HOUNDOUR KISKIDDO SANDSLASH ABSOL BRONZOR CUYCHU TEDDIURSA',vis='MAGIKARP BARBOACH QUAGSIRE',i='SUPER_POTION GREAT_BALL REVIVE',
 t=[('pic','Graciela','DUBWOOL 30,CUYCHU 30',"I knitted this scarf from my own POKéMON! Come closer and feel it! Then fight!","The scarf held up better than I did.","It takes two WOOLOO to make a coat. They are both fine. Only cold."),
    ('cam','Anselm','MUDSDALE 31,HOUNDOUR 30',"The lake is right over there! I have been saying that since yesterday!","Lost in both senses.","Keep the hill on your left. Or was it right? Keep the hill.")],
 n=[('hiker',"The stone towers are very old. People were smaller then, look at the doors. Or they liked crawling."),('poke:WOOLOO',"WOOLOO: Baaa.")])
r('hoogmeer','HOOG MEER','MUS_FU_ALTIPLANO','ROUTE',lv=(30,33),v=dict(zuid='meerroute.noord',oost='ruinestad.west'),
 w='PSYDUCK WOOPER SURSKIT DUCKLETT NATU QUAGSIRE MASQUERAIN GOLDUCK SWANNA BRONZOR XATU DRATINI',vis='MAGIKARP QUAGSIRE FEEBAS',i='HYPER_POTION MYSTIC_WATER ULTRA_BALL PEARL',
 t=[('fis','Teodoro','QUAGSIRE 32,GOLDUCK 33',"My boat is made of reeds! My rod is made of reeds! My POKéMON are not!","Made of reeds after all.","If you sit still on the island you can feel it move. If you stand up, everybody can."),
    ('las','Amparo','XATU 33,SWANNA 32',"I live on an island I built myself! No visitors before noon!","All right, all right. Come in.","Every spring we put new reeds on top. My house is mostly older floors.")],
 n=[('old_woman',"There is a city down there. When the water is very still you can see a roof.|I dropped my glasses in the year I wanted to look."),('fisherman',"The walkways are new. Before that we shouted."),('little_boy',"My room moved three metres last night. Nobody believes me."),('poke:PSYDUCK',"PSYDUCK: ...Psy?")],
 h=[('expert_m',"The walls are reed, the roof is reed, the bed is reed. The soup, happily, is potato."),('woman_2',"We tie the island down in the evening. My sister forgot once. We had breakfast in the harbour."),
  ('man_3',"I would never live on the water. My floor stays where I left it."),('girl_1',"I dive for the sunken city. So far I have a spoon.")])
r('kleurenberg','KLEURENBERG','MUS_FU_ALTIPLANO','ROUTE',lv=(30,33),v=dict(west='sneeuwbergen.oost',oost='ruinestad.zuid',noord='wolken.zuid'),
 w='GRAVELER NATU WOOLOO SWABLU_REGIONAL ABSOL BRONZOR LAIRON RUFFLET_REGIONAL CARBINK CASTFORM_NORMAL SMEARGLE LARVITAR',i='GREAT_BALL HYPER_POTION SHINY_STONE FULL_HEAL',
 t=[('hik','Candido','LAIRON 32,GRAVELER 32',"Pink, orange, blue, purple! I have climbed them all! You are in the orange!","I am going to lie down in the blue.","They ask me if somebody painted it. I say yes. It is easier."),
    ('coo','Joaquin','XATU 33,ABSOL 33',"The path splits, the mountain does not care, and neither do I!","I care a little.","Straight up from here there is nothing but sky. The path goes on, though. Odd.")],
 n=[('girl_3',"I am painting the mountain. It keeps changing colour when the sun moves, so I have forty paintings."),('poke:SMEARGLE',"SMEARGLE: Smea! Smea!")])
r('wolken','WOLKEN','MUS_ROUTE120','ROUTE',lv=(44,48),v=dict(zuid='kleurenberg.noord',ruimte='ruimte.beneden'),kans=8,
 w='ALTARIA_REGIONAL SWABLU_REGIONAL ALTARIA XATU SKARMORY CASTFORM_NORMAL NOCTOWL DRAGONAIR HARPIARY SIGILYPH AXOLAUNCH DRAGONITE',i='SKY_PLATE MAX_POTION STAR_PIECE',
 t=[('bir','Celeste','ALTARIA 48,SKARMORY 47',"Do not look down! I looked down in the beginning, and I am still here!","Now I have to look down.","You get used to the floor being soft. You do not get used to the holes.")],
 n=[('scientist_1',"The temple up there has a door and no back wall. I measured it. Behind the door it is night."),('old_man',"I walked up here to see where the clouds come from. They come from here.")])
r('ruinestad','RUÏNESTAD','MUS_FORTREE','TOWN',v=dict(west='hoogmeer.oost',oost='inkapad.west',noord='psychictempel.zuid',zuid='kleurenberg.oost'),tier=2,hand=True,
 n=[('old_woman',"Every ring of the field has its own weather. Potatoes above, maize in the middle, frogs at the bottom.",12,24),('hiker',"The walls have no cement. You cannot get a knife between the stones. I bent four knives.",28,42),
  ('expert_m',"The water comes down from the mountain, past the GYM, into the field. Five hundred years without a plumber.",25,11),('little_girl',"I counted the stones in that wall. I got to nine hundred and then a man asked me the way.",34,33),
  ('man_2',"Up those steps in the north-east there is a road to the temple. People come back very calm. It is unsettling.",18,31)],
 h=[('man_1',"My wall is five hundred years old. My roof is from last Tuesday."),('woman_3',"We found a wall under the kitchen. And under that wall, another kitchen."),('expert_f',"A Dragon POKéMON fears three things: ice, other dragons, and my late aunt."),
  ('boy_1',"I want to be a stonemason. I have a stone."),('old_man',"The road east goes to the League. It has been closed, open, and closed again. I stopped asking."),('lass',"We have eighty kinds of potato. Do you want to hear them?"),
  ('gentleman',"I sell genuine antiques. This one was made this morning, genuinely."),('picnicker',"I came to see the ruins, but people keep living in them."),('camper',"North of the League road there are ruins without people. One of the temples there looked at me.")],
 d={(22,9):"The door is one single slab of stone. A note says: GYM closed for now. Lifting is at your own risk."},pcd=(7,40),martd=(37,40),
 pc=('old_man',"I come here for the chairs. In my own house everything is stone."),mart=('girl_2',"I asked for something light. They have a feather. It is very good."))
r('inkapad','INKAPAD','MUS_ROUTE120','ROUTE',lv=(34,36),v=dict(west='ruinestad.oost'),
 w='BRONZOR GOLETT NATU PITALING XATU YAMASK BALTOY SIGILYPH HAPPINY DEINO DREEPY AXOLAUNCH',i='ULTRA_BALL HYPER_POTION',
 t=[('rui','Prudencio','GOLETT 36,BRONZOR 36,CLAYDOL 37',"Every stone here has a story! This one is about you losing!","I misread it.","The houses are empty. Somebody still sweeps them.")],
 n=[('old_woman',"Left foot, right foot. That is the whole secret, dear."),('poke:NATU',"NATU: ...")])
r('inkapad2','INKAPAD','MUS_ROUTE120','ROUTE',lv=(35,37),v=dict(noord='verlaten_ruines.zuid'),
 w='BRONZOR GOLETT NATU PITALING XATU YAMASK BALTOY SIGILYPH HAPPINY DEINO DREEPY AXOLAUNCH',i='RARE_BONE',
 t=[('dra','Leocadio','PITALING 36,SHELGON 37',"This road was made for messengers! They ran for days! I got tired at the first stairs!","Now I am tired and beaten.","They carried news in knots. I tried it. I sent my mother a very rude rope.")],
 n=[('hiker',"The path to the east goes to the ruins nobody lives in. The big temple there has a very inviting doorway.|I did not go in. It smelled of breath.")])
r('inkapad3','INKAPAD','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',lv=(36,38),v=dict(oost='league.west'),
 w='SNOVER BERGMITE XATU SNEASEL GOLETT ABSOL SIGILYPH NINETALES_ALOLA ABOMASNOW DEINO DREEPY SKARMORY',i='DRAGON_FANG REVIVE STAR_PIECE',
 t=[('exp','Wenceslao','XATU 37,MACHOKE 37',"The League is at the end of this road. I have been at the end of this road for years. Show me!","You may walk on.","It is not the distance. It is what stands at the door.")],
 n=[('man_3',"The door of the temple is open. I have been getting ready to walk in since this morning."),('poke:ABSOL',"ABSOL: Hrrr.")])
r('verlaten_ruines','VERLATEN RUÏNES','MUS_CAVE_OF_ORIGIN','ROUTE',lv=(34,37),v=dict(zuid='inkapad2.noord'),hand=True,
 w='GOLETT BRONZOR YAMASK SIGILYPH BALTOY PHANTUMP PARAS UNOWN BRONZONG SPIRITOMB UNOWN COFAGRIGUS',n=[('hiker',"Listen. No wind, no birds. Only that temple, and it is not making a sound either. Very loudly.",22,41)])
r('league','LEAGUE','MUS_EVER_GRANDE','TOWN',v=dict(west='inkapad3.oost'),tier=5,i='RARE_CANDY',
 n=[('expert_m',"All the great TRAINERS have climbed these steps. Most of them have also come down again."),('gentleman',"I came to watch the finals. They have not started. I have been here since the previous finals."),
  ('man_3',"I have everything ready. My POKéMON, my victory speech, my other speech."),('picnicker',"The gold is only on the outside. I checked, very quietly.")],
 d=dict(league="The gates are closed. Eight round holes are cut in the stone, each the size of a BADGE.|Please do not put coins in them."),
 pc=('black_belt',"Last CENTER before the end. I have been resting for a month. I am very rested."),mart=('rich_boy',"I bought ninety-nine of everything. Now I cannot stand up."))
r('psychictempel','PSYCHIC TEMPEL','MUS_MT_PYRE','ROUTE',lv=(54,57),v=dict(zuid='ruinestad.noord',oost='haven.west'),
 w='XATU HYPNO KADABRA_REGIONAL NOCTOWL BEHEEYEM BRONZONG CLAYDOL MR_MIME DEERLING_SPRING ESPEON GRAINGLASS SOULIBRI',vis='POLIWHIRL SLOWPOKE SLOWBRO',i='TWISTED_SPOON DAWN_STONE MAX_ETHER',
 t=[('psy','Teofilo','HYPNO 56,CLAYDOL 56,BEHEEYEM 57',"You were going to say hello! I answered an hour ago!","I had also seen this. I came anyway.","The temple opens when it feels like it. Do not knock. It takes that badly.")],
 n=[('expert_f',"I sat here for a year without a thought in my head. Then I wondered if I had left the stove on."),('poke:ESPEON',"ESPEON: ...Esp.")],
 d=dict(tempel="The doorway is dark and it does not let you through.|You have the feeling that you were just politely asked to come back later."))
r('haven','HAVEN','MUS_DEWFORD','TOWN',v=dict(west='psychictempel.oost',zuid='nevelwoud.noord',boot='galapagos.boot'),tier=4,
 n=[('sailor',"The boat to the islands leaves when you get on. Good system. Very punctual."),('fisherman',"We used to have fish here. Then the POKéMON told the fish."),('little_girl',"I wave at every boat. One waved back. Now I have a pen friend."),
  ('old_man',"Nothing happens here, and then it is evening. I recommend it."),('woman_2',"The road south goes into the mist. Hold on to somebody. Preferably somebody you know."),('poke:WAILMER',"WAILMER: Waaail.")],
 h=[('man_5',"I am the lighthouse keeper. We do not have a lighthouse. I stand outside with a lamp."),('woman_1',"My husband is out at sea. He is on that boat there. I can see him. He never waves back."),('girl_2',"I collect shells. The living ones object."),
  ('sailor',"I get up at four, sail, and I am home by nine. In the evening I am unbearable."),('expert_m',"Forty years at sea and I never learned to swim. It motivates you to stay on the boat.")],
 i='BIG_PEARL SHELL_BELL',pc=('tuber_f',"I fell off the pier. Twice. The second time was to show the nurse how."),mart=('sailor',"I need rope, lamp oil and a birthday card. Two out of three."))
r('galapagos','GALÁPAGOS','MUS_ROUTE104','ROUTE',lv=(56,59),v=dict(boot='haven.boot'),
 w='TORKOAL KINGLER CRAMORANT NOSEPASS TURTONATOR KILOWATTREL PELIPPER MAGCARGO TORKOAL CORSOLA COALOSSAL BOMBIRDIER',vis='TENTACRUEL MANTINE ALOMOMOLA',i='CHARCOAL FIRE_STONE MAX_REVIVE BIG_NUGGET ULTRA_BALL',
 t=[('sai','Ambrosio','ALOMOMOLA 58,KINGLER 58',"I was shipwrecked here! There is a boat every hour! I am still shipwrecked!","Rescued, against my will.","I have a hut, a hammock and no letters. Do not tell anyone."),
    ('coo','Valerio','TURTONATOR 59,KILOWATTREL 58',"Everything on this island is one of a kind! Me too!","One of many, then.","I came to study the POKéMON. They came to study my lunch.")],
 n=[('scientist_1',"The same bird has a different beak on every island. I have written it all down. I feel this could be important."),('tuber_m',"The turtle by the rock is two hundred years old! He told me! It took all day."),('expert_f',"The black ground is young. It was liquid when I was a girl. I may be exaggerating."),('poke:TORKOAL',"TORKOAL: ...Tooor.")],
 h=[('man_4',"No clock, no calendar. I know it is Sunday because the boat has a flag."),('scientist_1',"I have been drawing one TORKOAL for six months. He has not moved, but I keep getting better.")],tier=4,
 pc=('swimmer_m',"I swam here! ...From the boat. But I swam!"))
r('nevelwoud','NEVELWOUD','MUS_PETALBURG_WOODS','ROUTE',weer='WEATHER_FOG_HORIZONTAL',lv=(56,59),v=dict(noord='haven.zuid',oost='onweersmoeras.west',zuid='tafelberg.noord',fee='feewereld.zuid'),
 w='TREVENANT NOCTOWL BUTTERFREE LIEPARD URSARING ROSELIA ALTARIA TROPIUS SAWSBUCK_SPRING FERROTHORN ZOROARK HYDREIGON',vis='POLIWHIRL GOLDUCK DREDNAW',i='BLACK_GLASSES LEAF_STONE ULTRA_BALL FULL_RESTORE',
 t=[('hex','Eulalia','TREVENANT 58,MISMAGIUS 58',"I have been following you for an hour. Or you have been following me. Let us settle it.","It was you, then.","In the mist everybody is a stranger. Even Pablo, and I am married to Pablo."),
    ('nin','Pablito','LIEPARD 58,ZOROARK 59',"You cannot see me! ...You are looking straight at me.","How did you do that?","I will hide again. Count to a hundred, and do not look near the pond."),
    ('bug','Ramiro','BUTTERFREE 58,FORRETRESS 58,VIVILLON_JUNGLE 58',"There was a rare one right here and you walked through it!","It is gone. So am I.","It was blue, or it was a leaf.")],
 n=[('old_woman',"There is a hole in the rock to the west. I put my hand in once and it smelled of sugar."),('hiker',"South is the table mountain, east is the swamp. Or the other way around. I follow whoever looks sure.")])
r('feewereld','FAIRY WERELD','MUS_ROUTE104','ROUTE',lv=(57,60),v=dict(zuid='nevelwoud.fee'),
 w='CLEFABLE FLOETTE_RED CLEFAIRY SYLVEON GRIMMSNARL MIMIKYU_DISGUISED TINKATUFF LANYMPH FLORGES_RED TINKATON FROSMOTH AXOLAUNCH',vis='SLOWPOKE ALOMOMOLA CLIONICE',i='FAIRY_FEATHER MOON_STONE SHINY_STONE PP_UP',
 t=[('psf','Aurora','SYLVEON 60,CLEFABLE 59,FLORGES_RED 60',"Take your shoes off. Think of a colour. Now fight.","You were thinking of green. Nobody ever does.","Do not eat anything here. It is not dangerous. It is somebody's.")],
 n=[('little_girl',"I have been playing here since yesterday! Or since I was small. Is it dinner time?"),('poke:CLEFAIRY',"CLEFAIRY: Pippi!")])
r('onweersmoeras','ONWEERSMOERAS','MUS_ROUTE119','ROUTE',weer='WEATHER_RAIN_THUNDERSTORM',lv=(58,61),v=dict(west='nevelwoud.oost',oost='smeltkroes.noord'),
 w='QUAGSIRE SEISMITOAD STUNFISK TOXICROAK LUDICOLO GOLDUCK MASQUERAIN LANTURN GALVANTULA EELEKTRIK POLITOED GOODRA',vis='EELEKTRIK STUNFISK WHISCASH',i='DAMP_ROCK THUNDER_STONE MAX_POTION MAX_REPEL',
 t=[('par','Filomena','LUDICOLO 60,SEISMITOAD 60',"I have an umbrella and no regrets!","One regret.","It has rained since I left the house. I left the house in April."),
    ('fis','Crispin','EELEKTRIK 60,STUNFISK 60,WHISCASH 61',"Metal rod, standing in water, thunder overhead! I have never felt more alive!","A bit less alive now.","The hair is new. It just happened.")],
 n=[('hiker',"Do not stand under the big trees. Do not stand in the open either. Keep moving, that is what I do. I have not sat since Friday."),('poke:POLITOED',"POLITOED: Croak!")])
r('smeltkroes','SMELTKROES','MUS_LILYCOVE','TOWN',v=dict(noord='onweersmoeras.oost',west='tafelberg.oost',zuid='rivierroute.noord'),tier=5,
 n=[('gentleman',"Seven kinds of houses, nine kinds of bread and one roundabout. That is where it goes wrong."),('girl_1',"My mother is from the coast, my father is from the snow. We keep the window half open."),
  ('expert_m',"Everyone came here from somewhere else. I came from across the road, and I still get asked about it."),('woman_5',"The market has everything. I went in for salt and I own a drum."),
  ('youngster',"The GYM LEADER waters the whole town. If you stand still too long, you get done as well."),('poke:LEAFEON',"LEAFEON: Leaf!")],
 h=[('man_1',"I built the house my grandfather had. Then it turned out my grandfather never finished it."),('old_woman',"A hut on poles, in the middle of town. It never floods here. But if it does, I will laugh."),('expert_f',"Stone keeps the heat out. And the neighbours. Mostly the neighbours."),
  ('lass',"I cook with my grandmother's recipe. It says: enough of everything, until done."),('hiker',"A chalet, yes. For the snow. I am an optimist."),('boy_2',"I live on the top floor and my best friend on the ground floor. We talk through the washing."),
  ('man_3',"The hut was here first. The town came later. They were very polite."),('beauty',"I moved in for a year. Then the bread happened."),('scientist_1',"The flat mountain west of here has POKéMON nobody has ever described. The people who go up come down and start talking about the view.")],
 i='LEAF_STONE LEFTOVERS',d=dict(g_blad="Roots have grown over the door. A note says: GYM closed for now. The plants made the decision."),
 pc=('woman_4',"The nurse speaks every language in town. She says the same thing in all of them: sit down."),mart=('man_2',"I came for one BALL. They only count in local units. I now have a sack."))
r('tafelberg','TAFELBERG','MUS_ROUTE120','ROUTE',lv=(62,66),v=dict(noord='nevelwoud.zuid',oost='smeltkroes.west',zuid='kruinwoud.noord'),
 w='VICTREEBEL VIGOROTH DUBWOOL GLIMMORA LANYMPH TROPIUS POLITOED ALTARIA ROSERADE GLISCOR LANYMPH TYRANITAR',vis='POLITOED GYARADOS MILOTIC',i='EARTH_PLATE RARE_CANDY MAX_REVIVE ULTRA_BALL FULL_RESTORE',
 t=[('cof','Emperatriz','VICTREEBEL 65,GLISCOR 65,LANYMPH 65',"Everything up here has been alone for a very long time. Me since Thursday.","Company at last.","I saw something small and pink above the falls. It looked at me as if I was the rare one.")],
 n=[('old_man',"The top is flat. I climbed for two days to stand on something flat. We have flat at home."),('poke:BELLSPROUT',"BELLSPROUT: Bell, bell.")])
r('rivierroute','RIVIERROUTE','MUS_ROUTE119','ROUTE',lv=(63,66),v=dict(noord='smeltkroes.zuid',west='verdronkenwoud.oost'),tier=5,
 w='GOLDUCK FLOATZEL TANGROWTH VIGOROTH HERACROSS MOSAGUAR LUDICOLO TOUCANNON KROOKODILE YANMEGA QUAQUAVAL GOODRA',vis='GYARADOS BASCULIN_RED_STRIPED DREDNAW',i='MAX_POTION ULTRA_BALL MYSTIC_WATER REVIVE',
 t=[('fis','Primitivo','GYARADOS 65,DREDNAW 65',"The river took my boat, my hat and my lunch! What do you want?","Take the win. Everything else is gone.","Downstream it is all under water. The trees do not mind."),
    ('cou','Santiago','MOSAGUAR 66,HERACROSS 65,FLOATZEL 65',"I paddled here from the coast against the current! You are not the hardest thing today!","Second hardest.","Rest at the house by the river. The nurse there does not ask questions. She does sigh.")],
 n=[('woman_2',"This is the last CENTER before the drowned forest. I would not skip it. I skipped it."),('poke:CHEWTLE',"CHEWTLE: Grr. Grr!")],
 h=[('expert_m',"The river goes up in spring and down in autumn. So does my ladder.")],pc=('hiker',"I am only here until my boots are dry. That was in February."))
r('verdronkenwoud','VERDRONKEN WOUD','MUS_ROUTE119','ROUTE',lv=(65,68),v=dict(oost='rivierroute.west',west='diepejungle.oost',noord='kruinwoud.zuid'),
 w='TANGROWTH SCOLIPEDE PARASECT DREDNAW ARIADOS SEVIPER POLITOED ARAQUANID KECLEON YANMEGA SLAKING MILOTIC',vis='BASCULIN_RED_STRIPED SHARPEDO ALOMOMOLA',i='FULL_RESTORE POISON_BARB MAX_REVIVE BIG_MUSHROOM',
 t=[('bug','Aurelio','YANMEGA 67,ARAQUANID 67,VIKAVOLT 68',"The bugs here can swim! I cannot! Let us stay on the planks!","Overboard, in a manner of speaking.","The planks are new. The old ones are down there. So are the older ones."),
    ('exf','Perpetua','TANGROWTH 68,POLITOED 67',"Half the year this is a forest. Half the year it is a lake. All year it is mine.","Half of it is yours.","When the water drops you can walk where the fish are now. The fish hate it.")],
 n=[('sailor',"I tied my boat to a treetop. In summer I will need a very long ladder."),('poke:MASQUERAIN',"MASQUERAIN: Rrrain...")])
r('kruinwoud','KRUINWOUD','MUS_FU_RAINFOREST','ROUTE',lv=(63,66),v=dict(liaan1='kruinen.stam1',liaan2='kruinen.stam2',**{f'neer_{n}':f'kruinen.gat_{n}' for n in ('roze','oost','west','fout1','fout2')}),
 w='TANGROWTH VIGOROTH VICTREEBEL SCOLIPEDE BUZZQUITO TROPIUS LEAFEON VENOMOTH MOSAGUAR PITAREX VOLUGO BATANGO',vis='POLITOED GOLDUCK MILOTIC',i='TM_ENERGY_BALL MAX_REVIVE RARE_CANDY FULL_RESTORE BIG_MUSHROOM LEAF_STONE',
 n=[("bug_catcher","Stand still! Something rare just landed on you!|No. Leaf.|The rare ones live upstairs. I am not good with stairs. Or lianas.",70,60),
  ('expert_f',"Each big tree has its own colour, and it looks the same from above.|People climb up, walk about and jump down a hole. I look at the crown first. I am too old to land just anywhere.",47,49),
  ('hiker',"Pink leaves come down the stream after rain. There is no pink tree anywhere on this path. I have walked it eleven times.",31,62),('poke:SLAKOTH',"SLAKOTH: ...Slaaa.",56,46)],
 wild=('DRAGONAIR',60,14,23,'KRUINWOUD_DAL'))
r('kruinen','KRUINWOUD','MUS_FU_RAINFOREST','ROUTE',lv=(63,66),kans=8,v={},
 w='TOUCANNON BUZZQUITO VIGOROTH VENOMOTH TROPIUS VOLUGO LEAFEON HERACROSS ALTARIA BATANGO PITAREX SOULIBRI',i='ULTRA_BALL BIG_MUSHROOM MAX_ELIXIR MIRACLE_SEED',
 n=[("lass","I dropped my sandwich down the hole by the gold tree. It landed exactly below. I checked.",77,43),
  ('boy_2',"I fell through the one near the ladder twice. It just puts you back on the path. Very educational.",47,47),('poke:AIPOM',"AIPOM: Kikiki!",62,47)])
r('diepejungle','DIEPE JUNGLE','MUS_FU_RAINFOREST','TOWN',v=dict(oost='verdronkenwoud.west',west='jungleafdaling4.oost'),tier=5,lv=(68,70),
 w='SLAKING TANGROWTH SCOLIPEDE PINSIR HERACROSS SEVIPER MOSAGUAR LUDICOLO KECLEON VOLCARONA SINGULORD COSMODOME',
 n=[('expert_m',"There is no light here at night but the sky. That is why the GYM is here. That, and the rent."),('little_boy',"Something fell behind our house and it is still warm."),('woman_4',"The trees were here first. We ask before we build. They have not said no."),
  ('scientist_1',"No signal, no road, no post. My best work so far."),('hiker',"West of here a path climbs all the way back to the high city. It took me a week. Mosquitoes included."),('poke:AIPOM',"AIPOM: Kiki!")],
 h=[('old_woman',"We count the stars and then we count the children. In that order. The stars are easier."),('man_5',"I heard you coming an hour ago. You walk like a tourist."),('girl_3',"My bed is so high that I can touch the monkeys. They touched me first."),
  ('expert_f',"This is the meeting house. We meet every evening. Tonight we discuss who keeps bringing up the roof."),('boy_3',"The big tree is hollow. I am not allowed to say what is in it. Leaves. It is leaves."),('lass',"The LEADER came for one night to look at a comet. That was in my mother's time.")],
 i='COMET_SHARD BIG_NUGGET',d=dict(g_ster="The door is as cold as a clear night. A note says: GYM closed for now. Look up in the meantime."),
 pc=('scientist_1',"The nurse here heals anything. I came in with a broken telescope."),mart=('little_girl',"They have one ice cream. It is not for sale. I look at it every day."))
r('jungleafdaling','JUNGLE-AFDALING','MUS_ROUTE119','ROUTE',lv=(66,68),v=dict(noord='startstad.jungle',sneeuw='sneeuwbergen.zuid'),var='VAR_SIELO_JUNGLE',
 w='ABOMASNOW MAMOSWINE WEAVILE TOUCANNON ABSOL GLISCOR NOCTOWL FROSMOTH SKARMORY GOLEM NINETALES_ALOLA AVALUGG',i='MAX_ELIXIR',
 t=[('hik','Hipolito','GOLEM 68,TOUCANNON 68',"Snow at the top, jungle at the bottom! I packed for both and I am carrying all of it!","At least my bag is lighter. Emotionally.","Take a layer off at every staircase. By the bottom you will be ready for the beach.")],
 n=[('picnicker',"Four roads meet on this mountain. I have been to all of them, looking for the fifth.")])
r('jungleafdaling2','JUNGLE-AFDALING','MUS_ROUTE119','ROUTE',lv=(66,68),v={},
 w='VIGOROTH TANGROWTH TOUCANNON SCOLIPEDE HERACROSS BUZZQUITO VENOMOTH TROPIUS BIBUILDER PINSIR MOSAGUAR SLAKING',i='FULL_RESTORE',
 n=[('old_man',"I walk up on Monday and down on Thursday. My doctor said to take the stairs."),('poke:TOUCANNON',"TOUCANNON: Kra-kow!")])
r('jungleafdaling3','JUNGLE-AFDALING','MUS_ROUTE119','ROUTE',lv=(67,69),v={},
 w='VIGOROTH TANGROWTH TOUCANNON SCOLIPEDE HERACROSS BUZZQUITO VENOMOTH TROPIUS BIBUILDER PINSIR MOSAGUAR SLAKING',i='ULTRA_BALL MIRACLE_SEED',
 t=[('coo','Maximo','SCOLIPEDE 69,HERACROSS 68,VIGOROTH 68',"I came down the fast way! I fell!","Down again.","The long way is behind you, the short way is under you.")],
 n=[('poke:PINSIR',"PINSIR: Tsssk!")])
r('jungleafdaling4','JUNGLE-AFDALING','MUS_FU_RAINFOREST','ROUTE',lv=(67,69),v=dict(oost='diepejungle.west',zuid='strandstad.noord',zwam='zwammenrijk.zuid'),
 w='VIGOROTH TANGROWTH TOUCANNON SCOLIPEDE HERACROSS BUZZQUITO VENOMOTH TROPIUS BIBUILDER PINSIR MOSAGUAR SLAKING',vis='POLITOED GYARADOS WHISCASH',i='BIG_MUSHROOM MAX_REVIVE',
 n=[('girl_3',"The big tree is hollow. I shouted into it and somebody shouted back. It was not my voice."),('expert_f',"The jungle grows over the path every night. Every morning it is there again. Nobody knows who does that.")])
r('zwammenrijk','ZWAMMENRIJK','MUS_FU_RAINFOREST','UNDERGROUND',lv=(66,69),v={},
 w='AMOONGUSS SHIINOTIC PARASECT BRELOOM GENGAR SABLEYE CHANDELURE CLEFABLE VENOMOTH MISMAGIUS GLIMMORA SPIRITOMB',i='BALM_MUSHROOM BIG_MUSHROOM MAX_REVIVE RARE_CANDY MOON_STONE FULL_RESTORE',
 n=[('scientist_1',"They light up when something walks past. I have been standing still for an hour. They are lighting up."),('old_woman',"I pick the small ones. The big ones pick you, dear."),('poke:MORELULL',"MORELULL: Mooo-re.")])
r('zeeroute','ZEEROUTE','MUS_ROUTE119','ROUTE',lv=(47,50),v={},
 w='WINGULL PELIPPER KRABBY KINGLER TROPIUS CRAMORANT PELIPPER KINGLER CRAMORANT SWANNA TROPIUS SWANNA',surf='TENTACRUEL PELIPPER MANTINE SHARPEDO LAPRAS',vis='GYARADOS QWILFISH KINGDRA',i='BIG_PEARL ULTRA_BALL MAX_POTION SPLASH_PLATE PEARL_STRING RARE_CANDY',
 n=[('sailor',"The dark patches are deep. There is light down there. I do not ask from what.",13,31),('fisherman',"I rowed here to be alone. Then a WINGULL sat down.",116,32),('poke:WINGULL',"WINGULL: Pyuuu!",60,43)],
 dive=[(37,'onderwater',18,52),(57,'onderwater',37,54),(79,'onderwater',50,60),(999,'onderwater',74,50)])
r('onderwater','ZEEROUTE','MUS_UNDERWATER','UNDERWATER',weer='WEATHER_UNDERWATER_BUBBLES',lv=(47,51),v={},
 surf='CLAWITZER CORSOLA LANTURN CLOYSTER DRAGALGE',i='DEEP_SEA_TOOTH DEEP_SEA_SCALE SHELL_BELL BIG_PEARL COMET_SHARD',
 n=[('poke:CORSOLA',"CORSOLA: Sola!",30,55),('poke:LANTURN',"LANTURN: Laaan...",62,30)],
 dive=[(27,'zeeroute',26,26),(44,'zeeroute',48,28),(62,'zeeroute',66,24),(999,'zeeroute',92,30)])
r('ruimte','RUIMTE','MUS_RAYQUAZA_APPEARS','UNDERGROUND',lv=(60,65),kans=8,v={},
 w='LUNATONE SOLROCK CLEFABLE BEHEEYEM MINIOR_METEOR_RED ORBIWATCH SUPERNYX METAGROSS LUNACRIM SOLCLIPSE CRYOMET COSMODOME',i='COMET_SHARD METEORITE STAR_PIECE',
 n=[('scientist_1',"We are not lost. We know exactly where we are. We do not know where everything else went."),('man_5',"I came through the temple door to look for my hat. It is out there somewhere. It is still moving."),('poke:CLEFAIRY',"CLEFAIRY: Pippi!")])
# niet-bestaande of uitgezette soorten worden door sielo_wereld.py gemeld
SCHERMNAAM={k:v['scherm'] for k,v in R.items()}
KL=dict(hik=('hiker','Hiker','Hiker','Hiker','Male'),cam=('camper','Camper','Camper','Male','Male'),pic=('picnicker','Picnicker','Picnicker','Female','Female'),fis=('fisherman','Fisherman','Fisherman','Male','Male'),you=('youngster','Youngster','Youngster','Male','Male'),
 las=('lass','Lass','Lass','Girl','Female'),bug=('bug_catcher','Bug Catcher','Bug Catcher','Male','Male'),psy=('psychic_m','Psychic','Psychic M','Intense','Male'),psf=('hex_maniac','Psychic','Psychic F','Intense','Female'),gen=('gentleman','Gentleman','Gentleman','Rich','Male'),gau=('gaucho','Gaucho','Gaucho','Rich','Male'),
 bea=('beauty','Beauty','Beauty','Female','Female'),sai=('sailor','Sailor','Sailor','Male','Male'),hex=('hex_maniac','Hex Maniac','Hex Maniac','Suspicious','Female'),blb=('black_belt','Black Belt','Black Belt','Intense','Male'),exp=('expert_m','Expert','Expert M','Intense','Male'),
 exf=('expert_f','Expert','Expert F','Intense','Female'),coo=('man_3','Cooltrainer','Cooltrainer M','Cool','Male'),cou=('man_3','Cooltrainer','Cooltrainer M','Cool','Male'),cof=('woman_5','Cooltrainer','Cooltrainer F','Cool','Female'),dra=('man_3','Dragon Tamer','Dragon Tamer','Intense','Male'),
 nin=('ninja_boy','Ninja Boy','Ninja Boy','Suspicious','Male'),rui=('hiker','Ruin Maniac','Ruin Maniac','Hiker','Male'),bir=('camper','Bird Keeper','Bird Keeper','Cool','Male'),pom=('maniac','Pokemaniac','Pokemaniac','Suspicious','Male'),sci=('scientist_1','Scientist','Scientist','Suspicious','Male'),
 kin=('man_4','Kindler','Kindler','Hiker','Male'),par=('woman_1','Parasol Lady','Parasol Lady','Female','Female'))
WAREN={2:'GREAT_BALL SUPER_POTION REVIVE FULL_HEAL REPEL SUPER_REPEL',3:'GREAT_BALL ULTRA_BALL HYPER_POTION REVIVE FULL_HEAL SUPER_REPEL MAX_REPEL',4:'ULTRA_BALL HYPER_POTION MAX_POTION REVIVE FULL_HEAL MAX_REPEL',5:'ULTRA_BALL MAX_POTION FULL_RESTORE REVIVE FULL_HEAL MAX_REPEL'}
