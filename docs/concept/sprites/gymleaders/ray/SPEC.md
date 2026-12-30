# Ray – gymleader 7 (Grass), Switi Moksi City
**Jordi, 30 dec, letterlijk:** "Ik wil de Grass gym leider een kok maken geinspireerd door de man waar ik altijd eten bij ging halen toen ik nog op de universiteit zat. Man met een zwart petje, hindustaans surinaams uiterlijk, altijd vrolijk, kokschort maar verder normale kleding, voor de game moeten we hem iets meer inspiratie geven dus hij heeft in zijn schort oa kouseband en pepers. We noemen hem Ray"

- **Front r1 (30 dec):** prompt in `PROMPT_FRONT.txt`, bijlage `bijlage_front.png` (Pokémon Breeder uit Emerald: schort over gewone kleren). Staat ook in de Gemini-balie (`tr-ray-front`).
- **Shirt (Jordi, 30 dec):** "Ray krijgt een lange mouwen zwart shirt"; verwerkt in de prompt en de balie.
- **Van Claude, niet van Jordi:** houding (uitgestoken arm met Poké Ball, hand in de zij), jeans als "normale kleding", een lichte kleur voor het schort, rode en gele pepers, kouseband die uit de zak hangt.
- **Model r1 (30 dec), Jordi:** "Design prima, maar ik twijfel over consistentie sprite. Ogen bijv". Model en omzetting in `r1/`.
- **Ronde 2 (invulling van Claude):** alleen het gezicht: twee gelijke ogen, bredere lach, haarrand onder het petje. Prompt `PROMPT_FRONT_R2.txt`, balietaak `tr-ray-r2`, bijlage: het eigen model uit r1.
- **Model r2 (30 dec), Jordi:** "Ray is denk ik wel oke? Mits die consistent is en past". Nagemeten: stijl en maat passen, maar zijn benen vallen voor 90% samen met die van de Pokémon Breeder en de houding is dezelfde. De omzetting met handgekozen kleuren staat klaar als keuze: `r2/front.png`. Model en omzetting in `r2/`.
- **Ronde 3 (invulling van Claude):** volledig nieuwe prompt zonder eigen beeld als bijlage: zelfde ontwerp met een eigen houding. `PROMPT_FRONT_R3.txt`, balietaak `tr-ray-r3`.
- **Houding (Jordi, 30 dec):** "Ja Ray doen we nieuwe houding".
- **Model r3 (30 dec):** in `r3/`. Mening van Claude: eigen houding, ouder en vriendelijker; maar korte mouwen, terwijl Jordi "een lange mouwen zwart shirt" vroeg.
- **Oordeel r3, Jordi (30 dec):** "Ray dat die iets breder is is goed, hij was geen magere man, lange mouwen idd en het gezicht is nog niet helemaal pokemon stijl". **Ronde 4:** lange mouwen tot de polsen, stevig postuur, gezicht als de bijlage (Sailor; eerst stond er de Hiker, maar Jordi: "de hiker is zelf ontworpen, dus geen emerald gezicht"). Prompt `PROMPT_FRONT_R4.txt`, balietaak `tr-ray-r4`.
- **Model r4 (30 dec):** `r4/` (`front_r4.py`). Mening van Claude: raak, vertaalt bijna een op een; de gele peper is rood geworden (geen kleur over). Wacht op Jordi.
- Overworld pas als de front goed is.
- **Stijl (Jordi, 30 dec):** "Ray blijft gewoon": geen extra animestijl zoals bij de andere gymleaders.
- **AF (30 dec):** Jordi: "dan hebben we ze he" (Ray niet apart genoemd): `af/ray.png`.
