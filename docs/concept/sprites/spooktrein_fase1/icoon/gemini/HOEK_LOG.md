# Hoeklog Scrapstack, voorwerpblok (gesprek 1, 4 dec)
- Prompt 1, poging a (`h_a.png`): **mislukt.** Hoek wel van boven, maar de schoorsteen ligt als een kanon naar de kijker en het wiel ligt plat bovenop: ontwerp herschikt. Jordi: "kloppen niet met het model".
- Prompt 2 (één wijziging: schoorsteen blijft rechtop linksvoor, wiel rechtop erachter): volgt.
- Prompt 2, poging a (`h_p2a.png`): zelfde spullen, schoorsteen ligt weer, niet van boven. **Hoek mislukt na prompt 2.** Jordi: "Bij Scrapstack zijn het dezelfde spullen, maar niet van bovenaf. Heel anders verdeeld. Ik vraag me af of Gemini dit snapt" → G+ (`icoon_pijplijn/prompt.py`, houding zelfde, zoals Hexpress).
- G+ (`r1.png`): rechtopstaande schoorsteen als kop, wiel ervoor; Jordi: "Scrapstack is een vooraanzicht". **Conclusie: kijkhoek voor een vormloze hoop spullen lukt niet; Gemini herschikt de onderdelen.**
- Jordi: "Scrapstack moet het wiel en de pijp overeind blijven staan, zodat je daar bovenop kijkt" → prompt 3 (schoorsteen en wiel rechtop, bovenrand zichtbaar).
- Prompt 3 (schoorsteen en wiel rechtop): a (`h_p3a.png`) schoorsteen + wiel rechtop, hoop compact, licht van boven; b (`h_p3b.png`) compacter, wiel groot achter de schoorsteen. Beide herkenbaar; hoek maar licht van boven. Jordi: "Ik loop vast met deze". Voorstel Claude: h_p3a als model, niet verder prompten.
- h_p3a was een voorstel van Claude, ten onrechte vastgelegd. Jordi: "Scrapstack is gewoon het vooraanzicht."
- 7 dec, Jordi over h_p3a: "maar p3a is toch gewoon precies het vooraanzicht, maar dan een paar spullen anders?" Claude eens: dan voegt p3a niets toe; voorstel model = de front zelf (zoals Baltoy, Sandygast, Palossand). Wacht op akkoord.
- Snelle test front als model (`icoon_pijplijn/analyse/test_front_als_model_scrapstack_baltoy.png`): Scrapstack wordt een bruine klont (ogen en wiel weg); Baltoy blijft herkenbaar.
