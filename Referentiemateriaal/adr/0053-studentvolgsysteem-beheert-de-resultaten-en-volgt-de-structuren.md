# Het studentvolgsysteem beheert de resultaten en volgt de structuren

Datum: 2026-12-17

Status: actief

## Context

[ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) geeft het studentvolgsysteem (SVS) de resultaatstructuren en de voortgang. Na [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md) en [ADR 0052](0052-leermanagementsysteem-maakt-de-formatieve-resultaatstructuur.md) ontstaan de structuren in de curriculum-ontwerptool en het LMS. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft. Het SVS is een rol van het studentinformatiesysteem ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)).

## Overwogen opties

- **Het SVS maakt en beheert resultaten en structuren.** Een lezing van ADR 0009. Tegen: dan ontwerpt het SVS mee aan iets wat elders ontstaat, met twee beheerders voor dezelfde structuur.
- **Het SVS beheert de resultaten en volgt de structuren.** Voor: een beheerder per structuur, en het SVS is de enige plek waar een resultaat van de student wordt bijgehouden.

## Besluit

Het studentvolgsysteem beheert alle vastgestelde onderwijsresultaten die in de summatieve en de formatieve resultaatstructuur thuishoren. De beoordeling ervoor valt onder [ADR 0061](0061-resultaat-rijpt-van-beoordeling-naar-vastgesteld-resultaat.md). Het volgt die structuren en maakt er geen.

## Impact

- ADR 0009 blijft gelden voor de rolverdeling tussen SKS en SVS; dit besluit verfijnt wat "resultaatstructuren" daar betekent.
- `Aanwezigheid` valt buiten de scope van dit besluit.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een objecttype uit de familie onderwijsresultaat, behalve `Aanwezigheid` en de twee beoordelingen, in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere beheerder heeft dan SVS, of wanneer het SVS maker of beheerder is van een objecttype uit de familie resultaatstructuur.
