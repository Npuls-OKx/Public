# Leeruitkomsten als opaque sleutels in de koppeling van onderwijscatalogus naar planning en roostering

Datum: 2026-07-23

Status: vervallen — vervangen door [ADR 0026](0026-leeruitkomst-als-verbindende-sleutel.md), dat de werking behoudt maar de term "opaque sleutel" vervangt door "de leeruitkomst als verbindende sleutel".

## Context

Regelsetvoorwaarden zijn uitgedrukt in behaalde leeruitkomsten ([ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md)): een student moet bepaalde leeruitkomsten behaald hebben om deel te nemen aan bijvoorbeeld een keuzedeel. Het planningssysteem gebruikt die voorwaarden voor de volgorde, zoals Wiskunde 1 vóór Ruimtelijk inzicht. De vraag was of planning daarvoor de leeruitkomstobjecten zelf nodig heeft.

## Overwogen opties

- **De volledige laag van leeruitkomsten ook naar planning.** Afgewezen: planning doet niets met de betekenis; meesturen vergroot het koppelvlak en de afhankelijkheid zonder functie (dataminimalisatie).
- **Voorwaarden voor planning vertalen naar verwijzingen naar specificaties, door de onderwijscatalogus.** Afgewezen: dat voegt een vertaalslag toe en een tweede waarheid over dezelfde regel; de regel is dan niet meer één bron met twee afnemers.
- **Leeruitkomst-ids als opaque sleutels (gekozen).**

## Besluit

Binnen de koppeling van onderwijscatalogus naar planning en roostering zijn leeruitkomst-ids opaque sleutels: ze komen alleen voor in regelsetvoorwaarden (`voorwaardeVooraf`) en dienen alleen voor volgordebepaling en planvalidatie. De lijst `leeruitkomsten` (inhoud, aggregatie, `waardedocument`, `indicatieveOmvang`) gaat niet over deze koppeling mee; het gebruiksprofiel van de koppeling legt dat vast. De betekenis van leeruitkomsten leeft bij de koppelingen die haar nodig hebben: naar het studentinformatiesysteem (resultaatstructuur en onderwijsresultaten) en naar het leermanagementsysteem (inhoudsvelden voor de leeromgeving).

## Impact

- Het gebruiksprofiel voor de koppeling met planning levert `onderwijsspecificaties` en `regelsets`, geen `leeruitkomsten`.
- Planning behandelt leeruitkomst-ids als betekenisloze identifiers; wijzigingen in de inhoud van een leeruitkomst raken de koppeling niet.
- Conformancetests voor de koppeling toetsen de volgordebepaling zonder de leeruitkomsten op te lossen.
