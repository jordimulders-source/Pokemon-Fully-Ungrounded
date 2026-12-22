# Protagonist: 4 mannen, 4 vrouwen en een geheime alien (22 dec)
**Jordi, letterlijk:** "Ik wil iig voor de protag 4 mogelijke mannen en 4 mogelijke vrouwen, beide blond haar, blauwe ogen, witte huid, zwarte huidskleur en haren, meer afro zuid amerikaans uiterlijk, wat meer mestizo of hoe ze dat in zuid amerika noemen en wit met bruine haren en groene ogen. Het moeten geen pallette swaps worden en ik heb front, back en overworld nodig." · "als secret character een alien toevoegen, die je dan als een soort geheim kan ontdekken in het begin (dus voordat je character en naam gekozen hebt al)" · "ik ben niet goed in gedetailleerd menselijke characters te designen, wordt vaak te saai".

Vast uit `VERHAAL.md`: dertiger uit Castelia City, kantoorbaan opgezegd, nooit gereisd, weet weinig van natuur; alle keuzes dezelfde achtergrond.

## Voorstel Claude (alles hieronder is open tot Jordi kiest; namen zijn werktitels)
Rode draad: iedereen is op zijn eigen manier verkeerd voorbereid op de reis. Per personage één silhouet, één kleur en één ding op de rug (de rugsprite zie je het vaakst).

| Nr | Uiterlijk (Jordi) | Werktitel | Haar | Kleding | Herkenning achter/overworld | Kleur |
|---|---|---|---|---|---|---|
| M1 | blond, blauwe ogen, wit | De Overpakker | naar achteren, kort staartje | overhemd met opgerolde mouwen, das over de schouder, gloednieuwe wandelschoenen | trekkingrugzak met slaapmat, hoger dan zijn hoofd | kobaltblauw |
| M2 | zwarte huid en haren, Afro-Zuid-Amerikaans | De Jas | korte locs, opgebonden | lange stadsjas open over een coltrui, witte sneakers | de wapperende jaspanden | okergeel |
| M3 | mestizo | Geen Bereik | golvend zwart, snor | gilet en nette broek in rubberlaarzen, telefoon in de lucht | schuine aktetas, gilet met lichte mouwen | bordeaux |
| M4 | wit, bruin haar, groene ogen | De Toerist | krullen, ronde bril, korte baard | bloemenblouse, korte broek, zwarte sokken in kantoorschoenen | zonnehoed op de rug, heuptas | koraal |
| V1 | blond, blauwe ogen, wit | De Koffer | strakke bob | oversized blazer, sneakers | harde koffer met twee riemen als rugzak | rood op marine |
| V2 | zwarte huid en haren, Afro-Zuid-Amerikaans | De Afro | grote ronde afro met haarband | kort donsjack, wijde broek | afro en wijde pijpen | paars met oranje |
| V3 | mestizo | De Staart | hoge, zware paardenstaart tot het middel | mouwloze trenchcoat, blouse, bergschoenen | de zwiepende staart | zeegroen |
| V4 | wit, bruin haar, groene ogen | De Regenjas | rommelige knot met een potlood erdoor, sproeten | veel te grote regenjas, rubberlaarzen, verrekijker | klokvorm en knot | geel |

**Alien, "De Bezoeker":** doet alsof hij gewoon van kantoor in Castelia komt en niemand in de wereld zegt er iets van. Veel te groot pak met bungelende mouwen, das verkeerd om, bezoekerspasje. Rond hoofd met twee enorme ronde ogen op een dun nekje, los geïnspireerd op de Nazca-lijn "El Astronauta". Huid lichtlila.

**Ontdekken (voorstel):** op het titelscherm beweegt 's nachts soms één ster verkeerd. Druk je dan op een knop (niet Start of A), dan landt hij en staat de alien als extra keuze bij de personages.

## Techniek
- `playerGender` blijft M/V (teksten gebruiken het overal); het uiterlijk komt in een nieuw veld achteraan SaveBlock1.
- Nodig per personage: front 64×64; rug 64×256 (stilstaan + 3 frames balworp); overworld lopen en rennen (elk 9 frames van 16×32), daarna fiets, surfen, vissen en field move.
- Keuzescherm: `src/main_menu.c` (`Task_NewGameBirchSpeech_ChooseGender`).

## Volgorde
1. Recept testen op V1 en M2 (`PROMPTS.md`): front, dan rug in hetzelfde gesprek.
2. Overige zes + alien met hetzelfde recept.
3. Omzetten naar sprites; overworld-prompt met onze front + rug als bijlage (`docs/lessen/OVERWORLD_WERKWIJZE.md`).
4. Keuzescherm en geheim in de ROM.
