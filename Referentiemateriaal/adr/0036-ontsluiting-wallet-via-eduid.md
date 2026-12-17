# De ontwikkelingswallet wordt ontsloten via eduID

Datum: 2026-04-20

Status: actief

## Context

Een van de drie principes uit het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) was dat de ontsluiting van context in de wallet via eduID en publieke standaarden loopt.

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

Identificatie en ontsluiting richting de wallet gaan via eduID als broker en identiteitslaag, met publieke standaarden waar mogelijk.

## Impact

- De wallet hangt af van de infrastructuur voor identiteit en toestemming rond eduID.
- In het ArchiMate-model in de meta-repository krijgt de wallet een relatie met eduID.
