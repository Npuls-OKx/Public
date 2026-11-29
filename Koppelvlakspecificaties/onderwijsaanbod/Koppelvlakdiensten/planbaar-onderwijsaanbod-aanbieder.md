# Planbaar-onderwijsaanbod-aanbieder

Het implementerende component stelt het planbare onderwijsaanbod beschikbaar: het stadium tussen specificatie en rooster. Aan de andere kant staat een component dat [planbaar-onderwijsaanbod-afnemer](planbaar-onderwijsaanbod-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt een aanbod-instantie beschikbaar op id, met haar onderliggende structuur.
- stelt een opvraag op specificatie-id beschikbaar, die de instanties teruggeeft die die specificatie instantiëren.
- draagt in het aanbodobject een referentie naar specificatie en versie, en geen gekopieerde specificatie-inhoud.
- blijft eigenaar van de instantie: de referentie gaat over de koppeling, de inhoud alleen op verzoek ([U3](../../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsaanbod/{id}` | GET | `status`, optioneel filter op onderliggende instanties | — | [education-offering.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering.json): de instantie plus haar subtree via `bovenliggendAanbodId` | 200, 400, 404 |
| `/onderwijsaanbod` | GET | `specificatieId`, verplicht; `versie`, optioneel, standaard alle versies | — | [education-offering.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering.json) als lijst | 200, 400 |

## Gebruikt in

- [Opleidingsaanbod aanmaken](../Koppelingen/opleidingsaanbod-aanmaken.md)
- [Geplande leergelegenheden ontsluiten](../../nog-geen-keten/Koppelingen/geplande-leergelegenheden-ontsluiten.md)
- [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md)
