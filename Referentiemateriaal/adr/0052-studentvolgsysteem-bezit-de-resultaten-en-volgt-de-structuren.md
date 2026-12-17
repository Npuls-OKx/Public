# Het studentvolgsysteem bezit de resultaten en volgt de structuren

Datum: 2026-12-17

Status: actief

## Context

[ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) geeft het studentvolgsysteem (SVS) de resultaatstructuren en de voortgang. Na [ADR 0049](0049-curriculum-ontwerptool-bezit-de-summatieve-resultaatstructuur.md) en [ADR 0051](0051-leermanagementsysteem-bezit-de-formatieve-resultaatstructuur.md) ontstaan de structuren in de curriculum-ontwerptool en het LMS. Dit besluit legt vast wat dan bij het SVS blijft. Het SVS is een rol van het studentinformatiesysteem ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)).

## Overwogen opties

- **Het SVS bezit resultaten en structuren.** Een lezing van ADR 0009. Tegen: dan ontwerpt het SVS mee aan iets wat elders ontstaat, met twee bronnen voor dezelfde structuur.
- **Het SVS bezit de resultaten en volgt de structuren.** Voor: een bron per structuur, en het SVS is de enige plek waar een resultaat van de student staat.

## Besluit

Het studentvolgsysteem bezit alle onderwijsresultaten die in de summatieve en de formatieve resultaatstructuur thuishoren. Het volgt die structuren en bezit er geen.

## Impact

- ADR 0009 blijft gelden voor de rolverdeling tussen SKS en SVS; dit besluit verfijnt wat "resultaatstructuren" daar betekent.
- Open: de bezitter van `Aanwezigheid`, dat in de familie onderwijsresultaat staat en in geen resultaatstructuur.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een objecttype uit de familie onderwijsresultaat, behalve `Aanwezigheid`, in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere bezitter heeft dan SVS, of wanneer het SVS een objecttype uit de familie resultaatstructuur bezit.
