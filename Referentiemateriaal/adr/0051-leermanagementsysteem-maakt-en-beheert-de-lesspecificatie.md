# Het leermanagementsysteem maakt en beheert de lesspecificatie

Datum: 2026-12-17

Status: actief

## Context

Onder het leeronderdeel werkt een onderwijsontwikkelaar het onderwijs fijnmazig uit: lessen, opdrachten en toetsen. In de praktijk gebeurt dat in het leermanagementsysteem (LMS), op basis van de specificatiestructuur die het LMS ontvangt. [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) laat de curriculum-ontwerptool bij het leeronderdeel ophouden. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De curriculum-ontwerptool maakt ook de lesspecificatie.** Voor: een beheerder voor de hele specificatieboom. Tegen: de ontwikkelaar werkt in het LMS, en de curriculum-ontwerptool wordt zo een werkomgeving die de praktijk niet volgt.
- **Het LMS maakt en beheert de lesspecificatie.** Voor: de lesspecificatie ontstaat en wijzigt waar de ontwikkelaar werkt. Tegen: de rest van de keten kent de les alleen via het LMS.

## Besluit

Het LMS maakt en beheert de `Les specificatie`. Zij hangt aan een `Leeronderdeel specificatie` van de curriculum-ontwerptool.

## Impact

- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) noemt de onderwijscatalogus als bron van alle onderwijsspecificaties. Tot U3 meegaat, spreekt het dit besluit tegen.
- `Les specificatie` valt in het model buiten de uitwisseling. Het LMS meldt aan de keten waar de uitwerking staat; wat het meldt, volgt in de koppeling tussen de onderwijscatalogus en het LMS.
- ArchiMate-model in de meta-repository: geen wijziging; de relatie van leeronderdeel naar les staat er al.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Les specificatie` in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan LMS, of wanneer het informatiemodel geen relatie tussen `Leeronderdeel specificatie` en `Les specificatie` kent.
