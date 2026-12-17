# Onderwijsspecificatiestructuur-aanbieder

Het implementerende component stelt de vastgestelde onderwijsspecificatiestructuur beschikbaar en maakt bekend wanneer die verandert. Elk component dat onderwijsspecificaties bezit kan deze dienst implementeren; aan de andere kant staat een component dat [onderwijsspecificatiestructuur-afnemer](onderwijsspecificatiestructuur-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt de structuur beschikbaar op id, met de versie als parameter en de laatst gepubliceerde als standaard.
- stelt daarnaast de delta tussen twee versies beschikbaar, zodat de afnemer kan kiezen wat hij ophaalt ([U11](../../../Algemeen/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).
- stelt een lijst beschikbaar met filter op status en wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- maakt bekend dat een specificatie beschikbaar is, dat hij is gewijzigd, en dat zijn status is gewijzigd zonder nieuwe versie.
- houdt een eerder afgegeven verwijzing geldig: de vorige versie blijft beschikbaar voor lopend gebruik, de nieuwe geldt voor nieuw gebruik.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsspecificaties/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json) | 200, 400, 404 |
| `/onderwijsspecificaties/{id}/delta` | GET | `van` en `naar`, beide verplicht | — | JSON Patch (RFC 6902), [education-specification-delta.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification-delta.json) | 200, 400, 404 |
| `/onderwijsspecificaties` | GET | `status`, optioneel, standaard `gepubliceerd`; `gewijzigdSinds`, optioneel | — | Lijst van [specification-reference.json](../../../Informatie-en-gegevensmodellen/schemas/specification-reference.json) | 200, 400 |

Het bekendmaken van een wijziging vraagt geen endpoint van de aanbieder: waar die melding landt hangt af van hoe de koppeling is ingericht.

Implementeert de curriculum-ontwerptool deze dienst, dan draagt `GET /onderwijsspecificaties/{id}` ook de uitvoeringskenmerken van het ontwerp; zie [Het ontwerp bij de curriculum-ontwerptool](#het-ontwerp-bij-de-curriculum-ontwerptool). Dat het ontwerp gereed is, maakt zij bekend met `ontwerp-gereed`.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /onderwijsspecificaties/{id}`

| | |
|---|---|
| Parameters | `versie`, optioneel. Zonder de parameter levert de aanbieder de laatst gepubliceerde versie |
| `200 OK` | `application/json`: de volledige structuur volgens [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json), met de onderwijsspecificaties, de regelsets en de leeruitkomsten |
| `400 Bad Request` | een versie die de aanbieder niet kent |
| `404 Not Found` | een onbekend `id` |

Elke afnemer krijgt dezelfde lading. Welke onderdelen hij daarvan gebruikt, staat per afnemer in de [gebruiksprofielen](../../../Informatie-en-gegevensmodellen/gebruiksprofielen.md). Een uitgeschreven antwoord staat in het [voorbeeld onderwijsspecificatie](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsspecificatie).

### `GET /onderwijsspecificaties/{id}/delta`

| | |
|---|---|
| Parameters | `van` en `naar`, beide een versie en beide verplicht |
| `200 OK` | `application/json-patch+json` (RFC 6902): de wijziging tussen de twee versies, volgens [education-specification-delta.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification-delta.json). De paden wijzen in de structuur die `GET /onderwijsspecificaties/{id}` levert |
| `400 Bad Request` | een versiepaar dat de aanbieder niet kan samenstellen |
| `404 Not Found` | een onbekend `id` |
| Voorbeeld | `GET /onderwijsspecificaties/{id}/delta?van=0.2.0&naar=0.3.0` |

### `GET /onderwijsspecificaties`

| | |
|---|---|
| Parameters | `status`, optioneel, standaard `gepubliceerd`. `gewijzigdSinds`, optioneel, een tijdstempel volgens RFC 3339 |
| `200 OK` | `application/json`: een array van [specification-reference.json](../../../Informatie-en-gegevensmodellen/schemas/specification-reference.json), zonder omhullend object. Per specificatie het id en de laatste versie binnen de gevraagde status |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Voorbeeld | `GET /onderwijsspecificaties?status=gepubliceerd&gewijzigdSinds=2026-09-01T00:00:00Z` |

De lijst dient het herstel na een gemiste melding; de gewone stroom blijft meldinggedreven. De afnemer haalt daarna per verwijzing de structuur op. De lijst kent geen paginering.

### Het ontwerp bij de curriculum-ontwerptool

Implementeert de curriculum-ontwerptool deze dienst, dan gelden dezelfde drie opvragingen op het ontwerp dat zij bezit, met twee verschillen. Zonder `versie` levert zij de laatst vastgestelde versie. En de lading draagt naast de structuur de uitvoeringskenmerken uit [education-design.json](../../../Informatie-en-gegevensmodellen/schemas/education-design.json), met de ruimtetypen, de expertiseprofielen en de leermiddelgroepen als eigen arrays naast de onderwijsspecificaties. Een uitgeschreven antwoord staat in het [voorbeeld onderwijsontwerp](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsontwerp).

De identiteit van een specificatie blijft gelijk wanneer het ontwerp erbij komt; de versie loopt op.

| Wat er gebeurt | Wat de versie doet | Wat de melding draagt |
|---|---|---|
| Het ontwerp komt bovenop de aangeleverde specificatie | een minor binnen dezelfde identiteit, bijvoorbeeld `0.1.0` naar `0.2.0` | `ontwerp-gereed` met wijzigingsklasse `niet-brekend` |
| Een onderwijsvorm of een toetsinstrument wijzigt | de volgende versie, bijvoorbeeld `0.2.0` naar `0.3.0` | `ontwerp-gereed` opnieuw; de delta geeft de wijziging tussen die twee versies |

De lading wordt in twee lagen gecontroleerd. Het dragende schema, [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json) of [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json), bewaakt de vorm. De overlay [education-design.json](../../../Informatie-en-gegevensmodellen/schemas/education-design.json) bewaakt de waarden van de uitvoeringskenmerken: een toetsduur in `min` valideert tegen het dragende schema, en de overlay keurt haar af omdat de eenheid `minuten` of `uren` is.

## Gebruikt in

- [Onderwijsspecificatie ophalen](../Koppelingen/onderwijsspecificatie-ophalen.md)
- [Onderwijsontwerp ophalen](../Koppelingen/onderwijsontwerp-ophalen.md)
- [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md)
