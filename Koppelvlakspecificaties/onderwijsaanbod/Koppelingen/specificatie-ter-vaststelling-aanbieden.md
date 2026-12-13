# Specificatie ter vaststelling aanbieden

Een in de curriculum-ontwerptool uitgewerkte meerjarige nominale route wordt in de onderwijscatalogus vastgesteld als onderwijsspecificatie, en de curriculum-ontwerptool krijgt de bevestiging of de afkeuring terug.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afnemer | [Curriculum-ontwerptool](../../../Algemeen/Applicatiecomponenten/curriculum-ontwerptool.md) |
| Afgeleid van | *Nominale route meerjaar uitwerking*, applicatiedienst van de curriculum-ontwerptool |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-specificatie-ter-vaststelling-aanbieden` |

![Specificatie ter vaststelling aanbieden op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/specificatie-ter-vaststelling-aanbieden.png)

De uitwerking op berichtniveau, met de toetsen, de foutcodes en de voorbeeldpayloads, staat in [IS-OA-01 Ontwerp naar de catalogus](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-01.md).

## Specificatie aanleveren

Doel: een ontwerp vastleggen als onderwijsspecificatie met een eigen identiteit en versie. Trigger: een ontwerp is gereed voor vaststelling. Initiator: Curriculum-ontwerptool.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Asynchronous Request-Reply](../../../Algemeen/Interactiepatronen/asynchronous-request-reply.md) | [onderwijsspecificatie-inname-aanbieder](../Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md), [onderwijsspecificatie-inname-afnemer](../Koppelvlakdiensten/onderwijsspecificatie-inname-afnemer.md), [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), [verwerkingsuitkomst-afnemer](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md) |

Endpoints:

- [`POST /onderwijsspecificaties` en `POST /examenplanspecificaties`](../Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md)
- [webhook `verwerkingsuitkomst`](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md), met [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) als lading
- [`GET /leveringen/{leveringId}` (optioneel)](../Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md)

De endpoints volgen de uitwerking en zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Specificatie aanleveren: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/specificatie-aanleveren.png)
