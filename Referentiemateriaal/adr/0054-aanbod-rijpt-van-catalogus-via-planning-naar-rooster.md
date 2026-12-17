# Onderwijsaanbod rijpt van onderwijscatalogus via planningssysteem naar roostersysteem, met een maker per stap

Datum: 2026-12-17

Status: actief

## Context

[U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) noemt het planningssysteem als bron van het onderwijsaanbod. In de afstemming met leveranciers ontstaat aanbod in drie stappen: grofmazig in de onderwijscatalogus (OC), fijnmazig gepland in het planningssysteem en geroosterd in het roostersysteem. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Het planningssysteem maakt en beheert al het aanbod.** De stand in U3. Tegen: het grofmazige aanbod bestaat al voordat er gepland wordt, en het roostersysteem voegt plek en tijd toe die het planningssysteem niet kent.
- **Een maker per stap van rijping.** Voor: elke component maakt en beheert wat zij toevoegt, en de toestand van het aanbod zegt welke stap het laatst is gezet.

## Besluit

Onderwijsaanbod ontstaat grofmazig in de OC, wordt gepland in het planningssysteem en geroosterd in het roostersysteem. De component die een stap zet, maakt en beheert wat die stap toevoegt: `grofmazig` de OC, `gepland` het planningssysteem, `geroosterd` het roostersysteem.

## Impact

- U3, de koppelvlakspecificatie voor bijsturen en de beschrijvingen van het planningssysteem en het roostersysteem leggen het aanbod bij het planningssysteem. Tot die teksten meegaan, spreken zij dit besluit tegen.
- Ontwerpkeuze 13 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md) en de leerroute-uitwerking laten de planner het aanbod maken, met de stappen intentie, grofmazig gepland en geroosterd. De stappen liggen zo op elkaar: grofmazig hier is intentie daar, gepland is grofmazig gepland, en geroosterd is geroosterd. Dit besluit legt de eerste stap bij de OC; ontwerpkeuze 13 gaat mee.
- Open: of de stappen toestanden van een object zijn of eigen objecttypen; ontwerpkeuze 13 laat dat ook open. Daarnaast welke gegevens elke stap toevoegt, zodra het informatiemodel attribuutsoorten kent.
- Open: de maker en beheerder per objecttype van de familie onderwijsaanbod: `Opleiding aanbod`, `Opleidingsprogramma aanbod`, `Onderwijseenheid aanbod`, `Keuzedeel aanbod`, `Minor aanbod`, `Leergelegenheid`, `Lesgelegenheid`, `Toetsgelegenheid`, `Examengelegenheid`, `Onderwijslocatie` en `Opleidingsaanbod van Instelling`. Dat volgt zodra vaststaat of de stappen toestanden of objecttypen zijn.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor het onderwijsaanbod andere stappen, een andere volgorde of een andere maker of beheerder noemt dan grofmazig (OC), gepland (planningssysteem) en geroosterd (roostersysteem).
