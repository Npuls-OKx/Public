# Het studentvolgsysteem beheert de resultaten en volgt de structuren

Datum: 2026-12-17

Status: actief

## Context

[ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) geeft het studentvolgsysteem (SVS) de resultaatstructuren en de voortgang. Na [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md) en [ADR 0052](0052-leermanagementsysteem-maakt-de-formatieve-resultaatstructuur.md) ontstaan de structuren in de curriculum-ontwerptool (CO) en het leermanagementsysteem (LMS). Het SVS is een rol van het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Het SVS maakt en beheert resultaten en structuren.** Een lezing van ADR 0009. Tegen: dan ontwerpt het SVS mee aan wat elders ontstaat, met twee beheerders voor dezelfde structuur.
- **Het SVS beheert de resultaten en volgt de structuren.** Voor: een beheerder per structuur, en het SVS is de enige plek waar een vastgesteld resultaat van de student wordt bijgehouden.

## Besluit

Het SVS beheert alle vastgestelde onderwijsresultaten die in de summatieve en de formatieve resultaatstructuur thuishoren. De structuren volgt het SVS van de CO en het LMS. De beoordeling voor de vaststelling valt onder [ADR 0061](0061-resultaat-rijpt-van-beoordeling-naar-vastgesteld-resultaat.md).

## Impact

- ADR 0009 blijft gelden voor de rolverdeling tussen het studentkeuzesysteem (SKS) en het SVS; dit besluit verfijnt wat "resultaatstructuren" daar betekent.
- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) en de beschrijving van het studentinformatiesysteem noemen dat systeem bezitter van de resultaten en de individuele structuren. De individuele structuur van een student is het nominale template plus de gekozen keuzedelen ([ADR 0044](0044-nominaal-template-en-individuele-structuur.md)); zij blijft bij het SVS. U3 gaat mee in een volgende wijziging.
- `Aanwezigheid` valt buiten dit besluit.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een objecttype uit de familie onderwijsresultaat, behalve `Aanwezigheid`, `Formatieve beoordeling` en `Summatieve beoordeling`, in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere beheerder heeft dan SVS, of wanneer het SVS maker of beheerder is van een objecttype uit de familie resultaatstructuur.
