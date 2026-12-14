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

## Operaties

Wat voor elke melding geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat).

### `aanbod-aanmeldbaar`

| | |
|---|---|
| Lading | [offering-status-changed.json](../../../Informatie-en-gegevensmodellen/schemas/offering-status-changed.json): het id van de aanbodinstantie met haar versie en aanbodtype, de oude en de nieuwe status, en de verwijzing naar de specificatie. Het cohort is optioneel |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |

De melding draagt de statusovergang en niet het aanbod. Bij openstelling is de nieuwe status `aanmeldbaar`, bij een intrekking `geannuleerd`. De vorige versie staat er niet in: de afnemer kent de versie waarop hij staat en geeft die bij de delta mee als `van`. Uitgeschreven staat de melding in het [voorbeeld aanbod-status-gewijzigd](../../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-aanbod-status-gewijzigd).

## Gebruikt in

- [Inschrijfbaar aanbod ontsluiten](../Koppelingen/inschrijfbaar-aanbod-ontsluiten.md)
