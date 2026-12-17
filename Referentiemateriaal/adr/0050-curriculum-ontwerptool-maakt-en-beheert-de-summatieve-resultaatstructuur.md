# De curriculum-ontwerptool maakt en beheert de summatieve resultaatstructuur

Datum: 2026-12-17

Status: actief

## Context

De summatieve resultaatstructuur legt vast welke resultaten samen een leeruitkomst afdekken, gewogen volgens het examenplan ([ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md)). [ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) laat het studentvolgsysteem de structuren volgen "uit de koppeling met de catalogus". De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

- **De catalogus beheert de structuur.** Volgt de huidige tekst van de keten bijsturen. Tegen: de structuur ontstaat in het curriculumontwerp, samen met de specificaties die zij afdekt.
- **Het studentvolgsysteem maakt de structuur.** Tegen: het studentvolgsysteem vult de structuur met resultaten en ontwerpt haar niet ([ADR 0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md)).
- **De curriculum-ontwerptool maakt en beheert de structuur.** Voor: specificatie en summatieve structuur ontstaan in hetzelfde ontwerp en houden dezelfde beheerder ([ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md)).

## Besluit

De curriculum-ontwerptool (CO) maakt en beheert de summatieve resultaatstructuur, het examenplan en de wegingen: `Summatieve resultaat structuur`, `Examenplan`, `Examenonderdeel weging`, `Toetsonderdeel weging` en `Summatief Afrondingscriterium`.

## Impact

- Het studentvolgsysteem en het leermanagementsysteem halen de summatieve structuur op bij de catalogus, die het ontwerp van de CO verspreidt.
- `Toetsonderdeel weging` hangt in het model ook onder de formatieve structuur. Een weging in een formatieve structuur maakt het LMS ([ADR 0052](0052-leermanagementsysteem-maakt-de-formatieve-resultaatstructuur.md)); of dat een eigen objecttype vraagt, is een vraag voor de modelleur.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de vijf objecttypen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan CO.
