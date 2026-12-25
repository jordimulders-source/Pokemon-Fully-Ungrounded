# Kaseko voor Switi Moksi City (Smeltkroes)
Gestart 25 dec. Jordi (letterlijk): "Ik heb zin om een [k]aseko nummer te maken, denk dat het een stadstheme wordt"; "ik ben geen kenner, maar ik weet dat ik de muziek vrolijk vind, dus dat is het belangrijkste, dus als jij bronnen en lessen qua muziektheorie en instrumenten erbij pakt komen we een heel eind, dan is het vooral zoeken naar een melodie". Eerder over de genreclip: "mag het nog iets meer een surinaams achtig nummer klinken zoals je in een restaurant hoort".
Volgorde: ritme → melodie zoeken → heel nummer. **Vrolijk staat voorop.**

## Wat de bronnen zeggen (alleen via zoekresultaten gelezen; de sites zelf zijn vanuit de sessie niet bereikbaar)
- **Snare:** het rollende ritmepatroon op de snare is hét kenmerk (Snijders 1998, via de scriptie van R. Leeflang, Anton de Kom Universiteit 2024). Ritme strak en constant, met een clave-achtig patroon.
- **Skratji:** grote trom op een schraag, vaak met een bekken erop; drijft het nummer. De basdrum "komt veel overeen met bebop beats" (Ronald Snijders, Writteninmusic): losse accenten, niet alleen de tel.
- **Maat:** 2/4 (Snijders); een andere bron zegt 4/4. Een bpm of uitgeschreven patroon is **niet** gevonden.
- **Blazers:** altijd koper, tegenwoordig ook sax; fanfare-achtig, met riffs (Snijders, World Music Central). Trombone soms.
- **Zang:** voorzanger en koor om en om.
- **Verder:** elektrische gitaar en basgitaar (vroeger banjo en tuba of contrabas), maracas, later toetsen.
- **Herkomst:** kawina en bigi poku (straatfanfares, jaren 30), met calypso, jazz en marsmuziek-achtige bezetting. Niet verwarren met kasékò uit Frans-Guyana.
- Bronnen: writteninmusic.com (interview Snijders), ub1.uvs.edu (scriptie Leeflang), en.wikipedia.org/wiki/Kaseko, worldmusiccentral.org/kaseko, richeskarayib.com, folkways FW04233.

## Waarom de eerste clip (`genres/08_kaseko.mp3`) niet Surinaams klonk (vermoeden Claude)
Piano, koebel en tumba trekken naar salsa; de roffelsnare, elektrische gitaar, sax en een pratende skratji ontbraken.

## Ronde 1: alleen ritme (25 dec, beoordeeld)
`tools/grounded/kaseko_ritme.py`; 4 maten slagwerk, dan bas erbij, dan gitaar en maracas. Niet in de ROM. De precieze patronen en tempo's zijn van Claude, geen transcripties.
| Clip | bpm | Idee |
|---|---|---|
| `1_roffel.mp3` | 138 | roffelende snare voorop, skratji houdt de tweekwartsmaat |
| `2_vrije_skratji.mp3` | 138 | snare rolt gelijkmatig, skratji praat ertussendoor (bebop) |
| `3_bigi_poku.mp3` | 116 | ouder en gemoedelijker, fanfare met tuba |
| `4_feest.mp3` | 150 | moderner en sneller, bas loopt door |

**Oordeel Jordi (letterlijk):** "dat stuk wat er telkens vanaf 18 sec in komt maakt wmb kaseko. De percussie in 4 is vet, maar wel net teveel heavy metal, Motorhead achtig denk ik, sowieso twijfel ik een beetje over de percussie hier, ik heb het gevoel dat het teveel drums en dat ding wat je met je voeten bij drums doet is en niet genoeg echt percussie met de handne op bongos en vergelijkbare instrumenten".
Op die plek spelen de korte gitaarslagen naast de tel en de maracas (lezing van Claude, nog te bevestigen).

## Ronde 2: handpercussie (25 dec, wacht op Jordi)
Bas en gitaar van clip 4, vanaf maat 3. Zelfde script (`R2`). Niet in de ROM.
| Clip | bpm | Idee |
|---|---|---|
| `5_kawina_kaseko.mp3` | 138 | precies de goedgekeurde kawina-percussie (`genres/09_kawina.mp3`), geen voettrom of snare |
| `6_handen_en_roffel.mp3` | 144 | clip 4 met conga en bongo voorop, snare zacht, geen voettrom |
| `7_vraag_antwoord.mp3` | 134 | bongo roept, conga antwoordt; een zachte skratji-slag per maat |
| `8_alles_met_handen.mp3` | 150 | volste versie, korte snareroffel aan het eind van een zin |

**Oordeel Jordi (letterlijk):** "het is nog te hard voor mijn gevoel, wat zeggen je onderzoeken"; daarna "heb je iets aan mp3s?" (ja; hij stuurt mogelijk voorbeelden, niet in de repo).
Gemeten: clips 5-8 hebben 8,7-9,1 aanslagen per seconde en 24-26% slagwerk in het geluid. Ter vergelijking: titel-cumbia 5,4 en 19%, bossa nova-dorp 4,2 en 10%, taquirari 5,5 en 8%, vallenato 5,9 en 9%, kawina-clip 8,4 en 16%. Kanttekening: onze clips hebben nog geen melodie, dus het slagwerkaandeel is vanzelf hoger.
Bronnen (zoekresultaten): Lieve Hugo, "King of Kaseko", is vrolijk en energiek maar ook "smooth and mellow when it calls for it" (Rate Your Music); "Swingende gezelligheid" (MusicMeter). Over hoe hard of zacht het slagwerk hoort te zijn is niets gevonden.
Plan ronde 3: ongeveer half zoveel slagen, zachter aangeslagen, lager tempo, gitaar en bas voorop, snare hooguit als fluistering; bij voorkeur eerst meten aan mp3's van Jordi.

Nog nodig: een saxofoonsample (niet in de repo).
