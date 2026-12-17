# Keuzeaanbod ontsluiten

Het studentkeuzesysteem kent het onderwijsprogramma-aanbod waaruit een student kan kiezen, met de regelsets die de keuzeruimte begrenzen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Eén richting, van onderwijscatalogus naar studentkeuzesysteem: de onderwijscatalogus is de bron van het keuzeaanbod en de regelsets; het studentkeuzesysteem neemt ze alleen over. |
| Afgeleid van | *Onderwijsspecificatie uitwerking*, applicatiedienst van de onderwijscatalogus |
| Versie | — |
| Vereist | [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-keuzeaanbod-ontsluiten` |

![Keuzeaanbod ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/keuzeaanbod-ontsluiten.png)

## Keuzeregelset melden

Doel: het studentkeuzesysteem haalt de regelset op die de keuzeruimte binnen een specificatie begrenst. Trigger: een regelset wordt vastgesteld of gewijzigd. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [keuzeregelset-aanbieder](../Koppelvlakdiensten/keuzeregelset-aanbieder.md) | [keuzeregelset-afnemer](../Koppelvlakdiensten/keuzeregelset-afnemer.md) |

Endpoints: nog niet vastgelegd.
