# Instructie: de melodie verdelen (verplicht voor elk nieuw nummer)

Eerst `MUZIEK_KERN.md` lezen (volgorde en controles); dit gaat dieper in op nummers die op een melodie rusten.

Jordi (19 dec, over Battle! Mamallpa v4): "Dit is echt zoveel beter dan wat je hiervoor deed"; "leg me uit hoe je nu
tot deze doorbraak bent gekomen dat niet meer 1 instrument toontje telkens de melodie speelt, want andere gesprekken
komen daar niet uit [...] ik wil dat je daar namelijk een instructie over schrijft, zodat ik niet telkens dezelfde
resultaten krijg".

De fout die steeds terugkomt: Claude schrijft een melodie, geeft die aan één instrument (meestal een fluit) en zet er
begeleiding onder. Ook als er daarna lagen bij komen, blijft het "één toontje met instrumentatie erachter". Een
melodie verdubbelen, harmoniseren of met effecten aankleden lost het **niet** op (Realm Trio v1–v5, Mamallpa v1–v3).

**Aanvulling (22 dec, Jordi over Realm Trio A/B/C: "Wederom is het 1 toon die de algemene melodie drijft"): de melodie laten
wisselen van instrument is niet genoeg en `melodie_check.py` toetst dit niet.** Originele Gen 3-nummers hebben twee melodieën
tegelijk die bijna even sterk zijn, een bas met een eigen riff en delen zonder leidende melodie. Lees
`docs/concept/muziek/LAGEN_STUDIE.md` en meet met `lagen_studie.py --tweede` vóór je iets nieuws schrijft.

**Rijker geluid (Jordi, 25 dec):** "Ik houd ervan als een sound rijker is, dus een bas die niet per se hetzelfde doet als een gitaar bijvoorbeeld." Twee instrumenten op dezelfde lijn (zoals hoorn + strijkers
unisono in het voorbeeld hieronder) tellen als één laag; zet er andere lijnen naast, met eigen ritme, ook in de bas. Controle: `python3.11 tools/grounded/dominant_check.py <song>`.

**Variatie tussen nummers (Jordi, 22 dec):** met één dragende melodie "zijn zeker goede nummers [...] te bouwen", maar voor een
hele originele OST "is variatie daarin belangrijk". Kijk vóór elk nieuw nummer in `docs/concept/MUZIEK.md` hoe de vorige nummers
zijn opgebouwd en kies een andere opbouw.

## Wat de doorbraak was (Mamallpa v3 → v4)
1. **Niet de bronnen op internet.** Online staat vrijwel geen bruikbare analyse van Pokémon-muziek (vooral meningen
   van fans; Splice, Smogon en Famiboards zijn vanuit de sessie niet eens bereikbaar). Niet op wachten.
2. **Wel: de echte Game Freak-nummers meten die al in de repo staan** (`sound/songs/midi/mus_vs_*.mid`, met de
   instrumentnamen uit hun voicegroup). `tools/grounded/melodie_check.py` laat per 16e zien welk instrument de bovenste
   stem speelt, als aandeel en per 4 maten. Uitkomst:
   | Nummer | wie draagt de melodie |
   |---|---|
   | Kyogre/Groudon/Rayquaza | wisselt om de 4 maten: buisklok → trompet → strijkers → fluit → trompet |
   | Wild gevecht (Emerald) | trompet 35 %, strijkers 25 %, blokgolf 13 %, rest verdeeld |
   | Frontier Brain | strijkers 37 %, harp 14 %, hoorn 13 %, gitaar, pauken … |
   | Champion | strijkers, met fluit, hoorn en blokgolf als afwisseling |
   De fluit heeft overal hooguit ±10 %. De melodie zelf is traag (± 2–4 noten per maat, lange tonen); de drukte zit
   in de bas, ostinato's en arpeggio's (Regi: slapbas 10,5 noten/maat, twee blokgolf-ostinato's 8/maat).
   Zie ook `docs/concept/muziek/LEGENDARY_STUDIE.md` (zelfde conclusie uit een ander gesprek).
3. **Het arrangement opnieuw opgebouwd vanuit rollen per deel**, in plaats van lagen toevoegen aan een bestaande
   fluitmelodie. Het instrument dat eerst alles droeg (de zampoña's) werd in de meeste delen de **begeleiding**
   (een snel hoquetus-ostinato), en kreeg de melodie alleen op de momenten die er echt om vragen.
4. **Wat Jordi goed vond niet aangeraakt** (ritme en slagwerk). Alleen de verdeling van de melodie veranderde.
5. **Gemeten vóór het naar Jordi ging**, met dezelfde tool als op de Game Freak-nummers.

## Werkwijze (stap voor stap)
1. **Vorm vastleggen** (intro, A, A2, B/C, …; per deel 4–8 maten).
2. **Per deel één melodiedrager kiezen, steeds een andere klankfamilie.** Volgorde-idee: koper/hoorn → het
   identiteitsinstrument (bv. zampoña) → koor of strijkers → getokkeld (charango-tremolo, harp, gitaar) → tutti.
   Het identiteitsinstrument krijgt de melodie op de signatuurmomenten (intro, één deel), niet overal.
3. **Melodie traag houden:** lange tonen, ± 2–5 noten per maat. Snelle loopjes horen in de begeleiding.
4. **Elke andere laag een eigen rol, register en ritme geven:**
   - bas (pedaal/ostinato), puls (slagwerk, pauken/bombo), beweging (ostinato/arpeggio in 16en),
     vlak (aangehouden akkoorden: strijkers, koor), tegenstem (lange noten, een terts/sext onder de melodie).
   - Het beweeg-ostinato staat in een **ander register** dan de melodie (onder, zoals bij Mamallpa, of erboven, zoals
     bij Regi), nooit in hetzelfde register: anders klinkt het als één instrument dat alles doet.
5. **Het oude melodie-instrument hergebruiken als begeleiding** (bv. zampoña-hoquetus als ostinato), zodat de klankkleur
   van het nummer blijft.
6. **Meten:** `python3 tools/grounded/melodie_check.py <song>` (songnaam zonder `mus_`). Eisen:
   - geen instrument boven ± 50 % van de bovenste stem (behalve een bewust tutti-slot);
   - de regel "per 4 maten" wisselt minstens om de 8 maten van instrument;
   - vergelijk met een Game Freak-nummer: `python3 tools/grounded/melodie_check.py vs_wild`.
   Staat het ostinato boven de melodie, dan meet de tool het ostinato: kijk dan zelf per deel welk spoor de melodie
   speelt.
7. **Kanalen bewaken** (max. 10 DirectSound-stemmen tegelijk): de stemverdeler (`build` in `fu_themes.Arr`) gooit
   noten weg van wat laag in `order` staat. Zet melodiedragers, bas, slagwerk en de ritmepartij hoog; laat liever
   verdubbelingen (octaaf-zampoña's) vallen dan de puls. Doel: 0 % verlies bij melodie en puls.
8. **Opnemen en Jordi alle versies laten horen** (`batchrec.py`), met per variant de tijden van de delen.

## Voorbeeld: Battle! Mamallpa v4 (goedgekeurd als richting, `_b` gekozen, 19 dec)
| Deel | tijd | melodie | begeleiding |
|---|---|---|---|
| intro | 0 s | zampoña-roep (signatuur, zoals de fluiten van Ho-Oh) | alleen fluiten, dan een bombo-roffel |
| A | 12 s | hoorn + strijkers (unisono) | zampoña-hoquetus in 16en onder de melodie, charango-rasgueo, bas, bombo |
| A2 | 28 s | zampoña's (sikuri) | strijkers-tegenstem (lange noten), koor zwelt aan |
| C | 44 s | koor + strijkers | zampoña-ostinato, halve en dan volle puls (climax) |
| B warm | 60 s | charango-tremolo | zampoña's en strijkers houden akkoorden aan, lichte puls |
Gemeten bovenste stem: zampoña 34 %, strijkers 33 %, charango 20 %, hoorn/koor de rest. Code:
`tools/grounded/mamallpa_theme.py` (functies `lead`, `ostinato`, `charango_melody`).

## Snelle controle vóór elk muziekbericht aan Jordi
- [ ] Draagt één instrument (vooral een fluit) meer dan de helft van de melodie? → herverdelen.
- [ ] Is de melodie het drukste spoor? → loopjes naar het ostinato, melodie langere tonen.
- [ ] Heeft elke laag een eigen register én ritme?
- [ ] `melodie_check.py` gedraaid en de uitkomst in het bericht gezet?

## Lessen uit Battle! Mamallpa v6-v9 (23 dec)
- Blijft een opbouw "hangen" terwijl de melodie wel beweegt: kijk naar het akkoord. Vier maten op hetzelfde akkoord staat stil; laat de bas meeklimmen in plaats van de melodie hoger te maken.
- "Er lijkt een maat afgekapt": tel de zinnen. 6 maten = 4 + 2, dus de tweede zin mist zijn einde.
- Een rustig deel hoeft niet af te remmen; minder slagen per maat geeft hetzelfde gevoel op gelijk tempo.
- Korte versieringen plus een echo klinken als dubbele tonen (afgekeurd in v7 C).
- "Geleidelijk terug" per maat meten in de opname: de groep fluiten gaf eerst een sprong van bijna 5 dB.
- Akkoorden per halve maat wisselen op hoog tempo (±140 bpm) klinkt dissonant door de naklank en door D naast D#; één akkoord per maat, en B zonder septiem onder loopjes.
- Een solofluit op één spoor klinkt afgekapt: `detach` haalt de naklank van elke noot af (een noot van 2 zestienden houdt er 0,5 over). Wissel de noten over twee sporen met dezelfde klank en plek (`toyo`/`toyo2`).
- Een zin die terugkeert altijd helemaal en aan één stuk (4 maten); 2 maten en dan opnieuw beginnen voelt onderbroken (Jordi).
- Laat een bekende zin nooit terugkeren in een oplopend tempo: elke maat duurt dan anders en de zin voelt afgekapt (Jordi). Tempo wisselen op de grens tussen twee zinnen, en in seconden rekenen, niet alleen in maten.
- Spreek eerst af welk stuk iemand bedoelt ("roep" was voor Claude de intro, voor Jordi de hymne); een kale clip met een tik per maat had vijf rondes gescheeld.
- Een goedgekeurd deel nooit weghalen om iets anders passend te maken; moet het toch, meld het dan vooraf (ritmestuk van 0:08, Mamallpa v16).
- Controleer elk rustig stuk op stiltes >= 0,12 s in de opname: bij `hock` met een oneven aantal noten per maat speelt dezelfde fluit over de maatstreep door en kapt `detach` de laatste noot af. Repareer na de `rnd`-afwijkingen, anders verschuift de rest mee.
