# Geroosterde leergelegenheden ontsluiten

Het studentkeuzesysteem kent het vastgestelde rooster met lokaal en docent, en de verbintenissen van de studenten op de geroosterde gelegenheden, zodat het de student kan laten zien waar hij wanneer wordt verwacht.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Eén richting, van roostersysteem naar studentkeuzesysteem: het roostersysteem is de bron van het rooster en van de verbintenissen daarop; het studentkeuzesysteem neemt ze alleen over. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-geroosterde-leergelegenheden-ontsluiten` |

![Geroosterde leergelegenheden ontsluiten op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/geroosterde-leergelegenheden-ontsluiten.png)

De verbintenis op een gelegenheid ontstaat pas als die gelegenheid een plaats en een tijd heeft. Zij landt in het studentkeuzesysteem en niet in het kernregistratiesysteem: elk component houdt zijn eigen verbintenissen, en het kernregistratiesysteem alleen de bekostigde.

## Geroosterde leergelegenheden melden

Doel: het studentkeuzesysteem haalt het rooster van een periode op zodra het vaststaat. Trigger: het rooster voor een periode is vastgesteld of wijzigt. Initiator: Roostersysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [geroosterd-onderwijsaanbod-aanbieder](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md) | [geroosterd-onderwijsaanbod-afnemer](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-afnemer.md) |

Endpoints:

- [webhook `rooster-vastgesteld`](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-afnemer.md)
- [`GET /geroosterd-aanbod` en `GET /geroosterd-aanbod/{id}`](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md)

De melding draagt een verwijzing en geen structuur, zodat een rooster dat een hele periode beslaat over het opvraagkanaal gaat.

![Geroosterde leergelegenheden melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/geroosterde-leergelegenheden-melden.png)

## Geroosterde verbintenissen melden

Doel: het studentkeuzesysteem kent de verbintenissen van de studenten op de geroosterde gelegenheden. Trigger: de verbintenissen op de gelegenheden van een periode staan klaar. Initiator: Roostersysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [verbintenistoestand-aanbieder](../Koppelvlakdiensten/verbintenistoestand-aanbieder.md) | [verbintenistoestand-afnemer](../Koppelvlakdiensten/verbintenistoestand-afnemer.md) |

Endpoints:

- [webhook `verbintenis-geroosterd`](../Koppelvlakdiensten/verbintenistoestand-afnemer.md)
- [`GET /verbintenissen`](../Koppelvlakdiensten/verbintenistoestand-aanbieder.md), bij het roostersysteem

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Geroosterde verbintenissen melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/geroosterde-verbintenissen-melden.png)
