# Leeromgeving inrichten

Het leermanagementsysteem richt de leeromgeving in op een gepubliceerde specificatie en meldt de uitkomst en de gelegde leermiddelkoppeling terug aan de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van leermanagementsysteem naar onderwijscatalogus: alleen de uitkomst van de inrichting en de leermiddelkoppeling gaan over deze koppeling. De specificatie waarop zij volgen, komt binnen via [Onderwijsspecificatie ophalen](onderwijsspecificatie-ophalen.md). |
| Afgeleid van | Geen: het leermanagementsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | `0.1` |
| Vereist | [Onderwijsspecificatie ophalen](onderwijsspecificatie-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-leeromgeving-inrichten` |

![Leeromgeving inrichten op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/leeromgeving-inrichten.png)

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0003](../../../Referentiemateriaal/requirementsboom/stories.md#story-0003) | [Leeromgeving inrichten en leermiddelkoppeling melden](#leeromgeving-inrichten-en-leermiddelkoppeling-melden) |
| [story-0029](../../../Referentiemateriaal/requirementsboom/stories.md#story-0029) | [Leeromgeving inrichten en leermiddelkoppeling melden](#leeromgeving-inrichten-en-leermiddelkoppeling-melden) |

## Leeromgeving inrichten en leermiddelkoppeling melden

Doel: een gepubliceerde specificatie omzetten in een ingerichte leeromgeving, met een leermiddelkoppeling terug naar de onderwijscatalogus. Trigger: de melding [Specificatie beschikbaar](onderwijsspecificatie-ophalen.md#specificatie-beschikbaar-melden) en het ophalen van de structuur. Initiator: Leermanagementsysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md), [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), [leermiddelkoppeling-aanbieder](../Koppelvlakdiensten/leermiddelkoppeling-aanbieder.md) | [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), [leermiddelkoppeling-afnemer](../Koppelvlakdiensten/leermiddelkoppeling-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)
- [webhook `leermiddelkoppeling-beschikbaar`](../Koppelvlakdiensten/leermiddelkoppeling-afnemer.md)
- [`GET /leermiddelkoppelingen/{id}` (optioneel)](../Koppelvlakdiensten/leermiddelkoppeling-aanbieder.md)

![Leeromgeving inrichten en leermiddelkoppeling melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/leeromgeving-inrichten-en-leermiddelkoppeling-melden.png)
