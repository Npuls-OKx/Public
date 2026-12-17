# Opleidingsaanbod herplannen

Het planningssysteem laat lopend opleidingsaanbod volgen op een nieuwe specificatieversie en meldt de uitkomst terug aan de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van planningssysteem naar onderwijscatalogus: alleen de herplanuitkomst gaat over deze koppeling. De wijziging waarop zij antwoordt, komt binnen via [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md). |
| Afgeleid van | *(Meer)jaar capaciteitsplanning*, applicatiedienst van het planningssysteem |
| Versie | `0.1` |
| Vereist | [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-opleidingsaanbod-herplannen` |

![Opleidingsaanbod herplannen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/opleidingsaanbod-herplannen.png)

## Herplanuitkomst melden

Doel: een lopende planning laten volgen op een nieuwe specificatieversie, met delta of volledige structuur als keuze voor het planningssysteem. Trigger: de melding [Specificatiewijziging](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md#specificatiewijziging-melden) voor een specificatie die al in een manifest is vastgelegd. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

![Herplanuitkomst melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/herplanuitkomst-melden.png)
