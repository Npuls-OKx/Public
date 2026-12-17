# Het planningssysteem en het roostersysteem beheren de verbintenissen onder de onderwijseenheid

Datum: 2026-12-17

Status: actief

## Context

[ADR 0056](0056-krs-beheert-verbintenissen-tot-en-met-onderwijseenheid-en-examen.md) laat de kernregistratie (KRS) ophouden bij onderwijseenheid en examen. Daaronder plaatst het planningssysteem de student op leergelegenheden, en het roostersysteem op les- en toetsgelegenheden. Toetsen vinden vaak plaats in een les. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Het studentinformatiesysteem beheert ook deze verbintenissen.** De stand in [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap). Tegen: deze verbintenissen ontstaan bij het plannen en roosteren, en wijzigen met het rooster.
- **Het planningssysteem en het roostersysteem beheren ze.** Voor: maker en beheerder vallen samen bij de component die de student plaatst.

## Besluit

| Verbintenis | Maker en beheerder |
|---|---|
| `Leergelegenheid verbintenis` | planningssysteem |
| `Lesgelegenheid verbintenis` | roostersysteem |
| `Toetsgelegenheid verbintenis` | roostersysteem, met de examengelegenheid als uitzondering bij de KRS ([ADR 0056](0056-krs-beheert-verbintenissen-tot-en-met-onderwijseenheid-en-examen.md)) |

## Impact

- U3 en de beschrijving van het studentinformatiesysteem leggen alle verbintenissen bij dat systeem. Tot die tekst meegaat, spreekt zij dit besluit tegen.
- Open: of het `Toets- en examenplanning- en inschrijfsysteem` van de hoofdplaat de `Toetsgelegenheid verbintenis` beheert ([ADR 0056](0056-krs-beheert-verbintenissen-tot-en-met-onderwijseenheid-en-examen.md)).
- Wijzigt de praktijk, bijvoorbeeld een toets buiten de les, dan volgt een nieuw besluit.
- Open: de maker en beheerder van `Lesgroep`, `Plaatsingsgroep` en `Planningsgroep`, in de familie onderwijsverbintenis.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een verbintenis uit de tabel in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan de tabel noemt.
