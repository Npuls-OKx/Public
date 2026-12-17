# Onderwijseenheidverbintenis doorgeven

Het studentvolgsysteem kent de opleidingsprogramma- en onderwijseenheidverbintenissen waarop het voortgang en resultaat bijhoudt.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Afnemer | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (SVS) |
| Richting | Eén richting, van studentkeuzesysteem naar studentinformatiesysteem (SVS): het studentvolgsysteem neemt de verbintenissen over in de individuele structuur en meldt er niets op terug. |
| Afgeleid van | *Verwerken van definitieve keuzes*, applicatiedienst van het studentkeuzesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-onderwijseenheidverbintenis-doorgeven` |

![Onderwijseenheidverbintenis doorgeven op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/onderwijseenheidverbintenis-doorgeven.png)

## Definitieve keuze melden

Doel: het studentvolgsysteem haalt een definitieve keuze op en neemt de verbintenissen op in de individuele structuur. Trigger: een keuze wordt definitief. Initiator: Studentkeuzesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
