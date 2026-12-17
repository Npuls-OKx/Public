# Onderwijsaanbod rijpt van catalogus via planning naar rooster, met een maker per stap

Datum: 2026-12-17

Status: actief

## Context

U3 noemt het planningssysteem als bron van het onderwijsaanbod ([U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)). In de leerroute-uitwerking ontstaat aanbod in drie stappen: grofmazig in de onderwijscatalogus, fijnmazig gepland in het planningssysteem en geroosterd in het roostersysteem. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

- **Het planningssysteem maakt en beheert al het aanbod.** De stand in U3. Tegen: het grofmazige aanbod bestaat al voordat er gepland wordt, en het rooster voegt plek en tijd toe die de planning niet kent.
- **Een maker per stap van rijping.** Voor: elke component maakt en beheert wat zij toevoegt, en de toestand van het aanbod zegt welke stap het laatst is gezet.

## Besluit

Onderwijsaanbod ontstaat grofmazig in de onderwijscatalogus, wordt gepland in het planningssysteem en geroosterd in het roostersysteem. De component die een stap zet, maakt en beheert wat die stap toevoegt: `grofmazig` de catalogus, `gepland` planning, `geroosterd` het rooster.

## Impact

- U3 en de koppelvlakspecificatie bijsturen, waar planning aanbod maakt uit een specificatie, gaan mee in een volgende wijziging.
- Open: welke gegevens elke stap toevoegt. Dat volgt zodra het informatiemodel attribuutsoorten kent.
- ArchiMate-model in de meta-repository: geen wijziging; de toestanden staan in de leerroute-uitwerking.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor het onderwijsaanbod andere stappen, een andere volgorde of andere makers noemt dan grofmazig (OC), gepland (planning) en geroosterd (rooster).
