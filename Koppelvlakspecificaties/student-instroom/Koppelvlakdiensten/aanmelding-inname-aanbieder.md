# Aanmelding-inname-aanbieder

Het implementerende component neemt een elders gedane aanmelding aan, kent haar een eigen identiteit toe en houdt haar toestand opvraagbaar. De aanmelding stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [aanmelding-inname-afnemer](aanmelding-inname-afnemer.md).

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde aanmelding aan en valideert haar vorm.
- kent de aangenomen aanmelding een eigen identiteit toe, naast de identificatie die de aanleverende partij zelf voert.
- neemt een aanmelding in haar geheel aan of wijst haar in haar geheel af.
- wijst een tweede aanmelding van dezelfde persoon op hetzelfde aanbod af.
- houdt de toestand van een aangenomen aanmelding opvraagbaar op haar id, zodat een gemiste uitkomst alsnog te halen is.
- meldt het oordeel over de inhoud asynchroon, met [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), op de melding `aanmelding-verwerkt`.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/aanmeldingen` | POST | — | [application.json](../../../Informatie-en-gegevensmodellen/schemas/application.json): de persoon en het opleidingsprogramma-aanbod met zijn versie | [application.json](../../../Informatie-en-gegevensmodellen/schemas/application.json) met het toegekende `id` | 202, 400, 409 |
| `/aanmeldingen/{id}` | GET | — | — | [application.json](../../../Informatie-en-gegevensmodellen/schemas/application.json) met de huidige toestand | 200, 404 |

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `POST /aanmeldingen`

| | |
|---|---|
| Lading | `application/json`: de aanmelding volgens [application.json](../../../Informatie-en-gegevensmodellen/schemas/application.json), met de eigen identificatie van de aanleverende partij, het moment van aanmelden, de persoon en het opleidingsprogramma-aanbod met zijn versie. `id` en `state` ontbreken bij aanlevering |
| `202 Accepted` | de aanmelding met haar toegekende `id`. Het oordeel volgt als melding |
| `400 Bad Request` | de bevindingen: de vorm of een verwijzing vraagt herstel |
| `409 Conflict` | dezelfde persoon heeft al een aanmelding op hetzelfde aanbod |
| Atomiciteit | de aanmelding wordt in haar geheel aangenomen of afgewezen |

Uitgeschreven staat de lading in het [voorbeeld aanmelding](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-aanmelding). De aanmelding staat bij aanname in de toestand `aangemeld`. De verbintenissen op de opleiding en het opleidingsprogramma gaan niet over deze operatie mee: het implementerende component maakt ze, en ze komen terug op de uitkomst.

### `GET /aanmeldingen/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: de aanmelding met haar huidige toestand |
| `404 Not Found` | een onbekend `id`, of de bewaartermijn is verstreken |

Hoe lang een aanmelding opvraagbaar blijft, ligt nog niet vast.

## Gebruikt in

- [Aanmelding aanleveren](../Koppelingen/aanmelding-aanleveren.md)
