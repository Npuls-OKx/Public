# Extern aanbod wordt geadopteerd of gekloond, en de gekozen manier is herleidbaar

Datum: 2026-05-01

Status: actief

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) zijn twee scenario's besproken voor het overnemen van specificaties uit extern aanbod. Bij adopteren volgt de eigen levenscyclus de bron en haar releases. Bij klonen krijgt de kopie een eigen levenscyclus en heeft de instelling meer controle. Klonen opent het risico op wildgroei van gegevens, en vraagt een mapping van id's, een "schaduwboekhouding", onder meer bij federatie in de stijl van Edubroker.

## Overwogen opties

- **Geen expliciet model voor adopteren of klonen.** Minder documentatie, maar onduidelijkheid bij federatief hergebruik en levenscyclus.
- **Adopteren en klonen allebei toegestaan, met herleidbaarheid (gekozen).**

## Besluit

Specificaties adopteren en specificaties klonen zijn allebei toegestane modellen. De gekozen manier is herleidbaar: bron-id, lokaal id, en de afhankelijkheid van versie of release. Klonen gaat samen met afspraken over beheer, tegen wildgroei en voor de afstemming tussen kopie en bron.

## Impact

- Adopteren en klonen over instellingen heen zijn complexer dan synchronisatie binnen één ecosysteem, en vragen afspraken over brokers en id's ([ADR 0008](0008-scope-planning-eerst-intra-instelling.md)).
- In het ArchiMate-model in de meta-repository komen federatierelaties via een broker voor adopteren en klonen, met herleidbaarheid.
