# Plaatsingsgroep-aanbieder

Het implementerende component ontsluit de plaatsingsgroepen met de studenten die erin zijn geplaatst, en maakt bekend wanneer die plaatsing wijzigt. Aan de andere kant staat een component dat [plaatsingsgroep-afnemer](plaatsingsgroep-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt de plaatsingsgroepen van een aanbod beschikbaar met hun leden, met een filter op wijzigingsmoment zodat een afnemer kan vaststellen wat hij mist.
- maakt bekend dat de plaatsing in een groep is gewijzigd, met de aard van de wijziging en de nieuwe omvang, en niet met de hele groep.
- draagt de werkelijke plaatsing en niet de capaciteit: die komt van de planningszijde.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/plaatsingsgroepen` | GET | `aanbodId`, verplicht; `gewijzigdSinds`, optioneel | — | [placement-group-collection.json](../../../Informatie-en-gegevensmodellen/schemas/placement-group-collection.json), met per groep [placement-group.json](../../../Informatie-en-gegevensmodellen/schemas/placement-group.json) | 200, 400, 404 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding `plaatsingsgroep-gewijzigd` landt op het endpoint van de afnemer.

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /plaatsingsgroepen`

| | |
|---|---|
| Parameters | `aanbodId`, verplicht, het opleidingsprogramma-aanbod. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: de plaatsingsgroepen van het aanbod met hun leden, volgens [placement-group-collection.json](../../../Informatie-en-gegevensmodellen/schemas/placement-group-collection.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| `404 Not Found` | een onbekend `aanbodId` |
| Voorbeeld | `GET /plaatsingsgroepen?aanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff` |

Uitgeschreven staat de lading in het [voorbeeld plaatsingsgroepen](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-plaatsingsgroepen). De groep ontstaat bij de intake, die buiten deze keten valt.

### `plaatsingsgroep-gewijzigd`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [placement-group-changed.json](../../../Informatie-en-gegevensmodellen/schemas/placement-group-changed.json): de groep, de aard van de wijziging en haar nieuwe omvang |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de groep met `GET /plaatsingsgroepen` op wanneer hij de leden nodig heeft |

Uitgeschreven staat de melding in het [voorbeeld plaatsingsgroep-gewijzigd](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-plaatsingsgroep-gewijzigd).

## Gebruikt in

- [Plaatsingsgroepen ontsluiten](../Koppelingen/plaatsingsgroepen-ontsluiten.md)
- [Opleidingsprogrammaverbintenis ontsluiten](../Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md)
