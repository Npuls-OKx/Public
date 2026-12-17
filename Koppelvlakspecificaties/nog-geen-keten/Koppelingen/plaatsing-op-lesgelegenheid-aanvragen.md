# Plaatsing op lesgelegenheid aanvragen

Een student wordt op een geroosterde lesgelegenheid geplaatst; het studentkeuzesysteem krijgt de verbintenis met de planninggroep terug.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](../../../Algemeen/Applicatiecomponenten/roostersysteem.md) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md) |
| Richting | Twee richtingen: het studentkeuzesysteem levert het plaatsingsverzoek aan, het roostersysteem meldt de verbintenis met de planninggroep terug. |
| Afgeleid van | *Verwerken van definitieve keuzes*, applicatiedienst van het studentkeuzesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-plaatsing-op-lesgelegenheid-aanvragen` |

![Plaatsing op lesgelegenheid aanvragen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/plaatsing-op-lesgelegenheid-aanvragen.png)

## Plaatsing aanvragen

Doel: de keuze van een student voor een lesgelegenheid omzetten in een plaatsing in een planninggroep. Trigger: een student kiest definitief een lesgelegenheid. Initiator: Studentkeuzesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | Nog niet belegd | Nog niet belegd |

Endpoints: nog niet vastgelegd.
