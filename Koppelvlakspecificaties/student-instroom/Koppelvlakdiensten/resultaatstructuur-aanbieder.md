# Resultaatstructuur-aanbieder

Het implementerende component stelt de resultaatstructuur beschikbaar: welke toetsonderdelen er zijn, hoe zij wegen en hoe zij aggregeren naar het bovenliggende niveau. Aan de andere kant staat een component dat [resultaatstructuur-afnemer](resultaatstructuur-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt de resultaatstructuur beschikbaar op id, met versie.
- maakt bekend dat de structuur beschikbaar is en dat zij is gewijzigd.
- draagt bij een wijziging de wijzigingsklasse mee, zodat de afnemer kan bepalen of hij hem kan doorvoeren.
- houdt een eerdere versie beschikbaar, zodat een afnemer die op lopende verbintenissen kan blijven toepassen.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/examenplanspecificaties/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json): toetsonderdelen, weging en aggregatie, met de schaal per examenonderdeel uit de overlay [assessment-scale.json](../../../Informatie-en-gegevensmodellen/schemas/assessment-scale.json) | 200, 400, 404 |

Het endpoint heet naar de resource, `examenplanspecificaties`, en levert de resultaatstructuur. Welke van de twee namen leidend is, is nog niet vastgelegd.

Implementeert de curriculum-ontwerptool deze dienst, dan draagt het endpoint ook de uitvoeringskenmerken van de toetsonderdelen, in de vorm van de overlay [education-design.json](../../../Informatie-en-gegevensmodellen/schemas/education-design.json).

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /examenplanspecificaties/{id}`

| | |
|---|---|
| Parameters | `versie`, optioneel. Zonder de parameter levert de aanbieder de laatst gepubliceerde versie |
| `200 OK` | `application/json`: de resultaatstructuur volgens [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json), met per examenonderdeel de schaal volgens [assessment-scale.json](../../../Informatie-en-gegevensmodellen/schemas/assessment-scale.json) |
| `400 Bad Request` | een onbekende versie |
| `404 Not Found` | een onbekend `id` |
| Delta | nog niet belegd, terwijl [U11](../../../Algemeen/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta) haar wel vraagt |

De afnamevorm staat al in `assessmentForm`. De schaal komt erbij omdat een afnemer een cijfer anders niet tegen een grens kan wegen. De keuzeregels gaan niet mee: de afnemer krijgt het nominale template, de keuzeruimte hoort bij het kiezen. Uitgeschreven staat de lading in het [voorbeeld resultaatstructuur met beoordelingsschalen](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-resultaatstructuur-met-beoordelingsschalen).

### `resultaatstructuur-beschikbaar`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | de verwijzing naar de resultaatstructuur, met haar `id` en haar versie. Het schema ligt nog niet vast |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de resultaatstructuur op met `GET /examenplanspecificaties/{id}` |

## Gebruikt in

- [Resultaatstructuur ophalen](../Koppelingen/resultaatstructuur-ophalen.md)
- [Onderwijsontwerp ophalen](../../onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md)
