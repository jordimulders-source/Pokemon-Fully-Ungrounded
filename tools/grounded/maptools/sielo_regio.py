"""Inhoud van de rest van de regio (plekken uit tools/concept/kaarten/wereld.py): verbindingen, mensen, trainers, items, wilde Pokémon.
Eén regel per ding; posities, huizen en borden volgen uit de kaart. Alle namen en teksten zijn van Claude en voorlopig. '|' in een tekst = nieuwe alinea.
Velden: v = verbindingen (uitgang='plek.uitgang'), wilde Pokémon staan in tools/grounded/vindplaatsen/,
t = trainers (soort, naam, team, begin, verloren, daarna), n = mensen (uiterlijk, tekst; 'poke:SOORT' = een Pokémon), h = huizen, i = items, d = dichte deuren."""
R={}
def r(k,scherm,mus,typ,**q): R[k]=dict(scherm=scherm,mus=mus,typ=typ,**q)
S_='WEATHER_SUNNY'
W_='WEATHER_SUNNY_CLOUDS'   # drijvende wolkenschaduw: alleen in open gebieden (goedgekeurd door Jordi, 27 dec)
r('woestijnroute','WOESTIJNROUTE','MUS_DESERT','ROUTE',v=dict(oost='rode_lagune.west',west='woestijndorp.oost',grot='lagunegrot.noord'),
 i='SUPER_POTION GREAT_BALL SOFT_SAND',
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
r('kratervallei','KRATERVALLEI','MUS_ROUTE113','ROUTE',v=dict(zuid='woestijndorp.noord',grot='kratergrot.zuid'),
 i='MOON_STONE HYPER_POTION HARD_STONE',
 t=[('psy','Abel','ELGYEM 24,LUNATONE 25',"I knew you would come! I also said that yesterday, to nobody!","I did not see that one coming.","The stone in the middle hums. If you hear words, go and drink some water.")],
 n=[('scientist_1',"We point the big dish at the sky and listen.|So far we have heard a taxi company."),('hiker',"I threw a stone into the crater. It is all crater, so it was not difficult.")])
r('kratergrot','KRATERGROT','MUS_CAVE_OF_ORIGIN','UNDERGROUND',v=dict(zuid='kratervallei.grot'),i='STAR_PIECE COMET_SHARD STARDUST MOON_STONE',
 n=[('scientist_1',"Stand on a star, look towards another one and press on.|There is light for four lines, all floors together. Draw a fifth, and the oldest one goes out."),('hiker',"There is a picture on the gate up there. I think it wants to see the same picture on the floor.")])
r('hogepas','HOGE PAS','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',v=dict(west='woestijndorp.pas',zuid='startstad.pas',disco='discogrot.zuid',krater='kratergrot.noord'),var='VAR_SIELO_PAS',
 i='RAZOR_CLAW REVIVE ICE_STONE',
 t=[('hik','Severo','MUDBRAY 27,PILOSWINE 28,GRAVELER 27',"This is the highest road in the region! And I am the tallest man on it!","I feel shorter.","From here it is downhill to the city. Your knees will hear about it."),
    ('bir','Renata','RUFFLET_REGIONAL 28,SWABLU_REGIONAL 28',"My birds do not like it up here. I do not like it either. Shall we?","Good. Now we can all go home.","The wind took my hat in spring. I still come and look.")],
 n=[('expert_f',"Do you hear that? A thumping, up there behind the rock. Every night. People need to sleep, you know."),('old_man',"Add a stone to the stack and ask for a safe trip. I asked for a chair once. Nothing yet.")])
r('discogrot','DISCOGROT','MUS_GAME_CORNER','UNDERGROUND',v=dict(zuid='hogepas.disco'),
 )
r('cactuswoestijn','CACTUSWOESTIJN','MUS_DESERT','ROUTE',v=dict(noord='woestijndorp.zuid',zuid='kloven.noord',west='sneeuwtoppen.oost'),
 i='HYPER_POTION MIRACLE_SEED ULTRA_BALL MAX_REPEL',
 t=[('cam','Nestor','CACTURNE 38,KROKOROK 38',"I set up my tent between two cacti! I turn over very carefully!","Ouch. That one was not the cactus.","Nobody steals from a tent like mine."),
    ('rui','Isidro','CLAYDOL_REGIONAL 39,YAMASK 37',"I dig for treasure! I have found sand! Stand still while I look under you!","Nothing under you either.","The old tower over there was somebody's grave. I dug next to it. Politely.")],
 n=[('picnicker',"West of here it gets cold in about ten minutes. I am wearing shorts under my coat, and a coat over my shorts."),('poke:MARACTUS',"MARACTUS: Mara! Tus!")])
r('sneeuwtoppen','SNEEUWTOPPEN','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',v=dict(oost='cactuswoestijn.west',zuid='meren.noord'),
 i='HYPER_POTION ULTRA_BALL NEVER_MELT_ICE FULL_HEAL',
 t=[('blb','Evelio','SNEASEL 41,MACHOKE 41',"I punched a snowman this morning! It deserved better, and so do you!","Now I know how it felt.","I rebuilt him. We are fine now.")],
 n=[('hiker',"On a clear day you can see the lakes to the south. I have been here for nine days."),('poke:GLACEON',"GLACEON: Glaa...")])
r('kloven','KLOVEN','MUS_ROUTE113','ROUTE',v=dict(noord='cactuswoestijn.zuid',west='kloofdorp.oost',oost='schroothoop.west'),
 i='RAZOR_FANG REVIVE HARD_STONE FIRE_STONE',
 t=[('hik','Leandro','GRAVELER 39,NACLSTACK 40,GLIGAR 39',"Every layer in this wall is a million years! I can wait! Can you?","I could not wait after all.","The purple layer is my favourite. A bad million years, but a lovely colour."),
    ('las','Marisol','PECKLITH 40,VIBRAVA 39',"I am drawing the canyon and you are standing in it!","I will just draw you in, then.","I ran out of orange on the second day.")],
 n=[('expert_m',"Shout something. Go on. It comes back in a better voice."),('worker_m',"East of here is where the old trains end up. Watch your trousers.")])
r('wijnvallei','WIJNVALLEI','MUS_OLDALE','TOWN',weer=W_,tier=3,pc=('man_4',"Everybody in here walked through a field to get here. Look at the floor. That is this year's harvest."),mart=('old_man',"They do not sell wine here. They look at you as if you asked for sand in the desert."),v=dict(oost='kloofdorp.west',west='meren.oost'),
 i='UNREMARKABLE_TEACUP LEPPA_BERRY LEAF_STONE',
 t=[('gau','Octavio','MILTANK 41,ARCANINE 42',"I own all of this, as far as you can see! Kindly look a little further!","I own that defeat as well, I suppose.","The left field is mine. The right field is my brother's. We do not discuss the middle.")],
 n=[('woman_4',"We harvest in autumn, we taste in winter, and in spring we remember where we left our shoes."),('girl_2',"I step on grapes for a living. My feet have been purple since March."),('poke:MILTANK',"MILTANK: Miiil.")],
 h=[('old_man',"This bottle is older than you are. Put it down."),('beauty',"I came for a weekend. That was six years ago."),('man_2',"My brother says the middle field is his. Did he say anything about the middle field?"),('expert_f',"A good grape has had a hard life. The same goes for my husband."),('lass',"I guard the high field at night. From what? They have never told me. I shout anyway.")])
r('meren','MEREN','MUS_FORTREE','TOWN',weer=W_,tier=3,pc=('expert_f',"The fire is always on in here. I am not ill. I just know the nurse by now."),mart=('cameraman',"I sold them forty postcards of the lake. I now own one hundred postcards of the lake. I lost track."),v=dict(oost='wijnvallei.west',west='gletsjer.oost',noord='sneeuwtoppen.zuid'),
 i='HYPER_POTION MYSTIC_WATER WATER_STONE MAX_ETHER',
 t=[('fis','Evaristo','FLOATZEL 42,WHISCASH 42,GYARADOS 43',"Shh! You are scaring the fish! ...There are no fish. Fight me instead!","The fish were rooting for you.","I had one this big. I say that about every one."),
    ('cof','Noelia','SAWSBUCK_AUTUMN 43,SWANNA 43',"I run around the big lake every morning. You are standing on the finish line!","A new personal worst.","Seven kilometres. Six if you count the shortcut, and I do.")],
 n=[('gentleman',"I rent out the cabins. The view is included, the roof is extra."),('little_girl',"I threw bread in the lake and something said thank you."),('poke:DUCKLETT',"DUCKLETT: Kwa?")],
 h=[('man_3',"I came here to write a book. I have written the title. It is a good title."),('old_woman',"The leaves have been orange since I moved in. I am starting to think it is not autumn."),('camper',"The oven heats the room and the room heats the oven. I do not touch anything."),('girl_2',"In winter you can walk over the lake to the neighbours. In summer we have an excuse."),('man_1',"I chop wood until I am warm. Then I do not need the wood.")])
r('gletsjer','GLETSJER','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',v=dict(oost='meren.west',grot='gletsjergrot.west'),
 i='ULTRA_BALL ICE_STONE FULL_HEAL',
 t=[('sai','Hilario','SEALEO 44,DEWGONG 44',"My ship is somewhere under here! I am waiting for it to come out!","Sunk again.","It moves a metre a day. By my sums I can sail on in eleven years.")],
 n=[('scientist_1',"The ice moves. I put a flag on it, and now somebody downstream has a flag."),('expert_m',"The road ahead broke off last week. There is a cave through the ice. It creaks, but it does that to everyone.")])
r('gletsjergrot','GLETSJERGROT','MUS_CAVE_OF_ORIGIN','UNDERGROUND',v=dict(west='gletsjer.grot',oost='kustpad.west'),i='HYPER_POTION DUSK_STONE ICE_HEAL NEVER_MELT_ICE MAX_REVIVE ICY_ROCK',
 n=[('scientist_1',"Knock on a loose block and it falls into the stream. Small ones drift until they bump into something.|The big ones do not fit through the narrow bits. They stick.|The stream comes down from the top floor. So does the ice."),('hiker',"If it all jams, pull the lever. That opens the sluice and washes the ice away, all the way down. My sandwich too, last time.")])
r('kustpad','KUSTPAD','MUS_ROUTE110','ROUTE',weer=W_,v=dict(west='gletsjergrot.oost',oost='havenstad.west'),
 i='KINGS_ROCK PEARL REVIVE',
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
r('watervalroute','WATERVALROUTE','MUS_FU_JUNGLE','ROUTE',v=dict(west='havenstad.oost',oost='watervalstad.west'),
 i='HYPER_POTION MAGNET THUNDER_STONE',
 t=[('sci','Damaso','MAGNETON 47,WEEZING 48',"Nobody is allowed near the plant! I am not allowed near it either, these days!","My badge stopped working too.","The chimneys are only steam. That is what it says on the chimneys."),
    ('you','Lisandro','BUZZQUITO 47,SCOLIPEDE 47',"I caught these right behind the fence! They glow a little!","They dimmed.","My mum says I have to wash my hands after every battle.")],
 n=[('worker_m',"I work at the plant. I press the green button. There is also a red button, but I am not on red until March."),('hiker',"You can hear it already, can you not? The falls. Or the plant. No, the falls."),('poke:MAGNEMITE',"MAGNEMITE: ...Bzz.")],
 d=dict(fabriek="The gate is locked. Something inside is making a very regular noise.|A sign says there have been zero days without an incident."))
r('waterval','WATERVAL','MUS_ROUTE119','ROUTE',v=dict(west='watervalstad.oost',zuid='krimpwereld.west',spoor='spooktunnel.oost'),
 i='ULTRA_BALL MYSTIC_WATER FULL_RESTORE RARE_CANDY WATER_STONE MAX_REPEL',
 t=[('cou','Gaspar','MOSAGUAR 49,GOLDUCK 49,PICARAIO 50',"I CANNOT HEAR A THING HERE! ARE WE FIGHTING?","WHAT? OH. WELL DONE.","IT IS QUIETER AT THE TOP. NOT MUCH."),
    ('las','Yolanda','TOUCANNON 49,TROPIUS 49',"My camera got wet, my map got wet, and I am still smiling!","All right. Now I am not.","The best view is from the top. You have to walk past all the other best views.")],
 n=[('old_man',"I was young when I started up the first stairs. I was still young at the second. Then I stopped to look."),('girl_1',"There is a rainbow every day at ten. At eleven the tourists come and it leaves."),('gentleman',"There is an old rail tunnel up on the east side. The last train went in a long time ago. In.")])
r('krimpwereld','KRIMPWERELD','MUS_PETALBURG_WOODS','ROUTE',v=dict(west='waterval.zuid',oost='strandroute.west'),
 i='TINY_MUSHROOM BIG_MUSHROOM SILVER_POWDER MAX_REVIVE',
 t=[('bug','Tadeo','PINSIR 51,ARIADOS 51,MASQUERAIN 51',"Either the bugs are very big here or I am having a bad day!","A bad day, then.","I was taller this morning. I have marks on a mushroom to prove it.")],
 n=[('little_boy',"I climbed a flower and now I live up there. I came down for lunch."),('scientist_1',"The flowers are normal. I measured them. Then I measured the ruler.")])
r('strandroute','STRANDROUTE','MUS_ROUTE110','ROUTE',v=dict(west='krimpwereld.oost',oost='strandstad.west'),
 i='ULTRA_BALL BIG_PEARL MAX_POTION',
 t=[('sai','Anibal','OCTILLERY 52,KINGLER 52',"That little island is mine! I found it! It was in the sea!","Fine, you can have a corner of it.","I also claimed that rock. The PELIPPER disagrees."),
    ('bea','Catalina','STARMIE 53,RAICHU 53',"I am on holiday, so I am only going to try a little!","Imagine if I had tried.","I have three more days. I intend to do nothing with great care.")],
 n=[('tuber_f',"My brother buried me in the sand and then forgot which hill."),('fat_man',"I float very well. It is my one sport."),('poke:PELIPPER',"PELIPPER: Peeeh.")])
r('strandstad','STRANDSTAD','MUS_FU_BOSSA_VILLAGE','TOWN',v=dict(west='strandroute.oost',oost='glitchcity.west',noord='oerwouddorp.zuid',zee='zeeroute.oost'),tier=4,
 n=[('beauty',"In this city you walk slowly, you talk quickly, and you are always late. Welcome."),('youngster',"The CENTER looks like a giant POKé BALL. My uncle tried to catch it. With a crane."),
  ('man_3',"We dance on Friday, Saturday and Sunday. Monday is for finding our shoes."),('tuber_m',"I can swim to the edge of the world and back before dinner. The edge is the red buoy."),
  ('old_woman',"There used to be a town east of here, just over the hill. There still is, I think. It is hard to say."),('girl_2',"The GYM is full of bugs. That is on purpose. The one in my kitchen is not."),('poke:LEDYBA',"LEDYBA: Ledi!")],
 h=[('man_4',"I have the sea on one side and my mother-in-law on the other. I look at the sea."),('lass',"I am practising for the parade. It is in eleven months. I am already behind."),
  ('fat_man',"The best rice in the city is on this street. The second best is in this pan."),('boy_2',"I kicked my ball onto the CENTER. It rolled off on the other side and hit the mayor."),
  ('expert_m',"I have played drums for sixty years. What? You will have to speak up."),('woman_1',"Everyone here has a cousin with a boat. Nobody has seen the boat."),
  ('maniac',"The town in the east: I took a photo of it. This photo. It was a different photo yesterday."),('hiker',"North of town the road climbs through the jungle, all the way up to the snow. You would have to be mad. I did it twice.")],
 i='HEART_SCALE BRIGHT_POWDER',d=dict(g_kever="Something with many legs is moving behind the door. A note says: GYM closed for now. They are fed on Thursdays."),
 pc=('beauty',"I got sunburn, my POKéMON got sunburn, and the nurse has sunburn. A fair city."),mart=('youngster',"They sell sun cream by the litre. That is not a joke. Look at me."))
r('glitchcity','GLITCH CITY','MUS_CAVE_OF_ORIGIN','ROUTE',v=dict(west='strandstad.oost'),
 i='UP_GRADE PP_UP DUBIOUS_DISC',
 t=[('pom','Zero','PORYGON2 56,ELECTRODE 55',"I have been standing here since version one! Finally, somebody moves!","That was not in the script.","I would walk with you, but my legs are only for show.")],
 n=[('little_girl',"This is my house. That is also my house. I live in the other one."),('old_man',"Nice weather. Nice weather. Nice wea"),('old_man',"Do not mind him. He is me from Tuesday.")],
 h=[('mom',"Oh! You are home early. ...You are not mine, are you?"),('woman_4',"There were stairs in this room. We are getting used to it."),('mom',"Oh! You are home early. ...Did I already say that?"),('scientist_1',"I came to find out what is wrong here.|I found it. I put it back.")])
r('spoorroute','SPOORROUTE','MUS_FU_ROUTE','ROUTE',weer=W_,v=dict(noord='zoutvlakte.zuid',zuid='schroothoop.noord'),
 i='GREAT_BALL SUPER_POTION PARALYZE_HEAL',
 t=[('hik','Ezequiel','MAGNEMITE 17,NACLI 18',"I am following the rails to see where they go! You go first!","You go first again.","They go to the scrapyard. Everybody told me that. I wanted to be surprised.")],
 n=[('worker_m',"I check these rails every week. No train in years, but nobody told me to stop."),('poke:GROWLITHE',"GROWLITHE: Raff!")])
r('schroothoop','SCHROOTHOOP','MUS_DESERT','ROUTE',v=dict(noord='spoorroute.zuid',west='kloven.oost',spoor='spooktunnel.west'),
 bordtekst=['Station|The rest of the sign has rusted away.']*3,
 i='METAL_COAT IRON_BALL NUGGET SUPER_POTION',
 t=[('you','Fermin','TRUBBISH 20,ARON 20',"One man's rubbish is my whole collection!","Put me on the pile.","I found three left shoes today. I only need one more left foot."),
    ('kin','Eladio','SCRAPSTACK 21,KOFFING 20',"These engines still burn! So do I!","Out of steam.","The big one in the middle was the fastest engine on the line. Now it is the fastest thing in this yard.")],
 n=[('expert_m',"At night I hear a whistle from the tunnel. There is no line behind that tunnel. I went to look, but not far."),('worker_m',"West of here the canyons begin. The POKéMON are a good deal stronger there. I drove to the fence once. Good fence.")],
 h=[('old_woman',"I live in the driver's cab. The children wanted to know if it still works. It does not. I checked it with them, for safety."),('man_1',"First class! The seats are gone, the windows are gone, but the sign is still up.")])
r('spooktunnel','SPOOKTUNNEL','MUS_MT_PYRE','UNDERGROUND',v=dict(west='schroothoop.spoor',oost='waterval.spoor'),i='SPELL_TAG DUSK_STONE MAX_POTION REAPER_CLOTH FULL_HEAL',
 n=[('worker_m',"This is where the last train went down. When the signal lamps burn, you see our planks.|Turn a lamp to the other light and you see the train. I do not like that it holds my weight."),('expert_f',"One lamp turns all the lamps, on every floor. So whatever you walked in over may not be there when you look back.")])
r('meerroute','MEERROUTE','MUS_FU_ALTIPLANO','ROUTE',weer=W_,v=dict(west='startstad.meer',noord='hoogmeer.zuid'),
 i='SUPER_POTION OVAL_STONE REVIVE',
 t=[('pic','Graciela','DUBWOOL 30,CUYCHU 30',"I knitted this scarf from my own POKéMON! Come closer and feel it! Then fight!","The scarf held up better than I did.","It takes two WOOLOO to make a coat. They are both fine. Only cold."),
    ('cam','Anselm','MUDSDALE 31,HOUNDOUR 30',"The lake is right over there! I have been saying that since yesterday!","Lost in both senses.","Keep the hill on your left. Or was it right? Keep the hill.")],
 n=[('hiker',"The stone towers are very old. People were smaller then, look at the doors. Or they liked crawling."),('poke:WOOLOO',"WOOLOO: Baaa.")])
r('hoogmeer','HOOG MEER','MUS_FU_ALTIPLANO','TOWN',weer=W_,tier=2,pc=('sailor',"I get seasick on the islands, so I sleep here. My wife waves. Everything waves."),mart=('woman_4',"The bread is from town. The fish is from the lake. The string is because of the fish."),v=dict(zuid='meerroute.noord',oost='ruinestad.west'),
 i='HYPER_POTION MYSTIC_WATER PRISM_SCALE PEARL',
 t=[('fis','Teodoro','QUAGSIRE 32,GOLDUCK 33',"My boat is made of reeds! My rod is made of reeds! My POKéMON are not!","Made of reeds after all.","If you sit still on the island you can feel it move. If you stand up, everybody can."),
    ('las','Amparo','XATU 33,SWANNA 32',"I live on an island I built myself! No visitors before noon!","All right, all right. Come in.","Every spring we put new reeds on top. My house is mostly older floors.")],
 n=[('old_woman',"There is a city down there. When the water is very still you can see a roof.|I dropped my glasses in the year I wanted to look."),('fisherman',"The walkways are new. Before that we shouted."),('little_boy',"My room moved three metres last night. Nobody believes me."),('poke:PSYDUCK',"PSYDUCK: ...Psy?")],
 h=[('expert_m',"The walls are reed, the roof is reed, the bed is reed. The soup, happily, is potato."),('woman_2',"We tie the island down in the evening. My sister forgot once. We had breakfast in the harbour."),
  ('man_3',"I would never live on the water. My floor stays where I left it."),('girl_1',"I dive for the sunken city. So far I have a spoon."),('old_man',"I cut the reeds, my wife weaves them, my son lives on them. It is a family house, in that order.")])
r('kleurenberg','KLEURENBERG','MUS_FU_ALTIPLANO','ROUTE',v=dict(west='sneeuwbergen.oost',oost='ruinestad.zuid',noord='wolken.zuid'),
 i='GREAT_BALL HYPER_POTION SHINY_STONE FULL_HEAL',
 t=[('hik','Candido','LAIRON 32,GRAVELER 32',"Pink, orange, blue, purple! I have climbed them all! You are in the orange!","I am going to lie down in the blue.","They ask me if somebody painted it. I say yes. It is easier."),
    ('coo','Joaquin','XATU 33,ABSOL 33',"The path splits, the mountain does not care, and neither do I!","I care a little.","Straight up from here there is nothing but sky. The path goes on, though. Odd.")],
 n=[('girl_3',"I am painting the mountain. It keeps changing colour when the sun moves, so I have forty paintings."),('poke:SMEARGLE',"SMEARGLE: Smea! Smea!")])
r('wolken','WOLKEN','MUS_ROUTE120','ROUTE',v=dict(zuid='kleurenberg.noord',holte='wolkholte.zuid',grot='donderwolken.grot'), i='SKY_PLATE MAX_POTION STAR_PIECE',
 t=[('bir','Celeste','ALTARIA 48,SKARMORY 47',"Do not look down! I looked down in the beginning, and I am still here!","Now I have to look down.","You get used to the floor being soft. You do not get used to the holes.")],
 n=[('scientist_1',"The clouds up there are stacked five high. I asked who stacked them. Nobody. They just got tired."),('old_man',"I walked up here to see where the clouds come from. They come from here.")])
r('ruinestad','RUÏNESTAD','MUS_FORTREE','TOWN',v=dict(west='hoogmeer.oost',oost='inkapad.west',noord='psychictempel.zuid',zuid='kleurenberg.oost'),tier=2,hand=True,
 n=[('old_woman',"Every ring of the field has its own weather. Potatoes above, maize in the middle, frogs at the bottom.",12,24),('hiker',"The walls have no cement. You cannot get a knife between the stones. I bent four knives.",28,42),
  ('expert_m',"The water comes down from the mountain, past the GYM, into the field. Five hundred years without a plumber.",25,11),('little_girl',"I counted the stones in that wall. I got to nine hundred and then a man asked me the way.",34,33),
  ('man_2',"Up those steps in the north-east there is a road to the temple. People come back very calm. It is unsettling.",18,31)],
 h=[('man_1',"My wall is five hundred years old. My roof is from last Tuesday."),('woman_3',"We found a wall under the kitchen. And under that wall, another kitchen."),('expert_f',"A Dragon POKéMON fears three things: ice, other dragons, and my late aunt."),
  ('boy_1',"I want to be a stonemason. I have a stone."),('old_man',"The road east goes to the League. It has been closed, open, and closed again. I stopped asking."),('lass',"We have eighty kinds of potato. Do you want to hear them?"),
  ('gentleman',"I sell genuine antiques. This one was made this morning, genuinely."),('picnicker',"I came to see the ruins, but people keep living in them."),('camper',"North of the League road there are ruins without people. One of the temples there looked at me.")],
 d={(22,9):"The door is one single slab of stone. A note says: GYM closed for now. Lifting is at your own risk."},pcd=(7,40),martd=(37,40),
 pc=('old_man',"I come here for the chairs. In my own house everything is stone."),mart=('girl_2',"I asked for something light. They have a feather. It is very good."))
r('inkapad','INKAPAD','MUS_ROUTE120','ROUTE',weer=W_,v=dict(west='ruinestad.oost'),
 i='ULTRA_BALL HYPER_POTION',
 t=[('rui','Prudencio','GOLETT 36,BRONZOR 36,CLAYDOL 37',"Every stone here has a story! This one is about you losing!","I misread it.","The houses are empty. Somebody still sweeps them.")],
 n=[('old_woman',"Left foot, right foot. That is the whole secret, dear."),('poke:NATU',"NATU: ...")])
r('inkapad2','INKAPAD','MUS_ROUTE120','ROUTE',weer=W_,v=dict(noord='verlaten_ruines.zuid'),
 i='RARE_BONE',
 t=[('dra','Leocadio','PITALING 36,SHELGON 37',"This road was made for messengers! They ran for days! I got tired at the first stairs!","Now I am tired and beaten.","They carried news in knots. I tried it. I sent my mother a very rude rope.")],
 n=[('hiker',"The path to the east goes to the ruins nobody lives in. The big temple there has a very inviting doorway.|I did not go in. It smelled of breath.")])
r('inkapad3','INKAPAD','MUS_ROUTE120','ROUTE',weer='WEATHER_SNOW',v=dict(oost='league.west'),
 i='DRAGON_FANG REVIVE STAR_PIECE',
 t=[('exp','Wenceslao','XATU 37,MACHOKE 37',"The League is at the end of this road. I have been at the end of this road for years. Show me!","You may walk on.","It is not the distance. It is what stands at the door.")],
 n=[('man_3',"The door of the temple is open. I have been getting ready to walk in since this morning."),('poke:ABSOL',"ABSOL: Hrrr.")])
r('verlaten_ruines','VERLATEN RUÏNES','MUS_CAVE_OF_ORIGIN','ROUTE',v=dict(zuid='inkapad2.noord'),hand=True,
 n=[('hiker',"Listen. No wind, no birds. Only that temple, and it is not making a sound either. Very loudly.",22,41)])
r('league','LEAGUE','MUS_EVER_GRANDE','TOWN',v=dict(west='inkapad3.oost'),tier=5,i='RARE_CANDY',
 n=[('expert_m',"All the great TRAINERS have climbed these steps. Most of them have also come down again."),('gentleman',"I came to watch the finals. They have not started. I have been here since the previous finals."),
  ('man_3',"I have everything ready. My POKéMON, my victory speech, my other speech."),('picnicker',"The gold is only on the outside. I checked, very quietly.")],
 d=dict(league="The gates are closed. Eight round holes are cut in the stone, each the size of a BADGE.|Please do not put coins in them."),
 pc=('black_belt',"Last CENTER before the end. I have been resting for a month. I am very rested."),mart=('rich_boy',"I bought ninety-nine of everything. Now I cannot stand up."))
r('psychictempel','PSYCHIC TEMPEL','MUS_MT_PYRE','ROUTE',v=dict(zuid='ruinestad.noord',oost='haven.west'),
 i='TWISTED_SPOON DAWN_STONE MASTERPIECE_TEACUP',
 t=[('psy','Teofilo','HYPNO 56,CLAYDOL 56,BEHEEYEM 57',"You were going to say hello! I answered an hour ago!","I had also seen this. I came anyway.","The temple opens when it feels like it. Do not knock. It takes that badly.")],
 n=[('expert_f',"I sat here for a year without a thought in my head. Then I wondered if I had left the stove on."),('poke:ESPEON',"ESPEON: ...Esp.")],
 d=dict(tempel="The doorway is dark and it does not let you through.|You have the feeling that you were just politely asked to come back later."))
r('haven','HAVEN','MUS_DEWFORD','TOWN',v=dict(west='psychictempel.oost',zuid='nevelwoud.noord',boot='galapagos.boot'),tier=4,
 n=[('sailor',"The boat to the islands leaves when you get on. Good system. Very punctual."),('fisherman',"We used to have fish here. Then the POKéMON told the fish."),('little_girl',"I wave at every boat. One waved back. Now I have a pen friend."),
  ('old_man',"Nothing happens here, and then it is evening. I recommend it."),('woman_2',"The road south goes into the mist. Hold on to somebody. Preferably somebody you know."),('poke:WAILMER',"WAILMER: Waaail.")],
 h=[('man_5',"I am the lighthouse keeper. We do not have a lighthouse. I stand outside with a lamp."),('woman_1',"My husband is out at sea. He is on that boat there. I can see him. He never waves back."),('girl_2',"I collect shells. The living ones object."),
  ('sailor',"I get up at four, sail, and I am home by nine. In the evening I am unbearable."),('expert_m',"Forty years at sea and I never learned to swim. It motivates you to stay on the boat.")],
 i='BIG_PEARL SHELL_BELL',pc=('tuber_f',"I fell off the pier. Twice. The second time was to show the nurse how."),mart=('sailor',"I need rope, lamp oil and a birthday card. Two out of three."))
r('galapagos','GALÁPAGOS','MUS_DEWFORD','TOWN',mart=('sailor',"Everything here came with the boat. Except the turtle. The turtle came with nobody."),v=dict(boot='haven.boot'),
 i='CHARCOAL FIRE_STONE MAX_REVIVE BIG_NUGGET BLACK_AUGURITE',
 t=[('sai','Ambrosio','ALOMOMOLA 58,KINGLER 58',"I was shipwrecked here! There is a boat every hour! I am still shipwrecked!","Rescued, against my will.","I have a hut, a hammock and no letters. Do not tell anyone."),
    ('coo','Valerio','TURTONATOR 59,KILOWATTREL 58',"Everything on this island is one of a kind! Me too!","One of many, then.","I came to study the POKéMON. They came to study my lunch.")],
 n=[('scientist_1',"The same bird has a different beak on every island. I have written it all down. I feel this could be important."),('tuber_m',"The turtle by the rock is two hundred years old! He told me! It took all day."),('expert_f',"The black ground is young. It was liquid when I was a girl. I may be exaggerating."),('poke:TORKOAL',"TORKOAL: ...Tooor.")],
 h=[('man_4',"No clock, no calendar. I know it is Sunday because the boat has a flag."),('scientist_1',"I have been drawing one TORKOAL for six months. He has not moved, but I keep getting better."),('girl_3',"The ground is warm here. We never bought a stove. We did buy very thick shoes.")],tier=4,
 pc=('swimmer_m_land',"I swam here! ...From the boat. But I swam!"))
r('nevelwoud','NEVELWOUD','MUS_PETALBURG_WOODS','ROUTE',weer='WEATHER_FOG_HORIZONTAL',v=dict(noord='haven.zuid',oost='koffiedorp.west',zuid='tafelberg.noord',fee='feewereld.zuid'),
 i='BLACK_GLASSES LEAF_STONE ULTRA_BALL FULL_RESTORE',
 t=[('hex','Eulalia','TREVENANT 58,MISMAGIUS 58',"I have been following you for an hour. Or you have been following me. Let us settle it.","It was you, then.","In the mist everybody is a stranger. Even Pablo, and I am married to Pablo."),
    ('nin','Pablito','LIEPARD 58,ZOROARK 59',"You cannot see me! ...You are looking straight at me.","How did you do that?","I will hide again. Count to a hundred, and do not look near the pond."),
    ('bug','Ramiro','BUTTERFREE 58,FORRETRESS 58,VIVILLON_JUNGLE 58',"There was a rare one right here and you walked through it!","It is gone. So am I.","It was blue, or it was a leaf.")],
 n=[('old_woman',"There is a hole in the rock to the west. I put my hand in once and it smelled of sugar."),('hiker',"South is the table mountain, east is the swamp. Or the other way around. I follow whoever looks sure.")])
r('feewereld','FAIRY WERELD','MUS_ROUTE104','ROUTE',v=dict(zuid='nevelwoud.fee'),
 i='FAIRY_FEATHER MOON_STONE SHINY_STONE PP_UP',
 t=[('psf','Aurora','SYLVEON 60,CLEFABLE 59,FLORGES_RED 60',"Take your shoes off. Think of a colour. Now fight.","You were thinking of green. Nobody ever does.","Do not eat anything here. It is not dangerous. It is somebody's.")],
 n=[('little_girl',"I have been playing here since yesterday! Or since I was small. Is it dinner time?"),('poke:CLEFAIRY',"CLEFAIRY: Pippi!")])
r('onweersmoeras','ONWEERSMOERAS','MUS_ROUTE119','ROUTE',weer='WEATHER_RAIN_THUNDERSTORM',v=dict(west='koffiedorp.oost',oost='smeltkroes.noord'),
 i='DAMP_ROCK THUNDER_STONE MAX_POTION MAX_REPEL',
 t=[('par','Filomena','LUDICOLO 60,SEISMITOAD 60',"I have an umbrella and no regrets!","One regret.","It has rained since I left the house. I left the house in April."),
    ('fis','Crispin','EELEKTRIK 60,STUNFISK 60,WHISCASH 61',"Metal rod, standing in water, thunder overhead! I have never felt more alive!","A bit less alive now.","The hair is new. It just happened.")],
 n=[('hiker',"Do not stand under the big trees. Do not stand in the open either. Keep moving, that is what I do. I have not sat since Friday."),('poke:POLITOED',"POLITOED: Croak!")])
# Switi Moksi City: eigen tekening in twee kaarten (tools/concept/kaarten/switimoksi_rom.py). volk = teksten in de volgorde van de tekening, h = huizen van onder naar boven; teksten van Claude
r('smeltkroes','SMELTKROES','MUS_LILYCOVE','TOWN',v=dict(noord='onweersmoeras.oost',west='tafelberg.oost'),tier=5,
 volk=["Everyone brings something for the pot. I brought a spoon.","My mother is from the coast, my father is from the snow. We keep the window half open.",
  "I have been in this queue since Tuesday. Nobody told me it moves on the other side.","That was my third bowl. I am only tasting.",
  "The road west goes up a mountain with a flat top. My uncle went to look. He sent a postcard. It was blank.","Every street here celebrates something else. That makes forty holidays a year. I could use a day off.",
  "Seven kinds of houses, nine kinds of bread and one bridge. That is where it goes wrong.","We are playing hide and seek. I am very good at it. Nobody has come to look in two hours.",
  "The bus leaves when it is full. I have a good feeling about this week.","I count the boats. Some of them count me back.",
  "I came for one pineapple. Now I have opinions about pineapples.","Back home we grill everything. Here they boil everything. I am trying to keep an open mind.",
  "It is quiet on this side of the dome. I come here to think. Mostly about lunch.","Fruit from the forest, fish from the river. The money comes from me.",
  "Mum said I can play as far as the bridge. She did not say which end.","The market has everything. I went in for salt and I own a drum.",
  "My boat was here this morning. So was my husband. I am not worried about the boat.","Picked this morning! The tree is right behind the house.",
  "Red, yellow, sweet, sour. If nobody knows what it is, it is half price.","You may squeeze the fruit. The fruit will remember.",
  "My grandmother runs this stall. I only carry it.","It all goes in the same pot, and you can still taste every part. That took us a hundred years."],
 bus="The bus is packed to the roof. On the roof, mostly.",
 h=[('man_1',"I built the house my grandfather had. Then it turned out my grandfather never finished it."),('beauty',"I moved in for a year. Then the bread happened."),
  ('expert_f',"Stone keeps the heat out. And the neighbours. Mostly the neighbours."),('old_woman',"We drink tea here at four. At five we drink the other tea."),
  ('boy_2',"I live on the top floor and my best friend on the ground floor. We talk through the washing."),('lass',"I cook with my grandmother's recipe. It says: enough of everything, until done."),
  ('pokefan_m',"The porch is for watching the boats. The house is for when it rains."),
  ('girl_1',"We painted the house pink. The neighbours painted theirs yellow. Nobody has said anything yet."),('gentleman',"The roof curls up at the corners so the rain has time to think."),
  ('woman_2',"The green shutters are older than I am. They also complain more."),('man_3',"My family built houses on posts because of the floods. There has not been a flood since. You are welcome."),
  ('scientist_1',"The flat mountain west of here has POKéMON nobody has ever described. The people who go up come down and start talking about the view."),
  ('old_man',"The bell across the street rings every hour. After forty years I still look up.")],
 i='LEAF_STONE',d=dict(klok="Town hall. Open from nine to five, according to the clock.",zuilen="A note on the door says: back in five minutes. The paper has turned yellow.",koepel="A list of forty holidays hangs on the door. Today is not one of them."),
 pc=('woman_4',"The nurse speaks every language in town. She says the same thing in all of them: sit down."),mart=('man_2',"I came for one BALL. They only count in local units. I now have a sack."))
r('smeltkroes_zuid','SMELTKROES','MUS_LILYCOVE','TOWN',v=dict(zuid='rivierroute.noord'),
 volk=["Three stalls, three prices. The fourth one is my cousin. He is the most expensive.","I always buy the same thing. They always act surprised.",
  "I am not in the queue. I am the queue.","She lets me taste first. I have never bought anything.",
  "Everyone came here from somewhere else. I came from across the road, and I still get asked about it.","Over the bridge they have clocks. Here we have lunch.",
  "The GYM LEADER waters the whole town. If you stand still too long, you get done as well.","The tree was here before the GYM. They built around it. Then it built around them.",
  "I can smell nine kitchens from here! I have been to eight.","The road south follows the river. Bring something for the bugs. Not food.",
  "I planted these when my son was born. The plants visit more often.","Everything I hang out to dry comes back smelling of soup. I have stopped fighting it.",
  "Three chairs, one parasol. The third chair is for people who like the sun.","I am waiting for the boat! Any boat!",
  "The hammock is mine until noon. After that it is also mine.","I can hear the forest at night. It is mostly frogs. I hope it is mostly frogs.",
  "We are twins, but not with each other.","That tree is the biggest thing I have ever not been allowed to climb.",
  "Red sand, green trees, and nobody in a hurry. I came to sell a horse. I forgot the horse.","I tell the children stories under this tree. The tree has heard them all. It is very polite.",
  "I am guarding the vegetables. Nothing has happened. I am very good.","Two for one! The one is a bit more expensive now.",
  "This pineapple came by boat. I came by the same boat. We do not talk about it.","I have sold fruit here for sixty years. The secret is to shout.",
  "I sell what my brother picks. My brother picks what he does not want to eat.","Fish on the left, fruit in the middle, gossip on the right.",
  "The roof is new. Now it only rains next to us.","You look like someone who needs a melon. Everybody does."],
 bus="The driver is at the market. The luggage is in charge.",
 h=[('hiker',"The walls are woven, so the wind can come in. It never knocks."),('boy_1',"My room has no window. My room is a window. That is how it was explained to me."),
  ('old_woman',"A house on posts, in the middle of town. It never floods here. But if it does, I will laugh."),('man_3',"This house was here first. The town came later. They were very polite."),
  ('expert_m',"My father painted the front. He told us what every shape means. We remember most of them."),('woman_5',"The roof is new every five years. The people under it are the same every time.")],
 i='LEFTOVERS',d=dict(g_blad="Roots have grown over the door. A note says: GYM closed for now. The plants made the decision."))
r('tafelberg','TAFELBERG','MUS_ROUTE120','ROUTE',weer=W_,v=dict(noord='nevelwoud.zuid',oost='smeltkroes.west',zuid='kruinwoud.noord'),
 i='EARTH_PLATE RARE_CANDY MAX_REVIVE ULTRA_BALL FULL_RESTORE',
 t=[('cof','Emperatriz','VICTREEBEL 65,GLISCOR 65,LANYMPH 65',"Everything up here has been alone for a very long time. Me since Thursday.","Company at last.","I saw something small and pink above the falls. It looked at me as if I was the rare one.")],
 n=[('old_man',"The top is flat. I climbed for two days to stand on something flat. We have flat at home."),('poke:BELLSPROUT',"BELLSPROUT: Bell, bell.")])
r('rivierroute','RIVIERROUTE','MUS_FU_JUNGLE','ROUTE',v=dict(noord='smeltkroes_zuid.zuid',west='rivierdorp.oost'),
 i='MAX_POTION ULTRA_BALL MYSTIC_WATER REVIVE',
 t=[('fis','Primitivo','GYARADOS 65,DREDNAW 65',"The river took my boat, my hat and my lunch! What do you want?","Take the win. Everything else is gone.","Downstream it is all under water. The trees do not mind."),
    ('cou','Santiago','MOSAGUAR 66,HERACROSS 65,FLOATZEL 65',"I paddled here from the coast against the current! You are not the hardest thing today!","Second hardest.","Rest in the village downstream. The nurse there does not ask questions. She does sigh.")],
 n=[('woman_2',"It is not far to the village on the poles. Follow the smell of soup."),('poke:CHEWTLE',"CHEWTLE: Grr. Grr!")],
 h=[('hiker',"I am only here until my boots are dry. That was in February."),('expert_m',"The river goes up in spring and down in autumn. So does my ladder.")])
r('verdronkenwoud','VERDRONKEN WOUD','MUS_ROUTE119','ROUTE',v=dict(oost='rivierdorp.west',west='diepejungle.oost',noord='kruinwoud.zuid',zwam='zwammenrijk.noord'),
 i='FULL_RESTORE POISON_BARB MAX_REVIVE BIG_MUSHROOM',
 t=[('bug','Aurelio','YANMEGA 67,ARAQUANID 67,VIKAVOLT 68',"The bugs here can swim! I cannot! Let us stay on the planks!","Overboard, in a manner of speaking.","The planks are new. The old ones are down there. So are the older ones."),
    ('exf','Perpetua','TANGROWTH 68,POLITOED 67',"Half the year this is a forest. Half the year it is a lake. All year it is mine.","Half of it is yours.","When the water drops you can walk where the fish are now. The fish hate it.")],
 n=[('sailor',"I tied my boat to a treetop. In summer I will need a very long ladder."),('poke:MASQUERAIN',"MASQUERAIN: Rrrain...")])
# ---- dorpen (27 dec); namen zijn werktitels, teksten en cadeaus zijn van Claude
r('kloofdorp','KLOOFDORP','MUS_FALLARBOR','TOWN',weer=W_,v=dict(oost='kloven.west',west='wijnvallei.oost'),tier=3,
 i='REVIVE HARD_STONE HYPER_POTION',
 n=[('expert_m',"We built the first houses at the bottom. Then the river came. Now we build upwards and the river can knock."),('woman_2',"I live on the top shelf. My sister lives on the bottom shelf. We talk with a bucket and a rope."),
  ('little_boy',"I rolled a potato down from the top field. It made it all the way to the canyon. I followed it home."),('man_1',"Every family has one terrace. Ours is the narrow one. We grow carrots. Standing up."),('girl_1',"Nobody here uses a ladder. You take the stairs, like a normal cliff.")],
 geef=('hiker',40,38,'KLOOFDORP',"You came up all those stairs? With those shoes? You have earned something.|I found this at the bottom of the canyon. It fell on my foot.",'TM_STEALTH_ROCK',"Leave a few sharp stones on the floor and let them come to you. My wife does it with the laundry."),
 h=[('man_4',"Front door in the wall, back door in the rock. The back door does not open. It is a very honest back door."),('old_woman',"My ceiling is somebody's garden. In a wet year I get carrots."),('worker_m',"I cut stone all week. On Sunday I sit on it."),
  ('woman_4',"The view is lovely. I turned the bed around. It kept me awake."),('boy_1',"We measured the cliff with string. We ran out of string."),('expert_f',"I know everyone in the village by their footsteps on my roof.")],
 pc=('camper',"I counted the steps. Then a nurse asked me something and I had to start again."),mart=('hiker',"They sell rope here. By the metre. I bought one metre. I regret that."))
r('watervalstad','WATERVALSTAD','MUS_VERDANTURF','TOWN',v=dict(west='watervalroute.oost',oost='waterval.west'),tier=4,hand=True,
 pcd=(3,36),martd=(40,35),
 n=[('woman_4',"Three little falls in town, and the big one just up the road. We stopped washing the windows years ago.",13,27),('old_man',"I have shouted over this water for sixty years. People tell me I am quite loud in the library.",12,38),
  ('girl_3',"You get used to the noise. It is when I visit my aunt that I cannot sleep.",34,22),('fisherman',"The fish fall down three times to get here. They look a bit annoyed, and I understand that.",36,44),('boy_1',"I put a letter in a bottle upstairs and ran down to catch it. I won. It was addressed to me.",10,20),('poke:DUCKLETT',"DUCKLETT: Kwa!",8,49)],
 geef=('scientist_1',34,37,'WATERVALSTAD',"I study rain. In this town that is difficult, because you never know if it is raining.|Take this. It rains when you say so. Then at least somebody knows.",'TM_RAIN_DANCE WATER_STONE',"Is it raining now? No? Then it is the waterfall. I will write that down."),
 h=[('gentleman',"I have the highest house in town. The post comes last and the water comes first."),('man_2',"My bathroom has a leak. We call it a feature."),('lass',"I hang the washing out in the morning. It is wetter in the evening."),('expert_f',"My husband went to look at the waterfall. That was before lunch. Yesterday's."),
  ('pokefan_m',"My DUCKLETT goes over the falls every day. On purpose. He walks back up."),('woman_1',"I rent rooms to people who come for the big waterfall. They leave for the silence."),('man_3',"I built both bridges. If one ever breaks, I built the other one."),('beauty',"The mist is wonderful for the skin and terrible for the bread."),
  ('old_woman',"There is a rainbow in my kitchen until eleven. After that I need the lamp."),('youngster',"I can hold my breath for as long as it takes to say it."),('sailor',"I have a boat on the lake. The lake is small. We both know every wave."),('maniac',"I collect drips. This is a good one.")],
 pc=('picnicker',"The nurse and I have a whole conversation without hearing a word. It goes very well."),mart=('expert_m',"Umbrellas are sold out. They were sold out when I was a boy."))
r('oerwouddorp','OERWOUDDORP','MUS_FU_RAINFOREST','TOWN',v=dict(noord='jungleafdaling4.zuid',zuid='strandstad.noord'),tier=4,
 i='LEAF_STONE BIG_MUSHROOM MAX_ELIXIR',
 n=[('old_man',"The village grows about a hand higher every year. My knees have noticed.",26,29),('little_girl',"You are not allowed to run on the bridges. You are allowed to walk very fast.",33,30),('woman_3',"If you drop something here you have to wait until somebody downstairs brings it back. Usually they do. Usually with a bite out of it.",12,24),
  ('man_4',"Every tree has its own colour. We were pink. The neighbours are gold and will not stop talking about it.",49,24),('girl_2',"In the evening the whole jungle sounds like it is applauding. We bow, sometimes.",30,46),('poke:AIPOM',"AIPOM: Kikiki!",13,44)],
 geef=('expert_f',52,44,'OERWOUDDORP',"Sit down a moment. Go on, sit. The jungle will still be there.|You do not know how to rest, I can see that. The birds do. I wrote down how they do it.",'TM_ROOST',"First you land. Then you do nothing. The second part takes practice."),
 h=[('man_1',"The floor moves when the wind blows. Guests hold on to the table. We hold on to the soup."),('woman_2',"My tree is in bloom all year. So is my nose."),('hiker',"I have a fear of heights. I also have a very good price on this house."),('old_woman',"My grandson lives four bridges away. He says it is too far. It was five when I was young."),
  ('boy_2',"A SLAKOTH hangs under our house. He was here first. We pay him in bananas."),('girl_1',"I can see the sea from my window, if a leaf falls."),('expert_m',"I tie the bridges. One knot, my father's. I have never asked him what it is called."),('camper',"I came down once, to see the ground. It was dark and somebody had left it wet.")],
 pc=('bug_catcher',"I climbed up here with six Pokémon and a net. The nurse asked if I had tried the stairs. There are stairs?"),mart=('man_3',"Everything comes up in a basket. If the basket is late, dinner is late."))
r('koffiedorp','KOFFIEDORP','MUS_VERDANTURF','TOWN',weer='WEATHER_FOG_HORIZONTAL',v=dict(west='nevelwoud.oost',oost='onweersmoeras.west'),tier=5,
 i='MIRACLE_SEED LEPPA_BERRY FULL_HEAL',
 n=[('woman_4',"We painted the houses bright, so we could find them again. Mine is the yellow one. I think. It was this morning."),('old_man',"Good coffee needs three things. Height, mist and patience. I bring the patience."),('girl_1',"I pick beans on the top field. You cannot see the bottom field from there. We send each other whistles."),
  ('man_3',"One cup keeps you awake for a day. I had four on Monday. What is it now?"),('youngster',"I am not allowed coffee until I am sixteen. I am allowed to smell it. I am standing here smelling it.")],
 geef=('expert_m',31,38,'KOFFIEDORP',"You look tired. Here, a cup. ...Better?|The dregs at the bottom are the strong part. I put those in this. Do not drink it. I had to write that on the box.",'TM_VOLT_SWITCH MIRACLE_SEED',"My grandfather drank six cups a day. He lived to ninety-four and did not sleep for most of it."),
 h=[('expert_f',"I roast at night. The whole village sleeps badly and thanks me in the morning."),('man_2',"My house is blue. My brother says it is green. We only see it properly twice a year."),('beauty',"I taste coffee for a living. I spit it out. It is a sad job with a nice smell."),
  ('worker_m',"I carry sacks up the stairs. Someone else carries them down. We have never discussed it."),('old_woman',"I read the future in the bottom of a cup. Yours says you should wash it."),('pokefan_m',"My HOPPIP got into the beans once. We got him down on Thursday.")],
 pc=('gentleman',"The nurse makes the second best coffee in the village. Do not tell her about the word second."),mart=('fat_man',"They sell tea here. Under the counter. You have to ask quietly."))
r('rivierdorp','RIVIERDORP','MUS_FORTREE','TOWN',v=dict(oost='rivierroute.west',west='verdronkenwoud.oost',zuid='vissersdorp.noord'),tier=5,hand=True,
 pcd=(27,12),martd=(29,35),
 n=[('woman_2',"The market comes to us by boat. If you want fish, wait. If you want bread, shout.",28,17),('sailor',"I row vegetables. You would be surprised how heavy a pumpkin gets around the third bend.",31,39),('little_boy',"I fell in twice today. It is not even lunch.",17,22),
  ('expert_m',"West of here the forest stands under water. Past that it only gets deeper and greener. Buy something first.",6,19),('fisherman',"South is the coast. A fishing village, a lot of sand, and nobody in a hurry. I left because I was bored. I go back every weekend.",14,42),('poke:CHEWTLE',"CHEWTLE: Grr!",24,31)],
 geef=('old_woman',22,28,'RIVIERDORP',"Sit, sit. Every traveller gets something from this house. It is an old rule, and I am the one who made it.",'TM_SCALD MAX_REVIVE',"The water comes out hot. Do not ask me how. My tea is never cold, that is all I know."),
 h=[('expert_f',"This is the big house. We eat here together, all of us. It is loud, and then somebody falls asleep, and then it is louder."),('man_1',"In spring the river comes up to the third step. We do not count the first two as ours."),('girl_3',"I sell flowers from a boat. In the evening I float home between the ones nobody wanted."),
  ('woman_1',"We have no doorbell. We have a FROAKIE."),('worker_m',"I put the poles in. Straight, more or less. The river decides about the rest.")],
 pc=('hiker',"This is the last Center before the drowned forest. I would not skip it. I skipped it."),mart=('camper',"I bought a paddle. I do not have a boat. One thing at a time."))
r('vissersdorp','VISSERSDORP','MUS_DEWFORD','TOWN',v=dict(noord='rivierdorp.zuid'),tier=5,
 i='BIG_PEARL PEARL_STRING RARE_CANDY SHELL_BELL',
 n=[('fisherman',"You walked here? Nobody walks here. We only have a road because somebody once wanted to leave."),('old_man',"Two boats go out in the morning. Two come back. That is all the news we need."),('tuber_f',"I found a shell with somebody in it. We both said sorry."),
  ('woman_3',"The houses are round so the wind has nothing to hold on to. My hat was not round."),('poke:PELIPPER',"PELIPPER: Peeeh.")],
 geef=('sailor',27,87,'VISSERSDORP',"So you walked all the way to the end of the road, and then along the pier as well. I like that.|I pulled this out of the sea last winter. I never dared to open it.",'TM_BLIZZARD NEVER_MELT_ICE',"That explains why the fish next to it were already frozen."),
 h=[('expert_m',"I have mended this net for thirty years. There is nothing left of the old net. It is still the old net."),('woman_4',"My husband is at sea. He is the one in the boat, waving. He has been waving since ten."),('little_girl',"I know the name of every KRABBY on the beach. It is Klaas."),
  ('man_2',"I moved here for the quiet. Then I found out about the PELIPPER."),('old_woman',"Fish on Monday, fish on Tuesday. On Wednesday we have what is left."),('beauty',"I came for the sunset. There is one every day, so I stayed.")],
 pc=('swimmer_m_land',"I swam past the buoy, and past the next one, and then there was no next one. The nurse was very kind about it."),mart=('youngster',"We get new things in the shop when the boat comes. The boat came in March."))
r('kruinwoud','KRUINWOUD','MUS_FU_RAINFOREST','ROUTE',v=dict(liaan1='kruinen.stam1',liaan2='kruinen.stam2',**{f'neer_{n}':f'kruinen.gat_{n}' for n in ('roze','oost','west','fout1','fout2')}),
 i='TM_ENERGY_BALL MAX_REVIVE RARE_CANDY FULL_RESTORE BIG_MUSHROOM LEAF_STONE',
 n=[("bug_catcher","Stand still! Something rare just landed on you!|No. Leaf.|The rare ones live upstairs. I am not good with stairs. Or lianas.",70,60),
  ('expert_f',"Each big tree has its own colour, and it looks the same from above.|People climb up, walk about and jump down a hole. I look at the crown first. I am too old to land just anywhere.",47,49),
  ('hiker',"Pink leaves come down the stream after rain. There is no pink tree anywhere on this path. I have walked it eleven times.",31,62),('poke:SLAKOTH',"SLAKOTH: ...Slaaa.",56,46)],
 wild=('DRAGONAIR',60,14,23,'KRUINWOUD_DAL'))
r('kruinen','KRUINWOUD','MUS_FU_RAINFOREST','ROUTE',v={},
 i='ULTRA_BALL BIG_MUSHROOM MAX_ELIXIR MIRACLE_SEED',
 n=[("lass","I dropped my sandwich down the hole by the gold tree. It landed exactly below. I checked.",77,43),
  ('boy_2',"I fell through the one near the ladder twice. It just puts you back on the path. Very educational.",47,47),('poke:AIPOM',"AIPOM: Kikiki!",62,47)])
r('diepejungle','DIEPE JUNGLE','MUS_FU_RAINFOREST','TOWN',v=dict(oost='verdronkenwoud.west',west='jungleafdaling4.oost'),tier=5,  n=[('expert_m',"There is no light here at night but the sky. That is why the GYM is here. That, and the rent."),('little_boy',"Something fell behind our house and it is still warm."),('woman_4',"The trees were here first. We ask before we build. They have not said no."),
  ('scientist_1',"No signal, no road, no post. My best work so far."),('hiker',"West of here a path climbs all the way back to the high city. It took me a week. Mosquitoes included."),('poke:AIPOM',"AIPOM: Kiki!")],
 h=[('old_woman',"We count the stars and then we count the children. In that order. The stars are easier."),('man_5',"I heard you coming an hour ago. You walk like a tourist."),('girl_3',"My bed is so high that I can touch the monkeys. They touched me first."),
  ('expert_f',"This is the meeting house. We meet every evening. Tonight we discuss who keeps bringing up the roof."),('boy_3',"The big tree is hollow. I am not allowed to say what is in it. Leaves. It is leaves."),('lass',"The LEADER came for one night to look at a comet. That was in my mother's time.")],
 i='COMET_SHARD BIG_NUGGET',d=dict(g_ster="The door is as cold as a clear night. A note says: GYM closed for now. Look up in the meantime."),
 pc=('scientist_1',"The nurse here heals anything. I came in with a broken telescope."),mart=('little_girl',"They have one ice cream. It is not for sale. I look at it every day."))
r('jungleafdaling','JUNGLE-AFDALING','MUS_FU_JUNGLE','ROUTE',v=dict(noord='startstad.jungle',sneeuw='sneeuwbergen.zuid'),var='VAR_SIELO_JUNGLE',
 i='MAX_ELIXIR',
 t=[('hik','Hipolito','GOLEM 68,TOUCANNON 68',"Snow at the top, jungle at the bottom! I packed for both and I am carrying all of it!","At least my bag is lighter. Emotionally.","Take a layer off at every staircase. By the bottom you will be ready for the beach.")],
 n=[('picnicker',"Four roads meet on this mountain. I have been to all of them, looking for the fifth.")])
r('jungleafdaling2','JUNGLE-AFDALING','MUS_FU_JUNGLE','ROUTE',v={},
 i='FULL_RESTORE',
 n=[('old_man',"I walk up on Monday and down on Thursday. My doctor said to take the stairs."),('poke:TOUCANNON',"TOUCANNON: Kra-kow!")])
r('jungleafdaling3','JUNGLE-AFDALING','MUS_FU_JUNGLE','ROUTE',v={},
 i='ULTRA_BALL MIRACLE_SEED',
 t=[('coo','Maximo','SCOLIPEDE 69,HERACROSS 68,VIGOROTH 68',"I came down the fast way! I fell!","Down again.","The long way is behind you, the short way is under you.")],
 n=[('poke:PINSIR',"PINSIR: Tsssk!")])
r('jungleafdaling4','JUNGLE-AFDALING','MUS_FU_JUNGLE','ROUTE',v=dict(oost='diepejungle.west',zuid='oerwouddorp.noord',zwam='zwammenrijk.zuid'),
 i='BIG_MUSHROOM MAX_REVIVE',
 n=[('girl_3',"The big tree is hollow. I shouted into it and somebody shouted back. It was not my voice."),('expert_f',"The jungle grows over the path every night. Every morning it is there again. Nobody knows who does that.")])
r('zwammenrijk','ZWAMMENRIJK','MUS_FU_RAINFOREST','UNDERGROUND',v={},
 i='BALM_MUSHROOM BIG_MUSHROOM MAX_REVIVE RARE_CANDY MOON_STONE FULL_RESTORE',
 n=[('old_woman',"Two spores in your pocket, dear. Put one in the soft soil and it grows you a bridge.|Want it back? Pick the mushroom, but only from the side where you planted it."),('scientist_1',"They light up when something walks past. I have been standing still for an hour. They are lighting up."),('poke:MORELULL',"MORELULL: Mooo-re.")])
r('zeeroute','ZEEROUTE','MUS_ROUTE119','ROUTE',v={},
 i='BIG_PEARL DRAGON_SCALE MAX_POTION SPLASH_PLATE PEARL_STRING RARE_CANDY',
 n=[('sailor',"The dark patches are deep. There is light down there. I do not ask from what.",13,31),('fisherman',"I rowed here to be alone. Then a WINGULL sat down.",116,32),('poke:WINGULL',"WINGULL: Pyuuu!",60,43)],
 dive=[(37,'onderwater',18,52),(57,'onderwater',37,54),(79,'onderwater',50,60),(999,'onderwater',74,50)])
r('onderwater','ZEEROUTE','MUS_UNDERWATER','UNDERWATER',weer='WEATHER_UNDERWATER_BUBBLES',v={},
 i='DEEP_SEA_TOOTH DEEP_SEA_SCALE SHELL_BELL BIG_PEARL COMET_SHARD',
 n=[('poke:CORSOLA',"CORSOLA: Sola!",30,55),('poke:LANTURN',"LANTURN: Laaan...",62,30)],
 dive=[(27,'zeeroute',26,26),(44,'zeeroute',48,28),(62,'zeeroute',66,24),(999,'zeeroute',92,30)])
r('ruimte','RUIMTE','MUS_RAYQUAZA_APPEARS','UNDERGROUND',v={},
 i='COMET_SHARD METEORITE STAR_PIECE',
 n=[('scientist_1',"We are not lost. We know exactly where we are. We do not know where everything else went."),('man_5',"I am looking for my hat. It is out there somewhere. It is still moving."),('poke:CLEFAIRY',"CLEFAIRY: Pippi!")])
# achter de wolkgrot van Cloud Concourse (Jordi, 31 dec); tekening: tools/concept/kaarten/wolkenzones.py
r('donderwolken','WOLKEN','MUS_ROUTE119','ROUTE',weer='WEATHER_RAIN_THUNDERSTORM',v={}, i='ZAP_PLATE THUNDER_STONE MAGNET MAX_REVIVE',
 t=[('bir','Tormenta','ALTARIA_REGIONAL 49,EMOLGA 48',"You felt that tingle? That was not me! That was the floor!","Now I am grounded.","Rubber shoes. I say it to everyone, and everyone says it afterwards.")],
 n=[('old_man',"I put out a bucket to catch the rain. Up here it falls out of the bottom of the bucket and becomes rain again.")])
# het kleine grotje boven op de hoogste stapel (Jordi, 31 dec: "een kleine wolk grot voor een encounter of item")
r('wolkholte','WOLKEN','MUS_ROUTE120','UNDERGROUND',v={}, i='FLOAT_STONE')
# niet-bestaande of uitgezette soorten worden door sielo_wereld.py gemeld
SCHERMNAAM={k:v['scherm'] for k,v in R.items()}
KL=dict(hik=('hiker','Hiker','Hiker','Hiker','Male'),cam=('camper','Camper','Camper','Male','Male'),pic=('picnicker','Picnicker','Picnicker','Female','Female'),fis=('fisherman','Fisherman','Fisherman','Male','Male'),you=('youngster','Youngster','Youngster','Male','Male'),
 las=('lass','Lass','Lass','Girl','Female'),bug=('bug_catcher','Bug Catcher','Bug Catcher','Male','Male'),psy=('psychic_m','Psychic','Psychic M','Intense','Male'),psf=('hex_maniac','Psychic','Psychic F','Intense','Female'),gen=('gentleman','Gentleman','Gentleman','Rich','Male'),gau=('gaucho','Gaucho','Gaucho','Rich','Male'),
 bea=('beauty','Beauty','Beauty','Female','Female'),sai=('sailor','Sailor','Sailor','Male','Male'),hex=('hex_maniac','Hex Maniac','Hex Maniac','Suspicious','Female'),blb=('black_belt','Black Belt','Black Belt','Intense','Male'),exp=('expert_m','Expert','Expert M','Intense','Male'),
 exf=('expert_f','Expert','Expert F','Intense','Female'),coo=('man_3','Cooltrainer','Cooltrainer M','Cool','Male'),cou=('man_3','Cooltrainer','Cooltrainer M','Cool','Male'),cof=('woman_5','Cooltrainer','Cooltrainer F','Cool','Female'),dra=('man_3','Dragon Tamer','Dragon Tamer','Intense','Male'),
 nin=('ninja_boy','Ninja Boy','Ninja Boy','Suspicious','Male'),rui=('hiker','Ruin Maniac','Ruin Maniac','Hiker','Male'),bir=('camper','Bird Keeper','Bird Keeper','Cool','Male'),pom=('maniac','Pokemaniac','Pokemaniac','Suspicious','Male'),sci=('scientist_1','Scientist','Scientist','Suspicious','Male'),
 kin=('man_4','Kindler','Kindler','Hiker','Male'),par=('woman_1','Parasol Lady','Parasol Lady','Female','Female'))
WAREN={2:'GREAT_BALL SUPER_POTION REVIVE FULL_HEAL REPEL SUPER_REPEL',3:'GREAT_BALL ULTRA_BALL HYPER_POTION REVIVE FULL_HEAL SUPER_REPEL MAX_REPEL',4:'ULTRA_BALL HYPER_POTION MAX_POTION REVIVE FULL_HEAL MAX_REPEL',5:'ULTRA_BALL MAX_POTION FULL_RESTORE REVIVE FULL_HEAL MAX_REPEL'}
