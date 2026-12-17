# De curriculum-ontwerptool maakt en beheert de onderwijsspecificaties tot en met het leeronderdeel

Datum: 2026-12-17

Status: actief

## Context

U3 noemt de onderwijscatalogus als bron van de onderwijsspecificaties; de catalogus neemt ze aan van de curriculum-ontwerptool ([ADR 0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md)). De vraag komt uit afstemming met leveranciers, die hier anoniem blijft. De specificatie ontstaat in het curriculumontwerp, en de vraag is waar zij daarna wordt bijgehouden.

## Overwogen opties

- **De catalogus beheert de specificaties.** De stand in U3. Tegen: een wijziging in het ontwerp moet eerst de catalogus over, en de catalogus houdt iets bij wat zij niet maakt.
- **De curriculum-ontwerptool maakt en beheert de specificaties.** Voor: maker en beheerder vallen samen, en de lijn van ontwerp naar uitvoering begint bij de maker. Tegen: U3, de componentbeschrijvingen en de koppelvlakspecificaties moeten mee.

## Besluit

De curriculum-ontwerptool (CO) maakt en beheert de onderwijsspecificaties van opleiding tot en met leeronderdeel, met de specificaties van toets- en examenonderdelen: `Opleiding specificatie`, `Opleidingsprogramma specificatie`, `Onderwijseenheid specificatie`, `Keuzedeel specificatie`, `Minor specificatie`, `Leeronderdeel specificatie`, `Toetsonderdeel specificatie` en `Examenonderdeelspecificatie`. De lesspecificatie maakt en beheert het leermanagementsysteem ([ADR 0051](0051-leermanagementsysteem-maakt-en-beheert-de-lesspecificatie.md)).

## Impact

- U3, de beschrijving van de onderwijscatalogus en de koppelvlakspecificatie bijsturen noemen de catalogus als bron. Tot die tekst meegaat, spreken zij dit besluit tegen.
- De catalogus publiceert en verspreidt het ontwerp; een wijziging vraagt zij aan bij de CO ([ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md)).
- Open: de maker en beheerder van `Keuzedeelruimte`, `Minor ruimte`, `Nominale Leerroute` en `Student keuze regelset`.
- ArchiMate-model in de meta-repository: geen wijziging; het model legt geen maker of beheerder per objecttype vast.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de acht objecttypen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan CO, of niet in het informatiemodel staat.
