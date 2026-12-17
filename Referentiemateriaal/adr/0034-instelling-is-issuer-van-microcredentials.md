# De instelling is de issuer van microcredentials

Datum: 2026-04-13

Status: actief

## Context

In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) bevestigde het kernteam dat de instelling de issuer is van microcredentials, en dat Edubadges.nl het register is.

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

In het OKx-ketenmodel is de instelling de issuer van microcredentials. Het register is Edubadges.nl of een gelijkwaardige voorziening. OKx-koppelvlakken kunnen issuer en registratie als attributen dragen, maar schrijven niet voor welk platform wordt gebruikt.

## Impact

- Geen schema of objecttype in deze repository draagt nog een issuer of registratie van een microcredential; de credentialketen is nog niet uitgewerkt.
- In het ArchiMate-model in de meta-repository is een credential een entiteit met de attributen issuer, register, verwijzing naar de leeruitkomst en datum van behalen. De instelling schrijft credentials na beoordeling naar de wallet; Edubadges.nl is een extern register.
