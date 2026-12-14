# Aanmeldbaar-onderwijsaanbod-aanbieder

Het implementerende component maakt bekend dat onderwijsaanbod aanmeldbaar is, en stelt het deel van dat aanbod beschikbaar dat een afnemer nodig heeft om aanmelding en inschrijving mogelijk te maken. Aan de andere kant staat een component dat [aanmeldbaar-onderwijsaanbod-afnemer](aanmeldbaar-onderwijsaanbod-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- maakt bekend dat een aanbodinstantie aanmeldbaar is, met een verwijzing en niet met de inhoud.
- stelt het aanmeldbare aanbod beschikbaar op id, met de versie als parameter en de laatst gepubliceerde als standaard.
- stelt daarnaast de delta tussen twee versies beschikbaar, zodat de afnemer kan kiezen wat hij ophaalt ([U11](../../../Algemeen/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).
- stelt een lijst beschikbaar met filter op cohort, status en wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- levert alleen wat aanmelden vraagt: het opleidingsaanbod en het opleidingsprogramma-aanbod met aanmeldvenster, capaciteit en herkomst. Groepen, knelpunten en de lagen daaronder blijven bij de bezitter ([U3](../../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/aanmeldbaar-aanbod/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [offering-open-for-application.json](../../../Informatie-en-gegevensmodellen/schemas/offering-open-for-application.json) | 200, 400, 404 |
| `/aanmeldbaar-aanbod/{id}/delta` | GET | `van` en `naar`, beide verplicht | — | JSON Patch (RFC 6902), [education-offering-delta.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering-delta.json) | 200, 400, 404 |
| `/aanmeldbaar-aanbod` | GET | `cohort`, optioneel; `status`, optioneel, standaard `aanmeldbaar`; `gewijzigdSinds`, optioneel | — | Lijst van [offering-reference.json](../../../Informatie-en-gegevensmodellen/schemas/offering-reference.json) | 200, 400 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding landt op het endpoint van de afnemer.

De endpoints zijn nog niet vastgesteld.

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `GET /aanmeldbaar-aanbod/{id}`

| | |
|---|---|
| Parameters | `versie`, optioneel. Zonder de parameter levert de aanbieder de laatst gepubliceerde versie |
| `200 OK` | `application/json`: het aanmeldbare aanbod volgens [offering-open-for-application.json](../../../Informatie-en-gegevensmodellen/schemas/offering-open-for-application.json), met de locaties en de organisatie-eenheden als eigen arrays ernaast |
| `404 Not Found` | een onbekend `id` of een onbekende versie |
| Voorbeeld | `GET /aanmeldbaar-aanbod/8c494250-b67a-4666-a762-6f9ec1e70aff?versie=0.1.0` |

De lading draagt het opleidingsaanbod en het opleidingsprogramma-aanbod, met per instantie de status `aanmeldbaar` of `geannuleerd`. Bij `aanmeldbaar` is het aanmeldvenster gevuld. De herkomst uit het kwalificatiekader, zoals het crebonummer, staat in `bron` op het opleidingsaanbod; het programma-aanbod bereikt haar via `bovenliggendAanbodId`. Uitgeschreven staat de lading in het [voorbeeld aanmeldbaar aanbod](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-aanmeldbaar-aanbod).

### `GET /aanmeldbaar-aanbod/{id}/delta`

| | |
|---|---|
| Parameters | `van` en `naar`, beide een versie en beide verplicht |
| `200 OK` | `application/json-patch+json` (RFC 6902): de wijziging tussen de twee versies, volgens [education-offering-delta.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering-delta.json). De paden wijzen in de lading die `GET /aanmeldbaar-aanbod/{id}` levert |
| `400 Bad Request` | een versiepaar dat de aanbieder niet kan samenstellen |
| `404 Not Found` | een onbekend `id` |
| Voorbeeld | `GET /aanmeldbaar-aanbod/8c494250-b67a-4666-a762-6f9ec1e70aff/delta?van=0.1.0&naar=0.2.0` |

Uitgeschreven staat een delta in het [voorbeeld onderwijsaanbod-delta](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsaanbod-delta), waarin het aanmeldvenster eerder sluit.

### `GET /aanmeldbaar-aanbod`

| | |
|---|---|
| Parameters | `cohort`, optioneel. `status`, optioneel, standaard `aanmeldbaar`. `gewijzigdSinds`, optioneel, een tijdstempel |
| `200 OK` | `application/json`: per aanbodinstantie een verwijzing volgens [offering-reference.json](../../../Informatie-en-gegevensmodellen/schemas/offering-reference.json), het id met de laatste versie |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Voorbeeld | `GET /aanmeldbaar-aanbod?cohort=2026` |

De afnemer haalt daarna per verwijzing het aanbod op.

## Gebruikt in

- [Inschrijfbaar aanbod ontsluiten](../Koppelingen/inschrijfbaar-aanbod-ontsluiten.md)
