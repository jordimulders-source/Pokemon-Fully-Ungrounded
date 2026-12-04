# Langpootmug: frontsprite r4 (maker, 29 nov): alle punten uit `../keuring_r3/KEURING.md`

Start: `../r3/langpootmug.png`. Model als maat zoals de keurder het deed: `model/model.png` uniform verkleind naar de spritebox x10–53, y7–54 (`model1x.py` → `m_cov/m_lum/m_rgb/m_dark.npy`; figuur = dekking ≥ 0,3).
Volgorde: `onder.py` → `handjes.py` → `kop4.py` → `aders.py` → `spriet.py` → `ontkorrel4.py stapE stapF` → `poten.py` → `ontkorrel4.py stapF stapG` → `schrijf.py` → `vel.py`. Alleen `stapH.npy` (de eindstap) is bewaard.

## Bewijs (`schrijf.py`)
- **Buiten de zones gewijzigd: 0 px.** Per zone: onder de kop (y ≥ 29 en rij 28 x ≤ 15) 500 px, kop en nabij oog 54 px, verre oog 2 px, linker voelspriet 74 px, aders van de nabije vleugel 57 px.
- **Silhouet:** 270 px anders dan r3, allemaal in de zone onder de kop. Tegen het model: r3 had 172 px die alleen in de sprite zitten en 152 die alleen in het model zitten (onder rij 36: 140/77). r4 heeft 21/41, en onder rij 36 0/0. Wat overblijft zit in de randen bovenin, die bevroren zijn.
- 16 kleuren incl. transparant; tintvlakjes < 3 px (8-buren): 1 over (aderpixel 13,46, bevroren r3-rand).
- **Paletwijziging:** alleen index 2 (iris/W3) van 116,104,104 naar 84,76,82 (lum 108 → 78). Daardoor zijn de oude W3-lijnen in de vleugel ook donkerder geworden; het pixelpatroon is daar niet veranderd.

## Per punt
- **A. Wit gat (25,34–35):** is nu verre poot (zwart/B4), uit de modelreductie. Het echte gat tussen de poten bij (38,36) is gebleven.
- **B. Linker voelspriet:** de vorm blijft. W2 wordt H1, W1 wordt H0 en W3 wordt H3. Naast de zwarte schaduwrand rechts komt H2 als sikkel, zoals bij de rechter spriet en de kop.
- **1. Poten:** de vorm is overgenomen uit de modelreductie, met lucht ertussen zoals in het model. Een loop is een horizontale reeks gevulde pixels in één rij; lopen van 1–3 px kleuren als een Gen 3-pootje: B1 links, B2 midden, B3 rechts, of B2 als de loop 1 px is. Verre poten (modellum < 70) zijn B4 met zwart aan de schaduwkant. Knieknobbels B1/B2 staan op (17,40) en (21,41); de knie op (35,44) valt naast de poot (daar is model-leeg) en is niet gezet.
- **2. Achterlijf:** de onderrand komt terug uit het model. Waar het model ≥ 150 is wordt het H1, ≥ 128 H2, anders H3. Het loopt nu schuin door tot (44,37), met een donkere onderrand.
- **3. Handjes:** per spritecel overgenomen uit het model (model op 48× met spriteraster):
  - linker haak x13–15: licht B1 links, B2 rechts, selout B3;
  - gat x16–17, y30–31;
  - de haakbodem y32–34 sluit de lus;
  - tweede hand x18 (B1) met schaduwkant x19 (B3/B4);
  - tweede gat (18,33)–(17–18,34).
- **4. Ogen:**
  - **Nabij oog:** nu 4×5 op de modelplek x19–22, y22–26, met een zwarte ring. De iris (rij 23) is de nieuwe donkere grijstint 84,76,82. De pupil is zwart, met een witte pixel in de onderhoek van de pupil (25,21), waar ook de modelglans onderaan zit.
  - **Kop rond het oog:** de vrijgekomen pixels zijn kop-tinten. Rechts van het oog H2, omdat het model daar 111–146 is; onder het oog H2 en een H3-rand.
  - **Verre oog:** behoudt de r2-vorm (iris, pupil, witte pixel onderaan) in de nieuwe iristint.
- **5. Vleugeladers:** de oude korte streepjes binnenin zijn weg en hebben de buurtint gekregen. Er zijn drie lange aders getrokken vanaf de vleugelvoet, zoals in het model: (28,21)→(37,13) evenwijdig aan de voorrand, (28,23)→(44,22) en (29,26)→(41,25). De rand-selout is gebleven.
- **6. Hooglicht kop:** H0 is nu een bolling van 9 px linksboven, op de lichtste modelplek (160–184): rij 20 x18–19, rij 21 x17–20, rij 22 x17–18, rij 23 x17. Er is geen 1-px streep meer tussen de ogen.

## Zelf gezien, nog zwak
1. De linker voelspriet is nu vrij egaal H1; het model heeft daar dunne aders, die in r3 als W3 nog lazen en nu alleen als H3-rand.
2. Handjes op 1×: haak en gat lezen, de tweede hand gaat deels op in de donkere borst.
3. De meest rechtse nabije poot (x40–48) is boven donker (B4), omdat de modelreductie daar donker is; onderaan is hij licht.
4. Door de donkerdere W3 is de voorrand van de nabije vleugel zwaarder dan in r3.
