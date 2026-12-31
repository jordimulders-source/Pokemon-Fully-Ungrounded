# Pokémon in de ROM (Fully Ungrounded)


> **Na v0.0.7 teruggezet:** Alomomola (Jordi 23 okt). De lijst hieronder is de stand van v0.0.7; schakelaars in `include/config/species_enabled.h` zijn leidend.

Welke bestaande Pokémon in de ROM zitten en welke eruit zijn (22 okt). Bron: `tools/concept/dex/out.json` (categorie A en B blijven, C gaat eruit) en de Dex-besluiten in `POKEMON.md`. Legendaries/mythicals: alleen Mew, Mewtwo en Zarude.

## Hoe het werkt
- **Families:** `include/config/species_enabled.h`. Een geschrapte familie staat op `FALSE` (`// FU: niet in de dex`). Op `TRUE` (of terug op `P_GEN_x_POKEMON`) zetten haalt alles terug: data, learnsets, dex-tekst, sprites, icoon, overworld, kleurvarianten en kreet. De bronbestanden (png/wav) staan nog in de repo.
- **Legendaries, mythicals, Ultra Beasts en paradoxen** staan samen in één blok onderaan dat bestand (`TRUE` = in de game).
- **Losse vormen binnen een behouden familie** (regionale vormen, totems, Tyrogue/Hitmonlee/Hitmonchan, gewone Meowth/Grimer): de `FU_*`-schakelaars in hetzelfde bestand. Ze bewaken de soortdata (`species_info`), de vormtabellen en de kleurvarianten; de bijbehorende graphics vallen vanzelf weg (`pokemon.c` wordt met `-fdata-sections` gebouwd, de linker gooit ongebruikte sprites weg). Kreten van zulke soorten staan onder dezelfde schakelaar in `sound/cry_tables.inc` en `sound/direct_sound_data.inc`.
- **Mega, Gigantamax, Ultra Burst, Tera en Primal** staan uit (alleen nodig voor de oude Spire).
- Soortconstanten (`SPECIES_X`) blijven bestaan; een uitgezette soort heeft `baseHP` 0 en geldt als niet-bestaand (`IsSpeciesEnabled`).

## ROM-ruimte

| Onderdeel | Voor | Na | Verschil |
|---|---|---|---|
| Kreten en andere samples (`data/sound_data.o`) | 8.39 MB | 3.71 MB | -4.68 MB |
| Pokémon-sprites, iconen, data, learnsets, dex-teksten (`src/pokemon.o`) | 4.58 MB | 2.17 MB | -2.41 MB |
| Overworld-sprites (`src/event_object_movement.o`, vooral NPC's) | 0.69 MB | 0.69 MB | +0.00 MB |
| **Vrij in de ROM** | 11.47 MB | 18.55 MB | +7.09 MB |

## Behouden (213 lijnen uit DEX_NOMINATIES + Hitmontop, Mew, Mewtwo, Zarude)

Per lijn de leden zoals in `out.json`; vormen (Unown-letters, Rotom-vormen, Vivillon-patronen, Castform, Oricorio, Flabébé-kleuren enz.) komen mee.

**Categorie A:** Caterpie → Metapod → Butterfree; Sandshrew → Sandslash; Sandshrew (Alola) → Sandslash (Alola); Vulpix → Ninetales; Vulpix (Alola) → Ninetales (Alola); Paras → Parasect; Venonat → Venomoth; Bellsprout → Weepinbell → Victreebel; Ponyta → Rapidash; Doduo → Dodrio; Seel → Dewgong; Krabby → Kingler; Exeggcute → Exeggutor → Exeggutor (Alola); Tangela → Tangrowth; Tauros; Spinarak → Ariados; Natu → Xatu; Aipom → Ambipom; Heracross; Teddiursa → Ursaring → Ursaluna; Corsola; Mantyke → Mantine; Smeargle; Miltank; Lotad → Lombre → Ludicolo; Wingull → Pelipper; Slakoth → Vigoroth → Slaking; Nosepass → Probopass; Sableye; Volbeat; Illumise; Budew → Roselia → Roserade; Carvanha → Sharpedo; Wailmer → Wailord; Torkoal; Cacnea → Cacturne; Lunatone; Solrock; Barboach → Whiscash; Castform; Tropius; Spheal → Sealeo → Walrein; Bidoof → Bibarel; Combee → Vespiquen; Buizel → Floatzel; Stunky → Skuntank; Chatot; Hippopotas → Hippowdon; Skorupi → Drapion; Croagunk → Toxicroak; Purrloin → Liepard; Tympole → Palpitoad → Seismitoad; Venipede → Whirlipede → Scolipede; Maractus; Sigilyph; Yamask → Cofagrigus; Zorua → Zoroark; Minccino → Cinccino; Ducklett → Swanna; Deerling → Sawsbuck; Foongus → Amoonguss; Tynamo → Eelektrik → Eelektross; Golett → Golurk; Bouffalant; Heatmor; Durant; Larvesta → Volcarona; Inkay → Malamar; Carbink; Scatterbug → Spewpa → Vivillon; Flabébé → Floette → Florges; Pikipek → Trumbeak → Toucannon; Mudbray → Mudsdale; Wooloo → Dubwool; Silicobra → Sandaconda; Cramorant; Nacli → Naclstack → Garganacl; Wattrel → Kilowattrel; Capsakid → Scovillain; Bombirdier; Flamigo; Gimmighoul → Gholdengo; Poltchageist → Sinistcha; Oricorio; Squawkabilly.

**Categorie B:** Pichu → Pikachu → Raichu; Cleffa → Clefairy → Clefable; Oddish → Gloom → Vileplume → Bellossom; Meowth (Galar) → Perrserker; Psyduck → Golduck; Mankey → Primeape → Annihilape; Growlithe → Arcanine; Poliwag → Poliwhirl → Poliwrath → Politoed; Abra → Kadabra → Alakazam; Machop → Machoke → Machamp; Tentacool → Tentacruel; Geodude → Graveler → Golem; Slowpoke → Slowbro → Slowking; Slowpoke (Galar) → Slowbro (Galar) → Slowking (Galar); Magnemite → Magneton → Magnezone; Grimer (Hoenn) → Muk (Hoenn); Shellder → Cloyster; Gastly → Haunter → Gengar; Drowzee → Hypno; Voltorb → Electrode; Cubone → Marowak; Koffing → Weezing; Happiny → Chansey → Blissey; Horsea → Seadra → Kingdra; Staryu → Starmie; Scyther → Scizor → Kleavor; Pinsir; Magikarp → Gyarados; Lapras; Ditto; Eevee → Vaporeon → Jolteon → Flareon → Espeon → Umbreon → Leafeon → Glaceon → Sylveon; Porygon → Porygon2 → Porygon-Z; Munchlax → Snorlax; Dratini → Dragonair → Dragonite; Hoothoot → Noctowl; Chinchou → Lanturn; Yanma → Yanmega; Wooper → Quagsire; Misdreavus → Mismagius; Pineco → Forretress; Dunsparce → Dudunsparce; Gligar → Gliscor; Qwilfish; Sneasel → Weavile; Slugma → Magcargo; Swinub → Piloswine → Mamoswine; Corsola (Galar) → Cursola; Remoraid → Octillery; Skarmory; Houndour → Houndoom; Larvitar → Pupitar → Tyranitar; Taillow → Swellow; Surskit → Masquerain; Shroomish → Breloom; Nincada → Ninjask → Shedinja; Whismur → Loudred → Exploud; Aron → Lairon → Aggron; Spinda; Trapinch → Vibrava → Flygon; Swablu → Altaria; Zangoose; Seviper; Baltoy → Claydol; Feebas → Milotic; Kecleon; Shuppet → Banette; Duskull → Dusclops → Dusknoir; Absol; Bagon → Shelgon → Salamence; Beldum → Metang → Metagross; Kricketot → Kricketune; Bronzor → Bronzong; Spiritomb; Gible → Gabite → Garchomp; Snover → Abomasnow; Rotom; Drilbur → Excadrill; Timburr → Gurdurr → Conkeldurr; Sandile → Krokorok → Krookodile; Scraggy → Scrafty; Trubbish → Garbodor; Frillish → Jellicent; Joltik → Galvantula; Ferroseed → Ferrothorn; Elgyem → Beheeyem; Litwick → Lampent → Chandelure; Cryogonal; Stunfisk; Pawniard → Bisharp → Kingambit; Rufflet → Braviary; Deino → Zweilous → Hydreigon; Skrelp → Dragalge; Clauncher → Clawitzer; Goomy → Sliggoo → Goodra; Phantump → Trevenant; Bergmite → Avalugg; Grubbin → Charjabug → Vikavolt; Mareanie → Toxapex; Dewpider → Araquanid; Morelull → Shiinotic; Salandit → Salazzle; Stufful → Bewear; Wimpod → Golisopod; Sandygast → Palossand; Turtonator; Mimikyu; Dhelmise; Nickit → Thievul; Chewtle → Drednaw; Rolycoly → Carkol → Coalossal; Arrokuda → Barraskewda; Toxel → Toxtricity; Sizzlipede → Centiskorch; Impidimp → Morgrem → Grimmsnarl; Snom → Frosmoth; Eiscue; Dreepy → Drakloak → Dragapult; Quaxly → Quaxwell → Quaquaval; Charcadet → Armarouge → Ceruledge; Bramblin → Brambleghast; Tinkatink → Tinkatuff → Tinkaton; Finizen → Palafin; Orthworm; Glimmet → Glimmora; Frigibax → Arctibax → Baxcalibur; Unown; Tatsugiri; Basculin → Basculegion.

**Terug (Jordi, 25 nov):** Blipbug → Dottler → Orbeetle (Dottler en Orbeetle worden Bug/Cosmic).
**Terug (Jordi, 27 nov: "ledyba lijn moet zeker terug"):** Ledyba → Ledian (Bug/Normal) → Ledian-evolutie (Bug/Cosmic, frontsprite af). `P_FAMILY_LEDYBA` aan (27 nov; ROM nog niet gebouwd).

**Terug (Jordi, 27 nov: "ik heb al 3 keer gezegd dat die in de dex moet"):** Minior (wordt Cosmic/Flying, geen evolutie, wordt gebufft; in de code nog Rock/Flying tot het Cosmic-type erin zit). Niet meer bij Categorie C.

**Terug (Jordi, 31 dec: "Gulpin en Swalot erbij"):** Gulpin → Swalot (Poison), voor de Poison-gym De Veelvraat; Riel Road (Spoorroute) en Tango Coast (Kustpad).

**Extra:** Tyrogue (22 dec) en Hitmontop (zonder de gewone Hitmonlee en Hitmonchan); Mew, Mewtwo, Zarude.

Aantal soortconstanten met data in de ROM: 582 (incl. vormen); verschillende National Dex-nummers: 440.

## Vormen binnen behouden families die eruit zijn (`FU_*`-schakelaars)

- `FU_PARTNER_FORMS`: Partner-Pikachu en Partner-Eevee (Let's Go)
- `FU_TOTEM_FORMS`: Totem-vormen (Alola)
- `FU_PICHU_SPIKY_EARED`: Spiky-eared Pichu (eventvorm)
- `FU_FLOETTE_ETERNAL`: Eternal Floette (eventvorm)
- `FU_RAICHU_ALOLA`: Alolan Raichu
- `FU_MEOWTH_KANTO`: gewone Meowth en Persian (Galar-Meowth en Perrserker blijven; Galar-Meowth wordt de basisvorm)
- `FU_MEOWTH_ALOLA`: Alolan Meowth en Persian
- `FU_GROWLITHE_HISUI`: Hisuian Growlithe en Arcanine
- `FU_GEODUDE_ALOLA`: Alolan Geodude-lijn
- `FU_PONYTA_GALAR`: Galarian Ponyta en Rapidash
- `FU_GRIMER_KANTO`: gewone Grimer en Muk (Hoenn-Grimer blijft en wordt de basisvorm)
- `FU_GRIMER_ALOLA`: Alolan Grimer en Muk
- `FU_VOLTORB_HISUI`: Hisuian Voltorb en Electrode
- `FU_MAROWAK_ALOLA`: Alolan Marowak
- `FU_HITMONLEE_HITMONCHAN`: gewone Hitmonlee en Hitmonchan (Hitmontop en de regionale vormen blijven; Tyrogue is sinds 22 dec terug, `FU_TYROGUE`)
- `FU_WEEZING_GALAR`: Galarian Weezing
- `FU_TAUROS_PALDEA`: Paldean Tauros (3 vormen)
- `FU_WOOPER_PALDEA`: Paldean Wooper en Clodsire
- `FU_QWILFISH_HISUI`: Hisuian Qwilfish en Overqwil
- `FU_SNEASEL_HISUI`: Hisuian Sneasel en Sneasler
- `FU_YAMASK_GALAR`: Galarian Yamask en Runerigus
- `FU_ZORUA_HISUI`: Hisuian Zorua en Zoroark
- `FU_STUNFISK_GALAR`: Galarian Stunfisk
- `FU_BRAVIARY_HISUI`: Hisuian Braviary
- `FU_GOOMY_HISUI`: Hisuian Sliggoo en Goodra
- `FU_AVALUGG_HISUI`: Hisuian Avalugg
- Mega/Gmax/Ultra Burst/Tera/Primal: globale schakelaars (`P_MEGA_EVOLUTIONS` enz.); Cosplay-/cap-Pikachu: `P_PIKACHU_EXTRA_FORMS`.

## Geschrapt

**Categorie C (234 lijnen):** Bulbasaur → Ivysaur → Venusaur; Charmander → Charmeleon → Charizard; Squirtle → Wartortle → Blastoise; Weedle → Kakuna → Beedrill; Pidgey → Pidgeotto → Pidgeot; Rattata → Raticate; Spearow → Fearow; Ekans → Arbok; Nidoran♀ → Nidorina → Nidoqueen; Nidoran♂ → Nidorino → Nidoking; Igglybuff → Jigglypuff → Wigglytuff; Zubat → Golbat → Crobat; Diglett → Dugtrio; Diglett (Alola) → Dugtrio (Alola); Meowth → Persian; Meowth (Alola) → Persian (Alola); Growlithe (Hisui) → Arcanine (Hisui); Geodude (Alola) → Graveler (Alola) → Golem (Alola); Ponyta (Galar) → Rapidash (Galar); Farfetch'd; Farfetch'd (Galar) → Sirfetch'd; Grimer → Muk; Grimer (Alola) → Muk (Alola); Onix → Steelix; Voltorb (Hisui) → Electrode (Hisui); Tyrogue → Hitmonlee → Hitmonchan → Hitmontop; Lickitung → Lickilicky; Rhyhorn → Rhydon → Rhyperior; Kangaskhan; Goldeen → Seaking; Mime Jr. → Mr. Mime → Mr. Rime; Smoochum → Jynx; Elekid → Electabuzz → Electivire; Magby → Magmar → Magmortar; Tauros (Paldea); Omanyte → Omastar; Kabuto → Kabutops; Aerodactyl; Chikorita → Bayleef → Meganium; Cyndaquil → Quilava → Typhlosion; Totodile → Croconaw → Feraligatr; Sentret → Furret; Togepi → Togetic → Togekiss; Mareep → Flaaffy → Ampharos; Azurill → Marill → Azumarill; Bonsly → Sudowoodo; Hoppip → Skiploom → Jumpluff; Sunkern → Sunflora; Wooper (Paldea) → Clodsire; Murkrow → Honchkrow; Wynaut → Wobbuffet; Girafarig → Farigiraf; Snubbull → Granbull; Qwilfish (Hisui) → Overqwil; Shuckle; Sneasel (Hisui) → Sneasler; Delibird; Phanpy → Donphan; Stantler → Wyrdeer; Treecko → Grovyle → Sceptile; Torchic → Combusken → Blaziken; Mudkip → Marshtomp → Swampert; Poochyena → Mightyena; Zigzagoon → Linoone; Zigzagoon (Galar) → Linoone (Galar) → Obstagoon; Wurmple → Silcoon → Beautifly → Cascoon → Dustox; Seedot → Nuzleaf → Shiftry; Ralts → Kirlia → Gardevoir → Gallade; Makuhita → Hariyama; Skitty → Delcatty; Mawile; Meditite → Medicham; Electrike → Manectric; Plusle; Minun; Numel → Camerupt; Spoink → Grumpig; Corphish → Crawdaunt; Lileep → Cradily; Anorith → Armaldo; Chingling → Chimecho; Snorunt → Glalie → Froslass; Clamperl → Huntail → Gorebyss; Relicanth; Luvdisc; Turtwig → Grotle → Torterra; Chimchar → Monferno → Infernape; Piplup → Prinplup → Empoleon; Starly → Staravia → Staraptor; Shinx → Luxio → Luxray; Cranidos → Rampardos; Shieldon → Bastiodon; Burmy → Wormadam → Mothim; Pachirisu; Cherubi → Cherrim; Shellos → Gastrodon; Drifloon → Drifblim; Buneary → Lopunny; Glameow → Purugly; Riolu → Lucario; Carnivine; Finneon → Lumineon; Snivy → Servine → Serperior; Tepig → Pignite → Emboar; Oshawott → Dewott → Samurott; Patrat → Watchog; Lillipup → Herdier → Stoutland; Pansage → Simisage; Pansear → Simisear; Panpour → Simipour; Munna → Musharna; Pidove → Tranquill → Unfezant; Blitzle → Zebstrika; Roggenrola → Boldore → Gigalith; Woobat → Swoobat; Audino; Throh; Sawk; Sewaddle → Swadloon → Leavanny; Cottonee → Whimsicott; Petilil → Lilligant; Darumaka → Darmanitan; Dwebble → Crustle; Yamask (Galar) → Runerigus; Tirtouga → Carracosta; Archen → Archeops; Zorua (Hisui) → Zoroark (Hisui); Gothita → Gothorita → Gothitelle; Solosis → Duosion → Reuniclus; Vanillite → Vanillish → Vanilluxe; Emolga; Karrablast → Escavalier; Alomomola; Klink → Klang → Klinklang; Axew → Fraxure → Haxorus; Cubchoo → Beartic; Shelmet → Accelgor; Stunfisk (Galar); Mienfoo → Mienshao; Druddigon; Vullaby → Mandibuzz; Chespin → Quilladin → Chesnaught; Fennekin → Braixen → Delphox; Froakie → Frogadier → Greninja; Bunnelby → Diggersby; Fletchling → Fletchinder → Talonflame; Litleo → Pyroar; Skiddo → Gogoat; Pancham → Pangoro; Espurr → Meowstic; Honedge → Doublade → Aegislash; Spritzee → Aromatisse; Swirlix → Slurpuff; Binacle → Barbaracle; Helioptile → Heliolisk; Tyrunt → Tyrantrum; Amaura → Aurorus; Hawlucha; Dedenne; Klefki; Pumpkaboo → Gourgeist; Noibat → Noivern; Furfrou; Rowlet → Dartrix → Decidueye; Litten → Torracat → Incineroar; Popplio → Brionne → Primarina; Yungoos → Gumshoos; Crabrawler → Crabominable; Cutiefly → Ribombee; Rockruff → Lycanroc; Fomantis → Lurantis; Bounsweet → Steenee → Tsareena; Comfey; Oranguru; Passimian; Pyukumuku; Type: Null → Silvally; Komala; Togedemaru; Bruxish; Drampa; Jangmo-o → Hakamo-o → Kommo-o; Grookey → Thwackey → Rillaboom; Scorbunny → Raboot → Cinderace; Sobble → Drizzile → Inteleon; Skwovet → Greedent; Rookidee → Corvisquire → Corviknight; Gossifleur → Eldegoss; Yamper → Boltund; Applin → Flapple → Appletun → Dipplin → Hydrapple; Clobbopus → Grapploct; Hatenna → Hattrem → Hatterene; Milcery → Alcremie; Falinks; Pincurchin; Stonjourner; Indeedee; Morpeko; Cufant → Copperajah; Dracozolt; Arctozolt; Dracovish; Arctovish; Duraludon → Archaludon; Sprigatito → Floragato → Meowscarada; Fuecoco → Crocalor → Skeledirge; Lechonk → Oinkologne; Tarountula → Spidops; Nymble → Lokix; Pawmi → Pawmo → Pawmot; Tandemaus → Maushold; Fidough → Dachsbun; Smoliv → Dolliv → Arboliva; Tadbulb → Bellibolt; Maschiff → Mabosstiff; Shroodle → Grafaiai; Toedscool → Toedscruel; Klawf; Rellor → Rabsca; Flittle → Espathra; Wiglett → Wugtrio; Varoom → Revavroom; Cyclizar; Greavard → Houndstone; Cetoddle → Cetitan; Veluza; Dondozo; Sinistea → Polteageist; Wishiwashi; Mienfoo → Mienshao; Burmy → Wormadam → Mothim.

**Legendaries/mythicals uit `leg.txt` die eruit zijn:** Volcanion, Zygarde, Regirock, Regice, Registeel, Regieleki, Regidrago, Regigigas, Heatran, Groudon, Kyogre, Rayquaza, Ho-Oh, Lugia, Cosmog, Tornadus, Uxie, Dialga, Giratina, Articuno, Great Tusk. Daarnaast alle andere legendaries, mythicals, Ultra Beasts en paradoxen (zie het blok in `species_enabled.h`).

**Weer aan (Jordi, 6 dec: "Zet Deoxys en Arceus wel erin"):** Deoxys (Psychic/Cosmic) en Arceus (met Arceus-Cosmic).

## Twijfelgevallen
- **Gewone Meowth/Persian en Grimer/Muk zijn eruit** (categorie C); Galar-Meowth en Hoenn-Grimer zijn nu de basisvorm van hun vormtabel. Dex #52 en #88 tonen die vormen (getest). Terughalen: `FU_MEOWTH_KANTO` / `FU_GRIMER_KANTO` op TRUE.
- **Latere evoluties en regionale evoluties van behouden lijnen blijven** omdat ze in de ledenlijst van `out.json` staan: Kleavor, Ursaluna, Annihilape, Kingambit, Basculegion (en alle Basculin-vormen), Dudunsparce, Palafin, Toxtricity, Cursola, Perrserker, Galar-Slowpoke-lijn, Alola-Sandshrew/-Vulpix, Alolan Exeggutor.
- **Regional-form-kandidaten uit `rf.txt` van C-lijnen** (Ekans/Boitatá, Diglett/tuco-tuco, Cherubi, Glameow, Archen/hoatzin) zijn eruit met hun lijn. Wordt zo'n vorm gemaakt, dan de familie terug aanzetten (één regel).
- **Event- en gimmickvormen eruit:** Spiky-eared Pichu, Eternal Floette, Partner-Pikachu/-Eevee, totems, cosplay-/cap-Pikachu, Mega/Gmax/Tera/Primal/Ultra. Vivillon-patronen (ook Poké Ball/Fancy), Unown-letters, Rotom-, Castform-, Oricorio-, Flabébé-, Deerling-, Squawkabilly-, Tatsugiri-, Gimmighoul-, Poltchageist- en Eiscue-vormen blijven.
- **Starters** (`src/starter_choose.c`) waren Treecko/Torchic/Mudkip: nu plaatshouders Bramblin/Charcadet/Quaxly tot de eigen starters er zijn. Het standaard-debugscript 1 in `data/scripts/debug.inc` geeft nog Treecko/Torchic/Mudkip (soort zonder data); niet aangepast omdat testrom.py dat bestand overschrijft.
- **Keccles en de overgebleven trainers:** Charmander→Charcadet, Charizard→Armarouge, Snivy→Budew, Serperior→Roserade, Helioptile→Tynamo, Heliolisk/Ampharos→Eelektross, Clodsire→Quagsire, Bellibolt→Lanturn, Steelix→Bronzong, Farigiraf→Slowking, Murkrow→Sneasel, Honchkrow→Weavile, Hisui-Zorua/-Zoroark→gewone. Moves bleven staan, `Ability:`-regels van vervangen Pokémon zijn weg. Plaatshouders.
- **TestMap-wild:** Zigzagoon→Bidoof, Poochyena→Purrloin, Wurmple→Caterpie, Seedot→Shroomish, Skwovet→Wooloo, Ralts→Natu, Rellor→Kricketot, Bonsly→Geodude, Marill→Wooper, Togetic→Swablu, Goldeen→Arrokuda, Corphish→Krabby, Crawdaunt→Kingler.
- **Code die nog naar geschrapte soorten verwijst** (Battle Frontier-data, Pyramid/Pike-wild, easy chat, contest, debugmenu, Deoxys-meteorietscript, Groudon/Kyogre/Rayquaza-code, `battle_dynamax.c`) blijft staan: de constanten bestaan nog en die content is niet bereikbaar. Ruimen bij stap 7–9 van PLAN_HOENN_ERUIT.
- **Debugtests:** Arceus is eruit; gebruik **Mewtwo lv 100** (Dark Pulse, Psychic, Thunderbolt, Ice Beam) als testmon.
- **Overworld-sprites van Pokémon** zaten al alleen in de ROM voor soorten die ergens gebruikt worden (`ow_species_keep.py`, alleen nog Bulbasaur, nu ook weg); `event_object_movement.o` (0,7 MB) is NPC-graphics en verandert niet.
- **De National Dex toont nog alle 1025 nummers**; uitgezette soorten blijven `----------`. Een eigen regionale dex is een aparte stap.
- **Kleurvarianten:** `tools/grounded/variants/variants.py` neemt de `FU_*`-schakelaars nu zelf mee bij het genereren van `variant_palettes.h`.

## Typeverdeling hele dex (25 nov, telling Claude)
Regel (Jordi, 25 nov): regionale vormen komen erbij; "als ze al erin zaten, gaan ze niet eruit" · "als ze niet erin zaten, komen de originele niet erin" (dus geen gewone Jynx, Mr. Mime of Pincurchin).
Telling per soort (dubbeltype telt bij beide), 542 soorten: behouden lijnen hierboven (types uit de repo, Dudunsparce eruit) + Cosmic-besluiten (Lunatone/Solrock Rock/Cosmic, Clefairy-lijn Fairy/Cosmic, Elgyem-lijn Cosmic) + alle 92 afgemaakte frontsprites (types van het overzichtsvel) + Smoochum en Mime Jr. Tussen haakjes: met de regionale Lotad-lijn Ground/Fighting erbij (3 soorten, aanname).
Water 96 · Flying 59 · Bug 57 · Grass 57 · Dark 54 · Ground 53 (56) · Poison 52 · Normal 51 · Ghost 50 · Psychic 48 · Electric 46 · Steel 41 · Fire 39 · Dragon 35 · Ice 33 · Rock 33 · Fairy 32 · Fighting 30 (33) · Cosmic 17. Normal/Steel- en Grass/Ghost-lijn nog niet meegeteld (aantal fases open).

## Typeverdeling per lijn (27 nov, telling Claude; zonder legendaries)
Een lijn telt bij een type als één lid dat type heeft. Origineel = 31 eigen lijnen (overzichtsvel, vuurwerk 2 fases); regionaal = 18 regionale/convergente lijnen; evo = 14 evoluties van bestaande soorten; hele dex = 269 lijnen (behouden lijnen met de evo's erbij + regionaal + origineel; Mew/Mewtwo/Zarude en de legendaries eruit). Script: `tools/grounded/typen_per_lijn.py`.

| Type | Origineel | Regionaal | Evo | Nieuw totaal | Hele dex |
|---|---|---|---|---|---|
| Water | 2 | 2 | 3 | 7 | 48 |
| Flying | 3 | 3 | 2 | 8 | 37 |
| Normal | 7 | 0 | 1 | 8 | 35 |
| Ground | 1 | 3 | 1 | 5 | 31 |
| Dark | 3 | 3 | 2 | 8 | 31 |
| Bug | 3 | 0 | 2 | 5 | 30 |
| Ghost | 5 | 0 | 1 | 6 | 30 |
| Grass | 4 | 2 | 1 | 7 | 30 |
| Poison | 2 | 4 | 0 | 6 | 29 |
| Psychic | 3 | 4 | 0 | 7 | 26 |
| Electric | 4 | 3 | 2 | 9 | 26 |
| Fire | 4 | 2 | 0 | 6 | 25 |
| Steel | 3 | 2 | 1 | 6 | 24 |
| Ice | 3 | 2 | 1 | 6 | 21 |
| Rock | 5 | 2 | 2 | 9 | 21 |
| Fighting | 2 | 2 | 3 | 7 | 20 |
| Dragon | 1 | 1 | 1 | 3 | 18 |
| Fairy | 3 | 2 | 1 | 6 | 17 |
| Cosmic | 3 | 1 | 4 | 8 | 10 |
