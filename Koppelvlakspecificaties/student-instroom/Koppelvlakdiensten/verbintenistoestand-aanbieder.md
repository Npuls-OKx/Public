# Verbintenistoestand-aanbieder

Het implementerende component houdt de toestand van de onderwijsverbintenis bij, per niveau van opleiding tot lesgelegenheid, stelt de verbintenissen beschikbaar en maakt bekend wanneer een toestand wijzigt. Aan de andere kant staat een component dat [verbintenistoestand-afnemer](verbintenistoestand-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- houdt de toestand per niveau bij, zodat een student in totaal op tempo kan zijn en per werkproces uit ritme.
- stelt de verbintenissen beschikbaar met een filter op wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- maakt een toestandsovergang bekend; de afnemer haalt daarna de geldende stand op ([U4](../../../Algemeen/uitgangspunten.md#u4-event-notification)).
- levert alleen de verbintenissen die het zelf houdt. Elk component houdt zijn eigen verbintenissen: het kernregistratiesysteem alleen de bekostigde, op de opleiding, het opleidingsprogramma en het ingeschreven keuzedeel; het roostersysteem die op de geroosterde gelegenheden.
- ondersteunt onderbreken en hervatten als geldige overgangen.
- houdt keuze, inschrijving en resultaat gescheiden: deze dienst draagt de verbintenis, niet de keuze en niet het resultaat.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren. Twee componenten implementeren deze dienst, elk met hetzelfde pad en een eigen lading.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/verbintenissen`, bij het studentinformatiesysteem (KRS) | GET | `aanbodId`, verplicht; `niveau`, `toestand` en `gewijzigdSinds`, optioneel | — | [offering-association.json](../../../Informatie-en-gegevensmodellen/schemas/offering-association.json) | 200, 400, 404 |
| `/verbintenissen`, bij het roostersysteem | GET | `programmaAanbodId`, verplicht; `periode`, `plaatsingsgroepId`, `studentId` en `gewijzigdSinds`, optioneel | — | Lijst van [scheduled-enrolment.json](../../../Informatie-en-gegevensmodellen/schemas/scheduled-enrolment.json) | 200, 400 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding landt op het endpoint van de afnemer. Het studentinformatiesysteem meldt `verbintenistoestand-gewijzigd`, het roostersysteem `verbintenis-geroosterd`.

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /verbintenissen`, bij het studentinformatiesysteem (KRS)

| | |
|---|---|
| Parameters | `aanbodId`, verplicht, het opleidingsprogramma-aanbod. `niveau`, optioneel, een waarde uit `associationType`. `toestand`, optioneel. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: de studenten met hun verbintenis per niveau, volgens [offering-association.json](../../../Informatie-en-gegevensmodellen/schemas/offering-association.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| `404 Not Found` | een onbekend `aanbodId` |
| Voorbeeld | `GET /verbintenissen?aanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&niveau=opleidingsprogramma-aanbod-verbintenis&toestand=ingeschreven` |

Het niveau staat in een veld en niet in een schema per niveau: de velden zijn over de niveaus gelijk. Het kernregistratiesysteem levert alleen de bekostigde verbintenissen: op de opleiding, op het opleidingsprogramma, en op de onderwijseenheid voor een ingeschreven keuzedeel. Het schema draagt ook de verbintenissen op de leergelegenheid en de lesgelegenheid, voor de componenten die ze houden. De toestand loopt van de aanmelding naar de inschrijving; wat de uitvoering na `ingeschreven` van de toestand maakt, ligt nog niet vast. Uitgeschreven staat de lading in het [voorbeeld verbintenissen](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-verbintenissen).

### `verbintenistoestand-gewijzigd`, door het studentinformatiesysteem (KRS)

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [offering-association-changed.json](../../../Informatie-en-gegevensmodellen/schemas/offering-association-changed.json): de verwijzing naar de verbintenis, met haar oude en haar nieuwe toestand |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt met `GET /verbintenissen` en `gewijzigdSinds` op wat er sinds het moment van de overgang verschoof |

De melding draagt de overgang en niet de hele verbintenis, zodat de geldende toestand bij de bron blijft. Zij heet bij elke afnemer hetzelfde, zodat een afnemer zich met dezelfde naam abonneert welk component hij ook is. Uitgeschreven staat zij in het [voorbeeld verbintenistoestand-gewijzigd](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-verbintenistoestand-gewijzigd).

### `GET /verbintenissen`, bij het roostersysteem

| | |
|---|---|
| Parameters | `programmaAanbodId`, verplicht. `periode`, `plaatsingsgroepId`, `studentId` en `gewijzigdSinds`, alle optioneel |
| `200 OK` | `application/json`: een lijst met per verbintenis een element volgens [scheduled-enrolment.json](../../../Informatie-en-gegevensmodellen/schemas/scheduled-enrolment.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Omvang | elke student draagt een verbintenis per gelegenheid, dus de lijst wordt lang; de omhulling en het ophalen in delen liggen nog niet vast |

Het veld `level` zegt op welk niveau de verbintenis hangt. De lading draagt geen persoonsgegevens: het roostersysteem kent de student als sleutel. Uitgeschreven staat zij in het [voorbeeld geroosterde verbintenis](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-geroosterde-verbintenis). Of de toestand `geroosterd` een eigen toestand is of volgt uit het bestaan van een verbintenis op een lesgelegenheid, ligt nog niet vast.

### `verbintenis-geroosterd`, door het roostersysteem

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [schedule-notification.json](../../../Informatie-en-gegevensmodellen/schemas/schedule-notification.json), met `eventType` op `verbintenis-geroosterd`: een verwijzing, geen overgang |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de verbintenissen op met `GET /verbintenissen` bij het roostersysteem |

Deze melding draagt een verwijzing, waar die van het studentinformatiesysteem een overgang met oude en nieuwe toestand draagt. Welke van de twee vormen de dienst voorschrijft, ligt nog niet vast.

## Gebruikt in

- [Opleidingsprogrammaverbintenis ontsluiten](../Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md)
- [Geroosterde leergelegenheden ontsluiten](../Koppelingen/geroosterde-leergelegenheden-ontsluiten.md)
