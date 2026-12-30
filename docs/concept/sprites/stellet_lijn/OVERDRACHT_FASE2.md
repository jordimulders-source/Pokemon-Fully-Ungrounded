# Overdracht: ster-pseudo fase 2 (supernova) en fase 1 (ster)

Lees eerst `SPEC.md` (hier) en `docs/concept/IDEEEN.md` → "Ster → supernova → zwart gat" (alle citaten van Jordi).

## Stand (29 nov)
- Fase 3 (zwart gat) frontsprite klaar: `fase3_zwart_gat/eindkeuring/ek4/` (ek4 of ek4_dij; keuze Jordi open → naar `fase3_zwart_gat/af/`, overzichtsvel, CHANGELOG, Stand van zaken).
- Model fase 3 = `fase3_zwart_gat/model/model.png`: zwarte bol als romp met spiraal (oranje → blauw-wit naar de kern, blauw-witte rand), zwevende blauwzwarte scherven als vleugels en achter de kop, oranje ogen zonder pupil, geen mond, glad glanzend lijf zonder schubben, twee poten, staart met lichtblauw-witte spies, zweeft, 3/4 naar links.

## Vast voor de hele lijn (Jordi)
- Dragon/Cosmic, alle drie de fases. Wyvern; "Fase 3 is dan echt een complete wyvern, maar die evolved er met gradaties naartoe, ze mogen wel in alle fases er echt al kosmisch/buitenaards uit zien".
- Fase 1 "blauw-wit". Buitenaards: ogen zonder pupil, geen gewone mond of gloeiende mond, glad lijf zonder schubben, zweven; GEEN sterrenhemel in vliezen ("in een sprite niet te tonen").
- Niet Charizard-achtig (silhouet, kopstekels). Vleugels "buitenaards/kosmisch" → zwevende scherven werkten.
- Ideeën van Claude die Jordi "zien zitten" (geen detailbesluiten; voorleggen vóór prompten): kleurverloop blauw-wit (fase 1) → rood/oranje/paars (fase 2, ontploffing) → zwart met oranje (fase 3); vleugeltabel: fase 1 voorpoten met kleine vliezen (laag, op vier poten), fase 2 halve/gescheurde vleugels (half rechtop), fase 3 volle vleugels; fase 2 kern gloeit door barsten, schokgolfkraag.
- Let op: fase 3 heeft nu scherven i.p.v. vliezen; de gradatie naar scherven toe moet opnieuw met Jordi besproken worden.

## Wat werkte (prompts en sprite)
- Prompt: blokken WHAT IT IS / BODY (most important) / WYVERN PARTS / FACE / DO NOT; Charizard en starfield expliciet in DO NOT; noem geen andere fase in de prompt. Kleine wijzigingen: bijlage + "Keep everything exactly the same ... Change ONLY ...". Prompts: `fase3_zwart_gat/gemini/PROMPT_r*.md`.
- Sprite: Gemini-raster was 5,12 px (niet 10,24). Schrapreductie (r1) gaf hoekige vormen en een ring-spiraal; lijfzone opnieuw uit het model (r3, resample), spiraalopeningen via radiaal profiel (r4b). Jordi daarna: "De vormen in het model zijn leidend, dat het niet pixel voor pixel overgenomen kan worden is niet erg" → kop en scherven als schone pixelvormen naar de modelcontour (ek3: "dit is hem"). Doe dat bij fase 2 meteen, niet pas na vijf rondes.
