# Interactieketen onderwijsaanbod

Deze specificatie beschrijft hoe een instelling haar onderwijsaanbod ontwerpt, plant en ontsluit. De keten begint bij het ontwerp in de curriculum-ontwerptool. Zij eindigt bij aanbod waarop een student zich kan aanmelden, en bij een leeromgeving die op de opleiding is ingericht. Een leverancier leest hier welke koppelingen een product voor deze keten nodig heeft.

De keten heeft een eigen versie en komt los van de andere ketens uit. De aanmelding zelf en alles daarna vallen erbuiten: die staan in de keten [student-instroom](../student-instroom/README.md). Wat voor elke keten geldt, staat in de [uitgangspunten](../../Algemeen/uitgangspunten.md), de [auth-standaard](../../Algemeen/auth-standaard.md) en de [interactiepatronen](../../Algemeen/Interactiepatronen/README.md).

## Stromen

Een stroom is informatie die van het ene systeem naar het andere gaat. Elke stroom draagt een vast nummer, zodat een instelling kan aanwijzen wat zij uitvraagt. Het nummer blijft staan als de naam verandert. Een stroom wordt gerealiseerd door een of meer koppelingen. Het nummer verwijst naar de uitwerking van de stroom op berichtniveau, met de voorbeeldpayloads.

| Nr | Stroom | Van | Naar | Koppelingen |
|---|---|---|---|---|
| [IS-OA-01](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-01.md) | Ontwerp naar de catalogus | Curriculum-ontwerptool | Onderwijscatalogus | [Specificatie ter vaststelling aanbieden](Koppelingen/specificatie-ter-vaststelling-aanbieden.md) |
| [IS-OA-02](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-02.md) | Onderwijsontwerp naar de catalogus | Curriculum-ontwerptool | Onderwijscatalogus | [Onderwijsontwerp ophalen](Koppelingen/onderwijsontwerp-ophalen.md) |
| [IS-OA-03](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-03.md) | Verzoek om aanbod naar planning | Onderwijscatalogus | Planningssysteem | [Onderwijsspecificatie ophalen](Koppelingen/onderwijsspecificatie-ophalen.md), [Specificatiestatus volgen](Koppelingen/specificatiestatus-volgen.md) |
| [IS-OA-04](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-04.md) | Gepland aanbod naar de catalogus | Planningssysteem | Onderwijscatalogus | [Opleidingsaanbod aanmaken](Koppelingen/opleidingsaanbod-aanmaken.md), [Planningselementen ontsluiten](Koppelingen/planningselementen-ontsluiten.md) |
| [IS-OA-05](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-05.md) | Aanmeldbaar aanbod naar de kernregistratie | Onderwijscatalogus | Studentinformatiesysteem (KRS) | [Inschrijfbaar aanbod ontsluiten](Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) |
| [IS-OA-06](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-06.md) | Aanmeldbaar aanbod naar centraal aanmelden | Onderwijscatalogus | Voorziening Centraal Aanmelden (CAMBO) | [Inschrijfbaar aanbod ontsluiten](Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) |
| [IS-OA-07](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-07.md) | Specificaties naar het leermanagementsysteem | Onderwijscatalogus | Leermanagementsysteem | [Onderwijsspecificatie ophalen](Koppelingen/onderwijsspecificatie-ophalen.md), [Specificatiestatus volgen](Koppelingen/specificatiestatus-volgen.md), [Leeromgeving inrichten](Koppelingen/leeromgeving-inrichten.md), [Leeromgeving bijwerken](Koppelingen/leeromgeving-bijwerken.md) |

IS-OA-02 gaat over vorm, leeromgeving, docentprofiel, studiebelasting en toetsvorm.

## Volgorde

![De stromen in de keten onderwijsaanbod: welke informatie van welk systeem naar welk ander gaat, met het nummer en de naam uit de tabel Stromen](../../Algemeen/src/diagrammen/referentie/stromen-in-de-keten-onderwijsaanbod.png)

De catalogus ontvangt het ontwerp en vraagt planning om aanbod. Planning meldt het geplande aanbod terug. Daarna publiceert de catalogus het aanbod aan de kernregistratie en centraal aanmelden, en de specificaties aan de leeromgeving.

## Koppelvlakdiensten

Deze diensten zijn in deze keten voor het eerst nodig. Ze staan daarom hier, ook als een latere keten ze opnieuw gebruikt.

| Aanbieder | Afnemer | Waarover |
|---|---|---|
| [onderwijsspecificatiestructuur](Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md) | [onderwijsspecificatiestructuur](Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md) | De vastgestelde specificatiestructuur met haar versies |
| [onderwijsspecificatie-inname](Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md) | [onderwijsspecificatie-inname](Koppelvlakdiensten/onderwijsspecificatie-inname-afnemer.md) | Een elders ontworpen specificatie vaststellen en opnemen |
| [planbaar-onderwijsaanbod](Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md) | [planbaar-onderwijsaanbod](Koppelvlakdiensten/planbaar-onderwijsaanbod-afnemer.md) | Aanbod in het stadium tussen specificatie en rooster |
| [aanmeldbaar-onderwijsaanbod](Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-aanbieder.md) | [aanmeldbaar-onderwijsaanbod](Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-afnemer.md) | Aanbod waarvoor aanmelding openstaat, in de snede die aanmelden vraagt |
| [leermiddelkoppeling](Koppelvlakdiensten/leermiddelkoppeling-aanbieder.md) | [leermiddelkoppeling](Koppelvlakdiensten/leermiddelkoppeling-afnemer.md) | De gelegde koppeling naar leermiddelen |

Net als elke keten gebruikt deze keten [afleverabonnement](../../Algemeen/Koppelvlakdiensten/afleverabonnement-aanbieder.md) en [verwerkingsuitkomst](../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), met de koppelingen [Afleverabonnement registreren](../../Algemeen/Koppelingen/afleverabonnement-registreren.md) en [Reconciliatie](../../Algemeen/Koppelingen/reconciliatie.md). Uit de keten [student-instroom](../student-instroom/README.md) gebruikt zij [resultaatstructuur](../student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md), waarmee de onderwijscatalogus de toetskant van een ontwerp ophaalt.

## Applicatiecomponenten

Aan deze keten doen vijf componenten mee: de [curriculum-ontwerptool](../../Algemeen/Applicatiecomponenten/curriculum-ontwerptool.md), de [onderwijscatalogus](../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md), het [planningssysteem](../../Algemeen/Applicatiecomponenten/planningssysteem.md), het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) en het [leermanagementsysteem](../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md). Elke componentpagina toont het hele koppelvlak van dat systeem, over alle ketens heen.
