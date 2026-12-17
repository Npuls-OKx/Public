# Onderwijsspecificatie ophalen

Een afnemer haalt de vastgestelde structuur van een gepubliceerde onderwijsspecificatie op, volledig of als delta, nadat de onderwijscatalogus heeft gemeld dat zij beschikbaar of gewijzigd is.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afnemer | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md), [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (SVS), [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md), [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Eén richting, van onderwijscatalogus naar de afnemers: de onderwijscatalogus is de bron van de vastgestelde specificatie. Wat een afnemer ermee deed, meldt hij via een eigen koppeling, zoals [Opleidingsaanbod aanmaken](opleidingsaanbod-aanmaken.md). |
| Afgeleid van | *Onderwijsspecificatie uitwerking*, applicatiedienst van de onderwijscatalogus |
| Versie | `0.1` |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-onderwijsspecificatie-ophalen` |

![Onderwijsspecificatie ophalen op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/onderwijsspecificatie-ophalen.png)

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0006](../../../Referentiemateriaal/requirementsboom/stories.md#story-0006) | [Specificatie beschikbaar melden](#specificatie-beschikbaar-melden) |
| [story-0030](../../../Referentiemateriaal/requirementsboom/stories.md#story-0030) | [Specificatiewijziging melden](#specificatiewijziging-melden) |

## Specificatie beschikbaar melden

Doel: een afnemer haalt een gepubliceerde specificatie op zodra die beschikbaar is. Trigger: onderwijsspecificatie krijgt status `gepubliceerd`. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [onderwijsspecificatiestructuur-aanbieder](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md) | [onderwijsspecificatiestructuur-afnemer](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md) |

Endpoints:

- [webhook `specificatie-beschikbaar`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [`GET /onderwijsspecificaties/{id}`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md)

![Specificatie beschikbaar melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/specificatie-beschikbaar-melden.png)

## Specificatiewijziging melden

Doel: een afnemer volgt een nieuwe versie van een specificatie die hij al gebruikt, met de delta of de volledige structuur als zijn keuze. Trigger: nieuwe versie van een gepubliceerde specificatie. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [onderwijsspecificatiestructuur-aanbieder](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md) | [onderwijsspecificatiestructuur-afnemer](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md) |

Endpoints:

- [webhook `specificatie-gewijzigd`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [`GET /onderwijsspecificaties/{id}/delta` of `GET /onderwijsspecificaties/{id}`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md)

![Specificatiewijziging melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/specificatiewijziging-melden.png)
