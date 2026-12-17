# Leermiddelkoppeling-aanbieder

Het implementerende component publiceert de leermiddelkoppeling die het zelf heeft gelegd, als eigen resource met een eigen identiteit. Aan de andere kant staat een component dat [leermiddelkoppeling-afnemer](leermiddelkoppeling-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- kent de gelegde koppeling een eigen identiteit toe en serveert haar op die identiteit.
- meldt dat de koppeling beschikbaar is, met de referentie en de specificatie waarop zij slaat.
- blijft eigenaar: levert de referentie, niet de inhoud, in de melding ([U3](../../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/leermiddelkoppelingen/{id}` | GET | — | — | Leermiddelkoppeling-instantie: leermiddelgroepen per specificatie. Payloadschema nog niet uitgewerkt | 200, 400, 404 |

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /leermiddelkoppelingen/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: de leermiddelgroepen per specificatie |
| `404 Not Found` | een onbekend `id` |

Het schema van deze lading is nog niet vastgesteld. Een leermiddelgroep heeft al wel een vorm, [learning-resource-group.json](../../../Informatie-en-gegevensmodellen/schemas/learning-resource-group.json), met per groep een verwijzing naar de specificatie waarbij zij hoort.

## Gebruikt in

- [Leeromgeving inrichten](../Koppelingen/leeromgeving-inrichten.md)
