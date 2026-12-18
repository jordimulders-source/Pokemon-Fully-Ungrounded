> **Naam: Soulibri** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Kolibrie (Ghost/Flying, eindvorm): SPEC

**OPKNAPRONDE AF (19 nov): frame 1 én frame 2 via Gemini** (Jordi: "uitstekend, frame 1 en 2 zijn klaar"). `af/kolibrie.png` (frame 1, Gemini r4 met snavel +2), `af/kolibrie_frame2.png` (Gemini r3, ×0,76, vleugellijn van Jordi, variant a), `af/anim_front.png`, `af/normal.pal`, `af/soulibri_uit_de_bal.gif` (ANIM_V_SLIDE, frame 2 één keer lang). Oud: `af/oud_voor_gemini/`. Rondes en citaten: `gemini/PROMPT.md`, `sprite/OPDRACHT.md`.

**Bevroren (Jordi, 24 okt "ja prima"):** het silhouet `silhouet/silhouet_v6_1x.png` (script `silhouet/silhouet_v6.py`). De omtrek komt uit Jordi's foto van een drinkende kolibrie: kop links, snavel schuin omlaag, vleugels als V omhoog, staart naar rechts, 3/4. De sprite volgt dit silhouet; afwijkingen alleen ±1 px voor omlijning/anti-kartel, en altijd melden.

## Onderdelen
| onderdeel | bron / referentie | Jordi's woorden | status |
|---|---|---|---|
| pose, lijf, kop, vleugelaanzet | `silhouet_v6_1x.png`; `referenties/jordi_anatomie_mango.png`, `jordi_leidraad_kop_vleugels.webp`, `jordi_vleugelaanzet.png` | "kijk heel goed naar deze foto en de anatomie van een kolibrie en ga niet gokken"; "het hoofd moet minder rond (meer een bovenhoofd)", "geen gat tussen lichaam en vleugel, recht uiteinde", "dat lichaam mag ook iets gladder" | bevroren |
| vleugels: vorm | silhouet; `referenties/jordi_vleugel_closeup.png` | "kijk eens goed naar de vorm van de vleugels" | bevroren |
| vleugels: doorzichtig | **Venomoth** (`graphics/pokemon/venomoth`) | "venomoth doet het vleugel effect goed"; "vanaf het midden tot de buitenkant geleidelijk aan doorzichtiger" | open |
| staart | silhouet (franje + drie slierten met racketpunt); dynamiek **Articuno**; `referenties/jordi_langstaartsylfe.png` | "de staarten kunnen een articuno achtige dynamiek krijgen"; derde staart erbij | bevroren (vorm) |
| racketpunten | bleke zielvlammetjes (Ghost) | — | open (kleur) |
| kuif | jeguaka (Guaraní-verentooi), drie veren schuin omhoog naar achteren | "de jeguaka is goed"; "de kroon maken we nog wat langer" | bevroren (vorm) |
| kop | Ho-Oh/Fearow als kopstijl; klein oog | "het oog mag veel kleiner"; "het hoofd is het beste als bijv ho oh of fearow" | open (kleur/oog) |
| palet | `referenties` foto 5 (fluweelpaarse kroonkolibrie): fluweelzwarte kop, iriserend violet lijf met schubben, blauwgroene schouderglans; Ghost: bleek lavendel | "De velvet purple achtige mag als kleuren patroon"; "mystiek ... niet een enge ghost, maar een positieve link met de dood/afterlife" | open |

## Afgekeurd (niet herhalen)
- Vleugels als waaier van losse pennen; vleugels als blad dat in het midden het breedst is; vleugels die vóór de kop hangen (Talonflame-aanzet); gat tussen vleugel en lijf.
- Ronde kop; Talonflame-kop/kuif; groot oog.
- Kuifveertjes recht omhoog (lezen als oren).
- Getekende modeltekeningen uit cirkels/driehoeken ("Pokémon designen is geen cirkels en driehoeken werk").

## Stand (24 okt)
- Kleursprite ronde 4 + 1 px = `eind/kolibrie.png`: onafhankelijke keuring GOED (`ronde4/KEURING.md`). Staart = variant sleep (naar achteren), wijkt af van silhouet v6; de versie op het bevroren silhouet (`ronde3/kolibrie.png`) las als poten. Open voor Jordi: staart, kuif (één steel), formaat (dichtheid gelijk aan Crobat), staartlengte.
- **Jordi (eind, 24 okt):** "Middelste versie erg mooi. Alleen het is nog net iets te 2d qua shading. Plus het oog is nog niet helemaal pokemon. Vergelijken met wat andere Sprites? Oog moet wel klein blijven". De middelste versie = `eind/kolibrie.png` (variant sleep) op donker; staart sleept naar achteren is daarmee goedgekeurd. Silhouet/omtrek van `eind/kolibrie.png` bevroren; open: shading (volume) en oog.
- Ronde 5 (volume + minimaal oog) keuring GOED (`ronde5/KEURING.md`); wacht op Jordi. Open keuzes: oogkleur (blauwgroen geadviseerd), kop 1 px boller.
- **Eindkeuring (25 okt):** alles PASS na 4 px aan de kuiftoppen → `af/kolibrie.png`. Open voor Jordi: formaat (1000 px, Crobat-niveau; advies zo laten), lichte rand om de kop, middelste vlammetje leest als sterretje, oogkleur.
- **Officieel goedgekeurd (Jordi, 25 okt):** "ik vind het hele design goed"; zijaanzicht akkoord nadat er genoeg Pokémon met een zijaanzicht bleken te zijn (`af/zijaanzicht_vergelijking.png`: Yanma, Ninjask, Swellow, Taillow, Wingull, Skarmory, Farfetch'd, Latias, Magikarp, Goldeen, Wailord, Relicanth, Horsea, Kingdra, Dunsparce, Seviper, Gorebyss). Volgende: frame 2, rug, icoon, shiny.
