# Een verbintenis hoort bij het aanbod, niet bij een specificatie

Datum: 2026-07-23

Status: actief

## Context

In het informatiemodel van de koppeling van onderwijscatalogus naar studentinformatiesysteem, uitgewerkt in de meta-repository ([ontwerpdocumenten](https://github.com/Npuls-OKx/meta/tree/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/agent-artifacts/design-docs/koppelingspecificaties/oc-sis-krs-svs)), hing een verbintenis direct aan een onderwijsspecificatie. De ankertabel, met de kolommen specificatie, aanbod, verbintenis en resultaat, en KOI plaatsen haar elders.

## Overwogen opties

- **De verbintenis op de specificatie.** Afgewezen: in strijd met KOI en de ankertabel. Een specificatie is een ontwerp, geen deelname.
- **De verbintenis op het aanbod (gekozen).**

## Besluit

Een verbintenis gaat over deelname aan aanbod, niet over een specificatie, zoals de kolom verbintenis in de ankertabel aangeeft.

## Impact

- `scripts/check-adr.py` toetst dat elke verbintenis in het informatiemodel aan haar aanbod hangt en niet aan een specificatie.
- De lagen waarin specificatie, aanbod en verbintenis staan, zijn beschreven in [ADR 0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md).
