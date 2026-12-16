# Studentinformatiesysteem (SIS)

Het studentinformatiesysteem is hier de combinatie van het **kernregistratiesysteem (KRS)**, dat de inschrijving en de verbintenis vastlegt, en het **studentvolgsysteem (SVS)**, dat de individuele structuur, de voortgang en de resultaten bijhoudt. Het bezit de verbintenissen, de individuele structuren, de voortgang en de resultaten ([U3](../uitgangspunten.md#u3-resource-eigenaarschap)). Uit de catalogus haalt het twee dingen op, de onderwijsspecificatiestructuur en de resultaatstructuur, en richt daarmee het nominale template in plus de mapping van welke toetsonderdeelresultaten welke leeruitkomsten afdichten.

## Koppelvlak

![Koppelvlak van het studentinformatiesysteem op de hoofdplaat v1.7.2](../src/koppelvlak_sis_krs_svs_view_ihp_v1_7_2.png)

De view toont het koppelvlak van het studentinformatiesysteem op de informatiestromen-hoofdplaat v1.7.2. Het kernregistratiesysteem (KRS) en het studentvolgsysteem (SVS) maken er deel van uit. Het studentvolgsysteem meldt afgeronde onderdelen aan het [studentkeuzesysteem](studentkeuzesysteem.md#koppelvlak).

![Koppelvlakdiensten en endpoints van het koppelvlak](../src/diagrammen/referentie/koppelvlak-van-het-studentinformatiesysteem.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die het studentinformatiesysteem implementeert, met daaronder de endpoints waarmee het die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

## Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](../Koppelvlakdiensten/README.md):

- [aanmeldbaar-onderwijsaanbod-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-afnemer.md)
- [aanmelding-inname-aanbieder](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/aanmelding-inname-aanbieder.md)
- [afleverabonnement-aanbieder](../Koppelvlakdiensten/afleverabonnement-aanbieder.md)
- [afleverabonnement-afnemer](../Koppelvlakdiensten/afleverabonnement-afnemer.md)
- [onderwijsspecificatiestructuur-afnemer](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md)
- [plaatsingsgroep-aanbieder](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/plaatsingsgroep-aanbieder.md)
- [resultaatstructuur-afnemer](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/resultaatstructuur-afnemer.md)
- [verbintenistoestand-aanbieder](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/verbintenistoestand-aanbieder.md)
- [verwerkingsuitkomst-aanbieder](../Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md)

## Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) | Afnemer (SVS) |
| [Resultaatstructuur ophalen](../../Koppelvlakspecificaties/student-instroom/Koppelingen/resultaatstructuur-ophalen.md) | Afnemer (SVS) |
| [Inschrijfbaar aanbod ontsluiten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) | Afnemer (KRS) |
| [Aanmelding aanleveren](../../Koppelvlakspecificaties/student-instroom/Koppelingen/aanmelding-aanleveren.md) | Aanbieder (KRS) |
| [Plaatsingsgroepen ontsluiten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/plaatsingsgroepen-ontsluiten.md) | Aanbieder (KRS) |
| [Opleidingsprogrammaverbintenis ontsluiten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md) | Aanbieder (KRS) |
| [Keuzeverbintenis vastleggen](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/keuzeverbintenis-vastleggen.md) | Afnemer (KRS) |
| [Onderwijseenheidverbintenis doorgeven](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/onderwijseenheidverbintenis-doorgeven.md) | Afnemer (SVS) |
| [Planninggroepen met studenten ontsluiten](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/planninggroepen-met-studenten-ontsluiten.md) | Afnemer (KRS) |
| [Toetsresultaat doorgeven](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/toetsresultaat-doorgeven.md) | Afnemer (SVS) |
| [Nominaal template inrichten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/nominaal-template-inrichten.md) | Aanbieder (SVS) |
| [Examenplanwijziging toetsen](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md) | Aanbieder (SVS) |
