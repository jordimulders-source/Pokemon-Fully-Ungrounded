# Vindplaatsen: elke Pokémon in Sielo

> **Gemaakt door `tools/grounded/vindplaatsen/vindplaatsen.py`; niet met de hand wijzigen.** Invoer: `soorten.txt` (leefgebied, fase en kans per soort) en `plekken.txt` (één regel per plek) in die map.

**Status (26 dec):** voorstel van Claude. Jordi vond de opzet "prima en uitstekend idee"; de invulling moet hij nog bekijken. Wat van Jordi zelf komt, staat in `soorten.txt` met "J:".

## In cijfers

- **601 soorten**, regional forms meegeteld (567 dexnummers).
- **449** in het wild, **131** alleen via evolutie, **21** apart (zie onderaan). Losse vormen (dansen, seizoenen, bloemkleuren) staan in de tabellen maar tellen niet mee.
- 59 plekken, 57 gras- en grottabellen, 20 surftabellen, 31 vistabellen.

## Zo werkt het

- **De kaart verandert:** pas de regel van die plek aan in `plekken.txt` (of voeg er een toe) en draai `python3 tools/grounded/vindplaatsen/vindplaatsen.py`. De tabellen in de ROM en dit document worden opnieuw gemaakt; daarna `make -j4`. Met `--proef` wordt er niets geschreven.
- **Een soort hoort ergens anders:** pas zijn regel aan in `soorten.txt`.
- **Hengels:** Old Rod op Altiplano Trail (Hoogvlakte), Good Rod bij Locro Lagoon (Rode lagune), Super Rod bij het Hoog meer; steeds van de visser.
- **Regels:** elke eerste fase krijgt een plek, zo vroeg en passend mogelijk. Een evolutie komt pas in het wild voor als het level van die plek het toelaat. Een grastabel heeft twaalf verschillende soorten. Wie door een steen, een move of iets bijzonders evolueert, komt niet in het wild voor, net als eindfases vanaf lv 45 en de veertien nieuwe evoluties van bestaande Pokémon.
- **Fase** = vóór welke gym je een plek hoort te bereiken, volgens het hoofdpad van regiokaart v5; 9 = League.
- **Levels** komen uit de beta-wereld en zijn nog niet doorgerekend. De levelcurve komt pas als de kaart vaststaat. Nu al zichtbaar: het Inti Trail (Inkapad) en de Verlaten ruïnes (lv 34–38) horen bij de League maar zijn veel te laag.

## Welke types heb je wanneer?

Aantal lijnen dat je vóór die gym in het wild kunt vangen (opgeteld, op type van de eerste fase).

| Vóór | Bug | Cosmic | Dark | Dragon | Electric | Fairy | Fighting | Fire | Flying | Ghost | Grass | Ground | Ice | Normal | Poison | Psychic | Rock | Steel | Water |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gym 1 | 1 | 0 | 2 | 0 | 3 | 1 | 2 | 0 | 2 | 2 | 0 | 5 | 0 | 5 | 1 | 1 | 3 | 3 | 3 |
| gym 2 | 7 | 0 | 10 | 1 | 7 | 3 | 3 | 2 | 6 | 3 | 1 | 8 | 15 | 7 | 7 | 2 | 3 | 7 | 5 |
| gym 3 | 10 | 10 | 12 | 3 | 8 | 6 | 5 | 9 | 10 | 5 | 5 | 18 | 15 | 8 | 10 | 5 | 8 | 10 | 6 |
| gym 4 | 13 | 11 | 14 | 7 | 11 | 8 | 7 | 12 | 22 | 13 | 12 | 23 | 15 | 18 | 12 | 12 | 11 | 12 | 17 |
| gym 5 | 22 | 12 | 16 | 8 | 15 | 11 | 9 | 15 | 30 | 16 | 20 | 26 | 17 | 29 | 18 | 13 | 14 | 14 | 39 |
| gym 6 | 31 | 12 | 20 | 12 | 21 | 13 | 10 | 16 | 38 | 24 | 30 | 27 | 17 | 37 | 26 | 15 | 14 | 15 | 50 |
| gym 7 | 31 | 12 | 21 | 14 | 23 | 16 | 10 | 17 | 40 | 25 | 32 | 27 | 17 | 39 | 26 | 16 | 14 | 15 | 50 |
| gym 8 | 31 | 12 | 21 | 14 | 23 | 16 | 10 | 17 | 40 | 25 | 32 | 27 | 17 | 39 | 26 | 16 | 14 | 15 | 50 |
| League | 31 | 12 | 21 | 14 | 23 | 16 | 10 | 17 | 40 | 25 | 32 | 27 | 17 | 39 | 26 | 16 | 14 | 15 | 50 |

## Per plek

Van gewoon naar zeldzaam. Vet = hier voor het eerst.

### Vóór gym 1

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Altiplano Trail (Hoogvlakte) | hoogvlakte | 3–6 | **Mudbray**, **Kiskiddo**, **Minccino**, **Nickit**, **Poochyena**, **Cuyby**, **Sandshrew**, **Tillegs**, **Natu**, **Zapacha**, **Eevee**, **Gnomini** | – | **Magikarp**, **Barboach**, **Poliwag** |
| Spoortunnel | grot, industrie | 6–8 | **Timburr**, **Magnemite**, **Machop**, **Geodude**, **Rolycoly**, **Voltorb**, **Drilbur**, **Whismur**, **Gastly**, **Aron**, **Scrapstack**, **Sableye** | – | – |

### Vóór gym 2

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Nevado Pass (Bergroute) | hoogvlakte, sneeuw | 8–12 | **Caterpie**, **Wooloo**, **Wooper**, **Ledyba**, **Kricketot**, **Delibird**, **Hummlet**, **Swablu (regional)**, **Blipbug**, **Rufflet (regional)**, **Smoochum**, **Cryogonal** | – | Magikarp, **Wooper**, Barboach, Poliwag, **Poliwag (regional)** |
| IJsgrot | sneeuw, vrieskou, grot | 11–13 | **Snover**, **Snom**, **Sloshie**, **Swinub**, **Bergmite**, **Spheal**, **Vulpix (Alola)**, **Sneasel**, **Sandshrew (Alola)**, **Globsnail**, **Absol**, **Frigibax** | – | – |
| Riel Road (Spoorroute) | industrie, hoogvlakte, grasland | 16–18 | **Grimer (Hoenn)**, **Stunky**, **Flytron**, Voltorb, **Purrloin**, **Pawniard**, **Abra (regional)**, **Scraggy**, **Meowth (Galar)**, **Tinkatink**, **Rotom**, **Toxel** | – | Magikarp, Barboach, Poliwag, **Wooper** |
| Schroothoop | industrie | 18–21 | **Purrloin**, **Grimer (Hoenn)**, **Stunky**, **Koffing**, **Trubbish**, Scrapstack, **Scraggy**, **Houndour**, **Growlithe**, **Kadabra (regional)**, **Rotom**, **Tinkatink** | – | – |

### Vóór gym 3

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Rocoto Road (Laguneroute) | zout, vulkaan | 12–15 | **Vulpix**, **Nacli**, **Silicobra (regional)**, **Flamigo**, **Dustly**, **Torkoal**, **Salandit**, **Sizzlipede**, **Gligar**, **Baltoy (regional)**, **Castform**, **Charcadet** | – | Magikarp, **Gumfish**, Poliwag (regional) |
| Locro Lagoon (Rode lagune) | zout, vulkaan, zoetwater (water) | 14–17 | **Nacli**, **Vulpix**, **Flamigo**, **Silicobra (regional)**, **Slugma**, **Dustly**, **Torkoal**, **Gligar**, **Baltoy (regional)**, **Castform**, **Impyre**, **Charcadet** | Poliwag, Wooper, **Gumfish** | Magikarp, Poliwag, Barboach, Wooper, **Gumfish**, Poliwag (regional) |
| Lagunegrot | vulkaan, grot, zout | 16–18 | Rolycoly, **Slugma**, Drilbur, Houndour, **Torkoal**, **Salandit**, **Cubone**, **Carbink**, **Impyre**, **Orthworm**, **Charcadet**, **Dunsparce** | – | – |
| Dulce Dunes (Woestijnroute) | woestijn | 19–22 | **Trapinch**, **Hippopotas**, **Cacnea**, **Skorupi**, **Sigilyph**, **Yamask**, **Silicobra**, **Bramblin**, **Capsakid**, **Sizzlipede**, **Maractus**, **Gible** | – | Magikarp, Barboach |
| Kratervallei | krater, woestijn | 22–25 | **Skorupi**, **Sandile**, **Lunatone**, **Solrock**, **Sputnot**, **Elgyem**, **Staryu (regional)**, **Cleffa**, **Dottler**, **Grainglass**, **Stellet**, **Metang** | – | – |
| Kratergrot | krater, grot | 24–27 | Geodude, **Naclstack**, **Carkol**, **Staryu (regional)**, **Sputnot**, **Solrock**, **Lunatone**, **Clefairy**, **Lairon**, **Tyrogue**, **Beldum**, **Minior (Meteor Red)** | – | – |

### Vóór gym 4

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Poncho Pass (Hoge pas) | berg, sneeuw, vrieskou | 25–28 | Mudbray, **Frosmoth**, **Mankey**, **Bronzor**, **Deerling (Winter)**, **Teddiursa**, **Chiselcub**, **Rufflet**, **Nosepass**, **Larvitar**, **Bagon**, **Deino** | – | – |
| Discogrot | feest | 28–32 | **Spinda**, **Oricorio (Baile)**, **Lotad (regional)**, **Oricorio (Sensu)**, **Mime Jr.**, **Oricorio (Pau)**, **Oricorio (Cumbia)**, **Oricorio (Samba)**, **Oricorio (Pom Pom)**, **Oricorio (Tango)**, **Loudred**, **Axolaunch** | – | – |
| Orilla Walk (Meerroute) | grasland, hoogvlakte, zoetwater (water) | 28–31 | **Sunkern**, **Taillow**, **Budew**, **Oddish**, **Nincada**, **Zangoose**, **Sipmate**, **Pupoodle**, **Abra**, **Munchlax**, **Pichu**, **Happiny** | **Swanna**, **Palpitoad**, **Psyduck**, **Buizel**, **Quaxwell** | **Quagsire**, **Palpitoad**, Poliwag, **Whiscash**, **Slowpoke**, Gumfish, **Dratini**, **Feebas** |
| Hoog meer | zoetwater, hoogvlakte | 30–33 | **Lotad**, **Surskit**, **Tympole**, **Ducklett**, **Thievul**, **Bidoof**, **Psyduck**, **Slowpoke**, **Buizel**, **Xatu**, **Quaxly**, **Orbeetle** | **Ducklett**, **Golduck**, **Slowpoke**, **Buizel**, **Quaxwell** | **Poliwhirl**, **Tympole**, **Whiscash**, **Gyarados**, **Slowpoke**, **Blobble**, **Dratini**, **Feebas** |
| Kleurenberg | berg, ruïne | 30–33 | **Swablu**, **Shuppet**, **Duskull**, **Unown**, **Misdreavus**, **Chiselcub**, **Golett**, **Litwick**, **Baltoy**, **Skarmory**, **Gimmighoul**, **Dreepy** | – | – |

### Vóór gym 5

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Pincho Road (Cactuswoestijn) | woestijn | 36–38 | **Hippowdon**, **Cacturne**, **Krokorok**, **Vibrava**, Bramblin, **Durant**, **Sandaconda**, **Centiskorch**, **Kudoro**, **Larvesta**, **Gabite**, **Brainglass** | – | Magikarp, Barboach, Whiscash, Gyarados |
| Sneeuwtoppen | sneeuw, vrieskou, berg | 38–41 | **Saunowman**, **Piloswine**, **Abomasnow**, Bergmite, **Eiscue**, Sneasel, **Sealeo**, **Sawsbuck (Winter)**, **Clionice**, **Ninetales (Alola)**, Frigibax, **Jynx (regional)** | – | – |
| Cumbia Canyon (Kloven) | berg, grot, woestijn | 38–40 | **Gurdurr**, **Spinarak**, **Graveler**, **Machoke**, **Ferroseed**, **Glimmet**, **Braviary**, **Mosaguar**, **Marowak**, Absol, **Hitmonchan (regional)**, **Pupitar** | – | Magikarp, Whiscash, Barboach, Gyarados |
| Wijnvallei | grasland, zoetwater (water) | 39–41 | **Doduo**, **Hornlet**, **Deerling (Summer)**, **Flabébé (Red)**, **Bouffalant**, **Ponyta**, **Miltank**, **Flabébé (Yellow)**, **Heatmor**, **Tauros**, **Poltchageist**, **Heracross** | – | Palpitoad, Gyarados, Poliwhirl, **Basculin (White Striped)**, Gumfish, **Slowbro**, Feebas, **Dragonair** |
| Kloofdorp | hoogvlakte, berg | 39–41 | **Sandslash**, Minccino, **Mightyena**, **Princadee**, **Harvestilt**, **Cuychu**, **Dubwool**, Thievul, Zapacha, Eevee, **Gnomad**, Orbeetle | – | – |
| Meren | bos, zoetwater | 40–43 | **Shroomish**, **Hoothoot**, **Capybarrel**, **Deerling (Autumn)**, **Pineco**, **Combee**, **Scatterbug**, **Impidimp**, **Stufful**, **Emolga**, **Smeargle**, **Zorua** | **Masquerain**, **Chewtle**, **Stunfisk**, **Dewpider**, **Floatzel** | Poliwhirl, Palpitoad, **Basculin (Red Striped)**, **Basculin (White Striped)**, Blobble, **Slowbro**, Feebas, **Dragonair** |
| Gletsjer | sneeuw, vrieskou, kust | 42–45 | **Piloswine**, **Saunowman**, **Abomasnow**, **Eiscue**, **Clionice**, **Sawsbuck (Winter)**, **Avalugg**, **Ninetales (Alola)**, **Sealeo**, Cryogonal, **Jynx (regional)**, **Arctibax** | **Shellder**, **Seel**, **Toxapex**, **Golisopod**, **Lapras** | **Shellder**, **Dewgong**, **Qwilfish**, **Wailmer**, **Pincurchin (regional)**, **Seadra**, **Poliwhirl (regional)**, **Toxapex** |
| Gletsjergrot | sneeuw, vrieskou, grot | 43–46 | Frosmoth, Snover, **Piloswine**, Delibird, **Eiscue**, **Avalugg**, **Sawsbuck (Winter)**, **Sandslash (Alola)**, **Yetitowel**, Cryogonal, **Arctibax**, **Walrein** | – | – |
| Tango Coast (Kustpad) | kust, zee (water) | 44–46 | **Wingull**, **Krabby**, **Swellow**, **Wattrel**, **Wimpod**, **Exeggcute**, **Mareanie**, **Squawkabilly (Yellow)**, **Tropius**, **Sandygast**, **Cramorant**, **Walrein** | **Tentacool**, **Corsola**, **Clauncher**, **Finizen**, **Dhelmise** | **Staryu**, **Arrokuda**, **Remoraid**, **Pincurchin (regional)**, **Horsea**, **Qwilfish**, **Wailmer**, **Pincurchin** |

### Vóór gym 6

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Yerba Road (Watervalroute) | industrie, jungle, zoetwater (water) | 46–48 | **Garbodor**, **Paras**, **Guaraneye**, **Muk (Hoenn)**, **Slakoth**, **Bellsprout**, **Scrafty**, **Bisharp**, **Perrserker**, **Conkeldurr**, **Ditto**, **Toxtricity (Low Key)** | – | Quagsire, Basculin (Red Striped), Slowpoke, Basculin (White Striped), **Basculin (Blue Striped)**, **Eelektrik**, **Sharpedo**, Dratini |
| Waterval | jungle, zoetwater | 48–50 | **Pikipek**, **Venonat**, **Grubbin**, **Tangela**, **Aipom**, **Picapau**, **Stinkling**, **Joltik**, **Seviper**, **Bootoo**, **Scyther**, **Kecleon** | **Lombre**, Golduck, Dewpider, **Carvanha**, **Tynamo** | Poliwhirl, Basculin (Red Striped), Basculin (White Striped), **Carvanha**, **Tynamo**, **Basculin (Blue Striped)**, Blobble, Dragonair |
| Krimpwereld | insecten, paddenstoelen, zoetwater (water) | 50–52 | **Morelull**, **Forretress**, **Venipede**, **Ledian**, **Foongus**, **Kricketune**, **Volbeat**, **Illumise**, **Yanma**, **Galvantula**, **Ninjask**, **Pinsir** | – | Whiscash, Poliwhirl, Basculin (White Striped), Stunfisk, Blobble, Slowbro, Feebas, Dragonair |
| Marea Coast (Strandroute) | kust, jungle, zee (water) | 51–53 | **Pelipper**, **Gloom**, **Squawkabilly (Green)**, **Kilowattrel**, **Croagunk**, **Chatot**, **Pitaling**, **Squawkabilly (Blue)**, Tropius, Cramorant, Squawkabilly (Yellow), **Palossand** | **Tentacruel**, **Gloom (regional)**, Pincurchin, **Clawitzer**, **Dragalge** | **Kingler**, Staryu, **Octillery**, Pincurchin, Toxapex, **Wailord**, **Tatsugiri (Curly)**, **Tatsugiri (Stretchy)** |
| Spooktunnel | spook, industrie | 44–48 | **Skuntank**, **Weezing**, **Dusclops**, **Banette**, Oricorio (Sensu), **Drowzee**, Misdreavus, **Phantump**, **Lampent**, **Gimmighoul (Roaming)**, **Mimikyu**, **Spiritomb** | – | – |
| Wolken | lucht | 44–48 | **Altaria**, Swablu, Castform, Sputnot, Swablu (regional), Skarmory, **Orbiwatch**, **Altaria (regional)**, Axolaunch, Minior (Meteor Red), **Pyrowyrm**, **Drakloak** | – | – |
| Azul Strait (Zeeroute) | zee, kust | 47–50 | **Pelipper**, Krabby, **Squawkabilly (Green)**, Swellow, **Kilowattrel**, Cramorant, Oricorio (Cumbia), Squawkabilly (Yellow), Tropius, **Squawkabilly (Blue)**, Golisopod, **Palossand** | **Oddish (regional)**, **Inkay**, **Mantyke**, **Frillish**, **Alomomola** | **Barraskewda**, **Tentacruel**, **Lanturn**, Qwilfish, Seadra, **Malamar**, **Tatsugiri (Droopy)**, **Tatsugiri (Curly)** |
| Onderwater | diepzee, zee | 47–51 | – | **Chinchou**, **Skrelp**, **Malamar**, **Jellicent**, **Corsola (Galar)** | – |

### Vóór gym 7

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Glitch city | glitch | 53–56 | **Electrode**, Magnemite, **Buzzquito**, Voltorb, Flytron, **Magneton**, **Missingraph.**, Unown, **Porygon**, **Errorlog**, Rotom, Ditto | – | – |
| Psychic tempel | mystiek, ruïne, zoetwater (water) | 54–57 | Banette, **Noctowl**, **Bronzong**, Mime Jr., **Beheeyem**, **Golurk**, **Cofagrigus**, **Hypno**, **Claydol (regional)**, **Slowpoke (Galar)**, **Poltchageist (Artisan)**, **Alakazam** | Swanna, Masquerain, Chewtle, Floatzel, Lapras | Whiscash, Basculin (Red Striped), Basculin (White Striped), Slowbro, Sharpedo, **Seismitoad**, Feebas, Dratini |
| Galápagos | eiland, vulkaan, kust | 56–59 | Vulpix, Wattrel, **Magcargo**, **Bombirdier**, **Houndoom**, **Probopass**, Centiskorch, **Salazzle**, **Coalossal**, Larvesta, **Turtonator**, **Blasphlamous** | Staryu, Corsola, Mantyke, **Palafin**, Alomomola | Tentacruel, Staryu, Kingler, Corsola, Mantyke, Tatsugiri (Droopy), Alomomola, Tatsugiri (Stretchy) |
| Koffiedorp | nevelwoud | 58–60 | **Venomoth**, **Deerling (Spring)**, Capsakid, **Flabébé (Orange)**, **Squawkabilly (White)**, **Flabébé (Blue)**, **Pitaleap**, **Trevenant**, **Ursaring**, **Soulibri**, **Purrpillar**, **Zoroark** | – | – |
| Nevelwoud | nevelwoud, zoetwater (water) | 56–59 | **Liepard**, **Noctowl**, **Sawsbuck (Spring)**, **Primeape**, **Squawkabilly (White)**, Emolga, Capsakid, **Ferrothorn**, **Trevenant**, **Roserade**, **Butterfree**, **Zweilous** | Swanna, Surskit, **Araquanid**, Floatzel, **Quaquaval** | Basculin (Red Striped), Quagsire, Carvanha, Stunfisk, Blobble, Slowbro, **Seismitoad**, Dragonair |
| Fairy wereld | fee, zoetwater (water) | 57–60 | **Shiinotic**, **Floette (Red)**, Oricorio (Pau), Mime Jr., **Bewear**, **Floette (Yellow)**, **Floette (Blue)**, Clefairy, **Floette (Orange)**, **Flabébé (White)**, **Grimmsnarl**, **Tinkaton** | – | Gyarados, Quagsire, Basculin (White Striped), Stunfisk, Slowbro, Sharpedo, **Seismitoad**, Dragonair |
| Onweersmoeras | moeras | 58–61 | Capybarrel, Yanma, **Bombirdier**, Bouffalant, Illumise, Zangoose, **Rowmate**, **Hoatoxin**, **Toxicroak**, **Goomy**, **Toxtricity (Amped)**, **Slowbro (Galar)** | Lombre, Stunfisk, Tynamo, **Drednaw**, **Araquanid** | Quagsire, Poliwhirl, Stunfisk, Basculin (Blue Striped), Tynamo, Eelektrik, **Seismitoad**, Feebas |

### Vóór gym 8

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Tafelberg | tafelberg, nevelwoud, zoetwater (water) | 62–66 | **Metapod**, Altaria, Deerling (Spring), **Weepinbell**, Exeggcute, Squawkabilly (White), **Glimmora**, Floette (Orange), Purrpillar, **Shelgon**, **Floette (White)**, **Sliggoo** | Masquerain, Golduck, Swanna, Araquanid, Quaquaval | Tympole, Quagsire, Basculin (White Striped), Stunfisk, Blobble, Slowbro, Dratini, Feebas |
| Corriente Walk (Rivierroute) | jungle, zoetwater | 63–66 | Tangela, **Guarangle**, Gloom, **Ariados**, Squawkabilly (Green), Oricorio (Samba), **Harpiary**, **Toucannon**, **Slaking**, Bootoo, Kecleon, Pinsir | Lotad, Sharpedo, Eelektrik, Drednaw, Lapras | Basculin (Red Striped), Quagsire, Basculin (Blue Striped), Sharpedo, Eelektrik, Blobble, Seismitoad, Dratini |
| Kruinwoud | jungle, nevelwoud, zoetwater (water) | 63–66 | **Charjabug**, **Guarangle**, **Parasect**, **Breloom**, **Weepinbell**, Heatmor, Chatot, **Harpiary**, **Scolipede**, **Slaking**, Heracross, Pinsir | Lombre, Drednaw, Floatzel, Sharpedo, Quaxly | Gyarados, Basculin (Red Striped), Carvanha, Tynamo, Basculin (Blue Striped), Eelektrik, Sharpedo, Dragonair |
| Rivierdorp | zoetwater, jungle | 64–66 | – | Ducklett, Golduck, Masquerain, Araquanid, Quaquaval | Whiscash, Gyarados, Basculin (White Striped), Stunfisk, Basculin (Blue Striped), Slowbro, Feebas, Dragonair |
| Vissersdorp | kust | 64–67 | Kilowattrel, Kingler, Swellow, Pelipper, Oricorio (Cumbia), Tropius, Cramorant, Squawkabilly (Yellow), Mareanie, Squawkabilly (Blue), Palossand, Golisopod | Gloom (regional), Pincurchin (regional), Wailord, Clawitzer, Dhelmise | Barraskewda, Octillery, Dewgong, Shellder, Dragalge, Seadra, Clawitzer, Tatsugiri (Curly) |
| Kruinwoud, in de kruinen | nevelwoud, jungle | 63–66 | Noctowl, Venomoth, Primeape, Sawsbuck (Spring), Exeggcute, Floette (Orange), Ferrothorn, Soulibri, Ursaring, Zoroark, Zweilous, **Floette (White)** | – | – |
| Verdronken woud | moeras, jungle | 65–68 | Capybarrel, Bombirdier, Volbeat, Yanma, Bouffalant, Illumise, Rowmate, Toxicroak, Hoatoxin, Slowbro (Galar), **Sliggoo**, Toxtricity (Amped) | Psyduck, Lombre, Dewpider, Drednaw, Seismitoad | Wooper, Tympole, Basculin (Red Striped), Stunfisk, Carvanha, Basculin (Blue Striped), Tynamo, Eelektrik |
| Astrazonas (Diepe jungle) | jungle | 68–70 | Aipom, **Amoonguss**, **Parasect**, **Ariados**, Durant, Seviper, Picapau, **Slaking**, **Scolipede**, Bootoo, Heracross, Scyther | – | – |
| Liana Drop 1 (Jungle-afdaling) | sneeuw, berg, nevelwoud | 66–68 | Swinub, **Excadrill**, Frosmoth, Abomasnow, Delibird, Sneasel, Sandslash (Alola), Ninetales (Alola), Yetitowel, **Hitmontop**, Jynx (regional), **Aggron** | – | – |
| Liana Drop 2 (Jungle-afdaling) | nevelwoud, jungle | 66–68 | Liepard, Primeape, Venomoth, Sawsbuck (Spring), Emolga, Floette (Blue), Ferrothorn, Purrpillar, Pitaleap, Butterfree, Roserade, Zweilous | – | – |
| Liana Drop 3 (Jungle-afdaling) | jungle, nevelwoud | 67–69 | **Guarangle**, Tangela, **Weepinbell**, **Charjabug**, **Parasect**, Heatmor, Durant, Galvantula, **Toucannon**, **Scolipede**, Scyther, Kecleon | – | – |
| Liana Drop 4 (Jungle-afdaling) | jungle, zoetwater | 67–69 | **Charjabug**, Aipom, **Bibarel**, **Ariados**, **Whirlipede**, Picapau, Seviper, Chatot, **Harpiary**, Galvantula, **Toucannon**, Scyther | – | Poliwhirl, Basculin (Red Striped), Tympole, Basculin (Blue Striped), Slowpoke, Carvanha, Basculin (White Striped), Eelektrik |
| Zwammenrijk | paddenstoelen, spook | 66–69 | Dusclops, **Amoonguss**, Shiinotic, **Breloom**, Misdreavus, Marowak, Hypno, Lampent, Mimikyu, **Cursola**, Drakloak, **Gengar** | – | – |

### League en daarna

| Plek | Leefgebied | Lv | Gras of grot | Surfen | Vissen |
|---|---|---|---|---|---|
| Inti Trail 1 (Inkapad) | nevelwoud, ruïne | 34–36 | **Roselia**, Mankey, **Vigoroth**, Venonat, **Trumbeak**, Ferroseed, Pitaling, Phantump, Soulibri, Floette (Blue), Deino, Zorua | – | – |
| Inti Trail 2 (Inkapad) | ruïne, berg | 35–37 | Bronzong, Unown, Litwick, Sigilyph, Golett, Xatu, **Claydol**, Cofagrigus, **Kadabra**, Gimmighoul (Roaming), Poltchageist (Artisan), Gimmighoul | – | – |
| Inti Trail 3 (Inkapad) | berg, sneeuw | 36–38 | Machoke, **Mudsdale**, Bronzor, Excadrill, Nosepass, Skarmory, Braviary, Lairon, Mosaguar, Pupitar, **Hitmonlee (regional)**, Shelgon | – | – |
| Verlaten ruïnes | ruïne, spook | 34–37 | Duskull, Shuppet, Bronzong, Golett, Cofagrigus, **Haunter**, **Claydol**, Kadabra (regional), Claydol (regional), Gimmighoul (Roaming), Poltchageist (Artisan), Spiritomb | – | – |
| Ruimte | ruimte | 60–65 | Lunatone, Elgyem, Staryu (regional), Solrock, Beheeyem, **Hauntflare**, Orbiwatch, Minior (Meteor Red), Stellet, **Supernyx**, Metang, **Gengas** | – | – |

## Per soort

Alle soorten op dexvolgorde. Percentage = kans per ontmoeting op die plek; bij vissen met de genoemde hengel. Hooguit vier plekken per soort.

| Soort | Type | Zo krijg je hem |
|---|---|---|
| Caterpie | Bug | Nevado Pass (Bergroute) 20% |
| Metapod | Bug | Tafelberg 20% · evolutie: Caterpie, lv 7 |
| Butterfree | Bug/Flying | Nevelwoud 1%; Liana Drop 2 (Jungle-afdaling) 4% · evolutie: Metapod, lv 10 |
| Pikachu | Electric | evolutie: Pichu, lv 15 |
| Raichu | Electric | evolutie: Pikachu, Thunder Stone |
| Sandshrew | Ground | Altiplano Trail (Hoogvlakte) 5% |
| Sandshrew (Alola) | Ice/Steel | IJsgrot 4% |
| Sandslash | Ground | Kloofdorp 20% · evolutie: Sandshrew, lv 22 |
| Sandslash (Alola) | Ice/Steel | Gletsjergrot 5%; Liana Drop 1 (Jungle-afdaling) 5% · evolutie: Sandshrew (Alola), lv 22 |
| Clefairy | Fairy/Cosmic | Kratergrot 5%; Fairy wereld 5% · evolutie: Cleffa, lv 15 |
| Clefable | Fairy/Cosmic | evolutie: Clefairy, Moon Stone |
| Vulpix | Fire | Locro Lagoon (Rode lagune) 20%; Rocoto Road (Laguneroute) 20%; Galápagos 20% |
| Vulpix (Alola) | Ice | IJsgrot 5% |
| Ninetales | Fire | evolutie: Vulpix, Fire Stone |
| Ninetales (Alola) | Ice/Fairy | Gletsjer 5%; Sneeuwtoppen 4%; Liana Drop 1 (Jungle-afdaling) 5% · evolutie: Vulpix (Alola), lv 30 |
| Oddish | Grass/Poison | Orilla Walk (Meerroute) 10% |
| Oddish (regional) | Water/Grass | Azul Strait (Zeeroute) 60% (surfen) |
| Gloom | Grass/Poison | Marea Coast (Strandroute) 20%; Corriente Walk (Rivierroute) 10% · evolutie: Oddish, lv 21 |
| Gloom (regional) | Water/Fire | Marea Coast (Strandroute) 30% (surfen); Vissersdorp 60% (surfen) · evolutie: Oddish (regional), lv 21 |
| Vileplume | Grass/Poison | evolutie: Gloom, Leaf Stone |
| Vileplume (regional) | Water/Fire | evolutie: Gloom (regional), Fire Stone |
| Paras | Bug/Grass | Yerba Road (Watervalroute) 20% |
| Parasect | Ghost/Grass | Astrazonas (Diepe jungle) 10%; Kruinwoud 10%; Liana Drop 3 (Jungle-afdaling) 10% · evolutie: Paras, lv 24 |
| Venonat | Bug/Poison | Waterval 20%; Inti Trail 1 (Inkapad) 10% |
| Venomoth | Psychic/Poison | Koffiedorp 20%; Kruinwoud, in de kruinen 20%; Liana Drop 2 (Jungle-afdaling) 10% · evolutie: Venonat, lv 31 |
| Meowth (Galar) | Steel | Riel Road (Spoorroute) 4% |
| Psyduck | Water/Psychic | Hoog meer 5%; Orilla Walk (Meerroute) 5% (surfen); Verdronken woud 60% (surfen) |
| Golduck | Water/Psychic | Hoog meer 30% (surfen); Waterval 30% (surfen); Rivierdorp 30% (surfen); Tafelberg 30% (surfen) · evolutie: Psyduck, lv 30 |
| Mankey | Fighting | Poncho Pass (Hoge pas) 10%; Inti Trail 1 (Inkapad) 20% |
| Primeape | Fighting | Nevelwoud 10%; Liana Drop 2 (Jungle-afdaling) 20%; Kruinwoud, in de kruinen 10% · evolutie: Mankey, lv 28 |
| Growlithe | Fire | Schroothoop 4% |
| Arcanine | Fire | evolutie: Growlithe, Fire Stone |
| Poliwag | Water | Altiplano Trail (Hoogvlakte) 60% (Good Rod); Riel Road (Spoorroute) 60% (Good Rod); Nevado Pass (Bergroute) 20% (Good Rod); Locro Lagoon (Rode lagune) 64% (surfen); en 2 meer |
| Poliwag (regional) | Ice/Poison | Nevado Pass (Bergroute) 40% (Super Rod); Rocoto Road (Laguneroute) 60% (Good Rod); Locro Lagoon (Rode lagune) 15% (Super Rod) |
| Poliwhirl | Water | Hoog meer 70% (Old Rod); Meren 70% (Old Rod); Wijnvallei 60% (Good Rod); Waterval 70% (Old Rod); en 3 meer · evolutie: Poliwag, lv 25 |
| Poliwhirl (regional) | Ice/Poison | Gletsjer 4% (Super Rod) · evolutie: Poliwag (regional), lv 25 |
| Poliwrath | Water/Fighting | evolutie: Poliwhirl, Water Stone |
| Poliwrath (regional) | Ice/Poison | evolutie: Poliwhirl (regional), Ice Stone |
| Abra | Psychic | Orilla Walk (Meerroute) 4% |
| Abra (regional) | Dark | Riel Road (Spoorroute) 5% |
| Kadabra | Psychic | Inti Trail 2 (Inkapad) 4% · evolutie: Abra, lv 16 |
| Kadabra (regional) | Dark/Psychic | Schroothoop 4%; Verlaten ruïnes 5% · evolutie: Abra (regional), lv 16 |
| Alakazam | Psychic | Psychic tempel 1% · evolutie: Kadabra, lv 37 |
| Alakazam (regional) | Dark/Psychic | evolutie: Kadabra (regional), lv 37 |
| Machop | Fighting | Spoortunnel 10% |
| Machoke | Fighting | Cumbia Canyon (Kloven) 10%; Inti Trail 3 (Inkapad) 20% · evolutie: Machop, lv 28 |
| Machamp | Fighting | evolutie: Machoke, lv 37 |
| Bellsprout | Grass/Poison | Yerba Road (Watervalroute) 10% |
| Weepinbell | Grass/Poison | Kruinwoud 10%; Liana Drop 3 (Jungle-afdaling) 10%; Tafelberg 10% · evolutie: Bellsprout, lv 21 |
| Victreebel | Grass/Poison | evolutie: Weepinbell, Leaf Stone |
| Tentacool | Water/Poison | Tango Coast (Kustpad) 60% (surfen) |
| Tentacruel | Water/Poison | Marea Coast (Strandroute) 60% (surfen); Azul Strait (Zeeroute) 30% (Old Rod); Galápagos 70% (Old Rod) · evolutie: Tentacool, lv 27 |
| Geodude | Rock/Ground | Spoortunnel 10%; Kratergrot 20% |
| Graveler | Rock/Ground | Cumbia Canyon (Kloven) 10% · evolutie: Geodude, lv 25 |
| Golem | Rock/Ground | evolutie: Graveler, lv 37 |
| Ponyta | Fire | Wijnvallei 10% |
| Rapidash | Fire | evolutie: Ponyta, lv 40 |
| Slowpoke | Water/Psychic | Hoog meer 40% (Super Rod); Orilla Walk (Meerroute) 40% (Super Rod); Hoog meer 5%; Hoog meer 5% (surfen); en 2 meer |
| Slowpoke (Galar) | Psychic | Psychic tempel 4% |
| Slowbro | Water/Psychic | Meren 15% (Super Rod); Wijnvallei 15% (Super Rod); Krimpwereld 15% (Super Rod); Fairy wereld 40% (Super Rod); en 4 meer · evolutie: Slowpoke, lv 32 |
| Slowbro (Galar) | Poison/Psychic | Onweersmoeras 1%; Verdronken woud 4% · evolutie: Slowpoke (Galar), lv 32 |
| Magnemite | Electric/Steel | Spoortunnel 20%; Glitch city 20% |
| Magneton | Electric/Steel | Glitch city 10% · evolutie: Magnemite, lv 30 |
| Doduo | Ground/Flying | Wijnvallei 20% |
| Dodrio | Ground/Flying | evolutie: Doduo, lv 31 |
| Seel | Water | Gletsjer 30% (surfen) |
| Dewgong | Ice/Fairy | Gletsjer 30% (Old Rod); Vissersdorp 60% (Good Rod) · evolutie: Seel, lv 34 |
| Grimer (Hoenn) | Poison/Ground | Riel Road (Spoorroute) 20%; Schroothoop 20% |
| Muk (Hoenn) | Poison/Ground | Yerba Road (Watervalroute) 10% · evolutie: Grimer (Hoenn), lv 38 |
| Shellder | Water | Gletsjer 70% (Old Rod); Gletsjer 60% (surfen); Vissersdorp 20% (Good Rod) |
| Cloyster | Water/Ice | evolutie: Shellder, Water Stone |
| Gastly | Ghost/Poison | Spoortunnel 4% |
| Haunter | Ghost | Verlaten ruïnes 10% · evolutie: Gastly, lv 25 |
| Gengar | Ghost | Zwammenrijk 1% · evolutie: Haunter, lv 37 |
| Drowzee | Psychic | Spooktunnel 10% |
| Hypno | Psychic/Dark | Psychic tempel 5%; Zwammenrijk 5% · evolutie: Drowzee, lv 26 |
| Krabby | Water | Tango Coast (Kustpad) 20%; Azul Strait (Zeeroute) 20% |
| Kingler | Water | Marea Coast (Strandroute) 70% (Old Rod); Galápagos 60% (Good Rod); Vissersdorp 20% · evolutie: Krabby, lv 28 |
| Voltorb | Electric | Spoortunnel 10%; Riel Road (Spoorroute) 10%; Glitch city 10% |
| Electrode | Electric | Glitch city 20% · evolutie: Voltorb, lv 30 |
| Exeggcute | Grass/Psychic | Tango Coast (Kustpad) 10%; Kruinwoud, in de kruinen 10%; Tafelberg 10% |
| Exeggutor | Grass/Psychic | evolutie: Exeggcute, Leaf Stone |
| Exeggutor (Alola) | Grass/Dragon | evolutie: Exeggcute, level-up, Dragon-type in het team |
| Cubone | Ground | Lagunegrot 5% |
| Marowak | Ground | Cumbia Canyon (Kloven) 4%; Zwammenrijk 10% · evolutie: Cubone, lv 28 |
| Hitmonlee (regional) | Fire | Inti Trail 3 (Inkapad) 1% · evolutie: Tyrogue, lv 20, Attack > Defense |
| Hitmonchan (regional) | Ice | Cumbia Canyon (Kloven) 1% · evolutie: Tyrogue, lv 20, Attack < Defense |
| Koffing | Poison | Schroothoop 10% |
| Weezing | Poison | Spooktunnel 20% · evolutie: Koffing, lv 30 |
| Chansey | Normal | evolutie: Happiny, level-up, overdag, met Oval Stone of Happiny, Oval Stone, overdag |
| Tangela | Grass | Waterval 10%; Corriente Walk (Rivierroute) 20%; Liana Drop 3 (Jungle-afdaling) 20% |
| Horsea | Water | Tango Coast (Kustpad) 40% (Super Rod) |
| Seadra | Water | Gletsjer 15% (Super Rod); Azul Strait (Zeeroute) 40% (Super Rod); Vissersdorp 15% (Super Rod) · evolutie: Horsea, lv 32 |
| Staryu | Water/Cosmic | Tango Coast (Kustpad) 70% (Old Rod); Marea Coast (Strandroute) 30% (Old Rod); Galápagos 60% (surfen); Galápagos 30% (Old Rod) |
| Staryu (regional) | Fairy | Kratergrot 10%; Kratervallei 5%; Ruimte 10% |
| Starmie | Water/Cosmic | evolutie: Staryu, Water Stone of Staryu, Thunder Stone |
| Starmie (regional) | Fairy/Psychic | evolutie: Staryu (regional), Shiny Stone |
| Mr. Mime | Psychic/Fairy | evolutie: Mime Jr., level-up, kent Mimic |
| Mr. Mime (Galar) | Ice/Psychic | evolutie: Mime Jr., Ice Stone |
| Mr. Mime (regional) | Fighting/Psychic | evolutie: Mime Jr., level-up, kent Mimic |
| Scyther | Bug/Flying | Waterval 1%; Astrazonas (Diepe jungle) 1%; Liana Drop 3 (Jungle-afdaling) 1%; Liana Drop 4 (Jungle-afdaling) 1% |
| Jynx (regional) | Fairy/Dark | Gletsjer 1%; Sneeuwtoppen 1%; Liana Drop 1 (Jungle-afdaling) 1% · evolutie: Smoochum, lv 30 |
| Pinsir | Bug/Ground | Krimpwereld 1%; Corriente Walk (Rivierroute) 1%; Kruinwoud 1% |
| Tauros | Normal | Wijnvallei 4% |
| Magikarp | Water | Altiplano Trail (Hoogvlakte) 70% (Old Rod); Nevado Pass (Bergroute) 70% (Old Rod); Riel Road (Spoorroute) 70% (Old Rod); Dulce Dunes (Woestijnroute) 84% (Super Rod); en 4 meer |
| Gyarados | Water/Flying | Hoog meer 20% (Good Rod); Wijnvallei 30% (Old Rod); Cumbia Canyon (Kloven) 20% (Good Rod); Pincho Road (Cactuswoestijn) 20% (Good Rod); en 3 meer · evolutie: Magikarp, lv 20 |
| Lapras | Water/Ice | Gletsjer 1% (surfen); Psychic tempel 1% (surfen); Corriente Walk (Rivierroute) 1% (surfen) |
| Ditto | Normal | Yerba Road (Watervalroute) 1%; Glitch city 1% |
| Eevee | Normal | Altiplano Trail (Hoogvlakte) 1%; Kloofdorp 4% |
| Vaporeon | Water | evolutie: Eevee, Water Stone |
| Jolteon | Electric | evolutie: Eevee, Thunder Stone |
| Flareon | Fire | evolutie: Eevee, Fire Stone |
| Porygon | Electric | Glitch city 4% |
| Snorlax | Normal | evolutie: Munchlax, lv 30 |
| Dratini | Dragon | Hoog meer 4% (Super Rod); Orilla Walk (Meerroute) 4% (Super Rod); Yerba Road (Watervalroute) 1% (Super Rod); Psychic tempel 1% (Super Rod); en 2 meer |
| Dragonair | Dragon | Meren 1% (Super Rod); Wijnvallei 1% (Super Rod); Krimpwereld 1% (Super Rod); Waterval 1% (Super Rod); en 4 meer · evolutie: Dratini, lv 30 |
| Dragonite | Dragon/Flying | evolutie: Dragonair, lv 55 |
| Mewtwo | Psychic | apart: legendaries |
| Mew | Psychic | apart: legendaries |
| Hoothoot | Normal/Flying | Meren 20% |
| Noctowl | Flying/Dark | Nevelwoud 20%; Psychic tempel 20%; Kruinwoud, in de kruinen 20% · evolutie: Hoothoot, lv 20 |
| Ledyba | Bug/Normal | Nevado Pass (Bergroute) 10% |
| Ledian | Bug/Normal | Krimpwereld 10% · evolutie: Ledyba, lv 20 |
| Spinarak | Bug/Poison | Cumbia Canyon (Kloven) 20% |
| Ariados | Bug/Poison | Astrazonas (Diepe jungle) 10%; Corriente Walk (Rivierroute) 10%; Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Spinarak, lv 22 |
| Chinchou | Water/Electric | Onderwater 60% (surfen) |
| Lanturn | Water/Electric | Azul Strait (Zeeroute) 60% (Good Rod) · evolutie: Chinchou, lv 27 |
| Pichu | Electric | Orilla Walk (Meerroute) 1% |
| Cleffa | Fairy/Cosmic | Kratervallei 5% |
| Natu | Psychic/Flying | Altiplano Trail (Hoogvlakte) 4% |
| Xatu | Psychic/Flying | Hoog meer 4%; Inti Trail 2 (Inkapad) 10% · evolutie: Natu, lv 25 |
| Bellossom | Grass | evolutie: Gloom, Sun Stone |
| Politoed | Water/Normal | evolutie: Poliwhirl, Kings Rock |
| Aipom | Normal | Waterval 10%; Astrazonas (Diepe jungle) 20%; Liana Drop 4 (Jungle-afdaling) 20% |
| Sunkern | Grass | Orilla Walk (Meerroute) 20% |
| Sunflora | Grass | evolutie: Sunkern, Sun Stone |
| Yanma | Bug/Flying | Krimpwereld 4%; Onweersmoeras 20%; Verdronken woud 10% |
| Wooper | Water/Ground | Nevado Pass (Bergroute) 30% (Old Rod); Riel Road (Spoorroute) 20% (Good Rod); Nevado Pass (Bergroute) 10%; Locro Lagoon (Rode lagune) 31% (surfen); en 2 meer |
| Quagsire | Water/Ground | Orilla Walk (Meerroute) 70% (Old Rod); Yerba Road (Watervalroute) 70% (Old Rod); Onweersmoeras 70% (Old Rod); Fairy wereld 30% (Old Rod); en 3 meer · evolutie: Wooper, lv 20 |
| Espeon | Psychic | evolutie: Eevee, level-up, kent een Psychic-move |
| Umbreon | Dark | evolutie: Eevee, level-up, kent een Dark-move |
| Slowking | Water/Psychic | evolutie: Slowpoke, Kings Rock |
| Slowking (Galar) | Poison/Psychic | evolutie: Slowpoke (Galar), Kings Rock |
| Misdreavus | Ghost | Kleurenberg 10%; Spooktunnel 5%; Zwammenrijk 10% |
| Unown | Psychic | Kleurenberg 10%; Glitch city 5%; Inti Trail 2 (Inkapad) 20% |
| Pineco | Bug | Meren 10% |
| Forretress | Bug/Steel | Krimpwereld 20% · evolutie: Pineco, lv 27 |
| Dunsparce | Normal/Ground | Lagunegrot 1% |
| Gligar | Ground/Flying | Locro Lagoon (Rode lagune) 5%; Rocoto Road (Laguneroute) 4% |
| Qwilfish | Water/Poison | Gletsjer 60% (Good Rod); Tango Coast (Kustpad) 15% (Super Rod); Azul Strait (Zeeroute) 20% (Good Rod) |
| Scizor | Bug/Steel | evolutie: Scyther, Metal Coat |
| Heracross | Bug/Fighting | Wijnvallei 1%; Astrazonas (Diepe jungle) 1%; Kruinwoud 1% |
| Sneasel | Dark/Ice | IJsgrot 5%; Sneeuwtoppen 10%; Liana Drop 1 (Jungle-afdaling) 10% |
| Teddiursa | Normal | Poncho Pass (Hoge pas) 10% |
| Ursaring | Normal | Koffiedorp 4%; Kruinwoud, in de kruinen 4% · evolutie: Teddiursa, lv 30 |
| Slugma | Fire | Lagunegrot 20%; Locro Lagoon (Rode lagune) 10% |
| Magcargo | Fire/Rock | Galápagos 10% · evolutie: Slugma, lv 28 |
| Swinub | Ice/Ground | IJsgrot 10%; Liana Drop 1 (Jungle-afdaling) 20% |
| Piloswine | Ice/Ground | Gletsjer 20%; Sneeuwtoppen 20%; Gletsjergrot 10% · evolutie: Swinub, lv 27 |
| Corsola | Water/Rock | Tango Coast (Kustpad) 30% (surfen); Galápagos 30% (surfen); Galápagos 20% (Good Rod) |
| Corsola (Galar) | Ghost | Onderwater 1% (surfen) |
| Remoraid | Water | Tango Coast (Kustpad) 60% (Good Rod) |
| Octillery | Water | Marea Coast (Strandroute) 60% (Good Rod); Vissersdorp 30% (Old Rod) · evolutie: Remoraid, lv 25 |
| Delibird | Ice/Flying | Nevado Pass (Bergroute) 10%; Gletsjergrot 10%; Liana Drop 1 (Jungle-afdaling) 10% |
| Mantine | Water/Flying | evolutie: Mantyke, level-up, Remoraid in het team |
| Skarmory | Steel/Flying | Kleurenberg 4%; Wolken 10%; Inti Trail 3 (Inkapad) 10% |
| Houndour | Dark/Fire | Schroothoop 5%; Lagunegrot 10% |
| Houndoom | Dark/Fire | Galápagos 10% · evolutie: Houndour, lv 24 |
| Kingdra | Water/Dragon | evolutie: Seadra, Dragon Scale |
| Porygon2 | Electric/Psychic | evolutie: Porygon, Upgrade |
| Smeargle | Normal | Meren 1% |
| Tyrogue | Fighting | Kratergrot 4% |
| Hitmontop | Fighting | Liana Drop 1 (Jungle-afdaling) 4% · evolutie: Tyrogue, lv 20, Attack = Defense |
| Smoochum | Ice/Psychic | Nevado Pass (Bergroute) 1% |
| Miltank | Normal | Wijnvallei 5% |
| Blissey | Normal | evolutie: Chansey, lv 36 |
| Larvitar | Rock/Ground | Poncho Pass (Hoge pas) 4% |
| Pupitar | Rock/Ground | Cumbia Canyon (Kloven) 1%; Inti Trail 3 (Inkapad) 4% · evolutie: Larvitar, lv 26 |
| Tyranitar | Rock/Dark | evolutie: Pupitar, lv 55 |
| Poochyena | Dark | Altiplano Trail (Hoogvlakte) 10% |
| Mightyena | Dark | Kloofdorp 10% · evolutie: Poochyena, lv 21 |
| Lotad | Water/Grass | Hoog meer 20%; Corriente Walk (Rivierroute) 60% (surfen) |
| Lotad (regional) | Ground | Discogrot 10% |
| Lombre | Water/Grass | Waterval 60% (surfen); Onweersmoeras 60% (surfen); Kruinwoud 60% (surfen); Verdronken woud 30% (surfen) · evolutie: Lotad, lv 14 |
| Lombre (regional) | Ground/Fighting | evolutie: Lotad (regional), lv 14 |
| Ludicolo | Water/Grass | evolutie: Lombre, Water Stone |
| Ludicolo (regional) | Ground/Fighting | evolutie: Lombre (regional), Sun Stone |
| Taillow | Flying | Orilla Walk (Meerroute) 20% |
| Swellow | Flying | Tango Coast (Kustpad) 10%; Azul Strait (Zeeroute) 10%; Vissersdorp 10% · evolutie: Taillow, lv 22 |
| Wingull | Water/Flying | Tango Coast (Kustpad) 20% |
| Pelipper | Water/Flying | Azul Strait (Zeeroute) 20%; Marea Coast (Strandroute) 20%; Vissersdorp 10% · evolutie: Wingull, lv 25 |
| Surskit | Bug/Water | Hoog meer 20%; Nevelwoud 30% (surfen) |
| Masquerain | Bug/Water | Meren 60% (surfen); Psychic tempel 30% (surfen); Tafelberg 60% (surfen); Rivierdorp 5% (surfen) · evolutie: Surskit, lv 20 |
| Shroomish | Grass | Meren 20% |
| Breloom | Grass/Fighting | Kruinwoud 10%; Zwammenrijk 10% · evolutie: Shroomish, lv 23 |
| Slakoth | Normal | Yerba Road (Watervalroute) 10% |
| Vigoroth | Normal | Inti Trail 1 (Inkapad) 10% · evolutie: Slakoth, lv 22 |
| Slaking | Normal | Astrazonas (Diepe jungle) 5%; Corriente Walk (Rivierroute) 4%; Kruinwoud 4% · evolutie: Vigoroth, lv 36 |
| Nincada | Bug/Ground | Orilla Walk (Meerroute) 10% |
| Ninjask | Bug/Flying | Krimpwereld 1% · evolutie: Nincada, lv 20 |
| Shedinja | Bug/Ghost | evolutie: Nincada, tegelijk met Ninjask, met een Poke Ball over |
| Whismur | Normal | Spoortunnel 5% |
| Loudred | Steel/Electric | Discogrot 1% · evolutie: Whismur, lv 20 |
| Exploud | Steel/Electric | evolutie: Loudred, lv 35 |
| Nosepass | Rock/Electric | Poncho Pass (Hoge pas) 4%; Inti Trail 3 (Inkapad) 10% |
| Sableye | Rock/Ghost | Spoortunnel 1% |
| Aron | Steel | Spoortunnel 4% |
| Lairon | Steel | Kratergrot 4%; Inti Trail 3 (Inkapad) 5% · evolutie: Aron, lv 24 |
| Aggron | Steel | Liana Drop 1 (Jungle-afdaling) 1% · evolutie: Lairon, lv 37 |
| Volbeat | Fire/Electric | Krimpwereld 5%; Verdronken woud 10% |
| Illumise | Bug/Electric | Krimpwereld 5%; Onweersmoeras 10%; Verdronken woud 10% |
| Roselia | Grass/Poison | Inti Trail 1 (Inkapad) 20% · evolutie: Budew, lv 15 |
| Carvanha | Water/Dark | Waterval 20% (Good Rod); Waterval 4% (surfen); Nevelwoud 60% (Good Rod); Kruinwoud 60% (Good Rod); en 2 meer |
| Sharpedo | Water/Dark | Yerba Road (Watervalroute) 4% (Super Rod); Psychic tempel 40% (Super Rod); Fairy wereld 15% (Super Rod); Corriente Walk (Rivierroute) 30% (surfen); en 3 meer · evolutie: Carvanha, lv 28 |
| Wailmer | Water | Gletsjer 20% (Good Rod); Tango Coast (Kustpad) 4% (Super Rod) |
| Wailord | Water | Marea Coast (Strandroute) 15% (Super Rod); Vissersdorp 5% (surfen) · evolutie: Wailmer, lv 40 |
| Torkoal | Fire | Lagunegrot 10%; Rocoto Road (Laguneroute) 10%; Locro Lagoon (Rode lagune) 5% |
| Spinda | Normal/Fighting | Discogrot 20% |
| Trapinch | Bug/Ground | Dulce Dunes (Woestijnroute) 20% |
| Vibrava | Bug/Dragon | Pincho Road (Cactuswoestijn) 10% · evolutie: Trapinch, lv 25 |
| Flygon | Bug/Dragon | evolutie: Vibrava, lv 40 |
| Cacnea | Grass | Dulce Dunes (Woestijnroute) 10% |
| Cacturne | Grass/Dark | Pincho Road (Cactuswoestijn) 20% · evolutie: Cacnea, lv 30 |
| Swablu | Normal/Flying | Kleurenberg 20%; Wolken 20% |
| Swablu (regional) | Electric/Flying | Nevado Pass (Bergroute) 5%; Wolken 10% |
| Altaria | Dragon/Flying | Wolken 20%; Tafelberg 20% · evolutie: Swablu, lv 30 |
| Altaria (regional) | Electric/Dragon | Wolken 5% · evolutie: Swablu (regional), lv 30 |
| Zangoose | Normal | Orilla Walk (Meerroute) 10%; Onweersmoeras 10% |
| Seviper | Poison/Steel | Waterval 4%; Astrazonas (Diepe jungle) 10%; Liana Drop 4 (Jungle-afdaling) 5% |
| Lunatone | Rock/Cosmic | Kratervallei 10%; Kratergrot 5%; Ruimte 20% |
| Solrock | Rock/Cosmic | Kratergrot 10%; Kratervallei 10%; Ruimte 10% |
| Barboach | Water/Ground | Altiplano Trail (Hoogvlakte) 41% (Super Rod); Nevado Pass (Bergroute) 60% (Good Rod); Riel Road (Spoorroute) 30% (Old Rod); Locro Lagoon (Rode lagune) 60% (Good Rod); en 3 meer |
| Whiscash | Water/Ground | Hoog meer 60% (Good Rod); Orilla Walk (Meerroute) 20% (Good Rod); Pincho Road (Cactuswoestijn) 60% (Good Rod); Cumbia Canyon (Kloven) 30% (Old Rod); en 3 meer · evolutie: Barboach, lv 28 |
| Baltoy | Ground/Cosmic | Kleurenberg 4% |
| Baltoy (regional) | Rock/Psychic | Locro Lagoon (Rode lagune) 4%; Rocoto Road (Laguneroute) 4% |
| Claydol | Ground/Cosmic | Inti Trail 2 (Inkapad) 5%; Verlaten ruïnes 5% · evolutie: Baltoy, lv 32 |
| Claydol (regional) | Rock/Psychic | Psychic tempel 4%; Verlaten ruïnes 4% · evolutie: Baltoy (regional), lv 32 |
| Feebas | Water | Hoog meer 1% (Super Rod); Orilla Walk (Meerroute) 1% (Super Rod); Meren 4% (Super Rod); Wijnvallei 4% (Super Rod); en 5 meer |
| Milotic | Water | evolutie: Feebas, level-up of Feebas, Prism Scale |
| Castform | Psychic | Locro Lagoon (Rode lagune) 4%; Rocoto Road (Laguneroute) 1%; Wolken 10% |
| Kecleon | Grass | Waterval 1%; Corriente Walk (Rivierroute) 1%; Liana Drop 3 (Jungle-afdaling) 1% |
| Shuppet | Ghost | Kleurenberg 20%; Verlaten ruïnes 20% |
| Banette | Ghost/Dark | Spooktunnel 10%; Psychic tempel 20% · evolutie: Shuppet, lv 30 |
| Duskull | Ghost | Kleurenberg 10%; Verlaten ruïnes 20% |
| Dusclops | Ghost | Spooktunnel 10%; Zwammenrijk 20% · evolutie: Duskull, lv 28 |
| Tropius | Grass/Dragon | Tango Coast (Kustpad) 4%; Azul Strait (Zeeroute) 4%; Marea Coast (Strandroute) 4%; Vissersdorp 10% |
| Absol | Dark/Fairy | IJsgrot 1%; Cumbia Canyon (Kloven) 4% |
| Spheal | Ice/Water | IJsgrot 10% |
| Sealeo | Ice/Water | Sneeuwtoppen 5%; Gletsjer 4% · evolutie: Spheal, lv 28 |
| Walrein | Ice/Water | Gletsjergrot 1%; Tango Coast (Kustpad) 1% · evolutie: Sealeo, lv 40 |
| Bagon | Dragon | Poncho Pass (Hoge pas) 1% |
| Shelgon | Dragon | Tafelberg 4%; Inti Trail 3 (Inkapad) 1% · evolutie: Bagon, lv 30 |
| Salamence | Dragon/Flying | evolutie: Shelgon, lv 50 |
| Beldum | Steel/Cosmic | Kratergrot 1% |
| Metang | Steel/Cosmic | Kratervallei 1%; Ruimte 1% · evolutie: Beldum, lv 20 |
| Metagross | Steel/Cosmic | evolutie: Metang, lv 45 |
| Deoxys | Psychic/Cosmic | apart: legendaries |
| Bidoof | Normal | Hoog meer 10% |
| Bibarel | Normal/Water | Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Bidoof, lv 15 |
| Kricketot | Bug | Nevado Pass (Bergroute) 10% |
| Kricketune | Bug | Krimpwereld 10% · evolutie: Kricketot, lv 18 |
| Budew | Grass/Poison | Orilla Walk (Meerroute) 10% |
| Roserade | Grass/Poison | Nevelwoud 4%; Liana Drop 2 (Jungle-afdaling) 1% · evolutie: Roselia, lv 32 |
| Combee | Bug/Flying | Meren 10% |
| Vespiquen | Bug/Flying | evolutie: Combee, lv 21, alleen vrouwelijk |
| Buizel | Water | Hoog meer 4%; Hoog meer 4% (surfen); Orilla Walk (Meerroute) 4% (surfen) |
| Floatzel | Water | Meren 1% (surfen); Nevelwoud 4% (surfen); Psychic tempel 4% (surfen); Kruinwoud 5% (surfen) · evolutie: Buizel, lv 26 |
| Ambipom | Normal | evolutie: Aipom, level-up, kent Double Hit |
| Mismagius | Ghost | evolutie: Misdreavus, Dusk Stone |
| Stunky | Poison/Dark | Riel Road (Spoorroute) 20%; Schroothoop 10% |
| Skuntank | Poison/Dark | Spooktunnel 20% · evolutie: Stunky, lv 28 |
| Bronzor | Steel/Psychic | Poncho Pass (Hoge pas) 10%; Inti Trail 3 (Inkapad) 10% |
| Bronzong | Steel/Psychic | Psychic tempel 10%; Inti Trail 2 (Inkapad) 20%; Verlaten ruïnes 10% · evolutie: Bronzor, lv 30 |
| Mime Jr. | Psychic/Fairy | Discogrot 10%; Fairy wereld 10%; Psychic tempel 10% |
| Happiny | Normal | Orilla Walk (Meerroute) 1% |
| Chatot | Normal/Flying | Marea Coast (Strandroute) 10%; Kruinwoud 5%; Liana Drop 4 (Jungle-afdaling) 5% |
| Spiritomb | Ghost/Dark | Spooktunnel 1%; Verlaten ruïnes 1% |
| Gible | Dragon/Ground | Dulce Dunes (Woestijnroute) 1% |
| Gabite | Dragon/Ground | Pincho Road (Cactuswoestijn) 1% · evolutie: Gible, lv 24 |
| Garchomp | Dragon/Ground | evolutie: Gabite, lv 48 |
| Munchlax | Normal | Orilla Walk (Meerroute) 4% |
| Hippopotas | Ground | Dulce Dunes (Woestijnroute) 20% |
| Hippowdon | Ground | Pincho Road (Cactuswoestijn) 20% · evolutie: Hippopotas, lv 34 |
| Skorupi | Poison/Bug | Kratervallei 20%; Dulce Dunes (Woestijnroute) 10% |
| Drapion | Poison/Dark | evolutie: Skorupi, lv 40 |
| Croagunk | Poison/Fighting | Marea Coast (Strandroute) 10% |
| Toxicroak | Poison/Fighting | Onweersmoeras 4%; Verdronken woud 5% · evolutie: Croagunk, lv 31 |
| Mantyke | Water/Flying | Azul Strait (Zeeroute) 5% (surfen); Galápagos 40% (Super Rod); Galápagos 5% (surfen) |
| Snover | Grass/Ice | IJsgrot 20%; Gletsjergrot 20% |
| Abomasnow | Grass/Ice | Gletsjer 10%; Sneeuwtoppen 10%; Liana Drop 1 (Jungle-afdaling) 10% · evolutie: Snover, lv 31 |
| Weavile | Dark/Ice | evolutie: Sneasel, level-up, ’s nachts, met Razor Claw of Sneasel, Razor Claw, ’s nachts |
| Magnezone | Electric/Steel | evolutie: Magneton, Thunder Stone |
| Tangrowth | Grass | evolutie: Tangela, level-up, kent Ancient Power |
| Yanmega | Bug/Flying | evolutie: Yanma, level-up, kent Ancient Power |
| Leafeon | Grass | evolutie: Eevee, Leaf Stone |
| Glaceon | Ice | evolutie: Eevee, Ice Stone |
| Gliscor | Ground/Flying | evolutie: Gligar, level-up, ’s nachts, met Razor Fang of Gligar, Razor Fang, ’s nachts |
| Mamoswine | Ice/Ground | evolutie: Piloswine, level-up, kent Ancient Power |
| Porygon-Z | Electric/Ghost | evolutie: Porygon2, Dubious Disc |
| Probopass | Rock/Electric | Galápagos 10% · evolutie: Nosepass, lv 30 |
| Dusknoir | Ghost/Dark | evolutie: Dusclops, Reaper Cloth |
| Rotom | Electric/Ghost | Riel Road (Spoorroute) 1%; Schroothoop 1%; Glitch city 1% |
| Arceus | Normal | apart: legendaries |
| Purrloin | Dark | Schroothoop 20%; Riel Road (Spoorroute) 10% |
| Liepard | Dark | Nevelwoud 20%; Liana Drop 2 (Jungle-afdaling) 20% · evolutie: Purrloin, lv 20 |
| Drilbur | Ground | Spoortunnel 5%; Lagunegrot 10% |
| Excadrill | Ground/Steel | Liana Drop 1 (Jungle-afdaling) 20%; Inti Trail 3 (Inkapad) 10% · evolutie: Drilbur, lv 31 |
| Timburr | Fighting | Spoortunnel 20% |
| Gurdurr | Fighting | Cumbia Canyon (Kloven) 20% · evolutie: Timburr, lv 25 |
| Conkeldurr | Fighting | Yerba Road (Watervalroute) 4% · evolutie: Gurdurr, lv 37 |
| Tympole | Water | Hoog meer 30% (Old Rod); Hoog meer 10%; Tafelberg 70% (Old Rod); Liana Drop 4 (Jungle-afdaling) 60% (Good Rod); en 1 meer |
| Palpitoad | Water/Ground | Orilla Walk (Meerroute) 30% (surfen); Orilla Walk (Meerroute) 30% (Old Rod); Wijnvallei 70% (Old Rod); Meren 30% (Old Rod) · evolutie: Tympole, lv 25 |
| Seismitoad | Water/Ground | Psychic tempel 15% (Super Rod); Fairy wereld 4% (Super Rod); Nevelwoud 4% (Super Rod); Onweersmoeras 4% (Super Rod); en 2 meer · evolutie: Palpitoad, lv 36 |
| Venipede | Bug/Poison | Krimpwereld 10% |
| Whirlipede | Bug/Poison | Liana Drop 4 (Jungle-afdaling) 10% · evolutie: Venipede, lv 22 |
| Scolipede | Bug/Poison | Astrazonas (Diepe jungle) 4%; Kruinwoud 4%; Liana Drop 3 (Jungle-afdaling) 4% · evolutie: Whirlipede, lv 30 |
| Basculin (Red Striped) | Water | Meren 60% (Good Rod); Waterval 30% (Old Rod); Yerba Road (Watervalroute) 30% (Old Rod); Nevelwoud 70% (Old Rod); en 5 meer |
| Sandile | Ground/Dark | Kratervallei 20% |
| Krokorok | Ground/Dark | Pincho Road (Cactuswoestijn) 10% · evolutie: Sandile, lv 24 |
| Krookodile | Ground/Dark | evolutie: Krokorok, lv 35 |
| Maractus | Grass | Dulce Dunes (Woestijnroute) 1% |
| Scraggy | Dark/Fighting | Riel Road (Spoorroute) 5%; Schroothoop 5% |
| Scrafty | Dark/Fighting | Yerba Road (Watervalroute) 5% · evolutie: Scraggy, lv 31 |
| Sigilyph | Cosmic/Flying | Dulce Dunes (Woestijnroute) 10%; Inti Trail 2 (Inkapad) 10% |
| Yamask | Ghost | Dulce Dunes (Woestijnroute) 10% |
| Cofagrigus | Ghost | Psychic tempel 5%; Verlaten ruïnes 10%; Inti Trail 2 (Inkapad) 5% · evolutie: Yamask, lv 27 |
| Trubbish | Poison | Schroothoop 10% |
| Garbodor | Poison | Yerba Road (Watervalroute) 20% · evolutie: Trubbish, lv 28 |
| Zorua | Dark | Meren 1%; Inti Trail 1 (Inkapad) 1% |
| Zoroark | Dark | Koffiedorp 1%; Kruinwoud, in de kruinen 4% · evolutie: Zorua, lv 30 |
| Minccino | Normal | Altiplano Trail (Hoogvlakte) 10%; Kloofdorp 20% |
| Cinccino | Normal | evolutie: Minccino, Shiny Stone |
| Ducklett | Water/Flying | Hoog meer 60% (surfen); Hoog meer 10%; Rivierdorp 60% (surfen) |
| Swanna | Water/Flying | Orilla Walk (Meerroute) 60% (surfen); Nevelwoud 60% (surfen); Psychic tempel 60% (surfen); Tafelberg 5% (surfen) · evolutie: Ducklett, lv 27 |
| Deerling (Spring) | Normal/Grass | Koffiedorp 20%; Tafelberg 10% |
| Sawsbuck (Spring) | Normal/Grass | Nevelwoud 10%; Kruinwoud, in de kruinen 10%; Liana Drop 2 (Jungle-afdaling) 10% · evolutie: Deerling (Spring), lv 26 |
| Emolga | Electric/Flying | Meren 4%; Nevelwoud 10%; Liana Drop 2 (Jungle-afdaling) 10% |
| Foongus | Grass/Poison | Krimpwereld 10% |
| Amoonguss | Grass/Poison | Astrazonas (Diepe jungle) 20%; Zwammenrijk 20% · evolutie: Foongus, lv 30 |
| Frillish | Water/Ghost | Azul Strait (Zeeroute) 4% (surfen) |
| Jellicent | Water/Ghost | Onderwater 4% (surfen) · evolutie: Frillish, lv 28 |
| Alomomola | Water | Azul Strait (Zeeroute) 1% (surfen); Galápagos 4% (Super Rod); Galápagos 1% (surfen) |
| Joltik | Bug/Electric | Waterval 5% |
| Galvantula | Bug/Electric | Krimpwereld 4%; Liana Drop 3 (Jungle-afdaling) 5%; Liana Drop 4 (Jungle-afdaling) 4% · evolutie: Joltik, lv 28 |
| Ferroseed | Grass/Steel | Cumbia Canyon (Kloven) 10%; Inti Trail 1 (Inkapad) 10% |
| Ferrothorn | Grass/Steel | Nevelwoud 5%; Kruinwoud, in de kruinen 5%; Liana Drop 2 (Jungle-afdaling) 5% · evolutie: Ferroseed, lv 30 |
| Tynamo | Electric | Waterval 40% (Super Rod); Waterval 1% (surfen); Onweersmoeras 40% (Super Rod); Onweersmoeras 5% (surfen); en 2 meer |
| Eelektrik | Electric | Yerba Road (Watervalroute) 15% (Super Rod); Onweersmoeras 15% (Super Rod); Corriente Walk (Rivierroute) 40% (Super Rod); Kruinwoud 15% (Super Rod); en 3 meer · evolutie: Tynamo, lv 24 |
| Eelektross | Electric | evolutie: Eelektrik, Thunder Stone |
| Elgyem | Cosmic | Kratervallei 10%; Ruimte 20% |
| Beheeyem | Cosmic | Psychic tempel 10%; Ruimte 10% · evolutie: Elgyem, lv 25 |
| Litwick | Ghost/Fire | Kleurenberg 5%; Inti Trail 2 (Inkapad) 10% |
| Lampent | Ghost/Fire | Spooktunnel 4%; Zwammenrijk 5% · evolutie: Litwick, lv 30 |
| Chandelure | Ghost/Fire | evolutie: Lampent, Dusk Stone |
| Cryogonal | Ice | Nevado Pass (Bergroute) 1%; Gletsjer 4%; Gletsjergrot 4% |
| Stunfisk | Ground/Electric | Meren 5% (surfen); Krimpwereld 20% (Good Rod); Onweersmoeras 60% (Good Rod); Onweersmoeras 30% (surfen); en 5 meer |
| Golett | Ground/Ghost | Kleurenberg 5%; Inti Trail 2 (Inkapad) 10%; Verlaten ruïnes 10% |
| Golurk | Ground/Ghost | Psychic tempel 10% · evolutie: Golett, lv 38 |
| Pawniard | Dark/Steel | Riel Road (Spoorroute) 10% |
| Bisharp | Dark/Steel | Yerba Road (Watervalroute) 5% · evolutie: Pawniard, lv 34 |
| Bouffalant | Normal | Wijnvallei 10%; Onweersmoeras 10%; Verdronken woud 10% |
| Rufflet | Normal/Flying | Poncho Pass (Hoge pas) 5% |
| Rufflet (regional) | Flying | Nevado Pass (Bergroute) 4% |
| Braviary | Normal/Flying | Cumbia Canyon (Kloven) 5%; Inti Trail 3 (Inkapad) 5% · evolutie: Rufflet, lv 34 |
| Heatmor | Fire | Wijnvallei 4%; Kruinwoud 10%; Liana Drop 3 (Jungle-afdaling) 10% |
| Durant | Bug/Steel | Pincho Road (Cactuswoestijn) 10%; Astrazonas (Diepe jungle) 10%; Liana Drop 3 (Jungle-afdaling) 5% |
| Deino | Dark/Dragon | Poncho Pass (Hoge pas) 1%; Inti Trail 1 (Inkapad) 1% |
| Zweilous | Dark/Dragon | Nevelwoud 1%; Kruinwoud, in de kruinen 1%; Liana Drop 2 (Jungle-afdaling) 1% · evolutie: Deino, lv 32 |
| Hydreigon | Dark/Dragon | evolutie: Zweilous, lv 64 |
| Larvesta | Bug/Fire | Pincho Road (Cactuswoestijn) 4%; Galápagos 4% |
| Volcarona | Bug/Fire | evolutie: Larvesta, lv 59 |
| Scatterbug | Bug | Meren 5% |
| Spewpa | Bug | evolutie: Scatterbug, lv 9 |
| Vivillon | Bug/Flying | evolutie: Spewpa, lv 12 |
| Flabébé (Red) | Fairy | Wijnvallei 10% |
| Floette (Red) | Fairy | Fairy wereld 20% · evolutie: Flabébé (Red), lv 19 |
| Florges (Red) | Fairy | evolutie: Floette (Red), Shiny Stone |
| Inkay | Dark/Psychic | Azul Strait (Zeeroute) 30% (surfen) |
| Malamar | Dark/Psychic | Azul Strait (Zeeroute) 15% (Super Rod); Onderwater 5% (surfen) · evolutie: Inkay, lv 30 |
| Skrelp | Poison/Water | Onderwater 30% (surfen) |
| Dragalge | Poison/Dragon | Marea Coast (Strandroute) 1% (surfen); Vissersdorp 40% (Super Rod) · evolutie: Skrelp, lv 36 |
| Clauncher | Water | Tango Coast (Kustpad) 5% (surfen) |
| Clawitzer | Water | Marea Coast (Strandroute) 4% (surfen); Vissersdorp 4% (surfen); Vissersdorp 4% (Super Rod) · evolutie: Clauncher, lv 31 |
| Sylveon | Fairy | evolutie: Eevee, level-up, kent een Fairy-move |
| Carbink | Rock/Fairy | Lagunegrot 5% |
| Goomy | Dragon | Onweersmoeras 4% |
| Sliggoo | Dragon | Tafelberg 1%; Verdronken woud 1% · evolutie: Goomy, lv 40 |
| Goodra | Dragon | evolutie: Sliggoo, lv 50, bij Rain of Sliggoo, lv 50, bij Fog |
| Phantump | Ghost/Grass | Spooktunnel 5%; Inti Trail 1 (Inkapad) 5% |
| Trevenant | Ghost/Grass | Koffiedorp 5%; Nevelwoud 4% · evolutie: Phantump, lv 30 |
| Bergmite | Ice | IJsgrot 10%; Sneeuwtoppen 10% |
| Avalugg | Ice | Gletsjergrot 10%; Gletsjer 5% · evolutie: Bergmite, lv 37 |
| Pikipek | Normal/Flying | Waterval 20% |
| Trumbeak | Normal/Flying | Inti Trail 1 (Inkapad) 10% · evolutie: Pikipek, lv 14 |
| Toucannon | Normal/Flying | Corriente Walk (Rivierroute) 5%; Liana Drop 3 (Jungle-afdaling) 4%; Liana Drop 4 (Jungle-afdaling) 1% · evolutie: Trumbeak, lv 28 |
| Grubbin | Bug | Waterval 10% |
| Charjabug | Bug/Electric | Kruinwoud 20%; Liana Drop 4 (Jungle-afdaling) 20%; Liana Drop 3 (Jungle-afdaling) 10% · evolutie: Grubbin, lv 20 |
| Vikavolt | Bug/Electric | evolutie: Charjabug, Thunder Stone |
| Oricorio (Baile) | Fire/Flying | Discogrot 20% |
| Mareanie | Poison/Water | Tango Coast (Kustpad) 5%; Vissersdorp 4% |
| Toxapex | Poison/Water | Gletsjer 5% (surfen); Gletsjer 1% (Super Rod); Marea Coast (Strandroute) 40% (Super Rod) · evolutie: Mareanie, lv 33 |
| Mudbray | Ground | Altiplano Trail (Hoogvlakte) 20%; Poncho Pass (Hoge pas) 20% |
| Mudsdale | Ground | Inti Trail 3 (Inkapad) 20% · evolutie: Mudbray, lv 30 |
| Dewpider | Water/Bug | Meren 4% (surfen); Waterval 5% (surfen); Verdronken woud 5% (surfen) |
| Araquanid | Water/Bug | Nevelwoud 5% (surfen); Onweersmoeras 1% (surfen); Rivierdorp 4% (surfen); Tafelberg 4% (surfen) · evolutie: Dewpider, lv 22 |
| Morelull | Grass/Fairy | Krimpwereld 20% |
| Shiinotic | Grass/Fairy | Fairy wereld 20%; Zwammenrijk 10% · evolutie: Morelull, lv 24 |
| Salandit | Poison/Fire | Lagunegrot 10%; Rocoto Road (Laguneroute) 5% |
| Salazzle | Poison/Fire | Galápagos 5% · evolutie: Salandit, lv 33, alleen vrouwelijk |
| Stufful | Normal/Fighting | Meren 4% |
| Bewear | Normal/Fighting | Fairy wereld 10% · evolutie: Stufful, lv 27 |
| Wimpod | Bug/Water | Tango Coast (Kustpad) 10% |
| Golisopod | Bug/Water | Gletsjer 4% (surfen); Azul Strait (Zeeroute) 1%; Vissersdorp 1% · evolutie: Wimpod, lv 30 |
| Sandygast | Ghost/Ground | Tango Coast (Kustpad) 4% |
| Palossand | Ghost/Ground | Azul Strait (Zeeroute) 1%; Marea Coast (Strandroute) 1%; Vissersdorp 1% · evolutie: Sandygast, lv 30 |
| Minior (Meteor Red) | Cosmic/Flying | Kratergrot 1%; Wolken 4%; Ruimte 5% |
| Turtonator | Fire/Dragon | Galápagos 1% |
| Mimikyu | Ghost/Fairy | Spooktunnel 1%; Zwammenrijk 4% |
| Dhelmise | Ghost/Grass | Tango Coast (Kustpad) 1% (surfen); Vissersdorp 1% (surfen) |
| Blipbug | Bug | Nevado Pass (Bergroute) 4% |
| Dottler | Bug/Cosmic | Kratervallei 4% · evolutie: Blipbug, lv 10 |
| Orbeetle | Bug/Cosmic | Hoog meer 1%; Kloofdorp 1% · evolutie: Dottler, lv 30 |
| Nickit | Dark | Altiplano Trail (Hoogvlakte) 10% |
| Thievul | Dark | Hoog meer 10%; Kloofdorp 5% · evolutie: Nickit, lv 18 |
| Wooloo | Normal | Nevado Pass (Bergroute) 20% |
| Dubwool | Normal | Kloofdorp 5% · evolutie: Wooloo, lv 24 |
| Chewtle | Water | Meren 30% (surfen); Psychic tempel 5% (surfen) |
| Drednaw | Water/Rock | Onweersmoeras 4% (surfen); Kruinwoud 30% (surfen); Corriente Walk (Rivierroute) 4% (surfen); Verdronken woud 4% (surfen) · evolutie: Chewtle, lv 22 |
| Rolycoly | Rock | Spoortunnel 10%; Lagunegrot 20% |
| Carkol | Rock/Fire | Kratergrot 10% · evolutie: Rolycoly, lv 18 |
| Coalossal | Rock/Fire | Galápagos 4% · evolutie: Carkol, lv 34 |
| Silicobra | Ground | Dulce Dunes (Woestijnroute) 5% |
| Silicobra (regional) | Ground/Electric | Locro Lagoon (Rode lagune) 10%; Rocoto Road (Laguneroute) 10% |
| Sandaconda | Ground | Pincho Road (Cactuswoestijn) 5% · evolutie: Silicobra, lv 32 |
| Cramorant | Flying/Water | Tango Coast (Kustpad) 1%; Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 4%; Vissersdorp 5% |
| Arrokuda | Water | Tango Coast (Kustpad) 30% (Old Rod) |
| Barraskewda | Water | Azul Strait (Zeeroute) 70% (Old Rod); Vissersdorp 70% (Old Rod) · evolutie: Arrokuda, lv 26 |
| Toxel | Electric/Poison | Riel Road (Spoorroute) 1% |
| Toxtricity (Amped) | Electric/Poison | Onweersmoeras 1%; Verdronken woud 1% · evolutie: Toxel, lv 30, naar nature |
| Sizzlipede | Fire/Bug | Rocoto Road (Laguneroute) 5%; Dulce Dunes (Woestijnroute) 4% |
| Centiskorch | Fire/Bug | Pincho Road (Cactuswoestijn) 5%; Galápagos 5% · evolutie: Sizzlipede, lv 28 |
| Impidimp | Dark/Fairy | Meren 5% |
| Morgrem | Dark/Fairy | evolutie: Impidimp, lv 32 |
| Grimmsnarl | Dark/Fairy | Fairy wereld 1% · evolutie: Morgrem, lv 42 |
| Perrserker | Steel | Yerba Road (Watervalroute) 4% · evolutie: Meowth (Galar), lv 28 |
| Cursola | Ghost | Zwammenrijk 4% · evolutie: Corsola (Galar), lv 38 |
| Mr. Rime | Ice/Psychic | evolutie: Mr. Mime (Galar), lv 42 |
| Pincurchin | Electric | Tango Coast (Kustpad) 1% (Super Rod); Marea Coast (Strandroute) 20% (Good Rod); Marea Coast (Strandroute) 5% (surfen) |
| Pincurchin (regional) | Poison/Rock | Gletsjer 40% (Super Rod); Tango Coast (Kustpad) 20% (Good Rod); Vissersdorp 30% (surfen) |
| Snom | Ice/Bug | IJsgrot 20% |
| Frosmoth | Ice/Bug | Poncho Pass (Hoge pas) 20%; Gletsjergrot 20%; Liana Drop 1 (Jungle-afdaling) 10% · evolutie: Snom, lv 25 |
| Eiscue | Ice | Gletsjer 10%; Gletsjergrot 10%; Sneeuwtoppen 10% |
| Dreepy | Dragon/Ghost | Kleurenberg 1% |
| Drakloak | Dragon/Ghost | Wolken 1%; Zwammenrijk 1% · evolutie: Dreepy, lv 30 |
| Dragapult | Dragon/Ghost | evolutie: Drakloak, lv 60 |
| Zarude | Dark/Grass | apart: legendaries |
| Kleavor | Bug/Rock | evolutie: Scyther, Black Augurite |
| Ursaluna | Ground/Normal | evolutie: Ursaring, Moon Stone |
| Basculegion (M) | Water/Ghost | evolutie: Basculin (White Striped), level-up, na 294 recoilschade, alleen mannelijk |
| Quaxly | Water | Hoog meer 1%; Kruinwoud 1% (surfen) |
| Quaxwell | Water | Hoog meer 1% (surfen); Orilla Walk (Meerroute) 1% (surfen) · evolutie: Quaxly, lv 16 |
| Quaquaval | Water/Fighting | Nevelwoud 1% (surfen); Rivierdorp 1% (surfen); Tafelberg 1% (surfen) · evolutie: Quaxwell, lv 36 |
| Squawkabilly (Green) | Normal/Flying | Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 10%; Corriente Walk (Rivierroute) 10% |
| Nacli | Rock | Locro Lagoon (Rode lagune) 20%; Rocoto Road (Laguneroute) 20% |
| Naclstack | Rock | Kratergrot 20% · evolutie: Nacli, lv 24 |
| Garganacl | Rock | evolutie: Naclstack, lv 38 |
| Charcadet | Fire | Lagunegrot 1%; Locro Lagoon (Rode lagune) 1%; Rocoto Road (Laguneroute) 1% |
| Armarouge | Fire/Psychic | evolutie: Charcadet, Fire Stone |
| Ceruledge | Fire/Ghost | evolutie: Charcadet, Dusk Stone |
| Wattrel | Electric/Flying | Tango Coast (Kustpad) 10%; Galápagos 20% |
| Kilowattrel | Electric/Flying | Azul Strait (Zeeroute) 10%; Marea Coast (Strandroute) 10%; Vissersdorp 20% · evolutie: Wattrel, lv 25 |
| Bramblin | Grass/Ghost | Dulce Dunes (Woestijnroute) 5%; Pincho Road (Cactuswoestijn) 10% |
| Brambleghast | Grass/Ghost | evolutie: Bramblin, level-up, na 1000 stappen |
| Capsakid | Grass | Dulce Dunes (Woestijnroute) 4%; Koffiedorp 10%; Nevelwoud 5% |
| Scovillain | Grass/Fire | evolutie: Capsakid, Fire Stone |
| Tinkatink | Fairy/Steel | Riel Road (Spoorroute) 4%; Schroothoop 1% |
| Tinkatuff | Fairy/Steel | evolutie: Tinkatink, lv 24 |
| Tinkaton | Fairy/Steel | Fairy wereld 1% · evolutie: Tinkatuff, lv 38 |
| Bombirdier | Flying/Dark | Galápagos 10%; Onweersmoeras 10%; Verdronken woud 20% |
| Finizen | Water | Tango Coast (Kustpad) 4% (surfen) |
| Palafin | Water | Galápagos 4% (surfen) · evolutie: Finizen, lv 38 |
| Orthworm | Steel | Lagunegrot 4% |
| Glimmet | Rock/Poison | Cumbia Canyon (Kloven) 10% |
| Glimmora | Rock/Poison | Tafelberg 5% · evolutie: Glimmet, lv 35 |
| Flamigo | Flying/Fighting | Locro Lagoon (Rode lagune) 10%; Rocoto Road (Laguneroute) 10% |
| Tatsugiri (Curly) | Dragon/Water | Marea Coast (Strandroute) 4% (Super Rod); Azul Strait (Zeeroute) 1% (Super Rod); Vissersdorp 1% (Super Rod) |
| Annihilape | Fighting/Ghost | evolutie: Primeape, level-up, Rage Fist 20x gebruikt |
| Kingambit | Dark/Steel | evolutie: Bisharp, lv 55 |
| Frigibax | Dragon/Ice | IJsgrot 1%; Sneeuwtoppen 1% |
| Arctibax | Dragon/Ice | Gletsjer 1%; Gletsjergrot 1% · evolutie: Frigibax, lv 35 |
| Baxcalibur | Dragon/Ice | evolutie: Arctibax, lv 54 |
| Gimmighoul | Ghost | Kleurenberg 1%; Inti Trail 2 (Inkapad) 1% |
| Gholdengo | Steel/Ghost | evolutie: Gimmighoul, lv 55 of Gimmighoul (Roaming), lv 55 |
| Poltchageist | Grass/Ghost | Wijnvallei 1% |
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
| Cuychu | Normal | Kloofdorp 10% · evolutie: Cuyby, lv 20 |
| Tillegs | Bug | Altiplano Trail (Hoogvlakte) 5% |
| Harvestilt | Bug/Ground | Kloofdorp 10% · evolutie: Tillegs, lv 22 |
| Kiskiddo | Normal/Flying | Altiplano Trail (Hoogvlakte) 20% |
| Princadee | Fire/Flying | Kloofdorp 10% · evolutie: Kiskiddo, lv 18 |
| Sunperor | Fire/Psychic | evolutie: Princadee, level-up, kent Crown Flare |
| Zapacha | Electric | Altiplano Trail (Hoogvlakte) 4%; Kloofdorp 4% |
| Hummlet | Flying | Nevado Pass (Bergroute) 5% |
| Soulibri | Ghost/Flying | Koffiedorp 4%; Kruinwoud, in de kruinen 5%; Inti Trail 1 (Inkapad) 4% · evolutie: Hummlet, lv 26, ’s nachts |
| Picapau | Electric/Flying | Waterval 10%; Liana Drop 4 (Jungle-afdaling) 10%; Astrazonas (Diepe jungle) 5% |
| Picaraio | Electric/Flying | evolutie: Picapau, Thunder Stone |
| Pupoodle | Bug/Normal | Orilla Walk (Meerroute) 5% |
| Purrpillar | Bug/Fairy | Koffiedorp 1%; Liana Drop 2 (Jungle-afdaling) 5%; Tafelberg 4% · evolutie: Pupoodle, lv 18 |
| Lanymph | Bug/Fairy | apart: evolutie op een plek, nog niet in de code |
| Bootoo | Ghost/Normal | Waterval 4%; Astrazonas (Diepe jungle) 4%; Corriente Walk (Rivierroute) 4% |
| Globsnail | Ice | IJsgrot 4% |
| Clionice | Ice | Gletsjer 10%; Sneeuwtoppen 4% · evolutie: Globsnail, lv 24 |
| Cryomet | Ice/Cosmic | evolutie: Clionice, lv 44 |
| Chiselcub | Rock | Kleurenberg 10%; Poncho Pass (Hoge pas) 5% |
| Mosaguar | Rock | Cumbia Canyon (Kloven) 5%; Inti Trail 3 (Inkapad) 4% · evolutie: Chiselcub, lv 30 |
| Gumfish | Water | Rocoto Road (Laguneroute) 41% (Super Rod); Locro Lagoon (Rode lagune) 40% (Super Rod); Locro Lagoon (Rode lagune) 5% (surfen); Orilla Walk (Meerroute) 15% (Super Rod); en 1 meer |
| Blobble | Water | Hoog meer 15% (Super Rod); Meren 40% (Super Rod); Krimpwereld 40% (Super Rod); Waterval 4% (Super Rod); en 3 meer · evolutie: Gumfish, lv 30 |
| Scrapstack | Steel | Spoortunnel 1%; Schroothoop 10% |
| Wagogogon | Steel/Ghost | evolutie: Scrapstack, lv 15, Ghost-type in het team |
| Hexpress | Steel/Ghost | evolutie: Wagogogon, lv 50 |
| Pitaling | Grass/Dragon | Marea Coast (Strandroute) 5%; Inti Trail 1 (Inkapad) 5% |
| Pitaleap | Grass/Dragon | Koffiedorp 5%; Liana Drop 2 (Jungle-afdaling) 4% · evolutie: Pitaling, lv 32 |
| Pitarex | Grass/Dragon | evolutie: Pitaleap, lv 48 |
| Axolaunch | Fire/Fairy | Discogrot 1%; Wolken 4% |
| Pyrowyrm | Fire/Fairy | Wolken 1% · evolutie: Axolaunch, lv 35 |
| Sipmate | Grass/Water | Orilla Walk (Meerroute) 5% |
| Rowmate | Grass/Water | Onweersmoeras 5%; Verdronken woud 5% · evolutie: Sipmate, lv 26 |
| Flytron | Bug/Electric | Riel Road (Spoorroute) 10%; Glitch city 10% |
| Buzzquito | Poison/Electric | Glitch city 10% · evolutie: Flytron, lv 30 |
| Impyre | Fire/Dark | Lagunegrot 4%; Locro Lagoon (Rode lagune) 1% |
| Blasphlamous | Fire/Dark | Galápagos 1% · evolutie: Impyre, lv 32 |
| Gnomini | Fairy | Altiplano Trail (Hoogvlakte) 1% |
| Gnomad | Fairy | Kloofdorp 1% · evolutie: Gnomini, lv 20 |
| Gnometrotter (Rock) | Fairy/Rock | apart: evolutie op een plek, nog niet in de code |
| Gnometrotter (Ice) | Fairy/Ice | apart: evolutie op een plek, nog niet in de code |
| Gnometrotter (Grass) | Fairy/Grass | apart: evolutie op een plek, nog niet in de code |
| Sputnot | Steel/Cosmic | Kratergrot 10%; Kratervallei 10%; Wolken 10% |
| Orbiwatch | Steel/Cosmic | Wolken 5%; Ruimte 5% · evolutie: Sputnot, lv 30 |
| Cosmodome | Steel/Cosmic | evolutie: Orbiwatch, lv 55 |
| Stellet | Dragon/Cosmic | Kratervallei 1%; Ruimte 4% |
| Supernyx | Dragon/Cosmic | Ruimte 4% · evolutie: Stellet, lv 33 |
| Singulord | Dragon/Cosmic | evolutie: Supernyx, lv 55 |
| Capybarrel | Normal | Meren 10%; Onweersmoeras 20%; Verdronken woud 20% |
| Capykart | Normal | evolutie: Capybarrel, level-up, kent Rollout |
| Huacasa | Ghost/Rock | apart: static |
| Hornlet | Normal | Wijnvallei 20% |
| Impalar | Normal/Steel | evolutie: Hornlet, lv 18 |
| Kudoro | Normal/Steel | Pincho Road (Cactuswoestijn) 4% · evolutie: Impalar, lv 36 |
| Missingraph. | Electric | Glitch city 5% |
| Errorlog | Electric/Bug | Glitch city 4% · evolutie: Missingraph., lv 28 |
| Malhydra | Electric/Bug | evolutie: Errorlog, lv 40, Errorlog in het team |
| Guaraneye | Grass/Ghost | Yerba Road (Watervalroute) 10% |
| Guarangle | Grass/Ghost | Corriente Walk (Rivierroute) 20%; Kruinwoud 20%; Liana Drop 3 (Jungle-afdaling) 20% · evolutie: Guaraneye, lv 32 |
| Sloshie | Ice | IJsgrot 10% |
| Saunowman | Ice/Fire | Gletsjer 20%; Sneeuwtoppen 20% · evolutie: Sloshie, lv 20 |
| Yetitowel | Ice/Fire | Gletsjergrot 4%; Liana Drop 1 (Jungle-afdaling) 4% · evolutie: Saunowman, lv 38 |
| Stinkling | Poison/Dark | Waterval 5% |
| Hoatoxin | Poison/Dark | Onweersmoeras 5%; Verdronken woud 4% · evolutie: Stinkling, lv 32 |
| Grainglass | Ground/Psychic | Kratervallei 4% |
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
| Hauntflare | Cosmic/Poison | Ruimte 10% · evolutie: Dustly, lv 25 |
| Gengas | Cosmic/Poison | Ruimte 1% · evolutie: Hauntflare, lv 37 |
| Harpiary | Steel/Flying | Corriente Walk (Rivierroute) 5%; Kruinwoud 5%; Liana Drop 4 (Jungle-afdaling) 4% · evolutie: Rufflet (regional), lv 34 |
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
| Oricorio (Cumbia) | Discogrot 5%; Azul Strait (Zeeroute) 5%; Vissersdorp 10% |
| Oricorio (Tango) | Discogrot 4% |
| Oricorio (Samba) | Discogrot 5%; Corriente Walk (Rivierroute) 10% |
| Deerling (Summer) | Wijnvallei 10% |
| Deerling (Autumn) | Meren 10% |
| Deerling (Winter) | Poncho Pass (Hoge pas) 10% |
| Squawkabilly (Blue) | Marea Coast (Strandroute) 5%; Azul Strait (Zeeroute) 4%; Vissersdorp 4% |
| Squawkabilly (Yellow) | Tango Coast (Kustpad) 5%; Azul Strait (Zeeroute) 5%; Marea Coast (Strandroute) 1%; Vissersdorp 5% |
| Squawkabilly (White) | Koffiedorp 10%; Nevelwoud 10%; Tafelberg 10% |
| Poltchageist (Artisan) | Psychic tempel 1%; Inti Trail 2 (Inkapad) 1%; Verlaten ruïnes 1% |
| Basculin (Blue Striped) | Yerba Road (Watervalroute) 40% (Super Rod); Waterval 15% (Super Rod); Onweersmoeras 20% (Good Rod); Corriente Walk (Rivierroute) 60% (Good Rod); en 4 meer |
| Basculin (White Striped) | Meren 20% (Good Rod); Wijnvallei 20% (Good Rod); Krimpwereld 60% (Good Rod); Waterval 60% (Good Rod); en 6 meer |
| Tatsugiri (Droopy) | Azul Strait (Zeeroute) 4% (Super Rod); Galápagos 15% (Super Rod) |
| Tatsugiri (Stretchy) | Marea Coast (Strandroute) 1% (Super Rod); Galápagos 1% (Super Rod) |
| Gimmighoul (Roaming) | Spooktunnel 4%; Inti Trail 2 (Inkapad) 4%; Verlaten ruïnes 4% |
| Flabébé (Yellow) | Wijnvallei 5% |
| Flabébé (Orange) | Koffiedorp 10% |
| Flabébé (Blue) | Koffiedorp 10% |
| Flabébé (White) | Fairy wereld 4% |
| Oricorio (Pom Pom) | Discogrot 4% |
| Oricorio (Pau) | Discogrot 10%; Fairy wereld 10% |
| Oricorio (Sensu) | Discogrot 10%; Spooktunnel 10% |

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
| Black Augurite | Kleavor | Galápagos |
| Dragon Scale | Kingdra | Azul Strait (Zeeroute) |
| Dubious Disc | Porygon-Z | Glitch city |
| Dusk Stone | Ceruledge, Chandelure, Mismagius, Ursaluna (Bloodmoon) | Spooktunnel, Gletsjergrot |
| Fire Stone | Scovillain, Armarouge, Flareon, Vileplume (regional), Arcanine, Ninetales | Lagunegrot, Galápagos, Cumbia Canyon (Kloven) |
| Ice Stone | Glaceon, Mr. Mime (Galar), Poliwrath (regional) | Gletsjer, IJsgrot, Poncho Pass (Hoge pas) |
| Kings Rock | Politoed, Slowking, Slowking (Galar) | Tango Coast (Kustpad) |
| Leaf Stone | Leafeon, Exeggutor, Vileplume, Victreebel | Oerwouddorp, Wijnvallei, Kruinwoud, Nevelwoud, Switi Moksi City (Smeltkroes) |
| Masterpiece Teacup | Sinistcha (Masterpiece) | Psychic tempel |
| Metal Coat | Scizor | Spoortunnel, Schroothoop |
| Moon Stone | Clefable, Ursaluna | Fairy wereld, Kratervallei, Zwammenrijk, Kratergrot, Pickup |
| Oval Stone | Chansey | Orilla Walk (Meerroute) |
| Prism Scale | Milotic | Hoog meer |
| Razor Claw | Weavile | Poncho Pass (Hoge pas) |
| Razor Fang | Gliscor | Cumbia Canyon (Kloven) |
| Reaper Cloth | Dusknoir | Spooktunnel |
| Shiny Stone | Florges (Blue), Florges (Orange), Florges (Red), Florges (White), Florges (Yellow), Cinccino, Starmie (regional) | Fairy wereld, Kleurenberg |
| Sun Stone | Bellossom, Ludicolo (regional), Sunflora | San Picante (Woestijndorp), Pickup |
| Thunder Stone | Vikavolt, Eelektross, Jolteon, Magnezone, Picaraio, Raichu, Starmie | Yerba Road (Watervalroute), Onweersmoeras, Spoortunnel |
| Unremarkable Teacup | Sinistcha | Wijnvallei |
| Upgrade | Porygon2 | Glitch city |
| Water Stone | Vaporeon, Ludicolo, Poliwrath, Cloyster, Starmie | Meren, Waterval, Watervalstad |
