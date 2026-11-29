# Koppelingen

Een koppeling is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer. Zij is afgeleid van een applicatiedienst uit de domeinarchitectuur: het gedrag dat de [informatiestromen-hoofdplaat](../src/informatiestromen_hoofdplaat_v1_7_2.png) in een component tekent, zoals *Periode planning* in het planningssysteem. Elke koppeling komt één op één overeen met een OEAPI-profiel, met dezelfde naam en dezelfde versie ([U2](../uitgangspunten.md#u2-koppeling-versus-koppelvlak), [release management §4.2](../release-management.md#42-een-koppeling-draagt-haar-eigen-versie)).

Een koppeling legt berichtstromen vast. Elke berichtstroom noemt het [interactiepatroon](../Interactiepatronen/README.md) en de [koppelvlakdiensten](../Koppelvlakdiensten/README.md) die hij inzet, en een koppelvlakdienst levert via endpoints. Een applicatiedienst en een koppelvlakdienst zijn daarmee verschillende dingen: de eerste is gedrag van een component zoals de domeinarchitectuur het benoemt, de tweede het contract waarmee een component een deel van dat gedrag over een koppeling aanbiedt of afneemt.

## Ontwerpregels

**Eén aanbieder.** Alle endpoints van een koppeling staan in het OpenAPI-document van één component: de paden die het serveert en de meldingen die het verstuurt. De afnemer roept die paden aan en ontvangt de meldingen op het adres dat hij heeft geregistreerd. Daardoor is een koppeling precies één OpenAPI-document en één OEAPI-profiel. Vraagt een uitwisseling aan beide kanten endpoints, dan zijn het twee koppelingen. De prijs is dat melden en terugmelden in twee koppelingen staan die naar elkaar verwijzen, zoals [Onderwijsspecificatie ophalen](../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) en [Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md).

**Vereist in plaats van herhaald.** Een koppeling noemt onder *Vereist* de koppelingen waarop zij steunt; wie haar implementeert, implementeert die ook. Elke koppeling met meldingen steunt op [Afleverabonnement registreren](afleverabonnement-registreren.md) en [Reconciliatie](reconciliatie.md). Een OEAPI-profiel kan niet naar een ander profiel verwijzen en moet op zichzelf staan; het profiel van een koppeling neemt daarom de endpoints op van wat zij vereist.

**Velden vereisen, niet verbieden.** Verschillende koppelingen zetten dezelfde koppelvlakdienst in, en daarmee hetzelfde endpoint. Een koppeling mag velden van dat endpoint verplicht stellen, maar niet verbieden: twee profielen met tegengestelde eisen aan hetzelfde endpoint kan één implementatie niet allebei halen. Verschil per afnemer loopt via een parameter van het endpoint.

**Beveiliging.** Voor elk endpoint van elke koppeling geldt de [auth-standaard](../auth-standaard.md).

## Overzicht

Elke koppeling realiseert een of meer stromen van een interactieketen. Zij staat in de map van de keten die haar als eerste gebruikt; een latere keten verwijst ernaar. Hier staan alleen de koppelingen die elke keten nodig heeft. Welke stroom welke koppeling gebruikt, staat in de README van de keten.

| Interactieketen | Afgeleid van | Koppeling | Aanbieder | Afnemer |
|---|---|---|---|---|
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *Onderwijsspecificatie uitwerking* | [Onderwijsspecificatie ophalen](../onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) | Onderwijscatalogus | Planningssysteem, Studentinformatiesysteem (SVS), Leermanagementsysteem, Studentkeuzesysteem |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *Onderwijsspecificatie uitwerking* | [Specificatiestatus volgen](../onderwijsaanbod/Koppelingen/specificatiestatus-volgen.md) | Onderwijscatalogus | Planningssysteem, Leermanagementsysteem |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *Onderwijsspecificatie uitwerking* | [Inschrijfbaar aanbod ontsluiten](../onderwijsaanbod/Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) | Onderwijscatalogus | Studentinformatiesysteem (KRS), EduHub, CAMBO |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *Nominale route meerjaar uitwerking* | [Specificatie ter vaststelling aanbieden](../onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) | Onderwijscatalogus | Curriculum-ontwerptool |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *(Meer)jaar capaciteitsplanning* | [Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md) | Planningssysteem | Onderwijscatalogus |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *(Meer)jaar capaciteitsplanning* | [Planningselementen ontsluiten](../onderwijsaanbod/Koppelingen/planningselementen-ontsluiten.md) | Planningssysteem | Onderwijscatalogus |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | Geen (leermanagementsysteem) | [Leeromgeving inrichten](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | Leermanagementsysteem | Onderwijscatalogus |
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | Geen (leermanagementsysteem) | [Leeromgeving bijwerken](../onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md) | Leermanagementsysteem | Onderwijscatalogus |
| [Student-instroom](../student-instroom/README.md) | *Onderwijsspecificatie uitwerking* | [Resultaatstructuur ophalen](../student-instroom/Koppelingen/resultaatstructuur-ophalen.md) | Onderwijscatalogus | Studentinformatiesysteem (SVS) |
| [Student-instroom](../student-instroom/README.md) | *Periode planning* | [Planninggroepen ontsluiten](../student-instroom/Koppelingen/planninggroepen-ontsluiten.md) | Planningssysteem | Roostersysteem |
| [Student-instroom](../student-instroom/README.md) | *Inschrijving op opleidingsprogramma* | [Plaatsingsgroepen ontsluiten](../student-instroom/Koppelingen/plaatsingsgroepen-ontsluiten.md) | Studentinformatiesysteem (KRS) | Planningssysteem |
| [Student-instroom](../student-instroom/README.md) | *Inschrijving op opleidingsprogramma* | [Opleidingsprogrammaverbintenis ontsluiten](../student-instroom/Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md) | Studentinformatiesysteem (KRS) | Studentkeuzesysteem, Leermanagementsysteem |
| [Student-instroom](../student-instroom/README.md) | Geen (roostersysteem) | [Leergelegenheden roosteren](../student-instroom/Koppelingen/leergelegenheden-roosteren.md) | Roostersysteem | Planningssysteem |
| [Student-instroom](../student-instroom/README.md) | Geen (roostersysteem) | [Geroosterde leergelegenheden ontsluiten](../student-instroom/Koppelingen/geroosterde-leergelegenheden-ontsluiten.md) | Roostersysteem | Studentkeuzesysteem |
| [Student-instroom](../student-instroom/README.md) | Geen (studentvolgsysteem) | [Nominaal template inrichten](../student-instroom/Koppelingen/nominaal-template-inrichten.md) | Studentinformatiesysteem (SVS) | Onderwijscatalogus |
| [Bijsturen](../bijsturen/README.md) | *Onderwijsspecificatie uitwerking* | [Specificatie aanpassen op verzoek](../bijsturen/Koppelingen/specificatie-aanpassen-op-verzoek.md) | Onderwijscatalogus | Planningssysteem |
| [Bijsturen](../bijsturen/README.md) | *(Meer)jaar capaciteitsplanning* | [Opleidingsaanbod herplannen](../bijsturen/Koppelingen/opleidingsaanbod-herplannen.md) | Planningssysteem | Onderwijscatalogus |
| [Bijsturen](../bijsturen/README.md) | *(Meer)jaar capaciteitsplanning* | [Late wijziging toetsen](../bijsturen/Koppelingen/late-wijziging-toetsen.md) | Planningssysteem | Onderwijscatalogus |
| Gedeeld | Geen (ondersteunend) | [Afleverabonnement registreren](afleverabonnement-registreren.md) | Wie meldt | Wie ontvangt |
| Gedeeld | Geen (ondersteunend) | [Reconciliatie](reconciliatie.md) | Wie meldde | Wie miste |
| [Nog geen keten](../nog-geen-keten/README.md) | *Onderwijsspecificatie uitwerking* | [Keuzeaanbod ontsluiten](../nog-geen-keten/Koppelingen/keuzeaanbod-ontsluiten.md) | Onderwijscatalogus | Studentkeuzesysteem |
| [Nog geen keten](../nog-geen-keten/README.md) | *Periode planning* | [Geplande leergelegenheden ontsluiten](../nog-geen-keten/Koppelingen/geplande-leergelegenheden-ontsluiten.md) | Planningssysteem | Studentkeuzesysteem |
| [Nog geen keten](../nog-geen-keten/README.md) | *Keuze aanvraag beheer* | [Animo doorgeven](../nog-geen-keten/Koppelingen/animo-doorgeven.md) | Studentkeuzesysteem | Planningssysteem |
| [Nog geen keten](../nog-geen-keten/README.md) | *Verwerken van definitieve keuzes* | [Plaatsing op lesgelegenheid aanvragen](../nog-geen-keten/Koppelingen/plaatsing-op-lesgelegenheid-aanvragen.md) | Roostersysteem | Studentkeuzesysteem |
| [Nog geen keten](../nog-geen-keten/README.md) | *Verwerken van definitieve keuzes* | [Keuzeverbintenis vastleggen](../nog-geen-keten/Koppelingen/keuzeverbintenis-vastleggen.md) | Studentkeuzesysteem | Studentinformatiesysteem (KRS) |
| [Nog geen keten](../nog-geen-keten/README.md) | *Verwerken van definitieve keuzes* | [Onderwijseenheidverbintenis doorgeven](../nog-geen-keten/Koppelingen/onderwijseenheidverbintenis-doorgeven.md) | Studentkeuzesysteem | Studentinformatiesysteem (SVS) |
| [Nog geen keten](../nog-geen-keten/README.md) | *Verwerken van definitieve keuzes* | [Verbintenis en planninggroep doorgeven](../nog-geen-keten/Koppelingen/verbintenis-en-planninggroep-doorgeven.md) | Studentkeuzesysteem | Leermanagementsysteem |
| [Nog geen keten](../nog-geen-keten/README.md) | Geen (roostersysteem) | [Planninggroepen met studenten ontsluiten](../nog-geen-keten/Koppelingen/planninggroepen-met-studenten-ontsluiten.md) | Roostersysteem | Studentinformatiesysteem (KRS) |
| [Nog geen keten](../nog-geen-keten/README.md) | Geen (leermanagementsysteem) | [Toetsresultaat doorgeven](../nog-geen-keten/Koppelingen/toetsresultaat-doorgeven.md) | Leermanagementsysteem | Studentinformatiesysteem (SVS) |
| [Nog geen keten](../nog-geen-keten/README.md) | Geen (studentvolgsysteem) | [Examenplanwijziging toetsen](../nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md) | Studentinformatiesysteem (SVS) | Onderwijscatalogus |
