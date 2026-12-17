# Curriculum-ontwerptool (CO)

De curriculum-ontwerptool is waar onderwijsspecificaties ontstaan: ontwerpers werken er het curriculum uit en leveren het resultaat aan de onderwijscatalogus, die het vanaf daar distribueert. Zij staat daarmee aan het begin van de keten die dit pakket beschrijft.

Hoe de curriculum-ontwerptool en de catalogus zich tot elkaar verhouden is wel als besluit vastgelegd: de catalogus synchroniseert de aangeleverde specificatie en kan die federatief overnemen ([ADR 0020](../../Referentiemateriaal/adr/0020-happy-flow-curriculumontwerp-onderwijscatalogus.md), [ADR 0040](../../Referentiemateriaal/adr/0040-wijzigingen-specificaties-via-publish-subscribe.md), [ADR 0041](../../Referentiemateriaal/adr/0041-federatie-adopteren-of-klonen.md)).

## Koppelvlak

![Koppelvlakdiensten en endpoints van het koppelvlak](../src/diagrammen/referentie/koppelvlak-van-de-curriculum-ontwerptool.png)

Het koppelvlak van de curriculum-ontwerptool is de optelsom van haar koppelingen. De plaat toont die optelsom van binnen: elke koppelvlakdienst die de curriculum-ontwerptool implementeert, met daaronder de endpoints waarmee zij die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

## Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](../Koppelvlakdiensten/README.md):

- [afleverabonnement-aanbieder](../Koppelvlakdiensten/afleverabonnement-aanbieder.md)
- [afleverabonnement-afnemer](../Koppelvlakdiensten/afleverabonnement-afnemer.md)
- [onderwijsspecificatie-inname-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatie-inname-afnemer.md)
- [onderwijsspecificatiestructuur-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md)
- [resultaatstructuur-aanbieder](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md)
- [verwerkingsuitkomst-afnemer](../Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

## Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsontwerp ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md) | Aanbieder |
| [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) | Afnemer |
