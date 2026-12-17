# Plaatsingsgroep-afnemer

Het implementerende component neemt de melding aan dat de plaatsing in een groep is gewijzigd, en haalt de plaatsingsgroepen op wanneer het de leden nodig heeft. Aan de andere kant staat een component dat [plaatsingsgroep-aanbieder](plaatsingsgroep-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat een plaatsingsgroep is gewijzigd, en besluit op de omvang of het de leden ophaalt.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `plaatsingsgroep-gewijzigd` | POST | — | [placement-group-changed.json](../../../Informatie-en-gegevensmodellen/schemas/placement-group-changed.json) | — | 200 |

Daarnaast haalt het component op bij [plaatsingsgroep-aanbieder](plaatsingsgroep-aanbieder.md), met `GET /plaatsingsgroepen`. **Ophalen is vereist**: een melding draagt alleen de aanleiding. De melding staat beschreven bij [plaatsingsgroep-aanbieder](plaatsingsgroep-aanbieder.md#plaatsingsgroep-gewijzigd).

## Gebruikt in

- [Plaatsingsgroepen ontsluiten](../Koppelingen/plaatsingsgroepen-ontsluiten.md)
- [Opleidingsprogrammaverbintenis ontsluiten](../Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md)
