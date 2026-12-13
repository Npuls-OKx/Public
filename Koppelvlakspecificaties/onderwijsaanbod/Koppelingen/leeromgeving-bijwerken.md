# Leeromgeving bijwerken

Het leermanagementsysteem laat een bestaande inrichting volgen op een nieuwe specificatieversie en meldt de uitkomst terug aan de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afgeleid van | Geen: het leermanagementsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | `1.0` |
| Vereist | [Onderwijsspecificatie ophalen](onderwijsspecificatie-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-leeromgeving-bijwerken` |

![Leeromgeving bijwerken op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/leeromgeving-bijwerken.png)

De uitwerking op berichtniveau staat in [IS-OA-07 Specificaties naar het leermanagementsysteem](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-07.md).

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0031](../../../Referentiemateriaal/requirementsboom/stories.md#story-0031) | [Inrichting bijwerken na wijziging](#inrichting-bijwerken-na-wijziging) |

## Inrichting bijwerken na wijziging

Doel: een bestaande inrichting laten volgen op een nieuwe specificatieversie, met delta of volledige structuur als keuze voor het leermanagementsysteem. Trigger: de melding [Specificatiewijziging](onderwijsspecificatie-ophalen.md#specificatiewijziging-melden) voor een specificatie waarop het leermanagementsysteem is ingericht. Initiator: Leermanagementsysteem.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

![Inrichting bijwerken na wijziging: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/inrichting-bijwerken-na-wijziging.png)
