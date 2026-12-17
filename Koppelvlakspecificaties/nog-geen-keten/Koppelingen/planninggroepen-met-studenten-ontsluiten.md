# Planninggroepen met studenten ontsluiten

Het kernregistratiesysteem kent de planninggroepen met de studenten die erin zijn geplaatst.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Afnemer | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Richting | Eén richting, van roostersysteem naar studentinformatiesysteem (KRS): het roostersysteem is de bron van de plaatsing in planninggroepen; het kernregistratiesysteem neemt haar alleen over. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-planninggroepen-met-studenten-ontsluiten` |

![Planninggroepen met studenten ontsluiten op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/planninggroepen-met-studenten-ontsluiten.png)

## Planninggroepen met studenten melden

Doel: het kernregistratiesysteem haalt een planninggroep op wanneer de plaatsing van studenten erin wijzigt. Trigger: de plaatsing van studenten in een planninggroep wijzigt. Initiator: Roostersysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
