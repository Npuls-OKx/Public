# Het leermanagementsysteem maakt en beheert de formatieve resultaatstructuur, afgeleid van de summatieve

Datum: 2026-12-17

Status: actief

## Context

Naast de summatieve resultaatstructuur ([ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md)) kent het informatiemodel een formatieve resultaatstructuur: de oefen- en tussenmomenten waarmee een student naar de summatieve toetsing toewerkt. Formatief toetsen volgt het beleid van de instelling en wordt uitgewerkt waar de les ontstaat, in het leermanagementsysteem (LMS) ([ADR 0051](0051-leermanagementsysteem-maakt-en-beheert-de-lesspecificatie.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De curriculum-ontwerptool maakt beide structuren.** Voor: een beheerder voor alle resultaatstructuren. Tegen: de formatieve structuur hoort bij de lesuitwerking, die in het LMS gebeurt.
- **Het LMS maakt de formatieve structuur, afgeleid van de summatieve.** Voor: de structuur ontstaat bij de les, en blijft door de afleiding verbonden met wat summatief getoetst wordt.

## Besluit

Het LMS maakt en beheert de `Formatieve resultaat structuur`. Het LMS stelt haar op op basis van de summatieve resultaatstructuur van de curriculum-ontwerptool.

## Impact

- ArchiMate-model in de meta-repository: het model kent geen relatie van de formatieve naar de summatieve structuur. Die relatie is een voorstel voor de modelleur.
- Open: hoe de afleiding in een koppeling zichtbaar wordt, bijvoorbeeld een verwijzing van de formatieve naar de summatieve structuur.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Formatieve resultaat structuur` in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan LMS. De relatie naar de summatieve structuur wordt een regel zodra het model haar draagt.
