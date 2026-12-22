# Singles-toernooi (22 dec)

Jordi: "doe een singles simulatie van alle nieuwe pokemon tegen elkaar [...] laat iedereen 10 keer tegen elkaar vechten". Uitslagpagina: https://claude.ai/artifact/YWwrvbqt8nFmR9fndB8erj

- **Opzet:** 137 soorten, elk paar 10× (5× per kant) = 93.160 gevechten, één tegen één, lv 100, IV 31, AI aan beide kanten (`AI_FLAG_SMART_TRAINER`), gelijkspel na 100 beurten (nooit nodig geweest; langste gevecht 67 beurten). Dubbele KO = gelijkspel.
- **Sets:** gezocht met ±148.000 proefgevechten in de gevechtsmotor zelf (training vroeg gestopt). Geen OHKO-, zelfvernietigings- en evasionmoves.
- **Elo:** Bradley-Terry over alle uitslagen, gemiddelde 1500. Tiers op winstpercentage (S 75, A 62,5, B 50, C 37,5, D 25).
- **Correctie (22 dec):** dit toernooi draaide op de avondklok (Crimson Moon x1,5; overdag Lunacrim ±76% in plaats van 86%) en de setzoeker miste goede sets: Pyrowyrm haalt 77% met Pixilate, Nasty Plot, Boomburst en Focus Sash, Cryomet 65% met Choice Band. Nasty Plot en Roost voegen bij Bootoo niets toe.
- **Beperking:** 1v1 zegt weinig over teamgevechten (geen wissels, hazards of teamabilities; Focus Sash, slaap en Destiny Bond extra sterk). De versnelde ROM is niet naast een onversnelde gelegd.
- **Opnieuw draaien:** `tools/grounded/toernooi/README.md`.

| # | Pokémon | Type | Tier | Elo | % | W-V-G | Item | Ability | Moves | Beste winst | Beste verlies |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mamallpa | Ground/Fairy | S | 2045 | 93,3 | 1245-66-49 | Expert Belt | Reap and Sow | Calm Mind, Return to Earth, Fleur Cannon, Power Gem | Lunacrim (#2) 7-3-0 | Guarangle (#21) 1-2-7 |
| 2 | Lunacrim | Rock/Cosmic | S | 1887 | 85,6 | 1153-184-23 | Focus Sash | Levitate | Morning Sun, Hypnosis, Crimson Moon, Power Gem | Shuppetto (#4) 6-4-0 | Regiaqua (#8) 4-5-1 |
| 3 | Pumakay | Grass/Psychic | S | 1868 | 84,4 | 1121-186-53 | Rocky Helmet | Living Realm | Calm Mind, Synthesis, Psychic, Reclaim | Mamallpa (#1) 8-2-0 | Wagogogon (#81) 4-5-1 |
| 4 | Shuppetto | Ghost/Dark | S | 1837 | 82,2 | 1102-225-33 | Choice Band | Prankster | Jump Scare, Overkill, Gunk Shot, Double-Edge | Pumakay (#3) 10-0-0 | Lunacrim (#2) 4-6-0 |
| 5 | Singulord | Dragon/Cosmic | S | 1835 | 82,1 | 1111-238-11 | White Herb | Gravity Well | Moonlight, Shadow Ball, Event Horizon, Draco Meteor | Mamallpa (#1) 9-0-1 | Regiaqua (#8) 4-6-0 |
| 6 | Cosmodome | Steel/Cosmic | S | 1824 | 81,2 | 1074-225-61 | Choice Specs | Download | Orbital Strike, Steel Beam, Power Gem, Zap Cannon | Pumakay (#3) 10-0-0 | Guarangle (#21) 0-1-9 |
| 7 | Yakuray | Water/Ghost | S | 1814 | 80,4 | 1080-252-28 | Weakness Policy | Lower Realm | Jump Scare, Waterfall, Earthquake, Heavy Slam | Singulord (#5) 10-0-0 | Cholucha (#28) 4-6-0 |
| 8 | Regiaqua | Water | S | 1805 | 79,8 | 1057-247-56 | Choice Band | Clear Body | Wave Crash, Superpower, Earthquake, Stone Edge | Lunacrim (#2) 5-4-1 | Pecklith (#91) 2-3-5 |
| 9 | Krassault | Water/Steel | S | 1791 | 78,6 | 1057-280-23 | Choice Specs | Artillery | Double Barrel, Octazooka, Moonblast, Sludge Bomb | Pumakay (#3) 10-0-0 | Moonkey (#82) 2-8-0 |
| 10 | Harpiary | Steel/Flying | S | 1787 | 78,2 | 1024-256-80 | Focus Sash | Tough Claws | Brave Bird, Close Combat, Return, Sucker Punch | Shuppetto (#4) 5-3-2 | Volugo (#46) 0-1-9 |
| 11 | Solclipse | Rock/Cosmic | S | 1763 | 76,2 | 988-276-96 | Assault Vest | Drought | Re-entry, Flare Blitz, Solar Blade, Accelerock | Lunacrim (#2) 7-3-0 | Hitmongroove (#57) 4-6-0 |
| 12 | Alakazam (regional) | Dark/Psychic | S | 1757 | 75,6 | 1023-326-11 | Choice Specs | Prankster | Psychic, Pick a Card, Focus Blast, Dazzling Gleam | Pumakay (#3) 8-2-0 | Singulord (#5) 4-6-0 |
| 13 | Sunperor | Fire/Psychic | S | 1755 | 75,5 | 1014-321-25 | Focus Sash | Drought | Agility, Flamethrower, Extrasensory, Boomburst | Pumakay (#3) 8-2-0 | Huacasa (#14) 4-6-0 |
| 14 | Huacasa | Ghost/Rock | A | 1747 | 74,8 | 1005-331-24 | Weakness Policy | Solid Rock | Power Gem, Toxic, Shadow Ball, Laser Beam | Yakuray (#7) 9-1-0 | Lunacrim (#2) 4-6-0 |
| 15 | Hitmonchan (regional) | Ice | A | 1733 | 73,5 | 988-349-23 | Focus Sash | Iron Fist | Ice Breaker, Close Combat, Earthquake, Stone Edge | Pumakay (#3) 7-1-2 | Volugo (#46) 0-1-9 |
| 16 | Bootoo | Ghost/Normal | A | 1726 | 72,8 | 976-356-28 | Sitrus Berry | Ill Omen | Nasty Plot, Roost, Boomburst, Shadow Ball | Yakuray (#7) 9-1-0 | Kudoro (#38) 4-6-0 |
| 17 | Regicosmo | Cosmic | A | 1724 | 72,6 | 974-359-27 | Power Herb | Clear Body | Thunder Wave, Meteor Beam, Earth Power, Focus Blast | Mamallpa (#1) 10-0-0 | Regiaqua (#8) 4-6-0 |
| 18 | Krickestro | Bug/Fairy | A | 1719 | 72,1 | 961-360-39 | Focus Sash | Technician | Swords Dance, Rest, Twineedle, Play Rough | Pumakay (#3) 10-0-0 | Lunacrim (#2) 4-6-0 |
| 19 | Hexpress | Steel/Ghost | A | 1718 | 72,0 | 955-356-49 | Leftovers | Speed Boost | Sunny Day, Gear Grind, Jump Scare, Head Smash | Pumakay (#3) 7-1-2 | Harpiary (#10) 4-6-0 |
| 20 | Gnometrotter (Rock) | Fairy/Rock | A | 1714 | 71,7 | 935-346-79 | Weakness Policy | Sand Stream | Rain Dance, Head Smash, Play Rough, Earthquake | Singulord (#5) 7-1-2 | Huacasa (#14) 4-6-0 |
| 21 | Guarangle | Grass/Ghost | A | 1712 | 71,4 | 938-355-67 | Assault Vest | Caffeine Kick | Wood Hammer, Jump Scare, Sucker Punch, Power Whip | Mamallpa (#1) 2-1-7 | Lunacrim (#2) 0-1-9 |
| 22 | Terroraxe | Rock/Fighting | A | 1708 | 71,1 | 952-379-29 | Assault Vest | Sharpness | Head Smash, Sacred Sword, Mighty Cleave, X-Scissor | Lunacrim (#2) 8-2-0 | Gnometrotter (Grass) (#65) 0-1-9 |
| 23 | Bibuilder | Water/Fighting | A | 1699 | 70,2 | 860-311-189 | Choice Scarf | Foundation | Wave Crash, Superpower, High Horsepower, Crunch | Cosmodome (#6) 8-0-2 | Glyptitan (#48) 1-2-7 |
| 24 | Mainglass | Ground/Psychic | A | 1699 | 70,1 | 921-373-66 | Life Orb | Dimensional Warp | Protect, Earth Power, Psycho Boost, Power Gem | Singulord (#5) 10-0-0 | Pitarex (#72) 0-2-8 |
| 25 | Vigiloot | Dark | A | 1694 | 69,7 | 946-410-4 | Choice Band | Super Luck | Overkill, Close Combat, Stone Edge, Play Rough | Cosmodome (#6) 9-0-1 | Pumakay (#3) 4-6-0 |
| 26 | Kunturay | Fire/Flying | A | 1693 | 69,6 | 927-395-38 | Leftovers | Upper Realm | Flare Blitz, Sunfall, Stone Edge, Iron Head | Pumakay (#3) 10-0-0 | Starmie (regional) (#34) 4-6-0 |
| 27 | Malhydra | Electric/Bug | A | 1689 | 69,2 | 935-414-11 | Lum Berry | Type Error | Rest, Disable, Bug Buzz, Thunder | Cosmodome (#6) 8-0-2 | Terroraxe (#22) 4-6-0 |
| 28 | Cholucha | Fighting | A | 1678 | 68,1 | 910-419-31 | Assault Vest | Stamina | Close Combat, Earthquake, Ice Punch, Stone Edge | Yakuray (#7) 6-4-0 | Singulord (#5) 4-6-0 |
| 29 | Mr. Prime | Fighting/Psychic | A | 1677 | 68,0 | 908-419-33 | Lum Berry | Filter | Swords Dance, Close Combat, Dim Mak, Sucker Punch | Alakazam (regional) (#12) 6-4-0 | Bootoo (#16) 4-6-0 |
| 30 | Poliwrath (regional) | Ice/Poison | A | 1671 | 67,4 | 909-436-15 | Focus Sash | Poison Touch | Belly Drum, Ice Hammer, Gunk Shot, Close Combat | Pumakay (#3) 5-3-2 | Sunperor (#13) 4-6-0 |
| 31 | Mosaguar | Rock | A | 1667 | 66,9 | 907-447-6 | Focus Sash | Rock Head | Head Smash, Earthquake, Play Rough, Body Press | Shuppetto (#4) 6-4-0 | Singulord (#5) 4-6-0 |
| 32 | Batango | Electric/Flying | A | 1665 | 66,8 | 896-440-24 | Sitrus Berry | Contrary | Slack Off, Toxic, Updraft, Discharge | Krassault (#9) 10-0-0 | Pumakay (#3) 4-6-0 |
| 33 | Altaria (regional) | Electric/Dragon | A | 1657 | 66,0 | 887-453-20 | Rocky Helmet | Static | Roost, Feather Dance, Thunderbolt, Dragon Pulse | Shuppetto (#4) 9-1-0 | Terroraxe (#22) 4-5-1 |
| 34 | Starmie (regional) | Fairy/Psychic | A | 1657 | 65,9 | 880-447-33 | Sitrus Berry | Natural Cure | Psychic, Dazzling Gleam, Swift, Power Gem | Alakazam (regional) (#12) 7-3-0 | Skinguin (#51) 0-1-9 |
| 35 | Claydol (regional) | Rock/Psychic | A | 1656 | 65,8 | 887-456-17 | Assault Vest | Solid Rock | Petrify, Earth Power, Ice Beam, Psychic | Lunacrim (#2) 10-0-0 | Huacasa (#14) 4-6-0 |
| 36 | Cuychu | Normal | A | 1656 | 65,8 | 886-456-18 | Loaded Dice | Fluffy | Tickle, Return, Slack Off, Bullet Seed | Shuppetto (#4) 9-1-0 | Alakazam (regional) (#12) 4-6-0 |
| 37 | Sunova | Grass/Cosmic | A | 1652 | 65,4 | 877-458-25 | Leftovers | Mega Sol | Grass Whistle, Zenith, Petal Dance, Flamethrower | Yakuray (#7) 7-3-0 | Lunacrim (#2) 4-6-0 |
| 38 | Kudoro | Normal/Steel | A | 1650 | 65,2 | 864-450-46 | Choice Band | Intimidate | Double-Edge, Earthquake, Iron Head, Close Combat | Shuppetto (#4) 9-1-0 | Batango (#32) 4-5-1 |
| 39 | Soulibri | Ghost/Flying | A | 1649 | 65,1 | 875-464-21 | Focus Sash | Infiltrator | Agility, Rest, Hurricane, Shadow Ball | Shuppetto (#4) 10-0-0 | Mr. Prime (#29) 4-6-0 |
| 40 | Hoatoxin | Poison/Dark | A | 1649 | 65,1 | 878-468-14 | Lum Berry | Merciless | Roost, Feather Dance, Sludge Wave, Dark Pulse | Shuppetto (#4) 10-0-0 | Skinguin (#51) 3-4-3 |
| 41 | Muk (regional) | Poison/Ground | A | 1645 | 64,7 | 868-469-23 | Weakness Policy | Earth Eater | Gunk Shot, Bulldoze, Drain Punch, Shadow Sneak | Solclipse (#11) 6-0-4 | Batango (#32) 4-6-0 |
| 42 | Ludicolo (gaucho) | Ground/Fighting | A | 1641 | 64,2 | 861-475-24 | Expert Belt | Intimidate | Swords Dance, Headlong Rush, Superpower, Stone Edge | Yakuray (#7) 9-1-0 | Gnomad (#106) 0-1-9 |
| 43 | Vileplume (regional) | Water/Fire | A | 1638 | 63,9 | 855-477-28 | Sitrus Berry | Hydrothermal | Synthesis, Will-O-Wisp, Eruption, Scald | Harpiary (#10) 10-0-0 | Mainglass (#24) 4-6-0 |
| 44 | Harvestilt | Bug/Ground | A | 1636 | 63,7 | 854-481-25 | Assault Vest | Long Reach | High Horsepower, X-Scissor, Stone Edge, Heavy Slam | Lunacrim (#2) 6-4-0 | Gnometrotter (Rock) (#20) 4-5-1 |
| 45 | Capykart | Normal | A | 1633 | 63,3 | 841-478-41 | Assault Vest | Own Tempo | Strength, Wood Hammer, High Horsepower, Extreme Speed | Pumakay (#3) 7-2-1 | Starmie (regional) (#34) 4-6-0 |
| 46 | Volugo | Electric/Flying | A | 1630 | 63,1 | 790-433-137 | Rocky Helmet | Reckless | Charm, Brave Bird, Volt Tackle, Iron Head | Yakuray (#7) 6-0-4 | Batango (#32) 4-6-0 |
| 47 | Curiqui | Psychic/Cosmic | B | 1622 | 62,2 | 822-490-48 | Leftovers | Healer | Calm Mind, Recover, Moonblast, Psychic | Harpiary (#10) 9-1-0 | Muk (regional) (#41) 4-6-0 |
| 48 | Glyptitan | Rock/Normal | B | 1620 | 62,0 | 817-490-53 | Leftovers | Carapace | Iron Defense, Head Smash, Body Press, High Horsepower | Sunperor (#13) 9-1-0 | Guarangle (#21) 0-1-9 |
| 49 | Errorlog | Electric/Bug | B | 1620 | 62,0 | 836-510-14 | Eviolite | Type Error | Machine Learning, Zap Cannon, Bug Buzz, Laser Beam | Cosmodome (#6) 7-3-0 | Mainglass (#24) 4-6-0 |
| 50 | Blasphlamous | Fire/Dark | B | 1612 | 61,1 | 826-523-11 | Sitrus Berry | Right of Might | Nasty Plot, Rest, Fire Blast, Fiery Wrath | Shuppetto (#4) 8-2-0 | Alakazam (regional) (#12) 4-6-0 |
| 51 | Skinguin | Ice/Water | B | 1602 | 60,1 | 573-299-488 | Weakness Policy | Slush Rush | Destiny Bond, Ice Punch, Liquidation, Brave Bird | Kunturay (#26) 10-0-0 | Mamallpa (#1) 2-3-5 |
| 52 | Rowmate | Grass/Water | B | 1598 | 59,6 | 790-529-41 | Sitrus Berry | Hospitality | Pollen Haze, Water Spout, Ice Beam, Energy Ball | Regiaqua (#8) 10-0-0 | Hoatoxin (#40) 4-6-0 |
| 53 | Ledinaut | Bug/Cosmic | B | 1596 | 59,4 | 785-528-47 | Focus Sash | Last Hope | Agility, Supernova, Lunge, Close Combat | Cosmodome (#6) 10-0-0 | Shuppetto (#4) 4-6-0 |
| 54 | Pincurchin (regional) | Poison/Rock | B | 1596 | 59,4 | 799-543-18 | Weakness Policy | Contact Mine | Stone Edge, Earthquake, Poison Jab, Sucker Punch | Harpiary (#10) 10-0-0 | Mr. Mime (regional) (#66) 4-5-1 |
| 55 | Alphyena | Dark/Fighting | B | 1594 | 59,2 | 796-545-19 | Expert Belt | Intimidate | Pack Howl, Close Combat, Overkill, Psychic Fangs | Shuppetto (#4) 10-0-0 | Pincurchin (regional) (#54) 1-4-5 |
| 56 | Gnometrotter (Ice) | Fairy/Ice | B | 1593 | 59,1 | 792-545-23 | Lum Berry | Snow Warning | Bulk Up, Rest, Ice Hammer, Earthquake | Krickestro (#18) 10-0-0 | Gloom (regional) (#70) 4-6-0 |
| 57 | Hitmongroove | Fighting/Ground | B | 1591 | 58,8 | 792-552-16 | Lum Berry | Rhythmic | High Jump Kick, Batucada, Stone Edge, Sucker Punch | Lunacrim (#2) 9-1-0 | Skinguin (#51) 0-1-9 |
| 58 | Dundragoon | Dragon/Normal | B | 1590 | 58,8 | 790-551-19 | Weakness Policy | Comatose | Milk Drink, Glare, Outrage, Earthquake | Pumakay (#3) 8-2-0 | Huacasa (#14) 4-6-0 |
| 59 | Yetitowel | Ice/Fire | B | 1585 | 58,2 | 754-530-76 | Choice Band | Thick Fat | Ice Hammer, Superpower, Flare Blitz, Ice Shard | Singulord (#5) 7-3-0 | Volugo (#46) 1-2-7 |
| 60 | Brainglass | Ground/Psychic | B | 1583 | 58,0 | 782-565-13 | Eviolite | Analytic | Psychic Noise, Earth Power, Power Gem, Time Stop | Lunacrim (#2) 7-3-0 | Volugo (#46) 3-4-3 |
| 61 | Blobble | Water | B | 1581 | 57,8 | 778-566-16 | Sitrus Berry | Oblivious | Acid Armor, Rest, Waterfall, Body Press | Regiaqua (#8) 8-2-0 | Errorlog (#49) 4-6-0 |
| 62 | Salticonda | Ground/Electric | B | 1577 | 57,3 | 772-573-15 | Weakness Policy | Shed Skin | Coil, Rest, Earthquake, Salt Cure | Hexpress (#19) 9-1-0 | Capykart (#45) 4-5-1 |
| 63 | Lanymph | Bug/Fairy | B | 1575 | 57,1 | 769-576-15 | Sitrus Berry | Serene Grace | Thunder Wave, Strange Steam, Moonblast, Bug Buzz | Alakazam (regional) (#12) 10-0-0 | Yakuray (#7) 4-6-0 |
| 64 | Oricorio (tango) | Dark/Flying | B | 1571 | 56,7 | 760-578-22 | Sitrus Berry | Intimidate | Calm Mind, Roost, Hurricane, Dark Pulse | Shuppetto (#4) 7-3-0 | Hornlet (#130) 4-5-1 |
| 65 | Gnometrotter (Grass) | Fairy/Grass | B | 1569 | 56,5 | 724-548-88 | Rocky Helmet | Pollen Season | Wood Hammer, Earthquake, Hiking Trail, Brick Break | Regiaqua (#8) 10-0-0 | Shuppetto (#4) 0-1-9 |
| 66 | Mr. Mime (regional) | Fighting/Psychic | B | 1560 | 55,4 | 743-595-22 | Eviolite | Technician | Bulk Up, Close Combat, Dim Mak, Return | Solclipse (#11) 9-1-0 | Claydol (regional) (#35) 4-6-0 |
| 67 | Gengas | Cosmic/Poison | B | 1551 | 54,5 | 731-609-20 | Weakness Policy | Levitate | Trick Room, Moonblast, Fire Blast, Psychic | Harpiary (#10) 10-0-0 | Guarangle (#21) 4-6-0 |
| 68 | Llamauler | Fighting | B | 1548 | 54,2 | 726-612-22 | Eviolite | Stamina | Bulk Up, Close Combat, Knock Off, Stone Edge | Regiaqua (#8) 6-4-0 | Krassault (#9) 4-6-0 |
| 69 | DJ Rotom | Electric/Steel | B | 1547 | 54,1 | 729-618-13 | Focus Sash | Levitate | Machine Learning, Rest, Thunderbolt, Seltzer Surge | Yakuray (#7) 10-0-0 | Shuppetto (#4) 4-6-0 |
| 70 | Gloom (regional) | Water/Fire | B | 1543 | 53,6 | 719-621-20 | Eviolite | Stench | Synthesis, Will-O-Wisp, Surf, Fire Blast | Alakazam (regional) (#12) 6-4-0 | Solclipse (#11) 4-6-0 |
| 71 | Supernyx | Dragon/Cosmic | B | 1542 | 53,5 | 717-622-21 | Eviolite | Gravity Well | Substitute, Moonblast, Power Gem, Flamethrower | Cosmodome (#6) 10-0-0 | Regicosmo (#17) 4-6-0 |
| 72 | Pitarex | Grass/Dragon | B | 1534 | 52,6 | 644-573-143 | Focus Sash | Jungle Runner | Spiky Shield, Outrage, Head Smash, Wood Hammer | Singulord (#5) 10-0-0 | Princadee (#86) 0-1-9 |
| 73 | Hitmonlee (regional) | Fire | B | 1534 | 52,6 | 692-622-46 | Expert Belt | Unburden | Swords Dance, Bicycle Kick, High Jump Kick, Earthquake | Alakazam (regional) (#12) 6-4-0 | Pumakay (#3) 4-6-0 |
| 74 | Buzzquito | Poison/Electric | B | 1533 | 52,5 | 699-630-31 | Focus Sash | Poison Touch | Rest, Gunk Shot, Supercell Slam, X-Scissor | Yakuray (#7) 9-1-0 | Bibuilder (#23) 2-3-5 |
| 75 | Picaraio | Electric/Flying | B | 1530 | 52,1 | 687-629-44 | Leftovers | Lightning Rod | Roost, Charm, Brave Bird, Wild Charge | Shuppetto (#4) 7-3-0 | Soulibri (#39) 4-6-0 |
| 76 | Jynx (regional) | Fairy/Dark | B | 1518 | 50,8 | 684-662-14 | Focus Sash | Forewarn | Reflect, Siren Song, Moonblast, Dazzling Gleam | Shuppetto (#4) 9-1-0 | Oricorio (samba) (#79) 4-6-0 |
| 77 | Kadabra (regional) | Dark/Psychic | B | 1516 | 50,6 | 678-662-20 | Eviolite | Prankster | Nasty Plot, Psychic, Dark Pulse, Dazzling Gleam | Huacasa (#14) 9-1-0 | Lunacrim (#2) 4-6-0 |
| 78 | Oricorio (cumbia) | Water/Flying | B | 1515 | 50,5 | 674-660-26 | Focus Sash | Swift Swim | Surf, Updraft, Jump Scare, U-turn | Huacasa (#14) 10-0-0 | Cholucha (#28) 4-6-0 |
| 79 | Oricorio (samba) | Grass/Flying | B | 1514 | 50,4 | 679-668-13 | Focus Sash | Dancer | Petal Dance, Hurricane, Energy Ball, Updraft | Shuppetto (#4) 10-0-0 | Brainglass (#60) 4-6-0 |
| 80 | Orbiwatch | Steel/Cosmic | C | 1504 | 49,3 | 657-676-27 | Eviolite | Levitate | Orbital Strike, Flash Cannon, Power Gem, Zap Cannon | Krickestro (#18) 8-2-0 | Mosaguar (#31) 4-6-0 |
| 81 | Wagogogon | Steel/Ghost | C | 1503 | 49,2 | 638-660-62 | Eviolite | Speed Boost | Sunny Day, Derail, Brave Bird, Spin Out | Pumakay (#3) 5-4-1 | Rowmate (#52) 0-1-9 |
| 82 | Moonkey | Psychic | C | 1501 | 49,0 | 663-690-7 | Eviolite | Triage | Hypnosis, Psychic, Moonblast, Focus Blast | Lunacrim (#2) 6-4-0 | Hitmonchan (regional) (#15) 4-6-0 |
| 83 | Guaraneye | Grass/Ghost | C | 1495 | 48,3 | 250-295-815 | Leftovers | Caffeine Kick | Ingrain, Destiny Bond, Jump Scare, Bullet Seed | Starmie (regional) (#34) 8-2-0 | Mamallpa (#1) 0-1-9 |
| 84 | Cryomet | Ice/Cosmic | C | 1491 | 47,9 | 633-691-36 | Leftovers | Perpetual Motion | Substitute, Icicle Crash, Moonfall, Flare Blitz | Regicosmo (#17) 9-1-0 | Cuychu (#36) 4-6-0 |
| 85 | Clionice | Ice | C | 1490 | 47,8 | 641-701-18 | Eviolite | Thick Fat | Acid Armor, Recover, Ice Beam, Rollout | Singulord (#5) 8-2-0 | Moonkey (#82) 4-6-0 |
| 86 | Princadee | Fire/Flying | C | 1482 | 46,9 | 594-679-87 | Focus Sash | Keen Eye | Updraft, Flare Blitz, Brave Bird, Revenge | Krickestro (#18) 9-0-1 | Lotad (gaucho) (#122) 4-5-1 |
| 87 | Impalar | Normal/Steel | C | 1468 | 45,4 | 610-736-14 | Eviolite | Sharpness | Thrash, Iron Head, Sacred Sword, Quick Attack | Krickestro (#18) 10-0-0 | Kiskiddo (#129) 4-6-0 |
| 88 | Pyrowyrm | Fire/Fairy | C | 1467 | 45,3 | 600-727-33 | Assault Vest | Levitate | Overheat, Dazzling Gleam, Psychic, Boomburst | Harpiary (#10) 6-0-4 | Alakazam (regional) (#12) 4-6-0 |
| 89 | Hauntflare | Cosmic/Poison | C | 1463 | 44,9 | 603-742-15 | Focus Sash | Flame Body | Solar Flare, Sludge Bomb, Psychic, Flamethrower | Cosmodome (#6) 10-0-0 | Hexpress (#19) 4-6-0 |
| 90 | Zapacha | Electric | C | 1460 | 44,6 | 591-739-30 | Choice Specs | Static | Thunderbolt, Energy Ball, Shadow Ball, Discharge | Batango (#32) 7-3-0 | Kunturay (#26) 4-6-0 |
| 91 | Pecklith | Rock/Fighting | C | 1454 | 44,0 | 534-698-128 | Focus Sash | Sharpness | Protect, Close Combat, Head Smash, X-Scissor | Regiaqua (#8) 3-2-5 | Curiqui (#47) 0-1-9 |
| 92 | Lombre (gaucho) | Ground/Fighting | C | 1415 | 39,9 | 533-809-18 | Weakness Policy | Intimidate | Close Combat, Earthquake, Stone Edge, Bullet Seed | Solclipse (#11) 9-1-0 | Curiqui (#47) 4-6-0 |
| 93 | Coathief | Dark | C | 1413 | 39,6 | 537-820-3 | Eviolite | Super Luck | Toxic, Overkill, Close Combat, Swords Dance | Yakuray (#7) 9-1-0 | Shuppetto (#4) 4-6-0 |
| 94 | Baltoy (regional) | Rock/Psychic | C | 1397 | 38,0 | 510-836-14 | Eviolite | Solid Rock | Power Gem, Psychic, Ice Beam, Earth Power | Lunacrim (#2) 8-2-0 | Llamauler (#68) 4-6-0 |
| 95 | Glyptot | Rock/Normal | D | 1376 | 35,9 | 441-824-95 | Eviolite | Carapace | Iron Defense, Toxic, Head Smash, Body Press | Gnometrotter (Rock) (#20) 8-2-0 | Yetitowel (#59) 0-1-9 |
| 96 | Grimer (regional) | Poison/Ground | D | 1370 | 35,3 | 469-869-22 | Eviolite | Sticky Hold | Earth Power, Gunk Shot, Rock Slide, Dim Mak | Krickestro (#18) 7-3-0 | Rufflet (regional) (#105) 2-3-5 |
| 97 | Poliwhirl (regional) | Ice/Poison | D | 1353 | 33,7 | 450-894-16 | Eviolite | Cinnabar | Acid Rain, Icicle Crash, Brick Break, Poison Jab | Krickestro (#18) 10-0-0 | Batango (#32) 4-6-0 |
| 98 | Axolaunch | Fire/Fairy | D | 1352 | 33,6 | 444-891-25 | Eviolite | Levitate | Amnesia, Fire Blast, Psychic, Alluring Voice | Alakazam (regional) (#12) 6-4-0 | Mainglass (#24) 4-5-1 |
| 99 | Silicobra (regional) | Ground/Electric | D | 1349 | 33,3 | 445-900-15 | Eviolite | Brine Battery | Rest, Glare, Earthquake, Zing Zap | Hoatoxin (#40) 8-2-0 | Harpiary (#10) 4-6-0 |
| 100 | Saunowman | Ice/Fire | D | 1348 | 33,2 | 428-886-46 | Eviolite | Thick Fat | Amnesia, Cold Shoulder, Flare Blitz, Drain Punch | Sunova (#37) 9-1-0 | Zapacha (#90) 2-4-4 |
| 101 | Purrpillar | Bug/Fairy | D | 1347 | 33,1 | 442-902-16 | Focus Sash | Fluffy | Cotton Guard, Bug Buzz, Toxic, Struggle Bug | Alakazam (regional) (#12) 10-0-0 | Muk (regional) (#41) 3-7-0 |
| 102 | Dustly | Cosmic/Poison | D | 1343 | 32,7 | 442-912-6 | Focus Sash | Levitate | Nasty Plot, Sludge Bomb, Swift, Psychic | Cosmodome (#6) 7-3-0 | Pincurchin (regional) (#54) 4-6-0 |
| 103 | Swablu (regional) | Electric/Flying | D | 1343 | 32,7 | 435-906-19 | Focus Sash | Static | Roost, Eerie Impulse, Hurricane, Thunderbolt | Mainglass (#24) 7-2-1 | Guaraneye (#83) 0-1-9 |
| 104 | Staryu (regional) | Fairy | D | 1336 | 32,1 | 432-920-8 | Eviolite | Natural Cure | Calm Mind, Recover, Strange Steam, Rest | Vigiloot (#25) 7-3-0 | Batango (#32) 4-6-0 |
| 105 | Rufflet (regional) | Flying | D | 1331 | 31,5 | 384-886-90 | Eviolite | Keen Eye | Roost, Tailwind, Brave Bird, Knock Off | Harvestilt (#44) 10-0-0 | Guarangle (#21) 0-1-9 |
| 106 | Gnomad | Fairy | D | 1314 | 30,1 | 367-909-84 | Rocky Helmet | Own Tempo | Earthquake, Play Rough, Brick Break, Quick Attack | Hitmonchan (regional) (#15) 10-0-0 | Picapau (#123) 4-5-1 |
| 107 | Missingraph. | Electric | D | 1308 | 29,4 | 396-955-9 | Eviolite | Type Error | Rest, Confuse Ray, Thunderbolt, Laser Beam | Solclipse (#11) 6-4-0 | Cholucha (#28) 4-6-0 |
| 108 | Palpaca | Fighting | D | 1307 | 29,4 | 391-951-18 | Eviolite | Stamina | Comet Punch, Toxic, Close Combat, High Horsepower | Solclipse (#11) 6-4-0 | Muk (regional) (#41) 4-6-0 |
| 109 | Impyre | Fire/Dark | D | 1299 | 28,7 | 380-960-20 | Eviolite | Prankster | Nasty Plot, Fire Blast, Dark Pulse, Flamethrower | Bootoo (#16) 10-0-0 | Wagogogon (#81) 1-2-7 |
| 110 | Nocticue | Psychic | D | 1293 | 28,2 | 378-972-10 | Eviolite | Triage | Calm Mind, Wish, Psyshock, Focus Blast | Regicosmo (#17) 7-3-0 | Singulord (#5) 4-6-0 |
| 111 | Pitaleap | Grass/Dragon | D | 1279 | 26,9 | 362-990-8 | Focus Sash | Jungle Runner | Dragon Dance, Synthesis, Leaf Blade, Scale Shot | Regiaqua (#8) 10-0-0 | Altaria (regional) (#33) 4-5-1 |
| 112 | Capybarrel | Normal | D | 1279 | 26,9 | 339-967-54 | Eviolite | Sturdy | Amnesia, Slack Off, Double-Edge, Wood Hammer | Claydol (regional) (#35) 6-4-0 | Silicobra (regional) (#99) 4-6-0 |
| 113 | Bandolingo | Dark | D | 1276 | 26,7 | 360-995-5 | Eviolite | Super Luck | Knock Off, Close Combat, Poison Jab, Stone Edge | Curiqui (#47) 6-4-0 | Baltoy (regional) (#94) 4-6-0 |
| 114 | Chiselcub | Rock | D | 1272 | 26,3 | 351-995-14 | Eviolite | Rock Head | Knock Off, Head Smash, Earthquake, Play Rough | Kunturay (#26) 7-3-0 | Hauntflare (#89) 4-6-0 |
| 115 | Poliwag (regional) | Ice/Poison | F | 1252 | 24,7 | 330-1019-11 | Focus Sash | Poison Touch | Ice Beam, Earth Power, Sludge Bomb, Surf | Sunova (#37) 7-3-0 | Picapau (#123) 4-6-0 |
| 116 | Sputnot | Steel/Cosmic | F | 1239 | 23,6 | 315-1032-13 | Lum Berry | Download | Laser Beam, Power Gem, Flash Cannon, Signal Beam | Glyptitan (#48) 10-0-0 | Salticonda (#62) 4-6-0 |
| 117 | Stellet | Dragon/Cosmic | F | 1238 | 23,6 | 317-1035-8 | Eviolite | Illuminate | Toxic, Moonblast, Power Gem, Dragon Pulse | Vileplume (regional) (#43) 10-0-0 | Princadee (#86) 3-5-2 |
| 118 | Grainglass | Ground/Psychic | F | 1227 | 22,7 | 307-1049-4 | Eviolite | Shell Armor | Disable, Extrasensory, Earth Power, Power Gem | Mosaguar (#31) 10-0-0 | Lombre (gaucho) (#92) 4-6-0 |
| 119 | Gumfish | Water | F | 1224 | 22,5 | 300-1049-11 | Eviolite | Unaware | Rest, Toxic, Surf, Ice Beam | Kunturay (#26) 8-2-0 | Yetitowel (#59) 4-6-0 |
| 120 | Stinkling | Poison/Dark | F | 1210 | 21,4 | 280-1058-22 | Eviolite | Poison Point | Rest, Sunny Day, Sludge Bomb, Dark Pulse | Guarangle (#21) 7-2-1 | Pecklith (#91) 2-3-5 |
| 121 | Flytron | Bug/Electric | F | 1209 | 21,3 | 266-1046-48 | Rocky Helmet | Static | Supercell Slam, Lunge, Spark, First Impression | Alakazam (regional) (#12) 10-0-0 | Pecklith (#91) 1-2-7 |
| 122 | Lotad (gaucho) | Ground | F | 1207 | 21,2 | 285-1069-6 | Eviolite | Intimidate | Swords Dance, Earthquake, Rock Tomb, Counter | Mosaguar (#31) 8-2-0 | Picapau (#123) 3-4-3 |
| 123 | Picapau | Electric/Flying | F | 1205 | 21,1 | 261-1048-51 | Eviolite | Lightning Rod | Protect, Brave Bird, Wild Charge, Iron Head | Llamauler (#68) 6-4-0 | Silicobra (regional) (#99) 4-6-0 |
| 124 | Abra (regional) | Dark | F | 1177 | 19,0 | 254-1096-10 | Eviolite | Sturdy | Barrier, Dark Pulse, Shadow Ball, Snarl | Cuychu (#36) 10-0-0 | Moonkey (#82) 4-6-0 |
| 125 | Hummlet | Flying | F | 1175 | 18,9 | 254-1100-6 | Eviolite | Early Bird | Sing, Hurricane, Giga Drain, Dazzling Gleam | Sunova (#37) 7-3-0 | Gnometrotter (Grass) (#65) 4-6-0 |
| 126 | Gnomini | Fairy | F | 1159 | 17,8 | 240-1115-5 | Eviolite | Own Tempo | Wish, Charm, Play Rough, Brick Break | Cholucha (#28) 8-2-0 | Silicobra (regional) (#99) 3-7-0 |
| 127 | Sloshie | Ice | F | 1158 | 17,8 | 236-1112-12 | Eviolite | Storm Drain | Ice Beam, Weather Ball, Blizzard, Freeze-Dry | Mainglass (#24) 8-2-0 | Poliwag (regional) (#115) 4-6-0 |
| 128 | Globsnail | Ice | F | 1147 | 17,0 | 227-1124-9 | Eviolite | Ice Body | Iron Defense, Ice Beam, Return, Blizzard | Muk (regional) (#41) 6-4-0 | Coathief (#93) 4-6-0 |
| 129 | Kiskiddo | Normal/Flying | F | 1107 | 14,6 | 186-1149-25 | Eviolite | Keen Eye | Brave Bird, Revenge, Return, Quick Attack | Jynx (regional) (#76) 7-3-0 | Harvestilt (#44) 4-6-0 |
| 130 | Hornlet | Normal | F | 1093 | 13,8 | 174-1159-27 | Eviolite | Rattled | Swords Dance, Rest, Double-Edge, High Horsepower | Oricorio (tango) (#64) 5-4-1 | Zapacha (#90) 0-1-9 |
| 131 | Pitaling | Grass/Dragon | F | 1080 | 13,1 | 178-1182-0 | Eviolite | Grass Pelt | Swords Dance, Power Whip, Dragon Claw, Brick Break | DJ Rotom (#69) 9-1-0 | Glyptitan (#48) 4-6-0 |
| 132 | Oddish (regional) | Water/Grass | F | 1064 | 12,2 | 163-1190-7 | Sitrus Berry | Swift Swim | Growth, Strength Sap, Surf, Giga Drain | Mainglass (#24) 4-1-5 | Baltoy (regional) (#94) 4-6-0 |
| 133 | Sipmate | Grass/Water | F | 1062 | 12,1 | 164-1194-2 | Eviolite | Vital Spirit | Pollen Haze, Bullet Seed, Aqua Tail, Return | Moonkey (#82) 6-4-0 | Hummlet (#125) 4-6-0 |
| 134 | Cuyby | Normal | F | 1021 | 10,2 | 123-1206-31 | Rocky Helmet | Fluffy | Bite, Return, Earthquake, Play Rough | Chiselcub (#114) 9-1-0 | Wagogogon (#81) 0-2-8 |
| 135 | Pupoodle | Bug/Normal | F | 977 | 8,3 | 107-1240-13 | Eviolite | Shield Dust | Rest, Tickle, Return, Bug Bite | Guarangle (#21) 7-2-1 | Grimer (regional) (#96) 4-6-0 |
| 136 | Tillegs | Bug | F | 964 | 7,8 | 101-1248-11 | Eviolite | Intimidate | Substitute, Jump Scare, Bug Bite, Pounce | Silicobra (regional) (#99) 8-2-0 | Pitarex (#72) 3-6-1 |
| 137 | Scrapstack | Steel | F | 925 | 6,5 | 88-1271-1 | Sitrus Berry | Defeatist | Iron Defense, Heavy Slam, Rock Slide, Strength | Staryu (regional) (#104) 8-2-0 | Nocticue (#110) 3-7-0 |
