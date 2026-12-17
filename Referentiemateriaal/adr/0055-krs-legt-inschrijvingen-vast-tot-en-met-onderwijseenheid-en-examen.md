# De kernregistratie legt inschrijvingen vast tot en met het niveau van onderwijseenheid en examen

Datum: 2026-12-17

Status: actief

## Context

U3 noemt het studentinformatiesysteem als bezitter van alle verbintenissen, zonder grens in niveau ([U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)). Onder de onderwijseenheid ontstaan verbintenissen op leer-, les- en toetsgelegenheden, die met het rooster meebewegen. De kernregistratie (KRS) is een rol van het studentinformatiesysteem ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)).

## Overwogen opties

De bron legt geen alternatieven vast. Ter vergelijking de stand in U3: een bezitter voor alle verbintenissen, op elk niveau.

## Besluit

De KRS legt de inschrijvingen vast op opleiding, opleidingsprogramma, onderwijseenheid, keuzedeel, minor en examengelegenheid. Verbintenissen op leer-, les- en toetsgelegenheden legt de KRS niet vast.

## Impact

- Open: de bezitter van `Leergelegenheid verbintenis`, `Lesgelegenheid verbintenis` en `Toetsgelegenheid verbintenis`.
- U3 gaat mee in een volgende wijziging.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de zes verbintenissen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere bezitter heeft dan KRS, of wanneer de KRS een verbintenis op een leer-, les- of toetsgelegenheid bezit.
