# Planningselementen ontsluiten

De onderwijscatalogus kent de planningselementen die het planningssysteem hanteert, zodat specificaties daarbinnen blijven.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van planningssysteem naar onderwijscatalogus: het planningssysteem is de bron van de planningselementen; de onderwijscatalogus neemt ze alleen over. |
| Afgeleid van | *(Meer)jaar capaciteitsplanning*, applicatiedienst van het planningssysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-planningselementen-ontsluiten` |

![Planningselementen ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/planningselementen-ontsluiten.png)

## Planningselementen melden

Doel: de onderwijscatalogus haalt de planningselementen op wanneer het planningssysteem ze vastlegt of wijzigt. Trigger: het planningssysteem legt planningselementen vast of wijzigt ze. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
