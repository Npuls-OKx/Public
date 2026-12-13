# Onderwijsspecificatie-inname-afnemer

Het implementerende component levert een ontworpen onderwijsspecificatie aan en verwerkt de uitkomst. Afnemer betekent hier gebruiker van de dienst; de gegevens bewegen de andere kant op. Het innemende component implementeert [onderwijsspecificatie-inname-aanbieder](onderwijsspecificatie-inname-aanbieder.md).

## Verplichtingen

Een component dat deze dienst implementeert:

- levert de specificatiestructuur aan in de vorm die de aanbieder vastlegt.
- verwerkt de bevestiging of de afkeuring, inclusief de reden.
- neemt de identiteit en versie over die de aanbieder toekent, en gebruikt die voortaan als verwijzing.
- bewaart het leverings-id uit het antwoord op een aanlevering, en haalt daarmee de uitkomst op wanneer de melding uitblijft.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint. **Aanleveren is vereist**: het component levert aan bij [onderwijsspecificatie-inname-aanbieder](onderwijsspecificatie-inname-aanbieder.md), met `POST /onderwijsspecificaties` en `POST /examenplanspecificaties`, en haalt een gemiste uitkomst op met `GET /leveringen/{leveringId}`. De uitkomst zelf hoort het op het endpoint van [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md).

## Gebruikt in

- [Specificatie ter vaststelling aanbieden](../Koppelingen/specificatie-ter-vaststelling-aanbieden.md)
