# Onderwijsspecificatie-inname-aanbieder

Het implementerende component neemt een elders ontworpen onderwijsspecificatie aan, stelt hem vast en bevestigt de opname. Dit is de enige inkomende dienst: de specificatie stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [onderwijsspecificatie-inname-afnemer](onderwijsspecificatie-inname-afnemer.md).

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde specificatiestructuur aan en valideert haar vorm.
- valideert bij opname dat de studielast van onderliggende delen optelt naar het bovenliggende niveau, en wijst af wanneer dat niet klopt.
- bevestigt de opname, of keurt af met een reden die de aanleverende partij kan verwerken.
- kent de opgenomen specificatie een eigen identiteit en versie toe.
- neemt een levering in haar geheel aan of wijst haar in haar geheel af; bij afwijzing blijft de eigen toestand zoals die was.
- houdt de uitkomst van een aangenomen levering opvraagbaar op haar leverings-id, zodat een gemiste melding alsnog te halen is.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsspecificaties` | POST | — | [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json): leeruitkomsten, specificatiestructuur en regelsets | 202: [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) met status `ontvangen`; 400 en 409: [intake-rejection.json](../../../Informatie-en-gegevensmodellen/schemas/intake-rejection.json) | 202, 400, 409 |
| `/examenplanspecificaties` | POST | — | [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json): examenplan, resultaateenheden en toetsonderdelen | als bij `/onderwijsspecificaties` | 202, 400, 409 |
| `/leveringen/{leveringId}` | GET | — | — | [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json): de huidige toestand van de levering | 200, 404 |

Een afkeuring bij de poort komt synchroon terug, als 400 met de bevindingen, of als 409 wanneer de versie van de wortel al bekend is. Er ontstaat dan geen levering. Een afkeuring na aanname, bijvoorbeeld omdat de studielast niet optelt, meldt het component met [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md). De lading is dan [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) met status `afgekeurd`. Een bevinding draagt een code, een omschrijving en de plek in de lading als JSON Pointer, in de vorm van [intake-finding.json](../../../Informatie-en-gegevensmodellen/schemas/intake-finding.json).

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `POST /onderwijsspecificaties`

| | |
|---|---|
| Lading | `application/json`: de specificatiestructuur volgens [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json), met de leeruitkomsten en de regelsets waarnaar zij verwijst. De wortel draagt de status `vastgesteld` |
| `202 Accepted` | [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) met het `leveringId` en de status `ontvangen`. Het inhoudelijke oordeel volgt als melding |
| `400 Bad Request` | [intake-rejection.json](../../../Informatie-en-gegevensmodellen/schemas/intake-rejection.json) met de bevindingen: de vorm of een verwijzing vraagt herstel |
| `409 Conflict` | [intake-rejection.json](../../../Informatie-en-gegevensmodellen/schemas/intake-rejection.json): de aanbieder draagt de wortel al op dezelfde versie |

### `POST /examenplanspecificaties`

| | |
|---|---|
| Lading | `application/json`: de resultaatstructuur volgens [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json), met het examenplan, de resultaateenheden en de toetsonderdelen |
| `202 Accepted`, `400 Bad Request`, `409 Conflict` | als bij `POST /onderwijsspecificaties` |

De onderwijsspecificatie gaat voor. Wijst `geldtVoor` naar een opleidingsprogrammaspecificatie die de aanbieder nog niet heeft opgenomen, dan is het antwoord `400` met de bevinding `verwijzingOnbekend`.

### `GET /leveringen/{leveringId}`

| | |
|---|---|
| `200 OK` | `application/json`: de huidige toestand van de levering, in dezelfde vorm als de melding, [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) |
| `404 Not Found` | een onbekend `leveringId`, of een levering die de aanbieder niet meer bewaart |

Hoe lang een aanbieder de uitkomst van een afgehandelde levering bewaart, ligt niet vast.

### De toetsen en hun bevindingen

De aanbieder toetst op twee momenten. Bij de poort antwoordt hij synchroon met een statuscode. Na aanname rekent hij de inhoud na en meldt de uitkomst met [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md).

| Code | Wat moet kloppen | Moment |
|---|---|---|
| `vormFout` | de lading valideert tegen het schema | poort, 400 |
| `ouderOnbekend` | `bovenliggendSpecificatieId` wijst naar een specificatie in de levering of bij de aanbieder | poort, 400 |
| `leeruitkomstOnbekend` | elke `leeruitkomstId` staat in de levering of bij de aanbieder | poort, 400 |
| `verwijzingOnbekend` | `regelsetVerwijzingen`, `geldtVoor` en `beoordeelt` wijzen naar iets dat bestaat | poort, 400 |
| `statusNietVastgesteld` | de wortel draagt de status `vastgesteld` | poort, 400 |
| `versieConflict` | de versie van de wortel is nieuw voor de aanbieder en volgt het patroon `n.n.n` | poort, 409 |
| `studielastTeltNietOp` | de studielast van de onderdelen telt op naar de ouder, binnen onderdeel-van ([regels](../../../Informatie-en-gegevensmodellen/regels.md)) | na aanname, uitkomst `afgekeurd` |
| `manifestMismatch` | elke versie in een `manifest` wijst naar een geleverde of opgenomen versie | na aanname, uitkomst `afgekeurd` |

De lijst van codes is de enum `code` in [intake-finding.json](../../../Informatie-en-gegevensmodellen/schemas/intake-finding.json); die is leidend. Een bevinding draagt de code, een leesbare omschrijving en de plek in de lading als JSON Pointer (RFC 6901). Gaat de bevinding over twee waarden die gelijk horen te zijn, zoals bij `studielastTeltNietOp` en `manifestMismatch`, dan draagt zij ook de verwachte en de aangetroffen waarde.

Uitgeschreven staan beide in de voorbeeldpayloads: de [afkeuring bij de poort](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-innameafkeuring) en de [afkeuring na aanname](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-innameuitkomst).

### De toestanden van een levering

Elke aangenomen levering draagt een `leveringId` dat de aanbieder toekent en niet meer wijzigt. De uitkomst komt langs twee wegen terug: als melding, en als opvraag op `GET /leveringen/{leveringId}`.

| Status | Wat de aanbieder meldt | Wat het aanleverende component daarop doet |
|---|---|---|
| `ontvangen` | de levering is aangenomen; dit is het antwoord op de aanlevering | bewaart het `leveringId` en wacht de uitkomst af |
| `gestart` | het narekenen loopt | wacht de uitkomst af |
| `gelukt` | de toegekende identiteit en versie staan in `specificatieVerwijzing` | gebruikt die verwijzing voortaan als sleutel |
| `afgekeurd` | de bevindingen staan in `bevindingen` | herstelt de lading en levert opnieuw aan |
| `nietGelukt` | de verwerking liep vast, met de bevinding erbij | levert opnieuw aan |

Na `gelukt` is de specificatie vastgesteld. Publiceert de aanbieder haar, dan meldt hij dat met `specificatie-status-gewijzigd`, van `vastgesteld` naar `gepubliceerd` ([onderwijsspecificatiestructuur-aanbieder](onderwijsspecificatiestructuur-aanbieder.md)).

## Gebruikt in

- [Specificatie ter vaststelling aanbieden](../Koppelingen/specificatie-ter-vaststelling-aanbieden.md)
