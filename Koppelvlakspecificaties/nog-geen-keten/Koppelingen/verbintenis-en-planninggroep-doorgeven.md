# Verbintenis en planninggroep doorgeven

Het leermanagementsysteem geeft een student toegang tot de gekozen opleidingseenheden, in de juiste planninggroep.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Afnemer | [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Richting | Eén richting, van studentkeuzesysteem naar leermanagementsysteem: het leermanagementsysteem gebruikt de verbintenis en de planninggroep om toegang te geven en meldt er niets op terug. |
| Afgeleid van | *Verwerken van definitieve keuzes*, applicatiedienst van het studentkeuzesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-verbintenis-en-planninggroep-doorgeven` |

![Verbintenis en planninggroep doorgeven op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/verbintenis-en-planninggroep-doorgeven.png)

## Definitieve keuze melden

Doel: het leermanagementsysteem haalt een definitieve keuze op met de verbintenis en de planninggroep. Trigger: een keuze wordt definitief. Initiator: Studentkeuzesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
