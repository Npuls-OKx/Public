# Geroosterd-onderwijsaanbod-aanbieder

Het implementerende component publiceert geroosterd onderwijsaanbod per periode: het derde en laatste stadium van aanbod, met de lesgelegenheden, hun tijdstip, het lokaal en de docent. Aan de andere kant staat een component dat [geroosterd-onderwijsaanbod-afnemer](geroosterd-onderwijsaanbod-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- serveert het geroosterde aanbod per periode, en per leergelegenheid op id.
- maakt bekend dat het rooster voor een periode vaststaat, met een verwijzing en niet met de inhoud.
- houdt de referentie naar aanbod en specificatie intact, zodat de keten van rooster tot specificatie herleidbaar blijft.
- levert het aanbod en niet wie erop zit: de verbintenissen op de gelegenheden gaan met [verbintenistoestand-aanbieder](verbintenistoestand-aanbieder.md).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/geroosterd-aanbod` | GET | `programmaAanbodId`, verplicht; `periode`, optioneel, standaard de eerstvolgende; `gewijzigdSinds`, optioneel | — | [timetable.json](../../../Informatie-en-gegevensmodellen/schemas/timetable.json) | 200, 400 |
| `/geroosterd-aanbod/{id}` | GET | — | — | een leergelegenheid met haar lesgelegenheden, in de vorm van [timetable.json](../../../Informatie-en-gegevensmodellen/schemas/timetable.json) | 200, 404 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding `rooster-vastgesteld` landt op het endpoint van de afnemer.

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /geroosterd-aanbod`

| | |
|---|---|
| Parameters | `programmaAanbodId`, verplicht. `periode`, optioneel, standaard de eerstvolgende. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: het rooster van die periode, volgens [timetable.json](../../../Informatie-en-gegevensmodellen/schemas/timetable.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Omvang | één periode van één opleidingsprogramma-aanbod per antwoord; het ophalen in delen ligt nog niet vast |
| Voorbeeld | `GET /geroosterd-aanbod?programmaAanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&periode=2026-09-01` |

De docent gaat mee als sleutel met zijn personeelsnummer; welke verdere persoonsgegevens over deze koppeling horen, ligt nog niet vast. Uitgeschreven staat de lading in het [voorbeeld rooster](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-rooster).

### `GET /geroosterd-aanbod/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: een leergelegenheid met haar lesgelegenheden, in de vorm van de lading bij `GET /geroosterd-aanbod` |
| `404 Not Found` | een onbekend `id`, of de gelegenheid is nog niet geroosterd |

### `rooster-vastgesteld`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [schedule-notification.json](../../../Informatie-en-gegevensmodellen/schemas/schedule-notification.json), met `eventType` op `rooster-vastgesteld`: een verwijzing naar het rooster van een periode |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt het rooster op met `GET /geroosterd-aanbod` |

Uitgeschreven staat de melding in het [voorbeeld rooster-vastgesteld](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-rooster-vastgesteld).

## Gebruikt in

- [Geroosterde leergelegenheden ontsluiten](../Koppelingen/geroosterde-leergelegenheden-ontsluiten.md)
