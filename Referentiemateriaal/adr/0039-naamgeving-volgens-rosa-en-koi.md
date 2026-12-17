# De namen van specificatie- en aanbodobjecten volgen ROSA en KOI

Datum: 2026-05-01

Status: actief

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) is de onderwijsspecificatie uitgelijnd met ROSA en het [Kernmodel Onderwijsinformatie (KOI)](https://rosa.wikixl.nl/index.php/Kernmodel_Onderwijsinformatie), en sluiten de termen voor het aanbod daarop aan, onder meer met de leergelegenheid. Conceptdiagrammen gebruikten afwijkende Engelse termen, zoals "assessment", die nog hersteld moesten worden.

## Overwogen opties

- **Een eigen OKx-woordenboek, los van ROSA en KOI.** Maximale vrijheid, maar slechte interoperabiliteit en dubbele vertaalslagen naar OEAPI en de landelijke kaders.
- **Naamgeving volgens ROSA en KOI, met gedocumenteerde afwijkingen (gekozen).**

## Besluit

De namen van specificatie- en aanbodobjecten volgen ROSA en KOI waar de sectorstandaarden dat voorschrijven. Een afwijking, zoals de leergelegenheid, wordt expliciet gedocumenteerd, met de reden.

## Impact

- Een splitsing tussen "test" en "assessment" die niet consistent is, geldt in conceptmateriaal als fout tot ze is hersteld.
- De resultaatkant volgt dezelfde lijn in [ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md).
- Nieuwe releases van de standaarden moeten worden bijgehouden.
- In het ArchiMate-model in de meta-repository volgen de elementnamen voor specificatie en aanbod de termen van ROSA en KOI.
