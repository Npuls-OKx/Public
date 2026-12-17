# Interactieketen student-instroom

Deze specificatie beschrijft wat er tussen systemen gebeurt vanaf de aanmelding van een student tot de start van de opleiding. Aan het eind is de student geroosterd, staat de leeromgeving klaar en kan het studentvolgsysteem de resultaten van de student lezen. Een leverancier leest hier welke koppelingen een product voor deze keten nodig heeft.

De keten bouwt op de keten [onderwijsaanbod](../onderwijsaanbod/README.md): daar wordt het aanbod aanmeldbaar, hier meldt een student zich erop aan. De keten heeft een eigen versie en komt los van de andere ketens uit. Wijzigingen tijdens het jaar vallen erbuiten: die staan in de keten [bijsturen](../bijsturen/README.md). Wat voor elke keten geldt, staat in de [uitgangspunten](../../Algemeen/uitgangspunten.md), de [auth-standaard](../../Algemeen/auth-standaard.md) en de [interactiepatronen](../../Algemeen/Interactiepatronen/README.md).

## Stromen

Een stroom is informatie die van het ene systeem naar het andere gaat. Elke stroom draagt een vast nummer, zodat een instelling kan aanwijzen wat zij uitvraagt. Het nummer blijft staan als de naam verandert. Een stroom wordt gerealiseerd door een of meer koppelingen.

| Nr | Stroom | Van | Naar | Koppelingen |
|---|---|---|---|---|
| IS-SI-01 | De aanmelding de instelling in | Voorziening Centraal Aanmelden (CAMBO) | Studentinformatiesysteem (KRS) | [Aanmelding aanleveren](Koppelingen/aanmelding-aanleveren.md) |
| IS-SI-02 | De verbintenis naar het studentkeuzesysteem | Studentinformatiesysteem (KRS) | Studentkeuzesysteem | [Opleidingsprogrammaverbintenis ontsluiten](Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md) |
| IS-SI-03 | Plaatsingsgroepen naar planning | Studentinformatiesysteem (KRS) | Planningssysteem | [Plaatsingsgroepen ontsluiten](Koppelingen/plaatsingsgroepen-ontsluiten.md) |
| IS-SI-04 | Roosteren van de leergelegenheden | Planningssysteem | Roostersysteem | [Leergelegenheden roosteren](Koppelingen/leergelegenheden-roosteren.md) |
| IS-SI-05 | Het rooster naar het studentkeuzesysteem | Roostersysteem | Studentkeuzesysteem | [Geroosterde leergelegenheden ontsluiten](Koppelingen/geroosterde-leergelegenheden-ontsluiten.md) |
| IS-SI-06 | De verbintenis naar de leeromgeving | Studentinformatiesysteem (KRS) | Leermanagementsysteem | [Opleidingsprogrammaverbintenis ontsluiten](Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md) |
| IS-SI-07 | De resultaatstructuur naar het studentvolgsysteem | Onderwijscatalogus | Studentinformatiesysteem (SVS) | [Resultaatstructuur ophalen](Koppelingen/resultaatstructuur-ophalen.md), [Nominaal template inrichten](Koppelingen/nominaal-template-inrichten.md), en [Onderwijsspecificatie ophalen](../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) uit de keten onderwijsaanbod |

IS-SI-02 en IS-SI-06 lopen over dezelfde koppeling: de kernregistratie bedient het studentkeuzesysteem en de leeromgeving met dezelfde verbintenissen en dezelfde plaatsingsgroep. De kernregistratie levert daarbij alleen de bekostigde verbintenissen; elk component houdt zijn eigen verbintenissen. Op [Resultaatstructuur ophalen](Koppelingen/resultaatstructuur-ophalen.md) en [Nominaal template inrichten](Koppelingen/nominaal-template-inrichten.md) na zijn de koppelingen van deze keten een voorstel: hun endpoints zijn nog niet vastgesteld, en daarom dragen ze nog geen versie.

## Volgorde

![De stromen in de keten student-instroom: welke informatie van welk systeem naar welk ander gaat, met het nummer en de naam uit de tabel Stromen](../../Algemeen/src/diagrammen/referentie/stromen-in-de-keten-student-instroom.png)

De aanmelding komt binnen bij de kernregistratie, die er een inschrijving van maakt en de verbintenis en de plaatsingsgroepen deelt. Planning laat de leergelegenheden roosteren, en het rooster met de verbintenissen op de geroosterde gelegenheden gaat naar het studentkeuzesysteem. Los daarvan haalt het studentvolgsysteem de resultaatstructuur bij de catalogus. Kernregistratie en studentvolgsysteem staan op de plaat samen als het studentinformatiesysteem.

## Koppelvlakdiensten

Deze diensten zijn in deze keten voor het eerst nodig. Ze staan daarom hier, ook als een latere keten ze opnieuw gebruikt.

| Aanbieder | Afnemer | Waarover |
|---|---|---|
| [verbintenistoestand](Koppelvlakdiensten/verbintenistoestand-aanbieder.md) | [verbintenistoestand](Koppelvlakdiensten/verbintenistoestand-afnemer.md) | De toestand van de onderwijsverbintenis per niveau |
| [geroosterd-onderwijsaanbod](Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md) | [geroosterd-onderwijsaanbod](Koppelvlakdiensten/geroosterd-onderwijsaanbod-afnemer.md) | Aanbod in het laatste stadium, per periode |
| [resultaatstructuur](Koppelvlakdiensten/resultaatstructuur-aanbieder.md) | [resultaatstructuur](Koppelvlakdiensten/resultaatstructuur-afnemer.md) | Toetsonderdelen, weging en aggregatie |
| [aanmelding-inname](Koppelvlakdiensten/aanmelding-inname-aanbieder.md) | [aanmelding-inname](Koppelvlakdiensten/aanmelding-inname-afnemer.md) | Een elders gedane aanmelding aannemen en haar toestand opvraagbaar houden |
| [plaatsingsgroep](Koppelvlakdiensten/plaatsingsgroep-aanbieder.md) | [plaatsingsgroep](Koppelvlakdiensten/plaatsingsgroep-afnemer.md) | De plaatsingsgroepen met de studenten erin |
| [roosteropdracht-inname](Koppelvlakdiensten/roosteropdracht-inname-aanbieder.md) | [roosteropdracht-inname](Koppelvlakdiensten/roosteropdracht-inname-afnemer.md) | Een roosteropdracht aannemen en haar toestand opvraagbaar houden |

Uit de keten onderwijsaanbod gebruikt deze keten [onderwijsspecificatiestructuur](../onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md). Net als elke keten gebruikt zij [afleverabonnement](../../Algemeen/Koppelvlakdiensten/afleverabonnement-aanbieder.md) en [verwerkingsuitkomst](../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), met de koppelingen [Afleverabonnement registreren](../../Algemeen/Koppelingen/afleverabonnement-registreren.md) en [Reconciliatie](../../Algemeen/Koppelingen/reconciliatie.md).

## Applicatiecomponenten

Aan deze keten doen zes componenten van de instelling mee: het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md), het [studentkeuzesysteem](../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md), het [planningssysteem](../../Algemeen/Applicatiecomponenten/planningssysteem.md), het [roostersysteem](../../Algemeen/Applicatiecomponenten/roostersysteem.md), het [leermanagementsysteem](../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) en de [onderwijscatalogus](../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md). Daarnaast levert de Voorziening Centraal Aanmelden (CAMBO) de aanmelding aan; zij heeft nog geen componentpagina. Elke componentpagina toont het hele koppelvlak van dat systeem, over alle ketens heen.
