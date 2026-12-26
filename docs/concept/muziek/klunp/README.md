# Battle! Klunp (leider van Bleb Florp)

Enige bron voor dit nummer. Gestart 26 dec. Lessen uit het gesprek over het grunt-nummer (24-26 dec, helemaal nagelezen); volledige oordelen in `../../MUZIEK.md`, over de band in `../ANGINE_STUDIE.md`.

## Vast (Jordi, letterlijk)
- **Intro:** "belangrijkste is dat de intro hetzelfde blijft" (26 dec); "daarin houden we de intro hetzelfde want dat is gewoon de Bleb Florp team intro" (25 dec). Dus tot de riff op 7,67 s noot voor noot gelijk aan `MUS_FU_VS_BLEB`; het beeld (Klunps driehoek, BLEH op 6,98 s) is daarop goedgekeurd. Code: `grunt(..., na=...)`, controle: `klunp_intro_check.py`.
- **BLEH:** blijft zoals hij is. Hij is nooit veranderd; Jordi daarover: "prima, akkoord!" (26 dec).
- **Twee themes:** "1 grunt en 1 voor de driehoek, wat de leider is".
- "maak er wel echt een battle theme van, kan dus geen nummer van 6 min zijn denk ik".
- **7/8 tegen 2/4 is een voorstel van Claude**, door Jordi beantwoord met "prima". Geen eigen wens van hem: valt het tegen, dan mag het eruit.

## Wat werkte bij de grunts
- **Riff eerst, in korte clips.** Pas na zijn keuze het hele nummer. Clip 56 won: dicht bij huis, geen rust, vaak landen op de grondtoon, drie keer hetzelfde en dan het kwarttoontrapje ("specifiek dat stukje op 4-5 sec [...] dat voelt echt als angine de poitrine").
- **Klanken liggen vast:** gitaar 76, bas stand 2, drums met echte bekkens. Niet opnieuw zoeken.
- **De riff is de baas, de drums klimmen:** "sommige echte lekkere stukken best vaak herhalen terwijl de drums vervolgens steeds harder en sneller gaan spelen [...] dat vind ik wat de muziek echt lekker maakt". Over v4 versie 4: "een leuk trucje dat de drums sneller gaan spelen". Het tempo blijft gelijk.
- Break met funky bas en dubbele climax: "voegen allebei wat toe".
- Een climax heeft aanloop nodig: eerst dronen, dan samen, roffel, landing (in v1 kwam hij na 11 s en werkte hij niet).

## Wat niet mag
- **Doom:** kleine secunde of tritonus boven een lage pedaalnoot, powerchords, zware vervorming.
- **Te korte tonen:** gitaar en bas in achtsten of langer, doorlopend tot de volgende (geluid 85-90% van de tijd). Ook de eerste climax van de grunts (1:54-2:06) heeft nog korte dubbele aanslagen: niet kopieren.
- **Een los liedje boven de riff** ("1 instrument wil heel dominant de melodie gaan bepalen"; "het typische deuntje waar ik me telkens aan erg"). Wel: korte flarden met rust, of een kort loopje dat herhaalt.
- Freestyle ("geen battle theme"), lang aangehouden kwarttonen, kleine en grote terts door elkaar ("heel dissonant").
- Iets van de band overnemen.

## Voorstellen van Claude, nog niet besproken
- De grote climax eerder dan 2:25: veel gevechten zijn dan al voorbij.

## Richting (Jordi, 26 dec, letterlijk)
"intro prima, ik ben een beetje zoekende wat ik met het nummer wil, ik denk dat ik er wel een ander nummer van wil maken, een beetje zoals guzma anders is dan de team skull nummers"; "Het moet nog steeds dezelfde Angine stijl zijn, maar dan anders, dit lijkt teveel hetzelfde nummer".
- Intro is goedgekeurd. Alles na de intro begint opnieuw; eerst samen de richting kiezen, dan pas nieuwe clips.

## Riffproef ronde 1 (26 dec, afgevallen: "teveel hetzelfde nummer")
`../previews/fu_vs_klunp_r1_*.mp3`, 33 s, opgenomen uit de game; alleen de riff verschilt. Na de intro: 0:08 gitaar en kick, 0:13 bas en beat in 7/8, 0:17 kort loopje in 2/4 erboven (de drums tellen met dat loopje mee), 0:22 voller met bekkens, 0:27 iedereen de riff.

| Clip | Riff |
|---|---|
| a | de riff van de grunts met een achtste eraf |
| b | valt naar huis en blijft daar hangen |
| c | zwaarder, lang-kort |
| d | de riff van v4 versie 4 (die kent hij al) |

Gemeten: 0 noten vallen weg, geen vervorming, met bas erbij 0-1% stilte, intro gelijk (278 gebeurtenissen; opname gemiddeld 0,1 dB verschil).

## Maken
`python3.11 tools/grounded/fu_klunp.py`, `klunp_intro_check.py fu_klunp_a ...`, `bleb_opnemen.py <werkmap> klunp_a:36 ...`. Haal daarna `sound/songs/midi/mus_fu_klunp_*.mid` weg: een midi zonder regel in `midi.cfg` breekt `make`.
