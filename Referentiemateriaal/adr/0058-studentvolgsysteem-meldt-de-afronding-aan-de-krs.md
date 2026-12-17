# Het studentvolgsysteem meldt de afronding van opleiding en onderwijseenheid aan de kernregistratie

Datum: 2026-12-17

Status: actief

## Context

Het studentvolgsysteem (SVS) beheert de vastgestelde resultaten ([ADR 0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md)); die ontstaan op verbintenissen, binnen de resultaatstructuur van de curriculum-ontwerptool ([ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md)). Voor diplomering en certificering moet de kernregistratie (KRS) weten of een opleiding of onderwijseenheid is behaald. De bekostiging rust op de inschrijving ([ADR 0056](0056-krs-beheert-verbintenissen-tot-en-met-onderwijseenheid-en-examen.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De KRS ontvangt de afzonderlijke resultaten en bepaalt zelf de afronding.** Tegen: de KRS rekent dan met een structuur die de curriculum-ontwerptool beheert.
- **Het SVS meldt de afronding.** Voor: het SVS bepaalt de afronding uit resultaten die het zelf beheert, en de KRS ontvangt de uitkomst.

## Besluit

Het SVS meldt de KRS dat een opleiding of onderwijseenheid is afgerond, behaald of niet behaald, op basis van de resultaten in het SVS. De KRS legt die uitkomst vast voor diplomering en certificering. De resultaten zelf blijven als bewijs in het SVS.

## Impact

- Volgens [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) gaan tussen componenten referenties. Dat de KRS de uitkomst zelf vastlegt, is een uitzondering die in U3 hoort te staan.
- Open: welk objecttype de uitkomst in de KRS draagt.
- ArchiMate-model in de meta-repository: de stroom van het SVS naar de KRS is een voorstel voor de hoofdplaat.
- Open: of keuzedeel en minor dezelfde route volgen.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` geen stroom van SVS naar KRS noemt voor `Opleiding resultaat` en `Onderwijseenheid resultaat` met het doel diplomering en certificering, of wanneer die objecttypen een andere beheerder hebben dan SVS.
