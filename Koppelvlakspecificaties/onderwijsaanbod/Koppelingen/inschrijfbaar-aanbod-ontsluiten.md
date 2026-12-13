# Inschrijfbaar aanbod ontsluiten

Het kernregistratiesysteem en de externe aanmeldkanalen kennen het opleidingsprogramma-aanbod waarvoor een student zich kan aanmelden en inschrijven.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afnemer | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS), EduHub, Voorziening Centraal Aanmelden (CAMBO) |
| Afgeleid van | *Onderwijsspecificatie uitwerking*, applicatiedienst van de onderwijscatalogus |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-inschrijfbaar-aanbod-ontsluiten` |

![Inschrijfbaar aanbod ontsluiten op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/inschrijfbaar-aanbod-ontsluiten.png)

De uitwerking op berichtniveau, met de voorbeeldpayloads, staat in [IS-OA-05 Aanmeldbaar aanbod naar de kernregistratie](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-05.md) en [IS-OA-06 Aanmeldbaar aanbod naar centraal aanmelden](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-06.md).

## Inschrijfbaar aanbod melden

Doel: afnemers horen dat er opleidingsprogramma-aanbod is waarvoor aanmelding openstaat, en halen het op. Trigger: opleidingsprogramma-aanbod wordt voor aanmelding opengesteld. Initiator: Onderwijscatalogus.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [aanmeldbaar-onderwijsaanbod-aanbieder](../Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-aanbieder.md), [aanmeldbaar-onderwijsaanbod-afnemer](../Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-afnemer.md) |

Endpoints:

- [webhook `aanbod-aanmeldbaar`](../Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-afnemer.md)
- [`GET /aanmeldbaar-aanbod/{id}` of `GET /aanmeldbaar-aanbod/{id}/delta`](../Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-aanbieder.md)

De endpoints volgen de uitwerking en zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Inschrijfbaar aanbod melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/inschrijfbaar-aanbod-melden.png)
