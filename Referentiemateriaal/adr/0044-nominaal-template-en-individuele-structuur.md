# De structuur van de student is het nominale template plus de gekozen keuzedelen, ook voor het examenplan

Datum: 2026-07-23

Status: actief

## Context

De vraag kwam op bij het uitwerken van de koppeling van onderwijscatalogus naar studentinformatiesysteem in de meta-repository ([ontwerpdocumenten](https://github.com/Npuls-OKx/meta/tree/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/agent-artifacts/design-docs/koppelingspecificaties/oc-sis-krs-svs)): hoe verhoudt de gepubliceerde structuur van een opleiding zich tot de structuur die één student volgt?

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

Het studentinformatiesysteem (SIS) gebruikt de gepubliceerde structuur van de onderwijsspecificatie als nominaal template per student. De student vult via het studentkeuzesysteem de keuzedeelruimte in. De individuele structuur van de student is het template plus de ingevulde keuzedelen. In de leerroutes LR1 tot en met LR3 wijken nominaal en feitelijk gevolgd alleen daarin af; ook bij versnellen of vertragen (LR2 en LR3) blijven het programma en de manier van afdekken gelijk.

Voor het examenplan geldt hetzelfde. Een keuzedeel heeft een eigen examenplandeel, met eigen toetsonderdelen die naar een eigen onderwijsresultaat mappen. Het individuele examenplan van de student is het nominale examenplan plus de examenplandelen van de gekozen keuzedelen.

## Impact

- Het informatiemodel kent de individuele structuur van de onderwijsspecificatie naast het nominale template.
- [ADR 0033](0033-keuzegate-nominaal-of-maatwerk-omkeerbaar.md) laat de student ook overschakelen naar maatwerk; dit besluit beschrijft alleen afwijking via keuzedelen. Hoe de twee zich verhouden, is nog niet uitgewerkt.
