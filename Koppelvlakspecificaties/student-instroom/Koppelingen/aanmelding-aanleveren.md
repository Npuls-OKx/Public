# Aanmelding aanleveren

Een aanmelding die bij de Voorziening Centraal Aanmelden is gedaan, komt de instelling binnen in het kernregistratiesysteem, en de voorziening krijgt terug wat de instelling ermee deed.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Afnemer | Voorziening Centraal Aanmelden (CAMBO) |
| Richting | Twee richtingen: de voorziening levert de aanmelding aan, het kernregistratiesysteem meldt de uitkomst terug. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-aanmelding-aanleveren` |

![Aanmelding aanleveren op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/aanmelding-aanleveren.png)

## Aanmelding aanbieden

Doel: een aanmelding vastleggen bij de instelling, met een eigen identiteit, en de voorziening laten weten wat ermee gebeurde. Trigger: een aspirant-student meldt zich bij de voorziening aan op een opleidingsprogramma-aanbod. Initiator: Voorziening Centraal Aanmelden.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [aanmelding-inname-aanbieder](../Koppelvlakdiensten/aanmelding-inname-aanbieder.md), [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md) | [aanmelding-inname-afnemer](../Koppelvlakdiensten/aanmelding-inname-afnemer.md), [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [`POST /aanmeldingen`](../Koppelvlakdiensten/aanmelding-inname-aanbieder.md)
- [webhook `aanmelding-verwerkt`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), met de toestand van de aanmelding en de verbintenissen die zijn ontstaan, of de reden van afwijzing
- [`GET /aanmeldingen/{id}` (optioneel)](../Koppelvlakdiensten/aanmelding-inname-aanbieder.md)

Het oordeel volgt asynchroon, zodat de voorziening niet hoeft te wachten op een intake die dagen kan duren. De aanmelding wordt binnen het kernregistratiesysteem een inschrijving; dat is een toestandswijziging in dat component en geen koppeling. Hoe een student zich bij de voorziening meldt en wat de intake doet, valt buiten deze koppeling.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Aanmelding aanbieden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/aanmelding-aanbieden.png)
