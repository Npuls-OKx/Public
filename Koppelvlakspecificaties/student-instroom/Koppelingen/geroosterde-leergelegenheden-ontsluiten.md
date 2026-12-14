# Geroosterde leergelegenheden ontsluiten

Het studentkeuzesysteem kent de geroosterde leergelegenheden met hun details en capaciteit, zodat een student op lesgelegenheid kan kiezen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Eén richting, van roostersysteem naar studentkeuzesysteem: het roostersysteem is de bron van het rooster; het studentkeuzesysteem neemt het alleen over. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-geroosterde-leergelegenheden-ontsluiten` |

![Geroosterde leergelegenheden ontsluiten op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/geroosterde-leergelegenheden-ontsluiten.png)

## Geroosterde leergelegenheden melden

Doel: het studentkeuzesysteem haalt het rooster van een periode op zodra het bekend is of wijzigt. Trigger: het rooster voor een periode is bekend of wijzigt. Initiator: Roostersysteem.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [geroosterd-onderwijsaanbod-aanbieder](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md), [geroosterd-onderwijsaanbod-afnemer](../Koppelvlakdiensten/geroosterd-onderwijsaanbod-afnemer.md) |

Endpoints: nog niet vastgelegd.
