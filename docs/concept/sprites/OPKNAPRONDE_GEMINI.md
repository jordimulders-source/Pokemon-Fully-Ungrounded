# Opknapronde via Gemini (19 nov)

Bestaande, goedgekeurde designs die nog "een beetje 2D" staan opnieuw via Gemini laten tekenen (zoals Curiqui). Regels: `docs/lessen/GEMINI.md`.

## Jordi (19 nov, letterlijk)
- "het model blijft, in tegenstelling tot curiqui ben ik volledig tevreden met het design van soulibri en picapau. Picaraio ziet er nog een beetje klunzig uit en hummlet is net niet genoeg een hummingbird chick, maar heb ik toen maar opgegeven zodat we resultaat konden boeken. Moonkey doen we daarna ook trouwens."
- **Picapau:** "Allereerst Picapau beginnen, die moet gewoon driekwart staan en voor de rest precies hetzelfde."
- **Picaraio:** "mag iets meer de gen 1 Raichu pose, en de krullen bovenop het hoofd mogen iets natuurlijker naar beneden golven. Kleuren en staart verder prima, hoofd is een beetje knullig, snavel mag iets meer fearow achtig."
- **Moonkey:** "ook prima model en design, maar iets betere pose."
- **Soulibri:** "mag nog wat meer een typische kolibrie pose, maar behoud de kleuren en design"
- **Llamauler:** "llamauler is idd erg plat, niet helemaal goed in verhouding, niet goed aangekleed, handschoenen kunnen beter en de kop is net niet llama genoeg"; handschoenen: "ja de handschoenen behouden, hij wisselt juist van vechtstijl en dat vind ik prima". Rest in `llamauler_lijn/fase2/gemini/PROMPT.md`.
- **Hummlet:** "net niet genoeg een hummingbird chick". Antwoorden (19 nov): wat mist: "wat betreft vraag 1 alles, maar wat wel goed vertaalt naar een sprite"; snavel "Langer en dun, dicht"; kleuren "Ja, kleuren blijven"; pose "Bolletje zoals foto 5".

## Tweede ronde (19 nov)
- Jordi: "het gaat niet zo zeer om design aanpassen, maar het gaat echt om het netter maken, betere pose, oppoetsen etc" · "Oud is niet per se fout he, het gaat om kleine AI foutjes, inconsistenties etc"
- **Palpaca:** "palpaca heeft bijv nog steeds een beetje een gek aangezicht, daar gaat het mij vooral om" · "Belangrijk hierin is dat de sprite moet zijn zoals een alpaca in het echt loopt, dat is anders dan een paard doet toch? Het design moet zo blijven alleen de pose moet natuurlijker, de hoek moet natuurlijker, hij moet netter"
- Spooktrein fase 3: "toch nog wel een slordige sprite, die zou ondanks dat die nieuw is wel een opknapbeurt kunnen gebruiken denk ik"

## Coathief (19 nov)
- Jordi: "we gaan coathief fixen, hoeft niet veel gefixed te worden, paar kleine dingetjes" · "nee het is de pose vooral, die is zijwaarts" · "en een wat nettere afwerking" · "het design concept is prima"
- Pose (antwoord 19 nov): zelfde pose als in oktober (naar je toe lopen, confrontatie, één voorpoot opgetild), nu echt driekwart.

## Volgorde en stand
| soort | map | stand |
|---|---|---|
| Picapau | `picapau/gemini/` | **af** (19 nov, `picapau/af/`) |
| Picaraio | `picaraio/gemini/` | **af** (19 nov, `picaraio/af/`) |
| Soulibri | `soulibri/gemini/`, `soulibri/sprite/` | **af** (19 nov, Jordi: "uitstekend, frame 1 en 2 zijn klaar"; frame 1 + frame 2 + uit-de-bal-gif in `soulibri/af/`) |
| Moonkey | `moonkey/gemini/`, `moonkey/sprite_r3/` | **af** (19 nov, `moonkey/af/`; Gemini r3 als model, ogen uit de oude sprite, symmetrische maan B; Jordi: "uitstekend") |
| Nocticue | `nocticue/gemini/`, `nocticue/sprite_r4/` | **af** (19 nov, `nocticue/af/`; Gemini r4 als model, driekwart, streep tussen de ogen smaller in de sprite; Jordi: "nice") |
| Hummlet | `hummlet/gemini/`, `hummlet/sprite/` | **af** (19 nov, Jordi: "Akkoord"; sprite r3 met oog a, oog b bewaard als `af/kolibrie_pre_oogB.png`) |
| Palpaca | `palpaca/gemini/`, `palpaca/sprite/` | **af** (19 nov, `palpaca/af/`; model = Gemini r4 + achterpoten uit r10 (foto als posebron), telgang; sprite r5; Jordi: "r5 is beter") |
| Spooktrein fase 3 | – | geparkeerd (20 nov): opknap-r1 (hele sprite) kopieerde de lelijke koeienvanger; r2 (alleen koeienvanger) gaf de hele trein zonder geest. Jordi: "laat maar zitten voor nu, hier moeten we iets anders voor bedenken". `hexpress/gemini/opknap/` |
| Coathief | `coathief/gemini/`, `coathief/sprite/` | **af** (19 nov, `coathief/af/`; Gemini r1 als model, oog rood, oren zwart, lijf met volume; sprite r7) |
| Llamauler | `llamauler_lijn/fase2/gemini/`, `llamauler_lijn/fase2/sprite/` | **af** (21 nov, Jordi: "r7 akkoord"; `llamauler_lijn/fase2/af/`, oud in `af/oud_voor_gemini/`) |

## Sunperor (27 nov)
- Jordi (na twee mislukte icoon-prompts): "maar dit is wel een lelijke snavel en het gezciht klopt niet meer, we kunnen wel nog proberen te doen wat bij soulibri lukte, vgm is deze sprite grotendeels zonder gemini gemaakt, we kunnen vragen of gemini deze pose kan fixen". Prompt in Coathief-opbouw (echte driekwart, design bevroren) in de chat gegeven; bijlage `graphics_proef/sunperor_front_8x.png`.
- p1 (`graphics_proef/sunperor_opknap_p1.png`): Jordi "nee nu maakt die een non sprite model" (gladde illustratie; vertakte staf, gespreide vleugel, kroon zonder eigen patroon). Oorzaak: de vaste stijlregel uit de Coathief/Picapau-prompts ("64x64 pixel sprite, max 16 colors, 1 px dark outline …") ontbrak. p2 in de chat met stijlregel en AVOID.
- p2 (`graphics_proef/sunperor_opknap_p2.png`): Jordi "nee het lukt hem niet, hier is het gezicht niet mooi en de sprite is amper anders". Sunperor-opknap en -icoon geparkeerd; front blijft zoals hij is.
- Jordi over p2 ook: "en de staf is geen staart meer". Gestopt na 2 opknappogingen (Claude: Gemini wisselt tussen illustratie en bijna-kopie; de front is goedgekeurd).
