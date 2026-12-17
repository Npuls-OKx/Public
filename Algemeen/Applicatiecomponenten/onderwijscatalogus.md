# Onderwijscatalogus (OC)

De onderwijscatalogus is het distributiepunt voor onderwijsspecificaties: zij neemt ze aan van de curriculum-ontwerptool, legt ze vast en publiceert ze naar de systemen die het onderwijs klaarzetten voor de start van de student. Zij bezit de onderwijsspecificaties ([U3](../uitgangspunten.md#u3-resource-eigenaarschap)), en is daarmee de aanbieder van de koppelingen die specificaties ontsluiten: zij meldt een wijziging en levert de resource ([U4](../uitgangspunten.md#u4-event-notification)).

## Koppelvlak

![Koppelvlak van de onderwijscatalogus op de hoofdplaat v1.7.2](../src/koppelvlak_oc_view_ihp_v1_7_2.png)

De view toont het koppelvlak van de onderwijscatalogus: de optelsom van haar koppelingen op de informatiestromen-hoofdplaat v1.7.2.

![Koppelvlakdiensten en endpoints van het koppelvlak](../src/diagrammen/referentie/koppelvlak-van-de-onderwijscatalogus.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die de catalogus implementeert, met daaronder de endpoints waarmee zij die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

## Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](../Koppelvlakdiensten/README.md):

- [aanmeldbaar-onderwijsaanbod-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-aanbieder.md)
- [afleverabonnement-aanbieder](../Koppelvlakdiensten/afleverabonnement-aanbieder.md)
- [afleverabonnement-afnemer](../Koppelvlakdiensten/afleverabonnement-afnemer.md)
- [keuzeregelset-aanbieder](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/keuzeregelset-aanbieder.md)
- [leermiddelkoppeling-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/leermiddelkoppeling-afnemer.md)
- [onderwijsspecificatie-inname-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md)
- [onderwijsspecificatiestructuur-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md)
- [onderwijsspecificatiestructuur-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [planbaar-onderwijsaanbod-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-afnemer.md)
- [resultaatstructuur-aanbieder](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md)
- [verwerkingsuitkomst-aanbieder](../Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md)
- [verwerkingsuitkomst-afnemer](../Koppelvlakdiensten/verwerkingsuitkomst-afnemer.md)

## Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) | Aanbieder |
| [Specificatiestatus volgen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatiestatus-volgen.md) | Aanbieder |
| [Resultaatstructuur ophalen](../../Koppelvlakspecificaties/student-instroom/Koppelingen/resultaatstructuur-ophalen.md) | Aanbieder |
| [Specificatie aanpassen op verzoek](../../Koppelvlakspecificaties/bijsturen/Koppelingen/specificatie-aanpassen-op-verzoek.md) | Aanbieder |
| [Keuzeaanbod ontsluiten](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/keuzeaanbod-ontsluiten.md) | Aanbieder |
| [Inschrijfbaar aanbod ontsluiten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) | Aanbieder |
| [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) | Aanbieder |
| [Onderwijsontwerp ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md) | Afnemer |
| [Opleidingsaanbod aanmaken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md) | Afnemer |
| [Opleidingsaanbod herplannen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/opleidingsaanbod-herplannen.md) | Afnemer |
| [Late wijziging toetsen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/late-wijziging-toetsen.md) | Afnemer |
| [Planningselementen ontsluiten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/planningselementen-ontsluiten.md) | Afnemer |
| [Leeromgeving inrichten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | Afnemer |
| [Leeromgeving bijwerken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md) | Afnemer |
| [Nominaal template inrichten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/nominaal-template-inrichten.md) | Afnemer |
| [Examenplanwijziging toetsen](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md) | Afnemer |
