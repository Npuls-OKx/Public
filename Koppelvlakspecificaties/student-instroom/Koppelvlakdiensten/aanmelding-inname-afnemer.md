# Aanmelding-inname-afnemer

Het implementerende component levert een aanmelding aan bij een component dat [aanmelding-inname-aanbieder](aanmelding-inname-aanbieder.md) implementeert, en volgt wat ermee gebeurt.

## Verplichtingen

Een component dat deze dienst implementeert:

- levert de aanmelding aan met zijn eigen identificatie erbij, zodat het de uitkomst kan terugvoeren op wat het aanleverde.
- herstelt een aanmelding die bij de poort is afgewezen, en levert haar opnieuw aan.
- neemt het oordeel over de inhoud af met [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), op de melding `aanmelding-verwerkt`, en vraagt de toestand op wanneer het een uitkomst mist.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component levert aan en vraagt op bij [aanmelding-inname-aanbieder](aanmelding-inname-aanbieder.md), met `POST /aanmeldingen` en `GET /aanmeldingen/{id}`. De lading en de antwoorden staan daar.

## Gebruikt in

- [Aanmelding aanleveren](../Koppelingen/aanmelding-aanleveren.md)
