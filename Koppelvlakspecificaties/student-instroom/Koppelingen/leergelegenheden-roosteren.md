# Leergelegenheden roosteren

Het roostersysteem plaatst de geplande leergelegenheden in tijd en ruimte en meldt het rooster terug aan het planningssysteem.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Afnemer | [Planningssysteem](../../../Algemeen/Applicatiecomponenten/planningssysteem.md) |
| Richting | Twee richtingen: het planningssysteem levert de te roosteren leergelegenheden aan, het roostersysteem meldt het rooster terug. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-leergelegenheden-roosteren` |

![Leergelegenheden roosteren op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/leergelegenheden-roosteren.png)

## Roosteren aanvragen

Doel: geplande leergelegenheden een plek in tijd en ruimte geven, met lesgelegenheid, lokaal en docent als uitkomst. Trigger: het planningssysteem stelt de leergelegenheden voor een periode vast. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [roosteropdracht-inname-aanbieder](../Koppelvlakdiensten/roosteropdracht-inname-aanbieder.md), [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [roosteropdracht-inname-afnemer](../Koppelvlakdiensten/roosteropdracht-inname-afnemer.md), [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [`POST /roosteropdrachten`](../Koppelvlakdiensten/roosteropdracht-inname-aanbieder.md)
- [webhook `roosteropdracht-verwerkt`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), met [scheduling-result.json](../../../Informatie-en-gegevensmodellen/schemas/scheduling-result.json) als lading
- [`GET /roosteropdrachten/{id}` (optioneel)](../Koppelvlakdiensten/roosteropdracht-inname-aanbieder.md)

Het planningssysteem geeft door wat geroosterd moet worden; het roostersysteem bepaalt wanneer en waar. De opdracht draagt de groepen die de leergelegenheden afnemen, elk met haar soort: plaatsingsgroep, planningsgroep of lesgroep. Roosteren is mensenwerk dat dagen kan duren, dus volgt de uitkomst asynchroon. De leergelegenheden komen uit het geplande aanbod van de keten [onderwijsaanbod](../../onderwijsaanbod/README.md), de plaatsingsgroepen uit [Plaatsingsgroepen ontsluiten](plaatsingsgroepen-ontsluiten.md). Wat de student van het rooster ziet, gaat met [Geroosterde leergelegenheden ontsluiten](geroosterde-leergelegenheden-ontsluiten.md) naar het studentkeuzesysteem.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Roosteren aanvragen: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/roosteren-aanvragen.png)
