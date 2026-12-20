# Rugsprites af (64×64, frontpalet, kleur 0 transparant, onderkant y 63)

Eén map met alle goedgekeurde ruggen: `<stam>.png` (bestandsstam = front in NAMEN.md), `8x/` om te bekijken.

- **Uit de werkbank (19 dec, 18 soorten):** Jordi's goedgekeurde Gemini-beeld in `gemini/`, natief raster in `nat/` (`gereedschap/natief.py`), omzetting `bouw.py` (frontpalet, wit aan de rand + witte gaten > 8 px = transparant, snippers < 6 px weg, onderkant y 63; Purrpillar: bovenste 46 rijen, Jordi's keuze). Nieuwe af-soort: Gemini-beeld in `gemini/`, `natief.py`, `python3 bouw.py <stam>`.
- **Eerder goedgekeurd (kopie, bron blijft staan):** batch 01 uit `pakketten/batch_01/af/` (palpaca_rug_v3, llamauler_rug_crop, cholucha_rug_v3, bandolingo_rug_vul_knip, coathief_rug_v3, vigiloot_rug_v3, nocticue_rug, moonkey_rug_knip), Zapacha `viscacha/rug/af/rug.png`, Sunperor/Gumfish/Hexpress uit `kandidaat/` (sunperor_rug_v2, gumfish_rug, hexpress_rug). Sunperor halverwege het lijf afgeknipt (Jordi 19 dec; rijen t/m 49, onderkant y 63); ongeknipt en knip t/m rij 52 in `varianten/`.
- **19 dec middag:** Clionice, Cryomet, Pitarex, Princadee, Flytron, Impyre, Sipmate (ongeknipt); Bootoo 46, Pitaleap 38, Pyrowyrm 46 rijen (Jordi's keuze); Blasphlamous geknipt halverwege de staartvlam (Jordi); Picaraio geknipt halverwege het donderschokje (Jordi, na ±20 rondes); Pupoodle. Bootoo: Gemini zette de kruin op de beeldrand, één grijze lijnrij erboven in `nat/bootoo.png`. Totaal 43.
- **Achtergrondfix (19 dec):** `bouw.py` telde alle wit > 225 als achtergrond en maakte ingesloten witte vlakken transparant; daardoor vielen wit/crème lijfdelen weg (Purrpillar, Lanymph, Globsnail, Curiqui, Soulibri, Cryomet, Bootoo). Nu is alleen zuiver wit (min > 251) achtergrond; lijfwit van Gemini is gebroken wit (236–250). Globsnail: ingesloten wit blijft (glimlicht, `GEEN_GATEN`). Alle werkbankruggen opnieuw gebouwd.
- **19 dec avond:** Singulord geknipt halverwege de buik (Jordi; zwarte gat zit op de front alleen aan de buikkant). Totaal 52.
- **19 dec, later:** Axolaunch, Buzzquito, Gnomad, Gnomini, Gnometrotter (gras, ijs, rots), Rowmate (met de hand: rietje in de kop van de kano weg, oog zwart met witte pupil; staat in `HAND` in `bouw.py`). Totaal 51.
- **19 dec, nacht:** Guaraneye, Guarangle, Hornlet, Impalar, Kudoro, Malhydra, Saunowman, Sloshie, Yetitowel (ongeknipt); Errorlog geknipt halverwege de glitch-pixelarm (knip na y 50), Missingraph. ong. 10 px onder de nek (knip na y 46) (Jordi; varianten in de werkbank). Totaal 63.
- **19 dec, nacht (2):** Huacasa (beeld uit de chat), Sputnot, Supernyx (ongeknipt; Sputnot in `GEEN_GATEN` voor de witte glans); Errorlog en Missingraph. opnieuw geknipt op Jordi's keuze (Errorlog na y 53, Missingraph. 8 px onder de nek); Orbiwatch gespiegeld (`SPIEGEL`, Jordi); Capybarrel geknipt na y 44 en met de hand het oog van de front (gespiegeld) erin gezet (`HAND`); Stinkling (ongeknipt); Cosmodome (zonnepanelen zitten op de front aan de buis achter de grote bol, niet aan de bol). Totaal 70.
- **19 dec, laat:** Brainglass, Grainglass, Mainglass, Capykart, Glyptot, Glyptitan, Pecklith, Terroraxe (ongeknipt); Hoatoxin met de hand: zwarte frons boven het oog in de kopkleur (`HAND`). Brainglass en Grainglass: natief.py koos een verkeerde pitch (51 resp. 93 rijen), opnieuw met pitch 16 (`natief.py in uit 15.9 16.1`). Totaal 79.
- **19 dec, nacht:** Krassault, Krickestro, Skinguin, Sunova (ongeknipt). Totaal 83.
- **20 dec:** Shuppetto 46, Dundragoon 43, Alphyena 43, Bibuilder 42 rijen (`KNIP`). Totaal 87.
- **20 dec, nacht:** Abra (regional), Batango, Ledinaut, Salticonda, Silicobra (regional), Solclipse, Stellet ("niet perfect, maar goed genoeg"), ongeknipt. Totaal 94.
- **20 dec, nacht (2):** Kadabra (regional), Alakazam (regional), Hauntflare, ongeknipt. Totaal 97.
- **20 dec:** Lunacrim 36, Dustly 41 rijen (`KNIP`). Totaal 99.
- **20 dec, ochtend:** Oddish, Gloom, Vileplume en Rufflet (regional), Harpiary, Hitmongroove, ongeknipt. Totaal 105.
- **20 dec, ochtend (2):** Altaria, Baltoy, Pincurchin en Swablu (regional), Oricorio cumbia/samba/tango, ongeknipt. Totaal 112. Claydol (regional): handversie afgekeurd, de nieuwe Gemini-versie gebruikt.
- **20 dec, ochtend (3):** Claydol (regional) (nieuwe Gemini-versie, Jordi: "laten we die van Gemini aanhouden omdat de hoek beter klopt"), Gengas, Lotad en Lombre (gaucho), Staryu (regional) gespiegeld (`SPIEGEL`). Lotad: oogwit werd een gat → `GEEN_GATEN`. Totaal 117.
- **20 dec, ochtend (4):** DJ Rotom, Hitmonchan en Hitmonlee (regional), Jynx (regional), Ludicolo (gaucho), Mr. Mime (regional), Mr. Prime, Poliwag, Poliwhirl en Poliwrath (regional), alle tien in één keer goed. Totaal 127.
- **20 dec, avond:** Mamallpa, Pumakay, Yakuray, Regiaqua. Totaal 131.
- Nog niet in de ROM.
