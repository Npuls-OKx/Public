# Verbintenistoestand-afnemer

Het implementerende component volgt de toestand van de verbintenissen die voor hem van belang zijn, en werkt zijn eigen afgeleide beeld daarop bij. Aan de andere kant staat een component dat [verbintenistoestand-aanbieder](verbintenistoestand-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- haalt de verbintenissen op voordat het er iets mee doet, zodat het een beeld heeft voordat er een overgang te melden valt.
- neemt de melding van een toestandsovergang aan en haalt daarna de geldende stand op.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `verbintenistoestand-gewijzigd` | POST | — | [offering-association-changed.json](../../../Informatie-en-gegevensmodellen/schemas/offering-association-changed.json) | — | 200 |
| `verbintenis-geroosterd` | POST | — | [schedule-notification.json](../../../Informatie-en-gegevensmodellen/schemas/schedule-notification.json) | — | 200 |

Het component neemt de melding aan van de aanbieder waarop het zich abonneert: `verbintenistoestand-gewijzigd` van het studentinformatiesysteem (KRS), `verbintenis-geroosterd` van het roostersysteem. Daarnaast haalt het op bij [verbintenistoestand-aanbieder](verbintenistoestand-aanbieder.md), met `GET /verbintenissen`. **Ophalen is vereist**: een melding draagt alleen de aanleiding. De meldingen staan beschreven bij [verbintenistoestand-aanbieder](verbintenistoestand-aanbieder.md#operaties).

## Gebruikt in

- [Opleidingsprogrammaverbintenis ontsluiten](../Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md)
- [Geroosterde leergelegenheden ontsluiten](../Koppelingen/geroosterde-leergelegenheden-ontsluiten.md)
