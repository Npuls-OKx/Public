# Animo doorgeven

Het planningssysteem kent de belangstelling van studenten voor opleidingsprogramma's en opleidingseenheden die nog niet gepland zijn.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Afnemer | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Richting | Eén richting, van studentkeuzesysteem naar planningssysteem: het planningssysteem neemt de intekeningen over als invoer voor zijn planning en meldt er niets op terug. |
| Afgeleid van | *Keuze aanvraag beheer*, applicatiedienst van het studentkeuzesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-animo-doorgeven` |

![Animo doorgeven op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/animo-doorgeven.png)

## Animo melden

Doel: het planningssysteem haalt de intekeningen op nog niet gepland aanbod op, als invoer voor haalbaar aanbod. Trigger: studenten tekenen in op aanbod dat nog niet gepland is. Initiator: Studentkeuzesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
