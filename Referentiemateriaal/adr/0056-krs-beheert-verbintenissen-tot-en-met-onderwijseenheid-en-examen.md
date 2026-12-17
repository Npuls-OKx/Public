# De kernregistratie beheert de verbintenissen tot en met onderwijseenheid en examen

Datum: 2026-12-17

Status: actief

## Context

[U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) noemt het studentinformatiesysteem als bron van alle verbintenissen, zonder grens in niveau. Onder de onderwijseenheid ontstaan verbintenissen op leer-, les- en toetsgelegenheden, die met planning en rooster meebewegen. De kernregistratie (KRS) is een rol van het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) ([ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De KRS beheert de verbintenissen op elk niveau.** De stand in U3. Tegen: verbintenissen op les- en toetsgelegenheden wijzigen met elke roosterwijziging, en ontstaan in het planningssysteem en het roostersysteem.
- **De KRS beheert de verbintenissen tot en met onderwijseenheid en examen.** Voor: de KRS houdt bij wat voor diplomering en bekostiging telt.

## Besluit

De KRS maakt uit een aanmelding de inschrijving, en beheert de verbintenissen `Opleiding aanbod verbintenis`, `Opleidingsprogramma aanbod verbintenis`, `Onderwijseenheid aanbod verbintenis`, `Keuzedeel aanbod verbintenis`, `Minor aanbod verbintenis` en `Examengelegenheid verbintenis`. De verbintenissen daaronder beheren het planningssysteem en het roostersysteem ([ADR 0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md)).

## Impact

- `Examengelegenheid verbintenis` is in het model een specialisatie van `Toetsgelegenheid verbintenis`. Het subtype beheert de KRS, het supertype het roostersysteem ([ADR 0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md)).
- U3 gaat mee in een volgende wijziging.
- Open: de hoofdplaat kent een `Toets- en examenplanning- en inschrijfsysteem`, met de dienst toets- of examenplanning en inschrijving. Of die component de verbintenissen op toets- en examengelegenheden beheert, is een vraag aan de opdrachtgever.
- De inschrijving is de grond voor de bekostiging; de afronding komt uit het studentvolgsysteem ([ADR 0058](0058-studentvolgsysteem-meldt-de-afronding-aan-de-krs.md)).
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een verbintenis uit het besluit in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere beheerder heeft dan KRS, of wanneer de KRS een verbintenis op een leer-, les- of toetsgelegenheid beheert.
