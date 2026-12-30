# Battle! Huacasa (gestart 26 dec)

**Jordi, letterlijk (26 dec):** "laten we een theme voor huacasa maken, ik wil het motief van mamallpa later in het nummer terug laten komen ook"; "huacasa is geen legendary".

Wat al vastlag over Huacasa (`../../sprites/huacasa/SPEC.md`, `../../POKEMON.md`): static encounter, "groot zoals snorlax"; de speler denkt dat het een ingang is
"en dan blijkt de hele tempel tot leven te komen"; "een van de traagste pokemon in de game". Ghost/Rock.

## Reset: eerst het genre (27 dec)
**Jordi, letterlijk:** "ok laten we een reset doen, eerst bepalen wat voor genre we ervan maken, ik wil vrolijk, iets van muziek wat past bij de andes, maar toch mysterieus en historisch klinkend".
Ronde 1 is daarmee vervallen; nieuwe clips pas als het genre gekozen is. Voorgelegd (Claude): **cachua** (rondedans, volgens vroeg-17e-eeuwse kronieken al populair vóór de Spaanse
verovering, snel 2/4; er staan cachua's in de Codex Martínez Compañón, ±1782-85; advies), **diablada** (koper en trommels, Oruro) en **Andesbarok** (*Hanacpachap cussicuinin*, 1631, Quechua).
Huayno is al Altiplano, sikuri is al Mamallpa, tinku lijkt op Realm Trio. Geen bestaande melodie overnemen.

## Ronde 2: vier genreproeven (27 dec, wacht op Jordi)
Jordi: "maak wat samples". Noten van Claude, geen bestaande melodie; het motief van Mamallpa zit er nog niet in. Opgenomen uit de game, niet in de ROM. Stijlkenmerken uit algemene kennis, niet aan echte opnames gemeten.

| Clip (`r2/`) | Verloop |
|---|---|
| `cachua.mp3` | 126 bpm; 0:04 gitaar, 0:11 viool met gitaar als antwoord, 0:19 tweede zin met koor, 0:27 eerste zin met strijkers en hoorn erbij |
| `diablada.mp3` | 116 bpm; 0:00 dreigend begin, 0:04 trombone, 0:12 trompet met trombone ertegenin, 0:21 majeur |
| `barok.mp3` (Andesbarok) | 104 bpm; 0:00 vierstemmig koor en orgel met een trom, 0:18 dezelfde zang met charango, viool en dansende trommel |
| `meng.mp3` (mengsel) | 122 bpm; 0:00 schelphoorn (gespeeld op een hoorn), 0:04 koor, 0:12 dezelfde koorzin als cachua op gitaar, 0:20 op viool, 0:28 alles samen |

Schrijven: `tools/grounded/fu_huacasa2.py`; opnemen: `MOTIEF=huacasa2 python3.11 tools/grounded/motief_opnemen.py <werkmap>`.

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
