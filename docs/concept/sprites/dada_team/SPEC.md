# Dadaïstisch team (naam open)
Verhaal, gedrag en muziek: `../../VERHAAL.md` → Tegenstanders, `../../MUZIEK.md`.

## Besluiten van Jordi (24 dec, letterlijk)
- "we maken 4 verschillende van deze gasten, zwart-wit, wit-zwart, blauw-roze en rood-geel, betekent niet dat er maar 1 daarvan is."
- "midden van de ring zit in het midden van het lichaam. Maar ik moet wel ff kijken hoe dit uitpakt. Als dat niet lukt kunnen we altijd nog vierkantjes ervan maken ipv stippen."
- "de hoofden worden dan geometrische vormen zoals bij angine de poitrine"
- Patroon: A, ringen om elkaar heen (`patronen_r1.png`).
- "de overdreven grote hoofden, kostuums en lange neuzen zou ik wel over willen nemen", "niet volledig overnemen".

## Hoofden (voorstel van Claude; fronts door Jordi goedgekeurd)
| Kleur | Hoofd |
|---|---|
| zwart-wit | piramide |
| wit-zwart | kubus |
| blauw-roze | bol |
| rood-geel | cilinder |

Ook van Claude: ringen op het pak maar niet op het hoofd, pose op één been, handen en voeten effen, twee ronde ooggaten.

## Rondes
- **r1 zwart-wit: goed (Jordi, 24 dec):** "dit werkt imo goed, rare pose, duidelijke angine de poitrine inspiratie maar ook zeker niet hetzelfde". Prompt `PROMPT_front_r1.txt`, bijlage `bijlage_front.png` (Pokémaniac uit Emerald), model `r1/gemini_zwartwit.png`, 64×64 met 7 kleuren `r1/zwartwit_64.png` (`front.py`, zuiver raster van 16), vel naast Emerald en kleurproef `r1/vel_r1.png` (`vel_r1.py`). Ringen werken, vierkantjes zijn niet nodig.
- **Andere drie (Jordi, 24 dec):** "nu nog 3 andere met iets andere poses en andere hoofden, zullen we deze als basis gebruiken voor de volgende prompts?" Zelfde prompt met ander hoofd, neus, kleur en pose: `PROMPT_front_witzwart.txt`, `_blauwroze.txt`, `_roodgeel.txt`; Jordi over alle drie: "uitstekend". Poses en neusvormen van Claude.
- **Alle vier de fronts af (24 dec):** `af/<zwartwit|witzwart|blauwroze|roodgeel>_front.png` (64×64, 7-10 kleuren, zuiver raster), vel `af/vel_fronts.png`. Niet meer wijzigen.
- **Overworld r1:** eerst zwart-wit als proef, mal = originele Emerald-overworld Man 1 (Jordi: "doe een originele overworld sprite uit emerald, niet de hiker voor nu"; `PROMPT_overworld_zwartwit.txt`, bijlagen `bijlage_1_emerald_overworld.png` en `bijlage_2_zwartwit_front.png`), wacht op Gemini-model van Jordi. Daarna de andere drie en loopframes.
- Nog niets in de ROM.
