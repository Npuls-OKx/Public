# Het leermanagementsysteem bezit de lesspecificatie

Datum: 2026-12-17

Status: actief

## Context

Onder het leeronderdeel werkt een onderwijsontwikkelaar het onderwijs fijnmazig uit: lessen, opdrachten en toetsen. In de praktijk gebeurt dat in het leermanagementsysteem (LMS), op basis van de specificatiestructuur die het LMS ontvangt. [ADR 0048](0048-curriculum-ontwerptool-bezit-de-onderwijsspecificaties.md) laat het eigenaarschap van de curriculum-ontwerptool bij het leeronderdeel ophouden.

## Overwogen opties

- **De curriculum-ontwerptool bezit ook de lesspecificatie.** Voor: een bron voor de hele specificatieboom. Tegen: de ontwikkelaar werkt in het LMS, en de curriculum-ontwerptool wordt zo een werkomgeving die de praktijk niet volgt.
- **Het LMS bezit de lesspecificatie.** Voor: de lesspecificatie ontstaat en wijzigt waar de ontwikkelaar werkt. Tegen: de rest van de keten kent de les alleen via het LMS.

## Besluit

Het leermanagementsysteem bezit de `Les specificatie`: zij ontstaat en wordt beheerd in het LMS, en hangt aan een `Leeronderdeel specificatie` van de curriculum-ontwerptool.

## Impact

- Het LMS meldt aan de keten waar de uitwerking staat; wat het meldt, volgt in de koppeling tussen catalogus en LMS.
- ArchiMate-model in de meta-repository: geen wijziging; de relatie van leeronderdeel naar les staat er al.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Les specificatie` in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere bezitter heeft dan LMS, of wanneer het informatiemodel geen relatie tussen `Leeronderdeel specificatie` en `Les specificatie` kent.
