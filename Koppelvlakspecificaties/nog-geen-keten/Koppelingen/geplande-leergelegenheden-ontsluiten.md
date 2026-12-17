# Geplande leergelegenheden ontsluiten

Het studentkeuzesysteem kent de geplande leergelegenheden met hun capaciteit, zodat een student daaruit kan kiezen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Eén richting, van planningssysteem naar studentkeuzesysteem: het planningssysteem is de bron van de geplande leergelegenheden; het studentkeuzesysteem neemt ze alleen over. |
| Afgeleid van | *Periode planning*, applicatiedienst van het planningssysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-geplande-leergelegenheden-ontsluiten` |

![Geplande leergelegenheden ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/geplande-leergelegenheden-ontsluiten.png)

## Geplande leergelegenheden melden

Doel: het studentkeuzesysteem haalt de leergelegenheden van een periode op zodra die gepland zijn. Trigger: het planningssysteem stelt de leergelegenheden voor een periode vast. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [planbaar-onderwijsaanbod-aanbieder](../../onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md) | [planbaar-onderwijsaanbod-afnemer](../../onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-afnemer.md) |

Endpoints: nog niet vastgelegd.
