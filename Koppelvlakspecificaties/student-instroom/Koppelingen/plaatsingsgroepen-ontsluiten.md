# Plaatsingsgroepen ontsluiten

Het planningssysteem kent de plaatsingsgroepen met hun studenten, zodat het plant op de werkelijke aantallen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Afnemer | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Richting | Eén richting, van studentinformatiesysteem (KRS) naar planningssysteem: het kernregistratiesysteem is de bron van de plaatsing; het planningssysteem neemt haar alleen over. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-plaatsingsgroepen-ontsluiten` |

![Plaatsingsgroepen ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/plaatsingsgroepen-ontsluiten.png)

## Plaatsingsgroepen melden

Doel: het planningssysteem kent de aantallen voordat het leergelegenheden belegt, en ziet een verschuiving op tijd zonder te blijven opvragen. Trigger: inschrijvingen leiden tot een nieuwe of gewijzigde plaatsingsgroep. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [plaatsingsgroep-aanbieder](../Koppelvlakdiensten/plaatsingsgroep-aanbieder.md) | [plaatsingsgroep-afnemer](../Koppelvlakdiensten/plaatsingsgroep-afnemer.md) |

Endpoints:

- [webhook `plaatsingsgroep-gewijzigd`](../Koppelvlakdiensten/plaatsingsgroep-afnemer.md)
- [`GET /plaatsingsgroepen`](../Koppelvlakdiensten/plaatsingsgroep-aanbieder.md)

De groep is de eenheid, niet de student. Deze koppeling draagt de plaatsing: wie er in welke groep zit. De capaciteit en de groepen bij een leergelegenheid komen van de planningszijde zelf.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Plaatsingsgroepen melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/plaatsingsgroepen-melden.png)
