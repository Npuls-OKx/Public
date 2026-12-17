# Een onderwijsresultaat wordt behaald op leeruitkomsten, conform het ROSA Kernmodel Onderwijsinformatie

Datum: 2026-07-23

Status: actief

## Context

Bij het uitwerken van de koppelingspecificatie van onderwijscatalogus naar studentinformatiesysteem in de meta-repository ([ontwerpdocumenten](https://github.com/Npuls-OKx/meta/tree/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/agent-artifacts/design-docs/koppelingspecificaties/oc-sis-krs-svs)) ontstond een informatiemodel waarin een verbintenis direct aan een onderwijsspecificatie hing, en waarin een verzonnen term werd gebruikt: "resultaatregistratie". Dat wijkt af van het [ROSA Kernmodel Onderwijsinformatie (KOI)](https://rosa.wikixl.nl/index.php/Kernmodel_Onderwijsinformatie) en van de ankertabel met de kolommen specificatie, aanbod, verbintenis en resultaat. [ADR 0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md) legt de lagen kwalificatiekader, specificatie en aanbod al langs ROSA en KOI; dit besluit doet hetzelfde voor de resultaatkant.

## Overwogen opties

- **Eigen resultaatbegrippen per koppeling.** Afgewezen: herkenbaarheid in de hele sector vraagt conformiteit met KOI.
- **Resultaatbegrippen conform KOI (gekozen).**

## Besluit

Een onderwijsresultaat wordt behaald op leeruitkomsten, conform KOI, en niet op een onderwijsspecificatie als zodanig.

Om een leeruitkomst af te dekken zijn soms meerdere toetsonderdelen nodig. De toetsonderdeelresultaten leiden samen, gewogen volgens het examenplan, tot een onderwijsresultaat. Welke toetsonderdeelresultaten welke leeruitkomst afdekken, is expliciet onderdeel van de resultaatstructuur. Het examenplan verbindt de resultaatstructuur via de leeruitkomsten met de onderwijsspecificaties: de weging en de indeling van toetsonderdelen richting kwalificatie.

## Impact

- Het informatiemodel van de koppeling van onderwijscatalogus naar studentinformatiesysteem volgt deze begrippen: onderwijsresultaat, toetsonderdeelresultaat en de individuele structuur van de onderwijsspecificatie.
- De payload voor de resultaatstructuur volgt deze lijn: toetsonderdeelresultaten zijn gemapt naar leeruitkomsten.
- De term "resultaatregistratie" vervalt. `scripts/check-adr.py` toetst dat.
- Bij welk object een verbintenis hoort, staat in [ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md). Hoe het nominale template zich verhoudt tot de individuele structuur van de student, ook voor het examenplan, staat in [ADR 0044](0044-nominaal-template-en-individuele-structuur.md). Welke eenheden voor nu als leeruitkomst gelden, staat in [ADR 0045](0045-korrelgrootte-van-leeruitkomsten.md).
