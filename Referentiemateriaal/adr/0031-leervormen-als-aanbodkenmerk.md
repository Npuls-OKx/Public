# Leervormen zijn een kenmerk van het aanbod, geen apart keuzemoment

Datum: 2026-04-13

Status: actief

## Context

De vraag was of leervormen, zoals werkplekleren (WPV), fysiek op school of online, een apart keuzemoment in het proces zijn of een kenmerk van het aanbod. In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) is vastgesteld dat het een kenmerk is: de student kiest uit het beschikbare aanbod, en als dat aanbod in verschillende leervormen bestaat, zijn die zichtbaar als queryparameters op de vraag naar aanbod ([ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)).

## Overwogen opties

- **Leervormen als apart keuzemoment in het proces.** Een expliciete processtap voor de keuze van de leervorm. Maar de student filtert het aanbod al op leervorm via de queryparameters, en een apart keuzemoment dwingt dezelfde keuze dan nog eens af. Het is ook overbodig wanneer het gekozen aanbod de leervorm al bepaalt, zoals een leeractiviteit die alleen als WPV wordt aangeboden.
- **Leervormen als kenmerk van het aanbod (gekozen).**

## Besluit

Leervormen, zoals WPV, fysiek en online, staan in de onderwijscatalogus als metadata van het aanbod, niet als apart keuzemoment in het keuzeproces. De student filtert op leervorm als queryparameter op de koppelvlakken naar de catalogus, net als op de andere trechterparameters.

## Impact

- Beheerders van catalogi publiceren de leervorm als attribuut van het aanbod.
- In het ArchiMate-model in de meta-repository is de leervorm een attribuut van het aanbod of de leeractiviteit in de catalogusstructuur, geen aparte entiteit in het keuzeproces.
