# Aanmeldbaar-onderwijsaanbod-afnemer

Het implementerende component neemt de melding aan dat onderwijsaanbod aanmeldbaar is, en haalt het aanmeldbare aanbod op wanneer het dat nodig heeft. Aan de andere kant staat een component dat [aanmeldbaar-onderwijsaanbod-aanbieder](aanmeldbaar-onderwijsaanbod-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat een aanbodinstantie aanmeldbaar is.
- haalt het aanbod of de delta op wanneer het hem uitkomt; bij de delta geeft het de versie waarop het staat mee als `van`.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, via de lijst, en haalt dat op.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `aanbod-aanmeldbaar` | POST | — | [offering-status-changed.json](../../../Informatie-en-gegevensmodellen/schemas/offering-status-changed.json) | — | 200 |

Daarnaast haalt het component op bij [aanmeldbaar-onderwijsaanbod-aanbieder](aanmeldbaar-onderwijsaanbod-aanbieder.md), met `GET /aanmeldbaar-aanbod/{id}`, `GET /aanmeldbaar-aanbod/{id}/delta` en `GET /aanmeldbaar-aanbod`. **Ophalen is vereist**: een melding draagt alleen een verwijzing.

## Gebruikt in

- [Inschrijfbaar aanbod ontsluiten](../Koppelingen/inschrijfbaar-aanbod-ontsluiten.md)
