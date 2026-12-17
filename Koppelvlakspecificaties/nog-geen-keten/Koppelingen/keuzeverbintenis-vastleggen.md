# Keuzeverbintenis vastleggen

Het kernregistratiesysteem legt de opleidingsprogrammaverbintenis vast die uit een definitieve keuze volgt, van het type keuzedeel of credential.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Afnemer | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Richting | Eén richting, van studentkeuzesysteem naar studentinformatiesysteem (KRS): het kernregistratiesysteem legt de verbintenis vast op grond van de keuze en meldt er niets op terug. |
| Afgeleid van | *Verwerken van definitieve keuzes*, applicatiedienst van het studentkeuzesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-keuzeverbintenis-vastleggen` |

![Keuzeverbintenis vastleggen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/keuzeverbintenis-vastleggen.png)

## Definitieve keuze melden

Doel: het kernregistratiesysteem haalt een definitieve keuze op en legt de verbintenis vast. Trigger: een keuze wordt definitief. Initiator: Studentkeuzesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
