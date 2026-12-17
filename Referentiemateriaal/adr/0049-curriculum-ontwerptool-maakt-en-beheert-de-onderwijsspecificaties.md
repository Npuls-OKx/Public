# De curriculum-ontwerptool maakt en beheert de onderwijsspecificaties tot en met het leeronderdeel

Datum: 2026-12-17

Status: actief

## Context

[U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) noemt de onderwijscatalogus (OC) als bron van de onderwijsspecificaties. [ADR 0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md) maakt de OC eigenaar van uitwerking en publicatie: de curriculum-ontwerptool (CO) dient een verzoek in bij de OC, en de OC werkt de specificatie uit. [ADR 0040](0040-wijzigingen-specificaties-via-publish-subscribe.md) laat de OC wijzigingen in specificaties publiceren, met de CO als abonnee. De specificatie ontstaat in het curriculumontwerp, en de vraag is waar zij daarna wordt bijgehouden. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De OC beheert de specificaties.** De stand in U3 en ADR 0020. Tegen: een wijziging in het ontwerp moet eerst de OC over, en de OC houdt bij wat in het curriculumontwerp ontstaat.
- **De CO maakt en beheert de specificaties.** Voor: maker en beheerder vallen samen, en de lijn van ontwerp naar uitvoering begint bij de maker. Tegen: U3, ADR 0020, ADR 0040, de componentbeschrijvingen en de koppelvlakspecificaties moeten mee.

## Besluit

De CO maakt en beheert de onderwijsspecificaties van opleiding tot en met leeronderdeel, met de specificaties van toets- en examenonderdelen: `Opleiding specificatie`, `Opleidingsprogramma specificatie`, `Onderwijseenheid specificatie`, `Keuzedeel specificatie`, `Minor specificatie`, `Leeronderdeel specificatie`, `Toetsonderdeel specificatie` en `Examenonderdeelspecificatie`. De lesspecificatie maakt en beheert het leermanagementsysteem ([ADR 0051](0051-leermanagementsysteem-maakt-en-beheert-de-lesspecificatie.md)).

## Impact

- Dit besluit en [ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md) vervangen ADR 0020; dat besluit is vervallen. ADR 0040 blijft gelden met de CO als publicerende partij en de OC als abonnee die het ontwerp verspreidt.
- U3, de beschrijving van de onderwijscatalogus en de koppelvlakspecificatie voor bijsturen noemen de OC als bron. De beschrijving van de curriculum-ontwerptool en de koppelvlakspecificatie onderwijsaanbod noemen het vervallen ADR 0020 als grond. Tot die teksten meegaan, spreken zij dit besluit tegen.
- De OC verspreidt het ontwerp; een wijziging vraagt zij aan bij de CO ([ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md)).
- Open: de maker en beheerder van `Keuzedeelruimte`, `Minor ruimte`, `Nominale Leerroute`, `Student keuze regelset`, `Onderwijsvorm` en `Onderwijslocatie type`.
- ArchiMate-model in de meta-repository: geen wijziging; maker en beheerder staan in `Informatie-en-gegevensmodellen/eigenaarschap.json`.

### Toetsing

`scripts/check-adr.py` faalt wanneer een objecttype uit het besluit in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan CO, of niet in het informatiemodel staat.
