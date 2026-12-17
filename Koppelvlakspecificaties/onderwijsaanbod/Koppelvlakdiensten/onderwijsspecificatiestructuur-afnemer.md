# Onderwijsspecificatiestructuur-afnemer

Het implementerende component neemt de onderwijsspecificatiestructuur af en houdt die actueel. Eén contract, ongeacht waarvoor het de specificatie gebruikt. Aan de andere kant staat een component dat [onderwijsspecificatiestructuur-aanbieder](onderwijsspecificatiestructuur-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt de meldingen aan dat een specificatie beschikbaar is, is gewijzigd, of van status is veranderd.
- haalt de structuur of de delta op wanneer het hem uitkomt; de melding legt geen termijn op.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste of onverwerkbare melding alsnog vast wat ontbreekt, via de lijst, en haalt dat op.
- werkt op de versie die de melding noemt, en niet ongevraagd op een nieuwere.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `specificatie-beschikbaar` | POST | — | [specification-reference.json](../../../Informatie-en-gegevensmodellen/schemas/specification-reference.json) | — | 200 |
| `specificatie-gewijzigd` | POST | — | [specification-changed.json](../../../Informatie-en-gegevensmodellen/schemas/specification-changed.json) | — | 200 |
| `specificatie-status-gewijzigd` | POST | — | [specification-status-changed.json](../../../Informatie-en-gegevensmodellen/schemas/specification-status-changed.json) | — | 200 |
| `ontwerp-gereed` | POST | — | [specification-changed.json](../../../Informatie-en-gegevensmodellen/schemas/specification-changed.json), met wijzigingsklasse | — | 200 |

Daarnaast haalt het component op bij [onderwijsspecificatiestructuur-aanbieder](onderwijsspecificatiestructuur-aanbieder.md), met `GET /onderwijsspecificaties/{id}`, `GET /onderwijsspecificaties/{id}/delta` en `GET /onderwijsspecificaties`. **Ophalen is vereist**: een melding draagt alleen een verwijzing.

Alleen de onderwijscatalogus, die het ontwerp ophaalt bij de curriculum-ontwerptool, neemt `ontwerp-gereed` aan.

## Operaties

Wat voor elke melding geldt, staat in [Hoe een operatie beschreven staat](../../../Algemeen/Koppelvlakdiensten/README.md#hoe-een-operatie-beschreven-staat): de bevestiging met `200 OK`, het herhalen bij uitblijven en het herkennen van een herhaling.

| Melding | Wanneer de aanbieder haar doet | Wat zij draagt | Wat de afnemer daarna doet |
|---|---|---|---|
| `specificatie-beschikbaar` | een specificatie krijgt de status `gepubliceerd` | het id van de specificatie en haar versie | haalt de structuur op met `GET /onderwijsspecificaties/{id}` |
| `specificatie-gewijzigd` | er is een nieuwe versie van een gepubliceerde specificatie | het id, de oude en de nieuwe versie, en de wijzigingsklasse | haalt de delta tussen die twee versies op, of de volledige structuur |
| `specificatie-status-gewijzigd` | de status van een specificatie wijzigt zonder nieuwe versie | het id, de oude en de nieuwe status | stelt zijn eigen beeld bij; er is niets op te halen |
| `ontwerp-gereed` | het ontwerp van een specificatie is gereed in de curriculum-ontwerptool | het id, de oude en de nieuwe versie, en de wijzigingsklasse | haalt het ontwerp op bij de curriculum-ontwerptool |

Geen van deze meldingen draagt de structuur zelf, en geen ervan legt een termijn op. De schema's dragen geen `eventId`: een herhaling herkent de afnemer aan hetzelfde id met dezelfde versie, of dezelfde overgang.

De wijzigingsklasse zegt hoe zwaar een wijziging is: `fundamenteel`, `examenplan`, `onderdeel`, `niet-brekend` of `na-planning-of-roostering`. Wat een afnemer per klasse doet, staat in de [regels](../../../Informatie-en-gegevensmodellen/regels.md).

## Gebruikt in

- [Onderwijsspecificatie ophalen](../Koppelingen/onderwijsspecificatie-ophalen.md)
- [Specificatiestatus volgen](../Koppelingen/specificatiestatus-volgen.md)
- [Onderwijsontwerp ophalen](../Koppelingen/onderwijsontwerp-ophalen.md)
