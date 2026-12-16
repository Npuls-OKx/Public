# Roosteropdracht-inname-aanbieder

Het implementerende component neemt een elders samengestelde roosteropdracht aan, kent haar een eigen identiteit toe en houdt haar toestand opvraagbaar. De opdracht stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [roosteropdracht-inname-afnemer](roosteropdracht-inname-afnemer.md).

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde roosteropdracht aan en valideert haar vorm.
- kent de aangenomen opdracht een eigen identiteit toe.
- neemt een opdracht in haar geheel aan of wijst haar in haar geheel af.
- wijst een opdracht af voor een leergelegenheid die in dezelfde periode al in een openstaande opdracht staat.
- houdt de toestand van een aangenomen opdracht opvraagbaar op haar id, met de uitkomst zodra zij geroosterd is.
- meldt de uitkomst asynchroon, met [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), op de melding `roosteropdracht-verwerkt`: roosteren is mensenwerk dat dagen kan duren.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/roosteropdrachten` | POST | — | [scheduling-request.json](../../../Informatie-en-gegevensmodellen/schemas/scheduling-request.json): de te roosteren leergelegenheden met hun groepen en hun omvang | de opdracht met het toegekende `id` | 202, 400, 409 |
| `/roosteropdrachten/{id}` | GET | — | — | de opdracht met haar huidige toestand, en zodra zij geroosterd is de uitkomst volgens [scheduling-result.json](../../../Informatie-en-gegevensmodellen/schemas/scheduling-result.json) | 200, 404 |

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `POST /roosteropdrachten`

| | |
|---|---|
| Lading | `application/json`: de roosteropdracht volgens [scheduling-request.json](../../../Informatie-en-gegevensmodellen/schemas/scheduling-request.json) |
| `202 Accepted` | de opdracht met haar toegekende `id`. De uitkomst volgt als melding |
| `400 Bad Request` | de bevindingen: de vorm of een verwijzing vraagt herstel |
| `409 Conflict` | dezelfde leergelegenheid staat al in een openstaande opdracht voor deze periode |
| Atomiciteit | de opdracht wordt in haar geheel aangenomen of afgewezen |

Uitgeschreven staat de lading in het [voorbeeld roosteropdracht](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteropdracht). De groepen staan naast de leergelegenheden en niet erin genest, omdat dezelfde groep meer dan één leergelegenheid kan afnemen. Elke groep draagt haar soort in `groupType`: `plaatsingsgroep`, `planningsgroep` of `lesgroep`. Een groep mag nog leeg zijn: de opdracht bindt de groep aan de gelegenheid, de verbintenis per student ontstaat later.

### `GET /roosteropdrachten/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: de opdracht met haar huidige toestand, en zodra zij geroosterd is de uitkomst volgens [scheduling-result.json](../../../Informatie-en-gegevensmodellen/schemas/scheduling-result.json) |
| `404 Not Found` | een onbekend `id`, of de bewaartermijn is verstreken |

De uitkomst draagt per lesgelegenheid het tijdstip, het lokaal en de docent. Uitgeschreven staat zij in het [voorbeeld roosteruitkomst](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteruitkomst). De verbintenissen van de studenten op die gelegenheden gaan niet over deze dienst mee.

## Gebruikt in

- [Leergelegenheden roosteren](../Koppelingen/leergelegenheden-roosteren.md)
