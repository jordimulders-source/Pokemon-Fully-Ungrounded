# Langpootmug (fase 1 van langpootmug → hooiwagen)

Besluiten en citaten: `docs/concept/IDEEEN.md` → "Early route bug + tweede Dragon-lijn" (29 nov).

- **Type:** puur Bug. Redelijk early route; evolueert tussen lv 20 en 30 in de hooiwagen (Bug/Ground, vreedzame boer die ploegt met zijn eigen poten).
- **Concept (Jordi):** misbegrepen, "beetje absol achtig": men heeft een slecht gevoel bij deze dieren, maar het zijn vreedzame Pokémon. De langpootmug is nog geen boer.
- **Design:** L1 + L2 (Jordi: "L1 en L2 zijn leuk"): slungel die nog niet in zijn lijf past (groot rond hoofd met grote ogen, knokige knieën, poten die alle kanten op bungelen) en de bange (hij is zelf het bangst, grote schuwe ogen; laat poten achter als hij schrikt = Pokédex-tekst, niet in de sprite).
- **Eisen (Jordi):** lijf groot genoeg en ogen leesbaar, "want het is een pokemon".
- **Sprite-aanpak poten:** ≥ 2 px, knieknobbels, verre poten hoger en in schaduwtint, schone diagonalen, niet vóór een donker vlak.
- **Overzichtsvel (Jordi):** "Als we klaar zijn met deze designs mogen ze op het spritevel na Cuychu komen" (langpootmug en hooiwagen).
- **Niet besloten (Claude-voorstellen, niet in de prompt):** halters als detail, aardetinten van de emelt, kleuren.
- **Rondes (29 nov):** r1 (v1) "nog net teveel dier en te weinig pokemon"; r2 (v2) Pokémon-hoofd goed, maar bij/vlieg i.p.v. langpootmug ("is het nog wel voldoende een langpootmug?"); r2b poten "beetje te random"; r3 (v3) echte langpootmug met emoji-gezicht, Jordi: "dit is geen pokemon. We moeten echt even gaan bepalen wat dit design uniek gaat maken". Volgende stap: eerst een design-hook kiezen, dan pas een prompt.
- **Design-hook (Jordi, 29 nov): "ja doe 2 met het patroon van 1"** = verstopt onder zijn vleugels (vleugels als deken om zich heen, alleen de bange ogen gluren eruit, lange poten steken eronder uit) + eng patroon (valse ogen/dreigend gezicht) op de buitenkant van de vleugels. Prompt: `gemini/PROMPT_v4.md`.
- **r4 (v4, 29 nov):** ei/cocon met valse ogen en twijgpoten; Jordi: "dit is geen langpootmug meer". Oorzaak (Claude): helemaal ingepakt verdwijnen alle langpootmug-kenmerken (lange smalle vleugels, slank lang achterlijf, poten veel langer dan het lijf). Voorstel v5: vleugels alleen vóór het gezicht gehouden (verstoppen achter de vleugels), achterlijf en lange poten blijven zichtbaar; patroon op de buitenkant van de vleugels. `gemini/PROMPT_v5.md`.
- **r5 (v5, 29 nov), Jordi: "deze vind ik erg leuk"** (`gemini/r5.png`; 1408×768, figuur ±580×630, natieve pixel ±5,5 → verkleinen ±0,58 naar 64). Claude: werkt als sprite (vals oog leest uitstekend, poten 1–2 px leesbaar); aandachtspunten: echte ogen klein (2–3 px), rommelig gebied bij het gezicht, 7 pootuiteinden zichtbaar, bolletjes aan de voeten, brede mottenvleugel. Nog niet bevroren: wacht op Jordi.
