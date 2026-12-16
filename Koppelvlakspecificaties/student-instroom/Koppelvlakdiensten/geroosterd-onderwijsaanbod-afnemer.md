# Geroosterd-onderwijsaanbod-afnemer

Het implementerende component volgt het geroosterde aanbod en haalt het op om het aan student of docent te tonen, of om er zijn eigen planning op af te stemmen. Aan de andere kant staat een component dat [geroosterd-onderwijsaanbod-aanbieder](geroosterd-onderwijsaanbod-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat het rooster voor een periode vaststaat.
- haalt het rooster op via de verwijzing uit die melding.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `rooster-vastgesteld` | POST | — | [schedule-notification.json](../../../Informatie-en-gegevensmodellen/schemas/schedule-notification.json) | — | 200 |

Daarnaast haalt het component op bij [geroosterd-onderwijsaanbod-aanbieder](geroosterd-onderwijsaanbod-aanbieder.md), met `GET /geroosterd-aanbod` en `GET /geroosterd-aanbod/{id}`. **Ophalen is vereist**: een melding draagt alleen een verwijzing. De melding staat beschreven bij [geroosterd-onderwijsaanbod-aanbieder](geroosterd-onderwijsaanbod-aanbieder.md#rooster-vastgesteld).

## Gebruikt in

- [Geroosterde leergelegenheden ontsluiten](../Koppelingen/geroosterde-leergelegenheden-ontsluiten.md)
