# Late wijziging toetsen

Een specificatiewijziging na een afgeronde planning komt alleen in de planning terecht als het planningssysteem haar accepteert; de uitkomst gaat terug naar de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van planningssysteem naar onderwijscatalogus: alleen de uitkomst van de toets gaat over deze koppeling. De wijziging waarop zij antwoordt, komt binnen via [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md). |
| Afgeleid van | *(Meer)jaar capaciteitsplanning*, applicatiedienst van het planningssysteem |
| Versie | `0.1` |
| Vereist | [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-late-wijziging-toetsen` |

![Late wijziging toetsen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/late-wijziging-toetsen.png)

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0002](../../../Referentiemateriaal/requirementsboom/stories.md#story-0002) | [Acceptatietoets bij late wijziging](#acceptatietoets-bij-late-wijziging) |

## Acceptatietoets bij late wijziging

Doel: een afgeronde planning beschermen tegen een wijziging die er ongecontroleerd doorheen breekt. Trigger: de melding [Specificatiewijziging](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md#specificatiewijziging-melden) terwijl de planning al is afgerond. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

![Acceptatietoets bij late wijziging: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/acceptatietoets-bij-late-wijziging.png)
