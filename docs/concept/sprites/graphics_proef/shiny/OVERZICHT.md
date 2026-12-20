# Shiny-voorstellen (27 nov)

Eén idee per lijn (evoluties delen het idee). Alleen voorstellen: niets in `graphics/` of `src/`. Een shiny is een paletwissel (zelfde 16 indexen); kleur per kleurgroep, omlijning/ogen blijven (regels `docs/lessen/GRAPHICS.md`).

- Vellen (3x, normaal | shiny, per lijn een rij): `vel_new_1.png`, `vel_new_2.png`, `vel_evolutions.png`, `vel_regional.png`, `vel_legendaries.png`.
- Paletten: `<slug>_shiny.pal` (JASC-PAL, 16 kleuren; `_B` = optie B), voorbeelden in `png/`.
- Opnieuw maken: `python3 maak_shiny.py` (recepten in `recepten.py`); indexkaart als kijkhulp: `python3 maak_shiny.py idx <slug>`.

Bij drie lijnen twee opties (A/B); de rest één voorstel. **Bij meerdere keuzes geldt A** (Jordi, 20 dec: "bij shinies met meerdere keuzes mag je voor A gaan").

## Ronde 2 (20 dec), vel `vel_ronde2.png`
Jordi over ronde 1: "bootoo en bandolingo lijn vind ik niet zo mooi, bootoo mag wit oog gele mond en misschien nog een andere kleur, gnomini lijn mag het lichaam ook van kleur veranderen, capybara lijn verandert niet genoeg, impalar en lotad lijn zijn niet verschillend genoeg en waar zijn pumakay, yakuray en mamallpa?"
- Pumakay, Yakuray en Mamallpa (en Tillegs, Harvestilt, Stellet, Supernyx, Singulord) zijn na 27 nov ontworpen en hadden nog geen recept; nu wel. Het script werkte niet meer sinds de soortenlijst in NAMEN.md staat en de bestanden hernoemd zijn: `slugs.py` koppelt spritepad → receptnaam (via de vorm van de sprite gevonden).
- Bootoo: oog en bek-binnenkant delen zwart met de omlijning; `SPLIT` in `recepten.py` zet die pixels op vrije indexen 13–15 (normale kleur gelijk, dus de gewone sprite verandert niet; de ROM-sprite krijgt deze indexen mee).
- Nieuwe ideeën: Bandolingo-lijn A goud / B zwart-zilver; Bootoo A oog wit + bek geel / B ook lijf kaneel; Gnome-lijn lijf A perzik / B hemelsblauw; Capybara A leigrijs-blauw / B rozerood; Impala A zwart staal / B groen patina; Lotad (gaucho) A hemelsblauw / B wijnrood; nieuwe soorten één voorstel. Standaard A, tenzij Jordi B kiest.



## New

- **Alpaca-lijn**: vacht chocoladebruin (zwarte lama), rode weefsels worden goud — **B:** vacht zilvergrijs (rose-grey alpaca), rode weefsels turkoois
- **Bandolingo**: vacht vosrood
- **Coathief**: vacht kastanjerood, zwart wordt nachtblauw
- **Vigiloot**: grijze vacht wordt roodbruin (rode-panda-kleuren)
- **Nachtaap-lijn**: paarse vacht wordt diep zeegroen; Curiqui's cyaan wordt goud
- **Cavia-lijn**: oranje/strokleurige vacht wordt lila (lilac-cavia)
- **Inca-vogellijn**: goud van Inti wordt zilver van Killa (maan): geel/oranje/rood wordt zilverblauw
- **Zapacha**: vacht leigrijs, gele punten worden elektrisch cyaan
- **Kolibrie-lijn**: paars wordt smaragdgroen (echte kolibrieglans), Soulibri's turkoois wordt magenta
- **Specht-lijn**: onweer: geel wordt bliksemblauw, bruin wordt leigrijs
- **Poedel-lijn**: witte pluis wordt roze (roze poedel)
- **Bootoo**: grijs-wit verenkleed wordt kaneelbruin (schorskleur)
- **Sneeuwbolslak-lijn**: ijs wordt roze (rozenkwarts), komeetstaart goud
- **Steenjaguar-lijn**: steen wordt jade, bruine mozaïekstukken rood-oranje (spondylusschelp)
- **Blobfish-lijn**: groen: limoen-winegum, pistachepudding met donkergroene lagen
- **Spooktrein-lijn**: roest wordt kopergroen (verdigris), groene geest wordt paars
- **Pitahaya-lijn**: roze schil wordt geel (gele pitahaya)
- **Vuurwerk-lijn**: roze axolotl wordt blauw (blauw vuurwerk)
- **Mate-lijn**: bruine kalebas wordt bordeauxrood leer
- **Robotvlieg-lijn**: staal wordt messing, paarse LED wordt groen
- **Vuurduivel-lijn**: blauw vuur
- **Gnome-lijn**: klassieke tuinkabouter: muts wordt rood (bij de trotters hun rots/ijs/blad-muts), blauwe broek groen
- **Satelliet-lijn**: paars/wit metaal wordt goudfolie (zoals echte satellieten), zonnepanelen blijven
- **Capybara-lijn**: vacht goudblond (bij Capykart kleurt de kar mee: zelfde paletindexen)
- **Levende tempel**: grijze steen wordt goud (El Dorado)
- **Impala-lijn**: brons/zilver/goud wordt blauw geslepen staal (gunmetal)
- **Glitch-lijn**: grijs wordt Game Boy-groen (DMG-scherm)
- **Guaraná-lijn**: rode vruchten worden goudgeel (onrijpe guaraná)
- **Sneeuwmonster-lijn**: sneeuw wordt roze (watermeloensneeuw)
- **Hoatzin-lijn**: veren aubergine, geelgroene kuif wordt oranje
- **Zandloper-lijn**: goudzand wordt roze zand
- **Terreurvogel-lijn**: bruine veren worden donker petrol — **B:** bruine veren worden goudbruin (okergeel)
- **Glyptodon-lijn**: schild wordt rood zandsteen (Talampaya)

## Evolutions of existing Pokémon

- **Hitmongroove**: bruin lijf wordt staalblauw, groen wordt rood
- **Krassault**: rood wordt groen (zoals de shiny Octillery)
- **Shuppetto**: rood wordt koningsblauw
- **Skinguin**: rood verenkleed wordt marineblauw
- **Dundragoon**: geel lijf wordt roze (zoals de shiny Dunsparce)
- **Alphyena**: grijze vacht wordt goudbruin (zoals de shiny Mightyena)
- **Bibuilder**: vacht goudgeel (zoals de shiny Bibarel)
- **Sunflora-evolutie**: gele bloembladen worden oranje (zoals de shiny Sunflora)
- **Krickestro**: rood wordt goudgeel
- **Solrock-evolutie**: corona wordt blauw (koude zon)
- **Bloedmaan**: bloedmaan wordt blauwe maan
- **Emolga-lijn**: geel wordt elektrisch cyaan, zwart wordt nachtblauw
- **Ledian-evolutie**: rood wordt oranjegoud (zoals de shiny Ledian)

## Regional forms / convergent

- **Silicobra-lijn (Uyuni)**: zoutwit wordt roze zout
- **Abra-lijn (charlatan)**: grijs wordt goudbruin (zoals de shiny Alakazam-lijn)
- **Dustly-lijn**: bruine dwerg wordt indigo
- **Rufflet-lijn (harpij)**: grijs wordt goudbruin (goudarend)
- **Oddish-lijn (onderwater)**: lava en bladeren worden violet (diepzeegloed)
- **Baltoy-lijn (Tiwanaku)**: zandsteen wordt groen andesiet
- **Swablu-lijn (onweerswolk)**: onweerswolk wordt roze avondwolk
- **Oricorio-dansen**: hoofdkleur van de jurk wordt goud — **B:** hoofdkleur van de jurk wordt zilverwit
- **Pincurchin**: rode stekels worden turkoois
- **Staryu-lijn (koekje)**: matchakoekje met roze glazuur
- **Lotad-lijn (gaucho)**: bruine hoed/poncho wordt rood (poncho salteño)
- **Mime-lijn (bokser)**: zwart-wit wordt sepia (oude foto)
- **Jynx (sirene)**: oranjebruine veren worden zeegroen
- **Poliwag-lijn (harlekijnpad)**: geel wordt limoengroen, zwart wordt groenzwart (groene harlekijnpad)
- **Grimer-lijn**: modder wordt paars (knipoog naar de gewone Grimer)
- **Hitmonlee (glas)**: gloeiend glas wordt kobaltblauw glas
- **Hitmonchan (ijs)**: blauw ijs wordt lila ijs
- **DJ Rotom**: oranje wordt magenta

## Legendaries

- **Regiaqua**: blauwe draaikolk wordt zeegroen
- **Regicosmo**: oranje planeet wordt blauw (Neptunus)
- **Hanan Pacha**: gouden veren worden zilver

## Aandachtspunten

- Capykart: kar en capibara delen dezelfde paletindexen, dus de kar kleurt mee.
- Lombre, Sunflora-evolutie en Poliwag hebben het kleinste verschil (gemeten); op het vel wel duidelijk zichtbaar.
- Mr. Mime (bokser) is puur grijs: sepia via een vaste basisindex (`_base_grijs`), anders wordt het doel bij wit onzichtbaar.
- **Keuze (Jordi, 20 dec): "bandolingo lijn en gnomini B, de rest A".** In `recepten.KEUZE`; de gekozen paletten van alle 137 staan in `af/<stam>_shiny.pal` (stam = bestandsnaam uit NAMEN.md). Let op: Bootoo's ROM-sprite moet de indexsplitsing (`SPLIT`, oog 13/14, bek 15) meekrijgen, anders werkt het shiny-palet niet.
