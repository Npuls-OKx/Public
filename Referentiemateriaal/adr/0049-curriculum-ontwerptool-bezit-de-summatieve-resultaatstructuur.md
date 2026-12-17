# De curriculum-ontwerptool bezit de summatieve resultaatstructuur

Datum: 2026-12-17

Status: actief

## Context

De summatieve resultaatstructuur legt vast welke resultaten samen een leeruitkomst afdekken, gewogen volgens het examenplan ([ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md)). [ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) laat het studentvolgsysteem de resultaatstructuren volgen "uit de koppeling met de catalogus"; de koppelvlakspecificatie bijsturen laat het studentinformatiesysteem de structuur uit de catalogus ophalen. Wie de structuur maakt en bezit, ligt nergens vast.

## Overwogen opties

- **De onderwijscatalogus bezit de structuur.** Volgt de huidige tekst van de keten bijsturen. Tegen: de structuur ontstaat in het curriculumontwerp, samen met de specificaties die zij afdekt.
- **Het studentvolgsysteem bezit de structuur.** Tegen: het studentvolgsysteem vult de structuur met resultaten en ontwerpt haar niet ([ADR 0052](0052-studentvolgsysteem-bezit-de-resultaten-en-volgt-de-structuren.md)).
- **De curriculum-ontwerptool bezit de structuur.** Voor: specificatie en summatieve structuur ontstaan in hetzelfde ontwerp en houden dezelfde bron ([ADR 0048](0048-curriculum-ontwerptool-bezit-de-onderwijsspecificaties.md)).

## Besluit

De curriculum-ontwerptool (CO) bezit de summatieve resultaatstructuur: `Summatieve resultaat structuur`, `Examenonderdeel weging` en `Summatief Afrondingscriterium`.

## Impact

- Het studentvolgsysteem en het leermanagementsysteem halen de summatieve structuur bij de CO of via de catalogus; die route volgt uit de open rol van de catalogus in ADR 0048.
- Open: de bezitter van `Examenplan` en van `Toetsonderdeel weging`. Die laatste hangt in het model onder zowel de summatieve als de formatieve structuur.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de drie objecttypen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere bezitter heeft dan CO.
