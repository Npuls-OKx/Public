# De kernregistratie beheert inschrijvingen tot en met het niveau van onderwijseenheid en examen

Datum: 2026-12-17

Status: actief

## Context

U3 noemt het studentinformatiesysteem als bron van alle verbintenissen, zonder grens in niveau ([U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)). Onder de onderwijseenheid ontstaan verbintenissen op leer-, les- en toetsgelegenheden, die met planning en rooster meebewegen. De kernregistratie (KRS) is een rol van het studentinformatiesysteem ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)). De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

De bron legt geen alternatieven vast. Ter vergelijking de stand in U3: een bron voor alle verbintenissen, op elk niveau.

## Besluit

De KRS maakt uit een aanmelding de inschrijving, en beheert de verbintenissen op opleiding, opleidingsprogramma, onderwijseenheid, keuzedeel, minor en examengelegenheid. De verbintenissen daaronder beheren planning en rooster ([ADR 0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md)).

## Impact

- U3 gaat mee in een volgende wijziging.
- De inschrijving is de grond voor de bekostiging; de afronding komt uit het studentvolgsysteem ([ADR 0058](0058-studentvolgsysteem-meldt-de-afronding-aan-de-krs.md)).
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de zes verbintenissen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere beheerder heeft dan KRS, of wanneer de KRS een verbintenis op een leer-, les- of toetsgelegenheid beheert.
