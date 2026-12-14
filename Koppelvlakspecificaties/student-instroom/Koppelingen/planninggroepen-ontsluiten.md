# Planninggroepen ontsluiten

Het roostersysteem kent de planninggroepen bij de leergelegenheden die het roostert.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Afnemer | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Richting | Eén richting, van planningssysteem naar roostersysteem: het planningssysteem is de bron van de planninggroepen; het roostersysteem neemt ze alleen over. |
| Afgeleid van | *Periode planning*, applicatiedienst van het planningssysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-planninggroepen-ontsluiten` |

![Planninggroepen ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/planninggroepen-ontsluiten.png)

## Planninggroepen melden

Doel: het roostersysteem haalt de planninggroepen van een periode op zodra die zijn vastgesteld. Trigger: het planningssysteem stelt de planninggroepen voor een periode vast. Initiator: Planningssysteem.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd |

Endpoints: nog niet vastgelegd.
