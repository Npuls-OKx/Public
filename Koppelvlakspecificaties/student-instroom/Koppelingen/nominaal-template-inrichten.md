# Nominaal template inrichten

Het studentinformatiesysteem richt met een gepubliceerde specificatie en resultaatstructuur het nominale template in, en meldt de uitkomst terug aan de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (SVS) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van studentinformatiesysteem (SVS) naar onderwijscatalogus: alleen de uitkomst van de inrichting gaat over deze koppeling. De specificatie en de resultaatstructuur waarop zij volgt, komen binnen via [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) en [Resultaatstructuur ophalen](resultaatstructuur-ophalen.md). |
| Afgeleid van | Geen: het studentvolgsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | `0.1` |
| Vereist | [Onderwijsspecificatie ophalen](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md), [Resultaatstructuur ophalen](resultaatstructuur-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-nominaal-template-inrichten` |

![Nominaal template inrichten op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/nominaal-template-inrichten.png)

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0022](../../../Referentiemateriaal/requirementsboom/stories.md#story-0022) | [Nominaal template en resultaatstructuur inrichten](#nominaal-template-en-resultaatstructuur-inrichten) |
| [story-0023](../../../Referentiemateriaal/requirementsboom/stories.md#story-0023) | [Nominaal template en resultaatstructuur inrichten](#nominaal-template-en-resultaatstructuur-inrichten) |

## Nominaal template en resultaatstructuur inrichten

Doel: een gepubliceerde specificatie en examenplanspecificatie omzetten in een ingericht nominaal template en resultaatstructuur bij het studentinformatiesysteem. Trigger: de meldingen [Specificatie beschikbaar](../../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md#specificatie-beschikbaar-melden) en [Resultaatstructuur beschikbaar](resultaatstructuur-ophalen.md#resultaatstructuur-beschikbaar-melden), en het ophalen van beide. Initiator: Studentinformatiesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

![Nominaal template en resultaatstructuur inrichten: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/nominaal-template-en-resultaatstructuur-inrichten.png)
