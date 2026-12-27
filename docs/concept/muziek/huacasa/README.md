# Battle! Huacasa (gestart 26 dec)

**Jordi, letterlijk (26 dec):** "laten we een theme voor huacasa maken, ik wil het motief van mamallpa later in het nummer terug laten komen ook"; "huacasa is geen legendary".

Wat al vastlag over Huacasa (`../../sprites/tempel/SPEC.md`, `../../POKEMON.md`): static encounter, "groot zoals snorlax"; de speler denkt dat het een ingang is
"en dan blijkt de hele tempel tot leven te komen"; "een van de traagste pokemon in de game". Ghost/Rock.

## Reset: eerst het genre (27 dec, wacht op Jordi)
**Jordi, letterlijk:** "ok laten we een reset doen, eerst bepalen wat voor genre we ervan maken, ik wil vrolijk, iets van muziek wat past bij de andes, maar toch mysterieus en historisch klinkend".
Ronde 1 is daarmee vervallen; nieuwe clips pas als het genre gekozen is. Voorgelegd (Claude): **cachua** (rondedans, volgens vroeg-17e-eeuwse kronieken al populair vóór de Spaanse
verovering, snel 2/4; er staan cachua's in de Codex Martínez Compañón, ±1782-85; advies), **diablada** (koper en trommels, Oruro) en **Andesbarok** (*Hanacpachap cussicuinin*, 1631, Quechua).
Huayno is al Altiplano, sikuri is al Mamallpa, tinku lijkt op Realm Trio. Geen bestaande melodie overnemen.

## Ronde 1: drie ondergronden (26 dec, vervallen)
Geen nummer: alleen de motor (bas, slagwerk, tussenstemmen). Er zit bewust geen eigen melodie in; die komt pas als de ondergrond gekozen is. Aan het eind komen de negen noten van
Mamallpa (B E G B, A G E D E) er langzaam overheen, om te horen of het samengaat. Ondergronden en keuzes zijn voorstellen van Claude. Niet in de ROM.

| Clip | Idee | Motor | Haar noten |
|---|---|---|---|
| `steen.mp3` (Steen op steen) | log en zwaar, met stiltes | 92 bpm; tubariff van twee maten met gaten, pauken en pizzicato antwoorden | vanaf 15,7 s op hoorn en koor, half zo snel |
| `binnen.mp3` (Er leeft iets binnen) | spookachtig, het rolt door | twaalven, currulao (shortlist: "lekker mysterieus"); twee marimba's die in elkaars gaten vallen | vanaf 16,4 s op koor en trombone, iets anders van ritme |
| `muur.mp3` (De muur komt los) | feller, meer gevecht | 116 bpm, trommels van de maracatu (shortlist: "themes die in een jrpg zouden kunnen zitten"), basriff, trombonestoten | vanaf 12,4 s op hoorn en koor, vier keer zo langzaam |

De F in de bas (een halve toon boven thuis, E) geeft in alle drie de onrust.

Schrijven: `tools/grounded/fu_huacasa.py`; opnemen: `MOTIEF=huacasa python3.11 tools/grounded/motief_opnemen.py <werkmap>`.
