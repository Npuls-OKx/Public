# Planning en rooster beheren de verbintenissen onder de onderwijseenheid

Datum: 2026-12-17

Status: actief

## Context

[ADR 0056](0056-krs-beheert-inschrijvingen-tot-en-met-onderwijseenheid-en-examen.md) laat de kernregistratie ophouden bij onderwijseenheid en examen. Daaronder plaatst planning de student op leergelegenheden, en het rooster op les- en toetsgelegenheden. Toetsen vinden vaak plaats in een les. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

De bron legt geen alternatieven vast.

## Besluit

| Verbintenis | Maker en beheerder |
|---|---|
| `Leergelegenheid verbintenis` | planningssysteem |
| `Lesgelegenheid verbintenis` | roostersysteem |
| `Toetsgelegenheid verbintenis` | roostersysteem |

## Impact

- Wijzigt de praktijk, bijvoorbeeld een toets buiten de les, dan volgt een nieuw besluit.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een van de drie verbintenissen in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan in de tabel hierboven.
