<!-- Gemaakt door tools/grounded/repo_check.py --index; niet met de hand wijzigen. -->

# Gereedschap van Fully Ungrounded

Draai alles vanuit de root van de repo (`python3 tools/grounded/<script>.py`; alles met de emulator: `python3.11`). De uitleg komt uit de docstring van elk script. Kaarten tekenen en bouwen: `tools/concept/kaarten/`.

| Map | Wat |
|---|---|
| `maptools/` | kaarten bouwen, renderen, emulator en testen (`maptools/README.md`) |
| `vindplaatsen/` | verdeling van alle Pokémon over de regio (`plekken.txt`) |
| `protagonist/` | sprites van de negen protagonisten voor de ROM (`maak.py`; armen: `ledematen.py`) |
| `gemini_app/` | Gemini-balie (`README.md`) |
| `jukebox_app/` | pagina van de jukebox-app |
| `toernooi/` | singles-toernooi via qemu |
| `gevechtsfuzz/` | willekeurige gevechten om crashes en vastlopers te vinden, via qemu |
| `variants/` | kleurvarianten (`AGENT_BRIEF.md`) |
| `spritegen/` | model → sprite (`METHODE.md`) |
| `balance/` | balansberekeningen uit Ungrounded |
| `spc/` | SNES-muziek omzetten |
| `art/` | losse bronplaatjes |
| `archief/` | scripts voor verdwenen kaarten en personages uit Ungrounded (`archief/README.md`) |

## Cries

| Script | Wat |
|---|---|
| `fu_cries.py` | Cries voor eigen soorten (Fully Ungrounded), gesynthetiseerd. |
| `fu_cries_batch2.py` | Cries batch 2 (18 dec): Cuyby, Cuychu, Tillegs, Harvestilt, Kiskiddo, Princadee, Sunperor, Zapacha. |
| `fu_cries_batch3.py` | Cries batch 3 (19 dec): Hummlet, Soulibri, Picapau, Picaraio, Pupoodle, Purrpillar, Lanymph, Bootoo. |
| `fu_cries_batch4.py` | Cries batch 4 (19 dec): Sloshie, Saunowman, Yetitowel, Stinkling, Hoatoxin, Grainglass, Brainglass, Mainglass. |
| `fu_cries_batch5.py` | Cries batch 5 (19 dec): Globsnail, Clionice, Cryomet, Chiselcub, Mosaguar, Gumfish, Blobble. |
| `fu_cries_batch6.py` | Cries batch 6 (19 dec): Wagogogon, Hexpress, Pitaling, Pitaleap, Pitarex, Axolaunch, Pyrowyrm, Sipmate, Rowmate. |
| `fu_cries_batch7.py` | Cries batch 7 (19 dec): Flytron, Buzzquito, Impyre, Blasphlamous, Sputnot, Orbiwatch, Cosmodome. |
| `fu_cries_batch8.py` | Cries batch 8 (19 dec): Stellet, Supernyx, Singulord, Capybarrel, Capykart, Huacasa, Hornlet, Impalar, Kudoro. |
| `fu_cries_batch9.py` | Cries batch 9 (19 dec): Missingraph., Errorlog, Malhydra, Guaraneye, Guarangle, Pecklith, Terroraxe, Glyptot, Glyptitan. |
| `fu_cries_evos.py` | Cries 'Evolutions of existing Pokémon' (19 dec): Hitmongroove, Krassault, Shuppetto, Skinguin, Dundragoon, Alphyena, Bibuilder, Sunova, Krickestro, … |
| `fu_cries_evos3.py` | Cries 'Evolutions of existing Pokémon', ronde 3 (19 dec): remixen van de cry van de voorganger. |
| `fu_cries_evos4.py` | Cries 'Evolutions of existing Pokémon', ronde 4 (19 dec). Bouwt op fu_cries_evos3.py (remixen van de voorganger). |
| `fu_cries_evos5.py` | Cries 'Evolutions of existing Pokémon', ronde 5 (19 dec): Shuppetto, Bibuilder, Krickestro, Ledinaut. |
| `fu_cries_evos6.py` | Cries 'Evolutions of existing Pokémon', ronde 6 (19 dec): Krickestro en Ledinaut met het echte Gen 3-orkest. |
| `fu_cries_evos7.py` | Cries 'Evolutions of existing Pokémon', ronde 7 (19 dec): Krickestro en Ledinaut. |
| `fu_cries_legendaries.py` | Cries legendaries (19 dec): Regiaqua, Regicosmo, Kunturay, Pumakay, Yakuray, Mamallpa. |
| `fu_cries_pagina.py` | Luisterpagina voor een ronde cries: één HTML met frontsprite (uit NAMEN.md) + wav, alles ingebed. |
| `fu_cries_regionaal.py` | Cries regionale soorten met eigen cry (19 dec): Dustly, Hauntflare, Gengas, Harpiary, Mr. Prime, DJ Rotom, Salticonda. |
| `fu_cries_starters.py` | Cries starters (prototype-batch, 18 dec), zelfde aanpak als de goedgekeurde Gnome-lijn: synth-motiefje (pulsgolf, helder), geen stem, typelaag … |

## Muziek: nummers en klanken

| Script | Wat |
|---|---|
| `dada_samples.py` | Klanken voor de battle themes van Bleb Florp (stijl: Angine de Poitrine; meetwaarden in docs/concept/muziek/ANGINE_STUDIE.md). Gitaar = echte opnames … |
| `fu_bleb.py` | battle themes van Bleb Florp, in de stijl van Angine de Poitrine (docs/concept/muziek/ANGINE_STUDIE.md). Zelfverzonnen riffs; wat we overnemen is de … |
| `fu_bleb_vrij.py` | andere versies van Battle! Bleb Florp (25 dec, op verzoek van Jordi: "Probeer wat speelse dingen en meerdere versies"). essentie alleen uit de lessen … |
| `fu_concerto.py` | de drie orkestdelen van Concerto (signature Krickestro), gespeeld tijdens de move-animatie. Eén doorlopend stukje in d-klein: I strijkers (vraag) en … |
| `fu_disco.py` | Discogrot, ronde 1 (27 dec): drie stijlen als korte clip, nog geen nummer. Jordi: "Italo, space disco en pure jaren 80 disco, van die 10 min lange … |
| `fu_huacasa.py` | Battle! Huacasa, ronde 1 (26 dec): drie ondergronden (motoren), nog geen nummer en geen eigen melodie. Jordi: "laten we een theme voor huacasa maken, … |
| `fu_huacasa2.py` | Battle! Huacasa, ronde 2 (27 dec): vier genreproeven. Jordi: "ik wil vrolijk, iets van muziek wat past bij de andes, maar toch mysterieus en … |
| `fu_klunp.py` | Battle! Klunp, de leider van Bleb Florp. Alles over dit nummer: docs/concept/muziek/klunp/README.md De intro is letterlijk die van de grunts (Jordi, … |
| `fu_samples.py` | de gedeelde instrumentenset (fu_*) voor alle nieuwe Latijns-Amerikaanse muziek. |
| `fu_sfeer.py` | drie sfeernummers (Jordi, 22 dec: "Bouw een bossa nova village theme, een dembow evil team trainer battle en een heel relaxed theme voor een … |
| `fu_themes.py` | de eerste originele schetsen op de gedeelde instrumentenset (fu_samples.py, voicegroup `fu`). |
| `fu_title.py` | Titelthema van Sielo: mus_title (Emerald) blijft noot voor noot staan, met het hele nummer door een Zuid-Amerikaanse laag ernaast. Jordi (23 dec): … |
| `fu_title_stijlen.py` | Titelthema in een andere stijl: huayno (657), samba (658), cumbia (659). Jordi, 23 dec: "Probeer 1, 2 en 4. 3 verschillende versies" en "Let op … |
| `fu_trainer_battle.py` | Battle! Trainer. Ronde 15 (22 dec, standaard): intro 9a ("perfect!") + een gewoon trainergevecht: elk deel twee lijnen, de tweede sluit net wat hoger … |
| `genre_clips.py` | genre_clips.py [naam ...]: korte genreclips (eigen melodieën) direct uit de samples van de repo, zonder ROM. Uitvoer: genre_clips/<naam>.mp3. Maten … |
| `genre_clips_data.py` | Noten en ritmes voor genre_clips.py. delen = lijst van melodiedelen; elk deel = lagen (instrument, noten, volume, mel/duo/bij, octaaf). |
| `gitaar_proef.py` | Zoektocht naar de gitaarklank voor Bleb Florp (Jordi, 25 dec: "we moeten naar een gitaarsound op zoek"; vermoeden: "hoe lang de snaren aangeslagen … |
| `gm_samples.py` | eigen DirectSound-samples uit de GM-soundfont FluidR3 (voor instrumenten die de game niet heeft, zoals een schone e-gitaar of steel drums). Rendert … |
| `kaseko_ritme.py` | kaseko_ritme.py [naam ...]: ritmeproefjes voor Switi Moksi City (kaseko), zonder melodie. Draaien vanuit de repo-root; uitvoer … |
| `keccles_samples.py` | de Keccles-samples (kc_*: trombone, cuatro, salsapercussie). Afgesplitst van gm_samples.py bij het samenvoegen (v0.9.66); genereert alleen de … |
| `keccles_theme.py` | "Battle! Keccles" v2, eigen compositie in de stijl van Willie Colón (Fania-jaren: 'El Malo', 'La Murga', 'Che Che Colé', 'Calle Luna Calle Sol', … |
| `kjarkas_genres.py` | Korte genrestukjes (Los Kjarkas), direct uit de fu-samples gemixt, zonder ROM. Draai vanuit de repo; uitvoer in genres/. Nodig: numpy, ffmpeg. |
| `loopjes.py` | loopjes.py <map>: knipt de leidende melodie uit afgekeurde en goedgekeurde nummers, eerst kaal op een klank, dan het stukje uit de opname (25 dec). … |
| `mamallpa_theme.py` | Battle! Mamallpa (schets v1, 18 dec), op de gedeelde instrumentenset (voicegroup `fu`). |
| `motief_data.py` | data.json voor de luisterpagina: noten per proefje, met het motief gemarkeerd. Gebruik (hoofdmap): python3.11 tools/grounded/motief_data.py |
| `motief_data2.py` | data.json voor de luisterpagina van ronde 2: noten per proefje; 1 = thema, 2 = galop (gemerkt bij het schrijven). Gebruik (hoofdmap): python3.11 … |
| `motief_genres.py` | het motief van Mamallpa (B E G B: drie korte noten omhoog en een lange) in twintig genres. Jordi (24 dec): "Ga eens in allerlei genres en ritmes en … |
| `motief_genres2.py` | ronde 2 van het motiefonderzoek (Jordi, 24 dec: "Ja dit zijn beide werkbare motieven, ga hier maar mee spelen als in mijn eerdere verzoek"). Twee … |
| `motief_opnemen.py` | Neemt de motiefproefjes van motief_genres.py op uit de echte game (stereo) zonder ze in de repo aan de ROM toe te voegen: songs.h, song_table.inc en … |
| `musiclib.py` | gedeelde bouwstenen voor muziekscripts (zie tools/grounded/MUZIEK.md). |
| `resample_wav.py` | een 8-bit sample-wav (met smpl-chunk) naar een lagere samplerate (v0.9.231, ROM-ruimte). |
| `rijker_proef.py` | Proef (26 dec, op verzoek van Jordi: "Maak de proefclip"): 8 maten van Zygarde (algemeen legendary-thema uit Ungrounded) met lijnen erbij. Alle … |
| `sample_utils.py` | gedeelde samplehulpjes (resample, auto_loop, write_wav) uit heatran_samples v3. Thema-generatoren importeren hieruit, niet uit elkaars scripts … |
| `trainer_intro_proef.py` | Proefintro's voor Battle! Trainer (26 dec, op verzoek van Jordi: "probeer te onderzoeken of het nog beter kan"). Het goedgekeurde nummer (song 624) … |
| `trio_mix.py` | Battle! Realm Trio, gesampelde hoofdmelodie (proef v5, 18 dec). |
| `trio_theme.py` | Battle! Realm Trio, nieuwe poging (22 dec): drie schetsen, van scratch na schets 6. |

## Muziek: meten, opnemen, controleren

| Script | Wat |
|---|---|
| `akkoorden.py` | akkoorden.py: zet alleen de akkoorden (strijkers en bas) van een stuk achter elkaar in een midi, zonder drums en melodie, zodat Jordi de … |
| `archief_noten.py` | noten.py rolbestand t0 t1 : boven-, midden- en baslijn als noten met tijd/duur |
| `archief_rol.py` | overzicht + ruwe transcriptie (NNLS op halve tonen) per nummer |
| `archief_zoek.py` | zoekt gedeelde passages (melodieband) tussen nummers, getransponeerd en op ander tempo |
| `balance.py` | mixbalans van een omgezette MIDI vergelijken met de bron (Neo Plasma v3, Jordi: 'klinkt totaal niet zoals de bron'). |
| `balance_orig.py` | mixbalans van een GBA-arrangement meten tegen een OPNAME van het origineel (mp3/wav), i.p.v. tegen een FluidR3-render van de bron-MIDI (balance.py). … |
| `balans_per_deel.py` | balans per partij en per deel, offline (geen test-ROM nodig): RMS tussen 300 en 6000 Hz (wat je op een kleine speaker hoort) van elke partij in de … |
| `battle_sim_check.py` | Battle sim: controleert de showcase-teams (src/data/battle_sim/showcase.party) tegen de huidige data. |
| `bleb_opnemen.py` | Neemt versies van Battle! Bleb Florp op uit de echte game (stereo). De extra versies (alles behalve vs_bleb en vs_klunp) staan niet in de ROM: … |
| `boog_studie.py` | Hoe bouwt een nummer op? python3.11 tools/grounded/boog_studie.py <midi> ... ; per 5 s: aanslagen, klinkende stemmen, hoogste toon, druk (stemmen x … |
| `dissonantie.py` | meet samenklanken per maat over ALLE toonspelende sporen, dus ook bas en begeleiding (22 dec, na "Hoofdmelodie is dissonant en klinkt daardoor … |
| `dominant_check.py` | Hoe dominant klinkt een geluid echt? Speelt een nummer na zoals de GBA (echte samples, ADSR, volume; geen galm of bends), elke partij los (25 dec). … |
| `dorp_studie.py` | (geen omschrijving) |
| `drager_studie.py` | Wie draagt het nummer? Gebruik: python3.11 tools/grounded/drager_studie.py <midi-bestanden> [+ <tweede groep> ...] Per 2 maten de sterkste melodische … |
| `duister_studie.py` | Hoe duister is een nummer? Gebruik (repo-map): python3.11 tools/grounded/duister_studie.py <song> ... Per achtste telt wat er samen klinkt boven de … |
| `energie_studie.py` | Hoeveel energie heeft een nummer? Tempo, noten per seconde, inzetmomenten per seconde (zonder drums) en nootlengte. Gen 3-gevechten: ±7 … |
| `gba_sim.py` | eenvoudige offline-weergave van de DirectSound-sporen van een nummer zoals m4a ze speelt (sample op toonhoogte = samplerate x 2^((noot - label)/12), … |
| `jukebox.py` | DJ Rotoms jukebox: maakt de liedlijst (src/data/jukebox_songs.h) en de achtergrond/noot (graphics/jukebox/). Draaien vanuit de repo: python3.11 … |
| `jukebox_app.py` | Jukebox-app (webpagina): neemt alle nummers van de jukebox plus de overige stock-nummers op uit de echte game (stereo, HQ-mixer). Gebruik (hoofdmap): … |
| `lagen_studie.py` | Ontleed een nummer in lagen: welke stemmen klinken tegelijk, en is elke stem een eigen partij? Gebruik: python3 tools/grounded/lagen_studie.py … |
| `legendary_studie.py` | Studie (18 dec): legendary-thema's uit de game per spoor uitpluizen (bereik, noten per maat, wie de bovenstem heeft). Originelen: … |
| `lijn_check.py` | Hoeveel van het nummer speelt een enkel instrument een doorlopende lijn (6+ noten, 3+ tonen per 2 maten)? Gebruik: python3.11 … |
| `lijn_studie.py` | lijn_studie.py <midi...>: hoeveel aanslagen het hoge register per maat heeft, hoeveel maten bijna leeg zijn en hoe lang sporen doorspelen. |
| `melodie_check.py` | Welk instrument draagt de melodie? Per 16e de hoogste klinkende (niet-slagwerk)noot; aandeel per instrument en per 4 maten. Gebruik: python3 … |
| `merge_music.py` | muziek-merge-conflicten oplossen na `git merge <agent-commit>` (vanuit de hoofdmap draaien). midi.cfg 3-weg per sleutel, music_lint MAX_PER_SONG … |
| `midi_lagen.py` | midi_lagen.py <bron.mid> <uit.mid> <spoor,spoor,...>: laat alleen de noten van de genoemde sporen (nummer in de midi) staan, om een nummer laag voor … |
| `midi_plak.py` | midi_plak.py <uit.mid> <midi>@<van>-<tot> ...: plakt maten uit een of meer midi's achter elkaar (1 maat stilte ertussen, 172 bpm), om stukken of … |
| `midi_songs.py` | maakt de eigen nummers in sound/songs/midi/ uit de originele MIDI's in sound/songs/grounded_src/. Draai vanuit de hoofdmap: python3 … |
| `mp2k_list.py` | lijst van de nummers in de songtabel van een MP2K-ROM met hun lengte, loop en lengte bij twee keer afspelen (om ze te vergelijken met een … |
| `mp2k_rip.py` | een nummer 1-op-1 uit een andere GBA-game met de MP2K-engine ('Sappy') halen (v0.9.236). |
| `mp2k_timing.py` | MP2K-sporen met tijd uitlezen (noten per tick, tempo, loop), voor remixes van rips (v0.9.244). song_events(rom, songtabel, nummer) -> … |
| `music_lint.py` | controleert een MIDI vóór hij in de game of naar Jordi gaat (zie tools/grounded/MUZIEK.md). |
| `neurie.py` | neurie.py <opname (m4a/mp3/wav/mp4)> [bpm=172] [start_s] [--fluit]: zet geneurie of getududu van Jordi om naar noten. Toonhoogte per 10 ms (YIN), … |
| `neurie_kaal.py` | neurie_kaal.py <bron.mid> <uit.mid>: Jordi's clips van ronde 11 (22 dec) kaal, een geluid, 172 bpm. Klank en volume komen uit de bron (song P): spoor … |
| `neurie_tonen.py` | neurie_tonen.py <opname.ogg> [van tot]: per aangehouden toon begin, duur, toonhoogte (midi, laag = stem) en sterkte, en daarna alle aanzetten (ook … |
| `opbouw.py` | hoe is een nummer opgebouwd? Per blok van 4 maten (vanaf het looppunt): welke sporen spelen, hoeveel noten per maat, hoogte, ritme, baspatroon, en … |
| `prepare_midi.py` | bereidt een General MIDI-bestand voor op mid2agb + voicegroup_grounded_gm. - drumkanaal (10) krijgt programma 127 (= drumset in de … |
| `ritme_profiel.py` | Hoor je het ritme nog in de opname? Gemiddelde aanslagsterkte per 16e van de maat, in laag (60-250 Hz, de tum) en hoog (1-8 kHz, de pa). 'contrast' = … |
| `ritme_vouw.py` | ritme_vouw.py naam=bestand.wav:bpm:van-tot[,van-tot] ...: legt een nummer op een raster van 16 zestienden en toont per klankgebied waar de slagen … |
| `schel.py` | hoe schel is elk deel? Energie per band (2-5 kHz = schel) uit een opname van batchrec.py. Delen en tempo staan nu op Battle! Trainer ronde 15. … |
| `solist_check.py` | Harde controle op Jordi's vaste klacht ("weer een instrument de hele melodie laten bepalen", 27 dec). Speelt elke partij los na (dominant_check). Per … |
| `solo_rms.py` | Gebruik: python3 tools/grounded/solo_rms.py <rom> <intro.bin> <debugscript-nr> <midi> '{"groep": [spoornummers]}' [seconden] solo-opnames per groep … |
| `songtable_check.py` | (geen omschrijving) |
| `stemmeting.py` | stemmeting.py <midi> <maat_van-maat_tot,...> <melodiesporen> <uit.mid>: knipt maten uit een midi en zet ze twee keer achter elkaar: eerst alleen de … |
| `steun_studie.py` | Gebruik: python3.11 tools/grounded/steun_studie.py <song> ... (vanuit de repo-map). Wat doen de anderen terwijl er een op de voorgrond staat? Per 2 … |
| `thema_studie.py` | hoe zijn de route-, stads- en gevechtsnummers van Emerald en FR/LG gebouwd? Meet per groep in de MIDI's van de repo (30 dec): tempo, luslengte, … |
| `transcript_check.py` | een MIDI-transcriptie controleren tegen een opname van het origineel (gemaakt voor Neo Plasma v5). |
| `vorm_studie.py` | Vorm van een nummer: hoe vaak komt een melodie terug, en speelt dan een ander instrument hem? Gebruik: python3.11 tools/grounded/vorm_studie.py … |
| `zin_check.py` | Zit "het zinnetje van Claude" in een nummer? (docs/concept/muziek/MELODIE_PATROON.md, 25 dec) Per 4 maten vanaf het lusbegin: wie leidt, welk deel … |

## Battle sim

| Script | Wat |
|---|---|
| `battle_sim_animtest.py` | Battle sim: speelt move-animaties af in een doubles-gevecht en meet hoeveel van de 64 sprites ze gebruiken. |
| `battle_sim_autotest.py` | Battle sim: laat de AI tegen zichzelf vechten in pokeemerald-sim.gba en meld vastlopers. |
| `battle_sim_teams.py` | Battle sim: zet showcase.party (kant-en-klare teams, met de hand te bewerken) om naar showcase_teams.h. |
| `battle_sim_test.py` | Speelt in de battle sim één Random Singles-gevecht van begin tot eind (mGBA, python3.11). Gebruik: make battlesim -j8; cd <lege map>; python3.11 … |

## Soorten, vindplaatsen en balans

| Script | Wat |
|---|---|
| `berry_tree_locations.py` | maakt src/data/berry_tree_locations.h uit data/maps/*/map.json. Draai opnieuw als er bessenbomen worden toegevoegd of verplaatst: python3 … |
| `check_levels.py` | levels bewaken na het draaien van bouwscripts (levelcurve v0.9.192). |
| `dex_check.py` | welke soorten/vormen zijn zonder ruilen te krijgen? |
| `dex_colors_label.py` | Maakt graphics/pokedex/colors_label.png: de knop 'COLORS' voor de Pokédex-balk (vervangt CANCEL; stijl en lettertype van AREA/CRY/SIZE). |
| `fu_soorten.py` | Zet alle eigen soorten (docs/concept/NAMEN.md) in de ROM: graphics, cry, constanten, Pokédex, species_info. |
| `levelcurve.py` | levelcurve-simulatie van een reguliere playthrough. |
| `levelcurve_data.py` | parsers voor de levelcurve-simulatie (soorten, trainers, kaarten, wild). |
| `levelcurve_route.py` | Levelcurve in looproute: hoofdstuk 1 expliciet, Route 103-oost naar het Wattson-hoofdstuk. |
| `levelcurve_smooth.py` | (geen omschrijving) |
| `pokemon_video.py` | Video met alle eigen Pokémon na elkaar: naam, type, cry, beide frames van de frontsprite en de evolutiemethode. |
| `proefpop.py` | Vervangt Wobbuffet als vaste proefpop in test/battle/ door een andere soort (soortnaam en berichten). |
| `trainers_eruit.py` | haalt alle trainerteams uit src/data/trainers.party behalve het skelet (PLAN_HOENN_ERUIT.md, stap 6). |
| `typen_per_lijn.py` | (geen omschrijving) |

## Intro's, schermen en effecten

| Script | Wat |
|---|---|
| `bleb_intro.py` | Gevechtsintro van BLEB FLORP: rekent de goedgekeurde schetsen (docs/concept/intros/bleb_florp/schets/schets.py) om naar tabellen voor de GBA … |
| `bleb_intro_controle.py` | Tekent beelden precies zoals Bleb_Draw in src/data/bleb_intro.h (gehele getallen, XOR-vulling) en vergelijkt ze met de schets. |
| `bleb_introsync.py` | Meet de intro van BLEB FLORP in een opname van introvideo.py: hoeveel beelden echt vernieuwen (60 of 30 per seconde), en per slag het beeld waarop … |
| `evolutielicht.py` | Tekent het licht achter een evoluerende Pokémon: graphics/evolution_scene/fu_licht.png (240x112, 16 kleuren = betekenis, geen kleur). Kleur 1-12: … |
| `film.py` | gedeelde 'film'-encoder voor cinematische gevechtsintro's (Steven, Wally, Rayquaza). |
| `film_art.py` | kleine tekenhulpjes voor filmtransities (Mimi, Keccles, Burglar, Dave-tribune). Alles werkt op numpy-RGB-beelden van 240x160 (uint8) en … |
| `film_delta.py` | film-tilemaps als verschil met de vorige tilemap opslaan (v0.9.229, scheelt ±320 KB ROM). |
| `gevechtsachtergronden.py` | levende gevechtsachtergronden (src/fu_battle_bg.c, uitleg docs/concept/GEVECHTSACHTERGRONDEN.md). |
| `gevechtsinterface.py` | Maakt alle graphics van de gevechtsinterface (richting B, donker): tekstvak, healthboxes, balken, vette knopfonts, typesymbolen en typekleuren. … |
| `glitch_types.py` | Typeblokjes voor de animatie van Glitch City: alle 19 types, uit de type-iconen van de game (graphics/types/), in hun eigen kleuren. Drie paletten: … |
| `keccles_transition.py` | B_TRANSITION_KECCLES (Keccles de Kecleon, een droge, echt wijze denker; ook in het Stadium). |
| `klunp_intro_check.py` | Is de intro van Klunp noot voor noot die van de grunts? (Jordi, 26 dec: "belangrijkste is dat de intro hetzelfde blijft") Gebruik: python3.11 … |
| `labanda_intro.py` | Graphics voor de gevechtsintro van La Banda (src/data/labanda_intro.h). Bron: het logo dat Jordi koos (docs/concept/logos/la_banda/r3/gemini_r3.png, … |
| `mamallpa_intro.py` | art voor de gevechtsintro van Mamallpa (B_TRANSITION_MAMALLPA, src/data/mamallpa_intro.h). |
| `opening.py` | art voor de opening (src/data/fu_opening.h): de landschappen van Sielo. |
| `opening_gras.py` | het begin van de opening: het copyrightscherm (jaartallen t/m 2027) en het gras met het vallende blaadje. |
| `pc_scherm.py` | Tegels, kaarten en kleuren van het pc-scherm (graphics/pokemon_storage/fu/) in de eigen stijl. Draaien: python3 tools/grounded/pc_scherm.py (daarna … |
| `pc_wallpapers.py` | De zestien wallpapers van de pc-boxen: scenes van 160x128 in 7 kleuren, licht en met ronde vormen (ronde 2). Los draaien geeft een overzicht: python3 … |
| `realm_intro.py` | art voor de drie gevechtsintro's van het Realm Trio (src/data/realm_intro.h). |
| `regiokaart_rom.py` | Zet de regiokaart van Sielo (tools/concept/regiokaart5.py) in de game. Vanuit de repo-root: python3 tools/grounded/regiokaart_rom.py Schrijft: … |
| `route_transitions.py` | genereert de tiles en paletten voor de route-transities (gevechtsovergangen per gebied). Per transitie: graphics/battle_transitions/route_<naam>.png … |
| `tas_tabs.py` | Vakiconen van de tas (graphics/bag/fu_tabs.png): vijf itemiconen op 16x16 met één palet van 15 kleuren. |
| `titelscherm.py` | art en paletten voor het titelscherm (src/title_screen.c). |
| `wolkenschaduw.py` | Tekent de delen van de wolkenschaduw voor WEATHER_SUNNY_CLOUDS: graphics/weather/cloud.png (64x1024: zestien delen van 64x64, van klein naar groot). … |

## Controle en opruimen

| Script | Wat |
|---|---|
| `audit.py` | Statische controle van de hele game (zonder emulator). |
| `debug_zone_warps.py` | debugmenu Utilities > "Zone warp…": warpt naar elke kaart van de game, per kaartgroep (eerst gMapGroup_FullyUngrounded, de skeletkaarten). Doel = … |
| `dode_scripts.py` | Welke scripts en teksten in data/ zijn nergens vandaan te bereiken? |
| `namen_hoofdletters.py` | Namen gewoon met een hoofdletter (Fisherman Evaristo), nooit helemaal in caps (Jordi, 25 dec). Uitzondering: Bleb Florp en de namen van de leden … |
| `ongebruikte_teksten.py` | Zoekt (en verwijdert) tekstlabels in data/ waar niets meer naar verwijst. |
| `ow_species_keep.py` | Verzamelt welke Pokémon-overworldsprites de game echt gebruikt en schrijft src/data/pokemon/ow_species_keep.h (een #define per sPicTable_* die in de … |
| `plaatsnamen.py` | Zet werktitels van plaatsen (Startstad) om naar de vastgelegde namen (La Caltura) in de documenten waar we nog uit werken. |
| `repo_check.py` | Houdt de repo leesbaar voor Claude: controleert CLAUDE.md, regels, stand en verwijzingen, en maakt de indexen. |
| `ruimte.py` | Meet waar de ROM-ruimte in zit, uit pokeemerald.elf (eerst make). python3 tools/grounded/ruimte.py Per onderdeel: aantal en KB; onderaan de … |

## Graphics en overig

| Script | Wat |
|---|---|
| `dialoogvak.py` | Dialoogvak A en de keuzevakjes ernaast (Fully Ungrounded). Schrijft de tegels en paletten in graphics/text_window/ en … |
| `fu_afrobeat_proef.py` | fu_afrobeat_proef.py <map afrobeat_battle_theme uit pokemon-muziekbibliotheek>: proefclips van Jordi's afrobeat-idee (31 dec), buiten de ROM. Speelt … |
| `fu_kandidaten.py` | mogelijke nummers, ronde 1 (30 dec). Jordi: "ga alvast wat mogelijke nummers componeren. Begrijp dat je eerst goed research moet doen naar genres en … |
| `fu_wild.py` | Battle! Wild, ronde 1 (31 dec): vier begeleidingen zonder melodie, elk rond een ander pianoritme. Jordi: "die salsa piano, maar dan daar een … |
| `gbagfx_render.py` | kleine hulpjes om bestaande game-graphics als RGB-beeld te tekenen (voor filmtransities): gevechtsachtergronden (tiles + tilemap + palet), Pokémon- … |
| `gym_bas_proef.py` | Battle! Gym Leader: basriffs voor onder het gevecht, na de vaste intro (boss/12). Alleen bas en drums, eigen noten, buiten de ROM op GBA-kwaliteit. … |
| `gym_boss_proef.py` | Battle! Gym Leader: shredintro 3 bombastischer en zonder gepiep (Jordi, 31 dec: "net iets te piepend alsof het een leeglopende ballon is", "nog iets … |
| `gym_drum_proef.py` | Battle! Gym Leader: wat bedoelt Jordi met rollende drums? Vier eigen drumpartijen, alleen drums, buiten de ROM op GBA-kwaliteit (8 bits, elke trommel … |
| `gym_gitaar_proef.py` | Battle! Gym Leader: welke sologitaar? (Jordi, 31 dec: "vooral gitaar geluiden uitproberen wordt eerst"). Steeds dezelfde eigen testzin, gitaar … |
| `gym_neurie_proef.py` | Battle! Gym Leader: Jordi's geneuriede ideeen (31 dec) zo letterlijk mogelijk op de gitaar, boven de gekozen bas (dalende trap) en de drums. Gemeten … |
| `gym_nummer.py` | Battle! Gym Leader, het hele nummer (Jordi, 31 dec: "voor 1 had ik het idee voor de main gitaar rif en 4 en 5 is dan waar het nummer daarna heen … |
| `gym_shred_proef.py` | Battle! Gym Leader: shredintro's (Jordi, 31 dec: "beginnen met een shreddende gitaar die helemaal los gaat"; "de drums rollen goed"). Gitaarklank 2, … |
| `gym_solo_proef.py` | Battle! Gym Leader: intro-solo's op gitaarklank 2 (Jordi, 31 dec: "veruit het meest gitaar") met de drums van gym_drum_proef.py. Eigen noten. Per … |
| `item_check.py` | welke items zijn in deze rom te krijgen, en welke nuttige items nog niet? |
| `keurvel.py` | Keurvel voor sprites (SPRITE_WERKWIJZE, Checklist): eigen werk naast de bronnen, elk op 8× en 1×, op licht en donker, plus optionele close-ups. … |
| `klasse_check.py` | Controleert vaste teamregels per trainerklasse in alle .party-bestanden (vanuit de repo-root). Kabouter (GNOME): altijd minstens een soort uit de … |
| `klunp_gevecht.py` | Een nummer onder een echt gevecht met Klunp (Jordi, 26 dec: "geef Klunp een Beheeyem met Dimensional Warp [...] wij vechten met een Singulord, moves … |
| `leaders_ow.py` | Zet de overworlds van de gymleaders in de game: graphics, palet, tabellen (alleen stilstaande frames, zoals Brawly in Emerald). Bron: … |
| `model_vs_sprite.py` | Vergelijkvel model ↔ sprite (verplicht vóór Jordi bij elke sprite die uit een model/render komt). Gebruik: python3 tools/grounded/model_vs_sprite.py … |
| `nachtrit.py` | Cutscene nachtrit voor de ROM: zet de lagen van docs/concept/sprites/extra_sprites/nachtrit/nachtrit.py om naar tegels, kaarten, paletten en sprites. … |
| `personages_keep.py` | Bepaalt welke Hoenn- en Kanto-personages (Brock, Flannery, Red...) uit de game-ROM mogen en schrijft src/data/personages_weg.h (een #define per … |
| `regi_dots_tiles.py` | voegt de Regi-stippen toe aan de Cave-tileset (eenmalig, idempotent). Metatile 0x3A8 = stip uit (uitgesleten kuiltje in de grotvloer), 0x3A9 = stip … |
| `regi_statue.py` | grijze stenen standbeelden van Regirock/Regice/Registeel (uit de overworld-sprites), op een sokkel, als 32x48 RGBA (2x3 metatiles). Gebruikt door … |
| `rotom_appliance_icons.py` | itemiconen (24x24, 16 kleuren) voor de Rotom-apparaten. |
| `snow_tileset.py` | zet de sneeuw-tileset van CinnaYva (Pokémon Essentials-formaat, 2x vergroot) om naar een GBA secondary tileset (data/tilesets/secondary/snow). |
| `stijlmeting.py` | Meet of graphics uit één game lijken te komen: lijnkleur, lijndikte, aantal kleuren, losse pixels, pixelraster, lichtkant. Gebruik: python3 … |
| `trainer_sprites.py` | zet aangeleverde trainer-art (graphics/grounded/trainers/) om naar GBA-formaat. - Trainerfoto's: 64x64, 15 kleuren + transparant, onder de knieen … |
| `wrijving.py` | welke lange tonen wrijven? Zoekt per MIDI paren die minstens een kwart samen klinken op een halve toon (1, 11, 13 of 23 halve tonen), en de hoogste … |
