# Leermanagementsysteem (LMS)

Het leermanagementsysteem is de online leeromgeving waarin de student het onderwijs volgt. Het neemt de onderwijsspecificatiestructuur van de catalogus over, inclusief de inhoudsvelden van de leeruitkomsten die het aan de student toont, en richt daarmee de leeromgeving in. Het bezit de leermiddelkoppeling, de koppeling tussen leermiddelgroepen en specificatie ([U3](../uitgangspunten.md#u3-resource-eigenaarschap)), en meldt die terug aan de catalogus. Kiesbaarheid is niet zijn domein: in [Onderwijsspecificatie ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) laat het de regelsets liggen ([gebruiksprofielen](../../Informatie-en-gegevensmodellen/gebruiksprofielen.md)).

## Koppelvlak

![Koppelvlak van het leermanagementsysteem op de hoofdplaat v1.7.2](../src/koppelvlak_lms_view_ihp_v1_7_2.png)

De view toont het koppelvlak van het leermanagementsysteem: de optelsom van zijn koppelingen op de informatiestromen-hoofdplaat v1.7.2.

![Koppelvlakdiensten en endpoints van het koppelvlak](../src/diagrammen/referentie/koppelvlak-van-het-leermanagementsysteem.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die het leermanagementsysteem implementeert, met daaronder de endpoints waarmee het die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

## Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](../Koppelvlakdiensten/README.md):

- [afleverabonnement-aanbieder](../Koppelvlakdiensten/afleverabonnement-aanbieder.md)
- [afleverabonnement-afnemer](../Koppelvlakdiensten/afleverabonnement-afnemer.md)
- [leermiddelkoppeling-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/leermiddelkoppeling-aanbieder.md)
- [onderwijsspecificatiestructuur-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [plaatsingsgroep-afnemer](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/plaatsingsgroep-afnemer.md)
- [verbintenistoestand-afnemer](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/verbintenistoestand-afnemer.md)
- [verwerkingsuitkomst-aanbieder](../Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md)

## Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) | Afnemer |
| [Specificatiestatus volgen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatiestatus-volgen.md) | Afnemer |
| [Opleidingsprogrammaverbintenis ontsluiten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md) | Afnemer |
| [Verbintenis en planninggroep doorgeven](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/verbintenis-en-planninggroep-doorgeven.md) | Afnemer |
| [Leeromgeving inrichten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | Aanbieder |
| [Leeromgeving bijwerken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md) | Aanbieder |
| [Toetsresultaat doorgeven](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/toetsresultaat-doorgeven.md) | Aanbieder |
