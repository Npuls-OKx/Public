# Planbaar-onderwijsaanbod-aanbieder

Het implementerende component stelt het planbare onderwijsaanbod beschikbaar: het stadium tussen specificatie en rooster. Aan de andere kant staat een component dat [planbaar-onderwijsaanbod-afnemer](planbaar-onderwijsaanbod-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt een aanbod-instantie beschikbaar op id, met haar onderliggende structuur.
- stelt een opvraag op specificatie-id beschikbaar, die de instanties teruggeeft die die specificatie instantiëren.
- draagt in het aanbodobject een referentie naar specificatie en versie, en geen gekopieerde specificatie-inhoud.
- blijft eigenaar van de instantie: de referentie gaat over de koppeling, de inhoud alleen op verzoek ([U3](../../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsaanbod/{id}` | GET | `status`, optioneel filter op onderliggende instanties | — | [education-offering.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering.json): de instantie plus haar subtree via `bovenliggendAanbodId` | 200, 400, 404 |
| `/onderwijsaanbod` | GET | `specificatieId`, verplicht; `versie`, optioneel, standaard alle versies | — | [education-offering.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering.json) als lijst | 200, 400 |

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /onderwijsaanbod/{id}`

| | |
|---|---|
| Parameters | `status`, optioneel: filtert de onderliggende instanties |
| `200 OK` | `application/json`: de aanbodinstantie met haar onderliggende instanties, volgens [education-offering.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering.json). De locaties en de organisatie-eenheden waarnaar de instanties verwijzen, staan als eigen arrays ernaast |
| `400 Bad Request` | een filterwaarde die de aanbieder niet kent |
| `404 Not Found` | een onbekend `id` |

Elke aanbodlaag draagt haar eigen status: `inPlanning`, `gepland`, `nietRealiseerbaar` of `geannuleerd`. Loopt de planning vast, dan bestaat de instantie wel, met de status `nietRealiseerbaar` en de knelpunten erbij; de rest van de lading blijft gelijk. De codes van een knelpunt staan in de [regels](../../../Informatie-en-gegevensmodellen/regels.md).

Een keuzedeelaanbod staat als wortel, los van het opleidingsaanbod: een keuzedeel is herbruikbaar over opleidingen heen. Uitgeschreven staat het aanbod in het [voorbeeld onderwijsaanbod](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsaanbod).

### `GET /onderwijsaanbod`

| | |
|---|---|
| Parameters | `specificatieId`, verplicht. `versie`, optioneel; zonder de parameter alle versies |
| `200 OK` | `application/json`: de instanties die de specificatie instantiëren, in dezelfde vorm als bij `GET /onderwijsaanbod/{id}` |
| `400 Bad Request` | de aanroep draagt geen `specificatieId` |

De lijst dient het herstel wanneer de melding dat er aanbod is haar doel miste.

## Gebruikt in

- [Opleidingsaanbod aanmaken](../Koppelingen/opleidingsaanbod-aanmaken.md)
- [Geplande leergelegenheden ontsluiten](../../nog-geen-keten/Koppelingen/geplande-leergelegenheden-ontsluiten.md)
- [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md)
