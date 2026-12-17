# Roosteropdracht-inname-afnemer

Het implementerende component levert een roosteropdracht aan bij een component dat [roosteropdracht-inname-aanbieder](roosteropdracht-inname-aanbieder.md) implementeert, en volgt wat ermee gebeurt.

## Verplichtingen

Een component dat deze dienst implementeert:

- levert per periode de te roosteren leergelegenheden aan, met de groepen die ze afnemen en hun omvang.
- herstelt een opdracht die bij de poort is afgewezen, en levert haar opnieuw aan.
- neemt de uitkomst af met [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), op de melding `roosteropdracht-verwerkt`, en vraagt de toestand op wanneer het een uitkomst mist.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component levert aan en vraagt op bij [roosteropdracht-inname-aanbieder](roosteropdracht-inname-aanbieder.md), met `POST /roosteropdrachten` en `GET /roosteropdrachten/{id}`. De lading en de antwoorden staan daar.

## Gebruikt in

- [Leergelegenheden roosteren](../Koppelingen/leergelegenheden-roosteren.md)
