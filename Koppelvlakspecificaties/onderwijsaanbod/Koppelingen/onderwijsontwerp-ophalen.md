# Onderwijsontwerp ophalen

De onderwijscatalogus neemt de uitvoeringskenmerken van een ontwerp over uit de curriculum-ontwerptool: onderwijsvorm, ruimtetype, expertiseprofielen, leermiddelen, verdeling van de studiebelasting en toetsvorm. De curriculum-ontwerptool meldt dat het ontwerp gereed is, en de catalogus haalt het op.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Curriculum-ontwerptool](../../../Algemeen/Applicatiecomponenten/curriculum-ontwerptool.md) |
| Afnemer | [Onderwijscatalogus](../../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) |
| Afgeleid van | *Nominale route meerjaar uitwerking*, applicatiedienst van de curriculum-ontwerptool |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md) |
| OEAPI-profiel | `okx-onderwijsontwerp-ophalen` |

![Onderwijsontwerp ophalen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/onderwijsontwerp-ophalen.png)

De uitwerking op berichtniveau, met de voorbeeldpayloads, staat in [IS-OA-02 Onderwijsontwerp naar de catalogus](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-02.md).

## Ontwerp gereed melden

Doel: de onderwijscatalogus haalt de uitvoeringskenmerken op die bij een specificatie horen, zodra het ontwerp daarvan gereed is. Trigger: het ontwerp van een specificatie is gereed in de curriculum-ontwerptool. Initiator: Curriculum-ontwerptool.

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Event Notification](../../../Algemeen/Interactiepatronen/event-notification.md) | [onderwijsspecificatiestructuur-aanbieder](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md), [onderwijsspecificatiestructuur-afnemer](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md), [resultaatstructuur-aanbieder](../../student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md) |

Endpoints:

- [webhook `ontwerp-gereed`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [`GET /onderwijsspecificaties/{id}` of `GET /onderwijsspecificaties/{id}/delta`](../Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md), met de overlay [education-design.json](../../../Informatie-en-gegevensmodellen/schemas/education-design.json)
- [`GET /examenplanspecificaties/{id}`](../../student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md), met dezelfde overlay

De endpoints volgen de uitwerking en zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Ontwerp gereed melden: volgorde van de interacties](../../../Algemeen/src/diagrammen/koppelingen/ontwerp-gereed-melden.png)
