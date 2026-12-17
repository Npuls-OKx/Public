# Opleidingsprogrammaverbintenis ontsluiten

Het studentkeuzesysteem en het leermanagementsysteem kennen de student, zijn bekostigde verbintenissen en de plaatsingsgroep waarin hij is geplaatst.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md), [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Richting | Eén richting, van studentinformatiesysteem (KRS) naar de afnemers: het kernregistratiesysteem is de bron van de bekostigde verbintenissen en van de plaatsing; de afnemers werken er alleen hun eigen beeld mee bij. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-opleidingsprogrammaverbintenis-ontsluiten` |

![Opleidingsprogrammaverbintenis ontsluiten op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/opleidingsprogrammaverbintenis-ontsluiten.png)

Het kernregistratiesysteem levert alleen de bekostigde verbintenissen: op de opleiding, op het opleidingsprogramma, en op de onderwijseenheid voor een ingeschreven keuzedeel. Elk ander component houdt zijn eigen verbintenissen. Het studentkeuzesysteem legt een student pas een keuze voor als zijn verbintenis op `ingeschreven` staat. Het leermanagementsysteem richt met deze verbintenissen de deelnemers van zijn onderdelen in; de persoonsgegevens zelf komen uit het identiteitsbeheer en gaan niet over deze koppeling.

## Verbintenistoestand melden

Doel: de afnemers kennen de verbintenissen per aanbod en werken hun beeld bij wanneer een toestand wijzigt. Trigger: een bekostigde verbintenis ontstaat of wisselt van toestand. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [verbintenistoestand-aanbieder](../Koppelvlakdiensten/verbintenistoestand-aanbieder.md) | [verbintenistoestand-afnemer](../Koppelvlakdiensten/verbintenistoestand-afnemer.md) |

Endpoints:

- [webhook `verbintenistoestand-gewijzigd`](../Koppelvlakdiensten/verbintenistoestand-afnemer.md)
- [`GET /verbintenissen`](../Koppelvlakdiensten/verbintenistoestand-aanbieder.md)

De afnemer haalt de verbintenissen eerst op, zodat hij een beeld heeft voordat er een overgang te melden valt. Daarna haalt hij op elke melding op wat er sinds dat moment verschoof.

![Verbintenistoestand melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/verbintenistoestand-melden.png)

## Plaatsingsgroep bij de verbintenis melden

Doel: de afnemers kennen de plaatsingsgroep van de student, en zien een verschuiving in de indeling. Trigger: de indeling in een plaatsingsgroep wijzigt. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [plaatsingsgroep-aanbieder](../Koppelvlakdiensten/plaatsingsgroep-aanbieder.md) | [plaatsingsgroep-afnemer](../Koppelvlakdiensten/plaatsingsgroep-afnemer.md) |

Endpoints:

- [webhook `plaatsingsgroep-gewijzigd`](../Koppelvlakdiensten/plaatsingsgroep-afnemer.md)
- [`GET /plaatsingsgroepen`](../Koppelvlakdiensten/plaatsingsgroep-aanbieder.md)

Dezelfde dienst, met hetzelfde pad en dezelfde melding, bedient het planningssysteem in [Plaatsingsgroepen ontsluiten](plaatsingsgroepen-ontsluiten.md).

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Plaatsingsgroep bij de verbintenis melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/plaatsingsgroep-bij-de-verbintenis-melden.png)
