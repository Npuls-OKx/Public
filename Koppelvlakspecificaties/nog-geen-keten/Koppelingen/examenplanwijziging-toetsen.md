# Examenplanwijziging toetsen

Een examenplanwijziging raakt lopende verbintenissen alleen als het studentinformatiesysteem haar accepteert; de uitkomst gaat terug naar de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (SVS) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Richting | Eén richting, van studentinformatiesysteem (SVS) naar onderwijscatalogus: alleen de uitkomst van de toets gaat over deze koppeling. De wijziging waarop zij antwoordt, komt binnen via [Resultaatstructuur ophalen](../../student-instroom/Koppelingen/resultaatstructuur-ophalen.md). |
| Afgeleid van | Geen: het studentvolgsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | `0.1` |
| Vereist | [Resultaatstructuur ophalen](../../student-instroom/Koppelingen/resultaatstructuur-ophalen.md), [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-examenplanwijziging-toetsen` |

![Examenplanwijziging toetsen op de hoofdplaat, met de aanbieder en de afnemer](../../../Algemeen/src/diagrammen/hoofdplaat/examenplanwijziging-toetsen.png)

## Stories

| Story | Ingevuld door |
|---|---|
| [story-0020](../../../Referentiemateriaal/requirementsboom/stories.md#story-0020) | [Acceptatietoets bij wijziging examenplan](#acceptatietoets-bij-wijziging-examenplan) |

## Acceptatietoets bij wijziging examenplan

Doel: lopende verbintenissen beschermen tegen een examenplanwijziging die er ongecontroleerd doorheen breekt. Trigger: de melding [Examenplanwijziging](../../student-instroom/Koppelingen/resultaatstructuur-ophalen.md#examenplanwijziging-melden) terwijl er al verbintenissen lopen. Initiator: Studentinformatiesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

![Acceptatietoets bij wijziging examenplan: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/acceptatietoets-bij-wijziging-examenplan.png)
