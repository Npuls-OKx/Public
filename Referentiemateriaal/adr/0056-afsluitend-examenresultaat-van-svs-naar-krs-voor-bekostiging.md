# Het studentvolgsysteem levert het afsluitend examenresultaat aan de kernregistratie voor de bekostiging

Datum: 2026-12-17

Status: actief

## Context

Een examenresultaat ontstaat op een verbintenis, binnen de resultaatstructuur uit het curriculumontwerp, en het studentvolgsysteem bezit het ([ADR 0052](0052-studentvolgsysteem-bezit-de-resultaten-en-volgt-de-structuren.md)). Voor de bekostiging heeft de kernregistratie (KRS) de uitkomst nodig: behaald of niet behaald.

## Overwogen opties

De bron legt geen alternatieven vast.

## Besluit

Het studentvolgsysteem levert het afsluitend resultaat van een examen, behaald of niet behaald, aan de KRS. De KRS legt het vast voor de bekostiging. Het studentvolgsysteem blijft de bron.

## Impact

- U3 laat referenties over de lijn gaan en geen kopie. De bekostiging vraagt de uitkomst zelf; die afwijking hoort in U3 te staan.
- ArchiMate-model in de meta-repository: de stroom van het studentvolgsysteem naar de KRS is een voorstel voor de hoofdplaat.
- Open: of ook het resultaat op opleidingsniveau, zoals het diploma, deze route volgt.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` geen stroom van SVS naar KRS noemt voor `Examengelegenheid resultaat` met het doel bekostiging, of wanneer dat objecttype een andere bezitter heeft dan SVS.
