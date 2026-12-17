# De curriculum-ontwerptool bezit de onderwijsspecificaties tot en met het leeronderdeel

Datum: 2026-12-17

Status: actief

## Context

De bezitter van een resource is er de enige bron van, meldt een wijziging en levert de resource ([U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)). U3 noemt vandaag de onderwijscatalogus als bezitter van de onderwijsspecificaties; de catalogus neemt ze aan van de curriculum-ontwerptool ([ADR 0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md)). In de sparronde over herleidbaarheid van 17 december 2026 legde de opdrachtgever het eigenaarschap per begrippenfamilie vast. De besluiten 0048 tot en met 0056 leggen dat elk afzonderlijk vast.

## Overwogen opties

- **De onderwijscatalogus bezit de specificaties.** De stand in U3. Voor: de catalogus is het aanspreekpunt van alle afnemers. Tegen: de specificatie ontstaat in het curriculumontwerp, en elke wijziging moet eerst de catalogus over voordat haar bron haar kent.
- **De curriculum-ontwerptool bezit de specificaties.** Voor: maker en bron vallen samen, en de lijn van ontwerp naar uitvoering begint bij de maker. Tegen: U3, de componentbeschrijvingen en de koppelvlakspecificaties moeten mee.

## Besluit

De curriculum-ontwerptool (CO) bezit de onderwijsspecificaties van opleiding tot en met leeronderdeel: `Opleiding specificatie`, `Opleidingsprogramma specificatie`, `Onderwijseenheid specificatie`, `Keuzedeel specificatie`, `Minor specificatie` en `Leeronderdeel specificatie`. De lesspecificatie daaronder bezit het leermanagementsysteem ([ADR 0050](0050-leermanagementsysteem-bezit-de-lesspecificatie.md)).

## Impact

- U3, de beschrijving van de onderwijscatalogus en de koppelvlakspecificatie bijsturen noemen de catalogus als bezitter. Tot die tekst meegaat, spreken zij dit besluit tegen.
- Open: de rol van de catalogus. ADR 0020 laat de publicatie bij de catalogus; of zij publiceert en verspreidt zonder te bezitten, is nog niet besloten.
- Open: de bezitter van `Toetsonderdeel specificatie`, `Examenonderdeelspecificatie`, `Keuzedeelruimte`, `Minor ruimte`, `Nominale Leerroute` en `Student keuze regelset`.
- ArchiMate-model in de meta-repository: geen wijziging; het model legt geen bezitter per objecttype vast.

### Toetsing

`Informatie-en-gegevensmodellen/eigenaarschap.json` noemt per objecttype de bezitter. `scripts/check-adr.py` faalt wanneer een van de zes objecttypen een andere bezitter heeft dan CO, of niet in het informatiemodel staat.
