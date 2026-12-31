# Vindplaatsen: elke Pokémon in Sielo

> **Gemaakt door `tools/grounded/vindplaatsen/vindplaatsen.py`; niet met de hand wijzigen.** Invoer: `soorten.txt` (leefgebied, fase en kans per soort) en `plekken.txt` (één regel per plek) in die map.

**Status (26 dec):** voorstel van Claude. Jordi vond de opzet "prima en uitstekend idee"; de invulling moet hij nog bekijken. Wat van Jordi zelf komt, staat in `soorten.txt` met "J:".

## In cijfers

- **603 soorten**, regional forms meegeteld (569 dexnummers).
- **452** in het wild, **130** alleen via evolutie, **21** apart (zie onderaan). Losse vormen (dansen, seizoenen, bloemkleuren) staan in de tabellen maar tellen niet mee.
- 61 plekken, 59 gras- en grottabellen, 20 surftabellen, 31 vistabellen.

## Zo werkt het

- **De kaart verandert:** pas de regel van die plek aan in `plekken.txt` (of voeg er een toe) en draai `python3 tools/grounded/vindplaatsen/vindplaatsen.py`. De tabellen in de ROM en dit document worden opnieuw gemaakt; daarna `make -j4`. Met `--proef` wordt er niets geschreven.
- **Een soort hoort ergens anders:** pas zijn regel aan in `soorten.txt`.
- **Hengels:** Old Rod op Altiplano Trail (Hoogvlakte), Good Rod bij Locro Lagoon (Rode lagune), Super Rod bij Alto Bay (Hoog meer); steeds van de visser.
- **Regels:** elke eerste fase krijgt een plek, zo vroeg en passend mogelijk. Een evolutie komt pas in het wild voor als het level van die plek het toelaat. Een grastabel heeft twaalf verschillende soorten. Wie door een steen, een move of iets bijzonders evolueert, komt niet in het wild voor, net als eindfases vanaf lv 45 en de veertien nieuwe evoluties van bestaande Pokémon.
- **Fase** = vóór welke gym je een plek hoort te bereiken, volgens het hoofdpad van regiokaart v5; 9 = League.
- **Levels** komen uit de beta-wereld en zijn nog niet doorgerekend. De levelcurve komt pas als de kaart vaststaat. Nu al zichtbaar: het Inti Trail (Inkapad) en de Verlaten ruïnes (lv 34–38) horen bij de League maar zijn veel te laag.

## Welke types heb je wanneer?

Aantal lijnen dat je vóór die gym in het wild kunt vangen (opgeteld, op type van de eerste fase).

| Vóór | Bug | Cosmic | Dark | Dragon | Electric | Fairy | Fighting | Fire | Flying | Ghost | Grass | Ground | Ice | Normal | Poison | Psychic | Rock | Steel | Water |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gym 1 | 1 | 0 | 2 | 0 | 3 | 0 | 2 | 0 | 2 | 2 | 0 | 5 | 0 | 5 | 1 | 1 | 3 | 3 | 3 |
| gym 2 | 7 | 0 | 10 | 1 | 7 | 2 | 3 | 2 | 6 | 3 | 1 | 8 | 15 | 7 | 8 | 2 | 3 | 7 | 5 |
| gym 3 | 10 | 10 | 12 | 3 | 8 | 5 | 5 | 9 | 10 | 5 | 5 | 18 | 15 | 8 | 11 | 5 | 8 | 10 | 6 |
| gym 4 | 13 | 11 | 14 | 7 | 11 | 7 | 7 | 12 | 22 | 13 | 12 | 23 | 15 | 18 | 13 | 12 | 11 | 12 | 17 |
| gym 5 | 22 | 12 | 16 | 8 | 15 | 10 | 9 | 15 | 30 | 16 | 18 | 26 | 17 | 27 | 19 | 13 | 14 | 14 | 39 |
| gym 6 | 31 | 12 | 20 | 12 | 21 | 12 | 10 | 16 | 38 | 24 | 28 | 27 | 17 | 35 | 27 | 15 | 14 | 15 | 50 |
| gym 7 | 31 | 12 | 21 | 14 | 23 | 15 | 10 | 17 | 40 | 25 | 29 | 27 | 17 | 36 | 27 | 16 | 14 | 15 | 50 |
| gym 8 | 31 | 12 | 21 | 14 | 23 | 15 | 10 | 17 | 40 | 25 | 29 | 27 | 17 | 36 | 27 | 16 | 14 | 15 | 50 |
| League | 31 | 12 | 21 | 14 | 23 | 15 | 10 | 17 | 40 | 25 | 29 | 27 | 17 | 36 | 27 | 16 | 14 | 15 | 50 |

## Per plek

Van gewoon naar zeldzaam. Vet = hier voor het eerst.

### Vóór gym 1

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Altiplano Trail (Hoogvlakte) | hoogvlakte | 3–6 | **Mudbray**, **Kiskiddo**, **Minccino**, **Nickit**, **Poochyena**, **Cuyby**, **Sandshrew**, **Tillegs**, **Natu**, **Zapacha**, **Eevee**, **Geodude** | – | **Magikarp**, **Barboach**, **Poliwag** |
| Rusty Rails (Spoortunnel) | grot, industrie | 6–8 | **Timburr**, **Magnemite**, **Machop**, **Geodude**, **Rolycoly**, **Voltorb**, **Drilbur**, **Whismur**, **Gastly**, **Aron**, **Scrapstack**, **Sableye** | – | – |

### Vóór gym 2

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Nevado Pass (Bergroute) | hoogvlakte, sneeuw | 8–12 | **Caterpie**, **Wooloo**, **Wooper**, **Ledyba**, **Kricketot**, **Delibird**, **Hummlet**, **Swablu (regional)**, **Blipbug**, **Rufflet (regional)**, **Smoochum**, **Cryogonal** | – | Magikarp, **Wooper**, Barboach, Poliwag, **Poliwag (regional)** |
| Mirror Cave (IJsgrot) | sneeuw, vrieskou, grot | 11–13 | **Snover**, **Snom**, **Sloshie**, **Swinub**, **Bergmite**, **Spheal**, **Vulpix (Alola)**, **Sneasel**, **Sandshrew (Alola)**, **Globsnail**, **Absol**, **Frigibax** | – | – |
| Riel Road (Spoorroute) | industrie, hoogvlakte, grasland | 16–18 | **Grimer (Hoenn)**, **Stunky**, **Flytron**, **Gulpin**, **Purrloin**, **Pawniard**, **Abra (regional)**, **Scraggy**, **Meowth (Galar)**, **Tinkatink**, **Rotom**, **Toxel** | – | Magikarp, Barboach, Poliwag, **Wooper** |
| Station Unknown (Schroothoop) | industrie | 18–21 | **Purrloin**, **Grimer (Hoenn)**, **Stunky**, **Koffing**, **Trubbish**, Scrapstack, **Scraggy**, **Houndour**, **Growlithe**, **Kadabra (regional)**, **Rotom**, **Tinkatink** | – | – |

### Vóór gym 3

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Rocoto Road (Laguneroute) | zout, vulkaan | 12–15 | **Vulpix**, **Nacli**, **Silicobra (regional)**, **Flamigo**, **Dustly**, **Torkoal**, **Salandit**, **Sizzlipede**, **Gligar**, **Baltoy (regional)**, **Castform**, **Charcadet** | – | Magikarp, **Gumfish**, Poliwag (regional) |
| Locro Lagoon (Rode lagune) | zout, vulkaan, zoetwater (water) | 14–17 | **Nacli**, **Vulpix**, **Flamigo**, **Silicobra (regional)**, **Slugma**, **Dustly**, **Torkoal**, **Gligar**, **Baltoy (regional)**, **Castform**, **Impyre**, **Charcadet** | Poliwag, Wooper, **Gumfish** | Magikarp, Poliwag, Barboach, Wooper, **Gumfish**, Poliwag (regional) |
| Geyser Grotto (Lagunegrot) | vulkaan, grot, zout | 16–18 | Rolycoly, **Slugma**, Drilbur, Houndour, **Torkoal**, **Salandit**, **Cubone**, **Carbink**, **Impyre**, **Orthworm**, **Charcadet**, **Dunsparce** | – | – |
| Dulce Dunes (Woestijnroute) | woestijn | 19–22 | **Trapinch**, **Hippopotas**, **Cacnea**, **Skorupi**, **Sigilyph**, **Yamask**, **Silicobra**, **Bramblin**, **Capsakid**, **Sizzlipede**, **Maractus**, **Gible** | – | Magikarp, Barboach |
| Luna Seca (Kratervallei) | krater, woestijn | 22–25 | **Skorupi**, **Sandile**, **Lunatone**, **Solrock**, **Sputnot**, **Elgyem**, **Staryu (regional)**, **Cleffa**, **Dottler**, **Grainglass**, **Stellet**, **Metang** | – | – |
| The Stargazer (Kratergrot) | krater, grot | 24–27 | Geodude, **Naclstack**, **Carkol**, **Staryu (regional)**, **Sputnot**, **Solrock**, **Lunatone**, **Clefairy**, **Lairon**, **Tyrogue**, **Beldum**, **Minior (Meteor Red)** | – | – |

### Vóór gym 4

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Poncho Pass (Hoge pas) | berg, sneeuw, vrieskou | 25–28 | Mudbray, **Frosmoth**, **Mankey**, **Bronzor**, **Deerling**, **Teddiursa**, **Chiselcub**, **Rufflet**, **Nosepass**, **Larvitar**, **Bagon**, **Deino** | – | – |
| Cueva Club (Discogrot) | feest | 28–32 | **Spinda**, **Oricorio (Baile)**, **Lotad (regional)**, **Oricorio (Sensu)**, **Mime Jr.**, **Oricorio (Pau)**, **Oricorio (Cumbia)**, **Oricorio (Samba)**, **Oricorio (Pom Pom)**, **Oricorio (Tango)**, **Loudred**, **Axolaunch** | – | – |
| Orilla Walk (Meerroute) | grasland, hoogvlakte, zoetwater (water) | 28–31 | **Sunkern**, **Taillow**, **Budew**, **Oddish**, **Nincada**, **Zangoose**, **Sipmate**, **Pupoodle**, **Abra**, **Munchlax**, **Pichu**, **Happiny** | **Swanna**, **Palpitoad**, **Psyduck**, **Buizel**, **Quaxwell** | **Quagsire**, **Palpitoad**, Poliwag, **Whiscash**, **Slowpoke**, Gumfish, **Dratini**, **Feebas** |
| Alto Bay (Hoog meer) | zoetwater, hoogvlakte | 30–33 | **Lotad**, **Surskit**, **Tympole**, **Ducklett**, **Thievul**, **Bidoof**, **Psyduck**, **Slowpoke**, **Buizel**, **Xatu**, **Quaxly**, **Orbeetle** | **Ducklett**, **Golduck**, **Slowpoke**, **Buizel**, **Quaxwell** | **Poliwhirl**, **Tympole**, **Whiscash**, **Gyarados**, **Slowpoke**, **Blobble**, **Dratini**, **Feebas** |
| Painted Mountains (Kleurenberg) | berg, ruïne | 30–33 | **Swablu**, **Shuppet**, **Duskull**, **Unown**, **Misdreavus**, **Chiselcub**, **Golett**, **Litwick**, **Baltoy**, **Skarmory**, **Gimmighoul**, **Dreepy** | – | – |

### Vóór gym 5

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Pincho Road (Cactuswoestijn) | woestijn | 36–38 | **Hippowdon**, **Cacturne**, **Krokorok**, **Vibrava**, Bramblin, **Durant**, **Sandaconda**, **Centiskorch**, **Kudoro**, **Larvesta**, **Gabite**, **Brainglass** | – | Magikarp, Barboach, Whiscash, Gyarados |
| Dientes Blancos (Sneeuwtoppen) | sneeuw, vrieskou, berg | 38–41 | **Saunowman**, **Piloswine**, **Abomasnow**, Bergmite, **Eiscue**, Sneasel, **Sealeo**, **Sawsbuck**, **Clionice**, **Ninetales (Alola)**, Frigibax, **Jynx (regional)** | – | – |
| Cumbia Canyon (Kloven) | berg, grot, woestijn | 38–40 | **Gurdurr**, **Spinarak**, **Graveler**, **Machoke**, **Ferroseed**, **Glimmet**, **Braviary**, **Mosaguar**, **Marowak**, Absol, **Hitmonchan (regional)**, **Pupitar** | – | Magikarp, Whiscash, Barboach, Gyarados |
| Malbeca (Wijnvallei) | grasland, zoetwater (water) | 39–41 | **Doduo**, **Hornlet**, Deerling, **Flabébé (Red)**, **Bouffalant**, **Ponyta**, **Miltank**, **Flabébé (Yellow)**, **Heatmor**, **Tauros**, **Poltchageist**, **Heracross** | – | Palpitoad, Gyarados, Poliwhirl, **Basculin (White Striped)**, Gumfish, **Slowbro**, Feebas, **Dragonair** |
| Terrazul (Kloofdorp) | hoogvlakte, berg | 39–41 | **Sandslash**, Minccino, **Mightyena**, **Princadee**, **Harvestilt**, **Cuychu**, **Dubwool**, Thievul, Zapacha, Eevee, **Mudsdale**, Orbeetle | – | – |
| Chocolago (Meren) | bos, zoetwater | 40–43 | **Shroomish**, **Hoothoot**, **Capybarrel**, Deerling, **Pineco**, **Combee**, **Scatterbug**, **Impidimp**, **Stufful**, **Emolga**, **Smeargle**, **Zorua** | **Masquerain**, **Chewtle**, **Stunfisk**, **Dewpider**, **Floatzel** | Poliwhirl, Palpitoad, **Basculin (Red Striped)**, **Basculin (White Striped)**, Blobble, **Slowbro**, Feebas, **Dragonair** |
| Hielo Viejo (Gletsjer) | sneeuw, vrieskou, kust | 42–45 | **Piloswine**, **Saunowman**, **Abomasnow**, **Eiscue**, **Clionice**, **Sawsbuck**, **Avalugg**, **Ninetales (Alola)**, **Sealeo**, Cryogonal, **Jynx (regional)**, **Arctibax** | **Shellder**, **Seel**, **Toxapex**, **Golisopod**, **Lapras** | **Shellder**, **Dewgong**, **Qwilfish**, **Wailmer**, **Pincurchin (regional)**, **Seadra**, **Poliwhirl (regional)**, **Toxapex** |
| Meltwater Cave (Gletsjergrot) | sneeuw, vrieskou, grot | 43–46 | Frosmoth, Snover, **Piloswine**, Delibird, **Eiscue**, **Avalugg**, **Sawsbuck**, **Sandslash (Alola)**, **Yetitowel**, Cryogonal, **Arctibax**, **Walrein** | – | – |
| Tango Coast (Kustpad) | kust, zee (water) | 44–46 | **Wingull**, **Swalot**, **Krabby**, **Wattrel**, **Wimpod**, **Exeggcute**, **Mareanie**, **Squawkabilly (Yellow)**, **Tropius**, **Sandygast**, **Cramorant**, **Walrein** | **Tentacool**, **Corsola**, **Clauncher**, **Finizen**, **Dhelmise** | **Staryu**, **Arrokuda**, **Remoraid**, **Pincurchin (regional)**, **Horsea**, **Qwilfish**, **Wailmer**, **Pincurchin** |

### Vóór gym 6

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Yerba Road (Watervalroute) | industrie, jungle, zoetwater (water) | 46–48 | **Garbodor**, **Paras**, **Guaraneye**, **Slakoth**, **Bellsprout**, **Scrafty**, **Bisharp**, **Muk (Hoenn)**, **Perrserker**, **Conkeldurr**, **Ditto**, **Toxtricity (Low Key)** | – | Quagsire, Basculin (Red Striped), Slowpoke, Basculin (White Striped), **Basculin (Blue Striped)**, **Eelektrik**, **Sharpedo**, Dratini |
| Garganta Falls (Waterval) | jungle, zoetwater | 48–50 | **Pikipek**, **Venonat**, **Grubbin**, **Tangela**, **Aipom**, **Picapau**, **Stinkling**, **Joltik**, **Seviper**, **Bootoo**, **Scyther**, **Kecleon** | **Lombre**, Golduck, Dewpider, **Carvanha**, **Tynamo** | Poliwhirl, Basculin (Red Striped), Basculin (White Striped), **Carvanha**, **Tynamo**, **Basculin (Blue Striped)**, Blobble, Dragonair |
| Hormiga Fields (Krimpwereld) | insecten, paddenstoelen, zoetwater (water) | 50–52 | **Morelull**, **Forretress**, **Venipede**, **Ledian**, **Foongus**, **Kricketune**, **Volbeat**, **Illumise**, **Yanma**, **Galvantula**, **Ninjask**, **Pinsir** | – | Whiscash, Poliwhirl, Basculin (White Striped), Stunfisk, Blobble, Slowbro, Feebas, Dragonair |
| Marea Coast (Strandroute) | kust, jungle, zee (water) | 51–53 | **Pelipper**, **Gloom**, **Squawkabilly (Green)**, **Kilowattrel**, **Croagunk**, **Chatot**, **Pitaling**, **Squawkabilly (Blue)**, Tropius, Cramorant, Squawkabilly (Yellow), **Palossand** | **Tentacruel**, **Gloom (regional)**, Pincurchin, **Clawitzer**, **Dragalge** | **Kingler**, Staryu, **Octillery**, Pincurchin, Toxapex, **Wailord**, **Tatsugiri (Curly)**, **Tatsugiri (Stretchy)** |
| Midnight Line (Spooktunnel) | spook, industrie | 44–48 | **Skuntank**, **Weezing**, **Dusclops**, **Banette**, Oricorio (Sensu), **Drowzee**, Misdreavus, **Phantump**, **Lampent**, **Gimmighoul (Roaming)**, **Mimikyu**, **Spiritomb** | – | – |
| Cloud Concourse (Wolken) | lucht | 44–48 | **Altaria**, Swablu, Castform, Sputnot, Swablu (regional), Skarmory, **Orbiwatch**, **Altaria (regional)**, Axolaunch, Minior (Meteor Red), **Pyrowyrm**, **Drakloak** | – | – |
| Cloud Concourse 2 (Wolken) | lucht | 45–49 | Swablu, Swablu (regional), **Altaria**, Castform, Skarmory, Sputnot, Emolga, **Altaria (regional)**, **Kilowattrel**, **Orbiwatch**, Minior (Meteor Red), **Drakloak** | – | – |
| Wolken 3 (donderwolken) | lucht | 47–50 | Swablu (regional), **Altaria (regional)**, Emolga, **Kilowattrel**, **Magneton**, Castform, **Picapau**, Skarmory, Rotom, **Vikavolt**, **Pyrowyrm**, **Drakloak** | – | – |
| Azul Strait (Zeeroute) | zee, kust | 47–50 | **Pelipper**, Krabby, **Squawkabilly (Green)**, **Swellow**, **Kilowattrel**, Cramorant, Oricorio (Cumbia), Squawkabilly (Yellow), Tropius, **Squawkabilly (Blue)**, Golisopod, **Palossand** | **Oddish (regional)**, **Inkay**, **Mantyke**, **Frillish**, **Alomomola** | **Barraskewda**, **Tentacruel**, **Lanturn**, Qwilfish, Seadra, **Malamar**, **Tatsugiri (Droopy)**, **Tatsugiri (Curly)** |
| Onderwater | diepzee, zee | 47–51 | – | **Chinchou**, **Skrelp**, **Malamar**, **Jellicent**, **Corsola (Galar)** | – |

### Vóór gym 7

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Placeholder Town (Glitch city) | glitch | 53–56 | **Electrode**, Magnemite, **Buzzquito**, Voltorb, Flytron, Magneton, **Missingraph.**, Unown, **Porygon**, **Errorlog**, Rotom, Ditto | – | – |
| Temple of Change (Psychic tempel) | mystiek, ruïne, zoetwater (water) | 54–57 | Banette, **Noctowl**, **Bronzong**, Mime Jr., **Beheeyem**, **Golurk**, **Cofagrigus**, **Hypno**, **Claydol (regional)**, **Slowpoke (Galar)**, **Poltchageist (Artisan)**, **Alakazam** | Swanna, Masquerain, Chewtle, Floatzel, Lapras | Whiscash, Basculin (Red Striped), Basculin (White Striped), Slowbro, Sharpedo, **Seismitoad**, Feebas, Dratini |
| Islas Curiosas (Galápagos) | eiland, vulkaan, kust | 56–59 | Vulpix, Wattrel, **Magcargo**, **Bombirdier**, **Houndoom**, **Probopass**, Centiskorch, **Salazzle**, **Coalossal**, Larvesta, **Turtonator**, **Blasphlamous** | Staryu, Corsola, Mantyke, **Palafin**, Alomomola | Tentacruel, Staryu, Kingler, Corsola, Mantyke, Tatsugiri (Droopy), Alomomola, Tatsugiri (Stretchy) |
| Buenas Tazas (Koffiedorp) | nevelwoud | 58–60 | **Venomoth**, Deerling, Capsakid, **Flabébé (Orange)**, **Squawkabilly (White)**, **Flabébé (Blue)**, **Pitaleap**, **Trevenant**, **Ursaring**, **Soulibri**, **Purrpillar**, **Zoroark** | – | – |
| Shady Woods (Nevelwoud) | nevelwoud, zoetwater (water) | 56–59 | **Liepard**, **Noctowl**, Sawsbuck, **Primeape**, **Squawkabilly (White)**, Emolga, Capsakid, **Ferrothorn**, **Trevenant**, **Roserade**, **Butterfree**, **Zweilous** | Swanna, Surskit, **Araquanid**, Floatzel, **Quaquaval** | Basculin (Red Striped), Quagsire, Carvanha, Stunfisk, Blobble, Slowbro, **Seismitoad**, Dragonair |
| Gnometopia (Fairy wereld) | fee, zoetwater (water) | 57–60 | **Shiinotic**, **Floette (Red)**, Oricorio (Pau), Mime Jr., **Bewear**, **Floette (Yellow)**, **Floette (Blue)**, Clefairy, **Floette (Orange)**, **Flabébé (White)**, **Grimmsnarl**, **Tinkaton** | – | Gyarados, Quagsire, Basculin (White Striped), Stunfisk, Slowbro, Sharpedo, **Seismitoad**, Dragonair |
| Blackout Bog (Onweersmoeras) | moeras | 58–61 | Capybarrel, Yanma, **Bombirdier**, Bouffalant, Illumise, Zangoose, **Rowmate**, **Hoatoxin**, **Toxicroak**, **Goomy**, **Toxtricity (Amped)**, **Slowbro (Galar)** | Lombre, Stunfisk, Tynamo, **Drednaw**, **Araquanid** | Quagsire, Poliwhirl, Stunfisk, Basculin (Blue Striped), Tynamo, Eelektrik, **Seismitoad**, Feebas |

### Vóór gym 8

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Mesa Perdida (Tafelberg) | tafelberg, nevelwoud, zoetwater (water) | 62–66 | **Metapod**, Altaria, Deerling, **Weepinbell**, Exeggcute, Squawkabilly (White), **Glimmora**, Floette (Orange), Purrpillar, **Shelgon**, **Floette (White)**, **Sliggoo** | Masquerain, Golduck, Swanna, Araquanid, Quaquaval | Tympole, Quagsire, Basculin (White Striped), Stunfisk, Blobble, Slowbro, Dratini, Feebas |
| Corriente Walk (Rivierroute) | jungle, zoetwater | 63–66 | Tangela, **Guarangle**, Gloom, **Ariados**, Squawkabilly (Green), Oricorio (Samba), **Harpiary**, **Toucannon**, **Slaking**, Bootoo, Kecleon, Pinsir | Lotad, Sharpedo, Eelektrik, Drednaw, Lapras | Basculin (Red Striped), Quagsire, Basculin (Blue Striped), Sharpedo, Eelektrik, Blobble, Seismitoad, Dratini |
| Canopia (Kruinwoud) | jungle, nevelwoud, zoetwater (water) | 63–66 | **Charjabug**, **Guarangle**, **Parasect**, **Breloom**, **Weepinbell**, Heatmor, Chatot, **Harpiary**, **Scolipede**, **Slaking**, Heracross, Pinsir | Lombre, Drednaw, Floatzel, Sharpedo, Quaxly | Gyarados, Basculin (Red Striped), Carvanha, Tynamo, Basculin (Blue Striped), Eelektrik, Sharpedo, Dragonair |
| Mercanoa (Rivierdorp) | zoetwater, jungle | 64–66 | – | Ducklett, Golduck, Masquerain, Araquanid, Quaquaval | Whiscash, Gyarados, Basculin (White Striped), Stunfisk, Basculin (Blue Striped), Slowbro, Feebas, Dragonair |
| Último Puerto (Vissersdorp) | kust | 64–67 | Kilowattrel, Kingler, Swellow, Pelipper, Oricorio (Cumbia), Tropius, Cramorant, Squawkabilly (Yellow), Mareanie, Squawkabilly (Blue), Palossand, Golisopod | Gloom (regional), Pincurchin (regional), Wailord, Clawitzer, Dhelmise | Barraskewda, Octillery, Dewgong, Shellder, Dragalge, Seadra, Clawitzer, Tatsugiri (Curly) |
| Kruinwoud, in de kruinen | nevelwoud, jungle | 63–66 | Noctowl, Venomoth, Primeape, Sawsbuck, Exeggcute, Floette (Orange), Ferrothorn, Soulibri, Ursaring, Zoroark, Zweilous, **Floette (White)** | – | – |
| Igapó Forest (Verdronken woud) | moeras, jungle | 65–68 | Capybarrel, Bombirdier, Volbeat, Yanma, Bouffalant, Illumise, Rowmate, Toxicroak, Hoatoxin, Slowbro (Galar), **Sliggoo**, Toxtricity (Amped) | Psyduck, Lombre, Dewpider, Drednaw, Seismitoad | Wooper, Tympole, Basculin (Red Striped), Stunfisk, Carvanha, Basculin (Blue Striped), Tynamo, Eelektrik |
| Astrazonas (Diepe jungle) | jungle | 68–70 | Aipom, **Amoonguss**, **Parasect**, **Ariados**, Durant, Seviper, Picapau, **Slaking**, **Scolipede**, Bootoo, Heracross, Scyther | – | – |
| Liana Drop 1 (Jungle-afdaling) | sneeuw, berg, nevelwoud | 66–68 | Swinub, **Excadrill**, Frosmoth, Abomasnow, Delibird, Sneasel, Sandslash (Alola), Ninetales (Alola), Yetitowel, **Hitmontop**, Jynx (regional), **Aggron** | – | – |
| Liana Drop 2 (Jungle-afdaling) | nevelwoud, jungle | 66–68 | Liepard, Primeape, Venomoth, Sawsbuck, Emolga, Floette (Blue), Ferrothorn, Purrpillar, Pitaleap, Butterfree, Roserade, Zweilous | – | – |
| Liana Drop 3 (Jungle-afdaling) | jungle, nevelwoud | 67–69 | **Guarangle**, Tangela, **Weepinbell**, **Charjabug**, **Parasect**, Heatmor, Durant, Galvantula, **Toucannon**, **Scolipede**, Scyther, Kecleon | – | – |
| Liana Drop 4 (Jungle-afdaling) | jungle, zoetwater | 67–69 | **Charjabug**, Aipom, **Bibarel**, **Ariados**, **Whirlipede**, Picapau, Seviper, Chatot, **Harpiary**, Galvantula, **Toucannon**, Scyther | – | Poliwhirl, Basculin (Red Striped), Tympole, Basculin (Blue Striped), Slowpoke, Carvanha, Basculin (White Striped), Eelektrik |
| Shroomville (Zwammenrijk) | paddenstoelen, spook | 66–69 | Dusclops, **Amoonguss**, Shiinotic, **Breloom**, Misdreavus, Marowak, Hypno, Lampent, Mimikyu, **Cursola**, Drakloak, **Gengar** | – | – |

### League en daarna

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Inti Trail 1 (Inkapad) | nevelwoud, ruïne | 34–36 | **Roselia**, Mankey, **Vigoroth**, Venonat, **Trumbeak**, Ferroseed, Pitaling, Phantump, Soulibri, Floette (Blue), Deino, Zorua | – | – |
| Inti Trail 2 (Inkapad) | ruïne, berg | 35–37 | Bronzong, Unown, Litwick, Sigilyph, Golett, Xatu, **Claydol**, Cofagrigus, **Kadabra**, Gimmighoul (Roaming), Poltchageist (Artisan), Gimmighoul | – | – |
| Inti Trail 3 (Inkapad) | berg, sneeuw | 36–38 | Machoke, Mudsdale, Bronzor, Excadrill, Nosepass, Skarmory, Braviary, Lairon, Mosaguar, Pupitar, **Hitmonlee (regional)**, Shelgon | – | – |
| Silent Ruins (Verlaten ruïnes) | ruïne, spook | 34–37 | Duskull, Shuppet, Bronzong, Golett, Cofagrigus, **Haunter**, **Claydol**, Kadabra (regional), Claydol (regional), Gimmighoul (Roaming), Poltchageist (Artisan), Spiritomb | – | – |
| Outer Sielo (Ruimte) | ruimte | 60–65 | Lunatone, Elgyem, Staryu (regional), Solrock, Beheeyem, **Hauntflare**, Orbiwatch, Minior (Meteor Red), Stellet, **Supernyx**, Metang, **Gengas** | – | – |

## Per soort

Alle soorten op dexvolgorde. Percentage = kans per ontmoeting op die plek; bij vissen met de genoemde hengel. Hooguit vier plekken per soort.

| Soort | Type | Zo krijg je hem |
|---|---|---|
| Caterpie | Bug | Nevado Pass (Bergroute) 20% |
| Metapod | Bug | Mesa Perdida (Tafelberg) 20% · evolutie: Caterpie, lv 7 |
| Butterfree | Bug/Flying | Shady Woods (Nevelwoud) 1%; Liana Drop 2 (Jungle-afdaling) 4% · evolutie: Metapod, lv 10 |
| Pikachu | Electric | evolutie: Pichu, lv 15 |
| Raichu | Electric | evolutie: Pikachu, Thunder Stone |
| Sandshrew | Ground | Altiplano Trail (Hoogvlakte) 5% |
| Sandshrew (Alola) | Ice/Steel | Mirror Cave (IJsgrot) 4% |
| Sandslash | Ground | Terrazul (Kloofdorp) 20% · evolutie: Sandshrew, lv 22 |
| Sandslash (Alola) | Ice/Steel | Meltwater Cave (Gletsjergrot) 5%; Liana Drop 1 (Jungle-afdaling) 5% · evolutie: Sandshrew (Alola), lv 22 |
| Clefairy | Fairy/Cosmic | The Stargazer (Kratergrot) 5%; Gnometopia (Fairy wereld) 5% · evolutie: Cleffa, lv 15 |
| Clefable | Fairy/Cosmic | evolutie: Clefairy, Moon Stone |
| Vulpix | Fire | Locro Lagoon (Rode lagune) 20%; Rocoto Road (Laguneroute) 20%; Islas Curiosas (Galápagos) 20% |
| Vulpix (Alola) | Ice | Mirror Cave (IJsgrot) 5% |
| Ninetales | Fire | evolutie: Vulpix, Fire Stone |
| Ninetales (Alola) | Ice/Fairy | Hielo Viejo (Gletsjer) 5%; Dientes Blancos (Sneeuwtoppen) 4%; Liana Drop 1 (Jungle-afdaling) 5% · evolutie: Vulpix (Alola), lv 30 |
| Oddish | Grass/Poison | Orilla Walk (Meerroute) 10% |
| Oddish (regional) | Water/Grass | Azul Strait (Zeeroute) 60% (surfen) |
| Gloom | Grass/Poison | Marea Coast (Strandroute) 20%; Corriente Walk (Rivierroute) 10% · evolutie: Oddish, lv 21 |
| Gloom (regional) | Water/Fire | Marea Coast (Strandroute) 30% (surfen); Último Puerto (Vissersdorp) 60% (surfen) · evolutie: Oddish (regional), lv 21 |
| Vileplume | Grass/Poison | evolutie: Gloom, Leaf Stone |
| Vileplume (regional) | Water/Fire | evolutie: Gloom (regional), Fire Stone |
| Paras | Bug/Grass | Yerba Road (Watervalroute) 20% |
| Parasect | Ghost/Grass | Astrazonas (Diepe jungle) 10%; Canopia (Kruinwoud) 10%; Liana Drop 3 (Jungle-afdaling) 10% · evolutie: Paras, lv 24 |
| Venonat | Bug/Poison | Garganta Falls (Waterval) 20%; Inti Trail 1 (Inkapad) 10% |
| Venomoth | Psychic/Poison | Buenas Tazas (Koffiedorp) 20%; Kruinwoud, in de kruinen 20%; Liana Drop 2 (Jungle-afdaling) 10% · evolutie: Venonat, lv 31 |
| Meowth (Galar) | Steel | Riel Road (Spoorroute) 4% |
| Psyduck | Water/Psychic | Alto Bay (Hoog meer) 5%; Orilla Walk (Meerroute) 5% (surfen); Igapó Forest (Verdronken woud) 60% (surfen) |
| Golduck | Water/Psychic | Alto Bay (Hoog meer) 30% (surfen); Garganta Falls (Waterval) 30% (surfen); Mercanoa (Rivierdorp) 30% (surfen); Mesa Perdida (Tafelberg) 30% (surfen) · evolutie: Psyduck, lv 30 |
| Mankey | Fighting | Poncho Pass (Hoge pas) 10%; Inti Trail 1 (Inkapad) 20% |
| Primeape | Fighting | Shady Woods (Nevelwoud) 10%; Liana Drop 2 (Jungle-afdaling) 20%; Kruinwoud, in de kruinen 10% · evolutie: Mankey, lv 28 |
| Growlithe | Fire | Station Unknown (Schroothoop) 4% |
| Arcanine | Fire | evolutie: Growlithe, Fire Stone |
| Poliwag | Water | Altiplano Trail (Hoogvlakte) 60% (Good Rod); Riel Road (Spoorroute) 60% (Good Rod); Nevado Pass (Bergroute) 20% (Good Rod); Locro Lagoon (Rode lagune) 64% (surfen); en 2 meer |
| Poliwag (regional) | Ice/Poison | Nevado Pass (Bergroute) 40% (Super Rod); Rocoto Road (Laguneroute) 60% (Good Rod); Locro Lagoon (Rode lagune) 15% (Super Rod) |
| Poliwhirl | Water | Alto Bay (Hoog meer) 70% (Old Rod); Chocolago (Meren) 70% (Old Rod); Malbeca (Wijnvallei) 60% (Good Rod); Garganta Falls (Waterval) 70% (Old Rod); en 3 meer · evolutie: Poliwag, lv 25 |
| Poliwhirl (regional) | Ice/Poison | Hielo Viejo (Gletsjer) 4% (Super Rod) · evolutie: Poliwag (regional), lv 25 |
| Poliwrath | Water/Fighting | evolutie: Poliwhirl, Water Stone |
| Poliwrath (regional) | Ice/Poison | evolutie: Poliwhirl (regional), Ice Stone |
| Abra | Psychic | Orilla Walk (Meerroute) 4% |
| Abra (regional) | Dark | Riel Road (Spoorroute) 5% |
| Kadabra | Psychic | Inti Trail 2 (Inkapad) 4% · evolutie: Abra, lv 16 |
| Kadabra (regional) | Dark/Psychic | Station Unknown (Schroothoop) 4%; Silent Ruins (Verlaten ruïnes) 5% · evolutie: Abra (regional), lv 16 |
| Alakazam | Psychic | Temple of Change (Psychic tempel) 1% · evolutie: Kadabra, lv 37 |
| Alakazam (regional) | Dark/Psychic | evolutie: Kadabra (regional), lv 37 |
| Machop | Fighting | Rusty Rails (Spoortunnel) 10% |
| Machoke | Fighting | Cumbia Canyon (Kloven) 10%; Inti Trail 3 (Inkapad) 20% · evolutie: Machop, lv 28 |
| Machamp | Fighting | evolutie: Machoke, lv 37 |
| Bellsprout | Grass/Poison | Yerba Road (Watervalroute) 10% |
| Weepinbell | Grass/Poison | Canopia (Kruinwoud) 10%; Liana Drop 3 (Jungle-afdaling) 10%; Mesa Perdida (Tafelberg) 10% · evolutie: Bellsprout, lv 21 |
| Victreebel | Grass/Poison | evolutie: Weepinbell, Leaf Stone |
| Tentacool | Water/Poison | Tango Coast (Kustpad) 60% (surfen) |
| Tentacruel | Water/Poison | Marea Coast (Strandroute) 60% (surfen); Azul Strait (Zeeroute) 30% (Old Rod); Islas Curiosas (Galápagos) 70% (Old Rod) · evolutie: Tentacool, lv 27 |
| Geodude | Rock/Ground | Rusty Rails (Spoortunnel) 10%; Altiplano Trail (Hoogvlakte) 1%; The Stargazer (Kratergrot) 20% |
| Graveler | Rock/Ground | Cumbia Canyon (Kloven) 10% · evolutie: Geodude, lv 25 |
| Golem | Rock/Ground | evolutie: Graveler, lv 37 |
| Ponyta | Fire | Malbeca (Wijnvallei) 10% |
| Rapidash | Fire | evolutie: Ponyta, lv 40 |
| Slowpoke | Water/Psychic | Alto Bay (Hoog meer) 40% (Super Rod); Orilla Walk (Meerroute) 40% (Super Rod); Alto Bay (Hoog meer) 5%; Alto Bay (Hoog meer) 5% (surfen); en 2 meer |
| Slowpoke (Galar) | Psychic | Temple of Change (Psychic tempel) 4% |
| Slowbro | Water/Psychic | Chocolago (Meren) 15% (Super Rod); Malbeca (Wijnvallei) 15% (Super Rod); Hormiga Fields (Krimpwereld) 15% (Super Rod); Gnometopia (Fairy wereld) 40% (Super Rod); en 4 meer · evolutie: Slowpoke, lv 32 |
| Slowbro (Galar) | Poison/Psychic | Blackout Bog (Onweersmoeras) 1%; Igapó Forest (Verdronken woud) 4% · evolutie: Slowpoke (Galar), lv 32 |
| Magnemite | Electric/Steel | Rusty Rails (Spoortunnel) 20%; Placeholder Town (Glitch city) 20% |
| Magneton | Electric/Steel | Wolken 3 (donderwolken) 10%; Placeholder Town (Glitch city) 10% · evolutie: Magnemite, lv 30 |
| Doduo | Ground/Flying | Malbeca (Wijnvallei) 20% |
| Dodrio | Ground/Flying | evolutie: Doduo, lv 31 |
| Seel | Water | Hielo Viejo (Gletsjer) 30% (surfen) |
| Dewgong | Ice/Fairy | Hielo Viejo (Gletsjer) 30% (Old Rod); Último Puerto (Vissersdorp) 60% (Good Rod) · evolutie: Seel, lv 34 |
| Grimer (Hoenn) | Poison/Ground | Riel Road (Spoorroute) 20%; Station Unknown (Schroothoop) 20% |
| Muk (Hoenn) | Poison/Ground | Yerba Road (Watervalroute) 5% · evolutie: Grimer (Hoenn), lv 38 |
| Shellder | Water | Hielo Viejo (Gletsjer) 70% (Old Rod); Hielo Viejo (Gletsjer) 60% (surfen); Último Puerto (Vissersdorp) 20% (Good Rod) |
| Cloyster | Water/Ice | evolutie: Shellder, Water Stone |
| Gastly | Ghost/Poison | Rusty Rails (Spoortunnel) 4% |
| Haunter | Ghost | Silent Ruins (Verlaten ruïnes) 10% · evolutie: Gastly, lv 25 |
| Gengar | Ghost | Shroomville (Zwammenrijk) 1% · evolutie: Haunter, lv 37 |
| Drowzee | Psychic | Midnight Line (Spooktunnel) 10% |
| Hypno | Psychic/Dark | Temple of Change (Psychic tempel) 5%; Shroomville (Zwammenrijk) 5% · evolutie: Drowzee, lv 26 |
| Krabby | Water | Tango Coast (Kustpad) 10%; Azul Strait (Zeeroute) 20% |
| Kingler | Water | Marea Coast (Strandroute) 70% (Old Rod); Islas Curiosas (Galápagos) 60% (Good Rod); Último Puerto (Vissersdorp) 20% · evolutie: Krabby, lv 28 |
| Voltorb | Electric | Rusty Rails (Spoortunnel) 10%; Placeholder Town (Glitch city) 10% |
| Electrode | Electric | Placeholder Town (Glitch city) 20% · evolutie: Voltorb, lv 30 |
| Exeggcute | Grass/Psychic | Tango Coast (Kustpad) 10%; Kruinwoud, in de kruinen 10%; Mesa Perdida (Tafelberg) 10% |
| Exeggutor | Grass/Psychic | evolutie: Exeggcute, Leaf Stone |
| Exeggutor (Alola) | Grass/Dragon | evolutie: Exeggcute, level-up, Dragon-type in het team |
| Cubone | Ground | Geyser Grotto (Lagunegrot) 5% |
| Marowak | Ground | Cumbia Canyon (Kloven) 4%; Shroomville (Zwammenrijk) 10% · evolutie: Cubone, lv 28 |
| Hitmonlee (regional) | Fire | Inti Trail 3 (Inkapad) 1% · evolutie: Tyrogue, lv 20, Attack > Defense |
| Hitmonchan (regional) | Ice | Cumbia Canyon (Kloven) 1% · evolutie: Tyrogue, lv 20, Attack < Defense |
| Koffing | Poison | Station Unknown (Schroothoop) 10% |
| Weezing | Poison | Midnight Line (Spooktunnel) 20% · evolutie: Koffing, lv 30 |
| Chansey | Normal | evolutie: Happiny, level-up, overdag, met Oval Stone of Happiny, Oval Stone, overdag |
| Tangela | Grass | Garganta Falls (Waterval) 10%; Corriente Walk (Rivierroute) 20%; Liana Drop 3 (Jungle-afdaling) 20% |
| Horsea | Water | Tango Coast (Kustpad) 40% (Super Rod) |
| Seadra | Water | Hielo Viejo (Gletsjer) 15% (Super Rod); Azul Strait (Zeeroute) 40% (Super Rod); Último Puerto (Vissersdorp) 15% (Super Rod) · evolutie: Horsea, lv 32 |
| Staryu | Water/Cosmic | Tango Coast (Kustpad) 70% (Old Rod); Marea Coast (Strandroute) 30% (Old Rod); Islas Curiosas (Galápagos) 60% (surfen); Islas Curiosas (Galápagos) 30% (Old Rod) |
| Staryu (regional) | Fairy | The Stargazer (Kratergrot) 10%; Luna Seca (Kratervallei) 5%; Outer Sielo (Ruimte) 10% |
| Starmie | Water/Cosmic | evolutie: Staryu, Water Stone of Staryu, Thunder Stone |
| Starmie (regional) | Fairy/Psychic | evolutie: Staryu (regional), Shiny Stone |
| Mr. Mime | Psychic/Fairy | evolutie: Mime Jr., level-up, kent Mimic |
| Mr. Mime (Galar) | Ice/Psychic | evolutie: Mime Jr., Ice Stone |
| Mr. Mime (regional) | Fighting/Psychic | evolutie: Mime Jr., level-up, kent Mimic |
| Scyther | Bug/Flying | Garganta Falls (Waterval) 1%; Astrazonas (Diepe jungle) 1%; Liana Drop 3 (Jungle-afdaling) 1%; Liana Drop 4 (Jungle-afdaling) 1% |
| Jynx (regional) | Fairy/Dark | Dientes Blancos (Sneeuwtoppen) 1%; Hielo Viejo (Gletsjer) 1%; Liana Drop 1 (Jungle-afdaling) 1% · evolutie: Smoochum, lv 30 |
| Pinsir | Bug/Ground | Hormiga Fields (Krimpwereld) 1%; Canopia (Kruinwoud) 1%; Corriente Walk (Rivierroute) 1% |
| Tauros | Normal | Malbeca (Wijnvallei) 4% |
| Magikarp | Water | Altiplano Trail (Hoogvlakte) 70% (Old Rod); Nevado Pass (Bergroute) 70% (Old Rod); Riel Road (Spoorroute) 70% (Old Rod); Dulce Dunes (Woestijnroute) 84% (Super Rod); en 4 meer |
| Gyarados | Water/Flying | Alto Bay (Hoog meer) 20% (Good Rod); Malbeca (Wijnvallei) 30% (Old Rod); Cumbia Canyon (Kloven) 20% (Good Rod); Pincho Road (Cactuswoestijn) 20% (Good Rod); en 3 meer · evolutie: Magikarp, lv 20 |
| Lapras | Water/Ice | Hielo Viejo (Gletsjer) 1% (surfen); Temple of Change (Psychic tempel) 1% (surfen); Corriente Walk (Rivierroute) 1% (surfen) |
| Ditto | Normal | Yerba Road (Watervalroute) 1%; Placeholder Town (Glitch city) 1% |
| Eevee | Normal | Altiplano Trail (Hoogvlakte) 1%; Terrazul (Kloofdorp) 4% |
| Vaporeon | Water | evolutie: Eevee, Water Stone |
| Jolteon | Electric | evolutie: Eevee, Thunder Stone |
| Flareon | Fire | evolutie: Eevee, Fire Stone |
| Porygon | Electric | Placeholder Town (Glitch city) 4% |
| Snorlax | Normal | evolutie: Munchlax, lv 30 |
| Dratini | Dragon | Alto Bay (Hoog meer) 4% (Super Rod); Orilla Walk (Meerroute) 4% (Super Rod); Yerba Road (Watervalroute) 1% (Super Rod); Temple of Change (Psychic tempel) 1% (Super Rod); en 2 meer |
| Dragonair | Dragon | Chocolago (Meren) 1% (Super Rod); Malbeca (Wijnvallei) 1% (Super Rod); Garganta Falls (Waterval) 1% (Super Rod); Hormiga Fields (Krimpwereld) 1% (Super Rod); en 4 meer · evolutie: Dratini, lv 30 |
| Dragonite | Dragon/Flying | evolutie: Dragonair, lv 55 |
| Mewtwo | Psychic | apart: legendaries |
| Mew | Psychic | apart: legendaries |
| Hoothoot | Normal/Flying | Chocolago (Meren) 20% |
| Noctowl | Flying/Dark | Shady Woods (Nevelwoud) 20%; Temple of Change (Psychic tempel) 20%; Kruinwoud, in de kruinen 20% · evolutie: Hoothoot, lv 20 |
| Ledyba | Bug/Normal | Nevado Pass (Bergroute) 10% |
| Ledian | Bug/Normal | Hormiga Fields (Krimpwereld) 10% · evolutie: Ledyba, lv 20 |
| Spinarak | Bug/Poison | Cumbia Canyon (Kloven) 20% |
| Ariados | Bug/Poison | Astrazonas (Diepe jungle) 10%; Corriente Walk (Rivierroute) 10%; Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Spinarak, lv 22 |
| Chinchou | Water/Electric | Onderwater 60% (surfen) |
| Lanturn | Water/Electric | Azul Strait (Zeeroute) 60% (Good Rod) · evolutie: Chinchou, lv 27 |
| Pichu | Electric | Orilla Walk (Meerroute) 1% |
| Cleffa | Fairy/Cosmic | Luna Seca (Kratervallei) 5% |
| Natu | Psychic/Flying | Altiplano Trail (Hoogvlakte) 4% |
| Xatu | Psychic/Flying | Alto Bay (Hoog meer) 4%; Inti Trail 2 (Inkapad) 10% · evolutie: Natu, lv 25 |
| Bellossom | Grass | evolutie: Gloom, Sun Stone |
| Politoed | Water/Normal | evolutie: Poliwhirl, Kings Rock |
| Aipom | Normal | Garganta Falls (Waterval) 10%; Astrazonas (Diepe jungle) 20%; Liana Drop 4 (Jungle-afdaling) 20% |
| Sunkern | Grass | Orilla Walk (Meerroute) 20% |
| Sunflora | Grass | evolutie: Sunkern, Sun Stone |
| Yanma | Bug/Flying | Hormiga Fields (Krimpwereld) 4%; Blackout Bog (Onweersmoeras) 20%; Igapó Forest (Verdronken woud) 10% |
| Wooper | Water/Ground | Nevado Pass (Bergroute) 30% (Old Rod); Riel Road (Spoorroute) 20% (Good Rod); Nevado Pass (Bergroute) 10%; Locro Lagoon (Rode lagune) 31% (surfen); en 2 meer |
| Quagsire | Water/Ground | Orilla Walk (Meerroute) 70% (Old Rod); Yerba Road (Watervalroute) 70% (Old Rod); Blackout Bog (Onweersmoeras) 70% (Old Rod); Gnometopia (Fairy wereld) 30% (Old Rod); en 3 meer · evolutie: Wooper, lv 20 |
| Espeon | Psychic | evolutie: Eevee, level-up, kent een Psychic-move |
| Umbreon | Dark | evolutie: Eevee, level-up, kent een Dark-move |
| Slowking | Water/Psychic | evolutie: Slowpoke, Kings Rock |
| Slowking (Galar) | Poison/Psychic | evolutie: Slowpoke (Galar), Kings Rock |
| Misdreavus | Ghost | Painted Mountains (Kleurenberg) 10%; Midnight Line (Spooktunnel) 5%; Shroomville (Zwammenrijk) 10% |
| Unown | Psychic | Painted Mountains (Kleurenberg) 10%; Placeholder Town (Glitch city) 5%; Inti Trail 2 (Inkapad) 20% |
| Pineco | Bug | Chocolago (Meren) 10% |
| Forretress | Bug/Steel | Hormiga Fields (Krimpwereld) 20% · evolutie: Pineco, lv 27 |
| Dunsparce | Normal/Ground | Geyser Grotto (Lagunegrot) 1% |
| Gligar | Ground/Flying | Locro Lagoon (Rode lagune) 5%; Rocoto Road (Laguneroute) 4% |
| Qwilfish | Water/Poison | Hielo Viejo (Gletsjer) 60% (Good Rod); Tango Coast (Kustpad) 15% (Super Rod); Azul Strait (Zeeroute) 20% (Good Rod) |
| Scizor | Bug/Steel | evolutie: Scyther, Metal Coat |
| Heracross | Bug/Fighting | Malbeca (Wijnvallei) 1%; Astrazonas (Diepe jungle) 1%; Canopia (Kruinwoud) 1% |
| Sneasel | Dark/Ice | Mirror Cave (IJsgrot) 5%; Dientes Blancos (Sneeuwtoppen) 10%; Liana Drop 1 (Jungle-afdaling) 10% |
| Teddiursa | Normal | Poncho Pass (Hoge pas) 10% |
| Ursaring | Normal | Buenas Tazas (Koffiedorp) 4%; Kruinwoud, in de kruinen 4% · evolutie: Teddiursa, lv 30 |
| Slugma | Fire | Geyser Grotto (Lagunegrot) 20%; Locro Lagoon (Rode lagune) 10% |
| Magcargo | Fire/Rock | Islas Curiosas (Galápagos) 10% · evolutie: Slugma, lv 28 |
| Swinub | Ice/Ground | Mirror Cave (IJsgrot) 10%; Liana Drop 1 (Jungle-afdaling) 20% |
| Piloswine | Ice/Ground | Dientes Blancos (Sneeuwtoppen) 20%; Hielo Viejo (Gletsjer) 20%; Meltwater Cave (Gletsjergrot) 10% · evolutie: Swinub, lv 27 |
| Corsola | Water/Rock | Tango Coast (Kustpad) 30% (surfen); Islas Curiosas (Galápagos) 30% (surfen); Islas Curiosas (Galápagos) 20% (Good Rod) |
| Corsola (Galar) | Ghost | Onderwater 1% (surfen) |
| Remoraid | Water | Tango Coast (Kustpad) 60% (Good Rod) |
| Octillery | Water | Marea Coast (Strandroute) 60% (Good Rod); Último Puerto (Vissersdorp) 30% (Old Rod) · evolutie: Remoraid, lv 25 |
| Delibird | Ice/Flying | Nevado Pass (Bergroute) 10%; Meltwater Cave (Gletsjergrot) 10%; Liana Drop 1 (Jungle-afdaling) 10% |
| Mantine | Water/Flying | evolutie: Mantyke, level-up, Remoraid in het team |
| Skarmory | Steel/Flying | Painted Mountains (Kleurenberg) 4%; Cloud Concourse (Wolken) 10%; Cloud Concourse 2 (Wolken) 10%; Wolken 3 (donderwolken) 5%; en 1 meer |
| Houndour | Dark/Fire | Station Unknown (Schroothoop) 5%; Geyser Grotto (Lagunegrot) 10% |
| Houndoom | Dark/Fire | Islas Curiosas (Galápagos) 10% · evolutie: Houndour, lv 24 |
| Kingdra | Water/Dragon | evolutie: Seadra, Dragon Scale |
| Porygon2 | Electric/Psychic | evolutie: Porygon, Upgrade |
| Smeargle | Normal | Chocolago (Meren) 1% |
| Tyrogue | Fighting | The Stargazer (Kratergrot) 4%; trekt rond over 6 plekken |
| Hitmontop | Fighting | Liana Drop 1 (Jungle-afdaling) 4% · evolutie: Tyrogue, lv 20, Attack = Defense |
| Smoochum | Ice/Psychic | Nevado Pass (Bergroute) 1% |
| Miltank | Normal | Malbeca (Wijnvallei) 5% |
| Blissey | Normal | evolutie: Chansey, lv 36 |
| Larvitar | Rock/Ground | Poncho Pass (Hoge pas) 4% |
| Pupitar | Rock/Ground | Cumbia Canyon (Kloven) 1%; Inti Trail 3 (Inkapad) 4% · evolutie: Larvitar, lv 26 |
| Tyranitar | Rock/Dark | evolutie: Pupitar, lv 55 |
| Poochyena | Dark | Altiplano Trail (Hoogvlakte) 10% |
| Mightyena | Dark | Terrazul (Kloofdorp) 10% · evolutie: Poochyena, lv 21 |
| Lotad | Water/Grass | Alto Bay (Hoog meer) 20%; Corriente Walk (Rivierroute) 60% (surfen) |
| Lotad (regional) | Ground | Cueva Club (Discogrot) 10% |
| Lombre | Water/Grass | Garganta Falls (Waterval) 60% (surfen); Blackout Bog (Onweersmoeras) 60% (surfen); Canopia (Kruinwoud) 60% (surfen); Igapó Forest (Verdronken woud) 30% (surfen) · evolutie: Lotad, lv 14 |
| Lombre (regional) | Ground/Fighting | evolutie: Lotad (regional), lv 14 |
| Ludicolo | Water/Grass | evolutie: Lombre, Water Stone |
| Ludicolo (regional) | Ground/Fighting | evolutie: Lombre (regional), Sun Stone |
| Taillow | Flying | Orilla Walk (Meerroute) 20% |
| Swellow | Flying | Azul Strait (Zeeroute) 10%; Último Puerto (Vissersdorp) 10% · evolutie: Taillow, lv 22 |
| Wingull | Water/Flying | Tango Coast (Kustpad) 20% |
| Pelipper | Water/Flying | Azul Strait (Zeeroute) 20%; Marea Coast (Strandroute) 20%; Último Puerto (Vissersdorp) 10% · evolutie: Wingull, lv 25 |
| Surskit | Bug/Water | Alto Bay (Hoog meer) 20%; Shady Woods (Nevelwoud) 30% (surfen) |
| Masquerain | Bug/Water | Chocolago (Meren) 60% (surfen); Temple of Change (Psychic tempel) 30% (surfen); Mesa Perdida (Tafelberg) 60% (surfen); Mercanoa (Rivierdorp) 5% (surfen) · evolutie: Surskit, lv 20 |
| Shroomish | Grass | Chocolago (Meren) 20% |
| Breloom | Grass/Fighting | Canopia (Kruinwoud) 10%; Shroomville (Zwammenrijk) 10% · evolutie: Shroomish, lv 23 |
| Slakoth | Normal | Yerba Road (Watervalroute) 10% |
| Vigoroth | Normal | Inti Trail 1 (Inkapad) 10% · evolutie: Slakoth, lv 22 |
| Slaking | Normal | Astrazonas (Diepe jungle) 5%; Canopia (Kruinwoud) 4%; Corriente Walk (Rivierroute) 4% · evolutie: Vigoroth, lv 36 |
| Nincada | Bug/Ground | Orilla Walk (Meerroute) 10% |
| Ninjask | Bug/Flying | Hormiga Fields (Krimpwereld) 1% · evolutie: Nincada, lv 20 |
| Shedinja | Bug/Ghost | evolutie: Nincada, tegelijk met Ninjask, met een Poke Ball over |
| Whismur | Normal | Rusty Rails (Spoortunnel) 5% |
| Loudred | Steel/Electric | Cueva Club (Discogrot) 1% · evolutie: Whismur, lv 20 |
| Exploud | Steel/Electric | evolutie: Loudred, lv 35 |
| Nosepass | Rock/Electric | Poncho Pass (Hoge pas) 4%; Inti Trail 3 (Inkapad) 10% |
| Sableye | Rock/Ghost | Rusty Rails (Spoortunnel) 1% |
| Aron | Steel | Rusty Rails (Spoortunnel) 4% |
| Lairon | Steel | The Stargazer (Kratergrot) 4%; Inti Trail 3 (Inkapad) 5% · evolutie: Aron, lv 24 |
| Aggron | Steel | Liana Drop 1 (Jungle-afdaling) 1% · evolutie: Lairon, lv 37 |
| Volbeat | Fire/Electric | Hormiga Fields (Krimpwereld) 5%; Igapó Forest (Verdronken woud) 10% |
| Illumise | Bug/Electric | Hormiga Fields (Krimpwereld) 5%; Blackout Bog (Onweersmoeras) 10%; Igapó Forest (Verdronken woud) 10% |
| Roselia | Grass/Poison | Inti Trail 1 (Inkapad) 20% · evolutie: Budew, lv 15 |
| Gulpin | Poison | Riel Road (Spoorroute) 10% |
| Swalot | Poison | Tango Coast (Kustpad) 20% · evolutie: Gulpin, lv 26 |
| Carvanha | Water/Dark | Garganta Falls (Waterval) 20% (Good Rod); Garganta Falls (Waterval) 4% (surfen); Shady Woods (Nevelwoud) 60% (Good Rod); Canopia (Kruinwoud) 60% (Good Rod); en 2 meer |
| Sharpedo | Water/Dark | Yerba Road (Watervalroute) 4% (Super Rod); Temple of Change (Psychic tempel) 40% (Super Rod); Gnometopia (Fairy wereld) 15% (Super Rod); Corriente Walk (Rivierroute) 30% (surfen); en 3 meer · evolutie: Carvanha, lv 28 |
| Wailmer | Water | Hielo Viejo (Gletsjer) 20% (Good Rod); Tango Coast (Kustpad) 4% (Super Rod) |
| Wailord | Water | Marea Coast (Strandroute) 15% (Super Rod); Último Puerto (Vissersdorp) 5% (surfen) · evolutie: Wailmer, lv 40 |
| Torkoal | Fire | Geyser Grotto (Lagunegrot) 10%; Rocoto Road (Laguneroute) 10%; Locro Lagoon (Rode lagune) 5% |
| Spinda | Normal/Fighting | Cueva Club (Discogrot) 20% |
| Trapinch | Bug/Ground | Dulce Dunes (Woestijnroute) 20% |
| Vibrava | Bug/Dragon | Pincho Road (Cactuswoestijn) 10% · evolutie: Trapinch, lv 25 |
| Flygon | Bug/Dragon | evolutie: Vibrava, lv 40 |
| Cacnea | Grass | Dulce Dunes (Woestijnroute) 10% |
| Cacturne | Grass/Dark | Pincho Road (Cactuswoestijn) 20% · evolutie: Cacnea, lv 30 |
| Swablu | Normal/Flying | Painted Mountains (Kleurenberg) 20%; Cloud Concourse (Wolken) 20%; Cloud Concourse 2 (Wolken) 20% |
| Swablu (regional) | Electric/Flying | Nevado Pass (Bergroute) 5%; Cloud Concourse 2 (Wolken) 20%; Wolken 3 (donderwolken) 20%; Cloud Concourse (Wolken) 10% |
| Altaria | Dragon/Flying | Cloud Concourse (Wolken) 20%; Cloud Concourse 2 (Wolken) 10%; Mesa Perdida (Tafelberg) 20% · evolutie: Swablu, lv 30 |
| Altaria (regional) | Electric/Dragon | Wolken 3 (donderwolken) 20%; Cloud Concourse (Wolken) 5%; Cloud Concourse 2 (Wolken) 5% · evolutie: Swablu (regional), lv 30 |
| Zangoose | Normal | Orilla Walk (Meerroute) 10%; Blackout Bog (Onweersmoeras) 10% |
| Seviper | Poison/Steel | Garganta Falls (Waterval) 4%; Astrazonas (Diepe jungle) 10%; Liana Drop 4 (Jungle-afdaling) 5% |
| Lunatone | Rock/Cosmic | Luna Seca (Kratervallei) 10%; The Stargazer (Kratergrot) 5%; Outer Sielo (Ruimte) 20% |
| Solrock | Rock/Cosmic | Luna Seca (Kratervallei) 10%; The Stargazer (Kratergrot) 10%; Outer Sielo (Ruimte) 10% |
| Barboach | Water/Ground | Altiplano Trail (Hoogvlakte) 41% (Super Rod); Nevado Pass (Bergroute) 60% (Good Rod); Riel Road (Spoorroute) 30% (Old Rod); Locro Lagoon (Rode lagune) 60% (Good Rod); en 3 meer |
| Whiscash | Water/Ground | Alto Bay (Hoog meer) 60% (Good Rod); Orilla Walk (Meerroute) 20% (Good Rod); Pincho Road (Cactuswoestijn) 60% (Good Rod); Cumbia Canyon (Kloven) 30% (Old Rod); en 3 meer · evolutie: Barboach, lv 28 |
| Baltoy | Ground/Cosmic | Painted Mountains (Kleurenberg) 4% |
| Baltoy (regional) | Rock/Psychic | Locro Lagoon (Rode lagune) 4%; Rocoto Road (Laguneroute) 4% |
| Claydol | Ground/Cosmic | Inti Trail 2 (Inkapad) 5%; Silent Ruins (Verlaten ruïnes) 5% · evolutie: Baltoy, lv 32 |
| Claydol (regional) | Rock/Psychic | Temple of Change (Psychic tempel) 4%; Silent Ruins (Verlaten ruïnes) 4% · evolutie: Baltoy (regional), lv 32 |
| Feebas | Water | Alto Bay (Hoog meer) 1% (Super Rod); Orilla Walk (Meerroute) 1% (Super Rod); Chocolago (Meren) 4% (Super Rod); Malbeca (Wijnvallei) 4% (Super Rod); en 5 meer |
| Milotic | Water | evolutie: Feebas, level-up of Feebas, Prism Scale |
| Castform | Psychic | Locro Lagoon (Rode lagune) 4%; Rocoto Road (Laguneroute) 1%; Cloud Concourse (Wolken) 10%; Cloud Concourse 2 (Wolken) 10%; en 1 meer |
| Kecleon | Grass | Garganta Falls (Waterval) 1%; Corriente Walk (Rivierroute) 1%; Liana Drop 3 (Jungle-afdaling) 1% |
| Shuppet | Ghost | Painted Mountains (Kleurenberg) 20%; Silent Ruins (Verlaten ruïnes) 20% |
| Banette | Ghost/Dark | Midnight Line (Spooktunnel) 10%; Temple of Change (Psychic tempel) 20% · evolutie: Shuppet, lv 30 |
| Duskull | Ghost | Painted Mountains (Kleurenberg) 10%; Silent Ruins (Verlaten ruïnes) 20% |
| Dusclops | Ghost | Midnight Line (Spooktunnel) 10%; Shroomville (Zwammenrijk) 20% · evolutie: Duskull, lv 28 |
| Tropius | Grass/Dragon | Tango Coast (Kustpad) 4%; Azul Strait (Zeeroute) 4%; Marea Coast (Strandroute) 4%; Último Puerto (Vissersdorp) 10% |
| Absol | Dark/Fairy | Mirror Cave (IJsgrot) 1%; Cumbia Canyon (Kloven) 4% |
| Spheal | Ice/Water | Mirror Cave (IJsgrot) 10% |
| Sealeo | Ice/Water | Dientes Blancos (Sneeuwtoppen) 5%; Hielo Viejo (Gletsjer) 4% · evolutie: Spheal, lv 28 |
| Walrein | Ice/Water | Meltwater Cave (Gletsjergrot) 1%; Tango Coast (Kustpad) 1% · evolutie: Sealeo, lv 40 |
| Bagon | Dragon | Poncho Pass (Hoge pas) 1% |
| Shelgon | Dragon | Mesa Perdida (Tafelberg) 4%; Inti Trail 3 (Inkapad) 1% · evolutie: Bagon, lv 30 |
| Salamence | Dragon/Flying | evolutie: Shelgon, lv 50 |
| Beldum | Steel/Cosmic | The Stargazer (Kratergrot) 1% |
| Metang | Steel/Cosmic | Luna Seca (Kratervallei) 1%; Outer Sielo (Ruimte) 1% · evolutie: Beldum, lv 20 |
| Metagross | Steel/Cosmic | evolutie: Metang, lv 45 |
| Deoxys | Psychic/Cosmic | apart: legendaries |
| Bidoof | Normal | Alto Bay (Hoog meer) 10% |
| Bibarel | Normal/Water | Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Bidoof, lv 15 |
| Kricketot | Bug | Nevado Pass (Bergroute) 10% |
| Kricketune | Bug | Hormiga Fields (Krimpwereld) 10% · evolutie: Kricketot, lv 18 |
| Budew | Grass/Poison | Orilla Walk (Meerroute) 10% |
| Roserade | Grass/Poison | Shady Woods (Nevelwoud) 4%; Liana Drop 2 (Jungle-afdaling) 1% · evolutie: Roselia, lv 32 |
| Combee | Bug/Flying | Chocolago (Meren) 10% |
| Vespiquen | Bug/Flying | evolutie: Combee, lv 21, alleen vrouwelijk |
| Buizel | Water | Alto Bay (Hoog meer) 4%; Alto Bay (Hoog meer) 4% (surfen); Orilla Walk (Meerroute) 4% (surfen) |
| Floatzel | Water | Chocolago (Meren) 1% (surfen); Shady Woods (Nevelwoud) 4% (surfen); Temple of Change (Psychic tempel) 4% (surfen); Canopia (Kruinwoud) 5% (surfen) · evolutie: Buizel, lv 26 |
| Ambipom | Normal | evolutie: Aipom, level-up, kent Double Hit |
| Mismagius | Ghost | evolutie: Misdreavus, Dusk Stone |
| Stunky | Poison/Dark | Riel Road (Spoorroute) 20%; Station Unknown (Schroothoop) 10% |
| Skuntank | Poison/Dark | Midnight Line (Spooktunnel) 20% · evolutie: Stunky, lv 28 |
| Bronzor | Steel/Psychic | Poncho Pass (Hoge pas) 10%; Inti Trail 3 (Inkapad) 10% |
| Bronzong | Steel/Psychic | Temple of Change (Psychic tempel) 10%; Inti Trail 2 (Inkapad) 20%; Silent Ruins (Verlaten ruïnes) 10% · evolutie: Bronzor, lv 30 |
| Mime Jr. | Psychic/Fairy | Cueva Club (Discogrot) 10%; Gnometopia (Fairy wereld) 10%; Temple of Change (Psychic tempel) 10% |
| Happiny | Normal | Orilla Walk (Meerroute) 1% |
| Chatot | Normal/Flying | Marea Coast (Strandroute) 10%; Canopia (Kruinwoud) 5%; Liana Drop 4 (Jungle-afdaling) 5% |
| Spiritomb | Ghost/Dark | Midnight Line (Spooktunnel) 1%; Silent Ruins (Verlaten ruïnes) 1% |
| Gible | Dragon/Ground | Dulce Dunes (Woestijnroute) 1% |
| Gabite | Dragon/Ground | Pincho Road (Cactuswoestijn) 1% · evolutie: Gible, lv 24 |
| Garchomp | Dragon/Ground | evolutie: Gabite, lv 48 |
| Munchlax | Normal | Orilla Walk (Meerroute) 4% |
| Hippopotas | Ground | Dulce Dunes (Woestijnroute) 20% |
| Hippowdon | Ground | Pincho Road (Cactuswoestijn) 20% · evolutie: Hippopotas, lv 34 |
| Skorupi | Poison/Bug | Luna Seca (Kratervallei) 20%; Dulce Dunes (Woestijnroute) 10% |
| Drapion | Poison/Dark | evolutie: Skorupi, lv 40 |
| Croagunk | Poison/Fighting | Marea Coast (Strandroute) 10% |
| Toxicroak | Poison/Fighting | Blackout Bog (Onweersmoeras) 4%; Igapó Forest (Verdronken woud) 5% · evolutie: Croagunk, lv 31 |
| Mantyke | Water/Flying | Azul Strait (Zeeroute) 5% (surfen); Islas Curiosas (Galápagos) 40% (Super Rod); Islas Curiosas (Galápagos) 5% (surfen) |
| Snover | Grass/Ice | Mirror Cave (IJsgrot) 20%; Meltwater Cave (Gletsjergrot) 20% |
| Abomasnow | Grass/Ice | Dientes Blancos (Sneeuwtoppen) 10%; Hielo Viejo (Gletsjer) 10%; Liana Drop 1 (Jungle-afdaling) 10% · evolutie: Snover, lv 31 |
| Weavile | Dark/Ice | evolutie: Sneasel, level-up, ’s nachts, met Razor Claw of Sneasel, Razor Claw, ’s nachts |
| Magnezone | Electric/Steel | evolutie: Magneton, Thunder Stone |
| Tangrowth | Grass | evolutie: Tangela, level-up, kent Ancient Power |
| Yanmega | Bug/Flying | evolutie: Yanma, level-up, kent Ancient Power |
| Leafeon | Grass | evolutie: Eevee, Leaf Stone |
| Glaceon | Ice | evolutie: Eevee, Ice Stone |
| Gliscor | Ground/Flying | evolutie: Gligar, level-up, ’s nachts, met Razor Fang of Gligar, Razor Fang, ’s nachts |
| Mamoswine | Ice/Ground | evolutie: Piloswine, level-up, kent Ancient Power |
| Porygon-Z | Electric/Ghost | evolutie: Porygon2, Dubious Disc |
| Probopass | Rock/Electric | Islas Curiosas (Galápagos) 10% · evolutie: Nosepass, lv 30 |
| Dusknoir | Ghost/Dark | evolutie: Dusclops, Reaper Cloth |
| Rotom | Electric/Ghost | Riel Road (Spoorroute) 1%; Station Unknown (Schroothoop) 1%; Wolken 3 (donderwolken) 4%; Placeholder Town (Glitch city) 1% |
| Arceus | Normal | apart: legendaries |
| Purrloin | Dark | Station Unknown (Schroothoop) 20%; Riel Road (Spoorroute) 10% |
| Liepard | Dark | Shady Woods (Nevelwoud) 20%; Liana Drop 2 (Jungle-afdaling) 20% · evolutie: Purrloin, lv 20 |
| Drilbur | Ground | Rusty Rails (Spoortunnel) 5%; Geyser Grotto (Lagunegrot) 10% |
| Excadrill | Ground/Steel | Liana Drop 1 (Jungle-afdaling) 20%; Inti Trail 3 (Inkapad) 10% · evolutie: Drilbur, lv 31 |
| Timburr | Fighting | Rusty Rails (Spoortunnel) 20% |
| Gurdurr | Fighting | Cumbia Canyon (Kloven) 20% · evolutie: Timburr, lv 25 |
| Conkeldurr | Fighting | Yerba Road (Watervalroute) 4% · evolutie: Gurdurr, lv 37 |
| Tympole | Water | Alto Bay (Hoog meer) 30% (Old Rod); Alto Bay (Hoog meer) 10%; Mesa Perdida (Tafelberg) 70% (Old Rod); Liana Drop 4 (Jungle-afdaling) 60% (Good Rod); en 1 meer |
| Palpitoad | Water/Ground | Orilla Walk (Meerroute) 30% (surfen); Orilla Walk (Meerroute) 30% (Old Rod); Malbeca (Wijnvallei) 70% (Old Rod); Chocolago (Meren) 30% (Old Rod) · evolutie: Tympole, lv 25 |
| Seismitoad | Water/Ground | Temple of Change (Psychic tempel) 15% (Super Rod); Blackout Bog (Onweersmoeras) 4% (Super Rod); Gnometopia (Fairy wereld) 4% (Super Rod); Shady Woods (Nevelwoud) 4% (Super Rod); en 2 meer · evolutie: Palpitoad, lv 36 |
| Venipede | Bug/Poison | Hormiga Fields (Krimpwereld) 10% |
| Whirlipede | Bug/Poison | Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Venipede, lv 22 |
| Scolipede | Bug/Poison | Astrazonas (Diepe jungle) 4%; Canopia (Kruinwoud) 4%; Liana Drop 3 (Jungle-afdaling) 4% · evolutie: Whirlipede, lv 30 |
| Basculin (Red Striped) | Water | Chocolago (Meren) 60% (Good Rod); Garganta Falls (Waterval) 30% (Old Rod); Yerba Road (Watervalroute) 30% (Old Rod); Shady Woods (Nevelwoud) 70% (Old Rod); en 5 meer |
| Sandile | Ground/Dark | Luna Seca (Kratervallei) 20% |
| Krokorok | Ground/Dark | Pincho Road (Cactuswoestijn) 10% · evolutie: Sandile, lv 24 |
| Krookodile | Ground/Dark | evolutie: Krokorok, lv 35 |
| Maractus | Grass | Dulce Dunes (Woestijnroute) 1% |
| Scraggy | Dark/Fighting | Riel Road (Spoorroute) 5%; Station Unknown (Schroothoop) 5% |
| Scrafty | Dark/Fighting | Yerba Road (Watervalroute) 10% · evolutie: Scraggy, lv 31 |
| Sigilyph | Cosmic/Flying | Dulce Dunes (Woestijnroute) 10%; Inti Trail 2 (Inkapad) 10% |
| Yamask | Ghost | Dulce Dunes (Woestijnroute) 10% |
| Cofagrigus | Ghost | Temple of Change (Psychic tempel) 5%; Silent Ruins (Verlaten ruïnes) 10%; Inti Trail 2 (Inkapad) 5% · evolutie: Yamask, lv 27 |
| Trubbish | Poison | Station Unknown (Schroothoop) 10% |
| Garbodor | Poison | Yerba Road (Watervalroute) 20% · evolutie: Trubbish, lv 28 |
| Zorua | Dark | Chocolago (Meren) 1%; Inti Trail 1 (Inkapad) 1% |
| Zoroark | Dark | Buenas Tazas (Koffiedorp) 1%; Kruinwoud, in de kruinen 4% · evolutie: Zorua, lv 30 |
| Minccino | Normal | Altiplano Trail (Hoogvlakte) 10%; Terrazul (Kloofdorp) 20% |
| Cinccino | Normal | evolutie: Minccino, Shiny Stone |
| Ducklett | Water/Flying | Alto Bay (Hoog meer) 60% (surfen); Alto Bay (Hoog meer) 10%; Mercanoa (Rivierdorp) 60% (surfen) |
| Swanna | Water/Flying | Orilla Walk (Meerroute) 60% (surfen); Shady Woods (Nevelwoud) 60% (surfen); Temple of Change (Psychic tempel) 60% (surfen); Mesa Perdida (Tafelberg) 5% (surfen) · evolutie: Ducklett, lv 27 |
| Deerling | Normal/Grass | Poncho Pass (Hoge pas) 10%; Chocolago (Meren) 10%; Malbeca (Wijnvallei) 10%; Buenas Tazas (Koffiedorp) 20%; en 1 meer |
| Sawsbuck | Normal/Grass | Hielo Viejo (Gletsjer) 10%; Dientes Blancos (Sneeuwtoppen) 5%; Meltwater Cave (Gletsjergrot) 5%; Shady Woods (Nevelwoud) 10%; en 2 meer · evolutie: Deerling, lv 26 |
| Emolga | Electric/Flying | Chocolago (Meren) 4%; Wolken 3 (donderwolken) 10%; Cloud Concourse 2 (Wolken) 5%; Shady Woods (Nevelwoud) 10%; en 1 meer |
| Foongus | Grass/Poison | Hormiga Fields (Krimpwereld) 10% |
| Amoonguss | Grass/Poison | Astrazonas (Diepe jungle) 20%; Shroomville (Zwammenrijk) 20% · evolutie: Foongus, lv 30 |
| Frillish | Water/Ghost | Azul Strait (Zeeroute) 4% (surfen) |
| Jellicent | Water/Ghost | Onderwater 4% (surfen) · evolutie: Frillish, lv 28 |
| Alomomola | Water | Azul Strait (Zeeroute) 1% (surfen); Islas Curiosas (Galápagos) 4% (Super Rod); Islas Curiosas (Galápagos) 1% (surfen) |
| Joltik | Bug/Electric | Garganta Falls (Waterval) 5% |
| Galvantula | Bug/Electric | Hormiga Fields (Krimpwereld) 4%; Liana Drop 3 (Jungle-afdaling) 5%; Liana Drop 4 (Jungle-afdaling) 4% · evolutie: Joltik, lv 28 |
| Ferroseed | Grass/Steel | Cumbia Canyon (Kloven) 10%; Inti Trail 1 (Inkapad) 10% |
| Ferrothorn | Grass/Steel | Shady Woods (Nevelwoud) 5%; Kruinwoud, in de kruinen 5%; Liana Drop 2 (Jungle-afdaling) 5% · evolutie: Ferroseed, lv 30 |
| Tynamo | Electric | Garganta Falls (Waterval) 40% (Super Rod); Garganta Falls (Waterval) 1% (surfen); Blackout Bog (Onweersmoeras) 40% (Super Rod); Blackout Bog (Onweersmoeras) 5% (surfen); en 2 meer |
| Eelektrik | Electric | Yerba Road (Watervalroute) 15% (Super Rod); Blackout Bog (Onweersmoeras) 15% (Super Rod); Corriente Walk (Rivierroute) 40% (Super Rod); Canopia (Kruinwoud) 15% (Super Rod); en 3 meer · evolutie: Tynamo, lv 24 |
| Eelektross | Electric | evolutie: Eelektrik, Thunder Stone |
| Elgyem | Cosmic | Luna Seca (Kratervallei) 10%; Outer Sielo (Ruimte) 20% |
| Beheeyem | Cosmic | Temple of Change (Psychic tempel) 10%; Outer Sielo (Ruimte) 10% · evolutie: Elgyem, lv 25 |
| Litwick | Ghost/Fire | Painted Mountains (Kleurenberg) 5%; Inti Trail 2 (Inkapad) 10% |
| Lampent | Ghost/Fire | Midnight Line (Spooktunnel) 4%; Shroomville (Zwammenrijk) 5% · evolutie: Litwick, lv 30 |
| Chandelure | Ghost/Fire | evolutie: Lampent, Dusk Stone |
| Cryogonal | Ice | Nevado Pass (Bergroute) 1%; Hielo Viejo (Gletsjer) 4%; Meltwater Cave (Gletsjergrot) 4% |
| Stunfisk | Ground/Electric | Chocolago (Meren) 5% (surfen); Hormiga Fields (Krimpwereld) 20% (Good Rod); Blackout Bog (Onweersmoeras) 60% (Good Rod); Blackout Bog (Onweersmoeras) 30% (surfen); en 5 meer |
| Golett | Ground/Ghost | Painted Mountains (Kleurenberg) 5%; Inti Trail 2 (Inkapad) 10%; Silent Ruins (Verlaten ruïnes) 10% |
| Golurk | Ground/Ghost | Temple of Change (Psychic tempel) 10% · evolutie: Golett, lv 38 |
| Pawniard | Dark/Steel | Riel Road (Spoorroute) 10% |
| Bisharp | Dark/Steel | Yerba Road (Watervalroute) 5% · evolutie: Pawniard, lv 34 |
| Bouffalant | Normal | Malbeca (Wijnvallei) 10%; Blackout Bog (Onweersmoeras) 10%; Igapó Forest (Verdronken woud) 10% |
| Rufflet | Normal/Flying | Poncho Pass (Hoge pas) 5% |
| Rufflet (regional) | Flying | Nevado Pass (Bergroute) 4% |
| Braviary | Normal/Flying | Cumbia Canyon (Kloven) 5%; Inti Trail 3 (Inkapad) 5% · evolutie: Rufflet, lv 34 |
| Heatmor | Fire | Malbeca (Wijnvallei) 4%; Canopia (Kruinwoud) 10%; Liana Drop 3 (Jungle-afdaling) 10% |
| Durant | Bug/Steel | Pincho Road (Cactuswoestijn) 10%; Astrazonas (Diepe jungle) 10%; Liana Drop 3 (Jungle-afdaling) 5% |
| Deino | Dark/Dragon | Poncho Pass (Hoge pas) 1%; Inti Trail 1 (Inkapad) 1% |
| Zweilous | Dark/Dragon | Shady Woods (Nevelwoud) 1%; Kruinwoud, in de kruinen 1%; Liana Drop 2 (Jungle-afdaling) 1% · evolutie: Deino, lv 32 |
| Hydreigon | Dark/Dragon | evolutie: Zweilous, lv 64 |
| Larvesta | Bug/Fire | Pincho Road (Cactuswoestijn) 4%; Islas Curiosas (Galápagos) 4% |
| Volcarona | Bug/Fire | evolutie: Larvesta, lv 59 |
| Scatterbug | Bug | Chocolago (Meren) 5% |
| Spewpa | Bug | evolutie: Scatterbug, lv 9 |
| Vivillon | Bug/Flying | evolutie: Spewpa, lv 12 |
| Flabébé (Red) | Fairy | Malbeca (Wijnvallei) 10% |
| Floette (Red) | Fairy | Gnometopia (Fairy wereld) 20% · evolutie: Flabébé (Red), lv 19 |
| Florges (Red) | Fairy | evolutie: Floette (Red), Shiny Stone |
| Inkay | Dark/Psychic | Azul Strait (Zeeroute) 30% (surfen) |
| Malamar | Dark/Psychic | Azul Strait (Zeeroute) 15% (Super Rod); Onderwater 5% (surfen) · evolutie: Inkay, lv 30 |
| Skrelp | Poison/Water | Onderwater 30% (surfen) |
| Dragalge | Poison/Dragon | Marea Coast (Strandroute) 1% (surfen); Último Puerto (Vissersdorp) 40% (Super Rod) · evolutie: Skrelp, lv 36 |
| Clauncher | Water | Tango Coast (Kustpad) 5% (surfen) |
| Clawitzer | Water | Marea Coast (Strandroute) 4% (surfen); Último Puerto (Vissersdorp) 4% (surfen); Último Puerto (Vissersdorp) 4% (Super Rod) · evolutie: Clauncher, lv 31 |
| Sylveon | Fairy | evolutie: Eevee, level-up, kent een Fairy-move |
| Carbink | Rock/Fairy | Geyser Grotto (Lagunegrot) 5% |
| Goomy | Dragon | Blackout Bog (Onweersmoeras) 4% |
| Sliggoo | Dragon | Igapó Forest (Verdronken woud) 1%; Mesa Perdida (Tafelberg) 1% · evolutie: Goomy, lv 40 |
| Goodra | Dragon | evolutie: Sliggoo, lv 50, bij Rain of Sliggoo, lv 50, bij Fog |
| Phantump | Ghost/Grass | Midnight Line (Spooktunnel) 5%; Inti Trail 1 (Inkapad) 5% |
| Trevenant | Ghost/Grass | Buenas Tazas (Koffiedorp) 5%; Shady Woods (Nevelwoud) 4% · evolutie: Phantump, lv 30 |
| Bergmite | Ice | Mirror Cave (IJsgrot) 10%; Dientes Blancos (Sneeuwtoppen) 10% |
| Avalugg | Ice | Meltwater Cave (Gletsjergrot) 10%; Hielo Viejo (Gletsjer) 5% · evolutie: Bergmite, lv 37 |
| Pikipek | Normal/Flying | Garganta Falls (Waterval) 20% |
| Trumbeak | Normal/Flying | Inti Trail 1 (Inkapad) 10% · evolutie: Pikipek, lv 14 |
| Toucannon | Normal/Flying | Corriente Walk (Rivierroute) 5%; Liana Drop 3 (Jungle-afdaling) 4%; Liana Drop 4 (Jungle-afdaling) 1% · evolutie: Trumbeak, lv 28 |
| Grubbin | Bug | Garganta Falls (Waterval) 10% |
| Charjabug | Bug/Electric | Canopia (Kruinwoud) 20%; Liana Drop 4 (Jungle-afdaling) 20%; Liana Drop 3 (Jungle-afdaling) 10% · evolutie: Grubbin, lv 20 |
| Vikavolt | Bug/Electric | Wolken 3 (donderwolken) 4% · evolutie: Charjabug, Thunder Stone |
| Oricorio (Baile) | Fire/Flying | Cueva Club (Discogrot) 20% |
| Mareanie | Poison/Water | Tango Coast (Kustpad) 5%; Último Puerto (Vissersdorp) 4% |
| Toxapex | Poison/Water | Hielo Viejo (Gletsjer) 5% (surfen); Hielo Viejo (Gletsjer) 1% (Super Rod); Marea Coast (Strandroute) 40% (Super Rod) · evolutie: Mareanie, lv 33 |
| Mudbray | Ground | Altiplano Trail (Hoogvlakte) 20%; Poncho Pass (Hoge pas) 20% |
| Mudsdale | Ground | Terrazul (Kloofdorp) 1%; Inti Trail 3 (Inkapad) 20% · evolutie: Mudbray, lv 30 |
| Dewpider | Water/Bug | Chocolago (Meren) 4% (surfen); Garganta Falls (Waterval) 5% (surfen); Igapó Forest (Verdronken woud) 5% (surfen) |
| Araquanid | Water/Bug | Shady Woods (Nevelwoud) 5% (surfen); Blackout Bog (Onweersmoeras) 1% (surfen); Mercanoa (Rivierdorp) 4% (surfen); Mesa Perdida (Tafelberg) 4% (surfen) · evolutie: Dewpider, lv 22 |
| Morelull | Grass/Fairy | Hormiga Fields (Krimpwereld) 20% |
| Shiinotic | Grass/Fairy | Gnometopia (Fairy wereld) 20%; Shroomville (Zwammenrijk) 10% · evolutie: Morelull, lv 24 |
| Salandit | Poison/Fire | Geyser Grotto (Lagunegrot) 10%; Rocoto Road (Laguneroute) 5% |
| Salazzle | Poison/Fire | Islas Curiosas (Galápagos) 5% · evolutie: Salandit, lv 33, alleen vrouwelijk |
| Stufful | Normal/Fighting | Chocolago (Meren) 4% |
| Bewear | Normal/Fighting | Gnometopia (Fairy wereld) 10% · evolutie: Stufful, lv 27 |
| Wimpod | Bug/Water | Tango Coast (Kustpad) 10% |
| Golisopod | Bug/Water | Hielo Viejo (Gletsjer) 4% (surfen); Azul Strait (Zeeroute) 1%; Último Puerto (Vissersdorp) 1% · evolutie: Wimpod, lv 30 |
| Sandygast | Ghost/Ground | Tango Coast (Kustpad) 4% |
| Palossand | Ghost/Ground | Azul Strait (Zeeroute) 1%; Marea Coast (Strandroute) 1%; Último Puerto (Vissersdorp) 1% · evolutie: Sandygast, lv 30 |
| Minior (Meteor Red) | Cosmic/Flying | The Stargazer (Kratergrot) 1%; Cloud Concourse (Wolken) 4%; Cloud Concourse 2 (Wolken) 1%; Outer Sielo (Ruimte) 5% |
| Turtonator | Fire/Dragon | Islas Curiosas (Galápagos) 1% |
| Mimikyu | Ghost/Fairy | Midnight Line (Spooktunnel) 1%; Shroomville (Zwammenrijk) 4% |
| Dhelmise | Ghost/Grass | Tango Coast (Kustpad) 1% (surfen); Último Puerto (Vissersdorp) 1% (surfen) |
| Blipbug | Bug | Nevado Pass (Bergroute) 4% |
| Dottler | Bug/Cosmic | Luna Seca (Kratervallei) 4% · evolutie: Blipbug, lv 10 |
| Orbeetle | Bug/Cosmic | Alto Bay (Hoog meer) 1%; Terrazul (Kloofdorp) 1% · evolutie: Dottler, lv 30 |
| Nickit | Dark | Altiplano Trail (Hoogvlakte) 10% |
| Thievul | Dark | Alto Bay (Hoog meer) 10%; Terrazul (Kloofdorp) 5% · evolutie: Nickit, lv 18 |
| Wooloo | Normal | Nevado Pass (Bergroute) 20% |
| Dubwool | Normal | Terrazul (Kloofdorp) 5% · evolutie: Wooloo, lv 24 |
| Chewtle | Water | Chocolago (Meren) 30% (surfen); Temple of Change (Psychic tempel) 5% (surfen) |
| Drednaw | Water/Rock | Blackout Bog (Onweersmoeras) 4% (surfen); Canopia (Kruinwoud) 30% (surfen); Corriente Walk (Rivierroute) 4% (surfen); Igapó Forest (Verdronken woud) 4% (surfen) · evolutie: Chewtle, lv 22 |
| Rolycoly | Rock | Rusty Rails (Spoortunnel) 10%; Geyser Grotto (Lagunegrot) 20% |
| Carkol | Rock/Fire | The Stargazer (Kratergrot) 10% · evolutie: Rolycoly, lv 18 |
| Coalossal | Rock/Fire | Islas Curiosas (Galápagos) 4% · evolutie: Carkol, lv 34 |
| Silicobra | Ground | Dulce Dunes (Woestijnroute) 5% |
| Silicobra (regional) | Ground/Electric | Locro Lagoon (Rode lagune) 10%; Rocoto Road (Laguneroute) 10% |
| Sandaconda | Ground | Pincho Road (Cactuswoestijn) 5% · evolutie: Silicobra, lv 32 |
| Cramorant | Flying/Water | Tango Coast (Kustpad) 1%; Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 4%; Último Puerto (Vissersdorp) 5% |
| Arrokuda | Water | Tango Coast (Kustpad) 30% (Old Rod) |
| Barraskewda | Water | Azul Strait (Zeeroute) 70% (Old Rod); Último Puerto (Vissersdorp) 70% (Old Rod) · evolutie: Arrokuda, lv 26 |
| Toxel | Electric/Poison | Riel Road (Spoorroute) 1% |
| Toxtricity (Amped) | Electric/Poison | Blackout Bog (Onweersmoeras) 1%; Igapó Forest (Verdronken woud) 1% · evolutie: Toxel, lv 30, naar nature |
| Sizzlipede | Fire/Bug | Rocoto Road (Laguneroute) 5%; Dulce Dunes (Woestijnroute) 4% |
| Centiskorch | Fire/Bug | Pincho Road (Cactuswoestijn) 5%; Islas Curiosas (Galápagos) 5% · evolutie: Sizzlipede, lv 28 |
| Impidimp | Dark/Fairy | Chocolago (Meren) 5% |
| Morgrem | Dark/Fairy | evolutie: Impidimp, lv 32 |
| Grimmsnarl | Dark/Fairy | Gnometopia (Fairy wereld) 1% · evolutie: Morgrem, lv 42 |
| Perrserker | Steel | Yerba Road (Watervalroute) 4% · evolutie: Meowth (Galar), lv 28 |
| Cursola | Ghost | Shroomville (Zwammenrijk) 4% · evolutie: Corsola (Galar), lv 38 |
| Mr. Rime | Ice/Psychic | evolutie: Mr. Mime (Galar), lv 42 |
| Pincurchin | Electric | Tango Coast (Kustpad) 1% (Super Rod); Marea Coast (Strandroute) 20% (Good Rod); Marea Coast (Strandroute) 5% (surfen) |
| Pincurchin (regional) | Poison/Rock | Hielo Viejo (Gletsjer) 40% (Super Rod); Tango Coast (Kustpad) 20% (Good Rod); Último Puerto (Vissersdorp) 30% (surfen) |
| Snom | Ice/Bug | Mirror Cave (IJsgrot) 20% |
| Frosmoth | Ice/Bug | Poncho Pass (Hoge pas) 20%; Meltwater Cave (Gletsjergrot) 20%; Liana Drop 1 (Jungle-afdaling) 10% · evolutie: Snom, lv 25 |
| Eiscue | Ice | Dientes Blancos (Sneeuwtoppen) 10%; Hielo Viejo (Gletsjer) 10%; Meltwater Cave (Gletsjergrot) 10% |
| Dreepy | Dragon/Ghost | Painted Mountains (Kleurenberg) 1% |
| Drakloak | Dragon/Ghost | Cloud Concourse (Wolken) 1%; Cloud Concourse 2 (Wolken) 1%; Wolken 3 (donderwolken) 1%; Shroomville (Zwammenrijk) 1% · evolutie: Dreepy, lv 30 |
| Dragapult | Dragon/Ghost | evolutie: Drakloak, lv 60 |
| Zarude | Dark/Grass | apart: legendaries |
| Kleavor | Bug/Rock | evolutie: Scyther, Black Augurite |
| Ursaluna | Ground/Normal | evolutie: Ursaring, Moon Stone |
| Basculegion (M) | Water/Ghost | evolutie: Basculin (White Striped), level-up, na 294 recoilschade, alleen mannelijk |
| Quaxly | Water | Alto Bay (Hoog meer) 1%; Canopia (Kruinwoud) 1% (surfen) |
| Quaxwell | Water | Alto Bay (Hoog meer) 1% (surfen); Orilla Walk (Meerroute) 1% (surfen) · evolutie: Quaxly, lv 16 |
| Quaquaval | Water/Fighting | Shady Woods (Nevelwoud) 1% (surfen); Mercanoa (Rivierdorp) 1% (surfen); Mesa Perdida (Tafelberg) 1% (surfen) · evolutie: Quaxwell, lv 36 |
| Squawkabilly (Green) | Normal/Flying | Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 10%; Corriente Walk (Rivierroute) 10% |
| Nacli | Rock | Locro Lagoon (Rode lagune) 20%; Rocoto Road (Laguneroute) 20% |
| Naclstack | Rock | The Stargazer (Kratergrot) 20% · evolutie: Nacli, lv 24 |
| Garganacl | Rock | evolutie: Naclstack, lv 38 |
| Charcadet | Fire | Geyser Grotto (Lagunegrot) 1%; Locro Lagoon (Rode lagune) 1%; Rocoto Road (Laguneroute) 1% |
| Armarouge | Fire/Psychic | evolutie: Charcadet, Fire Stone |
| Ceruledge | Fire/Ghost | evolutie: Charcadet, Dusk Stone |
| Wattrel | Electric/Flying | Tango Coast (Kustpad) 10%; Islas Curiosas (Galápagos) 20% |
| Kilowattrel | Electric/Flying | Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 10%; Wolken 3 (donderwolken) 10%; Cloud Concourse 2 (Wolken) 4%; en 1 meer · evolutie: Wattrel, lv 25 |
| Bramblin | Grass/Ghost | Dulce Dunes (Woestijnroute) 5%; Pincho Road (Cactuswoestijn) 10% |
| Brambleghast | Grass/Ghost | evolutie: Bramblin, level-up, na 1000 stappen |
| Capsakid | Grass | Dulce Dunes (Woestijnroute) 4%; Buenas Tazas (Koffiedorp) 10%; Shady Woods (Nevelwoud) 5% |
| Scovillain | Grass/Fire | evolutie: Capsakid, Fire Stone |
| Tinkatink | Fairy/Steel | Riel Road (Spoorroute) 4%; Station Unknown (Schroothoop) 1% |
| Tinkatuff | Fairy/Steel | evolutie: Tinkatink, lv 24 |
| Tinkaton | Fairy/Steel | Gnometopia (Fairy wereld) 1% · evolutie: Tinkatuff, lv 38 |
| Bombirdier | Flying/Dark | Blackout Bog (Onweersmoeras) 10%; Islas Curiosas (Galápagos) 10%; Igapó Forest (Verdronken woud) 20% |
| Finizen | Water | Tango Coast (Kustpad) 4% (surfen) |
| Palafin | Water | Islas Curiosas (Galápagos) 4% (surfen) · evolutie: Finizen, lv 38 |
| Orthworm | Steel | Geyser Grotto (Lagunegrot) 4% |
| Glimmet | Rock/Poison | Cumbia Canyon (Kloven) 10% |
| Glimmora | Rock/Poison | Mesa Perdida (Tafelberg) 5% · evolutie: Glimmet, lv 35 |
| Flamigo | Flying/Fighting | Locro Lagoon (Rode lagune) 10%; Rocoto Road (Laguneroute) 10% |
| Tatsugiri (Curly) | Dragon/Water | Marea Coast (Strandroute) 4% (Super Rod); Azul Strait (Zeeroute) 1% (Super Rod); Último Puerto (Vissersdorp) 1% (Super Rod) |
| Annihilape | Fighting/Ghost | evolutie: Primeape, level-up, Rage Fist 20x gebruikt |
| Kingambit | Dark/Steel | evolutie: Bisharp, lv 55 |
| Frigibax | Dragon/Ice | Mirror Cave (IJsgrot) 1%; Dientes Blancos (Sneeuwtoppen) 1% |
| Arctibax | Dragon/Ice | Hielo Viejo (Gletsjer) 1%; Meltwater Cave (Gletsjergrot) 1% · evolutie: Frigibax, lv 35 |
| Baxcalibur | Dragon/Ice | evolutie: Arctibax, lv 54 |
| Gimmighoul | Ghost | Painted Mountains (Kleurenberg) 1%; Inti Trail 2 (Inkapad) 1% |
| Gholdengo | Steel/Ghost | evolutie: Gimmighoul, lv 55 of Gimmighoul (Roaming), lv 55 |
| Poltchageist | Grass/Ghost | Malbeca (Wijnvallei) 1% |
| Sinistcha | Grass/Ghost | evolutie: Poltchageist, Unremarkable Teacup |
| Palpaca | Fighting | apart: starters |
| Llamauler | Fighting | evolutie: Palpaca, lv 16 |
| Cholucha | Fighting | evolutie: Llamauler, lv 36 |
| Bandolingo | Dark | apart: starters |
| Coathief | Dark | evolutie: Bandolingo, lv 17 |
| Vigiloot | Dark | evolutie: Coathief, lv 37 |
| Nocticue | Psychic | apart: starters |
| Moonkey | Psychic | evolutie: Nocticue, lv 16 |
| Curiqui | Psychic/Cosmic | evolutie: Moonkey, lv 34 |
| Cuyby | Normal | Altiplano Trail (Hoogvlakte) 10% |
| Cuychu | Normal | Terrazul (Kloofdorp) 10% · evolutie: Cuyby, lv 20 |
| Tillegs | Bug | Altiplano Trail (Hoogvlakte) 5% |
| Harvestilt | Bug/Ground | Terrazul (Kloofdorp) 10% · evolutie: Tillegs, lv 22 |
| Kiskiddo | Normal/Flying | Altiplano Trail (Hoogvlakte) 20% |
| Princadee | Fire/Flying | Terrazul (Kloofdorp) 10% · evolutie: Kiskiddo, lv 18 |
| Sunperor | Fire/Psychic | evolutie: Princadee, level-up, kent Crown Flare |
| Zapacha | Electric | Altiplano Trail (Hoogvlakte) 4%; Terrazul (Kloofdorp) 4% |
| Hummlet | Flying | Nevado Pass (Bergroute) 5% |
| Soulibri | Ghost/Flying | Buenas Tazas (Koffiedorp) 4%; Kruinwoud, in de kruinen 5%; Inti Trail 1 (Inkapad) 4% · evolutie: Hummlet, lv 26, ’s nachts |
| Picapau | Electric/Flying | Garganta Falls (Waterval) 10%; Wolken 3 (donderwolken) 5%; Liana Drop 4 (Jungle-afdaling) 10%; Astrazonas (Diepe jungle) 5% |
| Picaraio | Electric/Flying | evolutie: Picapau, Thunder Stone |
| Pupoodle | Bug/Normal | Orilla Walk (Meerroute) 5% |
| Purrpillar | Bug/Fairy | Buenas Tazas (Koffiedorp) 1%; Liana Drop 2 (Jungle-afdaling) 5%; Mesa Perdida (Tafelberg) 4% · evolutie: Pupoodle, lv 18 |
| Lanymph | Bug/Fairy | apart: evolutie op een plek, nog niet in de code |
| Bootoo | Ghost/Normal | Garganta Falls (Waterval) 4%; Astrazonas (Diepe jungle) 4%; Corriente Walk (Rivierroute) 4% |
| Globsnail | Ice | Mirror Cave (IJsgrot) 4% |
| Clionice | Ice | Hielo Viejo (Gletsjer) 10%; Dientes Blancos (Sneeuwtoppen) 4% · evolutie: Globsnail, lv 24 |
| Cryomet | Ice/Cosmic | evolutie: Clionice, lv 44 |
| Chiselcub | Rock | Painted Mountains (Kleurenberg) 10%; Poncho Pass (Hoge pas) 5% |
| Mosaguar | Rock | Cumbia Canyon (Kloven) 5%; Inti Trail 3 (Inkapad) 4% · evolutie: Chiselcub, lv 30 |
| Gumfish | Water | Rocoto Road (Laguneroute) 41% (Super Rod); Locro Lagoon (Rode lagune) 40% (Super Rod); Locro Lagoon (Rode lagune) 5% (surfen); Orilla Walk (Meerroute) 15% (Super Rod); en 1 meer |
| Blobble | Water | Alto Bay (Hoog meer) 15% (Super Rod); Chocolago (Meren) 40% (Super Rod); Hormiga Fields (Krimpwereld) 40% (Super Rod); Garganta Falls (Waterval) 4% (Super Rod); en 3 meer · evolutie: Gumfish, lv 30 |
| Scrapstack | Steel | Rusty Rails (Spoortunnel) 1%; Station Unknown (Schroothoop) 10% |
| Wagogogon | Steel/Ghost | evolutie: Scrapstack, lv 15, Ghost-type in het team |
| Hexpress | Steel/Ghost | evolutie: Wagogogon, lv 50 |
| Pitaling | Grass/Dragon | Marea Coast (Strandroute) 5%; Inti Trail 1 (Inkapad) 5% |
| Pitaleap | Grass/Dragon | Buenas Tazas (Koffiedorp) 5%; Liana Drop 2 (Jungle-afdaling) 4% · evolutie: Pitaling, lv 32 |
| Pitarex | Grass/Dragon | evolutie: Pitaleap, lv 48 |
| Axolaunch | Fire/Fairy | Cueva Club (Discogrot) 1%; Cloud Concourse (Wolken) 4% |
| Pyrowyrm | Fire/Fairy | Cloud Concourse (Wolken) 1%; Wolken 3 (donderwolken) 1% · evolutie: Axolaunch, lv 35 |
| Sipmate | Grass/Water | Orilla Walk (Meerroute) 5%; trekt rond over 10 plekken |
| Rowmate | Grass/Water | Blackout Bog (Onweersmoeras) 5%; Igapó Forest (Verdronken woud) 5%; trekt rond over 10 plekken · evolutie: Sipmate, lv 26 |
| Flytron | Bug/Electric | Riel Road (Spoorroute) 10%; Placeholder Town (Glitch city) 10% |
| Buzzquito | Poison/Electric | Placeholder Town (Glitch city) 10% · evolutie: Flytron, lv 30 |
| Impyre | Fire/Dark | Geyser Grotto (Lagunegrot) 4%; Locro Lagoon (Rode lagune) 1% |
| Blasphlamous | Fire/Dark | Islas Curiosas (Galápagos) 1% · evolutie: Impyre, lv 32 |
| Gnomini | Fairy | trekt rond over 51 plekken |
| Gnomad | Fairy | trekt rond over 43 plekken · evolutie: Gnomini, lv 20 |
| Gnometrotter (Rock) | Fairy/Rock | apart: evolutie op een plek, nog niet in de code |
| Gnometrotter (Ice) | Fairy/Ice | apart: evolutie op een plek, nog niet in de code |
| Gnometrotter (Grass) | Fairy/Grass | apart: evolutie op een plek, nog niet in de code |
| Sputnot | Steel/Cosmic | Luna Seca (Kratervallei) 10%; The Stargazer (Kratergrot) 10%; Cloud Concourse (Wolken) 10%; Cloud Concourse 2 (Wolken) 10% |
| Orbiwatch | Steel/Cosmic | Cloud Concourse (Wolken) 5%; Cloud Concourse 2 (Wolken) 4%; Outer Sielo (Ruimte) 5% · evolutie: Sputnot, lv 30 |
| Cosmodome | Steel/Cosmic | evolutie: Orbiwatch, lv 55 |
| Stellet | Dragon/Cosmic | Luna Seca (Kratervallei) 1%; Outer Sielo (Ruimte) 4% |
| Supernyx | Dragon/Cosmic | Outer Sielo (Ruimte) 4% · evolutie: Stellet, lv 33 |
| Singulord | Dragon/Cosmic | evolutie: Supernyx, lv 55 |
| Capybarrel | Normal | Chocolago (Meren) 10%; Blackout Bog (Onweersmoeras) 20%; Igapó Forest (Verdronken woud) 20% |
| Capykart | Normal | evolutie: Capybarrel, level-up, kent Rollout |
| Huacasa | Ghost/Rock | apart: static |
| Hornlet | Normal | Malbeca (Wijnvallei) 20% |
| Impalar | Normal/Steel | evolutie: Hornlet, lv 18 |
| Kudoro | Normal/Steel | Pincho Road (Cactuswoestijn) 4% · evolutie: Impalar, lv 36 |
| Missingraph. | Electric | Placeholder Town (Glitch city) 5% |
| Errorlog | Electric/Bug | Placeholder Town (Glitch city) 4% · evolutie: Missingraph., lv 28 |
| Malhydra | Electric/Bug | evolutie: Errorlog, lv 40, Errorlog in het team |
| Guaraneye | Grass/Ghost | Yerba Road (Watervalroute) 10% |
| Guarangle | Grass/Ghost | Canopia (Kruinwoud) 20%; Corriente Walk (Rivierroute) 20%; Liana Drop 3 (Jungle-afdaling) 20% · evolutie: Guaraneye, lv 32 |
| Sloshie | Ice | Mirror Cave (IJsgrot) 10% |
| Saunowman | Ice/Fire | Dientes Blancos (Sneeuwtoppen) 20%; Hielo Viejo (Gletsjer) 20% · evolutie: Sloshie, lv 20 |
| Yetitowel | Ice/Fire | Meltwater Cave (Gletsjergrot) 4%; Liana Drop 1 (Jungle-afdaling) 4% · evolutie: Saunowman, lv 38 |
| Stinkling | Poison/Dark | Garganta Falls (Waterval) 5% |
| Hoatoxin | Poison/Dark | Blackout Bog (Onweersmoeras) 5%; Igapó Forest (Verdronken woud) 4% · evolutie: Stinkling, lv 32 |
| Grainglass | Ground/Psychic | Luna Seca (Kratervallei) 4% |
| Brainglass | Ground/Psychic | Pincho Road (Cactuswoestijn) 1% · evolutie: Grainglass, lv 25 |
| Mainglass | Ground/Psychic | evolutie: Brainglass, lv 45 |
| Pecklith | Rock/Fighting | apart: fossielen |
| Terroraxe | Rock/Fighting | evolutie: Pecklith, lv 35 |
| Glyptot | Rock/Normal | apart: fossielen |
| Glyptitan | Rock/Normal | evolutie: Glyptot, lv 35 |
| Hitmongroove | Fighting/Ground | evolutie: Hitmontop, lv 42 |
| Krassault | Water/Steel | evolutie: Octillery, level-up, kent Flash Cannon |
| Shuppetto | Ghost/Dark | evolutie: Banette, lv 42, Shuppet in het team |
| Skinguin | Ice/Water | evolutie: Delibird, lv 35, kent een Water-move |
| Dundragoon | Dragon/Normal | evolutie: Dunsparce, level-up, kent Dragon Rush |
| Alphyena | Dark/Fighting | evolutie: Mightyena, lv 42, alleen vrouwelijk |
| Bibuilder | Water/Fighting | evolutie: Bibarel, level-up, Beaver Dam 10x gebruikt |
| Sunova | Grass/Cosmic | evolutie: Sunflora, level-up, kent Solar Beam |
| Krickestro | Bug/Fairy | evolutie: Kricketune, lv 38 |
| Solclipse | Rock/Cosmic | evolutie: Solrock, lv 40, Lunatone in het team of Solrock, lv 40, Lunacrim in het team |
| Lunacrim | Rock/Cosmic | evolutie: Lunatone, lv 40, Solrock in het team of Lunatone, lv 40, Solclipse in het team |
| Volugo | Electric/Flying | evolutie: Emolga, lv 35, overdag |
| Batango | Electric/Flying | evolutie: Emolga, lv 35, ’s nachts |
| Ledinaut | Bug/Cosmic | evolutie: Ledian, lv 38 |
| Salticonda | Ground/Electric | evolutie: Silicobra (regional), lv 32 |
| Dustly | Cosmic/Poison | Locro Lagoon (Rode lagune) 10%; Rocoto Road (Laguneroute) 10% |
| Hauntflare | Cosmic/Poison | Outer Sielo (Ruimte) 10% · evolutie: Dustly, lv 25 |
| Gengas | Cosmic/Poison | Outer Sielo (Ruimte) 1% · evolutie: Hauntflare, lv 37 |
| Harpiary | Steel/Flying | Canopia (Kruinwoud) 5%; Corriente Walk (Rivierroute) 5%; Liana Drop 4 (Jungle-afdaling) 4% · evolutie: Rufflet (regional), lv 34 |
| Mr. Prime | Fighting/Psychic | evolutie: Mr. Mime (regional), lv 42 |
| Regiaqua | Water | apart: legendaries |
| Regicosmo | Cosmic | apart: legendaries |
| Kunturay | Fire/Flying | apart: legendaries |
| Pumakay | Grass/Psychic | apart: legendaries |
| Yakuray | Water/Ghost | apart: legendaries |
| Mamallpa | Ground/Fairy | apart: legendaries |

### Losse vormen in het wild

| Vorm | Zo krijg je hem |
|---|---|
| Oricorio (Cumbia) | Cueva Club (Discogrot) 5%; Azul Strait (Zeeroute) 5%; Último Puerto (Vissersdorp) 10% |
| Oricorio (Tango) | Cueva Club (Discogrot) 4% |
| Oricorio (Samba) | Cueva Club (Discogrot) 5%; Corriente Walk (Rivierroute) 10% |
| Squawkabilly (Blue) | Marea Coast (Strandroute) 5%; Azul Strait (Zeeroute) 4%; Último Puerto (Vissersdorp) 4% |
| Squawkabilly (Yellow) | Tango Coast (Kustpad) 5%; Azul Strait (Zeeroute) 5%; Marea Coast (Strandroute) 1%; Último Puerto (Vissersdorp) 5% |
| Squawkabilly (White) | Buenas Tazas (Koffiedorp) 10%; Shady Woods (Nevelwoud) 10%; Mesa Perdida (Tafelberg) 10% |
| Poltchageist (Artisan) | Temple of Change (Psychic tempel) 1%; Inti Trail 2 (Inkapad) 1%; Silent Ruins (Verlaten ruïnes) 1% |
| Basculin (Blue Striped) | Yerba Road (Watervalroute) 40% (Super Rod); Garganta Falls (Waterval) 15% (Super Rod); Blackout Bog (Onweersmoeras) 20% (Good Rod); Corriente Walk (Rivierroute) 60% (Good Rod); en 4 meer |
| Basculin (White Striped) | Chocolago (Meren) 20% (Good Rod); Malbeca (Wijnvallei) 20% (Good Rod); Garganta Falls (Waterval) 60% (Good Rod); Hormiga Fields (Krimpwereld) 60% (Good Rod); en 6 meer |
| Tatsugiri (Droopy) | Azul Strait (Zeeroute) 4% (Super Rod); Islas Curiosas (Galápagos) 15% (Super Rod) |
| Tatsugiri (Stretchy) | Marea Coast (Strandroute) 1% (Super Rod); Islas Curiosas (Galápagos) 1% (Super Rod) |
| Gimmighoul (Roaming) | Midnight Line (Spooktunnel) 4%; Inti Trail 2 (Inkapad) 4%; Silent Ruins (Verlaten ruïnes) 4% |
| Flabébé (Yellow) | Malbeca (Wijnvallei) 5% |
| Flabébé (Orange) | Buenas Tazas (Koffiedorp) 10% |
| Flabébé (Blue) | Buenas Tazas (Koffiedorp) 10% |
| Flabébé (White) | Gnometopia (Fairy wereld) 4% |
| Oricorio (Pom Pom) | Cueva Club (Discogrot) 4% |
| Oricorio (Pau) | Cueva Club (Discogrot) 10%; Gnometopia (Fairy wereld) 10% |
| Oricorio (Sensu) | Cueva Club (Discogrot) 10%; Midnight Line (Spooktunnel) 10% |

## Levend Sielo: wie er beweegt

Bron: `trek.txt` (besluiten in `ecologie/LIJST.md`). De tabellen hierboven geven de gewone kans; dit komt eroverheen.

| Gast | Waar | Kans | Wanneer |
|---|---|---|---|
| Gnomini | Nevado Pass (Bergroute), Mirror Cave (IJsgrot), Riel Road (Spoorroute), Station Unknown (Schroothoop), Rocoto Road (Laguneroute), Locro Lagoon (Rode lagune), Geyser Grotto (Lagunegrot), Dulce Dunes (Woestijnroute) | 2% | elke dag op de helft van deze plekken |
| Gnomad | 42 plekken, van Luna Seca (Kratervallei) tot Silent Ruins (Verlaten ruïnes) | 1.5% | elke dag op de helft van deze plekken |
| Gnomini | 42 plekken, van Luna Seca (Kratervallei) tot Silent Ruins (Verlaten ruïnes) | 0.5% | elke dag op de helft van deze plekken |
| Gnomad | Gnometopia (Fairy wereld) | 12% | altijd |
| Gnomini | Gnometopia (Fairy wereld) | 8% | altijd |
| Sipmate | Alto Bay (Hoog meer), Malbeca (Wijnvallei), Chocolago (Meren), Tango Coast (Kustpad), Yerba Road (Watervalroute), Garganta Falls (Waterval), Buenas Tazas (Koffiedorp), Shady Woods (Nevelwoud), Corriente Walk (Rivierroute), Canopia (Kruinwoud) | 1.5% | elke dag op de helft van deze plekken |
| Rowmate | Alto Bay (Hoog meer), Malbeca (Wijnvallei), Chocolago (Meren), Tango Coast (Kustpad), Yerba Road (Watervalroute), Garganta Falls (Waterval), Buenas Tazas (Koffiedorp), Shady Woods (Nevelwoud), Corriente Walk (Rivierroute), Canopia (Kruinwoud) | 1.5% | elke dag op de helft van deze plekken |
| Tyrogue | Poncho Pass (Hoge pas), Painted Mountains (Kleurenberg), Cumbia Canyon (Kloven), Meltwater Cave (Gletsjergrot), Temple of Change (Psychic tempel), Silent Ruins (Verlaten ruïnes) | 2% | elke dag op de helft van deze plekken |
| Quagsire | Orilla Walk (Meerroute), Malbeca (Wijnvallei) | 5% | bij regen |
| Goomy | Chocolago (Meren), Garganta Falls (Waterval) | 3% | bij regen |
| Croagunk | Garganta Falls (Waterval), Corriente Walk (Rivierroute) | 4% | bij regen |
| Picapau | Blackout Bog (Onweersmoeras) | 5% | bij onweer |
| Emolga | Garganta Falls (Waterval), Astrazonas (Diepe jungle) | 3% | bij onweer |
| Misdreavus | Shady Woods (Nevelwoud), Buenas Tazas (Koffiedorp) | 3% | bij mist |
| Phantump | Mesa Perdida (Tafelberg) | 3% | bij mist |
| Dustly | Dulce Dunes (Woestijnroute), Luna Seca (Kratervallei) | 4% | bij zandstorm |
| Grainglass | Dulce Dunes (Woestijnroute), Pincho Road (Cactuswoestijn) | 2% | bij zandstorm |
| Snover | Nevado Pass (Bergroute), Altiplano Trail (Hoogvlakte) | 5% | bij sneeuw |
| Sneasel | Nevado Pass (Bergroute) | 3% | bij sneeuw |
| Castform | 28 plekken, van Altiplano Trail (Hoogvlakte) tot Inti Trail 3 (Inkapad) | 3% | bij slecht weer |
| Absol | 28 plekken, van Altiplano Trail (Hoogvlakte) tot Inti Trail 3 (Inkapad) | 1% | bij slecht weer |
| Flamigo | Alto Bay (Hoog meer) | 10% | winter |
| Hummlet | Orilla Walk (Meerroute) | 5% | winter |
| Taillow | Marea Coast (Strandroute) | 10% | winter |
| Ducklett | Chocolago (Meren) | 10% | winter |
| Delibird | Altiplano Trail (Hoogvlakte), Riel Road (Spoorroute) | 5% | winter |
| Snom | Nevado Pass (Bergroute) | 5% | winter |
| Sealeo | Tango Coast (Kustpad) | 5% | winter |
| Walrein | Tango Coast (Kustpad) | 4% | winter |
| Eiscue | Tango Coast (Kustpad) | 5% | winter |
| Wailmer | Tango Coast (Kustpad) | 10% | lente, winter |

| Bewoner | Waar | Lente | Zomer | Herfst | Winter |
|---|---|---|---|---|---|
| Flamigo | Rocoto Road (Laguneroute) | 100% | 100% | 100% | 33% |
| Flamigo | Locro Lagoon (Rode lagune) | 100% | 100% | 100% | 33% |
| Hummlet | Nevado Pass (Bergroute) | 100% | 100% | 100% | 33% |
| Taillow | Orilla Walk (Meerroute) | 100% | 100% | 100% | 0% |
| Ducklett | Alto Bay (Hoog meer) | 100% | 100% | 100% | 0% |
| Ducklett | Alto Bay (Hoog meer) (surfen) | 100% | 100% | 100% | 33% |
| Sealeo | Hielo Viejo (Gletsjer) | 100% | 100% | 100% | 33% |
| Sealeo | Dientes Blancos (Sneeuwtoppen) | 100% | 100% | 100% | 33% |
| Wailmer | Hielo Viejo (Gletsjer) (vissen) | 33% | 100% | 100% | 33% |
| Wailmer | Tango Coast (Kustpad) (vissen) | 100% | 33% | 33% | 100% |
| Combee | overal | 150% | 100% | 100% | 33% |
| Scatterbug | overal | 150% | 100% | 100% | 33% |
| Metapod | overal | 150% | 100% | 100% | 33% |
| Butterfree | overal | 150% | 100% | 100% | 33% |

| Buiten, niet in grotten | Overdag | ’s Nachts (20:00–6:00) |
|---|---|---|
| Hoothoot, Noctowl, Bootoo, Venonat, Venomoth, Spinarak, Ariados, Volbeat, Illumise, Cleffa, Clefairy, Shuppet, Banette, Duskull, Dusclops, Misdreavus, Purrloin, Liepard, Zorua, Zoroark | 33% | 150% |
| Taillow, Swellow, Hummlet, Doduo, Pikipek, Trumbeak, Toucannon, Caterpie, Metapod, Butterfree, Ledyba, Ledian, Yanma | 150% | 33% |
| Combee, Sunkern | 100% | 0% |

| Wisselend weer | Soort | Lente | Zomer | Herfst | Winter |
|---|---|---|---|---|---|
| Orilla Walk (Meerroute) | regen | 25% | 25% | 25% | 25% |
| Alto Bay (Hoog meer) | regen | 25% | 25% | 25% | 25% |
| Malbeca (Wijnvallei) | regen | 25% | 25% | 25% | 25% |
| Chocolago (Meren) | regen | 25% | 25% | 25% | 25% |
| Yerba Road (Watervalroute) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Garganta Falls (Waterval) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Corriente Walk (Rivierroute) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Canopia (Kruinwoud) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Kruinwoud, in de kruinen | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Igapó Forest (Verdronken woud) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Astrazonas (Diepe jungle) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Liana Drop 4 (Jungle-afdaling) | regen | 33% | 50%, helft daarvan onweer | 33% | 33% |
| Painted Mountains (Kleurenberg) | mist | 25% | 25% | 25% | 25% |
| Inti Trail 1 (Inkapad) | mist | 25% | 25% | 25% | 25% |
| Mesa Perdida (Tafelberg) | mist | 25% | 25% | 25% | 25% |
| Dulce Dunes (Woestijnroute) | zandstorm | 25% | 25% | 25% | 25% |
| Luna Seca (Kratervallei) | zandstorm | 25% | 25% | 25% | 25% |
| Pincho Road (Cactuswoestijn) | zandstorm | 25% | 25% | 25% | 25% |
| Nevado Pass (Bergroute) | sneeuw | 0% | 0% | 0% | 67% |
| Altiplano Trail (Hoogvlakte) | sneeuw | 0% | 0% | 0% | 33% |

| Bij | Gewoner of zeldzamer, waar het weer wisselt | Kans |
|---|---|---|
| regen | Lotad, Surskit, Tympole, Psyduck, Shroomish, Paras, Capybarrel | 150% |
| regen | Scatterbug, Taillow, Doduo | 33% |
| onweer | Picapau, Joltik, Tynamo | 150% |
| onweer | Pikipek, Aipom | 33% |
| mist | Shuppet, Duskull, Misdreavus, Dreepy, Phantump, Zorua | 150% |
| mist | Swablu | 33% |
| zandstorm | Hippopotas, Sandile, Gible, Silicobra, Sigilyph, Grainglass | 150% |
| zandstorm | Capsakid, Durant | 33% |
| sneeuw | Delibird, Smoochum, Cryogonal | 150% |
| sneeuw | Caterpie, Ledyba, Kricketot | 33% |

De percentages van bewoners zijn van de gewone kans: 33% = zeldzaam, 0% = weg, 150% = gewoner.

## Open voor Jordi

- **Starters:** Palpaca, Bandolingo, Nocticue.
- **Fossielen:** Pecklith, Glyptot.
- **Static:** Huacasa.
- **Legendaries:** Kunturay, Pumakay, Yakuray, Mamallpa, Regiaqua, Regicosmo, Mew, Mewtwo, Zarude, Deoxys, Arceus.
- **Evolutie op een plek, nog niet in de code:** Lanymph, Gnometrotter (Rock), Gnometrotter (Ice), Gnometrotter (Grass).
- **Twee andere starters:** nergens te krijgen na je keuze. Dat botst met "alle Pokémon zijn te krijgen".
- **Vormen zonder plek:** de andere letters van Unown, de andere Vivillon-patronen en de andere kleuren van Minior.

## Waar liggen de evolutie-items?

Voorlopige plekken (Jordi, 27 dec: "al is het tijdelijk"). Elk item ligt er één keer per genoemde plek; evolutiestenen komen later ook te koop op de bodem van La Caltura.

| Item | Voor | Plek |
|---|---|---|
| Black Augurite | Kleavor | Islas Curiosas (Galápagos) |
| Dragon Scale | Kingdra | Azul Strait (Zeeroute) |
| Dubious Disc | Porygon-Z | Placeholder Town (Glitch city) |
| Dusk Stone | Ceruledge, Chandelure, Mismagius, Ursaluna (Bloodmoon) | Midnight Line (Spooktunnel), Meltwater Cave (Gletsjergrot) |
| Fire Stone | Scovillain, Armarouge, Flareon, Vileplume (regional), Arcanine, Ninetales | Geyser Grotto (Lagunegrot), Islas Curiosas (Galápagos), Cumbia Canyon (Kloven) |
| Ice Stone | Glaceon, Mr. Mime (Galar), Poliwrath (regional) | Hielo Viejo (Gletsjer), Mirror Cave (IJsgrot), Poncho Pass (Hoge pas) |
| Kings Rock | Politoed, Slowking, Slowking (Galar) | Tango Coast (Kustpad) |
| Leaf Stone | Leafeon, Exeggutor, Vileplume, Victreebel | Copa Cabaña (Oerwouddorp), Malbeca (Wijnvallei), Canopia (Kruinwoud), Shady Woods (Nevelwoud), Switi Moksi City (Smeltkroes) |
| Masterpiece Teacup | Sinistcha (Masterpiece) | Temple of Change (Psychic tempel) |
| Metal Coat | Scizor | Rusty Rails (Spoortunnel), Station Unknown (Schroothoop) |
| Moon Stone | Clefable, Ursaluna | Gnometopia (Fairy wereld), Luna Seca (Kratervallei), Shroomville (Zwammenrijk), The Stargazer (Kratergrot), Pickup |
| Oval Stone | Chansey | Orilla Walk (Meerroute) |
| Prism Scale | Milotic | Alto Bay (Hoog meer) |
| Razor Claw | Weavile | Poncho Pass (Hoge pas) |
| Razor Fang | Gliscor | Cumbia Canyon (Kloven) |
| Reaper Cloth | Dusknoir | Midnight Line (Spooktunnel) |
| Shiny Stone | Florges (Blue), Florges (Orange), Florges (Red), Florges (White), Florges (Yellow), Cinccino, Starmie (regional) | Gnometopia (Fairy wereld), Painted Mountains (Kleurenberg) |
| Sun Stone | Bellossom, Ludicolo (regional), Sunflora | San Picante (Woestijndorp), Pickup |
| Thunder Stone | Vikavolt, Eelektross, Jolteon, Magnezone, Picaraio, Raichu, Starmie | Yerba Road (Watervalroute), Blackout Bog (Onweersmoeras), Wolken 3 (donderwolken), Rusty Rails (Spoortunnel) |
| Unremarkable Teacup | Sinistcha | Malbeca (Wijnvallei) |
| Upgrade | Porygon2 | Placeholder Town (Glitch city) |
| Water Stone | Vaporeon, Ludicolo, Poliwrath, Cloyster, Starmie | Chocolago (Meren), Garganta Falls (Waterval), Aguarriba (Watervalstad) |
