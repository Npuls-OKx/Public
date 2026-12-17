# Toetsresultaat doorgeven

Het studentvolgsysteem ontvangt het resultaat dat een student op een toetsgelegenheid behaalde, zodat het voortgang en behaalde leeruitkomsten kan bijhouden.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Afnemer | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (SVS) |
| Richting | Eén richting, van leermanagementsysteem naar studentinformatiesysteem (SVS): het leermanagementsysteem is de bron van het vastgestelde resultaat; het studentvolgsysteem neemt het alleen over. |
| Afgeleid van | Geen: het leermanagementsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-toetsresultaat-doorgeven` |

![Toetsresultaat doorgeven op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/toetsresultaat-doorgeven.png)

## Toetsresultaat melden

Doel: het studentvolgsysteem haalt een vastgesteld resultaat op een toetsgelegenheidverbintenis op. Trigger: een resultaat op een toetsgelegenheidverbintenis wordt vastgesteld. Initiator: Leermanagementsysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
